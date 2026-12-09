# Day 29 glitch stills: pixel art on an 86x86 grid, scaled x10 to 860x860 (same look as the Day 19 stills: green on black)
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


def impulse(p):
    im, d = canvas()
    for i in range(28):
        x, y = 8 + (i % 7) * 11, 14 + (i // 7) * 11
        tx, ty = 43 + (x - 43) * 0.5, 43 + (y - 43) * 0.5
        d.point((x, y), fill=G)
        d.line([x, y, tx, ty], fill=(18, 90, 44), width=1)
    d.ellipse([37, 37, 49, 49], fill=G)
    save(im, p)


def sphere(p):
    im, d = canvas()
    d.ellipse([16, 16, 70, 70], outline=G, width=3)
    d.ellipse([26, 26, 60, 60], outline=G, width=1)
    d.ellipse([36, 36, 50, 50], fill=G)
    for a in range(0, 360, 45):
        r = math.radians(a)
        d.point((43 + 31 * math.cos(r), 43 + 31 * math.sin(r)), fill=G)
    save(im, p)


def platform(p):
    im, d = canvas()
    d.ellipse([6, 26, 30, 50], outline=G, width=2)
    d.ellipse([14, 34, 22, 42], fill=G)
    for x in range(4, 80, 8):
        d.line([x, 56, x + 5, 56], fill=G, width=2)
    d.polygon([(80, 52), (85, 56), (80, 60)], fill=G)
    save(im, p)


def panorama(p):
    im, d = canvas()
    for r in (12, 22, 32, 40):
        d.ellipse([43 - r, 43 - r, 43 + r, 43 + r], outline=G, width=1 if r < 40 else 2)
    d.ellipse([33, 38, 53, 48], outline=G, width=2)
    d.ellipse([40, 40, 46, 46], fill=G)
    save(im, p)


def source(p):
    im, d = canvas()
    for a in range(0, 360, 30):
        r = math.radians(a)
        d.line([43 + 20 * math.cos(r), 30 + 20 * math.sin(r), 43 + 30 * math.cos(r), 30 + 30 * math.sin(r)], fill=G, width=1)
    head(d, 43, 24, 7)
    body(d, 43, 38, 14, 22)
    head(d, 43, 66, 3)
    body(d, 43, 71, 6, 8)
    save(im, p)


if __name__ == '__main__':
    out = sys.argv[1]
    for name, fn in [('impulse', impulse), ('sphere', sphere), ('platform', platform), ('panorama', panorama), ('source', source)]:
        fn(out + '/gs_' + name + '.jpg')
