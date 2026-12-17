
## Backup copy in the repo (2026-12-09)
This folder mirrors /home/claude/htm/pipeline (without out/, sheets/, work/ and rt/node_modules).
To run it in a fresh session:
1. Clone the repo to /home/claude/chooseyourdestiny- and check out main (the scripts use that path).
2. `mkdir -p /home/claude/htm && cp -r tools/htm-pipeline /home/claude/htm/pipeline && cd /home/claude/htm/pipeline/rt && npm install`
3. Previous day's HTML comes from `daily/<date>/` on branch htm-daily (`git checkout htm-daily -- daily/<date>` into the main worktree).
4. Wallpaper: Shopify Files `cyd-htm-day-DD.jpg` → `/home/claude/htm/wall/<date>.jpg`.
5. Posts file goes to `/home/claude/htm/htm-day-DD-posts-YYYYMMDD.md`; then `ship2.sh <out> <date> <day>`.
If a day was skipped, pass `prev_day=<last built day>` to `build(...)` (Day 9 was built from Day 7).

## Days 14-20 (built 2026-12-13 with gen7/)
`gen7/` builds a December day folder from `gen7/spec7.py` (text, scene visuals, Glitch stills, posts):
`python3 gen7/mk7.py 15` → `days/dec15/` + `/home/claude/htm/htm-day-15-posts-20261215.md`, then `gen.py`, `verify.py`, `shoot4.sh`, and `gen7/ship7.sh 15`
(ship7.sh pushes to htm-daily from a separate worktree, so the main checkout never changes branch).
From Day 15 the previous day's pages come from `out/decNN` (set in each config). verify.py now samples the old wallpaper from the middle of
the image data: days whose wallpapers share the same top design encode identical first kilobytes, which gave false "previous wallpaper" failures.

## Added Dec 17 (built Days 21–31 in one run)
- `gen7/spec8.py`: Days 21–31 (merged into spec7.DAYS by mk7.py). `python3 gen7/mk7.py 21 … 31`, then gen/verify per day, `ship7.sh N`.
- Vault voice must stay ≤ 140 words: two-word day names (twenty one…) leave room for a 5-word frequency line, so `freq=` is set per day.
- verify.py false alarms seen: "previous wallpaper still embedded" when two wallpapers share a flat region (Day 26), and
  "previous code" when the new code contains the old one as a substring (Day 31: 185214321 contains 1852143).
- Don't name a scene variable `S`, `s`, `t`, `e` or `mid` (S is the scene lookup). Briefing scenes have `IFig`, not `Me`.
