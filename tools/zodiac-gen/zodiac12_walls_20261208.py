"""The Zodiac · all 12 signs, pixel-print wallpapers (2026-12-08). Same print system as the Libra/Sagittarius walls:
a 64-px art tile of sign glyph, ruler glyph, element mark, sign number and degree, stars and a horizon dot line,
scaled up with nearest-neighbour so it stays crisp.
Phone 1170x2532 (art 390x844 x3), desktop 2560x1440 (art 640x360 x4).
Out: shopify/wallpapers/zodiac-20261208/cyd-wp-zodiac-<sign>[-light]-phone.png / -desktop.png (dark and bright versions)
"""
import os
from PIL import Image, ImageDraw, ImageFont

R = '/home/claude/chooseyourdestiny-'
OUT = R + '/shopify/wallpapers/zodiac-20261208'; os.makedirs(OUT, exist_ok=True)
SYM = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
SYM_S = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 11)
PIX = ImageFont.truetype('/mnt/skills/examples/canvas-design/canvas-fonts/Silkscreen-Regular.ttf', 8)

# name, glyph, element, ruler glyph, ruler name, roman, start degree, bg, accent A, accent B, light, dim
SIGNS = [
 ('aries', '♈', 'Fire', '♂', 'Mars', 'I', '0°', '#140808', '#ff5a3c', '#ffb347', '#ffe9d6', '#3d1a14'),
 ('taurus', '♉', 'Earth', '♀', 'Venus', 'II', '30°', '#0b120a', '#7fcf6a', '#e7a9c0', '#eef6e4', '#22331d'),
 ('gemini', '♊', 'Air', '☿', 'Mercury', 'III', '60°', '#0d0f16', '#ffd84a', '#8fd3ff', '#f4f7ff', '#262c40'),
 ('cancer', '♋', 'Water', '☽', 'Moon', 'IV', '90°', '#070d16', '#c9d6ff', '#6fe3d2', '#f2f5ff', '#1b2a40'),
 ('leo', '♌', 'Fire', '☉', 'Sun', 'V', '120°', '#130c04', '#ffb81c', '#ff6a3d', '#fff2d2', '#3a2810'),
 ('virgo', '♍', 'Earth', '☿', 'Mercury', 'VI', '150°', '#0e100a', '#c8b273', '#8cc084', '#f3efe2', '#2c2e1e'),
 ('libra', '♎', 'Air', '♀', 'Venus', 'VII', '180°', '#0f0b14', '#ff9ec7', '#6fe3d2', '#e9e4f5', '#3a2b45'),
 ('scorpio', '♏', 'Water', '♂', 'Mars', 'VIII', '210°', '#0c050c', '#d0213f', '#8a5cff', '#f1e6f2', '#331430'),
 ('sagittarius', '♐', 'Fire', '♃', 'Jupiter', 'IX', '240°', '#0e0a24', '#8c6cff', '#ffb347', '#efe9ff', '#2a2250'),
 ('capricorn', '♑', 'Earth', '♄', 'Saturn', 'X', '270°', '#060a0a', '#9fd8c8', '#c94040', '#eef2ee', '#1c2a28'),
 ('aquarius', '♒', 'Air', '♄', 'Saturn', 'XI', '300°', '#050b18', '#3fb4ff', '#c9a0ff', '#eaf4ff', '#16294a'),
 ('pisces', '♓', 'Water', '♃', 'Jupiter', 'XII', '330°', '#060f14', '#56d8c8', '#9a8cff', '#e6fbf8', '#163438'),
]
EL = {  # element marks as tiny pixel sprites (alchemical triangles)
 'Fire': ["....X....", "...X.X...", "..X...X..", ".X.....X.", "XXXXXXXXX"],
 'Water': ["XXXXXXXXX", ".X.....X.", "..X...X..", "...X.X...", "....X...."],
 'Air': ["....X....", "...X.X...", "..XXXXX..", ".X.....X.", "XXXXXXXXX"],
 'Earth': ["XXXXXXXXX", ".X.....X.", "..XXXXX..", "...X.X...", "....X...."],
}
STAR = [".X.", "XXX", ".X."]
TILE = 64

