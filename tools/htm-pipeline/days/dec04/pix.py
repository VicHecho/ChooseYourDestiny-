# Day 4 (December) glitch stills: pixel art on an 86x86 grid, scaled x10 to 860x860 (same look as the Day 19 stills: green on black)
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


def crystal(p):
    im, d = canvas()
    d.polygon([(43, 6), (60, 20), (60, 64), (43, 80), (26, 64), (26, 20)], outline=G)
    d.line([26, 20, 43, 32, 60, 20], fill=G)
    d.line([43, 32, 43, 80], fill=G)
    for x, y in [(12, 70), (74, 72), (70, 14)]:
        d.point((x, y), fill=G)
    save(im, p)


def datasphere(p):
    im, d = canvas()
    d.ellipse([8, 8, 78, 78], outline=G, width=2)
    for k in range(9):
        a = math.radians(k * 40)
        x, y = 43 + 24 * math.cos(a), 43 + 24 * math.sin(a)
        d.point((x, y), fill=G)
        d.point((x + 1, y), fill=G)
    d.polygon([(43, 34), (48, 39), (48, 50), (43, 55), (38, 50), (38, 39)], fill=G)
    save(im, p)


def steps(p):
    im, d = canvas()
    for i in range(5):
        x, y = 10 + i * 16, 74 - i * 14
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=G)
        if i < 4:
            d.line([x, y, x + 16, y - 14], fill=G)
            d.line([x, y, x + 12, y - 22], fill=(18, 110, 50))
            d.line([x, y, x + 18, y - 4], fill=(18, 110, 50))
    save(im, p)


def hands(p):
    im, d = canvas()
    d.ellipse([27, 14, 59, 46], outline=G, width=2)
    d.line([27, 30, 59, 30], fill=(18, 110, 50))
    d.ellipse([35, 14, 51, 46], outline=(18, 110, 50))
    d.arc([6, 30, 46, 80], 180, 300, fill=G, width=3)
    d.arc([40, 30, 80, 80], 240, 360, fill=G, width=3)
    save(im, p)


def ideal(p):
    im, d = canvas()
    d.ellipse([30, 30, 56, 56], outline=G, width=2)
    for k in range(6):
        a = math.radians(k * 60 - 90)
        x, y = 43 + 32 * math.cos(a), 43 + 32 * math.sin(a)
        head(d, x, y - 3, 3)
        body(d, x, y + 1, 4, 5)
    save(im, p)


if __name__ == '__main__':
    out = sys.argv[1]
    for name, fn in [('crystal', crystal), ('datasphere', datasphere), ('steps', steps), ('hands', hands), ('ideal', ideal)]:
        fn(out + '/gs_' + name + '.jpg')
