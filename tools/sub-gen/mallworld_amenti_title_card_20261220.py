"""MALLWORLD: Amenti · title card / YouTube thumbnail (2026-12-20).
Same layout as A New Door's approved Shlop thumbnail (title on the dark left, art on the right), in the Mall World
bump colours (neon pink ink, magenta + cyan glow). Art: Vic's AMENTI MALLWORLD gate still (still 23, the guide in front).
Dec 20, 7:10 AM: header with the project's neon angel and the Choose Your Destiny glow logo (mallworld_brand_20261220.py).
Usage: python3 mallworld_amenti_title_card_20261220.py <still.png> <out.jpg>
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


def main(still, out):
    cv = Image.new('RGB', (W, H), (6, 6, 13))
    art = Image.open(still).convert('RGB')
    s = H / art.height; art = art.resize((round(art.width * s), H), Image.LANCZOS)
    art = ImageEnhance.Brightness(art).enhance(0.92)
    x0 = 1330 - art.width // 2                      # gate centre at x = 1330
    a = np.zeros((H, art.width), np.float32)
    xs = np.arange(art.width) + x0
    a[:] = np.clip((xs - 430) / (1060 - 430), 0, 1) ** 1.4   # dark on the left, full art from x = 1060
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
    lines = [(shlop('MALLWORLD', 150, 880), 0), (shlop('AMENTI', 140, 880), 30),
             (shlop('SLEEP SUBLIMINAL', 64, 620), 66), (shlop('EIGHT HOURS', 64, 620), 20)]
    hh = sum(L.height + g for L, g in lines); y = top + max(0, (bottom - top - hh) // 2)
    for i, (L, g) in enumerate(lines):
        y += g; x = 78
        big = i < 2
        g2, p2 = M.glow(L, M.GLOW2, 0.35 if big else 0.25, 34 if big else 22); cv.alpha_composite(g2, (x - p2, y - p2))
        g1, p1 = M.glow(L, M.GLOW, 0.9, 12 if big else 8); cv.alpha_composite(g1, (x - p1, y - p1)); cv.alpha_composite(g1, (x - p1, y - p1))
        cv.alpha_composite(CB.tint(L, M.INK), (x, y)); y += L.height
    cv.convert('RGB').save(out, quality=92)
    print(out, os.path.getsize(out))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
