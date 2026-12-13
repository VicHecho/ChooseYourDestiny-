# BTC spike study (2026-12-07)

Question: do Bitcoin's big weekly moves line up with sky conditions or the calendar, and does market mood matter for the whale bot?

Data: Coinbase BTC-USD daily closes, 2015-07-20 to 2026-12-07 (4,159 days), fetched by ChooseBot (`fetch_prices --interval 1d`).
Event = first day of a 7-day window where BTC rose ≥15% (spike, 57) or fell ≥15% (dump, 44). Each condition (moon phase, Moon sign, Sun sign, month, Mercury/Venus/Mars retrograde, Moon aspects to Mars/Jupiter/Venus applying or separating, 8° orb at 12:00 UTC) is compared with how often it occurs on ordinary days. Significance: circular-shift permutation test (2,000 shifts). Discovery 2015–2024, holdout 2025–2026.

## Results
- **No sky or calendar condition survived.** 76 conditions were tested; about 4 would pass p<0.05 by luck alone, and 3 did (Moon opposite Jupiter separating, July, New Moon), which is what chance predicts. The 2025–26 holdout had only 1 spike and 4 dumps, too few to confirm anything.
- **Vic's rules:** Moon conjunct Mars before dumps: no (p=0.32). Moon applying square Jupiter before spikes: no (p=0.27). Separating square before dumps: no (p=0.16). Leo (Sun or Moon) and December/Q4 with bigger moves: no. Venus retrograde: only 1 spike vs ~4 expected (fewer rallies), but dumps were not more common. Watch list only.
- **Market mood is real and held up out of sample.** BTC above its 50-day average: next 7 days averaged +2.3%, up 58% of the time. Below: about 0%, up 49%. Holdout 2025–26: +0.3% vs −1.2%.
- **Now (Dec 7):** BTC $47.6K, far below its 50-day average ($68.4K), down 37% in 30 days, from a $124.7K high (2025-10-06). Deep downtrend; likely part of why the copied whales did badly this week.

## Next
- Tag each paper trade with BTC mood (above/below 50-day average) and split /pnl by it.
- Rerun this study yearly; keep anything that shows up again as a hypothesis, not a rule.

Script: `btc_spike_study_20261207.js` (uses the Backtest Lab engine). Full output: `btc_spike_study_20261207.json`.
Not financial advice.
