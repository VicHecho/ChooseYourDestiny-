# BTC trend-rule backtest (2026-12-08)

Rule: hold Bitcoin when yesterday's close is above its 50-day average, otherwise sit in cash. Signal at the close, applied to the next day (no look-ahead). Fee 0.5% per switch (Coinbase-retail level), also tested at 0.1%. Data: Coinbase BTC-USD daily, 2015-07 to 2026-12-07. Script and full output: `trend_backtest_20261208.py`, `trend_backtest_20261208.txt`.

## Results (0.5% fee)
| Period | 50-day rule | Buy and hold |
|---|---|---|
| 2015–2026 | +68%/yr, worst drop −63% | +60%/yr, worst drop −84% |
| 2015–2022 | +87%/yr, worst drop −63% | +78%/yr, worst drop −84% |
| 2023–2026 (recent) | +38%/yr, worst drop −32% | +31%/yr, worst drop −66% |

About 18 switches a year; in Bitcoin 57% of days.

- **Robustness:** 40- to 60-day averages give similar results; 80–150 days roughly match buy-and-hold returns with smaller drops; 20–30 days lose to fees. 50 days was picked from an earlier study on the same data, so real results are more likely in the 40–150 range: about buy-and-hold returns, with roughly half the worst drop.
- **200-day rule:** about the same as buy-and-hold, with a smaller worst drop (−72% vs −84%).
- **"Always invest during corrections"** (weekly $100 held in cash and invested only when BTC is 20%+ below its 1-year high) did slightly *worse* than investing every week regardless: x7.43 vs x7.89 (2016–2026). 2023–2026 weekly buying is underwater either way (x0.89–0.91) because of the 2026 drop.
- **Today (Dec 7):** BTC $47.6K, below its 50-day ($68.4K) and 200-day ($70.5K) averages, 51% under its 1-year high. The rule says cash.

## Caveats
Past results only; taxes, slippage and exchange outages are not modelled; whipsaw periods (2019, 2022) were costly; one asset. Not financial advice.

## Next
Run the same test on Solana (needs daily history from the VPS). Paper-track the daily signal before any real money.
