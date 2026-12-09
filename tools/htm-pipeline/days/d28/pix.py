# Day 28 glitch stills: pixel art on an 86x86 grid, scaled x10 to 860x860 (same look as the Day 19 stills: green on black)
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


def wake(p):
    im, d = canvas()
    d.polygon([(10, 43), (24, 37), (24, 49)], fill=G)
    for L in range(3):
        d.line([24, 43, 70 + L * 6, 43 - 14 - L * 8], fill=G, width=2 if L == 0 else 1)
        d.line([24, 43, 70 + L * 6, 43 + 14 + L * 8], fill=G, width=2 if L == 0 else 1)
    for y in (14, 72):
        d.line([4, y, 82, y], fill=G, width=1)
    save(im, p)


def nest(p):
    im, d = canvas()
    for k in range(6):
        s = 36 * (0.78 ** k)
        a = math.radians(k * 14)
        pts = []
        for j in range(4):
            q = a + j * math.pi / 2 + math.pi / 4
            pts.append((43 + s * math.cos(q), 43 + s * math.sin(q)))
        d.polygon(pts, outline=G)
    save(im, p)


def gaze(p):
    im, d = canvas()
    d.ellipse([20, 8, 66, 30], outline=G, width=2)
    d.ellipse([37, 13, 49, 25], fill=G)
    for k, x in enumerate((10, 28, 46, 64, 78)):
        d.line([43, 30, x, 66], fill=G, width=1)
        d.ellipse([x - 5, 64, x + 5, 74], outline=G, width=2)
    save(im, p)


def whole(p):
    im, d = canvas()
    d.ellipse([10, 10, 76, 76], outline=G, width=3)
    d.ellipse([28, 10, 58, 76], outline=G, width=1)
    d.line([10, 43, 76, 43], fill=G, width=1)
    head(d, 43, 34, 6)
    body(d, 43, 44, 11, 18)
    save(im, p)


def cocreate(p):
    im, d = canvas()
    d.ellipse([33, 2, 53, 22], fill=G)
    for y in range(24, 56, 6):
        d.rectangle([42, y, 44, y + 3], fill=G)
    head(d, 30, 56, 6)
    body(d, 30, 66, 11, 16)
    head(d, 60, 62, 4)
    body(d, 60, 70, 8, 10)
    d.line([40, 66, 52, 68], fill=G, width=1)
    save(im, p)


if __name__ == '__main__':
    out = sys.argv[1]
    for name, fn in [('wake', wake), ('nest', nest), ('gaze', gaze), ('whole', whole), ('cocreate', cocreate)]:
        fn(out + '/gs_' + name + '.jpg')
