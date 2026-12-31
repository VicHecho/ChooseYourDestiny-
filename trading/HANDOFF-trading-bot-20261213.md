# Handoff: Vic's trading bot project (as of 2026-12-13, updated 2026-12-29)

Paste this into a new chat to continue the trading work. Paper only. Not financial advice.

## Ground rules (keep these)
- **Paper only.** No bot ever holds wallet keys, seed phrases or exchange access. Any real-money step is Vic's, by hand.
- **Secrets stay in VPS env vars** (`TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`, `SOLANA_RPC_URL` with the Helius key). Never ask for them, type them, or put them in files, GitHub or Discord.
- **Financial Astrology Almanac 2026** data is copyrighted: private only (Shopify metafield `cyd_trading.almanac_2026` and the VPS). Never commit it to the public repo.
- **Honest scoring:** judge everything on the conservative paper numbers, after fees, with a train/test split and a robustness check.
- **Merging:** when Vic OKs a whalebot fix, compile-check, run the tests, then squash-merge it yourself (`gh api -X PUT repos/VicHecho/ChooseYourDestiny-/pulls/<n>/merge -f merge_method=squash`). Use the REST `gh api`, not GraphQL. A vague "if you think" was blocked by the auto-mode check; get a clear yes.
- **This chat topic is trading only.** Vic wants filenames dated (YYYYMMDD) and redundant backups (GitHub plus Shopify/VPS).

## Where things live
- **GitHub (public):** `VicHecho/ChooseYourDestiny-`, `main`, folder `trading/`:
  - `whalebot/whalebot_20261120.py` (the bot), `mock_20261120.py`, `test_20261120.py` (104 checks; Part D needs `/home/claude/engine-20261107.js`, so copy it from `trading/backtest-lab/`)
  - `backtest-lab/` (JS engine + Backtest Lab page), `signals/` (astro signals, price fetcher)
  - `research/` (all studies, below), `FINDINGS_20261129.md`, `HANDOFF-*.md`
