"""Redraw a Hack The Matrix glitch still (green pixel art on black, 86x86 grid at x10) in the Holo Chrome look.
Usage: python3 holo_still_20261230.py <in.jpg> <out.jpg> <dow 0-6> [size]"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
PAL = {  # same weekday palettes as the Dayplanner / Daily Numerology Holo Chrome (s1..s4 base, b1..b3 blobs, acc)
 0: ('#fff0b8 #ffd6f1 #ffe7c2 #fffbe8', '#ffd84a #ffb3d9 #ffcf8a', '#b77c00'),
 1: ('#eef3fb #dfe6f2 #f3eefe #ffffff', '#c9d6ea #e3d9ff #d6eef7', '#5d6b86'),
 2: ('#ffd3d3 #ffd6f1 #ffe4d6 #fff4ea', '#ff8a8a #ffb3d9 #ffc1a1', '#c8333b'),
 3: ('#ffe2c2 #fff0c4 #ffd6e6 #fff8ec', '#ffb066 #ffe08a #ffb3cf', '#c8620f'),
 4: ('#cfe6ff #d8d0ff #bff3ff #eef8ff', '#7fb8ff #b9a8ff #8ae8ff', '#2a68c8'),
 5: ('#ccffe6 #ffd6f1 #bff3ff #fff4d6', '#7dffc0 #ffb3e6 #9ff0ff', '#16935f'),
 6: ('#d9d3ff #c9ccff #ead9ff #f5f2ff', '#9d8cff #b7a3ff #c9b8ff', '#4d40c0')}
hx = lambda h: np.array([int(h[i:i+2], 16) for i in (1, 3, 5)], float)

def grid(path):
    im = np.asarray(Image.open(path).convert('RGB'), float)
    c = im[5::10, 5::10][:86, :86]                      # centre of each 10x10 cell
    g = c[..., 1]
    on, dim = (g > 150), (g > 70) & (g <= 150)          # bright cells, dim cells
    def thick(m):                                       # thicken 1-cell lines so they read at phone size
        p = np.pad(m, 1); return p[1:-1, 1:-1] | p[:-2, 1:-1] | p[1:-1, :-2] | p[:-2, :-2]
    on2 = thick(on); return on2, thick(dim) & ~on2

def background(S, dow):
    base, blobs, _ = PAL[dow]; base = [hx(h) for h in base.split()]; blobs = [hx(h) for h in blobs.split()]
    y, x = np.mgrid[0:S, 0:S] / S
    t = np.clip(0.94 * y + 0.17 * x, 0, 1)              # ~170deg linear gradient
    stops = [0, .30, .64, 1]; img = np.zeros((S, S, 3))
    for i in range(3):
        m = (t >= stops[i]) & (t <= stops[i + 1]); f = ((t - stops[i]) / (stops[i + 1] - stops[i]))[..., None]
        img[m] = (base[i] * (1 - f) + base[i + 1] * f)[m]
    for (cx, cy, rx, ry, a), col in zip(((.10, .08, .42, .30, .55), (.92, .20, .40, .34, .50), (.06, .88, .50, .34, .45)), blobs):
        d = np.sqrt(((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2); w = (np.clip(1 - d / .72, 0, 1) ** 1.6 * a)[..., None]
        img = img * (1 - w) + col * w
    return img

def render(src, dst, dow, S=1080):
    on, dim = grid(src)
    acc = hx(PAL[dow][2])
    img = background(S, dow)
    canvas = Image.fromarray(img.clip(0, 255).astype('uint8')).convert('RGBA')
    # glass panel
    pad = int(S * .07); panel = Image.new('RGBA', (S, S), (0, 0, 0, 0)); pd = ImageDraw.Draw(panel)
    pd.rounded_rectangle([pad, pad, S - pad, S - pad], radius=int(S * .06), fill=(255, 255, 255, 112), outline=(255, 255, 255, 235), width=3)
    sh = Image.new('RGBA', (S, S), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([pad, pad + 18, S - pad, S - pad + 18], radius=int(S * .06), fill=(60, 50, 110, 70))
    canvas = Image.alpha_composite(canvas, sh.filter(ImageFilter.GaussianBlur(28))); canvas = Image.alpha_composite(canvas, panel)
    # pixel grid placed inside the panel
    cell = (S - 2 * pad - 40) // 86; off = (S - cell * 86) // 2
    def mask_of(m):
        return Image.fromarray((m * 255).astype('uint8')).resize((86 * cell, 86 * cell), Image.NEAREST)
    mb, md = mask_of(on), mask_of(dim)
    full = Image.new('L', (S, S), 0); full.paste(Image.fromarray(np.maximum(np.asarray(mb), np.asarray(md))), (off, off))
    # drop shadow + dark rim (keeps the pixels readable on pastel)
    shadow = Image.new('RGBA', (S, S), (60, 50, 110, 0)); shadow.putalpha(full.filter(ImageFilter.GaussianBlur(7)).point(lambda v: v * .55))
    canvas = Image.alpha_composite(canvas, shadow.transform((S, S), Image.AFFINE, (1, 0, 0, 0, 1, -6)))
    rim = Image.new('RGBA', (S, S), (60, 50, 110, 0)); rim.putalpha(full.filter(ImageFilter.MaxFilter(5)).point(lambda v: v * .8))
    canvas = Image.alpha_composite(canvas, rim)
    # chrome fill: vertical chrome bands over the icon's height, a touch of the day's accent in the low band
    ys = np.linspace(0, 1, S)[:, None]
    def band(stops):
        out = np.zeros((S, 3)); xs = [s[0] for s in stops]
        for ch in range(3): out[:, ch] = np.interp(np.linspace(0, 1, S), xs, [s[1][ch] for s in stops])
        return out
    W, L, M, D = hx('#ffffff'), hx('#b7bfdc'), hx('#6f789e'), hx('#4a5278')
    col = band([(0, W), (.40, L), (.47, M), (.52, W), (.78, L), (1, D * .7 + acc * .3)])
    chrome = np.repeat(col[:, None, :], S, 1)
    # per-cell bevel: light top-left edge, dark bottom-right edge
    yy, xx = np.mgrid[0:S, 0:S]; u = ((xx - off) % cell) / cell; v = ((yy - off) % cell) / cell
    chrome = chrome + (((u < .14) | (v < .14)) * 16)[..., None] - (((u > .86) | (v > .86)) * 14)[..., None]
    fill = Image.fromarray(chrome.clip(0, 255).astype('uint8')).convert('RGBA')
    mbig = Image.new('L', (S, S), 0); mbig.paste(mb, (off, off)); fill.putalpha(mbig)
    canvas = Image.alpha_composite(canvas, fill)
    # dim cells: the day's accent, slightly glassy
    dcol = Image.new('RGBA', (S, S), tuple(int(c) for c in acc) + (0,)); mdim = Image.new('L', (S, S), 0); mdim.paste(md, (off, off)); dcol.putalpha(mdim.point(lambda v: v * .85))
    canvas = Image.alpha_composite(canvas, dcol)
    canvas.convert('RGB').save(dst, 'JPEG', quality=90)

if __name__ == '__main__':
    render(sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 1080)
