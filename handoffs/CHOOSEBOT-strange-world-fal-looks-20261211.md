# Choosebot job: Strange World front views (fal) — 2026-12-11 (v2)

SUPERSEDES the earlier "looks" version of this file. Do not run a "looks" or "build" stage: they no longer exist.
Only run this after Vic says yes in chat.

```
cd ChooseYourDestiny- && git pull -q --rebase
pip install -q fal-client
cd strange-world/characters
python3 fal_character_jobs_20261211.py front --only SW-P01 SW-P02 SW-P03 --dry-run
python3 fal_character_jobs_20261211.py front --only SW-P01 SW-P02 SW-P03 --push
```

- Needs FAL_KEY in your environment. Never print it, write it to a file or commit it.
- 3 images at 1K, about $0.24 total. If the fal balance can't cover it, stop and tell Vic. Don't look for a workaround.
- Then STOP. The back views wait for Vic to approve the fronts.
- Reply to Vic: done/failed, the saved file names, and the exact error if a model ID is rejected (don't swap models yourself).
