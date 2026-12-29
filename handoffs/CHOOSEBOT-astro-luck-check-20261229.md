# For Choosebot: holiday tracking live + astro/holiday luck check (Dec 29 2026, paper and research only)

Repo: VicHecho/ChooseYourDestiny-, branch main. Nothing here trades or touches any wallet. Don't print or change
secrets (Telegram token, chat id, Solana RPC URL).

## 0. Before you start
Pull the latest main. Check that `grep -c "def holiday_tag" trading/whalebot/whalebot_20261120.py` prints 1
(PR #14 merged). If it prints 0, stop and say "PR #14 isn't merged yet".

## 1. Put holiday tracking live (the whalebot)
`python3 -m py_compile trading/whalebot/whalebot_20261120.py`, then restart the whalebot exactly the way you did
earlier on Dec 29 (same state file and environment variables). Nothing posts right away: at the next daily desk run
(00:15 UTC, 7:15 PM ET) it quietly loads ~300 days of BTC/ETH/SOL history for `/holidays`.

## 2. Astro + holiday luck check (research, a minute or two)
```
cd <repo>/trading/stockdesk
python3 astro_luck_check_20261229.py --offline ~/trading/stockdesk_out/daily --out ~/trading/stockdesk_out
```
It uses the same cached daily prices as the Dec 29 stress test (no downloads). If that folder is missing, stop and
say so. If the report says "holiday conditions SKIPPED", stop: step 0 was not done.

## 3. Where the results go
1. Copy `~/trading/stockdesk_out/astro_luck_check_<date>.txt` and `.json` to `trading/research/results/`.
2. Push to **main** with the git safety rule: full clone, `git pull --rebase` first, `git add` those two paths only
   (never -A), check `git diff --cached --stat` before committing, and stop if it shows any deletions or more than
   10 files.
3. Upload the `.txt` to Shopify Files.
4. Reply to Vic with: the commit id the bot is running, the results commit id, the VERDICT line, and the full
   `.txt` report.
