# Choosebot job: Strange World character looks (fal) — 2026-12-11

Repo: VicHecho/ChooseYourDestiny- (pull first)
Folder: strange-world/characters/

Run once, from the repo root:

```
git pull -q --rebase
pip install -q fal-client
cd strange-world/characters
python3 fal_character_jobs_20261211.py looks --dry-run
python3 fal_character_jobs_20261211.py looks --push
```

- Needs FAL_KEY set in your environment. Don't print it, write it to a file or commit it.
- Makes 2 look options for each of SW-P01, SW-P02, SW-P03 and 1 sheet per prop (guitar, rocking chair). About $0.85 total.
- Saves PNGs into strange-world/characters/<ID>/ and pushes them to GitHub.
- Reply to Vic with: done/failed, and the list of saved files. If a model ID is rejected, report the exact error; don't swap models on your own.
- Do NOT run the `build` stage. That waits for Vic's picks.
