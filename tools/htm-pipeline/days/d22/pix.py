# Day 22 glitch stills: pixel art on an 86x86 grid, scaled x10 to 860x860 (same look as the Day 19 stills: green on black)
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


def inf(p):
    im, d = canvas()
    pts = []
    for k in range(200):
        t = k / 200 * 2 * math.pi
        dd = 1 + math.sin(t) ** 2
        pts.append((43 + 32 * math.cos(t) / dd, 43 + 32 * math.sin(t) * math.cos(t) / dd))
    d.line(pts + [pts[0]], fill=G, width=3)
    d.ellipse([70, 39, 78, 47], fill=G)
    for x, y in [(10, 12), (76, 10), (14, 74), (72, 76)]:
        d.rectangle([x - 1, y - 1, x + 1, y + 1], fill=G)
    save(im, p)


def heart(p):
    im, d = canvas()
    # a solid heart, then dark seams that split it into blocks
    d.ellipse([14, 16, 44, 46], fill=G)
    d.ellipse([42, 16, 72, 46], fill=G)
    d.polygon([(15, 36), (71, 36), (43, 74)], fill=G)
    for y in (28, 40, 52, 64):
        d.line([0, y, 86, y], fill=(0, 0, 0), width=2)
    for i, y in enumerate((16, 28, 40, 52, 64)):
        off = 0 if i % 2 else 7
        for x in range(off, 86, 14):
            d.line([x, y, x, y + 12], fill=(0, 0, 0), width=2)
    save(im, p)


def soul(p):
    im, d = canvas()
    head(d, 43, 30, 6)
    body(d, 43, 40, 11, 18)
    for k in range(14):
        a = k / 14 * 2 * math.pi
        r = 30 + (k * 7) % 9
        x, y = 43 + r * math.cos(a), 43 + r * math.sin(a)
        d.rectangle([x - 1, y - 1, x + 1, y + 1], fill=G)
    save(im, p)


def family(p):
    im, d = canvas()
    for x, s in [(16, 0.8), (34, 1.0), (52, 1.0), (70, 0.7)]:
        h = int(5 * s)
        head(d, x, int(50 - 20 * s), h)
        body(d, x, int(58 - 12 * s), int(9 * s), int(16 * s))
    d.line([0, 78, 86, 78], fill=G, width=2)
    for x in (25, 61):
        d.rectangle([x - 1, 14, x + 1, 16], fill=G)
    save(im, p)


def flower(p):
    im, d = canvas()
    d.line([43, 44, 43, 80], fill=G, width=3)
    d.ellipse([46, 58, 60, 66], fill=G)
    d.ellipse([26, 64, 40, 72], fill=G)
    for k in range(8):
        a = k * math.pi / 4
        x, y = 43 + 14 * math.cos(a), 30 + 14 * math.sin(a)
        d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=G)
    d.ellipse([37, 24, 49, 36], fill=(0, 0, 0))
    d.ellipse([39, 26, 47, 34], fill=G)
    save(im, p)


if __name__ == '__main__':
    out = sys.argv[1]
    for name, fn in [('inf', inf), ('heart', heart), ('soul', soul), ('family', family), ('flower', flower)]:
        fn(out + '/gs_' + name + '.jpg')
