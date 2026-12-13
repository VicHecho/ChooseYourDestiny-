# Glitch stills for Dec Days 14-20: pixel art on an 86x86 grid, scaled x10 to 860x860, green on black (same look as Days 12-13)
import math
from PIL import Image, ImageDraw
G = (34, 197, 94)
DG = (18, 110, 50)


def canvas():
    im = Image.new('RGB', (86, 86), (0, 0, 0))
    return im, ImageDraw.Draw(im)


def save(im, path):
    im.resize((860, 860), Image.NEAREST).save(path, 'JPEG', quality=85)


def _cloud(d, cx, cy, s=1.0, c=G):
    C = ((-10, 2, 8), (0, -4, 10), (11, 1, 8), (4, 5, 7), (-4, 5, 7))
    for (x, y, r) in C:
        d.ellipse([cx + x * s - r * s, cy + y * s - r * s, cx + x * s + r * s, cy + y * s + r * s], fill=c)
    for (x, y, r) in C:
        r2 = r * s - 2
        d.ellipse([cx + x * s - r2, cy + y * s - r2, cx + x * s + r2, cy + y * s + r2], fill=(0, 0, 0))


def _fig(d, x, y, c=G):
    d.ellipse([x - 4, y - 12, x + 4, y - 4], outline=c, width=1)
    d.polygon([(x - 8, y + 10), (x, y - 2), (x + 8, y + 10)], outline=c)


