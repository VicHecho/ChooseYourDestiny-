"""Daily Numerology covers from the Hack The Matrix icon pool, redrawn in Holo Chrome (Vic, Dec 30 2026).

Chrome pixel icon straight on the day's pastel background (no glass panel), colours change with the weekday.
The icon is the book day's own icon (tools/htm-pipeline/days/decDD/stills), picked to match the day's exercise.

Usage: python3 tools/holo-pool/holo_cover_20261230.py <repo> <YYYY-MM-DD> [outdir]
Writes three covers into outdir (default daily-numerology/<date>/):
  dn-dayNN-icon-cover-vertical-<date>.jpg   1080x1920  TikTok, Instagram Reels, YouTube Shorts, Facebook Reels
  dn-dayNN-icon-cover-wide-<date>.jpg       1920x1080  YouTube Full Day video, Facebook video post
  dn-dayNN-icon-cover-square-<date>.jpg     1080x1080  Facebook and Discord image posts
"""
import sys, os, re, json, glob, datetime, importlib.util
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONTS = '/mnt/skills/examples/canvas-design/canvas-fonts'
BOLDONSE = os.path.join(FONTS, 'Boldonse-Regular.ttf')
OUTFIT_B = os.path.join(FONTS, 'Outfit-Bold.ttf')
OUTFIT = os.path.join(FONTS, 'Outfit-Regular.ttf')

# Weekday palettes (Python weekday: Mon=0 ... Sun=6), same colours as the Dayplanner / Daily Numerology Holo Chrome
PAL = {
 6: ('#fff0b8 #ffd6f1 #ffe7c2 #fffbe8', '#ffd84a #ffb3d9 #ffcf8a', '#b77c00', 'SUN'),
 0: ('#eef3fb #dfe6f2 #f3eefe #ffffff', '#c9d6ea #e3d9ff #d6eef7', '#5d6b86', 'MOON'),
 1: ('#ffd3d3 #ffd6f1 #ffe4d6 #fff4ea', '#ff8a8a #ffb3d9 #ffc1a1', '#c8333b', 'MARS'),
 2: ('#ffe2c2 #fff0c4 #ffd6e6 #fff8ec', '#ffb066 #ffe08a #ffb3cf', '#c8620f', 'MERCURY'),
 3: ('#cfe6ff #d8d0ff #bff3ff #eef8ff', '#7fb8ff #b9a8ff #8ae8ff', '#2a68c8', 'JUPITER'),
 4: ('#ccffe6 #ffd6f1 #bff3ff #fff4d6', '#7dffc0 #ffb3e6 #9ff0ff', '#16935f', 'VENUS'),
 5: ('#d9d3ff #c9ccff #ead9ff #f5f2ff', '#9d8cff #b7a3ff #c9b8ff', '#4d40c0', 'SATURN')}
INK, INK2 = (36, 33, 63), (75, 72, 112)
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)


# ---------- icon ----------
def grid(path, thicken=True):
    im = np.asarray(Image.open(path).convert('RGB'), float)
    g = im[5::10, 5::10][:86, :86][..., 1]
    on, dim = (g > 150), (g > 70) & (g <= 150)
    if thicken:
        def t(m):
            p = np.pad(m, 1); return p[1:-1, 1:-1] | p[:-2, 1:-1] | p[1:-1, :-2] | p[:-2, :-2]
        on2 = t(on); return on2, t(dim) & ~on2
    return on, dim


