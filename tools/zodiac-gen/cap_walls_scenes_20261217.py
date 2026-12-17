# Capricorn scene wallpapers (Dec 17): "Summit" (the sea-goat on the mountain) and "Lead" (Saturn's metal),
# composed from the Capricorn engine's own sprites and palette, drawn at low res and scaled up without smoothing.
# Usage: python3 cap_walls_scenes_20261217.py <engine.html> <fontdir> <outdir>
import sys, re, json, random
from PIL import Image, ImageDraw, ImageFont
ENG, FONTS, OUT = sys.argv[1:4]
h = open(ENG, encoding='utf-8').read()
blk = h[h.index('const S={') + 8:]; blk = blk[:blk.index('};') + 1]
S = json.loads(re.sub(r'(\n)(\w+):', r'\1"\2":', blk))
C = {'X': '#A9B4C6', 'D': '#1A2630', 'G': '#EDE3CC', 'E': '#E0485C', 'L': '#F2F6F8', 'R': '#E0485C', 'P': '#25B5C2', 'N': '#5FBF77'}
BG, STRIPE = '#05090B', '#0C151B'
def hexa(c, a):
    c = c.lstrip('#'); r, g, b = (int(c[i:i+2], 16) for i in (0, 2, 4)); br, bg_, bb = 5, 9, 11
    return (round(br + (r - br) * a), round(bg_ + (g - bg_) * a), round(bb + (b - bb) * a))
def spr(im, n, x, y, k=1, a=1.0, flip=False):
    d = ImageDraw.Draw(im); g = S[n]
    for r, row in enumerate(g):
        for c, ch in enumerate(row):
            col = C.get(ch)
            if col:
                cc = len(row) - 1 - c if flip else c
                d.rectangle([x + cc * k, y + r * k, x + cc * k + k - 1, y + r * k + k - 1], fill=hexa(col, a))
TILE = 64
CELLS = [('glyph', 4, 6), ('goat', 36, 4), ('horsetail', 22, 30), ('mountain', 44, 42), ('wave', 4, 50), ('sat', 28, 52), ('cube', 53, 1), ('star', 18, 20), ('star', 58, 58)]
def printbg(im, a=0.3, off=0):
    W, H = im.size; d = ImageDraw.Draw(im)
    for ty in range(-1, H // TILE + 2):
        for tx in range(-1, W // TILE + 2):
            ox, oy = tx * TILE + off, ty * TILE - off
            for i in range(0, TILE, 2): d.rectangle([ox + i, oy + TILE - 1 - i, ox + i + 1, oy + TILE - 1 - i], fill=hexa(STRIPE, 1))
            for n, x, y in CELLS: spr(im, n, ox + x, oy + y, 1, a)
def stars(im, n, ymax, seed=7):
    rnd = random.Random(seed); d = ImageDraw.Draw(im); W = im.size[0]
    for i in range(n):
        x, y = rnd.randrange(W), rnd.randrange(ymax)
        if i % 9 == 0: spr(im, 'star', x - 1, y - 1)
        else: d.point((x, y), fill=hexa('#F2F6F8' if i % 3 else '#A9B4C6', 0.9 if i % 2 else 0.55))
F = lambda s: ImageFont.truetype(f'{FONTS}/PressStart2P-Regular.ttf', s)
def text(im, s, cx, y, size, col, a=1.0):
    d = ImageDraw.Draw(im); w = d.textlength(s, font=F(size)); d.text((round(cx - w / 2), y), s, font=F(size), fill=hexa(col, a))
def summit(W, H, sc, name):
    im = Image.new('RGB', (W, H), BG)
    horizon = int(H * (0.80 if H > W else 0.78))
    stars(im, int(W * H / 260), horizon - 6)
    k = max(4, W // 16 if H > W else H // 24)          # mountain scale
    mw, mh = 11 * k, 6 * k; mx = (W - mw) // 2; my = horizon - mh + k // 2
    spr(im, 'mountain', mx, my, k)
    gk = max(2, k // 2)                               # goat on the summit, looking out
    spr(im, 'goat', mx + 5 * k + k // 2 - 3 * gk - gk // 2, my - 8 * gk, gk)
    spr(im, 'sat', int(W * 0.08), int(H * (0.08 if H > W else 0.10)), max(2, k // 3))
    spr(im, 'glyph', W - int(W * 0.08) - 12 * max(2, k // 3), int(H * (0.08 if H > W else 0.10)), max(2, k // 3), 0.9)
    d = ImageDraw.Draw(im); d.rectangle([0, horizon, W, H], fill=hexa('#0A1A20', 1))
    wk = max(1, k // 4)
    for row, a in ((0, 1.0), (1, 0.45), (2, 0.25)):
        y = horizon - 2 * wk + row * 7 * wk
        for i in range(-1, W // (12 * wk) + 2): spr(im, 'wave', i * 12 * wk + row * 5 * wk, y, wk, a)
    tsz = 8 if W < 200 else 8 * max(1, W // 320)
    text(im, 'CAPRICORN', W // 2, horizon + int((H - horizon) * 0.42), tsz, '#EDE3CC')
    im.resize((W * sc, H * sc), Image.NEAREST).save(f'{OUT}/capricorn-summit-{name}-20261217.png')
def lead(W, H, sc, name):
    im = Image.new('RGB', (W, H), BG); printbg(im, 0.22)
    k = 3
    tw, th = 22 * k, 25 * k; x0 = (W - tw) // 2; y0 = int(H * (0.34 if H > W else 0.09))
    d = ImageDraw.Draw(im)
    d.rectangle([x0 - k, y0 - k, x0 + tw + k - 1, y0 + th + k - 1], fill='#1A2630'); d.rectangle([x0, y0, x0 + tw - 1, y0 + th - 1], fill=BG)
    for r in ([x0, y0, x0 + tw - 1, y0 + k - 1], [x0, y0 + th - k, x0 + tw - 1, y0 + th - 1], [x0, y0, x0 + k - 1, y0 + th - 1], [x0 + tw - k, y0, x0 + tw - 1, y0 + th - 1]):
        d.rectangle(r, fill='#A9B4C6')
    d.text((x0 + 2 * k, y0 + 2 * k), '82', font=F(2 * k if k % 4 == 0 else 8 * max(1, k // 4)), fill='#E0485C')
    text(im, 'Pb', W // 2, y0 + int(th * 0.26), 8 * max(1, round(k * 6 / 8)), '#F2F6F8')
    small = 8 * max(1, round(k * 1.3 / 8))
    text(im, 'LEAD', W // 2, y0 + int(th * 0.66), small, '#EDE3CC'); text(im, '207.2', W // 2, y0 + int(th * 0.80), small, '#EDE3CC')
    sk = max(2, round(k * 0.9)); spr(im, 'sat', W // 2 - 5 * sk, y0 + th + 3 * k, sk)
    rnd = random.Random(3)
    for i in range(10):                                # slow heavy drops
        x = x0 - 6 * k + rnd.randrange(tw + 12 * k); y = y0 - 4 * k + rnd.randrange(th + 10 * k)
        if x0 - k <= x <= x0 + tw + k and y0 - k <= y <= y0 + th + k: continue
        d.rectangle([x, y, x + k - 1, y + k - 1], fill='#A9B4C6' if i % 2 else '#25B5C2')
    im.resize((W * sc, H * sc), Image.NEAREST).save(f'{OUT}/capricorn-lead-{name}-20261217.png')
for fn in (summit, lead):
    fn(120, 260, 9, 'phone')        # 1080 x 2340
    fn(256, 144, 10, 'desktop')     # 2560 x 1440
print('ok')
