#!/usr/bin/env python3
"""Stress test for the crypto setups that passed the daily-setup backtest (Dec 20 2026):
the 20-day closing-high breakout and the bull flag on BTC, ETH and SOL, held 5, 10 or 20 days.

Rules fixed in advance (Dec 20 2026, after the swing results and before this check was run). A setup and
holding period is READY FOR PAPER only if ALL of these hold:

  1 One decision per day  The three coins often break out on the same day, so trades are grouped by signal
                          date into one equal-weight "basket" trade. Basket edge over random days must be
                          >= +0.25 % in BOTH halves (before / from 2023-01-01), with >= 30 signal days per half.
  2 Higher costs          At 0.6 % each way (retail exchange fees) the average trade still makes money in BOTH halves.
  3 Beyond our trend rule  On days BTC closes above its 50-day average (the bot's /trend HOLD state), the setup
                          must still beat random days that are ALSO in that state by >= +0.25 %. Otherwise it
                          is just the trend rule we already run.
  4 Not fragile           Every neighboring setting keeps a positive edge: breakout over 15 or 25 days instead
                          of 20; bull flag with a prior run of 8 % or 12 % instead of 10 %, or a flag range of
                          4 % or 6 % instead of 5 %.
  5 Most years            Positive edge in at least 60 % of the calendar years with trades.

Same trade mechanics as swing_backtest_20261220.py: buy the next day's open, sell the close after the holding
period, no stop, one trade at a time per coin, setup and holding period, 20 random-day controls per trade.

Usage:
  python3 crypto_momentum_check_20261220.py --offline ~/trading/stockdesk_out/daily --out ~/trading/stockdesk_out
  (without --offline it downloads the three coins' daily bars from Yahoo)
Not financial advice.
"""
import argparse
import datetime
import json
import os
import random
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import swing_backtest_20261220 as SB  # noqa: E402

COINS = SB.CRYPTO
SETUPS = ("breakout_20d", "bull_flag")
HOLDS = SB.HOLDS
BASE_SLIP = SB.SLIP["crypto"]          # 0.25 % each way
HIGH_SLIP = 0.006                      # 0.6 % each way
PASS_EDGE = SB.PASS_EDGE               # 0.25 %
MIN_DAYS = 30
YEAR_SHARE = 0.6
TREND_DAYS = 50
DEFAULT = {"breakout_20d": {"n": 20}, "bull_flag": {"run": 0.10, "rng": 0.05}}
NEIGHBORS = {"breakout_20d": [{"n": 15}, {"n": 25}],
             "bull_flag": [{"run": 0.08, "rng": 0.05}, {"run": 0.12, "rng": 0.05},
                           {"run": 0.10, "rng": 0.04}, {"run": 0.10, "rng": 0.06}]}


def fires(c, t, setup, p):
    """The pack's definitions (trader-scanner find_setups) with adjustable settings, signal at close t."""
    if setup == "breakout_20d":
        n = p["n"]
        return t >= n and c[t] > max(c[t - n:t])
    if t < 15:
        return False
    run = c[t - 5] / c[t - 15] - 1
    rng5 = (max(c[t - 4:t + 1]) - min(c[t - 4:t + 1])) / c[t]
    return run > p["run"] and rng5 < p["rng"]


def btc_hold_days(btc):
    """{date: True if BTC's close is above its 50-day average} (the bot's /trend HOLD state)."""
    out, closes = {}, [b[2] for b in btc]
    for i in range(TREND_DAYS - 1, len(btc)):
        out[btc[i][0]] = closes[i] > sum(closes[i - TREND_DAYS + 1:i + 1]) / TREND_DAYS
    return out


def trades(sym, bars, setup, p, hold, slip, rng, hold_days=None, trend_only=False):
    """One trade at a time. Controls: 20 random days of the same coin (in the BTC HOLD state when trend_only)."""
    c = [b[2] for b in bars]
    start = SB.LOOKBACK - 1
    valid = [u for u in range(start, len(bars) - hold)
             if not trend_only or hold_days.get(bars[u][0])]
    out, busy = [], -1
    for t in range(start, len(bars) - hold):
        if t <= busy or not fires(c, t, setup, p):
            continue
        if trend_only and not hold_days.get(bars[t][0]):
            continue
        busy = t + hold
        ctl = [SB.trade_return(bars, u, hold, slip) for u in (rng.choice(valid) for _ in range(SB.CONTROL_DRAWS))
               if u != t] if valid else []
        out.append({"sym": sym, "date": bars[t][0], "ret": SB.trade_return(bars, t, hold, slip),
                    "control": statistics.mean(ctl) if ctl else None})
    return out


def half(d):
    return "early" if d < SB.SPLIT else "late"


def edge(rows):
    rows = [r for r in rows if r["control"] is not None]
    return statistics.mean(r["ret"] - r["control"] for r in rows) if rows else None


def basket(rows):
    """Group trades by signal date: one equal-weight decision per day."""
    by = {}
    for r in rows:
        by.setdefault(r["date"], []).append(r)
    out = []
    for d, rs in sorted(by.items()):
        cs = [r["control"] for r in rs if r["control"] is not None]
        out.append({"date": d, "ret": statistics.mean(r["ret"] for r in rs),
                    "control": statistics.mean(cs) if cs else None})
    return out


