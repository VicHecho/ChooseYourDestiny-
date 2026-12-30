# Astro + holiday luck check: results (Dec 29 2026)

Run by ChooseBot on the VPS (results commit a1fcc72): `results/astro_luck_check_20261229.txt` (+ `.json`), also in
Shopify Files. Script: `stockdesk/astro_luck_check_20261229.py`, rules fixed before the run. Not financial advice.

## What was tested
The four momentum rows that passed the stress test (20-day breakout held 5/10/20 days, bull flag held 5 days) on BTC,
ETH and SOL, about 1,170 trades over 10 years. 47 conditions at 00:00 UTC of the entry day, the same tags the live bot
records: moon phase, moon sign, day ruler, Mercury and Venus retrograde, Moon aspects to Mars/Jupiter/Venus, and
holiday windows (3 days either side, run-up, just after). Each as "only trade when" and "skip when": 376 filters.

## Result: luck
- Real data: **19 filters passed.** On 100 fake calendars: **19.5 on average** (most 31; 95th percentile 28).
- The real calendar does no better than fake ones, so by the rules fixed in advance **every pass is treated as luck**.
- Holidays: the only holiday pass was "skip the holiday window" on the 20-day breakout held 20 days, and that passed
  in 21 % of fake calendars. No sign that holidays help or hurt our setups.
- Two single filters rarely passed on fake calendars: "skip when the Moon is conjunct Jupiter" (20-day breakout,
  5 days; 0 % of fakes) and "only on Moon days" (bull flag, 5 days; 1 %, but only ~20 trades per half). With 376
  filters tested, a few that rare are expected by chance. Not traded; the live tags keep logging them.

## Decision
- No astro or holiday filter goes into the momentum desk or the real-money tryout.
- The bot keeps tagging every trade (astro, BTC mood, holiday) and `/holidays` keeps logging daily moves, so if
  something shows up again in live data it can be retested with fresh trades the search never saw.
- Fits the earlier findings: BTC spike study (no sky or calendar condition survived) and the astro overlay
  (Venus retrograde cash rule was the only keeper, on the slow trend rule, not on these setups).
