#!/usr/bin/env python3
"""Download every file listed in strange-world/characters/*/*-urls-*.txt that isn't in the repo yet.

python3 fetch_listed_files_20261212.py [--only rigged,walk,run] [--push]
Lines look like  name|https://...  (lines without a URL are notes and are skipped).
fal.media links expire, so run this soon after the files were made.
"""
import sys, glob, os, subprocess, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
only = None
if "--only" in sys.argv:
    only = sys.argv[sys.argv.index("--only") + 1].split(",")
got, missing = [], []
for lst in sorted(glob.glob(str(HERE / "*" / "*-urls-*.txt"))):
    folder = Path(lst).parent
    for line in open(lst):
        if "|" not in line:
            continue
        name, url = line.strip().split("|", 1)
        if not url.startswith("http"):
            continue
        if only and not any(k in name for k in only):
            continue
        dest = folder / name
        if dest.exists() and dest.stat().st_size > 0:
            continue
        try:
            urllib.request.urlretrieve(url, dest)
            got.append(str(dest.relative_to(HERE)))
            print("saved", got[-1], dest.stat().st_size)
        except Exception as e:
            missing.append(f"{name}: {e}")
            print("FAILED", name, e)
print(f"\n{len(got)} downloaded, {len(missing)} failed")
if "--push" in sys.argv and got:
    repo = HERE.parents[1]
    for cmd in (["add", "-f"] + [str(HERE / g) for g in got], ["commit", "-q", "-m", "Strange World: fetched listed fal files"], ["pull", "-q", "--rebase"], ["push", "-q"]):
        subprocess.run(["git", "-C", str(repo)] + cmd, check=True)
    print("Pushed to GitHub.")
