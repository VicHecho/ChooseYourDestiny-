# Day 23 glitch stills: pixel art on an 86x86 grid, scaled x10 to 860x860 (same look as the Day 19 stills: green on black)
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


def globe(p):
    im, d = canvas()
    d.ellipse([16, 14, 70, 68], outline=G, width=3)
    d.ellipse([32, 14, 54, 68], outline=G, width=2)
    d.line([16, 41, 70, 41], fill=G, width=2)
    d.line([20, 28, 66, 28], fill=G, width=1)
    d.line([20, 54, 66, 54], fill=G, width=1)
    for i in range(3):
        d.rectangle([74, 20 + i * 14, 80, 26 + i * 14], outline=G)
        d.line([75, 23 + i * 14, 77, 25 + i * 14, 80, 19 + i * 14], fill=G)
    save(im, p)


def sprout(p):
    im, d = canvas()
    d.line([43, 78, 43, 30], fill=G, width=3)
    for i, y in enumerate((66, 56, 46, 38)):
        if i % 2:
            d.ellipse([44, y - 4, 60, y + 4], fill=G)
        else:
            d.ellipse([26, y - 4, 42, y + 4], fill=G)
    for k in range(8):
        a = k * math.pi / 4
        x, y = 43 + 9 * math.cos(a), 22 + 9 * math.sin(a)
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=G)
    d.rectangle([24, 78, 62, 82], fill=G)
    save(im, p)


def why(p):
    im, d = canvas()
    d.arc([26, 12, 60, 46], 180, 45, fill=G, width=6)
    d.line([55, 40, 43, 50], fill=G, width=6)
    d.rectangle([40, 48, 46, 60], fill=G)
    d.rectangle([40, 66, 46, 72], fill=G)
    save(im, p)


def ring(p):
    im, d = canvas()
    d.ellipse([14, 14, 72, 72], outline=G, width=2)
    for k in range(8):
        a = k * math.pi / 4 - math.pi / 2
        x, y = 43 + 29 * math.cos(a), 43 + 29 * math.sin(a)
        m = k % 4
        if m == 0:
            d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=G)
        elif m == 1:
            d.rectangle([x - 5, y - 5, x + 5, y + 5], fill=G)
        elif m == 2:
            d.polygon([(x, y - 7), (x + 7, y + 5), (x - 7, y + 5)], fill=G)
        else:
            d.polygon([(x, y - 7), (x + 7, y), (x, y + 7), (x - 7, y)], fill=G)
    d.ellipse([38, 38, 48, 48], fill=G)
    save(im, p)


def within(p):
    im, d = canvas()
    head(d, 43, 24, 7)
    body(d, 43, 36, 16, 34)
    d.ellipse([37, 50, 49, 62], fill=(0, 0, 0))
    d.ellipse([40, 53, 46, 59], fill=G)
    for k in range(12):
        a = k * math.pi / 6
        x, y = 43 + 36 * math.cos(a), 46 + 36 * math.sin(a)
        d.rectangle([x - 1, y - 1, x + 1, y + 1], fill=G)
    save(im, p)


if __name__ == '__main__':
    out = sys.argv[1]
    for name, fn in [('globe', globe), ('sprout', sprout), ('why', why), ('ring', ring), ('within', within)]:
        fn(out + '/gs_' + name + '.jpg')
