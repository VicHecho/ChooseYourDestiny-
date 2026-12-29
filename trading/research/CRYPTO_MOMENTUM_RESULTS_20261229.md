# Crypto momentum stress test + order-flow test: results (Dec 29 2026)

Run by ChooseBot on the VPS (commit 517ae11). Raw reports: `results/crypto_momentum_check_20261229.txt` and
`results/orderflow_backtest_20261229.txt` (+ `.json`), also in Shopify Files. Rules for both tests were fixed
before the data was seen (Dec 20 and Dec 27). Paper and research only. Not financial advice.

## 1. Stress test of the Dec 20 crypto setups (BTC, ETH, SOL daily, 2016–2026)
Five checks, all required: one decision per day, still profitable at 0.6 % costs, better than the BTC 50-day
trend rule alone, neighbouring settings also work, positive edge in most years.

| Setup | Trades | Edge vs random days | Verdict |
|---|---|---|---|
| 20-day breakout, hold 5 days | 434 | +2.20 % | **ready for paper** (8 of 10 years positive) |
| 20-day breakout, hold 10 days | 317 | +2.51 % | **ready for paper** (6 of 10) |
| 20-day breakout, hold 20 days | 220 | +3.90 % | **ready for paper** (7 of 10) |
| Bull flag, hold 5 days | 203 | +2.67 % | **ready for paper** (7 of 10) |
| Bull flag, hold 10 days | 161 | +2.00 % | not ready: only 5 of 10 years positive |
| Bull flag, hold 20 days | 137 | +3.91 % | not ready: no edge once BTC's trend is accounted for (−0.18 %) |

Reading it honestly:
- The three breakout rows are **one signal** with three holding periods, so really two ideas passed:
  "buy a coin closing at a 20-day high" and "buy a tight pause after a 10 %+ run".
- **The edge is shrinking.** 20-day breakout, 5 days, edge over random days by year: 2023 +2.9 %, 2024 +1.2 %,
  2025 +0.4 %, 2026 +0.1 %.
  The 10- and 20-day versions were negative in 2026. Crypto may be getting harder to trade this way.
  Paper trading is where we find out.
- Expected trade count on 3 coins: about 50 a year for breakout/5 days, 37 for 10 days, 26 for 20 days and
  24 for bull flag/5 days, so **about 35 trades across all four records in 3 months**. That is enough to
  check the desk works and isn't wildly off, not enough to prove an edge (needs 30+ per record).

## 2. Order flow (Binance taker-buy volume, "buy pressure"), BTC/ETH/SOL 2017–2026
- Buy pressure alone (strong buyers or strong sellers, held 5/10/20 days): **nothing passed**. Strong-buyer
  days helped before 2023 and hurt after.
- As a filter on the setups above ("only when buyers are in control"): 1 of 6 rows passed
  (20-day breakout, 10 days, +0.92 % / +0.44 %).
- **Luck check:** with buy pressure shuffled at random 20 times, 0.8 rows passed on average (up to 5); the
  real data passed 1. That row passed in 25 % of shuffles. **Verdict: luck. Order flow is not added to the bot.**
- Binance public data itself worked fine from the VPS (~300 files, no blocks).

## Decision
- The four "ready" rows go on paper in the crypto bot as the **momentum paper desk** (whalebot `/momo`), with
  exactly the tested rules: signal at the UTC daily close, buy the next open +0.25 %, sell the close after the
  holding period −0.25 %, no stop, one trade at a time per coin/setup/holding period, $100 paper per trade.
  Each buy also records the moon phase/sign, day ruler, Mercury/Venus retrograde and BTC mood for later study.
- Tryout: about 3 months, then a first look; judge each record only after 30+ trades. Compare against the
  backtest's 2023+ averages (+1.80 %, +3.19 %, +5.25 %, +3.04 % a trade) and against just holding.
- Bull flag 10/20 days and order flow: not used. Logged here as tried.

## Possible next test (not started)
Same rules, fixed in advance, on 10–15 other large coins the test never saw (Binance public data). If the
edge holds on new coins it's more believable, and the desk would get several times more trades.
