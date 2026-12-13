
## Backup copy in the repo (2026-12-09)
This folder mirrors /home/claude/htm/pipeline (without out/, sheets/, work/ and rt/node_modules).
To run it in a fresh session:
1. Clone the repo to /home/claude/chooseyourdestiny- and check out main (the scripts use that path).
2. `mkdir -p /home/claude/htm && cp -r tools/htm-pipeline /home/claude/htm/pipeline && cd /home/claude/htm/pipeline/rt && npm install`
3. Previous day's HTML comes from `daily/<date>/` on branch htm-daily (`git checkout htm-daily -- daily/<date>` into the main worktree).
4. Wallpaper: Shopify Files `cyd-htm-day-DD.jpg` → `/home/claude/htm/wall/<date>.jpg`.
5. Posts file goes to `/home/claude/htm/htm-day-DD-posts-YYYYMMDD.md`; then `ship2.sh <out> <date> <day>`.
If a day was skipped, pass `prev_day=<last built day>` to `build(...)` (Day 9 was built from Day 7).
