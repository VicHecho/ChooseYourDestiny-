# SOL trend-rule backtest (2026-12-08)

Data: Coinbase SOL-USD and BTC-USD daily closes (SOL from 2021-06-17, 2,002 days), pulled through Vic's Chrome; tests start 2022-01-04 (after 200 days of history). Same method as `BTC_TREND_BACKTEST_20261208.md`: signal at the close, applied to the next day, 0.5% fee per switch.

## Buy and hold SOL
- 2022–2026: −19%/yr (x0.36), worst drop −94% (the 2022 crash).
- 2023–2026: +58%/yr (x6.1), worst drop −78%.

## SOL's own average: NOT reliable
| Average | 2022–2026 | 2023–2026 |
|---|---|---|
| 40 days | +29%/yr, worst −67% | +69%/yr, worst −47% |
| 50 days | +24%/yr, worst −67% | +45%/yr, worst −67% |
| 60 days | +10%/yr, worst −79% | +30%/yr, worst −79% |
| 100 days | −11%/yr, worst −82% | +3%/yr, worst −75% |
| 150 days | +1%/yr, worst −70% | +8%/yr, worst −70% |
| 200 days | +12%/yr, worst −62% | +23%/yr, worst −62% |
Results swing with the setting, so this is too fragile to trust.

## Hold SOL only when BITCOIN is above its average: steady
| BTC average | 2022–2026 | 2023–2026 |
|---|---|---|
| 30 days | +1%/yr, worst −77% | +37%/yr, worst −77% |
| 40 days | +26%/yr, worst −68% | +75%/yr, worst −62% |
| 50 days | +28%/yr, worst −69% | +82%/yr, worst −63% |
| 60 days | +24%/yr, worst −64% | +68%/yr, worst −63% |
| 80 days | +19%/yr, worst −62% | +42%/yr, worst −62% |
| 100 days | +36%/yr, worst −50% | +58%/yr, worst −50% |
| 150 days | +31%/yr, worst −63% | +40%/yr, worst −63% |
| 200 days | +27%/yr, worst −67% | +35%/yr, worst −67% |

Every setting from 40 to 200 days beat holding SOL over 2022–2026 (mainly by sitting out the 2022 crash) and cut the worst drop. Since 2023 it roughly matched holding, with smaller drops. Bitcoin's trend is a better switch for SOL than SOL's own.

**Today (Dec 9 UTC):** SOL $61.15, below its 50-day ($80.63) and 200-day ($86.40) averages, 58% under its 1-year high; BTC is also below its averages. Both rules say cash.

Caveats: only ~5 years of SOL; past results; no taxes or slippage; drops of 50–69% still happened. Not financial advice.
