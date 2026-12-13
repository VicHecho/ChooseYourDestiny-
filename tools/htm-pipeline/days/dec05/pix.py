# Day 5 (December) glitch stills: pixel art on an 86x86 grid, scaled x10 to 860x860 (same look as the Day 19 stills: green on black)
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


def node(p):
    im, d = canvas()
    d.ellipse([6, 34, 30, 50], outline=G, width=2)
    d.ellipse([14, 38, 22, 46], fill=G)
    for x in range(32, 54, 4):
        d.point((x, 42), fill=G)
    d.polygon([(66, 26), (82, 42), (66, 58), (50, 42)], outline=G)
    d.polygon([(66, 34), (74, 42), (66, 50), (58, 42)], fill=G)
    save(im, p)


def relay(p):
    im, d = canvas()
    d.polygon([(43, 33), (53, 43), (43, 53), (33, 43)], fill=G)
    for k in range(6):
        a = math.radians(k * 60 + 30)
        x, y = 43 + 32 * math.cos(a), 43 + 32 * math.sin(a)
        d.line([43, 43, x, y], fill=(18, 110, 50))
        d.ellipse([x - 5, y - 5, x + 5, y + 5], outline=G)
    save(im, p)


def binary(p):
    im, d = canvas()
    d.arc([12, 12, 74, 74], 180, 360, fill=G, width=2)
    d.arc([12, 12, 74, 74], 0, 180, fill=(18, 110, 50), width=2)
    d.line([8, 43, 78, 43], fill=G, width=1)
    d.polygon([(70, 24), (76, 30), (70, 36)], fill=G)
    d.polygon([(16, 50), (10, 56), (16, 62)], fill=G)
    save(im, p)


def infinity(p):
    im, d = canvas()
    pts = [(43 + 34 * math.sin(u) / (1 + math.cos(u) ** 2), 43 + 34 * math.sin(u) * math.cos(u) / (1 + math.cos(u) ** 2)) for u in [i * 2 * math.pi / 120 for i in range(121)]]
    d.line(pts, fill=G, width=2)
    d.ellipse([38, 38, 48, 48], outline=G)
    save(im, p)


def handshake(p):
    im, d = canvas()
    d.ellipse([52, 10, 78, 36], fill=G)
    for a in range(0, 360, 45):
        r = math.radians(a)
        d.point((65 + 18 * math.cos(r), 23 + 18 * math.sin(r)), fill=G)
    d.line([8, 80, 20, 60, 42, 46], fill=G, width=3)
    d.ellipse([40, 40, 50, 50], outline=G, width=2)
    save(im, p)


if __name__ == '__main__':
    out = sys.argv[1]
    for name, fn in [('node', node), ('relay', relay), ('binary', binary), ('infinity', infinity), ('handshake', handshake)]:
        fn(out + '/gs_' + name + '.jpg')
