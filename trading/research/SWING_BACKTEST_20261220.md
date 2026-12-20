# Daily-setup (swing) backtest — result, 2026-12-20

Run by ChooseBot on the VPS (Dec 20, all 65 symbols, ~10 years of Yahoo daily bars, 2016-12-19 to 2026-12-18)
with `trading/stockdesk/swing_backtest_20261220.py`. Rules fixed in advance (see `trading/stockdesk/README_20261219.md`).
Full report: `swing_backtest_20261220.txt` (this folder). JSON: https://cdn.shopify.com/s/files/1/0664/8178/2959/files/swing_backtest_20261220.json

## Stocks: nothing passed
All 15 setup × holding-period rows fail. Most have no edge over random days (−0.23 % to +0.32 % a trade).
"Oversold (RSI < 30)" has the largest edge overall, but it is almost all after 2023: early-half edge +0.20 % / +0.06 % / +0.08 %
(5/10/20 days) vs late-half +1.27 % / +1.09 % / +2.30 %. That's a recent market regime, not a reliable pattern.

## Crypto (BTC from 2016, ETH from 2017, SOL from 2020): five rows passed
| Setup, hold | Trades | Avg / trade | Edge early / late |
|---|---|---|---|
| 20-day breakout, 5 days | 434 | +2.63 % | +3.18 % / +1.48 % |
| 20-day breakout, 10 days | 317 | +4.19 % | +3.70 % / +1.42 % |
| Bull flag, 5 days | 203 | +2.96 % | +2.70 % / +2.65 % |
| Bull flag, 10 days | 161 | +3.45 % | +2.58 % / +0.88 % |
| Bull flag, 20 days | 137 | +6.81 % | +2.18 % / +4.03 % |

- 20-day breakout held 20 days failed: its edge vanished after 2023 (−0.19 % late half), not because of one coin.
- The breakout's edge roughly halved after 2023 (3.2 → 1.5 % at 5 days). The bull flag at 5 days held steady.
- "Reclaimed the 20-day average", "oversold" and "oversold bounce" fail on crypto (the oversold ones flip negative after 2023).

## Caution before paper trading
BTC, ETH and SOL usually break out on the same days, so the 3 coins are not 3 independent proofs, and both passing setups are
momentum, the same thing the BTC 50-day trend rule captures. Stress test with 5 checks fixed in advance (one decision per day,
0.6 % costs, beyond the trend rule, neighboring settings, most years): `trading/stockdesk/crypto_momentum_check_20261220.py`.
Only rows that pass all five go on paper, inside the crypto bot (Coinbase daily candles, no Yahoo needed).

Not financial advice.
