# Day 6 (December) glitch stills: pixel art on an 86x86 grid, scaled x10 to 860x860 (same look as the Day 19 stills: green on black)
# usage: python3 pix.py <out_dir>   -> writes gs_<name>.jpg for each still
import sys, math
from PIL import Image, ImageDraw

G = (34, 197, 94)


def canvas():
    im = Image.new('RGB', (86, 86), (0, 0, 0))
    return im, ImageDraw.Draw(im)


def save(im, path):
    im.resize((860, 860), Image.NEAREST).save(path, 'JPEG', quality=85)


def head(d, x, y, r=5):
    d.ellipse([x - r, y - r, x + r, y + r], fill=G)


def body(d, x, y, w=9, h=12):
    d.polygon([(x - w, y + h), (x, y - 2), (x + w, y + h)], fill=G)


def target(p):
    im, d = canvas()
    d.line([4, 56, 20, 40, 34, 50, 52, 30, 66, 46, 82, 36], fill=(18, 110, 50), width=1)
    d.ellipse([46, 18, 70, 42], outline=G, width=2)
    for dx, dy in [(0, -1), (0, 1), (-1, 0), (1, 0)]:
        d.line([58 + dx * 8, 30 + dy * 8, 58 + dx * 16, 30 + dy * 16], fill=G)
    d.point((58, 30), fill=G)
    d.line([30, 82, 56, 34], fill=G, width=1)
    save(im, p)


def range_(p):
    im, d = canvas()
    d.line([10, 82, 41, 14], fill=G, width=1)
    d.line([76, 82, 45, 14], fill=G, width=1)
    for k in range(6):
        y = 80 - k * 12
        w = 16 - k * 2
        d.line([43 - w, y, 43 + w, y], fill=G if k < 5 else (18, 110, 50))
    d.ellipse([37, 8, 49, 20], outline=G)
    save(im, p)


def null(p):
    im, d = canvas()
    d.ellipse([18, 18, 68, 68], outline=G)
    for i in range(24):
        a = i * 2.4
        r = 6 + (i % 5) * 7
        d.point((43 + r * math.cos(a), 43 + r * math.sin(a)), fill=(200, 80, 120) if i % 3 else G)
    save(im, p)


def flipped(p):
    im, d = canvas()
    d.ellipse([14, 30, 72, 56], outline=G, width=2)
    d.line([14, 43, 72, 43], fill=(18, 110, 50))
    d.ellipse([34, 30, 52, 56], outline=(18, 110, 50))
    d.polygon([(43, 62), (39, 70), (47, 70)], fill=G)
    for x in range(8, 80, 8):
        d.line([x, 20, x + 4, 20], fill=G)
    save(im, p)


def eternal(p):
    im, d = canvas()
    for r in (18, 28, 38):
        d.ellipse([43 - r, 43 - r, 43 + r, 43 + r], outline=G if r == 28 else (18, 110, 50), width=1)
    head(d, 43, 36, 5)
    body(d, 43, 44, 8, 12)
    save(im, p)


if __name__ == '__main__':
    out = sys.argv[1]
    for name, fn in [('target', target), ('range', range_), ('null', null), ('flipped', flipped), ('eternal', eternal)]:
        fn(out + '/gs_' + name + '.jpg')
