#!/usr/bin/env python3
"""Order-flow backtest for BTC, ETH and SOL: does "who's in control, buyers or sellers" predict the next days?

Data: Binance's free public daily candles (data.binance.vision, spot BTCUSDT / ETHUSDT / SOLUSDT, monthly files
since 2017-08 / 2020-08). Each day includes the "taker buy" volume: coins bought by buyers who paid the asking
price instead of waiting. BUY PRESSURE = taker-buy volume / total volume. Each day is ranked against the previous
90 days of the same coin (0 = the most seller-driven day in 3 months, 100 = the most buyer-driven).

Rules fixed in advance (Dec 27 2026), before any results were seen:

  A  Buy pressure alone   A1 strong buyers: rank >= 80.   A2 strong sellers: rank <= 20.
                          Buy the next day's open, sell the close after 5, 10 or 20 days.
  B  As a filter          The two crypto setups that passed the Dec 20 daily-setup test (20-day breakout,
                          bull flag; the day-trader-skill scanner's definitions), taken ONLY when buyers were in
                          control on the signal day (rank >= 50), compared with the same setup taken every time.
  Mechanics  next-day open entry, no stop, one trade at a time per coin, signal and holding period;
             0.25 % costs each way (and the 0.6 % retail-fee check); 20 random-day controls per trade.
  Pass (A)   one decision per day (same-day signals on the 3 coins count once); beats random days by
             >= +0.25 % a trade in BOTH halves (before / from 2023-01-01), >= 30 signal days per half;
             still makes money at 0.6 % costs in both halves.
  Pass (B)   the same, AND the filtered setup beats the unfiltered setup by >= +0.25 % a trade in both halves.

Usage (needs internet access to data.binance.vision, e.g. on the VPS):
  python3 orderflow_backtest_20261227.py --out ~/trading/stockdesk_out        # downloads ~300 small files once
  python3 orderflow_backtest_20261227.py --offline ~/trading/stockdesk_out/binance --out ~/trading/stockdesk_out
Not financial advice.
"""
import argparse
import csv
import datetime
import io
import json
import os
import random
import statistics
import sys
import time
import urllib.error
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import crypto_momentum_check_20261220 as CM  # noqa: E402
import swing_backtest_20261220 as SB  # noqa: E402

COINS = {"BTCUSDT": "BTC", "ETHUSDT": "ETH", "SOLUSDT": "SOL"}
FIRST_MONTH = (2017, 8)
BASE = "https://data.binance.vision/data/spot/monthly/klines/%s/1d/%s-1d-%04d-%02d.zip"
UA = "Mozilla/5.0 (cyd-orderflow-backtest; paper research)"
RANK_DAYS = 90
HOLDS = (5, 10, 20)
SLIP, HIGH_SLIP = 0.0025, 0.006
PASS_EDGE, MIN_DAYS = 0.0025, 30
CONTROL_DRAWS, SEED, SPLIT = 20, 19, "2023-01-01"
SHUFFLES = 20                  # luck check: rerun with buy pressure shuffled at random this many times
LUCK_SHARE = 0.10              # a passing row that also passes in >= 10 % of shuffles is flagged "could be luck"
SIGNALS_A = {"strong_buyers": lambda r: r >= 80, "strong_sellers": lambda r: r <= 20}
SETUPS_B = ("breakout_20d", "bull_flag")


# ---------------------------------------------------------------- data

def months(until):
    y, m = FIRST_MONTH
    while (y, m) <= until:
        yield y, m
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)


def last_complete_month(today=None):
    today = today or datetime.datetime.utcnow().date()
    first = today.replace(day=1)
    prev = first - datetime.timedelta(days=1)
    return prev.year, prev.month


