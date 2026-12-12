#!/usr/bin/env python3
"""Strange World character jobs on fal.ai (run by Choosebot on the VPS).

Two stages, so Vic approves a look before anything else is spent:

  1. looks  - two full-body reference options per character (+1 per prop)
     python3 fal_character_jobs_20261211.py looks --push

  2. build  - from Vic's picks: in-world portrait, turnaround sheet, 3D model (.glb)
     python3 fal_character_jobs_20261211.py build --pick SW-P01=1 SW-P02=2 SW-P03=1 --push

Options: --only SW-P02 (one character)   --dry-run (print the requests, spend nothing)

Needs: pip install fal-client   and FAL_KEY in the environment (never in a file or a commit).
Outputs land in strange-world/characters/<ID>/ with a numeric date in every name,
plus jobs-log-<date>.json listing every request and result URL.
Rough cost: looks ~$0.85 for the pilot cast, build ~$0.65 per character, ~$0.40 per prop.
"""
import argparse, datetime, json, os, subprocess, sys, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
CAST = json.loads((HERE / "characters-20261211.json").read_text())
DATE = datetime.datetime.now().strftime("%Y%m%d")
STYLE = CAST["style_lock"]
M = CAST["models"]

def sheet_prompt(c):
    return (f"{STYLE}. Full-body character reference of {c['name']}: {c['look']}. "
            "Standing straight, facing the camera, relaxed A-pose with arms slightly away from the body "
            "and feet a little apart. The whole figure is in frame from the top of the head (or hat) to the "
            "shoes with empty margin all around, centered. Empty hands. Plain flat mid-gray background, "
            "soft even studio light, no cast shadows, nothing on the ground, no text, no logo, no watermark.")

def prop_prompt(p):
    return (f"{STYLE}. Single prop reference: {p['look']}. Centered and whole in frame with margin, "
            "plain flat mid-gray background, soft even studio light, no shadows, no hands, no text.")

def portrait_prompt(c):
    return ("Keep this exact character from the reference image: same face, build, skin tone, hair and "
            f"outfit. New shot: {c['portrait_scene']}. Night scenes: cold moonlight from upper left with "
            "warm lantern glow; day scenes: soft late-afternoon light. Light haze, cinematic 35mm film "
            "still, muted colors, framed from the knees up. No text, no logo.")

def turnaround_prompt(c):
    return ("Character turnaround sheet of the exact character in the reference image, same outfit, "
            "proportions and colors: four full-body views side by side left to right, front, three-quarter "
            "front, side profile, back. Same scale, all standing on one shared baseline, plain flat mid-gray "
            "background, even studio light, no shadows, no text, no labels.")

def run(endpoint, args, dry):
    print(f"\n-> {endpoint}\n   {json.dumps({k: (v[:110] + '...' if isinstance(v, str) and len(v) > 110 else v) for k, v in args.items()})}")
    if dry:
        return {"dry_run": True}
    import fal_client
    return fal_client.subscribe(endpoint, arguments=args, with_logs=False)

