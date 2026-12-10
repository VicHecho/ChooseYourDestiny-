#!/usr/bin/env python3
"""Render a daily astrology carousel in a pixel-art style.

Usage:
  python3 carousel.py content.json outdir [--brand "@yourhandle"]

content.json:
  {"title": "THE SKY", "date": "Thu Dec 10",
   "slides": [{"kicker": "MOON", "head": "Waning Crescent", "body": "Short paragraph...", "glyph": "☽"}, ...]}

Writes outdir/slide-01.jpg... at 1080x1350 (Instagram/Facebook/Threads carousel) and
outdir/9x16/slide-01.jpg... at 1080x1920 (TikTok photo mode, YouTube Short frames).
JPEG on purpose: TikTok photo posts reject PNG.
Needs: pip install pillow fonttools. Fonts in this folder: Press Start 2P and Pixelify Sans (SIL Open Font License).
Symbols the pixel fonts lack (♈ ☽ ♄ ...) fall back to DejaVu Sans (apt install fonts-dejavu-core).
"""
import argparse, json, os, random, glob
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
PS = os.path.join(HERE, 'PressStart2P-Regular.ttf')
PX = os.path.join(HERE, 'PixelifySans-wght.ttf')
FALLBACK = (glob.glob('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf') +
            glob.glob('/System/Library/Fonts/Apple Symbols.ttf') + glob.glob('C:/Windows/Fonts/seguisym.ttf'))[0]
BG, PANEL, EDGE, GOLD, INK, ORANGE, VIOLET, DIM = '#0A071C', '#2B1F5C', '#3B2F7A', '#FFC94D', '#F4F2FA', '#FF6A3D', '#9D7BFF', '#A9B4C6'
_cm = {}


def has(path, ch):
    if path not in _cm:
        _cm[path] = set(TTFont(path)['cmap'].getBestCmap())
    return ord(ch) in _cm[path] or ch == ' '


def runs(text, path):
    out = []
    for ch in text:
        p = path if has(path, ch) else FALLBACK
        if out and out[-1][0] == p: out[-1][1] += ch
        else: out.append([p, ch])
    return out


def width(text, path, size):
    return sum(ImageFont.truetype(p, size if p == path else int(size * 1.15)).getlength(s) for p, s in runs(text, path))


def put(d, x, y, text, path, size, fill, center=False):
    if center: x -= width(text, path, size) / 2
    for p, s in runs(text, path):
        sz = size if p == path else int(size * 1.15)
        f = ImageFont.truetype(p, sz)
        d.text((x, y - (0 if p == path else size * 0.18)), s, font=f, fill=fill)
        x += f.getlength(s)


def wrap(text, path, size, maxw):
    lines, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if width(t, path, size) <= maxw: cur = t
        else: lines.append(cur); cur = w
    return lines + [cur] if cur else lines


def stars(d, W, H, seed):
    r = random.Random(seed)
    for _ in range(140):
        x, y, s = r.randrange(W), r.randrange(H), r.choice([2, 2, 3, 4])
        d.rectangle([x, y, x + s, y + s], fill=r.choice([INK, DIM, VIOLET, GOLD]))


def slide(c, s, i, n, W, H, brand):
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im); stars(d, W, H, i)
    m = 70; top = (H - 1210) // 2 if H > 1350 else 70
    put(d, m, top, c.get('title', 'THE SKY'), PS, 34, GOLD)
    put(d, W - m - width(c.get('date', ''), PS, 22), top + 8, c.get('date', ''), PS, 22, DIM)
    box = [m - 10, top + 90, W - m + 10, top + 1080]
    d.rectangle(box, fill=PANEL, outline=EDGE, width=8)
    for k in range(0, W, 16): d.rectangle([k, box[1] - 8, k + 8, box[1] - 2], fill=EDGE)  # pixel crenellation
    y = box[1] + 60
    if s.get('glyph'):
        put(d, W / 2, y, s['glyph'], PX, 150, GOLD, center=True); y += 210
    put(d, W / 2, y, s.get('kicker', '').upper(), PS, 26, ORANGE, center=True); y += 70
    for line in wrap(s.get('head', ''), PS, 40, W - 2 * m - 60):
        put(d, W / 2, y, line, PS, 40, INK, center=True); y += 64
    y += 30
    for line in wrap(s.get('body', ''), PX, 44, W - 2 * m - 90):
        put(d, W / 2, y, line, PX, 44, DIM, center=True); y += 60
    put(d, m, box[3] + 50, brand, PS, 20, VIOLET)
    put(d, W - m - width(f'{i}/{n}', PS, 20), box[3] + 50, f'{i}/{n}', PS, 20, DIM)
    return im


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('content'); ap.add_argument('outdir'); ap.add_argument('--brand', default='')
    a = ap.parse_args()
    c = json.load(open(a.content, encoding='utf-8'))
    os.makedirs(os.path.join(a.outdir, '9x16'), exist_ok=True)
    n = len(c['slides'])
    for i, s in enumerate(c['slides'], 1):
        slide(c, s, i, n, 1080, 1350, a.brand).save(os.path.join(a.outdir, f'slide-{i:02d}.jpg'), quality=92)
        slide(c, s, i, n, 1080, 1920, a.brand).save(os.path.join(a.outdir, '9x16', f'slide-{i:02d}.jpg'), quality=92)
    print('wrote', n, 'slides to', a.outdir)
