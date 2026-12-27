# For Choosebot: two trading tests, Dec 27 2026 (paper only, research only)

Vic said "go" (Dec 27). Two backtests to run on the VPS. Nothing live changes: don't touch the running whale bot, its
settings or any wallet. Never print or share keys or tokens. Both scripts only read free public price data.

## 1. Crypto stress test (pending since Dec 20)
Reuses the daily prices already downloaded on Dec 20 (no downloads, finishes in seconds):
```
python3 trading/stockdesk/crypto_momentum_check_20261220.py --offline ~/trading/stockdesk_out/daily --out ~/trading/stockdesk_out
```
If `~/trading/stockdesk_out/daily` is gone, run it without `--offline ...` (it then downloads BTC, ETH and SOL from Yahoo).

## 2. Order-flow test (new)
Downloads about 300 small monthly files from Binance's public data site (data.binance.vision) once, then runs:
```
python3 trading/stockdesk/orderflow_backtest_20261227.py --out ~/trading/stockdesk_out
```
A few minutes. If data.binance.vision refuses the server (HTTP 403 or 451: location blocked), stop and say so; don't
try other sites or proxies.

## Where the results go
1. Copy the four result files into the repo:
   `trading/research/results/crypto_momentum_check_<date>.txt` and `.json`,
   `trading/research/results/orderflow_backtest_<date>.txt` and `.json`
   (from `~/trading/stockdesk_out/`). Don't commit the downloaded price files (`daily/`, `binance/`, `bars/`).
2. Push to **main** with the git safety rule: full clone, `git pull --rebase` first, `git add` those four paths only
   (never -A), check `git diff --cached --stat` before committing, and stop if it shows any deletions or more than 10 files.
3. Upload the two `.txt` files to Shopify Files.
4. Send Vic both report texts, and the commit id.
