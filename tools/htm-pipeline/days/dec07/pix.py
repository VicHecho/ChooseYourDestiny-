# Day 7 (December) glitch stills: pixel art on an 86x86 grid, scaled x10 to 860x860 (same look as the Day 19 stills: green on black)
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


def cloud(p):
    im, d = canvas()
    d.line([4, 70, 22, 60, 40, 66, 60, 56, 82, 64], fill=(18, 110, 50))
    cloudshape(d, 52, 30, 1.0, fill=(0, 0, 0))
    d.ellipse([30, 8, 74, 52], outline=(18, 110, 50))
    head(d, 18, 74, 3)
    save(im, p)


def upload(p):
    im, d = canvas()
    cloudshape(d, 43, 20, 1.1, fill=(0, 0, 0))
    for k in range(5):
        y = 76 - k * 10
        d.rectangle([41, y, 45, y + 4], fill=G if k < 4 else (18, 110, 50))
    d.polygon([(43, 32), (37, 40), (49, 40)], fill=G)
    save(im, p)


def leaf(p):
    im, d = canvas()
    d.polygon([(43, 10), (66, 34), (60, 62), (43, 76), (26, 62), (20, 34)], outline=G)
    d.line([43, 12, 43, 80], fill=G)
    for k in range(4):
        y = 26 + k * 12
        d.line([43, y + 6, 28 + k * 2, y], fill=(18, 110, 50))
        d.line([43, y + 6, 58 - k * 2, y], fill=(18, 110, 50))
    d.text((14, 80), '0 ERR', fill=G)
    save(im, p)


def image(p):
    im, d = canvas()
    d.ellipse([22, 6, 64, 48], outline=G, width=2)
    d.line([22, 27, 64, 27], fill=(18, 110, 50))
    d.ellipse([36, 6, 50, 48], outline=(18, 110, 50))
    head(d, 43, 60, 4)
    body(d, 43, 66, 7, 10)
    d.line([43, 52, 43, 48], fill=G)
    save(im, p)


def good(p):
    im, d = canvas()
    d.ellipse([10, 10, 76, 76], outline=(18, 110, 50))
    for i in range(6):
        a = i * math.pi / 3
        x, y = 43 + 24 * math.cos(a), 43 + 24 * math.sin(a)
        head(d, x, y - 4, 3)
        body(d, x, y, 5, 6)
    d.ellipse([39, 39, 47, 47], fill=G)
    save(im, p)


if __name__ == '__main__':
    out = sys.argv[1]
    for name, fn in [('cloud', cloud), ('upload', upload), ('leaf', leaf), ('image', image), ('good', good)]:
        fn(out + '/gs_' + name + '.jpg')
