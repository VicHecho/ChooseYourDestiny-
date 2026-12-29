#!/usr/bin/env python3
"""Astro + holiday luck check on 10 years of the crypto setups that passed the Dec 29 stress test.

Question (Vic, Dec 29 2026): is there anything in the sky or the holiday calendar that makes our momentum trades
better or worse, beyond luck? The live bot tags every trade with the same data, but 3 months of paper is ~35
trades: too few. History has ~1,170 trades, so test there first.

Rules fixed in advance (Dec 29 2026), before any results were seen:

  Trades     The four READY rows: 20-day breakout held 5, 10 and 20 days; bull flag held 5 days. BTC, ETH, SOL daily
             (the same Yahoo cache as the stress test). Mechanics exactly as crypto_momentum_check_20261220.py:
             buy the next day's open, sell the close after the holding period, no stop, one trade at a time per coin,
             0.25 % costs each way, 20 random-day controls per trade (edge = return minus its controls' average).
  Tags       Taken at 00:00 UTC of the entry day with the bot's own code (whalebot astro_tags, holiday_tag), exactly
             what the live desk records: moon phase (8), moon sign (12), day ruler (7), Mercury retrograde,
             Venus retrograde, Moon aspect to Mars / Jupiter / Venus (conjunction, square, opposition, trine,
             sextile; within 5 degrees), holiday window (3 days either side), holiday run-up (1-3 days before),
             just after a holiday (1-3 days after).
  Filters    For every row and every condition, two filters: ONLY take the trade when the condition is true, and
             SKIP the trade when it is true. (Retrograde and holiday conditions are yes/no, so their "only" and
             "skip" already cover the opposite case.)
  Pass       The kept trades beat random days by at least +0.25 % a trade MORE than the row taken every time, in
             BOTH halves (before / from 2023-01-01), with at least 20 kept trades in each half, and the kept trades
             still make money at 0.6 % costs each way in both halves.
  Luck check Testing ~380 filters finds some "passes" by chance. So the whole test is rerun on 100 fake calendars.
             Fast-cycle tags (moon phase, moon sign, day ruler, Moon aspects) are shuffled between the trades' entry
             days (trades on the same day keep sharing a tag); moving dates would only rename those groups (every
             Tuesday stays together under another name), so shuffling is the fair fake for them. Slow tags
             (Mercury and Venus retrograde, holiday windows) last for days or weeks, so they keep their real
             shape and are instead moved by the same random number of days for every trade (30 to 1,500, either
             direction), never by a shift that lines up with their cycle (25 days from Mercury's 115.88-day and
             45 days from Venus's 583.92-day retrograde cycle, 10 days from a whole number of years).
  Verdict    Something is worth paper-testing ONLY if the real data passes more filters than 95 of the 100 fake
             calendars, and then only the filters that passed in at most 5 of the 100 fake calendars.
             Otherwise every pass is treated as luck.

Usage (on the VPS, with the stress test's cache):
  python3 astro_luck_check_20261229.py --offline ~/trading/stockdesk_out/daily --out ~/trading/stockdesk_out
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
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "whalebot")))
import crypto_momentum_check_20261220 as CM  # noqa: E402
import swing_backtest_20261220 as SB  # noqa: E402
import whalebot_20261120 as W  # noqa: E402

ROWS = (("breakout_20d", 5), ("breakout_20d", 10), ("breakout_20d", 20), ("bull_flag", 5))
NAMES = {"breakout_20d": "20-day breakout", "bull_flag": "Bull flag"}
BASE_SLIP, HIGH_SLIP = CM.BASE_SLIP, CM.HIGH_SLIP
PASS_EDGE = 0.0025
MIN_KEPT = 20
SHIFTS = 100
SHIFT_MIN, SHIFT_MAX = 30, 1500
LUCK_PCTL = 0.95
ROW_LUCK = 0.05
SEED = 29
LAT, LON, TZ = 40.7069, -74.0113, "America/New_York"    # the bot's defaults
HAS_HOLIDAYS = hasattr(W, "holiday_tag")


def conditions():
    """[(key, label, test(tags) -> bool)] fixed list, in report order."""
    out = []
    for v in ("New Moon", "Waxing Crescent", "First Quarter", "Waxing Gibbous", "Full Moon", "Waning Gibbous",
              "Last Quarter", "Waning Crescent"):
        out.append(("moon_phase=" + v, "Moon phase " + v, lambda t, v=v: t["moon_phase"] == v))
    for v in W.SIGNS:
        out.append(("moon_sign=" + v, "Moon in " + v, lambda t, v=v: t["moon_sign"] == v))
    for v in ("Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"):
        out.append(("day_ruler=" + v, v + " day", lambda t, v=v: t["day_ruler"] == v))
    out.append(("mercury_rx", "Mercury retrograde", lambda t: bool(t["mercury_rx"])))
    out.append(("venus_rx", "Venus retrograde", lambda t: bool(t["venus_rx"])))
    for planet in ("mars", "jupiter", "venus"):
        for asp in ("conjunction", "square", "opposition", "trine", "sextile"):
            out.append(("moon_%s=%s" % (planet, asp), "Moon %s %s" % (asp, planet.title()),
                        lambda t, k="moon_" + planet, a=asp: (t.get(k) or "").startswith(a)))
    if HAS_HOLIDAYS:
        out.append(("holiday", "Holiday window", lambda t: bool(t.get("holiday"))))
        out.append(("holiday_runup", "Holiday run-up (1-3 days before)",
                    lambda t: bool(t.get("holiday")) and (t.get("holiday_day") or 0) < 0))
        out.append(("holiday_after", "Just after a holiday (1-3 days)",
                    lambda t: bool(t.get("holiday")) and (t.get("holiday_day") or 0) > 0))
    return out


def tags_for(day):
    """Bot tags for an entry day 'YYYY-MM-DD' at 00:00 UTC (holiday by the UTC date, as the live desk does)."""
    ts = datetime.datetime.fromisoformat(day + "T00:00:00+00:00").timestamp()
    t = W.astro_tags(ts, LAT, LON, TZ)
    if HAS_HOLIDAYS:
        t["holiday"], t["holiday_day"] = W.holiday_tag(day)
    return t


CYCLES = ((115.88, 25), (583.92, 45), (365.2425, 10))
FAST = ("moon_phase", "moon_sign", "day_ruler", "moon_mars", "moon_jupiter", "moon_venus")
SLOW = ("mercury_rx", "venus_rx", "holiday", "holiday_day")


def lines_up(s):
    """True if a shift of s days would keep the slow tags (retrogrades, holidays) roughly where they are."""
    for period, gap in CYCLES:
        r = abs(s) % period
        if min(r, period - r) < gap:
            return True
    return False


def entry_day(signal_day):
    return (datetime.date.fromisoformat(signal_day) + datetime.timedelta(days=1)).isoformat()


def high_cost(ret):
    """Return of the same trade at 0.6 % costs each way instead of 0.25 %."""
    return (1 + ret) * (1 - HIGH_SLIP) / (1 - BASE_SLIP) * (1 + BASE_SLIP) / (1 + HIGH_SLIP) - 1


def collect(data):
    """{row: [trade]} with entry day, return, control and half, for the four rows."""
    rng = random.Random(SEED)
    out = {}
    for setup, hold in ROWS:
        rows = []
        for sym in CM.COINS:
            for t in CM.trades(sym, data[sym], setup, CM.DEFAULT[setup], hold, BASE_SLIP, rng):
                if t["control"] is None:
                    continue
                rows.append(dict(t, entry=entry_day(t["date"]), half=CM.half(t["date"])))
        out[(setup, hold)] = rows
    return out


def _stats(rows):
    by = {}
    for h in ("early", "late"):
        rs = [r for r in rows if r["half"] == h]
        by[h] = {"n": len(rs),
                 "edge": statistics.mean(r["ret"] - r["control"] for r in rs) if rs else None,
                 "high": statistics.mean(high_cost(r["ret"]) for r in rs) if rs else None}
    return by


def evaluate(trades, tag, conds):
    """All filters on all rows; tag(day) gives the tags used for an entry day. Returns {test_id: result}."""
    res = {}
    for row, rows in trades.items():
        base = _stats(rows)
        flags = [[c[2](tag(r["entry"])) for c in conds] for r in rows]
        for ci, (key, label, _) in enumerate(conds):
            for mode in ("only", "skip"):
                kept = [r for r, f in zip(rows, flags) if f[ci] == (mode == "only")]
                st = _stats(kept)
                ok = all(st[h]["n"] >= MIN_KEPT and st[h]["edge"] is not None and base[h]["edge"] is not None
                         and st[h]["edge"] - base[h]["edge"] >= PASS_EDGE and st[h]["high"] > 0
                         for h in ("early", "late"))
                res["%s|%d|%s|%s" % (row[0], row[1], mode, key)] = {
                    "row": row, "mode": mode, "key": key, "label": label, "pass": ok,
                    "kept": {h: st[h]["n"] for h in st},
                    "gain": {h: (st[h]["edge"] - base[h]["edge"]) if st[h]["edge"] is not None and base[h]["edge"]
                             is not None else None for h in st}}
    return res


def run(trades, tagger=tags_for, shifts=SHIFTS, log=print):
    conds = conditions()
    days = sorted({r["entry"] for rows in trades.values() for r in rows})
    real_tags = {d: tagger(d) for d in days}
    real = evaluate(trades, real_tags.__getitem__, conds)
    rng = random.Random(SEED + 1)
    usable = [s for s in range(SHIFT_MIN, SHIFT_MAX + 1) if not lines_up(s)]
    pool = rng.sample(usable + [-s for s in usable], min(shifts, 2 * len(usable)))   # different fake calendars
    shift_counts, per_test = [], {k: 0 for k in real}
    for i, s in enumerate(pool):
        partner = dict(zip(days, rng.sample(days, len(days))))           # fast tags: shuffled between entry days
        slow = {}

        def tag(day, s=s, partner=partner, slow=slow):
            if day not in slow:
                d2 = (datetime.date.fromisoformat(day) + datetime.timedelta(days=s)).isoformat()
                t2 = tagger(d2)
                slow[day] = dict({k: real_tags[partner[day]].get(k) for k in FAST}, **{k: t2.get(k) for k in SLOW})
            return slow[day]

        fake = evaluate(trades, tag, conds)
        shift_counts.append(sum(v["pass"] for v in fake.values()))
        for k, v in fake.items():
            per_test[k] += v["pass"]
        if log and (i + 1) % 20 == 0:
            log("  %d / %d fake calendars" % (i + 1, len(pool)))
    shifts = len(pool)
    n_real = sum(v["pass"] for v in real.values())
    cut = sorted(shift_counts)[max(0, int(LUCK_PCTL * shifts) - 1)] if shifts else 0
    beats = n_real > cut
    stand = [k for k, v in real.items() if v["pass"] and per_test[k] <= ROW_LUCK * shifts] if beats else []
    base = {"%s|%d" % row: _stats(rows) for row, rows in trades.items()}
    return {"tests": len(real), "conditions": len(conds), "holidays_included": HAS_HOLIDAYS, "real_passes": n_real,
            "shift_counts": shift_counts, "cutoff_95": cut, "beats_luck": beats, "stand_out": stand,
            "passing": {k: dict(v, row=list(v["row"]), fake_share=per_test[k] / shifts if shifts else None)
                        for k, v in real.items() if v["pass"]},
            "trades": {"%s|%d" % row: len(rows) for row, rows in trades.items()}, "base": base}


def report(doc, spans):
    L = ["Astro + holiday luck check on the momentum setups (BTC, ETH, SOL daily; %s)" % spans,
         "Filters: ONLY take / SKIP a trade when a sky or holiday condition is true at 00:00 UTC of the entry day.",
         "Pass = edge vs random days improves by >= +0.25 %% a trade in BOTH halves (before / from 2023), >= %d kept "
         "trades per half, still profitable at 0.6 %% costs." % MIN_KEPT,
         "%d filters tested (%d conditions x 2 modes x 4 rows)%s." % (
             doc["tests"], doc["conditions"], "" if doc["holidays_included"] else "; holiday conditions SKIPPED "
             "(this whalebot has no holiday_tag: pull PR #14)"),
         ""]
    for row, n in doc["trades"].items():
        s, h = row.split("|")
        b = doc["base"][row]
        L.append("%s, %s days: %d trades · edge every time %+.2f%% / %+.2f%%" % (
            NAMES[s], h, n, 100 * (b["early"]["edge"] or 0), 100 * (b["late"]["edge"] or 0)))
    L.append("")
    if doc["passing"]:
        L.append("REAL DATA: %d filters passed" % doc["real_passes"])
        for k, v in sorted(doc["passing"].items(), key=lambda kv: kv[1]["fake_share"]):
            s, h = v["row"]
            L.append("  %s, %s days · %s %s · kept %d / %d · gain %+.2f%% / %+.2f%% · passed in %.0f%% of fake calendars"
                     % (NAMES[s], h, v["mode"].upper(), v["label"], v["kept"]["early"], v["kept"]["late"],
                        100 * v["gain"]["early"], 100 * v["gain"]["late"], 100 * v["fake_share"]))
    else:
        L.append("REAL DATA: no filter passed.")
    sc = doc["shift_counts"]
    L.append("")
    L.append("LUCK CHECK: on %d fake calendars, %.1f filters passed on average (most %d; 95th percentile %d). "
             "Real data: %d." % (len(sc), statistics.mean(sc) if sc else 0, max(sc) if sc else 0, doc["cutoff_95"],
                                 doc["real_passes"]))
    if doc["beats_luck"] and doc["stand_out"]:
        L.append("VERDICT: real data beats 95%% of fake calendars. Worth paper-testing: %s." % "; ".join(
            "%s, %s days %s %s" % (NAMES[doc["passing"][k]["row"][0]], doc["passing"][k]["row"][1],
                                   doc["passing"][k]["mode"], doc["passing"][k]["label"]) for k in doc["stand_out"]))
    elif doc["beats_luck"]:
        L.append("VERDICT: real data passes more filters than 95% of fake calendars, but no single filter stands out "
                 "(each also passed in more than 5% of fake calendars). Treat as luck; keep logging.")
    else:
        L.append("VERDICT: real data passes no more filters than fake calendars do, so every pass above is luck. "
                 "Keep tagging live trades, but don't trade on any astro or holiday filter.")
    L.append("Not financial advice. A pass means 'worth paper trading', not 'will make money'.")
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--offline", required=True, help="folder with BTC-USD/ETH-USD/SOL-USD-10y1d.json.gz")
    ap.add_argument("--out", required=True)
    ap.add_argument("--shifts", type=int, default=SHIFTS)
    a = ap.parse_args(argv)
    data = {s: SB.load(s, a.offline, None) for s in CM.COINS}
    spans = ", ".join("%s %s to %s" % (s, data[s][0][0], data[s][-1][0]) for s in CM.COINS)
    trades = collect(data)
    print("Trades:", {"%s|%d" % k: len(v) for k, v in trades.items()})
    doc = run(trades, shifts=a.shifts)
    doc["spans"] = spans
    txt = report(doc, spans)
    print(txt)
    stamp = datetime.date.today().strftime("%Y%m%d")
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, "astro_luck_check_%s.txt" % stamp), "w") as f:
        f.write(txt + "\n")
    with open(os.path.join(a.out, "astro_luck_check_%s.json" % stamp), "w") as f:
        json.dump(doc, f, indent=1)


if __name__ == "__main__":
    main()