def check(data, seed=SB.SEED):
    hold_days = btc_hold_days(data["BTC-USD"]) if "BTC-USD" in data else {}
    table = []
    for setup in SETUPS:
        for hold in HOLDS:
            rng = random.Random(seed)
            run = lambda p, slip, **kw: [r for s, b in data.items() for r in trades(s, b, setup, p, hold, slip, rng, **kw)]
            base = run(DEFAULT[setup], BASE_SLIP)
            hi = run(DEFAULT[setup], HIGH_SLIP)
            trend = run(DEFAULT[setup], BASE_SLIP, hold_days=hold_days, trend_only=True)
            bk = basket(base)
            res = {"setup": setup, "hold": hold, "trades": len(base), "edge_all": edge(base)}
            # 1 one decision per day
            res["basket"] = {h: {"days": len([r for r in bk if half(r["date"]) == h]),
                                 "edge": edge([r for r in bk if half(r["date"]) == h])} for h in ("early", "late")}
            ok1 = all(res["basket"][h]["days"] >= MIN_DAYS and (res["basket"][h]["edge"] or -1) >= PASS_EDGE
                      for h in ("early", "late"))
            # 2 higher costs
            res["high_cost_avg"] = {h: statistics.mean([r["ret"] for r in hi if half(r["date"]) == h] or [float("nan")])
                                    for h in ("early", "late")}
            ok2 = all(res["high_cost_avg"][h] > 0 for h in ("early", "late"))
            # 3 beyond the trend rule
            res["trend"] = {"trades": len(trend), "edge": edge(trend)}
            ok3 = res["trend"]["trades"] >= MIN_DAYS and (res["trend"]["edge"] or -1) >= PASS_EDGE
            # 4 neighbors
            res["neighbors"] = [{"settings": p, "edge": edge(run(p, BASE_SLIP))} for p in NEIGHBORS[setup]]
            ok4 = all((n["edge"] or -1) > 0 for n in res["neighbors"])
            # 5 years
            years = {}
            for r in bk:
                years.setdefault(r["date"][:4], []).append(r)
            res["years"] = {y: edge(rs) for y, rs in sorted(years.items())}
            pos = sum(1 for v in res["years"].values() if v is not None and v > 0)
            ok5 = bool(years) and pos >= YEAR_SHARE * len(years)
            res["checks"] = {"one_decision_per_day": ok1, "higher_costs": ok2, "beyond_trend_rule": ok3,
                             "not_fragile": ok4, "most_years": ok5}
            res["ready_for_paper"] = all(res["checks"].values())
            table.append(res)
    return table


def pc(x):
    return "n/a" if x is None or x != x else "%+.2f%%" % (100 * x)


def report(table, spans):
    names = {"breakout_20d": "20-day breakout", "bull_flag": "Bull flag"}
    L = ["Crypto momentum stress test (BTC, ETH, SOL daily; %s)" %
         ", ".join("%s %s to %s" % (s, a, b) for s, (a, b, _) in sorted(spans.items())),
         "Ready for paper only if all 5 checks pass: one decision per day, 0.6% costs, beyond the trend rule,"
         " neighbors, most years.", ""]
    for r in table:
        ck = r["checks"]
        L.append("%s, %d days: %d trades, edge %s · %s" % (names[r["setup"]], r["hold"], r["trades"], pc(r["edge_all"]),
                                                         "READY FOR PAPER" if r["ready_for_paper"] else "not ready"))
        b = r["basket"]
        L.append("  1 one decision per day: %d / %d signal days, edge %s / %s · %s"
                 % (b["early"]["days"], b["late"]["days"], pc(b["early"]["edge"]), pc(b["late"]["edge"]),
                    "ok" if ck["one_decision_per_day"] else "FAIL"))
        L.append("  2 at 0.6%% costs: avg %s / %s · %s" % (pc(r["high_cost_avg"]["early"]), pc(r["high_cost_avg"]["late"]),
                                                         "ok" if ck["higher_costs"] else "FAIL"))
        L.append("  3 beyond the trend rule (BTC above its 50-day average): %d trades, edge %s · %s"
                 % (r["trend"]["trades"], pc(r["trend"]["edge"]), "ok" if ck["beyond_trend_rule"] else "FAIL"))
        L.append("  4 neighbors: %s · %s" % (", ".join("%s %s" % (
            "/".join("%s=%s" % kv for kv in n["settings"].items()), pc(n["edge"])) for n in r["neighbors"]),
            "ok" if ck["not_fragile"] else "FAIL"))
        yrs = r["years"]
        L.append("  5 years with a positive edge: %d of %d (%s) · %s" % (
            sum(1 for v in yrs.values() if v is not None and v > 0), len(yrs),
            " ".join("%s %s" % (y[2:], pc(v)) for y, v in yrs.items()), "ok" if ck["most_years"] else "FAIL"))
        L.append("")
    ready = [r for r in table if r["ready_for_paper"]]
    L.append("Ready for paper: " + ("; ".join("%s, %d days" % (names[r["setup"]], r["hold"]) for r in ready)
                                    if ready else "none."))
    L.append("Not financial advice. A pass means 'worth paper trading', not 'will make money'.")
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--offline", help="folder with BTC-USD/ETH-USD/SOL-USD-10y1d.json.gz from the swing backtest")
    ap.add_argument("--out", default=".", help="where to write the report")
    a = ap.parse_args(argv)
    data = {s: SB.load(s, a.offline, None) for s in COINS}
    table = check(data)
    spans = {s: (b[0][0], b[-1][0], len(b)) for s, b in data.items()}
    txt = report(table, spans)
    os.makedirs(a.out, exist_ok=True)
    stamp = datetime.datetime.utcnow().strftime("%Y%m%d")
    with open(os.path.join(a.out, "crypto_momentum_check_%s.txt" % stamp), "w") as f:
        f.write(txt + "\n")
    with open(os.path.join(a.out, "crypto_momentum_check_%s.json" % stamp), "w") as f:
        json.dump({"spans": spans, "table": table}, f, indent=1, default=float)
    print("\n" + txt)


if __name__ == "__main__":
    main()
