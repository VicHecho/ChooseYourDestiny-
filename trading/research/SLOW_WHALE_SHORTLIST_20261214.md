# Slow-whale shortlist (GMGN KOL list, 30 days, 2026-12-14)

Goal: wallets that trade slowly enough to copy by hand (tens to a few hundred buys a month, not thousands). Source: GMGN Rank → KOL → 30D. Most KOLs made 1,000–40,000 trades a month and were skipped.

| Name (GMGN) | Address | 30-day buys / sells | 30-day PnL | Win rate | Followers tracking |
|---|---|---|---|---|---|
| Frank | 498g1rVnFcnjBjpfw1xyqA1WvgQXUU8RWuELjxkjAayQ | 101 / 90 | +13.1% (+$66.3K) | 43.2% | ~29K |
| RC | DxM1hfY8FQ8dNGrucuJzhJcF8KRbjk8WBwrgKvQ9spPv | 69 / 136 | +21.7% (+$25.5K) | 41.5% | — |
| CryptoD | G1pRtSyKuWSjTqRDcazzKBDzqEF96i1xSURpiXj3yFcc | 61 / 134 | +27.8% (+$14.2K) | 28.6% | ~37K |
| jijo | 4BdKaxN8G6ka4GYtQQWk4G4dZRUTX2vQH9GcXdBREFUk | 512 / 293 | +32.8% (+$17.2K) | 63.1% | — |
| skrr | B6f55KyfEBmbc8PwV7M6oWSp3Z6A1WB5yLuJxSzZZsKR | 410 / 462 | +49.4% (+$52.3K) | 29.6% | — |

Skipped: gake (only 10 buys, ~104K followers), the top KOLs by profit (thousands of trades).

Risk to check with `/check`: famous KOLs have tens of thousands of copy-bots following them, so the price often jumps in the seconds after they buy. A copier 30 s late may pay much more than the KOL did, and some KOLs sell into their followers. Low win rates (29–43%) mean the profit depends on a few big winners; the audit's "top 3 tokens" share shows that.

Next: `/check` each, one at a time; keep only wallets with a positive copy result at 30 s after the glitch guard, no reliance on launch snipes, and holds mostly over a minute.

## Results (`/check` after PR #8, Dec 14 2026)

| Wallet | Verdict | Why |
|---|---|---|
| CryptoD | **Paper-copy** (promising, unproven) | Slow swing trader: 20 trades Dec 10–14, +220 SOL, top 3 tokens = 81% of profit. A 30-s copier made money, but on only 4 filled copies, below the 10 needed. |
| Frank | **Paper-copy** (promising, unproven) | 10 complete trades in 26 days, 7 wins, +298.8 SOL. Buys established tokens (none earlier than ~1 h after launch except one tiny snipe) and holds 2 min to 8.6 days (median ~18 h), about 45 SOL per trade. But one token (TWO, +206 SOL) is 69% of the net and the top 3 are 94%; without the top 3 he is slightly negative. Copy prices were found for only 1–2 of 10 trades, so `/check` can't judge copying (see the limit below). |
| RC | Rejected | One trade (Warren, +370 SOL) carries the result; only 15 trades; a copier loses at every delay. 94 trades were paid in USDC; 9,855 junk transactions skipped. |
| skrr | Rejected | One token (DCTY, +696 SOL) carries everything; a copier breaks even. (Frank also held DCTY: +711 SOL, bought before his window, so not counted.) |
| jijo | Rejected | Automated wallet: about 10,000 non-trade transactions a day, so the check covered 1 day. Holds 809 SOL of a token ("Popus") it never bought. |

**Limit found in `/check`:** to price a copy, it reads at most 600 market transactions starting at the whale's own buy. On a busy token that can cover only a few seconds, so no copy price is found for a 30- or 60-second delay (and the 30/60-s lookups reuse the 5-s window). This is the likely reason only 1–2 of Frank's 10 trades filled. Fixed in PR #9 (Dec 14): the lookup now starts at the copy time, and the "Try --days 90" advice is no longer given when the transaction limit cut the window short. Re-run `/check` on Frank after ChooseBot redeploys to see real copy numbers.

**Frank re-checked after PR #9 (Dec 14, 22:00 ET):** copy prices found for 9 of 10 trades (the launch snipe was skipped as a price glitch). A 0.5 SOL copier would have made +2.87 / +3.71 / +15.33 SOL at 5 / 30 / 60 s, but won only 3 of 9, and **without TWO it loses at every delay** (−0.30 / −0.37 / −0.66 SOL). His small wins don't survive the copy delay and fees (LIANG: he made +10 SOL on a 2-minute flip; a copier lost). The 60-s TWO copy (+16 SOL on 0.5, about 32×, vs his own ~13×) is almost certainly one bad fill price: `/check`, unlike the paper record, still lets a copy buy cheaper than the whale. Verdict unchanged: paper-copy only; a copier needs him to keep landing rare big winners.

**Next:** paper-copy CryptoD and Frank in the bot. The live paper copy uses the real price at the moment of copying (never cheaper than the whale), so it measures the follower price jump that `/check` couldn't. Judge after a few weeks and at least 10 closed copies each.
