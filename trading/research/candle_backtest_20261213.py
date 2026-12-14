"""Candlestick patterns as a layer on the BTC 50-day trend rule (2026-12-13).

Everything is causal: a decision at the close of day t uses only data up to and including day t,
and the order fills at the OPEN of day t+1 (benchmark and all variants alike).

Costs: 0.5% fee + 0.1% slippage per side (0.6% per fill).

Candle parts: body = |C-O|, range = H-L, upper wick = H - max(O,C), lower wick = min(O,C) - L.
ATR14 = 14-day average of true range.

Setups (bullish; the trend filter only allows longs, and the account is spot, so no shorts):
  Engulfing (k):    day t-1 red (C<O), day t green, O[t] <= C[t-1], C[t] >= O[t-1], body[t] >= k * body[t-1].
                    Pattern low = min(L[t-1], L[t]).
  Pin bar (w):      lower wick >= w * range, body <= 0.33 * range, range >= 0.5 * ATR14.  Pattern low = L[t].
  Inside-bar break (b): day t-1 inside day t-2 (H[t-1] <= H[t-2], L[t-1] >= L[t-2]),
                    and C[t] >= H[t-2] + b * ATR14.  Pattern low = L[t-2] (mother low).

Key levels (causal): day j is a swing low if L[j] is the lowest low of days j-N .. j+N.
It only becomes KNOWN at the close of day j+N (N-bar confirmation lag), and only swing lows from the
past 365 days are used. Swing highs are defined the same way with H.
"Near support": the pattern low is within tol of some known swing low, and not more than tol below it.
tol = p% of price, or a * ATR14.

Optional volume filter: V[t] > 20-day average volume.

Framings:
  B "timing" (tested first): trend says eligible (C > SMA50) but we only enter on a qualifying pattern.
      Exit only when the trend rule exits (close below SMA50). Isolates whether the pattern improves entries.
  A "book trades": same entries, plus a stop just beyond the wick (pattern low - 0.1 ATR) and a target at
      the nearest known swing high at least 1 ATR above entry (none -> no target). Also exits on trend-off.
      Stops/targets are checked on each day's high/low; gap through the stop fills at the open;
      if stop and target are both touched the same day, the stop is assumed (conservative).
Benchmark: the trend rule alone (in when C > SMA50 at the close, filled next open).
"""
import csv, math, random, statistics as st, sys, itertools, time

FEE = 0.006
rows = list(csv.DictReader(open(sys.argv[1] if len(sys.argv) > 1 else "btc.csv")))
D = [r["date"] for r in rows]
O = [float(r["open"]) for r in rows]; H = [float(r["high"]) for r in rows]
L = [float(r["low"]) for r in rows]; C = [float(r["adj close"]) for r in rows]
V = [float(r["volume"]) for r in rows]
n = len(C)

def sma(a, k):
    out, s = [None] * len(a), 0.0
    for i, x in enumerate(a):
        s += x
        if i >= k: s -= a[i - k]
        if i >= k - 1: out[i] = s / k
    return out

TR = [H[0] - L[0]] + [max(H[i] - L[i], abs(H[i] - C[i - 1]), abs(L[i] - C[i - 1])) for i in range(1, n)]
ATR = sma(TR, 14); MA = sma(C, 50); VMA = sma(V, 20)
START = 60
TEST = D.index(next(d for d in D if d >= "2023-01-01"))

def swings(N):
    """known_lows[t] / known_highs[t]: levels confirmed by the close of day t (j + N <= t), from the last 365 days."""
    lows, highs = [], []
    for j in range(N, n - N):
        if L[j] == min(L[j - N:j + N + 1]): lows.append((j + N, j, L[j]))
        if H[j] == max(H[j - N:j + N + 1]): highs.append((j + N, j, H[j]))
    return lows, highs

def known(levels, t):
    return [lv for (conf, j, lv) in levels if conf <= t and j >= t - 365]

body = [abs(C[i] - O[i]) for i in range(n)]
rng = [H[i] - L[i] for i in range(n)]
lw = [min(O[i], C[i]) - L[i] for i in range(n)]

def pattern(kind, th, t):
    """Returns the pattern low if a bullish setup completes at the close of day t, else None."""
    if t < 2 or ATR[t] is None: return None
    if kind == "engulf":
        if C[t-1] < O[t-1] and C[t] > O[t] and O[t] <= C[t-1] and C[t] >= O[t-1] and body[t] >= th * body[t-1]:
            return min(L[t-1], L[t])
    elif kind == "pin":
        if rng[t] > 0 and lw[t] >= th * rng[t] and body[t] <= 0.33 * rng[t] and rng[t] >= 0.5 * ATR[t]:
            return L[t]
    elif kind == "inside":
        if H[t-1] <= H[t-2] and L[t-1] >= L[t-2] and C[t] >= H[t-2] + th * ATR[t]:
            return L[t-2]
    return None

def near_support(low, t, lows, tol_kind, tol_val):
    tol = (tol_val / 100 * C[t]) if tol_kind == "pct" else tol_val * ATR[t]
    return any(abs(low - lv) <= tol and low >= lv - tol for lv in known(lows, t))

