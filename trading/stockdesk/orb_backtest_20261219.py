#!/usr/bin/env python3
"""Opening-range breakout (ORB) backtest across a watchlist of US stocks plus BTC, ETH and SOL.

Uses Jake Schincariol's day-trader-skill (trading/day-trader-skill, MIT) to read Yahoo's free
5-minute bars (about 60 trading days) and its opening-range helpers. Rules fixed in advance
(Dec 19 2026), before any results were seen:

  Setup     long only. Opening range = the first 15 minutes (9:30-9:45 ET). Signal = the first
            5-minute bar that closes above the range high, no later than the entry cutoff.
  Entry     the NEXT bar's open, plus 0.05 % slippage (you can't fill at the signal bar's close).
  Stop      the range midpoint ("or_mid") or the range low ("or_low"). A bar that opens below the
            stop fills at its open (a gap), minus slippage.
  Target    1R or 2R (R = entry minus stop). A bar that touches both stop and target counts as
            the stop (conservative).
  Flat      at 3:55 PM ET (close of the 3:50 bar) if neither was hit.
  Costs     0.05 % slippage on every fill; no commission (Alpaca-style).
  Cutoffs   11:00 AM or 3:30 PM ET (the pack's default "no entries after").

  Control   for every trade, 20 "same bracket, random day" trades on the same symbol: same clock
            time, same stop distance in %, same target R, no breakout required. If the breakout
            adds nothing, the strategy and the control score the same.
  Halves    the trading days are split into an earlier and a later half; a variant passes only
            if it makes money AND beats its control by >= 0.05R in BOTH halves, with enough trades.

Also reports the pack's own version (fill at the signal bar's close, no costs, or_mid, 1R,
entries all day) so the numbers can be compared with the pack's TSLA example.

Usage (needs internet access to Yahoo, e.g. on the VPS):
  python3 orb_backtest_20261219.py --out DIR            # fetch, cache to DIR/bars, report
  python3 orb_backtest_20261219.py --offline DIR/bars   # rerun from the cache (or test fixtures)
Not financial advice: a backtest on 60 days of data is a first look, not a promise.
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


TM = _load("dts_timemachine", os.path.join("trader-timemachine", "timemachine.py"))

STOCKS = ["SPY", "QQQ", "IWM", "DIA", "AAPL", "MSFT", "NVDA", "AMZN", "GOOGL", "META", "TSLA", "AMD", "AVGO",
          "NFLX", "COST", "JPM", "BAC", "WFC", "XOM", "CVX", "UNH", "LLY", "JNJ", "PFE", "MRK", "ABBV", "KO",
          "PEP", "WMT", "HD", "DIS", "NKE", "INTC", "MU", "QCOM", "CRM", "ORCL", "ADBE", "PLTR", "COIN", "MSTR",
          "SHOP", "UBER", "ABNB", "PYPL", "SOFI", "RIVN", "F", "GM", "BA", "CAT", "GE", "T", "VZ", "SNOW",
          "SMCI", "ARM", "MARA", "RIOT", "HOOD", "RBLX", "DKNG"]
CRYPTO = ["BTC-USD", "ETH-USD", "SOL-USD"]

SLIP = 0.0005                  # 0.05 % against us on every fill
OR_BARS = 3                    # 15-minute opening range = 3 five-minute bars
FLAT_BAR = 76                  # the 3:50 PM bar; out at its close (3:55 PM)
CONTROL_DRAWS = 20
SEED = 19
PASS_EDGE = 0.05               # must beat the control by this many R in both halves
MIN_TRADES = {"stocks": 100, "crypto": 30}   # per half
VARIANTS = [{"stop": s, "target_r": r, "cutoff": c}
            for s in ("or_mid", "or_low") for r in (1.0, 2.0) for c in ("11:00", "15:30")]
PACK_VERSION = {"stop": "or_mid", "target_r": 1.0, "cutoff": "15:55"}


def last_signal_bar(cutoff):
    """Index of the last bar whose close is at or before the cutoff (bar i closes at 9:30 + 5(i+1))."""
    h, m = map(int, cutoff.split(":"))
    return (h * 60 + m - TM.OPEN_MIN) // 5 - 1


def stop_price(rule, oh, ol):
    return TM.cents_away((oh + ol) / 2, True) if rule == "or_mid" else TM.cents_away(ol, True)


def manage(D, e, s, target_r, start, real):
    """Walk bars start..FLAT_BAR: stop first, then target, else out at the 3:55 close."""
    risk = e - s
    if risk <= 0:
        return None
    t = e + target_r * risk if real else round(e + target_r * risk, 2)
    ex, oc = None, "close"
    for b in D[start:FLAT_BAR + 1]:
        if b["l"] <= s:
            ex, oc = (min(b["o"], s) if real else s), "stop"
            break
        if b["h"] >= t:
            ex, oc = t, "target"
            break
    if ex is None:
        ex = D[FLAT_BAR]["c"]
    if real:
        ex *= 1 - SLIP
    if not real and oc == "stop":
        R = -1.0
    elif not real and oc == "target":
        R = (t - e) / risk
    else:
        R = (ex - e) / risk
    return {"R": R, "outcome": oc, "ret": ex / e - 1}


def trade_on_day(D, v, real=True):
    """One session (list of 78 bars) -> the variant's trade or None."""
    oh, ol = TM.opening_range(D, OR_BARS)
    last_sig = FLAT_BAR if v["cutoff"] == "15:55" else last_signal_bar(v["cutoff"])
    k = next((i for i in range(OR_BARS, last_sig + 1) if D[i]["c"] > oh), None)
    if k is None:
        return None
    s = stop_price(v["stop"], oh, ol)
    if real:
        if k + 1 > FLAT_BAR:
            return None
        e = D[k + 1]["o"] * (1 + SLIP)
    else:
        e = round(D[k]["c"], 2)
    res = manage(D, e, s, v["target_r"], k + 1, real)
    if res:
        res.update(entry_bar=k + 1 if real else k, entry=e, stop=s, stop_pct=(e - s) / e)
    return res


