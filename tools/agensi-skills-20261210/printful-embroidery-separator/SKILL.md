---
name: "printful-embroidery-separator"
description: "Turn artwork into Printful-ready embroidery files: max 6 Printful threads, one PNG per thread plus an ALL file, thin lines removed. Use for any Printful embroidery or thread-separation request."
---

# Printful embroidery separator

Turns any artwork (logo, illustration, wallpaper crop, composed layout) into files Printful's embroidery can take:
- every pixel mapped to a Printful thread colour, 6 threads at most
- features thinner than 0.05 in (15 px at 300 dpi) dissolved into their neighbours, jaggies smoothed
- one transparent 300 dpi PNG per thread, numbered bottom (1) to top, plus `<name>-ALL.png`
- a preview on the garment colour and `<name>-report.json` (size, threads, coverage, dense-fill warning)

## Steps

1. **Get the art.** Use the person's real artwork and logos; never retype or redraw a logo or wordmark. If they want a new layout, compose it first (Pillow) at 300 dpi at the final stitched size, in flat colours, no gradients, glows or shadows. Text: 0.25 in tall or more; serif hairlines and small text need a slight outline (`stroke_width` 2–8 px in Pillow) or they break apart.
2. **Write the script** below to `separate.py` (needs Pillow, numpy, scipy: `pip install pillow numpy scipy --break-system-packages`).
3. **Run it**, choosing threads deliberately:
   - `python3 separate.py art.png --name logo --width-in 10 --threads white,kiwi-green,gold`
   - Illustration whose colours aren't palette colours: add `--anchor R,G,B=thread` for each source colour (e.g. `--anchor 20,20,165=royal` for a deep-blue hair).
   - Dark background that should be the shirt: `--drop-dark 70`. Flat background touching the edges: `--drop-bg`. Leave black out on black garments with `--drop black`.
   - Without `--threads` it auto-picks the 6 palette threads covering the most area; check that choice.
4. **Check the result yourself.** Open `<name>-preview.jpg` and compare it with the source: broken letters mean the text needs a thicker stroke or a bigger size; stray specks or slivers mean the crop or background drop needs fixing. Re-run until it reads cleanly.
5. **Deliver** the folder(s) zipped with a README table: design, size in inches, threads bottom → top with hex, notes (dense fills, garment colour). Include a contact sheet of all previews.

