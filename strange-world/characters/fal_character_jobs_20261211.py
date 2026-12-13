#!/usr/bin/env python3
"""Strange World characters on fal.ai, using the recipe proven on Dvija's Belladonna.
Choosebot runs this on the VPS. Every stage stops so Vic can approve before more is spent.

  front     one A-pose front view per character, #808080 grey     ~ $0.08 each
  back      from the APPROVED front, flux Kontext, same seed       ~ $0.04 each
  model     approved front + back -> Trellis multi -> one GLB      ~ $0.02-0.05 each
  props     one flat prop sheet per character (no 3D yet)          ~ $0.08 each
  portrait  in-world shot for the character card (optional)       ~ $0.08 each

  python3 fal_character_jobs_20261211.py front --only SW-P01 SW-P02 SW-P03 --push
  python3 fal_character_jobs_20261211.py back  --only SW-P01 --push
  python3 fal_character_jobs_20261211.py model --only SW-P01 --push
Add --dry-run to print the requests and spend nothing. --only is required (no accidental batch spend).

Needs: pip install fal-client, and FAL_KEY in the environment (never in a file, commit or chat).
Never makes a side view. Every result is downloaded at once (fal links expire) and listed in
<ID>/<ID>-urls-<date>.txt as name|url. Prices are fal's list prices and can change.
"""
import argparse, datetime, json, os, subprocess, sys, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
CAST = json.loads((HERE / "characters-20261211.json").read_text())
DATE = datetime.datetime.now().strftime("%Y%m%d")
M = CAST["models"]
GREY = "Background is flat solid #808080 grey with no ground shadow, no text, no watermark, no other people."

def front_prompt(c):
    return (f"{CAST['style_lock']}. Front view character model sheet of {c['name']}: {c['look']}. "
            "Full body head to toe, feet flat on one line, centered, facing the camera straight on. "
            "A-pose: arms straight and angled about 30 degrees out from the body with a clear gap between "
            "arms and torso, legs slightly apart with a clear gap between them, hands open and relaxed, "
            "relaxed face. Empty-handed, nothing held. Orthographic look: no perspective, no foreshortening, "
            f"even front lighting, no strong shadows. {GREY}")

BACK_PROMPT = "same character, same outfit, same colours and materials, seen from directly behind"

def props_prompt(c):
    items = "; ".join(p["look"] for p in c["props"])
    return (f"{CAST['style_lock']}. Prop sheet: each of these items on its own, laid out flat side by side "
            f"with space between them, straight front view, orthographic: {items}. {GREY}")

def portrait_prompt(c):
    return ("Keep this exact character from the reference image: same face, build, skin tone, hair and "
            f"outfit. New shot: {c['portrait_scene']}. Cinematic 35mm film still, muted colours, light haze, "
            "framed from the knees up. No text.")

def run(endpoint, args, dry):
    show = {k: (v[:90] + "..." if isinstance(v, str) and len(v) > 90 else v) for k, v in args.items()}
    print(f"\n-> {endpoint}\n   {json.dumps(show)}")
    if dry:
        return None
    import fal_client
    return fal_client.subscribe(endpoint, arguments=args, with_logs=False)

def urls_in(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from urls_in(v, f"{path}-{k}" if path else k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from urls_in(v, f"{path}{i + 1}")
    elif isinstance(obj, str) and obj.startswith("http"):
        yield path, obj

def save(result, folder, name, exts):
    """Download the first result file with a wanted extension as <name>; log name|url."""
    folder.mkdir(parents=True, exist_ok=True)
    for _, url in urls_in(result):
        ext = os.path.splitext(url.split("?")[0])[1].lower()
        if ext in exts:
            dest = folder / f"{name}{ext}"
            urllib.request.urlretrieve(url, dest)
            with open(folder / f"{folder.name}-urls-{DATE}.txt", "a") as f:
                f.write(f"{dest.name}|{url}\n")
            print(f"   saved {dest.relative_to(HERE)}")
            return dest
    sys.exit(f"No {exts} file in the result: {json.dumps(result)[:400]}")

def upload(path, dry):
    if dry:
        return f"<upload {path.name}>"
    import fal_client
    return fal_client.upload_file(str(path))

def latest(folder, pattern, dry):
    hits = sorted(folder.glob(pattern))
    if hits:
        return hits[-1]
    if dry:
        return folder / pattern.replace("*", DATE)
    sys.exit(f"Missing {folder.name}/{pattern}: run the earlier stage and get Vic's approval first.")

IMG = {".png", ".jpg", ".jpeg", ".webp"}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["front", "back", "model", "props", "portrait"])
    ap.add_argument("--only", nargs="+", required=True)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--push", action="store_true")
    a = ap.parse_args()
    if not a.dry_run and not os.environ.get("FAL_KEY"):
        sys.exit("FAL_KEY is not set in the environment.")
    cast = [c for c in CAST["characters"] if c["id"] in a.only]
    for c in cast:
        cid, out, seed = c["id"], HERE / c["id"], c["seed"]
        if a.stage == "front":
            r = run(M["front"], {"prompt": front_prompt(c), "num_images": 1, "aspect_ratio": "3:4",
                                 "resolution": "1K", "output_format": "png", "seed": seed}, a.dry_run)
            r and save(r, out, f"{cid}-front-{DATE}", IMG)
        elif a.stage == "back":
            front = latest(out, f"{cid}-front-*.png", a.dry_run)
            r = run(M["back"], {"prompt": BACK_PROMPT, "image_url": upload(front, a.dry_run), "seed": seed,
                                "output_format": "png"}, a.dry_run)
            r and save(r, out, f"{cid}-back-{DATE}", IMG)
        elif a.stage == "model":
            front = latest(out, f"{cid}-front-*.png", a.dry_run)
            back = latest(out, f"{cid}-back-*.png", a.dry_run)
            r = run(M["to3d_multi"], {"image_urls": [upload(front, a.dry_run), upload(back, a.dry_run)],
                                      "texture_size": 2048, "mesh_simplify": 0.98, "seed": seed}, a.dry_run)
            r and save(r, out, f"{cid}-body-{DATE}", {".glb"})
        elif a.stage == "props":
            if not c["props"]:
                print(f"\n({cid} has no props)"); continue
            r = run(M["front"], {"prompt": props_prompt(c), "num_images": 1, "aspect_ratio": "16:9",
                                 "resolution": "1K", "output_format": "png", "seed": seed}, a.dry_run)
            r and save(r, out / "props", f"{cid}-props-{DATE}", IMG)
        elif a.stage == "portrait":
            front = latest(out, f"{cid}-front-*.png", a.dry_run)
            r = run(M["portrait"], {"prompt": portrait_prompt(c), "image_urls": [upload(front, a.dry_run)],
                                    "num_images": 1, "aspect_ratio": "4:5", "resolution": "1K",
                                    "output_format": "png"}, a.dry_run)
            r and save(r, out, f"{cid}-portrait-{DATE}", IMG)
    if a.dry_run:
        print("\nDry run only: nothing was sent to fal."); return
    if a.push:
        repo = HERE.parents[1]
        for cmd in (["add", "-f", str(HERE)], ["commit", "-q", "-m", f"Strange World characters: fal {a.stage} {DATE}"],
                    ["pull", "-q", "--rebase"], ["push", "-q"]):
            subprocess.run(["git", "-C", str(repo)] + cmd, check=True)
        print("Pushed to GitHub.")

if __name__ == "__main__":
    main()