def parse_zip(blob):
    """Binance klines zip -> {date: (open, close, volume, taker_buy_volume)}. Times are milliseconds before 2025
    and microseconds from 2025 (Binance's note); a header row, if any, is skipped."""
    out = {}
    with zipfile.ZipFile(io.BytesIO(blob)) as z:
        for name in z.namelist():
            text = z.read(name).decode("utf-8", "replace")
            for row in csv.reader(io.StringIO(text)):
                if len(row) < 10 or not row[0].strip().isdigit():
                    continue
                t = int(row[0])
                sec = t / 1e6 if t > 1e14 else t / 1e3
                d = datetime.datetime.utcfromtimestamp(sec).date().isoformat()
                o, c, v, tb = float(row[1]), float(row[4]), float(row[5]), float(row[9])
                if o > 0 and c > 0 and v > 0:
                    out[d] = (o, c, v, tb)
    return out


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None                         # month before the coin was listed
            if attempt == 2:
                raise
        except (urllib.error.URLError, OSError):
            if attempt == 2:
                raise
        time.sleep(2 + 3 * attempt)


def load(sym, offline=None, cache=None, until=None):
    """[(date, open, close, buy_pressure)] oldest first, complete days only."""
    until = until or last_complete_month()
    days = {}
    for y, m in months(until):
        fn = "%s-1d-%04d-%02d.zip" % (sym, y, m)
        if offline:
            p = os.path.join(offline, fn)
            if not os.path.exists(p):
                continue
            with open(p, "rb") as f:
                blob = f.read()
        else:
            blob = fetch(BASE % (sym, sym, y, m))
            if blob is None:
                continue
            if cache:
                os.makedirs(cache, exist_ok=True)
                with open(os.path.join(cache, fn), "wb") as f:
                    f.write(blob)
            time.sleep(0.2)
        days.update(parse_zip(blob))
    return [(d, o, c, tb / v) for d, (o, c, v, tb) in sorted(days.items())]


# ---------------------------------------------------------------- the test

def ranks(bars):
    """Rank of each day's buy pressure among the previous RANK_DAYS days (0-100); None for the first days."""
    bp = [b[3] for b in bars]
    out = [None] * len(bars)
    for t in range(RANK_DAYS, len(bars)):
        prev = bp[t - RANK_DAYS:t]
        out[t] = 100.0 * sum(1 for x in prev if x < bp[t]) / RANK_DAYS
    return out


def run_signal(coin, bars, take, hold, slip, rng):
    """One trade at a time; `take(t)` decides whether day t's close is a signal."""
    start = max(SB.LOOKBACK - 1, RANK_DAYS)
    valid = list(range(start, len(bars) - hold))
    out, busy = [], -1
    for t in valid:
        if t <= busy or not take(t):
            continue
        busy = t + hold
        ctl = [SB.trade_return(bars, u, hold, slip) for u in (rng.choice(valid) for _ in range(CONTROL_DRAWS)) if u != t]
        out.append({"coin": coin, "date": bars[t][0], "ret": SB.trade_return(bars, t, hold, slip),
                    "control": statistics.mean(ctl) if ctl else None})
    return out


def score(rows, rows_hi):
    """Basket (one decision per day) edge and days per half, plus the 0.6 %-cost average per half."""
    bk = CM.basket(rows)
    res = {}
    for h in ("early", "late"):
        b = [r for r in bk if CM.half(r["date"]) == h]
        hi = [r["ret"] for r in rows_hi if CM.half(r["date"]) == h]
        res[h] = {"days": len(b), "edge": CM.edge(b), "avg": statistics.mean([r["ret"] for r in b]) if b else None,
                  "avg_high_cost": statistics.mean(hi) if hi else None}
    res["passes"] = all(res[h]["days"] >= MIN_DAYS and (res[h]["edge"] or -1) >= PASS_EDGE
                        and (res[h]["avg_high_cost"] or -1) > 0 for h in ("early", "late"))
    return res


