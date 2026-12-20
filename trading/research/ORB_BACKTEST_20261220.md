# Opening-range breakout (ORB) backtest — result, 2026-12-20

**Verdict: don't trade it.** No variant passed. Run by ChooseBot on the VPS (Dec 20, all 65 symbols fetched,
none skipped) with `trading/stockdesk/orb_backtest_20261219.py`; rules fixed in advance (see
`trading/stockdesk/README_20261219.md`). Data: Yahoo 5-minute bars, 2026-09-25 to 2026-12-18, 61 trading
days, split at 2026-11-06. Full report: `orb_backtest_20261220.txt` (this folder). Full JSON on Shopify Files:
https://cdn.shopify.com/s/files/1/0664/8178/2959/files/orb_backtest_20261220.json

## Stocks (62 names, 1,556–2,011 trades per variant)
- Every variant lost money with real fills: **−0.09R to −0.18R a trade** (risk $50 a trade → lose about $5–9 a trade).
- Breakout entries did about the same as the same bracket entered on **random days** (edge −0.00 to +0.03R,
  under the +0.05R bar). The breakout signal adds almost nothing.
- Both halves agree (no regime luck either way).
- The pack's own version (fill at the signal close, no costs, all-day entries) is about break-even: **−0.036R**
  over 2,039 trades. So the raw setup is roughly a coin flip and real-world fills make it a loser.
- Stops at the range **low** lost less than stops at the range **middle** (−0.09 to −0.12R vs −0.15 to −0.18R):
  tighter stops make the same slippage a bigger share of the risk. In the first variant, 421 of 770 stopped
  trades lost more than 1.05R (gaps and slippage).
- Per stock (best variant, range-low stop, 1R, entries to 3:30): only **10 of 62** were positive; the top ones
  (COST +0.14R, DIS +0.12R, GE +0.12R, UNH +0.11R on ~30 trades each) are within chance. Don't cherry-pick them.

## Crypto (BTC, ETH, SOL during US hours, 55–72 trades per variant)
- All variants negative (−0.13R to −0.40R). Several were positive in the first half and negative in the second:
  unstable, and too few trades for the 30-per-half bar anyway. Pack's own version: +0.004R (break-even).

## What this means
Same lesson as the candlestick test (Dec 13): short-term chart patterns on their own don't beat costs. The only
rule that has passed our tests so far is the slow one: **BTC's 50-day trend rule** (Dec 8), already running in the
bot as the daily `/trend` paper signal. Next test: the pack's **daily** setups (20-day breakout, bull flag,
reclaim of the 20-day average, oversold, oversold bounce) held for days, on ~10 years of daily bars, with the same
random-day control and an early/late split.

Not financial advice.
