# Day 10 (December) glitch stills: pixel art on an 86x86 grid, scaled x10 to 860x860 (same look as the Day 19 stills: green on black)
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


def cloudshape(d, x, y, s=1, fill=None):
    for cx, cy, r in [(-12, 2, 9), (-2, -6, 11), (10, -2, 9), (18, 4, 7), (-20, 6, 6)]:
        d.ellipse([x + (cx - r) * s, y + (cy - r) * s, x + (cx + r) * s, y + (cy + r) * s], outline=G, fill=fill)


def scan(p):
    im, d = canvas()
    for x, y in [(14, 20), (70, 18), (20, 66), (66, 64), (43, 12), (43, 74)]:
        d.rectangle([x - 4, y - 4, x + 4, y + 4], outline=G)
    d.ellipse([28, 28, 58, 58], outline=G, width=2)
    d.ellipse([8, 8, 78, 78], outline=(18, 110, 50))
    save(im, p)


def partial(p):
    im, d = canvas()
    for k in range(6):
        x = 10 + k * 12
        d.rectangle([x, 60 - k * 7, x + 8, 70], fill=G if k < 3 else (18, 110, 50))
    d.line([6, 74, 80, 74], fill=G)
    save(im, p)


def device(p):
    im, d = canvas()
    d.rectangle([18, 20, 68, 52], outline=G, width=2)
    d.line([30, 60, 56, 60], fill=G, width=2)
    for k in range(4):
        d.line([24, 28 + k * 6, 24 + 10 + k * 8, 28 + k * 6], fill=(18, 110, 50))
    d.ellipse([60, 8, 80, 28], outline=G)
    save(im, p)


def ten(p):
    im, d = canvas()
    d.line([26, 20, 26, 66], fill=G, width=3)
    d.line([20, 26, 26, 20], fill=G, width=3)
    d.ellipse([40, 20, 66, 66], outline=G, width=3)
    save(im, p)


def everywhere(p):
    im, d = canvas()
    for i in range(8):
        a = i * math.pi / 4
        x, y = 43 + 30 * math.cos(a), 43 + 30 * math.sin(a)
        head(d, x, y - 3, 3)
        body(d, x, y, 4, 5)
    head(d, 43, 40, 4)
    body(d, 43, 45, 6, 8)
    save(im, p)


if __name__ == '__main__':
    out = sys.argv[1]
    for name, fn in [('scan', scan), ('partial', partial), ('device', device), ('ten', ten), ('everywhere', everywhere)]:
        fn(out + '/gs_' + name + '.jpg')
