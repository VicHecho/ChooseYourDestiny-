# Day 1 (December) glitch stills: pixel art on an 86x86 grid, scaled x10 to 860x860 (same look as the Day 19 stills: green on black)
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


def anchor(p):
    im, d = canvas()
    d.line([6, 76, 80, 76], fill=G, width=1)
    for r, n in enumerate([4, 3, 2, 1]):
        for i in range(n):
            x = 43 + (i - (n - 1) / 2) * 14
            y = 70 - r * 12
            d.rectangle([x - 6, y - 5, x + 6, y + 5], outline=G)
    d.ellipse([40, 73, 46, 79], fill=G)
    save(im, p)


def sole(p):
    im, d = canvas()
    d.ellipse([28, 24, 56, 78], outline=G, width=2)
    for x, y, r in [(30, 18, 4), (37, 14, 3), (44, 14, 3), (50, 16, 2), (55, 19, 2)]:
        d.ellipse([x - r, y - r, x + r, y + r], outline=G)
    d.ellipse([60, 4, 82, 26], outline=G, width=2)
    d.line([64, 15, 69, 20, 77, 10], fill=G, width=2)
    save(im, p)


def ripple(p):
    im, d = canvas()
    for r in (6, 14, 22, 30, 38):
        d.ellipse([43 - r, 43 - r, 43 + r, 43 + r], outline=G if r < 30 else (18, 110, 50), width=1)
    d.ellipse([40, 40, 46, 46], fill=G)
    save(im, p)


def field(p):
    im, d = canvas()
    head(d, 43, 38, 5)
    body(d, 43, 46, 8, 12)
    for x, y in [(12, 12), (74, 12), (12, 74), (74, 74)]:
        d.rectangle([x - 6, y - 6, x + 6, y + 6], outline=G)
        d.point((x, y), fill=G)
        d.line([43, 38, x, y], fill=(18, 110, 50), width=1)
    save(im, p)


def wind(p):
    im, d = canvas()
    for k, y in enumerate((20, 34, 48, 62)):
        pts = [(4 + x, y + 4 * math.sin(x / 8 + k)) for x in range(0, 70, 2)]
        d.line(pts, fill=G if k != 1 else (18, 110, 50), width=1)
    d.ellipse([70, 30, 80, 40], fill=G)
    save(im, p)


if __name__ == '__main__':
    out = sys.argv[1]
    for name, fn in [('anchor', anchor), ('sole', sole), ('ripple', ripple), ('field', field), ('wind', wind)]:
        fn(out + '/gs_' + name + '.jpg')
