# Day 25 glitch stills: pixel art on an 86x86 grid, scaled x10 to 860x860 (same look as the Day 19 stills: green on black)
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


def group(p):
    im, d = canvas()
    d.rounded_rectangle([6, 22, 80, 64], radius=18, outline=G, width=2)
    d.rectangle([12, 32, 42, 54], outline=G, width=2)
    d.ellipse([16, 38, 24, 46], outline=G)
    d.ellipse([30, 38, 38, 46], outline=G)
    d.rectangle([50, 34, 74, 52], outline=G, width=2)
    d.ellipse([54, 39, 60, 45], fill=G)
    d.ellipse([64, 39, 70, 45], fill=G)
    save(im, p)


def books(p):
    im, d = canvas()
    for x in (14, 48):
        d.rectangle([x, 20, x + 22, 62], fill=G)
        d.line([x + 5, 20, x + 5, 62], fill=(0, 0, 0), width=2)
    d.line([43, 12, 43, 74], fill=G, width=1)
    d.rectangle([14, 68, 36, 72], fill=G)
    d.rectangle([48, 68, 70, 72], fill=G)
    save(im, p)


def mirror(p):
    im, d = canvas()
    head(d, 24, 32, 6)
    body(d, 24, 42, 11, 22)
    d.line([43, 10, 43, 76], fill=G, width=1)
    for y in range(10, 76, 6):
        d.point((43, y), fill=(0, 0, 0))
    d.ellipse([56, 26, 68, 38], outline=G, width=2)
    d.polygon([(51, 64), (62, 40), (73, 64)], outline=G)
    save(im, p)


def dew(p):
    im, d = canvas()
    d.line([6, 20, 70, 34], fill=G, width=3)
    d.line([40, 27, 52, 12], fill=G, width=2)
    d.ellipse([46, 34, 78, 58], fill=G)
    d.line([48, 46, 76, 46], fill=(0, 0, 0), width=1)
    d.polygon([(22, 44), (28, 58), (16, 58)], fill=G)
    d.ellipse([16, 54, 28, 66], fill=G)
    d.rectangle([4, 76, 82, 80], fill=G)
    d.chord([4, 66, 82, 86], 180, 360, fill=G)
    save(im, p)


def eternal(p):
    im, d = canvas()
    head(d, 43, 34, 6)
    body(d, 43, 44, 12, 20)
    for r in (22, 30, 38):
        d.arc([43 - r, 43 - r, 43 + r, 43 + r], 200, 340, fill=G, width=1)
        d.arc([43 - r, 43 - r, 43 + r, 43 + r], 20, 160, fill=G, width=1)
    save(im, p)


if __name__ == '__main__':
    out = sys.argv[1]
    for name, fn in [('group', group), ('books', books), ('mirror', mirror), ('dew', dew), ('eternal', eternal)]:
        fn(out + '/gs_' + name + '.jpg')