def run(data, seed=SEED):
    rk = {c: ranks(b) for c, b in data.items()}
    closes = {c: [x[2] for x in b] for c, b in data.items()}
    table = []
    for hold in HOLDS:
        for name, rule in SIGNALS_A.items():
            rng = random.Random(seed)
            rows = [r for c, b in data.items() for r in run_signal(c, b, lambda t, c=c: rk[c][t] is not None and rule(rk[c][t]), hold, SLIP, rng)]
            hi = [r for c, b in data.items() for r in run_signal(c, b, lambda t, c=c: rk[c][t] is not None and rule(rk[c][t]), hold, HIGH_SLIP, rng)]
            table.append({"test": "A", "signal": name, "hold": hold, "trades": len(rows), **score(rows, hi)})
        for setup in SETUPS_B:
            p = CM.DEFAULT[setup]
            res = {}
            for label, need_buyers in (("every_time", False), ("buyers_in_control", True)):
                rng = random.Random(seed)
                take = lambda t, c, nb=need_buyers: CM.fires(closes[c], t, setup, p) and (
                    not nb or (rk[c][t] is not None and rk[c][t] >= 50))
                rows = [r for c, b in data.items() for r in run_signal(c, b, lambda t, c=c: take(t, c), hold, SLIP, rng)]
                hi = [r for c, b in data.items() for r in run_signal(c, b, lambda t, c=c: take(t, c), hold, HIGH_SLIP, rng)]
                res[label] = {"trades": len(rows), **score(rows, hi)}
            f, a = res["buyers_in_control"], res["every_time"]
            gain = {h: ((f[h]["avg"] or 0) - (a[h]["avg"] or 0)) if f[h]["days"] and a[h]["days"] else None
                    for h in ("early", "late")}
            res["filter_gain"] = gain
            res["passes"] = f["passes"] and all(g is not None and g >= PASS_EDGE for g in gain.values())
            table.append({"test": "B", "setup": setup, "hold": hold, **res})
    return table


def row_key(r):
    return (r["test"], r.get("signal") or r.get("setup"), r["hold"])


def luck_check(data, n=SHUFFLES, seed=SEED):
    """Rerun everything with each coin's buy pressure shuffled across its days (prices untouched): any pass is luck.
    Returns how many rows passed in each shuffle, and how often each row passed."""
    rng = random.Random(seed + 1)
    per_run, per_row = [], {}
    for _ in range(n):
        shuffled = {}
        for c, bars in data.items():
            bp = [b[3] for b in bars]
            rng.shuffle(bp)
            shuffled[c] = [(b[0], b[1], b[2], x) for b, x in zip(bars, bp)]
        table = run(shuffled)
        per_run.append(sum(1 for r in table if r["passes"]))
        for r in table:
            per_row[row_key(r)] = per_row.get(row_key(r), 0) + (1 if r["passes"] else 0)
    return {"shuffles": n, "passes_per_shuffle": per_run, "row_pass_share": {"|".join(map(str, k)): v / n
                                                                              for k, v in per_row.items()}}


def pc(x):
    return "n/a" if x is None else "%+.2f%%" % (100 * x)


