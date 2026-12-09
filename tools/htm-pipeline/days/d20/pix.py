# Day 20 glitch stills: pixel art on an 86x86 grid, scaled x10 to 860x860 (same look as the Day 19 stills: green on black)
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


def distant(p):
    im, d = canvas()
    head(d, 43, 40, 4)
    body(d, 43, 46, 7, 10)
    for r in (16, 26, 36):
        for k in range(0, 360, 20):
            a = math.radians(k)
            d.rectangle([43 + r * math.cos(a) - 0.5, 46 + r * 0.8 * math.sin(a) - 0.5, 43 + r * math.cos(a) + 0.5, 46 + r * 0.8 * math.sin(a) + 0.5], fill=G)
    for x, y in [(8, 10), (76, 12), (12, 74), (78, 72), (40, 4), (80, 40), (5, 44)]:
        d.rectangle([x - 1, y - 1, x + 1, y + 1], fill=G)
    save(im, p)


def soul(p):
    im, d = canvas()
    for x in (20, 66):
        head(d, x, 32, 6)
        body(d, x, 40, 11, 20)
    for x in range(29, 56, 6):
        d.rectangle([x, 45, x + 3, 46], fill=G)
    # a key of light already inside the second figure
    d.rectangle([61, 44, 71, 56], fill=(0, 0, 0))
    d.ellipse([63, 44, 69, 50], fill=G)
    d.rectangle([65, 49, 67, 56], fill=G)
    d.rectangle([67, 53, 69, 54], fill=G)
    save(im, p)


def signal(p):
    im, d = canvas()
    d.polygon([(43, 34), (32, 76), (36, 76), (43, 44), (50, 76), (54, 76)], fill=G)
    d.line([37, 60, 49, 60], fill=G, width=2)
    head(d, 43, 30, 3)
    for r in (10, 18, 26):
        d.arc([43 - r, 30 - r, 43 + r, 30 + r], 200, 340, fill=G, width=2)
    save(im, p)


def celestial(p):
    im, d = canvas()
    d.ellipse([16, 18, 40, 42], fill=G)
    for k in range(0, 360, 45):
        a = math.radians(k)
        d.line([28 + 16 * math.cos(a), 30 + 16 * math.sin(a), 28 + 21 * math.cos(a), 30 + 21 * math.sin(a)], fill=G, width=2)
    d.ellipse([52, 50, 66, 64], fill=G)
    d.ellipse([45, 54, 73, 60], outline=G)
    for x, y in [(72, 14), (60, 26), (14, 66), (32, 76), (80, 36)]:
        d.rectangle([x - 1, y - 1, x + 1, y + 1], fill=G)
    save(im, p)


def light(p):
    im, d = canvas()
    d.ellipse([28, 34, 44, 50], fill=G)
    d.ellipse([42, 34, 58, 50], fill=G)
    d.polygon([(29, 45), (57, 45), (43, 62)], fill=G)
    for k in range(0, 360, 30):
        a = math.radians(k)
        d.line([43 + 27 * math.cos(a), 47 + 27 * math.sin(a), 43 + 35 * math.cos(a), 47 + 35 * math.sin(a)], fill=G, width=2)
    save(im, p)


if __name__ == '__main__':
    out = sys.argv[1]
    for name, fn in [('distant', distant), ('soul', soul), ('signal', signal), ('celestial', celestial), ('light', light)]:
        fn(out + '/gs_' + name + '.jpg')
