# Day 2 (December) glitch stills: pixel art on an 86x86 grid, scaled x10 to 860x860 (same look as the Day 19 stills: green on black)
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


def finger(p):
    im, d = canvas()
    d.rounded_rectangle([22, 44, 64, 80], 8, outline=(18, 110, 50))
    for i, (x, h) in enumerate([(24, 14), (33, 24), (42, 28), (51, 24), (60, 18)]):
        c = G if i == 4 else (18, 110, 50)
        d.rounded_rectangle([x - 3, 44 - h, x + 3, 46], 3, outline=c, fill=G if i == 4 else None)
    d.ellipse([66, 6, 82, 22], outline=G, width=2)
    d.line([62, 26, 68, 20], fill=G, width=1)
    save(im, p)


def wave(p):
    im, d = canvas()
    noisy = [(4 + x, 26 + 8 * math.sin(x * 1.3) + 5 * math.sin(x * 2.9)) for x in range(0, 78, 2)]
    clean = [(4 + x, 60 + 10 * math.sin(x / 6)) for x in range(0, 78, 2)]
    d.line(noisy, fill=(18, 110, 50), width=1)
    d.line(clean, fill=G, width=2)
    d.polygon([(40, 40), (46, 44), (40, 48)], fill=G)
    save(im, p)


def compass(p):
    im, d = canvas()
    d.ellipse([14, 14, 72, 72], outline=G, width=2)
    d.polygon([(43, 18), (48, 43), (43, 40), (38, 43)], fill=G)
    d.polygon([(43, 68), (48, 43), (43, 46), (38, 43)], outline=G)
    for a in range(0, 360, 45):
        r = math.radians(a)
        d.point((43 + 33 * math.cos(r), 43 + 33 * math.sin(r)), fill=G)
    save(im, p)


def viewport(p):
    im, d = canvas()
    d.rectangle([4, 20, 40, 66], outline=(18, 110, 50))
    d.ellipse([10, 30, 34, 54], outline=(18, 110, 50))
    d.rectangle([46, 20, 82, 66], outline=G, width=2)
    d.ellipse([52, 30, 76, 54], outline=G, width=2)
    d.line([64, 30, 64, 54], fill=G)
    save(im, p)


def portrait(p):
    im, d = canvas()
    d.rectangle([18, 8, 68, 78], outline=G, width=3)
    d.rectangle([23, 13, 63, 73], outline=(18, 110, 50))
    head(d, 43, 32, 8)
    body(d, 43, 44, 14, 24)
    save(im, p)


if __name__ == '__main__':
    out = sys.argv[1]
    for name, fn in [('finger', finger), ('wave', wave), ('compass', compass), ('viewport', viewport), ('portrait', portrait)]:
        fn(out + '/gs_' + name + '.jpg')
