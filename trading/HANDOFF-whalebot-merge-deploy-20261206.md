# Handoff for the trading bot chat: whalebot merge + deploy (2026-12-06)

## What happened
- PR #2 "whalebot: support Solana tx version 1" (branch whalebot-tx-v1-fix) sat unmerged since Nov 30, so the live bot kept hitting RPC error -32015.
- Merged Dec 6 from the Earthy Provisions chat (squash, main ee0037b). Two extra fixes went in first:
  1. `account_keys(None)` crashed when `tx()` skipped a transaction: now `(tx or {}).get("meta")`.
  2. `_tx()` and `history()` retry with maxSupportedTransactionVersion 0 if the RPC rejects 1 (error -32602).
- Vic had Choosebot pull main and restart @cyd_whale_paper_bot.

## Automate it from now on
1. **Merge your own PRs.** When Vic OKs a whalebot fix, merge it yourself instead of leaving it open:
   `gh api -X PUT repos/VicHecho/ChooseYourDestiny-/pulls/<n>/merge -f merge_method=squash`
   (If it says "not mergeable" right after a push, wait about 20 s and retry; GitHub is still recomputing.)
   Before merging: `python3 -m py_compile` the file, and check that anything returning None is handled by its callers.
2. **Deploy without Vic.** Ask Vic to give Choosebot a standing rule: "When main changes anything under trading/whalebot/, pull and restart @cyd_whale_paper_bot, then post one line to Vic (commit + bot back up / error)." Then a merge = a deploy.
3. **Confirm it worked.** After a deploy, confirm the next /pnl run is clean. Vic's weekly Sunday reminder (6:57 PM ET: /pnl + /astro) is the backstop.
4. Never put the bot token, Helius key or wallet keys in a PR, commit, log or Discord.
