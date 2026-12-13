"""THE SKY · daily astrology carousel renderer (Zodiac pixel style).
Usage: python3 sky_carousel_20261207.py <content.json> <outdir>
Writes slide-01.png… at 1080x1350 (IG/FB/Threads) and 9x16/slide-01.png… at 1080x1920 (TikTok / YouTube Short).
"""
import json, os, sys, random
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
HERE = os.path.dirname(os.path.abspath(__file__))
PS = os.path.join(HERE, 'PressStart2P-Regular.ttf')
PX = os.path.join(HERE, 'PixelifySans-wght.ttf')
DJ = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BG, PANEL, EDGE, GOLD, INK, ORANGE, VIOLET, DIM = '#0A071C', '#2B1F5C', '#3B2F7A', '#FFC94D', '#F4F2FA', '#FF6A3D', '#9D7BFF', '#A9B4C6'
W, H = 1080, 1350
_cmaps = {}
def cmap(path):
    if path not in _cmaps:
        _cmaps[path] = set(TTFont(path)['cmap'].getBestCmap().keys())
    return _cmaps[path]
def F(path, size): return ImageFont.truetype(path, size)

def runs(text, path):
    cm = cmap(path); out = []
    for ch in text:
        p = path if (ord(ch) in cm or ch == ' ') else DJ
        if out and out[-1][0] == p: out[-1][1] += ch
        else: out.append([p, ch])
    return out

def tw(text, path, size):
    return sum(F(p, size if p == path else int(size * 1.15)).getlength(s) for p, s in runs(text, path))

def put(d, xy, text, path, size, fill, anchor='l'):
    x, y = xy
    w = tw(text, path, size)
    if anchor == 'c': x -= w / 2
    if anchor == 'r': x -= w
    for p, s in runs(text, path):
        sz = size if p == path else int(size * 1.15)
        f = F(p, sz)
        dy = 0 if p == path else -int(size * 0.18)
        d.text((x, y + dy), s, font=f, fill=fill)
        x += f.getlength(s)
    return w

def wrap(text, path, size, maxw):
    lines = []
    for para in text.split('\n'):
        cur = ''
        for word in para.split(' '):
            t = (cur + ' ' + word).strip()
            if tw(t, path, size) <= maxw: cur = t
            else:
                if cur: lines.append(cur)
                cur = word
        lines.append(cur)
    return lines

def backdrop(seed):
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    r = random.Random(seed)
    for _ in range(170):  # pixel stars
        x, y = r.randrange(0, W, 6), r.randrange(0, H, 6); s = r.choice([3, 3, 6])
        d.rectangle([x, y, x + s - 1, y + s - 1], fill=r.choice([EDGE, EDGE, VIOLET, DIM]))
    return im, d

def window(d, box, title):
    x0, y0, x1, y1 = box
    d.rectangle([x0 + 12, y0 + 12, x1 + 12, y1 + 12], fill='#05031A')  # drop shadow
    d.rectangle(box, fill='#120C33', outline=EDGE, width=6)
    d.rectangle([x0 + 6, y0 + 6, x1 - 6, y0 + 66], fill=PANEL)
    put(d, (x0 + 30, y0 + 24), title, PS, 22, GOLD)
    for i, c in enumerate([ORANGE, GOLD, VIOLET]):  # pixel buttons
        bx = x1 - 40 - i * 34; d.rectangle([bx, y0 + 24, bx + 20, y0 + 44], fill=c)

def chrome(d, meta, n, total):
    put(d, (60, 58), 'THE SKY', PS, 30, GOLD)
    put(d, (60 + tw('THE SKY', PS, 30) + 18, 64), '· DAILY', PS, 20, VIOLET)
    put(d, (W - 60, 64), meta['date_label'], PS, 20, INK, 'r')
    d.rectangle([60, 112, W - 60, 117], fill=EDGE)
    put(d, (60, H - 78), 'chooseyourdestiny.us', PS, 18, DIM)
    put(d, (W - 60, H - 78), f'{n}/{total}', PS, 18, GOLD, 'r')
    # progress pips
    for i in range(total):
        x = W / 2 - total * 14 + i * 28
        d.rectangle([x, H - 76, x + 14, H - 62], fill=GOLD if i == n - 1 else EDGE)