def control_R(sessions, skip_date, entry_bar, stop_pct, target_r, rng):
    """Same bracket on random other days of the same symbol, entered at the open of entry_bar."""
    others = [D for d, D in sessions if d != skip_date]
    if not others:
        return None
    out = []
    for _ in range(CONTROL_DRAWS):
        D = rng.choice(others)
        e = D[entry_bar]["o"] * (1 + SLIP)
        res = manage(D, e, e * (1 - stop_pct), target_r, entry_bar, True)
        if res:
            out.append(res["R"])
    return statistics.mean(out) if out else None


# ---------------------------------------------------------------- data

def load_sessions(sym, offline, cache, now_utc, before):
    """Full weekday sessions (78 five-minute bars, 9:30-16:00 ET) strictly before `before`."""
    if offline:
        text = TM.read_offline(offline, sym)
    else:
        text = TM.fetch_chart(sym)
        if cache:
            os.makedirs(cache, exist_ok=True)
            with gzip.open(os.path.join(cache, "%s-60d5m.json.gz" % sym), "wt", encoding="utf-8") as f:
                f.write(text)
        time.sleep(TM.PAUSE)
    _, bars, _ = TM.parse_bars(TM.chart_result(text, sym), now_utc)
    full, _ = TM.full_sessions(TM.split_sessions(bars), before)
    return [(d, D) for d, D in full if datetime.date.fromisoformat(d).weekday() < 5]


# ---------------------------------------------------------------- the run

def summarize(rows):
    if not rows:
        return {"n": 0}
    R = [r["R"] for r in rows]
    ctl = [r["control_R"] for r in rows if r.get("control_R") is not None]
    out = {"n": len(rows), "wins": sum(1 for x in R if x > 0), "avg_R": statistics.mean(R), "sum_R": sum(R),
           "target": sum(1 for r in rows if r["outcome"] == "target"),
           "stop": sum(1 for r in rows if r["outcome"] == "stop"),
           "close": sum(1 for r in rows if r["outcome"] == "close"),
           "avg_ret": statistics.mean(r["ret"] for r in rows)}
    if ctl:
        out["control_R"] = statistics.mean(ctl)
        out["edge"] = out["avg_R"] - out["control_R"]
    return out