def urls_in(obj, path=""):
    """Every (keypath, url) in a fal result, whatever its shape."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from urls_in(v, f"{path}-{k}" if path else k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from urls_in(v, f"{path}{i + 1}")
    elif isinstance(obj, str) and obj.startswith("http"):
        yield path, obj

def save(result, folder, stem, only_ext=None):
    folder.mkdir(parents=True, exist_ok=True)
    saved = []
    for key, url in urls_in(result):
        ext = os.path.splitext(url.split("?")[0])[1].lower() or ".bin"
        if only_ext and ext not in only_ext:
            continue
        name = f"{stem}-{key.replace('_', '').replace('url', '')}-{DATE}{ext}".replace("--", "-")
        urllib.request.urlretrieve(url, folder / name)
        saved.append(str((folder / name).relative_to(HERE)))
        print(f"   saved {saved[-1]}")
    return saved

def image_args(prompt, ratio, n=1, refs=None):
    a = {"prompt": prompt, "num_images": n, "aspect_ratio": ratio, "resolution": "2K", "output_format": "png"}
    if refs:
        a["image_urls"] = refs
    return a

def to3d_args(url):
    return {"image_url": url, "texture": True, "pbr": True, "texture_quality": "standard",
            "geometry_quality": "standard", "orientation": "default"}

def upload(path, dry):
    if dry:
        return f"<upload {path.name}>"
    import fal_client
    return fal_client.upload_file(str(path))

def latest(folder, pattern):
    hits = sorted(folder.glob(pattern))
    if not hits:
        sys.exit(f"Missing {folder.name}/{pattern} - run the looks stage first.")
    return hits[-1]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["looks", "build"])
    ap.add_argument("--pick", nargs="*", default=[], help="e.g. SW-P01=1 SW-P02=2")
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--push", action="store_true")
    a = ap.parse_args()
    if not a.dry_run and not os.environ.get("FAL_KEY"):
        sys.exit("FAL_KEY is not set in the environment.")
    picks = dict(p.split("=") for p in a.pick)
    cast = [c for c in CAST["characters"] if not a.only or c["id"] in a.only]
    log = {"date": DATE, "stage": a.stage, "jobs": []}

    for c in cast:
        out = HERE / c["id"]
        if a.stage == "looks":
            r = run(M["image"], image_args(sheet_prompt(c), "1:1", n=2), a.dry_run)
            log["jobs"].append({"id": c["id"], "kind": "sheet-options", "result": r,
                                "files": [] if a.dry_run else save(r, out, f"{c['id']}-sheet-opt", {".png", ".jpg", ".webp"})})
            for p in c["props"]:
                r = run(M["image"], image_args(prop_prompt(p), "1:1"), a.dry_run)
                log["jobs"].append({"id": p["id"], "kind": "prop-sheet", "result": r,
                                    "files": [] if a.dry_run else save(r, out / "props", f"{p['id']}-sheet", {".png", ".jpg", ".webp"})})
        else:
            if c["id"] not in picks:
                print(f"\n(skip {c['id']}: no --pick given)")
                continue
            sheet = latest(out, f"{c['id']}-sheet-opt-images{picks[c['id']]}-*.png") if not a.dry_run else out / "sheet.png"
            ref = upload(sheet, a.dry_run)
            jobs = [
                ("portrait", M["edit"], image_args(portrait_prompt(c), "4:5", refs=[ref]), {".png", ".jpg", ".webp"}),
                ("turnaround", M["edit"], image_args(turnaround_prompt(c), "16:9", refs=[ref]), {".png", ".jpg", ".webp"}),
                ("model", M["to3d"], to3d_args(ref), None),
            ]
            for kind, ep, args, exts in jobs:
                r = run(ep, args, a.dry_run)
                log["jobs"].append({"id": c["id"], "kind": kind, "result": r,
                                    "files": [] if a.dry_run else save(r, out, f"{c['id']}-{kind}", exts)})
            for p in c["props"]:
                psheet = latest(out / "props", f"{p['id']}-sheet-images1-*.png") if not a.dry_run else out / "props" / "p.png"
                r = run(M["to3d"], to3d_args(upload(psheet, a.dry_run)), a.dry_run)
                log["jobs"].append({"id": p["id"], "kind": "prop-model", "result": r,
                                    "files": [] if a.dry_run else save(r, out / "props", f"{p['id']}-model")})

    if a.dry_run:
        print("\nDry run only: nothing was sent to fal.")
        return
    logf = HERE / f"jobs-log-{a.stage}-{DATE}.json"
    logf.write_text(json.dumps(log, indent=2))
    print(f"\nLog: {logf.name}")
    if a.push:
        repo = HERE.parents[1]
        subprocess.run(["git", "-C", str(repo), "add", "-f", str(HERE)], check=True)
        subprocess.run(["git", "-C", str(repo), "commit", "-q", "-m", f"Strange World characters: fal {a.stage} {DATE}"], check=True)
        subprocess.run(["git", "-C", str(repo), "pull", "-q", "--rebase"], check=True)
        subprocess.run(["git", "-C", str(repo), "push", "-q"], check=True)
        print("Pushed to GitHub.")

if __name__ == "__main__":
    main()
