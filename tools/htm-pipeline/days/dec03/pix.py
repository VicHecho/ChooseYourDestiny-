# Day 3 (December) glitch stills: pixel art on an 86x86 grid, scaled x10 to 860x860 (same look as the Day 19 stills: green on black)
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


def flower(p):
    im, d = canvas()
    d.line([43, 80, 43, 40], fill=G, width=2)
    d.ellipse([26, 54, 42, 62], outline=G)
    d.ellipse([44, 60, 60, 68], outline=G)
    for k in range(8):
        a = math.radians(k * 45)
        x, y = 43 + 12 * math.cos(a), 30 + 12 * math.sin(a)
        d.ellipse([x - 5, y - 5, x + 5, y + 5], outline=G)
    d.ellipse([39, 26, 47, 34], fill=G)
    save(im, p)


def light(p):
    im, d = canvas()
    for k in (-1, 0, 1):
        d.line([4, 20 + k * 6, 28, 40 + k * 3], fill=(18, 110, 50), width=1)
        d.line([34, 40 + k * 3, 62, 22 + k * 6], fill=G, width=1)
    for k in range(6):
        a = math.radians(k * 60)
        d.ellipse([31 + 5 * math.cos(a) - 3, 44 + 5 * math.sin(a) - 3, 31 + 5 * math.cos(a) + 3, 44 + 5 * math.sin(a) + 3], outline=G)
    d.line([31, 50, 31, 80], fill=G)
    d.ellipse([62, 10, 82, 30], outline=G, width=2)
    d.line([66, 20, 71, 25, 78, 15], fill=G, width=2)
    save(im, p)


def worlds(p):
    im, d = canvas()
    for x, y, r in [(22, 24, 12), (56, 20, 10), (70, 50, 13), (30, 60, 14), (52, 74, 8)]:
        d.ellipse([x - r, y - r, x + r, y + r], outline=G if r > 11 else (18, 110, 50), width=1)
    save(im, p)


def pull(p):
    im, d = canvas()
    d.ellipse([40, 8, 80, 48], outline=G, width=2)
    d.ellipse([50, 18, 70, 38], outline=(18, 110, 50))
    head(d, 18, 56, 5)
    body(d, 18, 64, 8, 12)
    d.line([24, 56, 44, 40], fill=G, width=1)
    d.polygon([(26, 58), (24, 52), (30, 54)], fill=G)
    save(im, p)


def creator(p):
    im, d = canvas()
    d.ellipse([8, 8, 78, 78], outline=G, width=2)
    d.ellipse([28, 34, 58, 52], outline=G, width=2)
    d.ellipse([39, 39, 47, 47], fill=G)
    for k in range(3):
        d.arc([60 - k * 3, 54 - k * 3, 74 + k * 3, 68 + k * 3], 300, 60, fill=G)
    save(im, p)


if __name__ == '__main__':
    out = sys.argv[1]
    for name, fn in [('flower', flower), ('light', light), ('worlds', worlds), ('pull', pull), ('creator', creator)]:
        fn(out + '/gs_' + name + '.jpg')
