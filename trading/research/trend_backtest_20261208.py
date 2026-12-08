"""BTC trend-rule backtest (2026-12-08).

Strategy A (trend): hold BTC when yesterday's close is above its N-day average, otherwise cash.
  The signal is taken at a day's close and applied to the NEXT day's return (no look-ahead).
  Each switch in or out pays a fee (default 0.5% per side, roughly Coinbase retail).
Benchmark: buy and hold from the first day the average exists.
Strategy B (corrections): put the same $100 aside every week. "Always" invests it right away (DCA);
  "Corrections" holds it in cash and invests everything saved only while BTC is 20%+ below its 1-year high.
Periods: full, 2015-2022 (older), 2023-2026 (recent, as an out-of-sample check).
"""
import csv, math, sys

rows = [(r["date"], float(r["adj close"])) for r in csv.DictReader(open(sys.argv[1] if len(sys.argv) > 1 else "btc.csv"))]
dates = [d for d, _ in rows]
px = [c for _, c in rows]
N = len(px)


def sma(n):
    out, s = [None] * N, 0.0
    for i, c in enumerate(px):
        s += c
        if i >= n:
            s -= px[i - n]
        if i >= n - 1:
            out[i] = s / n
    return out


def stats(eq, lo, hi):
    seg = eq[lo:hi + 1]
    years = (hi - lo) / 365.0
    mult = seg[-1] / seg[0]
    cagr = mult ** (1 / years) - 1 if years > 0 else 0
    peak, mdd = seg[0], 0.0
    for v in seg:
        peak = max(peak, v)
        mdd = min(mdd, v / peak - 1)
    rets = [seg[i] / seg[i - 1] - 1 for i in range(1, len(seg))]
    m = sum(rets) / len(rets)
    sd = math.sqrt(sum((r - m) ** 2 for r in rets) / len(rets))
    sharpe = m / sd * math.sqrt(365) if sd else 0
    return {"mult": mult, "cagr": cagr, "mdd": mdd, "sharpe": sharpe}


def trend(n, fee):
    ma = sma(n)
    start = n  # first day with a signal from the previous close
    eq = [1.0] * N
    pos_prev, trades, days_in = 0, 0, 0
    for i in range(start, N):
        pos = 1 if px[i - 1] > ma[i - 1] else 0
        v = eq[i - 1]
        if pos != pos_prev:
            v *= (1 - fee)
            trades += 1
        if pos:
            v *= px[i] / px[i - 1]
            days_in += 1
        eq[i] = v
        pos_prev = pos
    for i in range(start):
        eq[i] = 1.0
    return eq, start, trades, days_in / (N - start)


def hold(start):
    return [px[max(i, start)] / px[start] for i in range(N)]


def idx(date):
    return next(i for i, d in enumerate(dates) if d >= date)


def periods(start):
    return [("Full " + dates[start][:4] + "–2026", start, N - 1),
            ("2015–2022", start, idx("2023-01-01") - 1),
            ("2023–2026 (recent)", idx("2023-01-01"), N - 1)]


def fmt(s):
    return f"x{s['mult']:.1f} · {s['cagr']*100:+.0f}%/yr · worst drop {s['mdd']*100:.0f}% · Sharpe {s['sharpe']:.2f}"


out = []
for n in (50, 200):
    for fee in (0.005, 0.001):
        eq, start, trades, tin = trend(n, fee)
        bh = hold(start)
        out.append(f"\n== {n}-day rule, fee {fee*100:.1f}% per side: {trades} switches, invested {tin*100:.0f}% of days")
        for name, lo, hi in periods(start):
            out.append(f"{name:20s} trend {fmt(stats(eq, lo, hi))}")
            out.append(f"{'':20s} hold  {fmt(stats(bh, lo, hi))}")

# Strategy B: weekly $100, always vs only during corrections (>=20% below 1-year high)
def accumulate(lo, hi, rule):
    cash = coins = put_in = 0.0
    for i in range(lo, hi + 1):
        if (i - lo) % 7 == 0:
            cash += 100
            put_in += 100
        high = max(px[max(0, i - 365):i + 1])
        if rule == "always" or px[i] <= 0.8 * high:
            if cash:
                coins += cash * (1 - 0.005) / px[i]
                cash = 0.0
    value = coins * px[hi] + cash
    return put_in, value, cash


out.append("\n== Weekly $100: invest always (DCA) vs only in corrections (20%+ below 1-year high), 0.5% fee")
for name, lo, hi in [("Full 2016–2026", idx("2016-07-20"), N - 1), ("2016–2022", idx("2016-07-20"), idx("2023-01-01") - 1),
                     ("2023–2026 (recent)", idx("2023-01-01"), N - 1)]:
    for rule in ("always", "corrections"):
        put, val, cash = accumulate(lo, hi, rule)
        out.append(f"{name:20s} {rule:11s} put in ${put:,.0f} → worth ${val:,.0f} (x{val/put:.2f}), ${cash:,.0f} still waiting in cash")

i = N - 1
ma50, ma200 = sma(50)[i], sma(200)[i]
out.append(f"\nToday {dates[i]}: BTC ${px[i]:,.0f} · 50-day avg ${ma50:,.0f} · 200-day avg ${ma200:,.0f} · "
           f"{(px[i]/max(px[max(0,i-365):i+1])-1)*100:.0f}% from 1-year high")
print("\n".join(out))
