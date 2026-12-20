"""MALLWORLD: Amenti · title card / YouTube thumbnail (2026-12-20).
Same layout as A New Door's approved Shlop thumbnail (title on the dark left, art on the right), in the Mall World
bump colours (neon pink ink, magenta + cyan glow). Art: Vic's AMENTI MALLWORLD gate still (still 23, the guide in front).
Dec 20, 7:10 AM: header with the project's neon angel and the Choose Your Destiny glow logo (mallworld_brand_20261220.py).
Dec 20, 7:42 AM (Vic: "Go for all"): --flank adds his outline sword left and lily right of the title, as on every bump.
Usage: python3 mallworld_amenti_title_card_20261220.py <still.png> <out.jpg> [--flank]
"""
import os, sys
import numpy as np
from PIL import Image, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import mall_world_loop_20261220 as M
CB = M.CB
W, H = 1920, 1080


def shlop(text, cap_px, max_w):
    L = CB.line_img(text); L = L.crop((0, 0, L.width, L.getbbox()[3]))
    q = min(cap_px / CB.META['cap_height'], max_w / L.width)
    return L.resize((round(L.width * q), round(L.height * q)), Image.LANCZOS)


def main(still, out, flank=False):
    cv = Image.new('RGB', (W, H), (6, 6, 13))
    art = Image.open(still).convert('RGB')
    s = H / art.height; art = art.resize((round(art.width * s), H), Image.LANCZOS)
    art = ImageEnhance.Brightness(art).enhance(0.92)
    gx, r0, r1 = (1450, 660, 1230) if flank else (1330, 430, 1060)
    x0 = gx - art.width // 2                        # gate centre at x = 1330 (1450 with the flank)
    a = np.zeros((H, art.width), np.float32)
    xs = np.arange(art.width) + x0
    a[:] = np.clip((xs - r0) / (r1 - r0), 0, 1) ** 1.4   # dark on the left, full art from x = r1
    mask = Image.fromarray((a * 255).astype(np.uint8))
    cv.paste(art, (x0, 0), mask)
    cv = cv.convert('RGBA')
    # header (Vic, Dec 20): the project's neon angel and the Choose Your Destiny glow logo (sword + flower)
    brand = os.path.join(HERE, '..', '..', 'subliminals', 'mall-world-cancer-fullmoon-20261223', 'brand')
    an = Image.open(os.path.join(brand, 'mallworld-angel-neon-20261220.png')).convert('RGBA')
    an = an.resize((round(an.width * 250 / an.height), 250), Image.LANCZOS)
    lg = Image.open(os.path.join(brand, 'mallworld-cyd-glow-logo-20261220.png')).convert('RGBA')
    lg = lg.resize((330, round(lg.height * 330 / lg.width)), Image.LANCZOS)
    cv.alpha_composite(an, (28, 26)); cv.alpha_composite(lg, (28 + an.width - 20, 26 + (an.height - lg.height) // 2))
    top, bottom = 26 + an.height + 18, H - 40
    if flank:
        lines = [(shlop('MALLWORLD', 124, 540), 0), (shlop('AMENTI', 116, 540), 26),
                 (shlop('SLEEP SUBLIMINAL', 56, 500), 58), (shlop('EIGHT HOURS', 56, 500), 18)]
    else:
        lines = [(shlop('MALLWORLD', 150, 880), 0), (shlop('AMENTI', 140, 880), 30),
                 (shlop('SLEEP SUBLIMINAL', 64, 620), 66), (shlop('EIGHT HOURS', 64, 620), 20)]
    hh = sum(L.height + g for L, g in lines); y = top + max(0, (bottom - top - hh) // 2)
    xt = 78
    if flank:   # sword left and lily right of MALLWORLD / AMENTI, bottoms level, sword centre a little below the words
        big_h = lines[0][0].height + lines[1][1] + lines[1][0].height
        big_w = max(lines[0][0].width, lines[1][0].width)
        sh = int(big_h * 1.12)
        sw, fl = M._flank_art('sword.png', sh), M._flank_art('flower.png', int(sh * 0.88))
        sx = 40; xt = sx + sw.width + 46
        sy = int(y + big_h / 2 + 0.12 * sh - sh / 2)
        M._neon_paste(cv, sw, sx, sy, big=True)
        M._neon_paste(cv, fl, xt + big_w + 46, sy + sh - fl.height, big=True)
    for i, (L, g) in enumerate(lines):
        y += g; x = xt
        big = i < 2
        g2, p2 = M.glow(L, M.GLOW2, 0.35 if big else 0.25, 34 if big else 22); cv.alpha_composite(g2, (x - p2, y - p2))
        g1, p1 = M.glow(L, M.GLOW, 0.9, 12 if big else 8); cv.alpha_composite(g1, (x - p1, y - p1)); cv.alpha_composite(g1, (x - p1, y - p1))
        cv.alpha_composite(CB.tint(L, M.INK), (x, y)); y += L.height
    cv.convert('RGB').save(out, quality=92)
    print(out, os.path.getsize(out))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], flank='--flank' in sys.argv)
