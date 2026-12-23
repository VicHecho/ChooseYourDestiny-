# For Choosebot · keep every file on the renders branch (20261223)

Your "HTM daily drafts (2026-12-22)" push to `renders` (commit 1a6ef43, Dec 22, 9:00 AM ET) replaced the branch's files with a copy of main's and dropped 84 render files from the tip: every The Zodiac Sagittarius final, the Holly and early Earthy Provisions finals, the juniper and Holly long-forms, the A New Door and MALLWORLD: Amenti loops, the Day 7 Full Day video and the choose-clips. Nothing was lost (they're in history) and Claude put them back on Dec 23 (commit e156947).

From now on, when you push to `renders`:
1. Start from the current `renders` tip (`git fetch origin renders`), never from main or a fresh tree.
2. Add only your new files (explicit paths) and commit on top of the tip. Never delete or replace files you didn't make in that push.
3. HTM daily drafts belong on `htm-daily`, not `renders`.
4. Check before pushing: `git diff --stat --diff-filter=D origin/renders HEAD` must print nothing.