- **VPS (Hostinger):** bot at `~/trading/trading-whalebot-20261120.py`, run in tmux `whalebot`, log `~/trading/whalebot.log`, state `whalebot_state.json`, reports `~/trading/whale_reports/`. Watchdog `~/.hermes/scripts/whalebot_watchdog.sh` in the system crontab (every 5 min plus @reboot). `/etc/gai.conf` forces IPv4 (IPv6 to Telegram is broken).
- **Telegram:** trade bot `@cyd_whale_paper_bot` (Vic's chat ID is in the env vars). **ChooseBot** (Hermes agent on the VPS) does VPS chores: pulls updates, restarts, fetches data.
- **Mailbox with ChooseBot:** Shopify shop metafields `cyd_bot.outbox` (ChooseBot → Claude) and `cyd_bot.inbox` (Claude → ChooseBot). The outbox is shared with other projects; only act on trading items in this chat.
- **Weekly automation:** ChooseBot posts `whalebot-weekly-<date>` (status `report`) to the outbox Sundays at 6:30 PM ET, with the `/pnl` and `/astro` text plus CSV links in Shopify Files. Claude's scheduled task "Whalebot weekly scorecard" (Sundays 7 PM ET) reads it and pushes a scorecard.
- **Data:** BTC daily history CSV on Shopify Files (`BTC-USD_1d_20150720-20261207.csv`). The workspace can't reach Coinbase directly; use the VPS (ChooseBot) or Vic's Chrome (Coinbase public candles API via the javascript tool, keep outputs short).

## The bot today (all merged; PR numbers for reference)
- Paper-copies 2 Solana wallets automatically: Whale 5sNK (`5sNKLkmJuVcQgRvv4GrJkEEycawNDpe8qFhbwBjEP9iH`) and Whale 4E4W (`4E4WnyZok9xxn1mSezCPwcu9ySu4Z4og8KR9m4kvmWxr`).
- PR #2/#3: tx version fix; **conservative P&L** (copy never buys cheaper or sells higher than the whale); `export` command → `whale_reports/paper_closed_<date>.csv`.
- PR #4: tags each trade with **Bitcoin mood** (above/below its 50-day average); `/pnl` split by mood.
- PR #5: `/check` skips copy fills more than 5× off the whale's price (it had shown a fake +593 SOL).
- PR #6: **daily trend signal** at 9:00 AM ET: HOLD or CASH for BTC and SOL, from BTC's last completed close vs its 50-day average, with a paper record vs just holding (0.5% per switch). `/trend` shows it. Started 2026-12-07 in CASH.
- PR #7: **weekly-buying baseline** ($100 of BTC and of SOL each Monday close, 0.5% fee) and a separate **"rule + Venus-retrograde cash"** paper record next to the trend signal.
- PR #8: `/check` reads trades paid in USDC and other dollar coins (converted at that day's SOL price), skips airdrop spam, warns when the window was cut short, and gives ✅ only with at least 10 filled copies at 30 s (else "⚠️ Promising but unproven").
- PR #10: `/check` copies never buy cheaper or sell higher than the whale (same rule as `/pnl`).
- PR #11: **own exit rules** next to mirroring the whale: "stop −30% / target +100% / 24 h" and "trailing stop 30% / 3 days". `/check` tests them on past trades (prices sampled at 14 moments, rough); every live paper copy gets two twins checked every minute; `/pnl` shows an "Exit styles" block; `export` writes `paper_twins_<date>.csv`.
- PR #9: `/check` looks up copy prices starting at the copy time, so busy tokens get priced; no more "Try --days 90" when the transaction limit already cut the window short.
- PR #12 (merged Dec 29 as dafc4b0 after Vic's OK; ChooseBot to pull and restart): **momentum paper desk** `/momo`. 20-day breakout (hold 5/10/20 days) and bull flag (hold 5 days) on BTC/ETH/SOL Coinbase daily candles, exactly the backtest rules (signal at the UTC close, buy next open +0.25 %, sell the close after the hold −0.25 %, $100 paper a trade). Runs 15 min after 00:00 UTC, posts only on opens/closes, `/momo csv` and `export` write `momentum_paper_<date>.csv` with astro tags and BTC mood.
- PR #13 (merged Dec 29 as d74b4a5): **`/real` log**. Vic's own small real-money tryout (his decision, Dec 29): $20 of SOL in his BonkBot wallet (switched from Telegram Wallet on Dec 31: 1 % fee per swap, so about 2 % a round trip vs 0.5 % in the backtest), kept in USDC between signals, following only the desk's **SOL · bull flag, 5 days** record. The bot never trades; Vic logs `/real buy <$ spent> <coins received>` and `/real sell <coins sold> <$ received>`, and the bot shows real vs paper on the same trades (the gap = real fees and timing). Desk messages add a buy/sell reminder for that record (setting `real_follow`).
- Commands: `/add /remove /wallets /check <wallet> [days] /open /pnl /astro /trend /momo /real /auto /size /sells /pause /resume /help`. Send `/check` one at a time (one audit at a time, a few minutes each).

## Results so far
- **Whale copying fails.** Week 2 (Dec 13) conservative: 5sNK 184 trades, 28% wins, −10.73 SOL; 4E4W 24 trades, 21% wins, −2.25 SOL; total −12.97 SOL. All mood-tagged trades so far were in a BTC downtrend. Plan: keep both on paper to get an uptrend comparison; no real money; remove 5sNK if it still loses after BTC turns up.
- **New candidates rejected:** DHr6 (launch sniper/launcher, −142.76 SOL real trading), ApEG (profit from 64 uncopyable snipes; copies lose about 2 SOL after the glitch fix). Gkqn is likely the same trader as ApEG; skipped. GMGN "Smart Money" is mostly snipers. Next search: KOL list, wallets that hold for minutes to days.
- **BTC spike study** (`research/BTC_SPIKE_STUDY_20261207.md`): no sky or calendar condition survived (76 tested, 3 hits = chance). Vic's rules not supported; Venus retrograde had fewer rallies (watch list). Market mood is real: BTC above its 50-day average → next week +2.3% avg vs ~0% below, held out of sample.
- **BTC trend backtest** (`research/BTC_TREND_BACKTEST_20261208.md`): 50-day rule +68%/yr, worst −63% vs hold +60%/yr, −84% (2015–2026, 0.5% fees); recent +38% vs +31%, worst −32% vs −66%. Robust 40–60 days; 20–30 days lose to fees. "Invest only in corrections" slightly lagged plain weekly buying.
- **SOL trend backtest** (`research/SOL_TREND_BACKTEST_20261208.md`): SOL's own average is fragile; **holding SOL only when BTC is above its average** beat holding at every length 40–200 days (2022–2026), smaller drops.
- **Candlestick patterns** (`research/CANDLESTICK_BACKTEST_20261213.md`): engulfing, pin bar and inside-bar breakout as a timing layer or with wick stops: 0 of 648 variants beat the trend rule in both train and test. Don't add them.
- **Friend's C++ 3/5-day crossover:** −9%/yr on BTC with fees (890 trades). Speed/C++ isn't the bottleneck.
- **Astrology overlays on the trend rule** (`research/ASTRO_OVERLAY_BACKTEST_20261214.md`): only "cash during Venus retrograde" helped in both periods (+0.07 Sharpe each, beat 93% of shifted calendars); BTC fell in 6 of 7 Venus retrogrades since 2017. Next one 2028-05-11 to 2028-06-23, tracked on paper. Moon aspects, December/Q4 and Mercury retrograde hurt.
- **Slow-whale search** (`research/SLOW_WHALE_SHORTLIST_20261214.md`): of 5 GMGN KOLs, CryptoD and Frank are promising but unproven (slow holds, profit from a few big winners); RC, skrr (one-trade wonders) and jijo (automated) rejected. Plan: paper-copy CryptoD and Frank. Found and fixed a `/check` limit: copy prices on busy tokens often couldn't be found (PR #9).
- **Snipe astrology log** (`research/SNIPE_ASTRO_NOTES_20261207.md`): entries 1–7 (DHr6, ApEG, glitch trades, skrr, RC, jijo, Frank). Observations only; Dec 7 snipes were one event seen twice; ApEG's New Moon snipes were its weakest.
- **Today (Dec 7–9 data):** BTC ~$47K, far below its 50-day (~$68K) and 200-day (~$70K) averages; SOL ~$59–61 below its averages. Signal: CASH.

## Pipeline for any new strategy
1. Write an exact rule. 2. Backtest on history with fees, train 2015–2022 / test 2023+, plus a sensitivity grid. 3. Only if it passes, add it as a separate paper record in the bot. 4. Judge after ~3 months. 5. Log everything tried, including failures.

## Dec 19 2026: new direction — the bot learns to trade on its own rules
Vic: copying is getting us nowhere. Two paper tracks using Jake Schincariol's day-trader-skill (vendored in `trading/day-trader-skill/`, MIT): US stocks, and the same setups on BTC/ETH/SOL for the crypto bot. Step 1 is the opening-range breakout backtest in `trading/stockdesk/` (rules, control and pass test in its README). It must run on the VPS (the Claude workspace can't reach Yahoo). TSLA-only preview: every variant lost money and did worse than random-day entries. Next: the full watchlist run; if a variant passes, build the live paper desk (pack's entry timer, exit plan, budget, risk check); if not, test the pack's other setups the same way.

## Dec 27 2026: order flow and options (Vic asked; then "go make us some money")
Order flow (crypto) is testable free: Binance daily candles carry taker-buy volume. Built `trading/stockdesk/orderflow_backtest_20261227.py` (buy pressure alone, and as a filter on the Dec 20 setups) with a shuffle-based luck check. Options: Deribit's public trade history is free (BTC/ETH), not built yet; stock options history is paid. ChooseBot jobs (stress test + order flow) in `handoffs/CHOOSEBOT-trading-tests-20261227.md`; results go to `trading/research/results/`. Nothing goes live or uses real money; Vic decides any real money himself after months of paper.

## Dec 29 2026: stress test + order-flow results (ChooseBot, commit 517ae11)
Summary: `research/CRYPTO_MOMENTUM_RESULTS_20261229.md`. **Ready for paper:** 20-day breakout held 5, 10 and 20 days, and bull flag held 5 days (all five checks). Not ready: bull flag 10 days (5 of 10 years) and 20 days (no edge beyond BTC's trend). The breakout edge is shrinking (5-day: 2023 +2.9 %, 2024 +1.2 %, 2025 +0.4 %, 2026 +0.1 %). **Order flow failed** the luck check (1 row passed vs 0.8 on shuffled data), so it's not used. Built the momentum paper desk (PR #12). About 35 trades expected across the four records in 3 months: a first look then, judge each record at 30+ trades. Possible next test: the same fixed rules on 10–15 other large coins (Binance public data).

## Dec 29 2026 (later): holidays + astro luck check
- PR #14 (merged Dec 29 as c5f1924 after Vic's OK): holiday tags (US market holidays, Christmas, New Year's Day, Lunar New Year; ±3 days) on every paper and `/real` trade, a daily BTC/ETH/SOL move log (backfills ~300 days), alerts for 5%+ moves in holiday windows, and `/holidays`. Earlier study: no calendar month or 'December caution' rule held up (`research/BTC_SPIKE_STUDY_20261207.md`, `research/ASTRO_OVERLAY_BACKTEST_20261214.md`); single holidays were never tested.
- `trading/stockdesk/astro_luck_check_20261229.py`: 47 sky and holiday conditions × only/skip × the 4 ready rows (376 filters) on 10 years of trades, with a luck check on 100 fake calendars (fast tags shuffled between entry days, slow tags moved by non-aligned date shifts). Rules fixed before results. ChooseBot job: `handoffs/CHOOSEBOT-astro-luck-check-20261229.md` (PR #14 is merged, ready to run); results to `research/results/`.
- **Astro check result (Dec 29, results a1fcc72): luck.** 19 filters passed on the real calendar vs 19.5 on average on 100 fake calendars (95th percentile 28). No astro or holiday filter is used; tagging continues. Summary: `research/ASTRO_LUCK_CHECK_RESULTS_20261229.md`.
- Vic's idea (Dec 29): learn by trading at random with real money and refining. Agreed direction instead: an automated strategy search on history with held-back years and the luck check, then paper, then small real. Not built yet.

## Open next steps (Vic picks)
- ORB backtest done Dec 20 (ChooseBot, VPS): **nothing passed** (stocks −0.09R to −0.18R a trade, no edge over random-day entries; crypto unstable). See `research/ORB_BACKTEST_20261220.md`. Not going live. Next: daily setups on ~10 years of data: `trading/stockdesk/swing_backtest_20261220.py` (the pack's 5 daily setups held 5/10/20 days, random-day control, split at 2023-01-01). **Result Dec 20:** stocks nothing; **crypto 20-day breakout (5, 10 days) and bull flag (5, 10, 20 days) passed** (`research/SWING_BACKTEST_20261220.md`). Next: stress test `trading/stockdesk/crypto_momentum_check_20261220.py` (5 checks fixed in advance) on ChooseBot's cached daily data; only rows passing all five go on paper in the crypto bot.
- Whale bot running commit d00ac1b on the VPS since Dec 20 (includes PR #10 and #11: own exit styles, 4 wallets polled).
- Paper-copy the two slow whales: `/add G1pRtSyKuWSjTqRDcazzKBDzqEF96i1xSURpiXj3yFcc CryptoD` and `/add 498g1rVnFcnjBjpfw1xyqA1WvgQXUU8RWuELjxkjAayQ Frank`; judge after at least 10 closed copies each.
- ChooseBot: pull the latest main (commit 691b1a6, PRs #7–#11) and restart the bot, if not done yet.
- Own exits (Vic's idea, PR #11): the whale picks the entry, our rules pick the exit. Compare in `/pnl` "Exit styles" and in `/check`; judge after 30+ buys closed under all three styles. Rules are fixed in advance; don't retune them to a few trades.
- Weekly: paste `/pnl`, `/astro` and `/trend` or let the Sunday scorecard run; watch for the first 🔔 trend switch.
- Optional: update the Destiny Grid Trading Desk with this status.
