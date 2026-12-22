# Choosebot: The Zodiac Sag Ep 12 render (today) + git safety rule — 2026-12-13

## 1. Render today's Zodiac now (it airs 6:00 PM ET)
Folder: the-zodiac/2026-12-13/ on main (READY is there). Episode: Sag Ep 12, "Legend: William Blake".
Follow the-zodiac/README.md exactly:
- One voice file from the Voice script in the-zodiac-sag-ep12-posts-20261213.md (regular HTM voice, one take, ~1 s breath between paragraphs, follow any pronunciation note).
- `python3 tools/zodiac_render_mp4.py the-zodiac/2026-12-13 <voice.wav> <out.mp4>`; check the printed JSON: no scene shorter than ~2 s.
- Push to branch `renders` (not main): the-zodiac/2026-12-13/final/the-zodiac-sag-ep12-final-20261213.mp4 and the-zodiac-sag-ep12-voice-20261213.wav.
- Send Vic the MP4 on Discord. Claude's 4:47 PM check makes the cover and schedules it for 6:00 PM.

## 2. Git safety (new rule, starting now)
This morning the commit "HTM daily drafts (2026-12-13)" (c1e4d6e, Choose_BOT) deleted 1,708 files from main. It was made from a partial copy of the repo. Claude restored them (55b0ce1).
From now on, before any commit:
1. Work in a full clone: `git fetch --all && git checkout <branch> && git pull --rebase` (never a sparse or partial checkout for commits).
2. Stage only the files you made: `git add <exact paths>` (never `git add -A` / `git add .` / `git commit -a`).
3. Check before pushing: `git diff --cached --stat`. If it shows any deletions you didn't intend, or more than ~50 files changed, stop and tell Vic instead of pushing.
4. HTM drafts belong on branch htm-daily; renders on renders; main only for files Claude asked you to put there.