## Printful rules this follows
- 6 thread colours max per design; off-palette colours get swapped to the nearest thread by Printful, so stay on the palette.
- Minimum line/feature 0.05 in; text 0.25 in or taller. Stitch at the listed size or larger.
- Large solid fills (Windows-style panels, filled shapes) stitch heavy and stiff: flag them and suggest ordering a sample.
- Common placements: large front up to about 10 in wide, left chest 4 × 4 in, hat front 4 × 1.75 in (lettering only; fine line art won't hold at that size).
- Thread hex values: confirm against Printful's Design Maker colour picker the first time.

## separate.py

```python
#!/usr/bin/env python3
"""Printful embroidery separator.

Turns artwork into Printful-ready embroidery files: every pixel mapped to a Printful
thread colour (max 6), features thinner than 0.05 in dissolved into their neighbours,
one transparent 300 dpi PNG per thread (numbered bottom -> top) plus an ALL file,
a preview on the garment colour, and a report.

Usage:
  separate.py ART.png --name logo --width-in 10
  separate.py ART.png --name logo --height-in 9 --threads black,white,kiwi-green,gold
  separate.py ART.png --name logo --width-in 8 --anchor 20,20,165=royal --anchor 95,75,160=purple
  separate.py ART.jpg --name angel --height-in 9 --drop-dark 70      # dark background -> shirt
  separate.py ART.png --name logo --width-in 4 --drop-bg             # flat background touching the edges -> shirt
Options:
  --threads a,b,...   allowed threads (default: auto-pick the best <= 6 from the palette)
  --anchor R,G,B=t    map this source colour to thread t (repeatable; overrides nearest-colour)
  --order a,b,...     stacking order bottom -> top (default: largest area at the bottom)
  --drop T            make thread T empty after mapping (e.g. black on black garments)
  --clean PX          minimum stitchable feature in px at 300 dpi (default 15 = 0.05 in)
  --garment HEX       preview garment colour (default #0a0a0a)
  --out DIR           output folder (default ./embroidery)
"""
import argparse, json, os, sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi

DPI = 300
# Printful embroidery threads. Hex values as published by Printful; confirm against the
# Design Maker colour picker the first time (Printful swaps off-palette colours to the nearest thread).
PALETTE = {
    "white": "#FFFFFF", "black": "#000000", "grey": "#96A1A8", "gold": "#FFCC00",
    "old-gold": "#A67843", "orange": "#E25C27", "red": "#CC3333", "maroon": "#660000",
    "pink": "#FFB6C1", "purple": "#6B5294", "navy": "#333366", "royal": "#005397",
    "aqua": "#3399FF", "kelly-green": "#01784E", "kiwi-green": "#7BA35A",
}
def hexrgb(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))

def load(path, drop_bg=False, drop_dark=None):
    im = Image.open(path).convert("RGBA"); a = np.array(im)
    if drop_dark is not None:
        a[a[..., :3].max(-1) < drop_dark, 3] = 0
    if drop_bg:  # flood the flat colour that touches the edges
        rgbs = a[..., :3].astype(int)
        corner = np.median(np.concatenate([rgbs[0], rgbs[-1], rgbs[:, 0], rgbs[:, -1]]), 0)
        near = ((rgbs - corner)**2).sum(-1) < 30**2
        lab, _ = ndi.label(near)
        edge = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
        a[np.isin(lab, edge[edge > 0]), 3] = 0
    return Image.fromarray(a)

def resize_to(im, width_in=None, height_in=None):
    bb = im.getbbox()
    if not bb: sys.exit("artwork is empty")
    im = im.crop(bb)
    if width_in or height_in:
        s = min((width_in or 1e9)*DPI/im.width, (height_in or 1e9)*DPI/im.height)
        im = im.resize((round(im.width*s), round(im.height*s)), Image.LANCZOS)
    pad = 20; out = Image.new("RGBA", (im.width+2*pad, im.height+2*pad), (0, 0, 0, 0)); out.alpha_composite(im, (pad, pad))
    return out

def map_threads(im, threads, anchors):
    a = np.array(im).astype(int); solid = a[..., 3] > 127
    src = [hexrgb(PALETTE[t]) for t in threads] + [c for c, _ in anchors]
    dst = list(threads) + [t for _, t in anchors]
    src = np.array(src)
    near = np.full(solid.shape, -1)
    for y0 in range(0, a.shape[0], 512):  # chunked to keep memory flat on big art
        blk = a[y0:y0+512, :, :3]
        near[y0:y0+512] = ((blk[..., None, :] - src[None, None])**2).sum(-1).argmin(-1)
    names = sorted(set(dst), key=dst.index)
    lut = np.array([names.index(t) for t in dst])
    idx = np.where(solid, lut[near], -1)
    return idx, names

def auto_threads(im, k=6):
    a = np.array(im).astype(int); solid = a[..., 3] > 127
    px = a[solid][:, :3]
    if len(px) > 400000: px = px[np.random.default_rng(0).choice(len(px), 400000, replace=False)]
    names = list(PALETTE); pal = np.array([hexrgb(PALETTE[t]) for t in names])
    near = ((px[:, None] - pal[None])**2).sum(-1).argmin(-1)
    cnt = np.bincount(near, minlength=len(names))
    keep = [names[i] for i in np.argsort(-cnt) if cnt[i] > 0][:k]
    return keep

def cleanup(idx, n, clean):
    lab = np.array(Image.fromarray((idx + 1).astype(np.uint8)).filter(ImageFilter.ModeFilter(5)))
    idx = lab.astype(int) - 1
    if clean <= 0: return idx
    r = max(1, clean // 2 - 1); st = ndi.generate_binary_structure(2, 1)
    for _ in range(3):
        drop = np.zeros(idx.shape, bool)
        for k in range(n):
            m = idx == k
            if not m.any(): continue
            thin = m & ~ndi.binary_opening(m, structure=st, iterations=r)
            lab_t, nt = ndi.label(thin)
            if not nt: continue
            sizes = np.bincount(lab_t.ravel()); small = sizes < clean*clean*2; small[0] = False
            drop |= small[lab_t]
        if not drop.any(): break
        _, (iy, ix) = ndi.distance_transform_edt(drop, return_indices=True)
        idx = idx[iy, ix]
    return idx

def separate(idx, names, order, name, out, garment="#0a0a0a"):
    os.makedirs(out, exist_ok=True)
    h, w = idx.shape; comp = np.zeros((h, w, 4), np.uint8); layers = []
    area = {t: int((idx == names.index(t)).sum()) for t in names}
    order = [t for t in (order or sorted(names, key=lambda t: -area[t])) if area.get(t, 0) > 0]
    if len(order) > 6: sys.exit(f"{len(order)} threads after mapping ({order}); Printful allows 6. Pass --threads with 6 or fewer.")
    for n_, t in enumerate(order, 1):
        m = idx == names.index(t)
        L = np.zeros((h, w, 4), np.uint8); L[m, :3] = hexrgb(PALETTE[t]); L[m, 3] = 255
        f = f"{name}-{n_}-{t}.png"; Image.fromarray(L).save(f"{out}/{f}", dpi=(DPI, DPI)); layers.append(f)
        comp[m, :3] = hexrgb(PALETTE[t]); comp[m, 3] = 255
    allim = Image.fromarray(comp); bb = allim.getbbox()
    allim = allim.crop(bb); allim.save(f"{out}/{name}-ALL.png", dpi=(DPI, DPI))
    for f in layers:  # crop layers identically so they stack exactly
        Image.open(f"{out}/{f}").crop(bb).save(f"{out}/{f}", dpi=(DPI, DPI))
    bg = Image.new("RGBA", allim.size, hexrgb(garment) + (255,)); bg.alpha_composite(allim)
    pv = bg.convert("RGB"); pv.thumbnail((1200, 1200)); pv.save(f"{out}/{name}-preview.jpg", quality=90)
    total = sum(area[t] for t in order)
    rep = dict(name=name, size_in=[round(allim.width/DPI, 2), round(allim.height/DPI, 2)],
               threads=[dict(n=i+1, thread=t, hex=PALETTE[t], coverage=round(area[t]/max(total, 1), 3)) for i, t in enumerate(order)],
               fill_ratio=round(total/(allim.width*allim.height), 3),
               warnings=([f"Dense fill ({round(total/(allim.width*allim.height)*100)}% of the area is stitched): stiff and heavy, order a sample."]
                         if total/(allim.width*allim.height) > .45 else []))
    json.dump(rep, open(f"{out}/{name}-report.json", "w"), indent=1)
    return rep

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("art"); p.add_argument("--name", required=True)
    p.add_argument("--width-in", type=float); p.add_argument("--height-in", type=float)
    p.add_argument("--threads"); p.add_argument("--anchor", action="append", default=[])
    p.add_argument("--order"); p.add_argument("--drop", action="append", default=[])
    p.add_argument("--clean", type=int, default=15); p.add_argument("--garment", default="#0a0a0a")
    p.add_argument("--drop-bg", action="store_true"); p.add_argument("--drop-dark", type=int)
    p.add_argument("--out", default="embroidery")
    a = p.parse_args()
    im = resize_to(load(a.art, a.drop_bg, a.drop_dark), a.width_in, a.height_in)
    threads = a.threads.split(",") if a.threads else auto_threads(im)
    anchors = []
    for s in a.anchor:
        c, t = s.split("="); anchors.append((tuple(int(v) for v in c.split(",")), t))
    for t in threads + [t for _, t in anchors] + a.drop:
        if t not in PALETTE: sys.exit(f"unknown thread '{t}'. Threads: {', '.join(PALETTE)}")
    idx, names = map_threads(im, threads, anchors)
    for t in a.drop:
        if t in names: idx[idx == names.index(t)] = -1
    idx = cleanup(idx, len(names), a.clean)
    rep = separate(idx, names, a.order.split(",") if a.order else None, a.name, f"{a.out}/{a.name}", a.garment)
    print(json.dumps(rep, indent=1))

if __name__ == "__main__":
    main()
```