# Day 11 (December) glitch stills: pixel art on an 86x86 grid, scaled x10 to 860x860 (same look as the Day 19 stills: green on black)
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


def animal(p):
    im, d = canvas()
    d.ellipse([22, 44, 64, 72], outline=G, width=2)
    d.ellipse([16, 22, 44, 48], outline=G, width=2)
    d.polygon([(18, 26), (20, 12), (28, 22)], outline=G)
    d.polygon([(32, 22), (40, 12), (42, 26)], outline=G)
    d.point((25, 34), fill=G); d.point((35, 34), fill=G)
    d.line([62, 64, 76, 48], fill=G, width=2)
    save(im, p)


def dual(p):
    im, d = canvas()
    head(d, 20, 40, 5); body(d, 20, 46, 8, 12)
    d.ellipse([54, 40, 76, 58], outline=G); d.ellipse([56, 28, 70, 42], outline=G)
    d.line([28, 38, 54, 36], fill=(18, 110, 50)); d.line([54, 42, 28, 44], fill=(18, 110, 50))
    save(im, p)


def key(p):
    im, d = canvas()
    d.ellipse([14, 30, 38, 54], outline=G, width=3)
    d.line([38, 42, 74, 42], fill=G, width=3)
    d.line([64, 42, 64, 52], fill=G, width=3); d.line([72, 42, 72, 50], fill=G, width=3)
    save(im, p)


def eleven(p):
    im, d = canvas()
    for x in (30, 54):
        d.line([x, 20, x, 66], fill=G, width=3); d.line([x - 6, 26, x, 20], fill=G, width=3)
    d.ellipse([8, 8, 78, 78], outline=(18, 110, 50))
    save(im, p)


def share(p):
    im, d = canvas()
    head(d, 43, 36, 5); body(d, 43, 42, 8, 10)
    for x in (16, 70):
        head(d, x, 58, 4); body(d, x, 63, 6, 8)
        d.line([43, 50, x, 54], fill=(18, 110, 50))
    d.ellipse([35, 8, 51, 24], outline=G)
    save(im, p)


if __name__ == '__main__':
    out = sys.argv[1]
    for name, fn in [('animal', animal), ('dual', dual), ('key', key), ('eleven', eleven), ('share', share)]:
        fn(out + '/gs_' + name + '.jpg')
