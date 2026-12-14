# Candlestick patterns on top of the BTC trend rule (2026-12-13)

Question: do engulfing, pin-bar or inside-bar setups (the Candlestick Trading Bible's core setups) improve the 50-day trend rule on Bitcoin? Short answer: **no.** None of 648 tested variants beat the trend rule alone in both the training years and the test years.

## Exact rules
All decisions at a day's close use only data up to that close; orders fill at the **next day's open** (benchmark and variants alike). Daily candles are Coinbase UTC days. Costs: 0.5% fee + 0.1% slippage per fill. Long-only (spot account; the trend filter only allows longs).

Candle parts: body = |close − open|, range = high − low, lower wick = min(open, close) − low. ATR14 = 14-day average true range.

| Setup | Exact condition at day t | Pattern low | Threshold swept |
|---|---|---|---|
| Bullish engulfing | day t−1 red, day t green, open[t] ≤ close[t−1], close[t] ≥ open[t−1], body[t] ≥ k × body[t−1] | min(low[t−1], low[t]) | k = 1.0, 1.25, 1.5 |
| Pin bar / hammer | lower wick ≥ w × range, body ≤ 0.33 × range, range ≥ 0.5 × ATR14 | low[t] | w = 0.5, 0.6, 0.67 |
| Inside-bar breakout | day t−1 inside day t−2 (lower high, higher low), close[t] ≥ high[t−2] + b × ATR14 | low[t−2] (mother bar) | b = 0, 0.1, 0.25 |

**Key level (causal):** day j is a swing low if its low is the lowest of days j−N … j+N. It counts only from the close of day j+N (the N-day confirmation lag), and only swing lows from the past 365 days are used. "Near support" = the pattern low is within a tolerance of a known swing low and not more than that tolerance below it. Tolerance = 1%, 2% or 3% of price, or 0.5, 1 or 2 × ATR14. Swing highs are defined the same way.

**Volume filter (optional):** volume on the signal day > its 20-day average.

**Trend context:** entries only while close > 50-day average.

## How the pattern combines with the trend rule
- **Benchmark:** trend rule alone (in when close > 50-day average).
- **B, timing (tested first):** the trend makes a day eligible, but entry waits for a qualifying pattern; exit only when the trend rule exits. This isolates whether the pattern improves entries, with the fewest extra parameters.
- **A, book trades:** same entries plus a stop just beyond the wick (pattern low − 0.1 ATR) and a target at the nearest known swing high at least 1 ATR above entry; also exits on trend-off. Stops and targets are checked on each day's high/low; gaps through the stop fill at the open; if stop and target are both touched the same day, the stop is assumed.

## Test design and pass rules
- Train 2015-09 to 2022-12, test 2023-01 to 2026-12 (walk-forward: best cell picked on train only).
- Grid per setup and framing: N = 3, 5, 10 × 6 tolerances × 3 thresholds × volume on/off = 108 cells (648 total).
- A variant "adds value" only if it beats the benchmark's Sharpe (risk-adjusted return) in **both** train and test, has 30+ entries in training, survives a one-step change in each parameter (otherwise flagged as collapsing), and beats at least 95% of random-entry runs with the same frequency.

## Results (Bitcoin daily)
Benchmark trend rule: Sharpe 1.40 train / 1.06 test; +85%/yr train, +36%/yr test; worst drop −63% / −34%.

| Setup, framing | Cells beating benchmark: train / test / both | Median Sharpe train / test | Best-on-train cell → test |
|---|---|---|---|
| Engulfing, timing | 2 / 0 / **0** | 0.65 / 0.77 | 1.41 → 0.81 (+22%/yr), collapses one step away |
| Engulfing, book | 0 / 0 / 0 | −0.28 / −0.63 | 0.01 → −0.47 |
| Pin bar, timing | 0 / 0 / 0 | 0.07 / 0.06 | 1.33 → 0.59 (+14%/yr), collapses |
| Pin bar, book | 0 / 0 / 0 | −0.56 / −0.86 | 0.13 → −0.80 |
| Inside bar, timing | 0 / 2 / 0 | 1.03 / 0.67 | no cell reached 30 training entries |
| Inside bar, book | 0 / 0 / 0 | 0.02 / 0.35 | 0.43 → −0.14 |

- **Random-entry control** (timing framing, best-on-train cells): engulfing beat 87% and pin bar 70% of random-entry runs: below the 95% bar, and those cells were already the luckiest of their grids.
- **Entry price:** pattern entries paid about the same as the trend rule's own entry (engulfing median +0.0%, pin bar +1.7% more), so they did not buy dips better.
- **Book-style stops and targets lost money** in almost every cell: tight wick stops get hit by normal Bitcoin noise, and targets at the next swing high cut winners short.
- **Why timing hurts:** waiting for a pattern skips or delays many up-legs, and the trend rule's profit comes from catching the big ones.

## Verdict
Don't add candlestick patterns to the trend signal. Keep the trend rule as is. Not worth extending to Solana unless a different idea passes on Bitcoin first.

Files: `candle_backtest_20261213.py` (rules and grid), `candle_report_20261213.py` / `.txt` (summary, walk-forward, neighbours, random control), `candle_grid_20261213.json` (all 648 cells).
Not financial advice.
