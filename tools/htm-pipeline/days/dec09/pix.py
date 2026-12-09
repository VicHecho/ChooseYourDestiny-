# Day 9 (December) glitch stills: pixel art on an 86x86 grid, scaled x10 to 860x860 (same look as the Day 19 stills: green on black)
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


def far(p):
    im, d = canvas()
    d.line([4, 70, 22, 60, 40, 66, 60, 56, 82, 64], fill=(18, 110, 50))
    cloudshape(d, 60, 22, 0.7, fill=(0, 0, 0))
    d.ellipse([46, 10, 76, 36], outline=G)
    head(d, 16, 74, 3)
    d.line([18, 70, 46, 30], fill=(18, 110, 50))
    save(im, p)


def near(p):
    im, d = canvas()
    cloudshape(d, 62, 16, 0.6, fill=(0, 0, 0))
    for k in range(5):
        x, y = 60 - k * 8, 26 + k * 9
        d.rectangle([x - 2, y - 2, x + 2, y + 2], fill=G if k < 4 else (18, 110, 50))
    d.ellipse([18, 58, 38, 78], outline=G, width=2)
    d.ellipse([26, 66, 30, 70], fill=G)
    save(im, p)


def impulse(p):
    im, d = canvas()
    for x in range(4, 82):
        y1 = 30 + 8 * math.sin(x / 5.0)
        y2 = 56 + 8 * math.sin(x / 5.0)
        y = y1 + (43 - y1) * (x / 82) if x < 41 else 43 + 8 * math.sin(x / 5.0) * (1 - (x - 41) / 60)
        d.point((x, int(y1 + (43 - y1) * min(1, x / 41))), fill=(18, 110, 50))
        d.point((x, int(y2 + (43 - y2) * min(1, x / 41))), fill=(18, 110, 50))
    d.line([41, 43, 82, 43], fill=G, width=2)
    d.ellipse([37, 39, 45, 47], fill=G)
    save(im, p)


def vector(p):
    im, d = canvas()
    for k in range(9):
        x, y = 12 + (k * 23) % 62, 12 + (k * 37) % 62
        d.point((x, y), fill=(18, 110, 50))
    head(d, 30, 50, 4)
    body(d, 30, 56, 7, 10)
    d.line([38, 46, 72, 20], fill=G, width=2)
    d.polygon([(72, 20), (62, 22), (68, 30)], fill=G)
    save(im, p)


def eyes(p):
    im, d = canvas()
    for i in range(6):
        a = i * math.pi / 3
        x, y = 43 + 30 * math.cos(a), 43 + 30 * math.sin(a)
        d.ellipse([x - 6, y - 3, x + 6, y + 3], outline=(18, 110, 50))
        d.point((int(x), int(y)), fill=G)
    d.ellipse([31, 37, 55, 49], outline=G, width=2)
    d.ellipse([39, 39, 47, 47], fill=G)
    save(im, p)


if __name__ == '__main__':
    out = sys.argv[1]
    for name, fn in [('far', far), ('near', near), ('impulse', impulse), ('vector', vector), ('eyes', eyes)]:
        fn(out + '/gs_' + name + '.jpg')