def _star(d, x, y, r, c=G):
    d.line([x - r, y, x + r, y], fill=c); d.line([x, y - r, x, y + r], fill=c)
    d.line([x - r // 2, y - r // 2, x + r // 2, y + r // 2], fill=c); d.line([x - r // 2, y + r // 2, x + r // 2, y - r // 2], fill=c)


def _hand(d, x, y, c=G):
    d.rounded_rectangle([x - 14, y - 6, x + 14, y + 18], radius=5, outline=c, width=2)
    for i, (fx, h) in enumerate(((-11, 12), (-4, 18), (3, 19), (10, 15))):
        d.rounded_rectangle([x + fx - 3, y - 6 - h, x + fx + 3, y - 4], radius=3, outline=c, width=1)
    d.line([x + 14, y + 6, x + 22, y - 4], fill=c, width=2)


def watch(p):
    im, d = canvas(); _cloud(d, 30, 26)
    for i in range(6):
        x = 16 + i * 6; d.line([x, 42 + (i % 2) * 6, x - 2, 48 + (i % 2) * 6], fill=DG, width=1)
    d.line([52, 66, 60, 60], fill=G, width=2); d.line([60, 60, 68, 66], fill=G, width=2)
    for k in range(4): d.point((44 - k * 4, 66), fill=DG)
    save(im, p)


def why(p):
    im, d = canvas()
    d.arc([26, 12, 60, 46], 180, 400, fill=G, width=4)
    d.line([52, 40, 43, 50, 43, 58], fill=G, width=4)
    d.rectangle([40, 66, 46, 72], fill=G)
    save(im, p)


def stream(p):
    im, d = canvas()
    d.ellipse([46, 24, 78, 56], outline=G, width=2)
    for k in range(0, 40, 6): d.line([6 + k, 40, 9 + k, 40], fill=DG, width=2)
    d.polygon([(40, 34), (48, 40), (40, 46)], fill=G)
    d.ellipse([58, 36, 66, 44], fill=G)
    save(im, p)


def beacon(p):
    im, d = canvas(); _hand(d, 43, 50)
    for i in range(9):
        a = math.pi + i * math.pi / 8
        d.line([43 + 26 * math.cos(a), 34 + 26 * math.sin(a), 43 + 38 * math.cos(a), 34 + 38 * math.sin(a)], fill=DG, width=1)
    save(im, p)


def free(p):
    im, d = canvas()
    d.arc([14, 20, 50, 56], 180, 360, fill=G, width=2)
    for x in range(16, 50, 6): d.line([x, 38, x, 66], fill=DG)
    d.line([14, 66, 50, 66], fill=G, width=2)
    d.line([30, 30, 30, 66], fill=(0, 0, 0), width=3)
    d.line([58, 30, 66, 24], fill=G, width=2); d.line([66, 24, 74, 30], fill=G, width=2)
    save(im, p)


def finger(p):
    im, d = canvas(); _hand(d, 40, 52)
    for r in (6, 10): d.ellipse([29 - r, 33 - r, 29 + r, 33 + r], outline=G, width=1)
    d.line([29, 18, 29, 24], fill=G); d.line([29, 42, 29, 48], fill=G)
    save(im, p)


def reticle(p):
    im, d = canvas()
    for r in (30, 20, 10): d.rectangle([43 - r, 43 - r, 43 + r, 43 + r], outline=G if r == 10 else DG, width=1)
    d.line([43, 4, 43, 16], fill=G, width=2); d.line([43, 70, 43, 82], fill=G, width=2)
    d.line([4, 43, 16, 43], fill=G, width=2); d.line([70, 43, 82, 43], fill=G, width=2)
    d.rectangle([41, 41, 45, 45], fill=G)
    save(im, p)


def flower(p):
    im, d = canvas()
    for i in range(8):
        a = i * math.pi / 4; x, y = 43 + 14 * math.cos(a), 32 + 14 * math.sin(a)
        d.ellipse([x - 6, y - 6, x + 6, y + 6], outline=G, width=1)
    d.ellipse([38, 27, 48, 37], fill=G)
    d.line([43, 46, 43, 76], fill=DG, width=2); d.ellipse([44, 58, 56, 64], outline=DG)
    save(im, p)


def heart(p):
    im, d = canvas()
    d.ellipse([18, 20, 44, 46], outline=G, width=3); d.ellipse([42, 20, 68, 46], outline=G, width=3)
    d.polygon([(19, 38), (43, 70), (67, 38)], outline=G)
    d.line([19, 38, 43, 70], fill=G, width=3); d.line([67, 38, 43, 70], fill=G, width=3)
    save(im, p)


def steps(p):
    im, d = canvas()
    for i, (x, y) in enumerate(((22, 72), (40, 58), (30, 42), (48, 28), (38, 12))):
        d.ellipse([x - 4, y - 7, x + 4, y + 7], outline=G if i % 2 else DG, width=2)
    save(im, p)


def sun(p):
    im, d = canvas(); d.ellipse([28, 28, 58, 58], outline=G, width=3)
    for i in range(12):
        a = i * math.pi / 6; d.line([43 + 20 * math.cos(a), 43 + 20 * math.sin(a), 43 + 30 * math.cos(a), 43 + 30 * math.sin(a)], fill=DG, width=2)
    save(im, p)


def wind(p):
    im, d = canvas()
    for k, y in enumerate((26, 42, 58)):
        pts = [(10 + i * 4, y + 4 * math.sin(i / 2 + k)) for i in range(17)]
        d.line(pts, fill=G if k == 1 else DG, width=2)
    save(im, p)


def drop(p):
    im, d = canvas()
    d.polygon([(43, 10), (60, 48), (26, 48)], fill=G); d.ellipse([26, 36, 60, 70], fill=G)
    d.polygon([(43, 14), (57, 48), (29, 48)], fill=(0, 0, 0)); d.ellipse([28, 38, 58, 68], fill=(0, 0, 0))
    for x in range(14, 74, 6): d.point((x, 78), fill=DG)
    save(im, p)


def mountain(p):
    im, d = canvas()
    d.line([6, 70, 32, 26, 46, 46, 58, 32, 80, 70], fill=G, width=2)
    d.line([4, 72, 82, 72], fill=DG, width=2)
    d.line([28, 32, 32, 26, 36, 32], fill=DG)
    save(im, p)


def waves(p):
    im, d = canvas()
    for r in (8, 18, 28, 38): d.ellipse([43 - r, 43 - r, 43 + r, 43 + r], outline=G if r in (8, 28) else DG, width=1)
    d.ellipse([40, 40, 46, 46], fill=G)
    save(im, p)


def sunmoon(p):
    im, d = canvas()
    d.ellipse([10, 18, 34, 42], outline=G, width=2)
    for i in range(8):
        a = i * math.pi / 4; d.line([22 + 15 * math.cos(a), 30 + 15 * math.sin(a), 22 + 20 * math.cos(a), 30 + 20 * math.sin(a)], fill=DG)
    d.ellipse([50, 16, 76, 42], outline=G, width=2); d.ellipse([58, 12, 82, 38], fill=(0, 0, 0))
    for x, y in ((20, 64), (34, 58), (48, 68), (62, 60), (74, 70)): _star(d, x, y, 2, DG)
    save(im, p)


def upload(p):
    im, d = canvas()
    d.ellipse([52, 8, 76, 32], outline=G, width=2); d.ellipse([60, 4, 82, 28], fill=(0, 0, 0))
    d.line([20, 74, 56, 36], fill=G, width=2); d.polygon([(52, 34), (60, 32), (58, 40)], fill=G)
    d.rectangle([8, 78, 50, 82], outline=DG); d.rectangle([9, 79, 34, 81], fill=G)
    save(im, p)


def eye(p):
    im, d = canvas()
    d.arc([8, 22, 78, 70], 200, 340, fill=G, width=3); d.arc([8, 16, 78, 64], 20, 160, fill=G, width=3)
    d.ellipse([33, 33, 53, 53], outline=G, width=2); d.ellipse([39, 39, 47, 47], fill=G)
    save(im, p)


def path(p):
    im, d = canvas()
    pts = [(43, 82), (30, 70), (52, 58), (34, 46), (48, 34), (43, 22)]
    d.line(pts, fill=G, width=3)
    _star(d, 43, 12, 6, G)
    save(im, p)


def star(p):
    im, d = canvas(); _star(d, 43, 40, 22, G)
    for x, y in ((14, 14), (72, 20), (16, 70), (70, 72)): _star(d, x, y, 3, DG)
    save(im, p)


def house(p):
    im, d = canvas()
    d.rectangle([16, 30, 46, 74], outline=G, width=2)
    for r in range(3):
        for k in range(2): d.rectangle([21 + k * 12, 36 + r * 12, 27 + k * 12, 42 + r * 12], outline=DG)
    d.rectangle([54, 50, 76, 54], outline=G); d.line([57, 54, 57, 74], fill=G); d.line([73, 54, 73, 74], fill=G)
    d.line([6, 74, 82, 74], fill=DG)
    save(im, p)


def tree(p):
    im, d = canvas()
    d.ellipse([20, 10, 66, 54], outline=G, width=2); d.rectangle([40, 54, 46, 76], outline=G)
    for i, w in enumerate(('purpose', 'memory')):
        pass
    d.rectangle([4, 20, 16, 26], outline=DG); d.line([16, 23, 24, 28], fill=DG)
    d.rectangle([70, 30, 82, 36], outline=DG); d.line([70, 33, 62, 36], fill=DG)
    save(im, p)


def crowd(p):
    im, d = canvas()
    for x, y in ((20, 40), (43, 34), (66, 40), (30, 66), (56, 66)): _fig(d, x, y, G if (x, y) == (43, 34) else DG)
    save(im, p)


def wall(p):
    im, d = canvas()
    for r in range(6):
        for k in range(5): d.rectangle([4 + k * 16 + (r % 2) * 8, 10 + r * 11, 16 + k * 16 + (r % 2) * 8, 19 + r * 11], outline=DG)
    d.line([40, 10, 46, 30, 38, 44, 48, 60, 42, 76], fill=G, width=2)
    save(im, p)


def rays(p):
    im, d = canvas()
    for i in range(9):
        a = math.pi + i * math.pi / 8; d.line([43, 70, 43 + 40 * math.cos(a), 70 + 40 * math.sin(a)], fill=G if i % 2 else DG, width=1)
    d.ellipse([36, 63, 50, 77], fill=G)
    save(im, p)


def cloudrain(p):
    im, d = canvas(); _cloud(d, 43, 22, 1.1)
    for i in range(8):
        x = 18 + i * 7; y = 42 + (i * 13) % 30; d.line([x, y, x - 2, y + 5], fill=DG if i % 2 else G, width=2)
    save(im, p)


def leaves(p):
    im, d = canvas()
    d.arc([18, 6, 68, 52], 200, 340, fill=G, width=2); d.rectangle([40, 44, 46, 76], outline=G)
    for i, (x, y) in enumerate(((20, 52), (60, 48), (28, 66), (66, 64), (50, 74))):
        d.ellipse([x - 4, y - 2, x + 4, y + 2], outline=DG if i % 2 else G)
    save(im, p)


def gather(p):
    im, d = canvas(); d.ellipse([30, 30, 56, 56], outline=G, width=2)
    for i in range(8):
        a = i * math.pi / 4; x1, y1 = 43 + 38 * math.cos(a), 43 + 38 * math.sin(a); x2, y2 = 43 + 20 * math.cos(a), 43 + 20 * math.sin(a)
        d.line([x1, y1, x2, y2], fill=DG, width=1); d.rectangle([x2 - 1, y2 - 1, x2 + 1, y2 + 1], fill=G)
    save(im, p)


def chip(p):
    im, d = canvas(); d.rectangle([22, 22, 64, 64], outline=G, width=2); d.rectangle([34, 34, 52, 52], fill=DG)
    for k in (28, 38, 48, 58):
        d.line([k, 12, k, 22], fill=G); d.line([k, 64, k, 74], fill=G); d.line([12, k, 22, k], fill=G); d.line([64, k, 74, k], fill=G)
    save(im, p)


def hourglass(p):
    im, d = canvas()
    d.line([24, 10, 62, 10], fill=G, width=2); d.line([24, 76, 62, 76], fill=G, width=2)
    d.line([28, 12, 43, 43, 28, 74], fill=G, width=2); d.line([58, 12, 43, 43, 58, 74], fill=G, width=2)
    d.polygon([(34, 70), (43, 56), (52, 70)], fill=DG); d.line([43, 44, 43, 56], fill=G)
    save(im, p)


def beam(p):
    im, d = canvas(); _fig(d, 18, 66); _fig(d, 68, 26, G)
    for k in range(0, 40, 5): d.point((24 + k, 58 - k), fill=G)
    save(im, p)


def keyhole(p):
    im, d = canvas()
    d.arc([28, 10, 58, 40], 180, 360, fill=G, width=3); d.line([58, 25, 58, 30], fill=G, width=3)
    d.rectangle([22, 34, 64, 74], outline=G, width=2)
    d.ellipse([39, 44, 47, 52], fill=G); d.polygon([(41, 50), (45, 50), (47, 64), (39, 64)], fill=G)
    save(im, p)


def broadcast(p):
    im, d = canvas(); _fig(d, 43, 52)
    for r in (16, 26, 36): d.arc([43 - r, 40 - r, 43 + r, 40 + r], 200, 340, fill=DG if r != 26 else G, width=2)
    save(im, p)


def globe(p):
    im, d = canvas(); d.ellipse([12, 12, 74, 74], outline=G, width=2)
    d.ellipse([30, 12, 56, 74], outline=DG); d.line([12, 43, 74, 43], fill=DG); d.arc([12, 20, 74, 40], 0, 180, fill=DG); d.arc([12, 46, 74, 66], 180, 360, fill=DG)
    save(im, p)


ALL = {k: v for k, v in globals().items() if callable(v) and not k.startswith('_') and k not in ('canvas', 'save')}