def glyph(d, ch, x, y, font, col):
    d.text((x, y), ch, font=font, fill=col)  # drawn on a 1-bit-ish canvas; nearest scaling keeps it pixel

def sprite(d, rows, x, y, col):
    for r, row in enumerate(rows):
        for c, k in enumerate(row):
            if k != '.': d.point((x + c, y + r), fill=col)

def art(W, H, s):
    name, g, el, rg, rn, rom, deg, BG, A, B, LT, DIM = s
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im); d.fontmode = '1'
    nums = [rom, deg, rn.upper(), el.upper(), name.upper()]
    for ty in range(-1, H // TILE + 2):
        for tx in range(-1, W // TILE + 2):
            ox, oy = tx * TILE + 6, ty * TILE + (TILE // 2 if tx % 2 else 0)
            seed = ((tx * 7 + ty * 13) % 5 + 5) % 5
            for i in range(0, TILE, 2): d.point((ox + i, oy + TILE - 1), fill=DIM)
            glyph(d, g, ox + 4, oy + 2, SYM, A)
            glyph(d, rg, ox + 38, oy + 30, SYM_S, B)
            sprite(d, EL[el], ox + 30, oy + 8, LT)
            if seed % 2 == 0: sprite(d, STAR, ox + 54, oy + 4, LT)
            if seed % 3 == 0: sprite(d, STAR, ox + 14, oy + 50, B)
            d.point((ox + 24, oy + 42), fill=LT); d.point((ox + 58, oy + 52), fill=LT)
            d.text((ox + 4, oy + 36), nums[(seed + tx + ty + 50) % len(nums)][:7], font=PIX, fill=A if seed % 2 else B)
    return im

def plaque(im, s, scale):
    """A small name plate near the bottom so each wallpaper says its sign."""
    name, g, el, rg, rn, rom, deg, BG, A, B, LT, DIM = s
    W, H = im.size; d = ImageDraw.Draw(im); d.fontmode = '1'
    label = f"{name.upper()}  {rom}  {el.upper()}"
    tw = d.textlength(label, font=PIX)
    bw, bh = int(tw + 24), 20
    x0 = (W - bw) // 2; y0 = H - int(H * 0.11)
    d.rectangle([x0, y0, x0 + bw, y0 + bh], fill=BG, outline=A)
    d.text((x0 + 12, y0 + 6), label, font=PIX, fill=LT)
    return im

def hx(c): return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
def mix(a, b, t): return '#%02x%02x%02x' % tuple(round(x + (y - x) * t) for x, y in zip(hx(a), hx(b)))
def bright(s):
    """Bright version: pale tint of the sign colour as ground, deepened accents, near-black ink."""
    name, g, el, rg, rn, rom, deg, BG, A, B, LT, DIM = s
    return (name, g, el, rg, rn, rom, deg, mix(A, '#ffffff', .86), mix(A, '#000000', .38), mix(B, '#000000', .42),
            mix(BG, '#000000', .2) if False else '#1d1626', mix(A, '#ffffff', .62))

import sys
VARIANTS = [('', lambda s: s), ('-light', bright)]
for suf, fx in VARIANTS:
    for s0 in SIGNS:
        s = fx(s0)
        ph = plaque(art(390, 844, s), s, 3).resize((1170, 2532), Image.NEAREST)
        dk = plaque(art(640, 360, s), s, 4).resize((2560, 1440), Image.NEAREST)
        ph.save(f'{OUT}/cyd-wp-zodiac-{s[0]}{suf}-phone.png', optimize=True)
        dk.save(f'{OUT}/cyd-wp-zodiac-{s[0]}{suf}-desktop.png', optimize=True)
        print('ok', s[0], suf)
