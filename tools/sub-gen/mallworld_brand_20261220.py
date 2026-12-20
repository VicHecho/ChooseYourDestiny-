"""MALLWORLD brand marks (2026-12-20), Vic: "Create new versions of 1. and 3. for this project".
 1 = the Choose Your Destiny glow logo (wordmark + sword + flower), rebuilt from Vic's own file assets/wordmark-white.png
     in the Mall World neon: pale pink core, magenta glow, soft cyan halo (the same treatment as the loop's bump text).
 3 = the dark-wings angel (Shopify file cyd-el-angel-v2.png, Vic's art): the thin black line work of the wings and armour
     turned into glowing neon lines, a cyan rim and a magenta aura; face, hair, eyes and earrings keep Vic's colours.
Nothing is redrawn: both are made from Vic's files by recolouring and adding glow.
Usage: python3 mallworld_brand_20261220.py <cyd-el-angel-v2.png> <outdir>
"""
import os, sys
import numpy as np
from PIL import Image, ImageFilter, ImageChops
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..')
INK, GLOW, GLOW2 = (255, 214, 244), (255, 47, 185), (63, 244, 255)


def _tint(mask, rgb, a=1.0):
    m = np.asarray(mask).astype(np.float32) * a
    out = np.zeros((mask.height, mask.width, 4), np.uint8); out[..., :3] = rgb; out[..., 3] = m.clip(0, 255)
    return Image.fromarray(out, 'RGBA')


def _glow(mask, rgb, a, r):
    return _tint(mask.filter(ImageFilter.GaussianBlur(r)), rgb, a)


def glow_logo(width=1800):
    """Mall World neon version of the Choose Your Destiny glow logo, RGBA with room for the glow."""
    src = Image.open(os.path.join(ROOT, 'assets', 'wordmark-white.png')).convert('RGBA')
    a = src.split()[3]; a = a.crop(a.getbbox())
    h = round(a.height * width / a.width); a = a.resize((width, h), Image.LANCZOS)
    pad = width // 12
    m = Image.new('L', (width + 2 * pad, h + 2 * pad), 0); m.paste(a, (pad, pad))
    k = width / 1800
    out = Image.new('RGBA', m.size, (0, 0, 0, 0))
    out.alpha_composite(_glow(m, GLOW2, 0.38, 40 * k))
    g = _glow(m, GLOW, 0.95, 13 * k); out.alpha_composite(g); out.alpha_composite(g)
    out.alpha_composite(_glow(m, GLOW, 0.8, 4 * k))       # keeps the thin sword and flower lines bright
    out.alpha_composite(_tint(m, INK))
    return out


def neon_angel(src_path, width=1200):
    """Mall World neon version of the dark-wings angel, RGBA."""
    src = Image.open(src_path).convert('RGBA')
    if src.width != width: src = src.resize((width, round(src.height * width / src.width)), Image.LANCZOS)
    A = np.asarray(src).astype(np.float32)
    # the source is cut square at the left, right and bottom: fade those edges so the angel dissolves into the dark
    hh, ww = A.shape[:2]
    xs = np.arange(ww, dtype=np.float32); ys = np.arange(hh, dtype=np.float32)
    ss = lambda t: t * t * (3 - 2 * t)
    fx = ss(np.clip(np.minimum(xs, ww - 1 - xs) / (0.16 * ww), 0, 1))
    fy = ss(np.clip((hh - 1 - ys) / (0.20 * hh), 0, 1))
    fade = fy[:, None] * fx[None, :]
    rgb, al = A[..., :3], A[..., 3] / 255
    lum = rgb.mean(2)
    black = ((lum < 45) & (al > 0.85)).astype(np.uint8) * 255
    # thin strokes = black minus what survives an opening (big black fills such as face shadows stay black)
    B = Image.fromarray(black)
    opened = B.filter(ImageFilter.MinFilter(7)).filter(ImageFilter.MaxFilter(7))
    thin = ImageChops.subtract(B, opened)
    # only the wings and armour get neon lines: keep strokes outside the bright face/hair area
    bright = Image.fromarray(((lum > 60) & (al > 0.5)).astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(31))
    thin = ImageChops.subtract(thin, bright)
    thin = Image.fromarray((np.asarray(thin).astype(np.float32) * fade).astype(np.uint8))
    A[..., 3] *= fade
    src = Image.fromarray(A.clip(0, 255).astype(np.uint8), 'RGBA')
    pad = width // 10
    W2, H2 = width + 2 * pad, src.height + 2 * pad
    sil = Image.new('L', (W2, H2), 0); sil.paste(src.split()[3], (pad, pad))
    lines = Image.new('L', (W2, H2), 0); lines.paste(thin, (pad, pad))
    out = Image.new('RGBA', (W2, H2), (0, 0, 0, 0))
    out.alpha_composite(_glow(sil, GLOW, 0.55, width / 22))      # magenta aura behind
    out.alpha_composite(_glow(sil, GLOW2, 0.35, width / 70))     # cyan rim
    body = Image.new('RGBA', (W2, H2), (0, 0, 0, 0)); body.paste(src, (pad, pad))
    # deepen the semi-transparent wing fill toward a dark violet so the wings read on black
    b = np.asarray(body).astype(np.float32)
    dark = (b[..., :3].mean(2) < 45) & (b[..., 3] > 0)
    b[..., :3][dark] = b[..., :3][dark] * 0.3 + np.array([34, 8, 52]) * 0.7
    out.alpha_composite(Image.fromarray(b.clip(0, 255).astype(np.uint8), 'RGBA'))
    out.alpha_composite(_glow(lines, GLOW, 0.9, width / 300))
    out.alpha_composite(_glow(lines, GLOW2, 0.5, width / 120))
    out.alpha_composite(_tint(lines, INK, 0.95))
    return out


if __name__ == '__main__':
    angel_src, outdir = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    lg = glow_logo(); p1 = os.path.join(outdir, 'mallworld-cyd-glow-logo-20261220.png'); lg.save(p1)
    an = neon_angel(angel_src); p3 = os.path.join(outdir, 'mallworld-angel-neon-20261220.png'); an.save(p3)
    # preview on the bump background colour
    pv = Image.new('RGBA', (lg.width + an.width + 60, max(lg.height, an.height)), (8, 8, 16, 255))
    pv.alpha_composite(lg, (0, (pv.height - lg.height) // 2)); pv.alpha_composite(an, (lg.width + 60, (pv.height - an.height) // 2))
    pv = pv.convert('RGB'); pv.thumbnail((2400, 1200)); pv.save(os.path.join(outdir, 'mallworld-brand-marks-preview-20261220.jpg'), quality=90)
    print(p1, lg.size); print(p3, an.size)
