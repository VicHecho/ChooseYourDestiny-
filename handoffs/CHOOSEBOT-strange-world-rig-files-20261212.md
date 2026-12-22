# Choosebot job: fetch Strange World rig files (fal) — 2026-12-12

Chrome on the Mac mini blocked the downloads. These are public fal.media links, so just fetch them.

```
cd ChooseYourDestiny- && git pull -q --rebase
cd strange-world/characters
python3 fetch_listed_files_20261212.py --only rigged,walk,run --push
```

- No fal key needed, nothing is spent: it only downloads files that already exist.
- Expect about 31 files (4 characters x rigged/walk/run in GLB and FBX, plus armature-only GLBs). SW-P02-rigged-20261212.glb is already in the repo.
- Reply to Vic: how many downloaded, any that failed.
