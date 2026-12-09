# Day 26 glitch stills: pixel art on an 86x86 grid, scaled x10 to 860x860 (same look as the Day 19 stills: green on black)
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


def pine(d, x, y, s=1.0, fill=True):
    pts = [(x, y - 14 * s), (x + 9 * s, y + 4 * s), (x - 9 * s, y + 4 * s)]
    d.polygon(pts, fill=G if fill else None, outline=G)
    d.line([x, y + 4 * s, x, y + 8 * s], fill=G, width=1)


def forest(p):
    im, d = canvas()
    for r in range(3):
        for c in range(5):
            pine(d, 10 + c * 13 + (r % 2) * 6, 26 + r * 18, 0.8)
    d.ellipse([52, 40, 84, 72], fill=(0, 0, 0), outline=G, width=2)
    pine(d, 68, 58, 1.6)
    save(im, p)


def fractal(p):
    im, d = canvas()
    def br(x, y, a, l, n):
        if n == 0:
            return
        x2, y2 = x + l * math.cos(a), y + l * math.sin(a)
        d.line([x, y, x2, y2], fill=G, width=max(1, n // 2))
        br(x2, y2, a - 0.5, l * 0.7, n - 1)
        br(x2, y2, a + 0.5, l * 0.7, n - 1)
    br(43, 80, -math.pi / 2, 22, 7)
    save(im, p)


def spiral(p):
    im, d = canvas()
    pts = []
    for k in range(300):
        th = k / 300 * 5 * 2 * math.pi
        r = 2 + th * 1.2
        pts.append((43 + r * math.cos(th), 43 + r * math.sin(th)))
    d.line(pts, fill=G, width=2)
    x, y = pts[-1]
    d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=G)
    save(im, p)


def one(p):
    im, d = canvas()
    def lem(cx, cy, a, w):
        pts = []
        for k in range(120):
            t = k / 120 * 2 * math.pi
            dd = 1 + math.sin(t) ** 2
            pts.append((cx + a * math.cos(t) / dd, cy + a * math.sin(t) * math.cos(t) / dd))
        d.line(pts + [pts[0]], fill=G, width=w)
    lem(43, 50, 34, 3)
    for cx, cy in [(16, 16), (43, 12), (70, 16)]:
        lem(cx, cy, 9, 1)
    save(im, p)


def joy(p):
    im, d = canvas()
    d.ellipse([28, 18, 58, 48], outline=G, width=3)
    d.ellipse([35, 27, 39, 31], fill=G)
    d.ellipse([47, 27, 51, 31], fill=G)
    d.arc([34, 28, 52, 42], 20, 160, fill=G, width=2)
    for k in range(12):
        a = k * math.pi / 6
        d.line([43 + 20 * math.cos(a), 33 + 20 * math.sin(a), 43 + 27 * math.cos(a), 33 + 27 * math.sin(a)], fill=G, width=2)
    body(d, 43, 60, 12, 20)
    save(im, p)


if __name__ == '__main__':
    out = sys.argv[1]
    for name, fn in [('forest', forest), ('fractal', fractal), ('spiral', spiral), ('one', one), ('joy', joy)]:
        fn(out + '/gs_' + name + '.jpg')