def slide_cover(s, meta, n, total):
    im, d = backdrop(n); chrome(d, meta, n, total)
    put(d, (W / 2, 190), s.get('kicker', ''), PS, 26, VIOLET, 'c')
    # moon disc
    cx, cy, R = W / 2, 470, 190
    d.ellipse([cx - R - 14, cy - R - 14, cx + R + 14, cy + R + 14], outline=GOLD, width=8)
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill='#05031A')
    put(d, (cx, cy - 120), s.get('glyph', ''), DJ, 210, GOLD, 'c')
    y = 730
    for line in s['title']:
        put(d, (W / 2, y), line, PS, 58, INK, 'c'); y += 92
    y += 20
    for line in s.get('sub', []):
        put(d, (W / 2, y), line, PS, 26, GOLD, 'c'); y += 50
    return im

def slide_grid(s, meta, n, total):
    im, d = backdrop(n); chrome(d, meta, n, total)
    box = [60, 170, W - 60, H - 130]; window(d, box, s['title'])
    y = 270
    rowh = (box[3] - 60 - y) / len(s['rows'])
    for i, (k, v, note) in enumerate(s['rows']):
        if i: d.rectangle([100, y - 22, W - 100, y - 19], fill=EDGE)
        put(d, (100, y), k, PS, 20, VIOLET)
        put(d, (100, y + 42), v, PX, 50, INK)
        if note: put(d, (100, y + 108), note, PX, 32, GOLD)
        y += rowh
    return im

def slide_text(s, meta, n, total):
    im, d = backdrop(n); chrome(d, meta, n, total)
    box = [60, 170, W - 60, H - 130]; window(d, box, s['title'])
    y = 260
    if s.get('head'):
        for line in wrap(s['head'], PS, 34, W - 220):
            put(d, (100, y), line, PS, 34, GOLD); y += 54
        y += 26
    for para in s['body']:
        for line in wrap(para, PX, 42, W - 220):
            put(d, (100, y), line, PX, 42, INK); y += 56
        y += 26
    if s.get('quote'):
        q = s['quote']; lines = wrap('“' + q + '”', PX, 40, W - 270)
        qh = len(lines) * 54 + 30
        d.rectangle([100, y, 110, y + qh], fill=ORANGE)
        yy = y + 14
        for line in lines:
            put(d, (136, yy), line, PX, 40, ORANGE); yy += 54
        y += qh + 30
    if s.get('source'):
        sl = wrap(s['source'], PS, 16, W - 220)
        for j, line in enumerate(sl):
            put(d, (100, box[3] - 70 - (len(sl) - 1 - j) * 30), line, PS, 16, DIM)
    return im

def slide_cta(s, meta, n, total):
    im, d = backdrop(n); chrome(d, meta, n, total)
    y = 220
    put(d, (W / 2, y), s.get('kicker', ''), PS, 24, VIOLET, 'c'); y += 90
    for line in s['title']:
        put(d, (W / 2, y), line, PS, 62, GOLD, 'c'); y += 96
    y += 30
    for line in s.get('sub', []):
        put(d, (W / 2, y), line, PX, 46, INK, 'c'); y += 62
    y += 50
    d.rectangle([140, y, W - 140, y + 6], fill=EDGE); y += 60
    for line in s.get('more', []):
        put(d, (W / 2, y), line, PX, 40, DIM, 'c'); y += 56
    if s.get('button'):
        bw = tw(s['button'], PS, 26) + 80; bx = (W - bw) / 2; by = H - 290
        d.rectangle([bx + 10, by + 10, bx + bw + 10, by + 90], fill='#05031A')
        d.rectangle([bx, by, bx + bw, by + 80], fill=ORANGE)
        put(d, (W / 2, by + 27), s['button'], PS, 26, BG, 'c')
    return im

KIND = dict(cover=slide_cover, grid=slide_grid, text=slide_text, cta=slide_cta)

def tall(im):
    t = Image.new('RGB', (1080, 1920), BG)
    t.paste(im, (0, (1920 - H) // 2)); return t

if __name__ == '__main__':
    c = json.load(open(sys.argv[1])); out = sys.argv[2]
    os.makedirs(os.path.join(out, '9x16'), exist_ok=True)
    total = len(c['slides'])
    for i, s in enumerate(c['slides'], 1):
        im = KIND[s['kind']](s, c, i, total)
        im.save(os.path.join(out, f"{c['slug']}-{i:02d}.png"))
        t9 = tall(im); t9.save(os.path.join(out, '9x16', f"{c['slug']}-{i:02d}-9x16.png"))
        t9.convert('RGB').save(os.path.join(out, '9x16', f"{c['slug']}-{i:02d}-9x16.jpg"), quality=92)  # TikTok photo mode takes JPEG only
    print('ok', total)
