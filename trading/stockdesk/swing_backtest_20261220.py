#!/usr/bin/env python3
"""Daily-setup ("swing") backtest: the day-trader-skill scanner's five daily setups, held for days,
on ~10 years of Yahoo daily bars for the same 62 stocks plus BTC, ETH and SOL.

Rules fixed in advance (Dec 20 2026), before any results were seen:

  Setups    exactly the pack's own `scan.py daily` definitions (trader-scanner find_setups), computed on
            the last 63 daily closes (about the 3 months the pack's scanner reads):
            breakout_20d, bull_flag, reclaim_ma20, oversold (RSI 14 < 30), oversold_bounce.
  Entry     the NEXT day's open after the signal day's close, plus slippage.
  Exit      the close after holding 5, 10 or 20 trading days (entry day counts as day 1), minus slippage.
            No stop. One trade at a time per symbol, setup and holding period (signals while a trade
            is open are skipped).
  Costs     0.05 % slippage each way for stocks; 0.25 % each way for crypto (exchange fees).
  Control   for every trade, 20 trades on random other days of the same symbol with the same holding
            period. Beats the control = the setup picks better days than chance (this also strips out
            the fact that today's watchlist is full of past winners).
  Halves    signals before 2023-01-01 vs from 2023-01-01 (the same split as the crypto trend tests).
            Pass = average return > 0 AND beats its control by >= 0.25 % a trade in BOTH halves,
            with >= 100 trades per half for stocks (>= 30 for crypto).

Usage (needs internet access to Yahoo, e.g. on the VPS):
  python3 swing_backtest_20261220.py --out DIR              # fetch, cache to DIR/daily, report
  python3 swing_backtest_20261220.py --offline DIR/daily    # rerun from the cache
Not financial advice.
"""
import argparse
import datetime
import gzip
import importlib.util
import json
import os
import random
import statistics
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
PACK = os.path.normpath(os.path.join(HERE, "..", "day-trader-skill"))


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, os.path.join(PACK, rel))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


SC = _load("dts_scan", os.path.join("trader-scanner", "scan.py"))
EN = _load("dts_entry", os.path.join("trader-entry", "entry.py"))

STOCKS = ["SPY", "QQQ", "IWM", "DIA", "AAPL", "MSFT", "NVDA", "AMZN", "GOOGL", "META", "TSLA", "AMD", "AVGO",
          "NFLX", "COST", "JPM", "BAC", "WFC", "XOM", "CVX", "UNH", "LLY", "JNJ", "PFE", "MRK", "ABBV", "KO",
          "PEP", "WMT", "HD", "DIS", "NKE", "INTC", "MU", "QCOM", "CRM", "ORCL", "ADBE", "PLTR", "COIN", "MSTR",
          "SHOP", "UBER", "ABNB", "PYPL", "SOFI", "RIVN", "F", "GM", "BA", "CAT", "GE", "T", "VZ", "SNOW",
          "SMCI", "ARM", "MARA", "RIOT", "HOOD", "RBLX", "DKNG"]
CRYPTO = ["BTC-USD", "ETH-USD", "SOL-USD"]
SETUPS = [k for k, _ in SC.SETUPS]
HOLDS = (5, 10, 20)
LOOKBACK = 63
SLIP = {"stocks": 0.0005, "crypto": 0.0025}
CONTROL_DRAWS = 20
SEED = 19
SPLIT = "2023-01-01"
PASS_EDGE = 0.0025             # +0.25 % a trade over the control, in both halves
MIN_TRADES = {"stocks": 100, "crypto": 30}


def group(sym):
    return "crypto" if sym in CRYPTO else "stocks"


# ---------------------------------------------------------------- data

def parse_daily(text, sym):
    """Yahoo chart JSON -> [(date 'YYYY-MM-DD', open, close)], oldest first, complete bars only
    (the last bar is dropped: it may still be trading)."""
    data = json.loads(text)
    res = ((data.get("chart") or {}).get("result") or [None])[0]
    if not res:
        raise ValueError("no data for %s" % sym)
    q = ((res.get("indicators") or {}).get("quote") or [{}])[0]
    rows = {}
    for i, ts in enumerate(res.get("timestamp") or []):
        o = (q.get("open") or [None])[i] if i < len(q.get("open") or []) else None
        c = (q.get("close") or [None])[i] if i < len(q.get("close") or []) else None
        if ts is None or o is None or c is None or o <= 0 or c <= 0:
            continue
        utc = EN.utc_of(int(ts))
        d = (utc if sym in CRYPTO else EN.to_eastern(utc)).date().isoformat()   # stocks: the New York trading day
        rows[d] = (float(o), float(c))
    out = [(d, o, c) for d, (o, c) in sorted(rows.items())]
    return out[:-1]


