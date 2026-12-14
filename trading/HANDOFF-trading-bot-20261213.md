# Handoff: Vic's trading bot project (as of 2026-12-13)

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
- Commands: `/add /remove /wallets /check <wallet> [days] /open /pnl /astro /trend /auto /size /sells /pause /resume /help`. Send `/check` one at a time (one audit at a time, a few minutes each).

## Results so far
- **Whale copying fails.** Week 2 (Dec 13) conservative: 5sNK 184 trades, 28% wins, −10.73 SOL; 4E4W 24 trades, 21% wins, −2.25 SOL; total −12.97 SOL. All mood-tagged trades so far were in a BTC downtrend. Plan: keep both on paper to get an uptrend comparison; no real money; remove 5sNK if it still loses after BTC turns up.
- **New candidates rejected:** DHr6 (launch sniper/launcher, −142.76 SOL real trading), ApEG (profit from 64 uncopyable snipes; copies lose about 2 SOL after the glitch fix). Gkqn is likely the same trader as ApEG; skipped. GMGN "Smart Money" is mostly snipers. Next search: KOL list, wallets that hold for minutes to days.
- **BTC spike study** (`research/BTC_SPIKE_STUDY_20261207.md`): no sky or calendar condition survived (76 tested, 3 hits = chance). Vic's rules not supported; Venus retrograde had fewer rallies (watch list). Market mood is real: BTC above its 50-day average → next week +2.3% avg vs ~0% below, held out of sample.
- **BTC trend backtest** (`research/BTC_TREND_BACKTEST_20261208.md`): 50-day rule +68%/yr, worst −63% vs hold +60%/yr, −84% (2015–2026, 0.5% fees); recent +38% vs +31%, worst −32% vs −66%. Robust 40–60 days; 20–30 days lose to fees. "Invest only in corrections" slightly lagged plain weekly buying.
- **SOL trend backtest** (`research/SOL_TREND_BACKTEST_20261208.md`): SOL's own average is fragile; **holding SOL only when BTC is above its average** beat holding at every length 40–200 days (2022–2026), smaller drops.
- **Candlestick patterns** (`research/CANDLESTICK_BACKTEST_20261213.md`): engulfing, pin bar and inside-bar breakout as a timing layer or with wick stops: 0 of 648 variants beat the trend rule in both train and test. Don't add them.
- **Friend's C++ 3/5-day crossover:** −9%/yr on BTC with fees (890 trades). Speed/C++ isn't the bottleneck.
- **Snipe astrology log** (`research/SNIPE_ASTRO_NOTES_20261207.md`): entries 1–3 (DHr6, ApEG, glitch trades). Observations only; Dec 7 snipes were one event seen twice; ApEG's New Moon snipes were its weakest.
- **Today (Dec 7–9 data):** BTC ~$47K, far below its 50-day (~$68K) and 200-day (~$70K) averages; SOL ~$59–61 below its averages. Signal: CASH.

## Pipeline for any new strategy
1. Write an exact rule. 2. Backtest on history with fees, train 2015–2022 / test 2023+, plus a sensitivity grid. 3. Only if it passes, add it as a separate paper record in the bot. 4. Judge after ~3 months. 5. Log everything tried, including failures.

## Open next steps (Vic picks)
- Astrology overlay on the trend signal (e.g., cash during Venus retrograde), tested with the same pipeline.
- Slow-whale search (GMGN KOL list, longer holds), audited with `/check`.
- Steady weekly buying as a baseline strategy in the bot.
- Weekly: paste `/pnl`, `/astro` and `/trend` or let the Sunday scorecard run; watch for the first 🔔 trend switch.
- Optional: update the Destiny Grid Trading Desk with this status.
