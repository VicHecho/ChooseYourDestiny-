"""Astrology overlays on the BTC 50-day trend rule (2026-12-14).

Base rule (same as BTC_TREND_BACKTEST_20261208): hold BTC on day i if the close of day i-1 is above its
50-day average; fee 0.5% per switch; returns close-to-close.
Overlay "cash": also require that a sky condition is NOT active on day i (checked at 12:00 UTC of day i).
Sky positions are computable in advance, so using the holding day's own sky is not look-ahead.
Overlay "add": hold if the trend says hold OR the condition is active (tests "bullish" rules).
Conditions use the bot's own astronomy code (whalebot astro functions).
Control: shift each condition's calendar by a random 30+ day offset (300 times) and compare.
"""
import csv, math, random, statistics as st, sys, importlib.util, datetime as dt

spec = importlib.util.spec_from_file_location("W", sys.argv[2])
W = importlib.util.module_from_spec(spec); spec.loader.exec_module(W)
rows = list(csv.DictReader(open(sys.argv[1])))
D = [r["date"] for r in rows]; C = [float(r["adj close"]) for r in rows]; n = len(C)
FEE = 0.005
MA = [None] * n; s = 0.0
for i, c in enumerate(C):
    s += c
    if i >= 50: s -= C[i - 50]
    if i >= 49: MA[i] = s / 50
START = 50; TEST = D.index(next(d for d in D if d >= "2023-01-01"))
noon = [dt.datetime.fromisoformat(d + "T12:00:00+00:00").timestamp() for d in D]

def aspect_series(planet, kind, phase, orb):
    out = []
    for ts in noon:
        a = W.moon_aspect(planet, ts, orb)
        out.append(a.startswith(kind) and (phase is None or a.endswith(phase)))
    return out

COND = {
    "Venus retrograde": [W.is_retro("Venus", ts) for ts in noon],
    "Mercury retrograde": [W.is_retro("Mercury", ts) for ts in noon],
    "December": [d[5:7] == "12" for d in D],
    "Q4 (Oct-Dec)": [d[5:7] in ("10", "11", "12") for d in D],
}
for orb in (5, 8, 10):
    COND[f"Moon conjunct Mars (orb {orb})"] = aspect_series("Mars", "conjunction", None, orb)
    COND[f"Moon square Jupiter separating (orb {orb})"] = aspect_series("Jupiter", "square", "separating", orb)
    COND[f"Moon square Jupiter applying (orb {orb})"] = aspect_series("Jupiter", "square", "applying", orb)

def run(cond=None, mode="cash"):
    eq = [1.0] * n; pos0 = 0; sw = 0
    for i in range(START, n):
        trend = C[i - 1] > MA[i - 1]
        if cond is None: pos = trend
        elif mode == "cash": pos = trend and not cond[i]
        else: pos = trend or cond[i]
        v = eq[i - 1]
        if pos != pos0: v *= 1 - FEE; sw += 1
        if pos: v *= C[i] / C[i - 1]
        eq[i] = v; pos0 = pos
    return eq, sw

def stats(eq, lo, hi):
    seg = eq[lo:hi]; r = [seg[k] / seg[k - 1] - 1 for k in range(1, len(seg))]
    sd = st.pstdev(r); yrs = (len(seg) - 1) / 365; m = seg[-1] / seg[0]
    pk, dd = seg[0], 0.0
    for v in seg: pk = max(pk, v); dd = min(dd, v / pk - 1)
    return dict(sh=st.mean(r) / sd * math.sqrt(365) if sd else 0, cagr=m ** (1 / yrs) - 1, mdd=dd)

base, bsw = run()
b_tr, b_te = stats(base, START, TEST), stats(base, TEST, n)
print(f"BTC {D[START]}..{D[-1]} | train to {D[TEST-1]}, test from {D[TEST]}")
print(f"Benchmark trend rule: train Sharpe {b_tr['sh']:.2f} {b_tr['cagr']:+.0%}/yr worst {b_tr['mdd']:.0%} | "
      f"test Sharpe {b_te['sh']:.2f} {b_te['cagr']:+.0%}/yr worst {b_te['mdd']:.0%} | {bsw} switches\n")
print(f"{'overlay':52s} {'days on':>7s} | {'train Sharpe (chg)':>18s} {'CAGR':>6s} {'worst':>6s} | {'test Sharpe (chg)':>17s} {'CAGR':>6s} {'worst':>6s} | sw  | beats shifted calendars")
random.seed(7)
for name, cond in COND.items():
    for mode in (("cash", "add") if "applying" in name else ("cash",)):
        eq, sw = run(cond, mode)
        tr, te = stats(eq, START, TEST), stats(eq, TEST, n)
        d_full = stats(eq, START, n)["sh"] - stats(base, START, n)["sh"]
        better = 0
        for _ in range(300):
            k = random.randint(30, n - 30)
            sh_c = cond[k:] + cond[:k]
            e2, _ = run(sh_c, mode)
            if d_full > stats(e2, START, n)["sh"] - stats(base, START, n)["sh"]: better += 1
        label = f"{'cash during' if mode == 'cash' else 'ALSO hold during'} {name}"
        print(f"{label:52s} {sum(cond[START:])/(n-START):6.0%} | {tr['sh']:5.2f} ({tr['sh']-b_tr['sh']:+.2f}) {tr['cagr']:+6.0%} {tr['mdd']:6.0%} | "
              f"{te['sh']:5.2f} ({te['sh']-b_te['sh']:+.2f}) {te['cagr']:+6.0%} {te['mdd']:6.0%} | {sw:3d} | {better/300:.0%}")