def load(sym, offline, cache):
    if offline:
        p = os.path.join(offline, "%s-10y1d.json.gz" % sym)
        with gzip.open(p, "rt", encoding="utf-8") as f:
            text = f.read()
    else:
        text = EN.yahoo_get(EN.chart_path(sym, "10y", "1d"))
        if cache:
            os.makedirs(cache, exist_ok=True)
            with gzip.open(os.path.join(cache, "%s-10y1d.json.gz" % sym), "wt", encoding="utf-8") as f:
                f.write(text)
        time.sleep(0.5)
    return parse_daily(text, sym)


# ---------------------------------------------------------------- the test

def trade_return(bars, t, hold, slip):
    """Signal at the close of day t: buy day t+1's open, sell day t+hold's close."""
    e = bars[t + 1][1] * (1 + slip)
    x = bars[t + hold][2] * (1 - slip)
    return x / e - 1


def signals(bars):
    """{t: [setups]} for every day with at least LOOKBACK closes behind it (the pack's find_setups)."""
    closes = [b[2] for b in bars]
    out = {}
    for t in range(LOOKBACK - 1, len(bars)):
        tags, _ = SC.find_setups(closes[t - LOOKBACK + 1:t + 1])
        if tags:
            out[t] = tags
    return out


def run_symbol(sym, bars, rng):
    slip = SLIP[group(sym)]
    sig = signals(bars)
    rows = []
    for setup in SETUPS:
        for hold in HOLDS:
            busy_until = -1
            valid = list(range(LOOKBACK - 1, len(bars) - hold))
            for t in sorted(sig):
                if setup not in sig[t] or t + hold >= len(bars) or t <= busy_until:
                    continue
                busy_until = t + hold
                r = trade_return(bars, t, hold, slip)
                ctl = [trade_return(bars, u, hold, slip) for u in
                       (rng.choice(valid) for _ in range(CONTROL_DRAWS)) if u != t]
                rows.append({"symbol": sym, "setup": setup, "hold": hold, "date": bars[t][0], "ret": r,
                             "control": statistics.mean(ctl) if ctl else None, "group": group(sym),
                             "half": "early" if bars[t][0] < SPLIT else "late"})
    return rows


def summarize(rows):
    if not rows:
        return {"n": 0}
    R = [r["ret"] for r in rows]
    C = [r["control"] for r in rows if r["control"] is not None]
    out = {"n": len(rows), "wins": sum(1 for x in R if x > 0), "avg": statistics.mean(R)}
    if C:
        out["control"] = statistics.mean(C)
        out["edge"] = out["avg"] - out["control"]
    return out


def run(symbols, offline=None, cache=None, log=print):
    rng = random.Random(SEED)
    rows, errors, spans = [], {}, {}
    for sym in symbols:
        try:
            bars = load(sym, offline, cache)
        except Exception as e:          # one bad symbol shouldn't stop the run
            errors[sym] = str(e)[:120]
            log("  %-8s skipped: %s" % (sym, errors[sym]))
            continue
        if len(bars) < LOOKBACK + 30:
            errors[sym] = "only %d daily bars" % len(bars)
            continue
        spans[sym] = (bars[0][0], bars[-1][0], len(bars))
        log("  %-8s %d days (%s to %s)" % (sym, len(bars), bars[0][0], bars[-1][0]))
        rows += run_symbol(sym, bars, rng)
    table = []
    for g in ("stocks", "crypto"):
        for setup in SETUPS:
            for hold in HOLDS:
                sel = [r for r in rows if r["group"] == g and r["setup"] == setup and r["hold"] == hold]
                halves = {h: summarize([r for r in sel if r["half"] == h]) for h in ("early", "late")}
                passes = all(halves[h]["n"] >= MIN_TRADES[g] and halves[h]["avg"] > 0
                             and halves[h].get("edge", -1) >= PASS_EDGE for h in ("early", "late"))
                per = {}
                for r in sel:
                    per.setdefault(r["symbol"], []).append(r["ret"] - (r["control"] or 0))
                table.append({"group": g, "setup": setup, "hold": hold, "all": summarize(sel), **halves,
                              "passes": passes,
                              "symbols_beating_control": sum(1 for v in per.values() if statistics.mean(v) > 0),
                              "symbols": len(per)})
    return {"created": datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"), "symbols": spans,
            "errors": errors, "table": table,
            "settings": {"lookback_closes": LOOKBACK, "holds": HOLDS, "slippage_each_way": SLIP,
                         "control_draws": CONTROL_DRAWS, "seed": SEED, "split": SPLIT, "pass_edge": PASS_EDGE,
                         "min_trades_per_half": MIN_TRADES}}


