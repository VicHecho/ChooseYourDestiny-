# Day 24 glitch stills: pixel art on an 86x86 grid, scaled x10 to 860x860 (same look as the Day 19 stills: green on black)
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


def trans(p):
    im, d = canvas()
    head(d, 20, 28, 6)
    body(d, 20, 38, 11, 24)
    d.line([34, 43, 50, 43], fill=G, width=2)
    d.polygon([(50, 38), (56, 43), (50, 48)], fill=G)
    d.polygon([(70, 16), (80, 32), (76, 66), (64, 66), (60, 32)], outline=G)
    d.line([60, 32, 70, 40, 80, 32], fill=G)
    d.line([70, 40, 70, 66], fill=G)
    for x, y in [(40, 30), (44, 56), (52, 26)]:
        d.rectangle([x - 1, y - 1, x + 1, y + 1], fill=G)
    save(im, p)


def bone(p):
    im, d = canvas()
    d.line([14, 24, 36, 46], fill=G, width=5)
    for x, y in [(12, 20), (18, 18), (34, 48), (40, 44)]:
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=G)
    d.line([40, 30, 52, 30], fill=G, width=1)
    d.polygon([(52, 27), (56, 30), (52, 33)], fill=G)
    d.line([62, 18, 76, 62], fill=G, width=6)
    d.polygon([(74, 60), (80, 62), (80, 72)], fill=G)
    save(im, p)


def path(p):
    im, d = canvas()
    pts = []
    for k in range(12):
        row, col = divmod(k, 4)
        x = 14 + (3 - col if row % 2 else col) * 19
        y = 20 + row * 22
        pts.append((x, y))
    d.line(pts, fill=G, width=2)
    for i, (x, y) in enumerate(pts):
        r = 5 if i == len(pts) - 1 else 3
        d.ellipse([x - r, y - r, x + r, y + r], fill=G)
    save(im, p)


def eye(p):
    im, d = canvas()
    d.ellipse([6, 22, 80, 62], outline=G, width=3)
    d.ellipse([33, 34, 43, 44], fill=G)
    d.ellipse([43, 34, 53, 44], fill=G)
    d.polygon([(33, 41), (53, 41), (43, 54)], fill=G)
    save(im, p)


def deeds(p):
    im, d = canvas()
    for i, (x, y) in enumerate([(18, 66), (34, 66), (50, 66), (26, 52), (42, 52)]):
        d.rectangle([x, y, x + 14, y + 12], outline=G, width=2)
        d.rectangle([x + 3, y + 3, x + 11, y + 9], fill=G)
    d.ellipse([28, 22, 40, 34], fill=G)
    d.ellipse([38, 22, 50, 34], fill=G)
    d.polygon([(29, 30), (49, 30), (39, 44)], fill=G)
    d.line([0, 80, 86, 80], fill=G, width=2)
    save(im, p)


if __name__ == '__main__':
    out = sys.argv[1]
    for name, fn in [('trans', trans), ('bone', bone), ('path', path), ('eye', eye), ('deeds', deeds)]:
        fn(out + '/gs_' + name + '.jpg')
