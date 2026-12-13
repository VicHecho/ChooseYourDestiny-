# Day 12 (December) glitch stills: pixel art on an 86x86 grid, scaled x10 to 860x860 (same look as the Day 19 stills: green on black)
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


def feather(p):
    im, d = canvas()
    d.arc([10, 20, 60, 70], 180, 300, fill=G, width=3)
    for k in range(5):
        d.line([20 + k * 7, 30 + k * 2, 14 + k * 7, 44 + k * 3], fill=(18, 110, 50))
    d.line([64, 18, 78, 46], fill=G, width=2)
    for k in range(4):
        d.line([66 + k * 3, 22 + k * 6, 72 + k * 3, 20 + k * 6], fill=G)
    save(im, p)


def leaf12(p):
    im, d = canvas()
    d.line([30, 80, 30, 30], fill=G, width=3)
    d.line([30, 50, 14, 36], fill=G, width=2); d.line([30, 42, 46, 28], fill=G, width=2)
    d.ellipse([60, 54, 74, 70], outline=G)
    d.line([46, 28, 62, 56], fill=(18, 110, 50))
    save(im, p)


def whole(p):
    im, d = canvas()
    d.ellipse([22, 22, 64, 64], outline=G, width=3)
    for i in range(8):
        a = i * math.pi / 4
        x, y = 43 + 32 * math.cos(a), 43 + 32 * math.sin(a)
        d.rectangle([x - 2, y - 2, x + 2, y + 2], fill=(18, 110, 50))
    save(im, p)


def deeds(p):
    im, d = canvas()
    d.ellipse([24, 6, 62, 44], outline=G, width=2)
    for k in range(3):
        d.rectangle([22 + k * 16, 60, 30 + k * 16, 68], fill=G)
    head(d, 43, 50, 3)
    save(im, p)


def loop(p):
    im, d = canvas()
    d.ellipse([12, 24, 44, 60], outline=G, width=2); d.ellipse([42, 24, 74, 60], outline=G, width=2)
    d.ellipse([40, 38, 46, 44], fill=G)
    save(im, p)


if __name__ == '__main__':
    out = sys.argv[1]
    for name, fn in [('feather', feather), ('leaf12', leaf12), ('whole', whole), ('deeds', deeds), ('loop', loop)]:
        fn(out + '/gs_' + name + '.jpg')
