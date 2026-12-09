# Day 21 glitch stills: pixel art on an 86x86 grid, scaled x10 to 860x860 (same look as the Day 19 stills: green on black)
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


def countdown(p):
    im, d = canvas()
    d.ellipse([18, 14, 68, 64], outline=G, width=3)
    for k in range(12):
        a = math.radians(k * 30 - 90)
        d.rectangle([43 + 21 * math.cos(a) - 1, 39 + 21 * math.sin(a) - 1, 43 + 21 * math.cos(a) + 1, 39 + 21 * math.sin(a) + 1], fill=G)
    d.line([43, 39, 43, 24], fill=G, width=3)
    d.line([43, 39, 32, 46], fill=G, width=3)
    # a counter-clockwise arrow over the top left
    d.arc([10, 6, 76, 72], 200, 260, fill=G, width=2)
    d.polygon([(11, 32), (8, 24), (16, 27)], fill=G)
    # 3 2 1 as small bars underneath, shrinking
    for i, w in enumerate((3, 2, 1)):
        for j in range(w):
            d.rectangle([24 + i * 16 + j * 4, 72, 26 + i * 16 + j * 4, 80], fill=G)
    save(im, p)


def stream(p):
    im, d = canvas()
    d.polygon([(6, 80), (30, 36), (43, 16), (56, 34), (80, 80)], outline=G)
    d.polygon([(38, 24), (43, 16), (48, 24), (43, 22)], fill=G)
    pts = [(44, 26), (40, 36), (47, 46), (39, 56), (46, 66), (42, 80)]
    d.line(pts, fill=G, width=3)
    for x, y in [(14, 10), (70, 8), (78, 24)]:
        d.rectangle([x - 1, y - 1, x + 1, y + 1], fill=G)
    save(im, p)


def loop(p):
    im, d = canvas()
    d.arc([12, 14, 74, 72], 20, 340, fill=G, width=3)
    d.polygon([(72, 36), (78, 46), (66, 46)], fill=G)
    head(d, 43, 34, 5)
    body(d, 43, 42, 9, 14)
    save(im, p)


def wheat(p):
    im, d = canvas()
    for x in (16, 26, 36):
        d.line([x, 76, x, 22], fill=G, width=2)
        for j in range(5):
            y = 22 + j * 7
            d.ellipse([x - 5, y, x - 1, y + 6], fill=G)
            d.ellipse([x + 1, y, x + 5, y + 6], fill=G)
    d.chord([46, 44, 80, 78], 180, 360, fill=G)
    d.rectangle([46, 60, 80, 70], fill=G)
    for x in (54, 63, 72):
        d.line([x - 3, 52, x + 2, 58], fill=(0, 0, 0), width=2)
    save(im, p)


def build(p):
    im, d = canvas()
    for i, (x, y) in enumerate([(18, 66), (34, 66), (50, 66), (26, 52), (42, 52), (34, 38)]):
        d.rectangle([x, y, x + 14, y + 12], outline=G, width=2)
        if i < 5:
            d.rectangle([x + 3, y + 3, x + 11, y + 9], fill=G)
    # the hand above, placing the last block
    d.rectangle([56, 14, 76, 24], fill=G)
    for k in range(4):
        d.rectangle([56 + k * 5, 24, 59 + k * 5, 34], fill=G)
    d.line([52, 30, 44, 36], fill=G, width=2)
    d.line([0, 80, 86, 80], fill=G, width=2)
    save(im, p)


if __name__ == '__main__':
    out = sys.argv[1]
    for name, fn in [('countdown', countdown), ('stream', stream), ('loop', loop), ('wheat', wheat), ('build', build)]:
        fn(out + '/gs_' + name + '.jpg')