def run(symbols, offline=None, cache=None, now_utc=None, before=None, log=print):
    now_utc = now_utc or datetime.datetime.utcnow()
    before = before or TM.to_eastern(now_utc).date().isoformat()
    data, errors = {}, {}
    for sym in symbols:
        try:
            ss = load_sessions(sym, offline, cache, now_utc, before)
        except TM.TMError as e:
            errors[sym] = str(e)
            log("  %-8s skipped: %s" % (sym, e))
            continue
        if len(ss) < TM.MIN_SESSIONS:
            errors[sym] = "only %d full sessions" % len(ss)
            continue
        data[sym] = ss
        log("  %-8s %d sessions (%s to %s)" % (sym, len(ss), ss[0][0], ss[-1][0]))
    dates = sorted({d for ss in data.values() for d, _ in ss})
    if not dates:
        raise SystemExit("no data")
    mid = dates[len(dates) // 2]
    rng = random.Random(SEED)
    results = []
    for v in VARIANTS + [PACK_VERSION]:
        real = v is not PACK_VERSION
        rows = []
        for sym, ss in data.items():
            for d, D in ss:
                tr = trade_on_day(D, v, real)
                if not tr:
                    continue
                tr.update(symbol=sym, date=d, group="crypto" if sym in CRYPTO else "stocks",
                          half="early" if d < mid else "late")
                if real:
                    tr["control_R"] = control_R(ss, d, tr["entry_bar"], tr["stop_pct"], v["target_r"], rng)
                rows.append(tr)
        res = {"variant": v, "real": real, "groups": {}}
        for g in ("stocks", "crypto"):
            gr = [r for r in rows if r["group"] == g]
            halves = {h: summarize([r for r in gr if r["half"] == h]) for h in ("early", "late")}
            res["groups"][g] = {"all": summarize(gr), **halves}
            if real:
                res["groups"][g]["passes"] = all(
                    halves[h]["n"] >= MIN_TRADES[g] and halves[h]["avg_R"] > 0 and halves[h].get("edge", -1) >= PASS_EDGE
                    for h in ("early", "late"))
            per = {}
            for r in gr:
                per.setdefault(r["symbol"], []).append(r["R"])
            res["groups"][g]["per_symbol"] = {s: [len(x), statistics.mean(x)] for s, x in per.items()}
        res["trades"] = rows if v == VARIANTS[0] else []
        results.append(res)
    return {"created": now_utc.strftime("%Y-%m-%dT%H:%M:%SZ"), "first_day": dates[0], "last_day": dates[-1],
            "split_at": mid, "days": len(dates), "symbols": sorted(data), "errors": errors,
            "settings": {"slippage_each_way": SLIP, "control_draws": CONTROL_DRAWS, "seed": SEED,
                         "pass_edge_R": PASS_EDGE, "min_trades_per_half": MIN_TRADES},
            "results": results}


def vname(v):
    if v["cutoff"] == "15:55":
        return "Pack's own version (fills at the signal close, no costs)"
    return "stop %s · target %gR · entries until %s" % ("range middle" if v["stop"] == "or_mid" else "range low",
                                                         v["target_r"], v["cutoff"])


def report(doc):
    L = ["ORB backtest (opening-range breakout, long only), %s to %s, %d trading days, split at %s"
         % (doc["first_day"], doc["last_day"], doc["days"], doc["split_at"]),
         "%d symbols. Entry at the next bar's open, 0.05%% slippage each way, flat by 3:55 PM." % len(doc["symbols"]),
         "R = profit in units of the risk per trade (risk $50 a trade: +0.10R = +$5 a trade on average).", ""]
    for g, title in (("stocks", "STOCKS"), ("crypto", "CRYPTO (BTC, ETH, SOL during US market hours)")):
        L.append(title)
        for res in doc["results"]:
            G = res["groups"][g]
            a = G["all"]
            if not a["n"]:
                L.append("  %s: no trades" % vname(res["variant"]))
                continue
            line = "  %s: %d trades, %d%% winners, avg %+.3fR" % (vname(res["variant"]), a["n"],
                                                                 round(100 * a["wins"] / a["n"]), a["avg_R"])
            if "control_R" in a:
                line += " (random-day control %+.3fR, edge %+.3fR)" % (a["control_R"], a["edge"])
                e, l = G["early"], G["late"]
                if e["n"] and l["n"]:
                    line += " · halves %+.3fR / %+.3fR" % (e["avg_R"], l["avg_R"])
                line += " · %s" % ("PASSES" if G.get("passes") else "fails")
            L.append(line)
        L.append("")
    best = [(res, g) for res in doc["results"] if res["real"] for g in ("stocks", "crypto") if res["groups"][g].get("passes")]
    if best:
        L.append("Passing variants: " + "; ".join("%s (%s)" % (vname(r["variant"]), g) for r, g in best))
    else:
        L.append("No variant passed: none made money AND beat its random-day control in both halves.")
    if doc["errors"]:
        L.append("Skipped: " + ", ".join("%s (%s)" % kv for kv in sorted(doc["errors"].items())))
    L.append("Not financial advice. 60 days of 5-minute data is a first look, not a promise.")
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--offline", help="folder of saved <SYM>-60d5m.json(.gz) files instead of Yahoo")
    ap.add_argument("--out", default=".", help="where to write the report and the cache")
    ap.add_argument("--symbols", help="comma-separated list instead of the default watchlist")
    ap.add_argument("--before", help="only sessions before this date (YYYY-MM-DD); default today (ET)")
    a = ap.parse_args(argv)
    syms = a.symbols.split(",") if a.symbols else STOCKS + CRYPTO
    cache = None if a.offline else os.path.join(a.out, "bars")
    doc = run(syms, offline=a.offline, cache=cache, before=a.before)
    stamp = datetime.datetime.utcnow().strftime("%Y%m%d")
    os.makedirs(a.out, exist_ok=True)
    txt = report(doc)
    with open(os.path.join(a.out, "orb_backtest_%s.txt" % stamp), "w") as f:
        f.write(txt + "\n")
    with open(os.path.join(a.out, "orb_backtest_%s.json" % stamp), "w") as f:
        json.dump(doc, f, indent=1, default=float)
    print("\n" + txt)


if __name__ == "__main__":
    main()