def icon_rgba(path, cell, dow, thicken=True):
    """Chrome icon on a transparent layer, 86*cell square plus a margin for its shadow."""
    on, dim = grid(path, thicken)
    acc = hx(PAL[dow][2]); m = 24; S = 86 * cell + 2 * m
    def mk(mask):
        big = Image.fromarray((mask * 255).astype('uint8')).resize((86 * cell, 86 * cell), Image.NEAREST)
        out = Image.new('L', (S, S), 0); out.paste(big, (m, m)); return out
    mb, md = mk(on), mk(dim)
    full = Image.fromarray(np.maximum(np.asarray(mb), np.asarray(md)))
    layer = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    sh = Image.new('RGBA', (S, S), (60, 50, 110, 0)); sh.putalpha(full.filter(ImageFilter.GaussianBlur(max(4, cell // 2))).point(lambda v: v * .5))
    layer = Image.alpha_composite(layer, sh.transform((S, S), Image.AFFINE, (1, 0, 0, 0, 1, -max(4, cell // 2))))
    rim = Image.new('RGBA', (S, S), (60, 50, 110, 0)); rim.putalpha(full.filter(ImageFilter.MaxFilter(5)).point(lambda v: v * .8))
    layer = Image.alpha_composite(layer, rim)
    # chrome bands down the icon, a touch of the day's accent at the bottom; soft per-cell bevel
    W, L, M, D = hx('#ffffff'), hx('#b7bfdc'), hx('#6f789e'), hx('#4a5278')
    stops = [(0, W), (.40, L), (.47, M), (.52, W), (.78, L), (1, D * .7 + acc * .3)]
    t = np.linspace(0, 1, S); col = np.stack([np.interp(t, [s[0] for s in stops], [s[1][c] for s in stops]) for c in range(3)], 1)
    chrome = np.repeat(col[:, None, :], S, 1)
    yy, xx = np.mgrid[0:S, 0:S]; u = ((xx - m) % cell) / cell; v = ((yy - m) % cell) / cell
    chrome = chrome + (((u < .14) | (v < .14)) * 16)[..., None] - (((u > .86) | (v > .86)) * 14)[..., None]
    fill = Image.fromarray(chrome.clip(0, 255).astype('uint8')).convert('RGBA'); fill.putalpha(mb)
    layer = Image.alpha_composite(layer, fill)
    dcol = Image.new('RGBA', (S, S), tuple(int(c) for c in acc) + (0,)); dcol.putalpha(md.point(lambda v: v * .85))
    return Image.alpha_composite(layer, dcol)


# ---------- background ----------
def background(Wd, Ht, dow, grid_px=64):
    base, blobs, _, _ = PAL[dow]; base = [hx(h) for h in base.split()]; blobs = [hx(h) for h in blobs.split()]
    y, x = np.mgrid[0:Ht, 0:Wd]; y = y / Ht; x = x / Wd
    t = np.clip(0.94 * y + 0.17 * x, 0, 1); st = [0, .30, .64, 1]; img = np.zeros((Ht, Wd, 3))
    for i in range(3):
        mm = (t >= st[i]) & (t <= st[i + 1]); f = ((t - st[i]) / (st[i + 1] - st[i]))[..., None]
        img[mm] = (base[i] * (1 - f) + base[i + 1] * f)[mm]
    for (cx, cy, rx, ry, a), c in zip(((.10, .08, .42, .30, .55), (.92, .20, .40, .34, .50), (.06, .88, .50, .34, .45)), blobs):
        d = np.sqrt(((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2); w = (np.clip(1 - d / .72, 0, 1) ** 1.6 * a)[..., None]
        img = img * (1 - w) + c * w
    im = Image.fromarray(img.clip(0, 255).astype('uint8')).convert('RGBA')
    g = Image.new('RGBA', (Wd, Ht), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for gx in range(0, Wd, grid_px): gd.line([(gx, 0), (gx, Ht)], fill=(255, 255, 255, 46), width=1)
    for gy in range(0, Ht, grid_px): gd.line([(0, gy), (Wd, gy)], fill=(255, 255, 255, 46), width=1)
    return Image.alpha_composite(im, g)


# ---------- type ----------
def chrome_text(text, size, track=0):
    f = ImageFont.truetype(BOLDONSE, size)
    l, t, r, b = f.getbbox(text); w = r - l + track * max(0, len(text) - 1) + 40; h = b - t + 40
    mask = Image.new('L', (w, h), 0); d = ImageDraw.Draw(mask); x = 20 - l
    for ch in text:
        d.text((x, 20 - t), ch, font=f, fill=255); x += f.getlength(ch) + track
    W, L, M, D = hx('#ffffff'), hx('#b7bfdc'), hx('#6f789e'), hx('#4a5278')
    stops = [(0, W), (.45, L), (.52, M), (.58, W), (1, D)]
    tt = np.linspace(0, 1, h); col = np.stack([np.interp(tt, [s[0] for s in stops], [s[1][c] for s in stops]) for c in range(3)], 1)
    fill = Image.fromarray(np.repeat(col[:, None, :], w, 1).clip(0, 255).astype('uint8')).convert('RGBA'); fill.putalpha(mask)
    out = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    sh = Image.new('RGBA', (w, h), (60, 50, 110, 0)); sh.putalpha(mask.filter(ImageFilter.GaussianBlur(3)).point(lambda v: v * .55))
    out = Image.alpha_composite(out, sh.transform((w, h), Image.AFFINE, (1, 0, 0, 0, 1, -3)))
    rim = Image.new('RGBA', (w, h), (60, 50, 110, 0)); rim.putalpha(mask.filter(ImageFilter.MaxFilter(3)).point(lambda v: v * .75))
    out = Image.alpha_composite(out, rim)
    return Image.alpha_composite(out, fill)


def label(draw, xy, text, size, fill=INK2, track=.22, anchor='mm', bold=True):
    f = ImageFont.truetype(OUTFIT_B if bold else OUTFIT, size)
    spaced = text  # draw letter by letter for tracking
    total = sum(f.getlength(c) for c in spaced) + size * track * (len(spaced) - 1)
    x, y = xy
    if anchor[0] == 'm': x -= total / 2
    for c in spaced:
        draw.text((x, y), c, font=f, fill=fill, anchor='l' + anchor[1]); x += f.getlength(c) + size * track
    return total


def pill(img, cx, cy, text, size, dark=True):
    f = ImageFont.truetype(OUTFIT_B, size); w = f.getlength(text) + size * 1.4; h = size * 1.9
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=h / 2, fill=(36, 33, 63, 255) if dark else (255, 255, 255, 215))
    d.text((cx, cy), text, font=f, fill=(255, 255, 255) if dark else INK, anchor='mm')


def paste_c(base, layer, cx, cy):
    base.alpha_composite(layer, (int(cx - layer.size[0] / 2), int(cy - layer.size[1] / 2)))


# ---------- day data ----------
def day_info(repo, iso):
    spec = importlib.util.spec_from_file_location('dnn', os.path.join(repo, 'daily-numerology/tools/dn_numbers_20261228.py'))
    dnn = importlib.util.module_from_spec(spec); spec.loader.exec_module(dnn)
    d = datetime.date.fromisoformat(iso)
    digs = dnn.digits('%d%d%d' % (d.month, d.day, d.year)); s = sum(digs)
    uday = dnn.reduce(s)[-1] if s > 9 else s
    ex = ''
    for f in glob.glob(os.path.join(repo, 'daily-numerology', iso, '*short-script*.json')):
        try: ex = json.load(open(f))['screen']['exercise'][0]
        except Exception: pass
    return d, uday, dnn.MEANING[uday][0], ex


def pick_icon(repo, book_day, exercise):
    folder = os.path.join(repo, 'tools/htm-pipeline/days/dec%02d/stills' % book_day)
    files = sorted(glob.glob(os.path.join(folder, 'gs_*.jpg')))
    if not files:  # no icon set for this book day (e.g. Day 8): fall back to the whole pool, same pick every time
        pool = sorted(set(glob.glob(os.path.join(repo, 'tools/htm-pipeline/days/*/stills/gs_*.jpg'))))
        return pool[(book_day * 37) % len(pool)]
    words = set(re.findall(r'[a-z]+', exercise.lower()))
    for f in files:
        n = os.path.basename(f)[3:-4]
        if n in words or n.rstrip('s') in words or any(w.startswith(n) for w in words if len(n) > 3):
            return f
    return files[0]


# ---------- covers ----------
def make(repo, iso, outdir=None):
    d, uday, word, ex = day_info(repo, iso)
    dow = d.weekday(); planet = PAL[dow][3]; dn_day = d.day; wk = d.strftime('%a').upper()
    icon_path = pick_icon(repo, d.day, ex)
    outdir = outdir or os.path.join(repo, 'daily-numerology', iso); os.makedirs(outdir, exist_ok=True)
    date_big = d.strftime('%b %d').upper()
    tag = '%s · %s · %s' % (d.strftime('%b %d').upper(), wk, planet)
    stem = 'dn-day%02d-icon-cover-%%s-%s.jpg' % (dn_day, iso.replace('-', ''))
    outs = []

    # vertical 1080x1920 (keep the important parts inside the middle 1080x1440 for the Instagram grid crop)
    im = background(1080, 1920, dow); dr = ImageDraw.Draw(im)
    label(dr, (540, 300), 'DAILY NUMEROLOGY · DAY %d' % dn_day, 30)
    paste_c(im, chrome_text(date_big, 150, 4), 540, 430)
    paste_c(im, icon_rgba(icon_path, 9, dow), 540, 960)
    pill(im, 540, 1440, 'TODAY\'S NUMBER %d · %s' % (uday, word), 40)
    label(ImageDraw.Draw(im), (540, 1560), tag, 28)
    label(ImageDraw.Draw(im), (540, 1840), 'CHOOSE YOUR DESTINY', 24, fill=(75, 72, 112))
    p = os.path.join(outdir, stem % 'vertical'); im.convert('RGB').save(p, 'JPEG', quality=90); outs.append(p)

    # wide 1920x1080
    im = background(1920, 1080, dow); dr = ImageDraw.Draw(im)
    label(dr, (150, 230), 'DAILY NUMEROLOGY · DAY %d' % dn_day, 30, anchor='lm')
    ct = chrome_text('%s · DAY %d' % (date_big, dn_day), 120, 3); im.alpha_composite(ct, (130, 290))
    f = ImageFont.truetype(OUTFIT_B, 44); txt = 'TODAY\'S NUMBER %d · %s' % (uday, word)
    w = f.getlength(txt) + 62; ImageDraw.Draw(im).rounded_rectangle([150, 560, 150 + w, 644], radius=42, fill=(36, 33, 63, 255))
    ImageDraw.Draw(im).text((150 + w / 2, 602), txt, font=f, fill=(255, 255, 255), anchor='mm')
    label(ImageDraw.Draw(im), (150, 720), tag, 30, anchor='lm')
    label(ImageDraw.Draw(im), (150, 960), 'CHOOSE YOUR DESTINY', 24, anchor='lm')
    paste_c(im, icon_rgba(icon_path, 9, dow), 1450, 560)
    p = os.path.join(outdir, stem % 'wide'); im.convert('RGB').save(p, 'JPEG', quality=90); outs.append(p)

    # square 1080x1080
    im = background(1080, 1080, dow); dr = ImageDraw.Draw(im)
    label(dr, (540, 90), 'DAILY NUMEROLOGY · %s' % tag, 30)
    paste_c(im, icon_rgba(icon_path, 8, dow), 540, 510)
    pill(im, 540, 960, '%s · DAY %d · %d · %s' % (d.strftime('%b %d').upper(), dn_day, uday, word), 36)
    p = os.path.join(outdir, stem % 'square'); im.convert('RGB').save(p, 'JPEG', quality=90); outs.append(p)
    return outs, os.path.basename(icon_path)


if __name__ == '__main__':
    repo, iso = sys.argv[1], sys.argv[2]
    outs, icon = make(repo, iso, sys.argv[3] if len(sys.argv) > 3 else None)
    print('icon', icon); print('\n'.join(outs))
