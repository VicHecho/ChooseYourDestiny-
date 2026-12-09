# Day 30 glitch stills: pixel art on an 86x86 grid, scaled x10 to 860x860 (same look as the Day 19 stills: green on black)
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


def ignite(p):
    im, d = canvas()
    for x in range(4, 82, 8):
        d.line([x, 72, x + 5, 72], fill=G, width=2)
    d.ellipse([29, 14, 57, 42], outline=G, width=3)
    d.ellipse([38, 23, 48, 33], fill=G)
    for x in (36, 43, 50):
        for y in range(46, 68, 6):
            d.line([x, y, x, y + 3], fill=G, width=1)
    save(im, p)


def harmony(p):
    im, d = canvas()
    for k in range(8):
        a = math.radians(k * 45)
        pts = []
        for j in range(24):
            u = j / 23 * 2 * math.pi
            x, y = 6 * math.cos(u), 18 + 18 * math.sin(u)
            pts.append((43 + x * math.cos(a) - y * math.sin(a), 43 + x * math.sin(a) + y * math.cos(a)))
        d.polygon(pts, outline=G)
    d.ellipse([39, 39, 47, 47], fill=G)
    save(im, p)


def awe(p):
    im, d = canvas()
    d.ellipse([18, 30, 68, 56], outline=G, width=2)
    d.ellipse([36, 36, 50, 50], fill=G)
    for a in range(0, 360, 30):
        r = math.radians(a)
        d.point((43 + 38 * math.cos(r), 43 + 38 * math.sin(r)), fill=G)
        d.point((43 + 34 * math.cos(r), 43 + 34 * math.sin(r)), fill=G)
    save(im, p)


def cycle(p):
    im, d = canvas()
    for i in range(30):
        a = math.radians(i * 12 - 90)
        x, y = 43 + 32 * math.cos(a), 43 + 32 * math.sin(a)
        r = 3 if i in (0, 29) else 1
        d.ellipse([x - r, y - r, x + r, y + r], fill=G)
    d.arc([11, 11, 75, 75], 0, 360, fill=(18, 110, 50))
    save(im, p)


def origin(p):
    im, d = canvas()
    for x, y in [(12, 12), (74, 12), (12, 74), (74, 74), (43, 6), (43, 80)]:
        d.line([x, y, 43, 43], fill=(18, 110, 50), width=1)
        d.rectangle([x - 4, y - 4, x + 4, y + 4], outline=G)
    d.ellipse([36, 36, 50, 50], fill=G)
    save(im, p)


if __name__ == '__main__':
    out = sys.argv[1]
    for name, fn in [('ignite', ignite), ('harmony', harmony), ('awe', awe), ('cycle', cycle), ('origin', origin)]:
        fn(out + '/gs_' + name + '.jpg')
