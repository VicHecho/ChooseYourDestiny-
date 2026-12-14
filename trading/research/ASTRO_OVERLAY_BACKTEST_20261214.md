# Astrology overlays on the BTC trend rule (2026-12-14)

Base: the 50-day trend rule (hold BTC when the previous close is above its 50-day average), 0.5% fee per switch, BTC daily 2015-09 to 2026-12. Train 2015–2022, test 2023–2026. Each overlay puts the rule in cash on days a sky condition is active (checked at 12:00 UTC of the holding day; sky positions are known in advance, so no look-ahead). "Also hold" variants test a bullish rule by holding when the condition is active even if the trend says cash. Control: each condition's calendar shifted by random 30+ day offsets, 300 times. Astronomy: the bot's own code. Script and full output: `astro_overlay_20261214.py` / `.txt`.

Benchmark: Sharpe 1.43 train / 1.13 test; +87%/yr / +38%/yr; worst drop −63% / −32%.

| Overlay | Days active | Sharpe change train / test | Beats shifted calendars |
|---|---|---|---|
| **Cash during Venus retrograde** | 7% | **+0.07 / +0.07** | 93% |
| Cash during Mercury retrograde | 19% | −0.08 / −0.07 | 83% |
| Cash in December | 8% | −0.24 / −0.05 | 17% |
| Cash in Q4 (Oct–Dec) | 26% | −0.76 / −0.51 | 2% |
| Cash during Moon conjunct Mars (orb 5/8/10) | 3–6% | +0.06…+0.01 / −0.14…−0.24 | 99–100% |
| Cash during Moon square Jupiter separating (orb 5/8/10) | 3–6% | −0.07…−0.10 / −0.21…−0.64 | 73–81% |
| Cash during Moon square Jupiter applying | 3–6% | −0.20…−0.33 / −0.22…−0.49 | 9–20% |
| Also hold during Moon square Jupiter applying | 3–6% | −0.15…−0.19 / −0.07…−0.16 | 23–60% |

- **Only Venus retrograde survived:** better in both periods, close to (not past) the 95% control bar.
- **Per episode:** BTC fell in 6 of the 7 Venus retrogrades since 2017 (−3% to −24%) and rose once (+5%). The overlay avoided losses of 15.4% (2017), 1.5%, 3.5%, 1.8%, 3.8%, gave up 1.0% (2020), and changed nothing in 2021–22 (the trend rule was already in cash). Most of the gain is the 2017 episode. Only 7 episodes, so this is promising, not proven.
- **Moon aspects** last 1–2 days, so the extra switching fees outweigh any effect; they made the test years worse at every orb. The bullish "Moon applying square Jupiter" rule hurt as well.
- **December / Q4 caution** cut returns: Bitcoin's year-end has often been strong.
- **Next Venus retrograde:** 2028-05-11 to 2028-06-23 (then 2029–30). The bot now paper-tracks "rule + Venus-retrograde cash" separately so the 2028 episode is a true out-of-sample test.

Not financial advice.
