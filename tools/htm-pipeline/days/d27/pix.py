# Day 27 glitch stills: pixel art on an 86x86 grid, scaled x10 to 860x860 (same look as the Day 19 stills: green on black)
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


def compress(p):
    im, d = canvas()
    d.ellipse([28, 28, 58, 58], outline=G, width=2)
    d.ellipse([39, 39, 47, 47], fill=G)
    for k in range(10):
        a = k / 10 * 2 * math.pi
        x1, y1 = 43 + 38 * math.cos(a), 43 + 38 * math.sin(a)
        x2, y2 = 43 + 20 * math.cos(a), 43 + 20 * math.sin(a)
        d.line([x1, y1, x2, y2], fill=G, width=1)
        d.rectangle([x2 - 2, y2 - 2, x2 + 2, y2 + 2], fill=G)
    save(im, p)


def stairs(p):
    im, d = canvas()
    for i in range(5):
        d.rectangle([8 + i * 14, 72 - i * 12, 22 + i * 14, 80], fill=G)
    d.line([12, 56, 70, 10], fill=G, width=3)
    d.polygon([(70, 6), (76, 18), (64, 16)], fill=G)
    save(im, p)


def help(p):
    im, d = canvas()
    head(d, 22, 34, 6)
    body(d, 22, 44, 11, 22)
    head(d, 64, 34, 6)
    body(d, 64, 44, 11, 22)
    d.line([30, 50, 56, 50], fill=G, width=3)
    d.ellipse([36, 12, 44, 20], fill=G)
    d.ellipse([42, 12, 50, 20], fill=G)
    d.polygon([(36, 17), (50, 17), (43, 26)], fill=G)
    save(im, p)


def web(p):
    im, d = canvas()
    pts = [(43, 14), (16, 30), (70, 30), (24, 62), (62, 62), (43, 76)]
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            d.line([pts[i], pts[j]], fill=G, width=1)
    for x, y in pts:
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=G)
    save(im, p)


def deed(p):
    im, d = canvas()
    pts = []
    for k in range(120):
        t = k / 120 * 2 * math.pi
        dd = 1 + math.sin(t) ** 2
        pts.append((43 + 34 * math.cos(t) / dd, 22 + 34 * math.sin(t) * math.cos(t) / dd))
    d.line(pts + [pts[0]], fill=G, width=2)
    head(d, 43, 46, 6)
    body(d, 43, 56, 13, 22)
    save(im, p)


if __name__ == '__main__':
    out = sys.argv[1]
    for name, fn in [('compress', compress), ('stairs', stairs), ('help', help), ('web', web), ('deed', deed)]:
        fn(out + '/gs_' + name + '.jpg')