def report(doc):
    names = dict(SC.SETUPS)
    first = min(s[0] for s in doc["symbols"].values())
    last = max(s[1] for s in doc["symbols"].values())
    L = ["Daily-setup backtest (the day-trader-skill scanner's 5 setups, held 5/10/20 days), %s to %s, %d symbols"
         % (first, last, len(doc["symbols"])),
         "Buy the next open, sell the close after the holding period. No stop. One trade at a time per symbol and setup.",
         "Costs: 0.05%% each way (stocks), 0.25%% each way (crypto). Halves: before / from %s." % SPLIT,
         "Edge = average return minus the same holding period on 20 random days of the same symbol.", ""]
    for g, title in (("stocks", "STOCKS"), ("crypto", "CRYPTO (BTC, ETH, SOL)")):
        L.append(title)
        for row in [r for r in doc["table"] if r["group"] == g]:
            a = row["all"]
            if not a["n"]:
                L.append("  %s, %d days: no trades" % (names[row["setup"]], row["hold"]))
                continue
            e, l = row["early"], row["late"]
            L.append("  %s, %d days: %d trades, %d%% winners, avg %+.2f%% (random days %+.2f%%, edge %+.2f%%) · "
                     "halves %s / %s · %d of %d symbols beat random days · %s"
                     % (names[row["setup"]], row["hold"], a["n"], round(100 * a["wins"] / a["n"]), 100 * a["avg"],
                        100 * a.get("control", 0), 100 * a.get("edge", 0),
                        ("%+.2f%%" % (100 * e["avg"])) if e["n"] else "-", ("%+.2f%%" % (100 * l["avg"])) if l["n"] else "-",
                        row["symbols_beating_control"], row["symbols"], "PASSES" if row["passes"] else "fails"))
        L.append("")
    ok = [r for r in doc["table"] if r["passes"]]
    L.append("Passing: " + ("; ".join("%s, %d days (%s)" % (names[r["setup"]], r["hold"], r["group"]) for r in ok)
                            if ok else "none (no setup made money AND beat random days by 0.25% a trade in both halves)."))
    if doc["errors"]:
        L.append("Skipped: " + ", ".join("%s (%s)" % kv for kv in sorted(doc["errors"].items())))
    L.append("Trades from one setup can overlap across symbols on the same days (market-wide moves), so the counts "
             "overstate how independent the evidence is. Not financial advice.")
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--offline", help="folder of saved <SYM>-10y1d.json.gz files instead of Yahoo")
    ap.add_argument("--out", default=".", help="where to write the report and the cache")
    ap.add_argument("--symbols", help="comma-separated list instead of the default watchlist")
    a = ap.parse_args(argv)
    syms = a.symbols.split(",") if a.symbols else STOCKS + CRYPTO
    doc = run(syms, offline=a.offline, cache=None if a.offline else os.path.join(a.out, "daily"))
    os.makedirs(a.out, exist_ok=True)
    stamp = datetime.datetime.utcnow().strftime("%Y%m%d")
    txt = report(doc)
    with open(os.path.join(a.out, "swing_backtest_%s.txt" % stamp), "w") as f:
        f.write(txt + "\n")
    with open(os.path.join(a.out, "swing_backtest_%s.json" % stamp), "w") as f:
        json.dump(doc, f, indent=1, default=float)
    print("\n" + txt)


if __name__ == "__main__":
    main()