def run(entry_fn, framing, highs=None):
    """Long-only, all-in or all-out. entry_fn(t) -> pattern low or None (benchmark: returns True when trend on)."""
    eq = [1.0] * n; cash, units = 1.0, 0.0
    pend = None; stop = tgt = None; trades = []; ent = None
    for t in range(START, n):
        # 1) orders decided at yesterday's close fill at today's open
        if pend == "buy" and units == 0:
            units = cash * (1 - FEE) / O[t]; cash = 0.0; ent = (t, O[t])
        elif pend == "sell" and units > 0:
            cash = units * O[t] * (1 - FEE); trades.append(cash / (units * ent[1]) - 1); units = 0.0
        pend = None
        # 2) intraday stop / target (book framing only)
        if units > 0 and framing == "A":
            px = None
            if stop is not None and O[t] <= stop: px = O[t]
            elif stop is not None and L[t] <= stop: px = stop
            elif tgt is not None and O[t] >= tgt: px = O[t]
            elif tgt is not None and H[t] >= tgt: px = tgt
            if px is not None:
                cash = units * px * (1 - FEE); trades.append(cash / (units * ent[1]) - 1); units = 0.0
        eq[t] = cash + units * C[t]
        # 3) decisions at today's close
        trend_on = C[t] > MA[t]
        if units > 0 and not trend_on:
            pend = "sell"
        elif units == 0 and trend_on:
            sig = entry_fn(t)
            if sig is not None and sig is not False:
                pend = "buy"
                if framing == "A":
                    stop = sig - 0.1 * ATR[t]
                    ups = [lv for lv in known(highs, t) if lv >= C[t] + ATR[t]]
                    tgt = min(ups) if ups else None
    return eq, trades

def stats(eq, lo, hi):
    seg = eq[lo:hi]; r = [seg[i] / seg[i-1] - 1 for i in range(1, len(seg))]
    yrs = (len(seg) - 1) / 365; m = seg[-1] / seg[0]
    sd = st.pstdev(r); sh = (st.mean(r) / sd * math.sqrt(365)) if sd else 0
    pk, dd = seg[0], 0.0
    for v in seg: pk = max(pk, v); dd = min(dd, v / pk - 1)
    return {"cagr": m ** (1 / yrs) - 1, "sharpe": sh, "mdd": dd, "mult": m}

def count_in(trades_idx, lo, hi):
    return sum(1 for i in trades_idx if lo <= i < hi)

if __name__ == "__main__":
    t0 = time.time()
    bench, btr = run(lambda t: True, "B")
    bs_tr, bs_te = stats(bench, START, TEST), stats(bench, TEST, n)
    print(f"Data {D[START]}..{D[-1]}  train {D[START]}..{D[TEST-1]}  test {D[TEST]}..{D[-1]}")
    print(f"BENCHMARK trend rule: train Sharpe {bs_tr['sharpe']:.2f} CAGR {bs_tr['cagr']:+.0%} MDD {bs_tr['mdd']:.0%} | "
          f"test Sharpe {bs_te['sharpe']:.2f} CAGR {bs_te['cagr']:+.0%} MDD {bs_te['mdd']:.0%} | {len(btr)} trades")
    SW = {N: swings(N) for N in (3, 5, 10)}
    TH = {"engulf": (1.0, 1.25, 1.5), "pin": (0.5, 0.6, 0.67), "inside": (0.0, 0.1, 0.25)}
    TOLS = [("pct", 1), ("pct", 2), ("pct", 3), ("atr", 0.5), ("atr", 1.0), ("atr", 2.0)]
    results = []
    for kind in ("engulf", "pin", "inside"):
        for framing in ("B", "A"):
            for N, (tk, tv), th, vol in itertools.product((3, 5, 10), TOLS, TH[kind], (False, True)):
                lows, highs = SW[N]
                sig_days = []
                def entry(t, kind=kind, th=th, lows=lows, tk=tk, tv=tv, vol=vol):
                    low = pattern(kind, th, t)
                    if low is None: return None
                    if vol and not (VMA[t] and V[t] > VMA[t]): return None
                    if not near_support(low, t, lows, tk, tv): return None
                    sig_days.append(t); return low
                eq, tr = run(entry, framing, highs)
                a, b = stats(eq, START, TEST), stats(eq, TEST, n)
                results.append(dict(kind=kind, framing=framing, N=N, tol=f"{tv}{'%' if tk == 'pct' else 'xATR'}", th=th, vol=vol,
                                    tr_sh=a["sharpe"], tr_cagr=a["cagr"], tr_mdd=a["mdd"], te_sh=b["sharpe"], te_cagr=b["cagr"],
                                    te_mdd=b["mdd"], n_tr=count_in(sig_days, START, TEST), n_te=count_in(sig_days, TEST, n),
                                    wins=sum(x > 0 for x in tr), trades=len(tr)))
    import json
    json.dump({"bench": {"train": bs_tr, "test": bs_te, "trades": len(btr)}, "grid": results},
              open("candle_grid_20261213.json", "w"), indent=0)
    print(f"{len(results)} variants in {time.time() - t0:.0f}s")