def report(table, spans, luck=None):
    L = ["Order-flow backtest: Binance daily buy pressure on BTC, ETH, SOL (%s)" %
         ", ".join("%s %s to %s" % (COINS[s], a, b) for s, (a, b, _) in sorted(spans.items())),
         "Buy pressure = share of each day's volume bought by buyers who paid the asking price, ranked against the "
         "previous 90 days.",
         "Pass = beats random days by >= +0.25%% a trade in both halves (before / from %s) counting same-day signals "
         "once, >= 30 signal days per half, and still profitable at 0.6%% costs." % SPLIT, "",
         "A. BUY PRESSURE ALONE"]
    names = {"strong_buyers": "Strong buyers (rank 80+)", "strong_sellers": "Strong sellers (rank 20 or less)",
             "breakout_20d": "20-day breakout", "bull_flag": "Bull flag"}
    for r in [x for x in table if x["test"] == "A"]:
        e, l = r["early"], r["late"]
        L.append("  %s, %d days: %d trades · %d / %d signal days · edge %s / %s · at 0.6%% costs %s / %s · %s" % (
            names[r["signal"]], r["hold"], r["trades"], e["days"], l["days"], pc(e["edge"]), pc(l["edge"]),
            pc(e["avg_high_cost"]), pc(l["avg_high_cost"]), "PASSES" if r["passes"] else "fails"))
    L += ["", "B. AS A FILTER ON THE SETUPS THAT PASSED ON DEC 20 (take the setup only when buyers are in control)"]
    for r in [x for x in table if x["test"] == "B"]:
        f, a, g = r["buyers_in_control"], r["every_time"], r["filter_gain"]
        L.append("  %s, %d days: every time %s / %s edge (%d trades) · buyers in control %s / %s edge (%d trades) · "
                 "filter adds %s / %s · %s" % (
                     names[r["setup"]], r["hold"], pc(a["early"]["edge"]), pc(a["late"]["edge"]), a["trades"],
                     pc(f["early"]["edge"]), pc(f["late"]["edge"]), f["trades"], pc(g["early"]), pc(g["late"]),
                     "PASSES" if r["passes"] else "fails"))
    ok = [r for r in table if r["passes"]]
    if luck:
        ppr = luck["passes_per_shuffle"]
        L += ["", "LUCK CHECK: with buy pressure shuffled at random %d times, %.1f rows passed on average (most: %d). "
              "Real data: %d rows." % (luck["shuffles"], statistics.mean(ppr), max(ppr), len(ok))]
        for r in ok:
            share = luck["row_pass_share"].get("|".join(map(str, row_key(r))), 0)
            L.append("  %s, %d days also passed in %d%% of shuffles%s" % (
                names[r.get("signal") or r.get("setup")], r["hold"], round(100 * share),
                " — could be luck" if share >= LUCK_SHARE else ""))
        beats = len(ok) > max(ppr)
        L.append("VERDICT: " + ("real data passed more rows than ANY shuffled run, so this is stronger than luck."
                                if beats else "real data passed no more rows than shuffled (random) data can, so "
                                "treat every pass above as luck until paper trading says otherwise."))
    L += ["", "Passing: " + ("; ".join(
        "%s, %d days" % (names[r.get("signal") or r.get("setup")] + ("" if r["test"] == "A" else " + buyers in control"),
                         r["hold"]) for r in ok) if ok else "none."),
          "Not financial advice. A pass means 'worth paper trading', not 'will make money'."]
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--offline", help="folder of saved Binance monthly zip files")
    ap.add_argument("--out", default=".", help="where to write the report and the download cache")
    a = ap.parse_args(argv)
    cache = None if a.offline else os.path.join(a.out, "binance")
    data = {}
    for sym in COINS:
        bars = load(sym, a.offline, cache)
        print("  %s: %d days (%s to %s)" % (sym, len(bars), bars[0][0] if bars else "-", bars[-1][0] if bars else "-"))
        if len(bars) > RANK_DAYS + 60:
            data[sym] = bars
    if not data:
        raise SystemExit("no data")
    table = run(data)
    print("  Luck check: %d reruns with shuffled buy pressure..." % SHUFFLES)
    luck = luck_check(data)
    spans = {s: (b[0][0], b[-1][0], len(b)) for s, b in data.items()}
    txt = report(table, spans, luck)
    os.makedirs(a.out, exist_ok=True)
    stamp = datetime.datetime.utcnow().strftime("%Y%m%d")
    with open(os.path.join(a.out, "orderflow_backtest_%s.txt" % stamp), "w") as f:
        f.write(txt + "\n")
    with open(os.path.join(a.out, "orderflow_backtest_%s.json" % stamp), "w") as f:
        json.dump({"spans": spans, "table": table, "luck": luck}, f, indent=1, default=float)
    print("\n" + txt)


if __name__ == "__main__":
    main()
