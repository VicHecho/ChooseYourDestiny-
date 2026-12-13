# Day 13 (December) glitch stills: pixel art on an 86x86 grid, scaled x10 to 860x860 (green on black, same look as Day 12)
# usage: python3 pix.py <out_dir>   -> writes gs_<name>.jpg for each still
import sys, math
from PIL import Image, ImageDraw

G = (34, 197, 94)
DG = (18, 110, 50)


def canvas():
    im = Image.new('RGB', (86, 86), (0, 0, 0))
    return im, ImageDraw.Draw(im)


def save(im, path):
    im.resize((860, 860), Image.NEAREST).save(path, 'JPEG', quality=85)


def truck(p):
    im, d = canvas()
    d.rectangle([10, 34, 52, 58], outline=G, width=2)
    d.rectangle([52, 42, 72, 58], outline=G, width=2)
    d.rectangle([58, 45, 68, 51], fill=DG)
    for x in (22, 62):
        d.ellipse([x - 6, 54, x + 6, 66], outline=G, width=2)
    d.line([6, 70, 80, 70], fill=DG)
    save(im, p)


def parts(p):
    im, d = canvas()
    d.rectangle([8, 14, 40, 34], outline=G, width=2)      # box
    d.rectangle([52, 18, 72, 34], outline=G, width=2)     # cab
    for x, y in ((16, 56), (40, 62), (64, 56)):
        d.ellipse([x - 6, y - 6, x + 6, y + 6], outline=G, width=2)
    for k in range(0, 86, 6):
        d.point((k, 46), fill=DG)
    save(im, p)


def links(p):
    im, d = canvas()
    N = [(43, 14), (18, 32), (68, 32), (26, 64), (60, 64), (43, 42)]
    for a in range(5):
        d.line([N[a], N[5]], fill=DG, width=1)
    for a, b in ((0, 1), (0, 2), (1, 3), (2, 4), (3, 4)):
        d.line([N[a], N[b]], fill=G, width=1)
    for x, y in N:
        d.rectangle([x - 3, y - 3, x + 3, y + 3], fill=G)
    save(im, p)


def architect(p):
    im, d = canvas()
    d.line([43, 10, 22, 70], fill=G, width=2); d.line([43, 10, 64, 70], fill=G, width=2)   # compass legs
    d.ellipse([39, 6, 47, 14], fill=G)
    d.arc([18, 40, 68, 90], 200, 340, fill=DG, width=2)
    for i in range(6):
        d.line([8 + i * 4, 78, 8 + i * 4, 82], fill=DG)
    save(im, p)


def serve(p):
    im, d = canvas()
    d.ellipse([28, 20, 58, 50], outline=G, width=2)
    d.ellipse([39, 31, 47, 39], fill=G)
    for i in range(8):
        a = i * math.pi / 4
        x, y = 43 + 34 * math.cos(a), 35 + 34 * math.sin(a)
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=DG)
        d.line([43 + 16 * math.cos(a), 35 + 16 * math.sin(a), x, y], fill=DG)
    save(im, p)


if __name__ == '__main__':
    out = sys.argv[1]
    for name, fn in [('truck', truck), ('parts', parts), ('links', links), ('architect', architect), ('serve', serve)]:
        fn(out + '/gs_' + name + '.jpg')
