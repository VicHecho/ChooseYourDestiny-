"""Choose-style bump maker from Vic's cut-out alphabet.
Usage: python3 choose_bump_20261207.py "TEXT|SECOND LINE" out.png [--layout full|centered] [--color #FFFFFF] [--glow #000000] [--bg #000000] [--deco #FFFFFF]
'|' separates lines. Layout 'full' = big stacked lines over the large sword/flower (PSD style);
'centered' = one small centered line between the small sword and flower.
"""
import argparse, json, os
import numpy as np
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..', 'brand', 'choose-bumps')
G = os.path.join(ROOT, 'glyphs')
META = json.load(open(os.path.join(G, 'glyphs.json')))
H = META['height']
TRACK = 6        # gap between letters at 200 pt scale
SPACE = 70       # word space at 200 pt scale

def hexrgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

_cache = {}
def glyph(ch):
    ch = ch.lower()
    if ch not in META['glyphs']: return None
    if ch not in _cache: _cache[ch] = Image.open(os.path.join(G, META['glyphs'][ch]['file'])).convert('RGBA')
    return _cache[ch]

def line_img(text):
    parts, w = [], 0
    for ch in text:
        if ch == ' ': w += SPACE; parts.append(None); continue
        g = glyph(ch)
        if g is None: raise SystemExit(f'missing glyph: {ch!r}')
        parts.append(g); w += g.width + TRACK
    im = Image.new('RGBA', (max(1, w - TRACK), H), (0, 0, 0, 0)); x = 0
    for ch, g in zip(text, parts):
        if g is None: x += SPACE; continue
        im.alpha_composite(g, (x, 0)); x += g.width + TRACK
    return im

def tint(im, rgb, alpha=1.0):
    a = np.array(im)[:, :, 3].astype(float) * alpha
    out = np.zeros((im.height, im.width, 4), np.uint8); out[:, :, :3] = rgb; out[:, :, 3] = a.clip(0, 255)
    return Image.fromarray(out, 'RGBA')

def deco(name, rgb):
    im = Image.open(os.path.join(ROOT, 'assets', name)).convert('RGBA')
    if rgb == (255, 255, 255): return im
    a = np.array(im).astype(float); lum = a[:, :, :3].mean(2, keepdims=True) / 255
    a[:, :, :3] = lum * np.array(rgb); return Image.fromarray(a.clip(0, 255).astype(np.uint8), 'RGBA')

def render(text, layout='full', color='#FFFFFF', glow=None, bg='#000000', deco_color='#FFFFFF', W=1920, Hh=1080):
    canvas = Image.new('RGBA', (W, Hh), hexrgb(bg) + (255,))
    lines = []
    for t in text.split('|'):
        L = line_img(t.strip()); bb = L.getbbox(); lines.append(L.crop((0, 0, L.width, bb[3])))
    if layout == 'full':
        canvas.alpha_composite(deco('sword.png', hexrgb(deco_color)), (0, 3))
        canvas.alpha_composite(deco('flower.png', hexrgb(deco_color)), (1239, 3))
        n = len(lines); slot = Hh / n
        for i, L in enumerate(lines):
            s = min((W - 70) / L.width, (slot * 0.99) / L.height)
            L = L.resize((round(L.width * s), round(L.height * s)), Image.LANCZOS)
            y = int(i * slot + (slot - L.height) / 2)
            lines[i] = (L, ((W - L.width) // 2, y))
    else:
        canvas.alpha_composite(deco('sword-small.png', hexrgb(deco_color)), (420, 420))
        canvas.alpha_composite(deco('flower-small.png', hexrgb(deco_color)), (1315, 470))
        L = lines[0]; s = min(118 / META['cap_height'], 660 / L.width)  # cap ≈118 px as in Vic's centered bumps; fits between sword and flower
        L = L.resize((round(L.width * s), round(L.height * s)), Image.LANCZOS)
        lines = [(L, ((W - L.width) // 2, 478))]
    for L, (x, y) in lines:
        if glow:
            pad = 60; P = Image.new('RGBA', (L.width + 2 * pad, L.height + 2 * pad), (0, 0, 0, 0)); P.alpha_composite(L, (pad, pad))
            g = tint(P, hexrgb(glow)).filter(ImageFilter.GaussianBlur(14))
            canvas.alpha_composite(g, (x - pad, y - pad)); canvas.alpha_composite(g, (x - pad, y - pad))
        canvas.alpha_composite(tint(L, hexrgb(color)), (x, y))
    return canvas.convert('RGB')

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('text'); ap.add_argument('out')
    ap.add_argument('--layout', default='full'); ap.add_argument('--color', default='#FFFFFF')
    ap.add_argument('--glow'); ap.add_argument('--bg', default='#000000'); ap.add_argument('--deco', default='#FFFFFF')
    a = ap.parse_args()
    render(a.text, a.layout, a.color, a.glow, a.bg, a.deco).save(a.out, quality=92)
