"""Glow Logo wallpaper pack (2026-12-08).
Six colourways of the glowing Choose Your Destiny wordmark, phone 1170x2532 + desktop 2560x1440 (JPEG),
plus an animated pulse GIF for phone (540x1168) and desktop (960x540).
Out: shopify/wallpapers/glow-20261208/cyd-wp-glow-<design>-phone.jpg / -desktop.jpg, cyd-wp-glow-pulse-*.gif
"""
import os, numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageFont

R = '/home/claude/chooseyourdestiny-'
SRC = R + '/earthy-provisions/pilot-turquoise-20261204/cyd-wordmark-glow-20261201.png'
OUT = R + '/shopify/wallpapers/glow-20261208'; os.makedirs(OUT, exist_ok=True)
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'

COLS = {  # design: (glow rgb, background tint rgb)
    'ice': ((110, 175, 255), (6, 14, 40)),
    'violet': ((175, 110, 255), (20, 8, 40)),
    'gold': ((255, 190, 80), (34, 20, 4)),
    'code': ((60, 255, 140), (2, 26, 12)),
    'rose': ((255, 95, 170), (36, 6, 22)),
    'ember': ((255, 105, 45), (34, 10, 4)),
}

src = Image.open(SRC).convert('RGBA')
a = np.asarray(src).astype(np.float32) / 255
I = a[..., 3] * (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2])  # glow intensity 0..1
core = np.clip((I - 0.55) / 0.35, 0, 1)  # the white letter cores

PAD = lambda w: max(30, w // 6)

def mark(w, col, gain=1.0):
    """Recoloured wordmark at width w, as float RGB (additive) array."""
    h = round(I.shape[0] * w / I.shape[1]); P = PAD(w)
    def rs(arr):
        im = Image.fromarray((arr * 255).astype(np.uint8)).resize((w, h), Image.LANCZOS)
        cv = Image.new('L', (w + 2 * P, h + 2 * P), 0); cv.paste(im, (P, P))
        return np.asarray(cv).astype(np.float32) / 255
    Ii = rs(I); Ci = rs(core)
    c = np.array(col, np.float32) / 255
    rad = max(6, w // 60)
    bloom = np.asarray(Image.fromarray((Ci * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(rad))).astype(np.float32) / 255
    wide = np.asarray(Image.fromarray((Ci * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(rad * 4))).astype(np.float32) / 255
    out = (Ii[..., None] * 0.55 + bloom[..., None] * 1.1 + wide[..., None] * 0.55) * c * gain + Ci[..., None] * (0.92 + 0.08 * gain)
    return out

def background(W, H, tint, cy, seed=7):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt((xx - W / 2) ** 2 + (yy - cy) ** 2) / (0.75 * max(W, H) if H > W else 0.7 * W)
    glow = np.clip(1 - r, 0, 1) ** 2.2
    bg = np.zeros((H, W, 3), np.float32)
    t = np.array(tint, np.float32) / 255
    bg += t * (0.35 + 1.6 * glow[..., None])
    rng = np.random.default_rng(seed)
    n = W * H // 9000
    ys = rng.integers(0, H, n); xs = rng.integers(0, W, n); v = rng.random(n) ** 3 * 0.55
    bg[ys, xs] += v[:, None]
    return bg

def compose(W, H, d, gain=1.0, small=False):
    col, tint = COLS[d]
    if H > W:
        mw = int(W * 0.86); cy = int(H * 0.55)
    else:
        mw = int(W * 0.58); cy = H // 2
    bg = background(W, H, tint, cy)
    m = mark(mw, col, gain)
    mh, mww = m.shape[:2]; x0 = (W - mww) // 2; y0 = cy - mh // 2
    sx0, sy0 = max(0, -x0), max(0, -y0)
    ex, ey = min(mww, W - x0), min(mh, H - y0)
    bg[y0 + sy0:y0 + ey, x0 + sx0:x0 + ex] += m[sy0:ey, sx0:ex]
    img = Image.fromarray((np.clip(bg, 0, 1) * 255).astype(np.uint8))
    if not small:
        dr = ImageDraw.Draw(img); f = ImageFont.truetype(FONT, max(18, W // 60))
        txt = 'chooseyourdestiny.us'; tw = dr.textlength(txt, font=f)
        c = tuple(int(v * 0.75) for v in col)
        dr.text(((W - tw) / 2, H - (H // 14 if H > W else H // 12)), txt, font=f, fill=c)
    return img

for d in COLS:
    compose(1170, 2532, d).save(f'{OUT}/cyd-wp-glow-{d}-phone.jpg', quality=92, optimize=True)
    compose(2560, 1440, d).save(f'{OUT}/cyd-wp-glow-{d}-desktop.jpg', quality=92, optimize=True)
    print('ok', d)

# Animated pulse (ice): 36 frames, breathing glow
for kind, (W, H) in {'phone': (540, 1168), 'desktop': (960, 540)}.items():
    frames = []
    for k in range(36):
        g = 0.72 + 0.45 * (0.5 - 0.5 * np.cos(2 * np.pi * k / 36))
        frames.append(compose(W, H, 'ice', gain=g, small=True).quantize(colors=128, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE))
    frames[0].save(f'{OUT}/cyd-wp-glow-pulse-{kind}.gif', save_all=True, append_images=frames[1:], duration=70, loop=0, optimize=True, disposal=1)
    print('gif', kind, os.path.getsize(f'{OUT}/cyd-wp-glow-pulse-{kind}.gif'))
