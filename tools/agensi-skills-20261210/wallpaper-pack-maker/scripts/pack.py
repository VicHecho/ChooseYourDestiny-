#!/usr/bin/env python3
"""Wallpaper pack maker: one artwork -> phone, desktop, tablet and watch sizes, plus a preview sheet.

Usage:
  python3 pack.py art.png outdir --name aurora --date 20261210 [--focus 0.5,0.45] [--bg 10,7,28] [--fit cover|contain]

--focus  x,y (0-1) point to keep when cropping (default centre)
--fit    cover = crop to fill (default); contain = whole art centred on --bg colour with a soft blurred backdrop
Writes <name>-<size>-<date>.jpg for each size and <name>-preview-<date>.jpg.
Needs: pip install pillow
"""
import argparse, os
from PIL import Image, ImageFilter, ImageDraw

SIZES = {  # name: (w, h)
    'iphone': (1179, 2556), 'iphone-max': (1290, 2796), 'android': (1440, 3120),
    'ipad': (2048, 2732), 'desktop-hd': (1920, 1080), 'desktop-4k': (3840, 2160),
    'ultrawide': (3440, 1440), 'watch': (396, 484),
}


def cover(im, w, h, fx, fy):
    s = max(w / im.width, h / im.height); r = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = min(max(0, round(fx * r.width - w / 2)), r.width - w); y = min(max(0, round(fy * r.height - h / 2)), r.height - h)
    return r.crop((x, y, x + w, y + h))


def contain(im, w, h, bg):
    back = cover(im.convert('RGB'), w, h, .5, .5).filter(ImageFilter.GaussianBlur(max(w, h) // 30))
    back = Image.blend(back, Image.new('RGB', (w, h), bg), 0.55)
    s = min(w / im.width, h / im.height) * 0.9; f = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    back.paste(f, ((w - f.width) // 2, (h - f.height) // 2), f if f.mode == 'RGBA' else None)
    return back


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('art'); ap.add_argument('outdir'); ap.add_argument('--name', required=True); ap.add_argument('--date', required=True)
    ap.add_argument('--focus', default='0.5,0.5'); ap.add_argument('--bg', default='10,7,28'); ap.add_argument('--fit', default='cover')
    a = ap.parse_args(); os.makedirs(a.outdir, exist_ok=True)
    fx, fy = map(float, a.focus.split(',')); bg = tuple(map(int, a.bg.split(',')))
    art = Image.open(a.art); art = art.convert('RGBA') if a.fit == 'contain' else art.convert('RGB')
    if min(art.size) < 1500: print('warning: art is small (%dx%d); large sizes will be soft' % art.size)
    outs = []
    for k, (w, h) in SIZES.items():
        im = contain(art, w, h, bg) if a.fit == 'contain' else cover(art, w, h, fx, fy)
        p = os.path.join(a.outdir, f'{a.name}-{k}-{a.date}.jpg'); im.convert('RGB').save(p, quality=92, optimize=True); outs.append((k, im))
    # preview sheet: all sizes scaled to 600 px tall, side by side
    th = [(k, i.convert('RGB').resize((round(i.width * 600 / i.height), 600))) for k, i in outs]
    sheet = Image.new('RGB', (sum(t.width for _, t in th) + 30 * (len(th) + 1), 680), (24, 24, 28)); d = ImageDraw.Draw(sheet); x = 30
    for k, t in th:
        sheet.paste(t, (x, 30)); d.text((x, 645), k, fill=(200, 200, 210)); x += t.width + 30
    sheet.save(os.path.join(a.outdir, f'{a.name}-preview-{a.date}.jpg'), quality=88)
    print('wrote', len(outs), 'wallpapers + preview to', a.outdir)


if __name__ == '__main__':
    main()
