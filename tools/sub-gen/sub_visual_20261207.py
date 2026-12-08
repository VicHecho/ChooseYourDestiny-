"""Sleep subliminal loop visuals, Hack design system (green code on black), sleep-safe fades.
Usage: python3 sub_visual_20261207.py <bumps.json> <outdir> [fps=24] [secs=210] [procs=4]
Writes frames to <outdir>/f%05d.jpg and timeline.json.
"""
import json, math, os, random, sys
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1920, 1080
BG = (1, 2, 12)
GREEN = (125, 255, 196)
DIM = 0.78  # sleep-dim cap on text brightness
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
MONO_R = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
SYM = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(HERE, '..', '..', 'assets', 'logo-mark.png')
GLYPHS = '0101417<>/{}[]=+*#:;|~ABCDEFGHXZ0123456789'
SCENES = ['door_open', 'arrow', 'moon', 'road', 'seal', 'keyhole', 'door_close']
INSERT_AFTER = [3, 9, 15, 21, 27, 33, 39]

def col(c, a): return tuple(int(BG[i] + (c[i] - BG[i]) * a) for i in range(3))

def timeline(bumps, secs):
    title, tail, scene = 6.0, 5.0, 4.0
    budget = secs - title - tail - scene * len(SCENES)
    r = random.Random(42)
    base = budget / len(bumps)
    durs = [base + r.uniform(-0.8, 0.8) for _ in bumps]
    k = budget / sum(durs); durs = [d * k for d in durs]
    ev = [dict(kind='title', t0=0, t1=title)]; t = title; si = 0
    for i, (b, d) in enumerate(zip(bumps, durs)):
        ev.append(dict(kind='bump', text=b, t0=t, t1=t + d)); t += d
        if si < len(SCENES) and i + 1 == INSERT_AFTER[si]:
            ev.append(dict(kind=SCENES[si], t0=t, t1=t + scene)); t += scene; si += 1
    ev.append(dict(kind='tail', t0=t, t1=secs))
    return ev

class Rain:
    def __init__(self, n=70, seed=3):
        r = random.Random(seed)
        self.cols = [dict(x=r.randrange(0, W, 28), sp=r.uniform(40, 110), off=r.uniform(0, H * 2),
                          ln=r.randint(8, 20), g=[r.choice(GLYPHS) for _ in range(40)]) for _ in range(n)]
        self.f = ImageFont.truetype(MONO_R, 24)
    def draw(self, d, t, a=1.0):
        for c in self.cols:
            head = (c['off'] + c['sp'] * t) % (H * 2) - H * 0.3
            for j in range(c['ln']):
                y = head - j * 28
                if -30 < y < H:
                    fade = (1 - j / c['ln']) * 0.22 * a
                    g = c['g'][(j + int(t * 2)) % 40]
                    d.text((c['x'], y), g, font=self.f, fill=col((40, 160, 110), fade))

def wrap(d, text, f, maxw):
    words, lines, cur = text.split(' '), [], ''
    for w in words:
        tt = (cur + ' ' + w).strip()
        if d.textlength(tt, font=f) <= maxw: cur = tt
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def env(t, t0, t1, fin=0.7, fout=0.7):
    return max(0.0, min(1.0, (t - t0) / fin, (t1 - t) / fout))

def center_text(d, text, size, a, y=None, font=MONO):
    f = ImageFont.truetype(font, size)
    lines = wrap(d, text, f, 1500)
    lh = size * 1.3; y0 = (H - lh * len(lines)) / 2 if y is None else y
    for i, l in enumerate(lines):
        d.text((W / 2, y0 + i * lh), l, font=f, fill=col(GREEN, a * DIM), anchor='ma')

def scene(d, kind, p, a):
    g = lambda m: col(GREEN, a * DIM * m)
    cx, cy = W / 2, H / 2
    if kind in ('door_open', 'door_close'):
        o = p if kind == 'door_open' else 1 - p
        dw, dh = 300, 560
        x0, y0 = cx - dw / 2, cy - dh / 2
        gap = dw * (0.06 + 0.9 * o)
        for k in range(14, 0, -2):
            d.rectangle([cx - gap / 2 - k * 6, y0 - k * 6, cx + gap / 2 + k * 6, y0 + dh + k * 6], fill=g(0.05 * (15 - k) / 15))
        d.rectangle([cx - gap / 2, y0, cx + gap / 2, y0 + dh], fill=g(0.75))
        d.rectangle([x0, y0, x0 + dw, y0 + dh], outline=g(0.9), width=6)
        d.line([cx - 600, y0 + dh, cx + 600, y0 + dh], fill=g(0.35), width=3)
    elif kind == 'arrow':
        hy = cy + 120; d.line([0, hy, W, hy], fill=g(0.3), width=2)
        x = -200 + p * (W + 400); y = hy - 260 * math.sin(math.pi * p) - 40
        ang = math.atan2(-260 * math.pi * math.cos(math.pi * p), W + 400)
        dx, dy = math.cos(ang), math.sin(ang)
        for k in range(30):
            q = p - k * 0.008
            if q < 0: break
            tx = -200 + q * (W + 400); ty = hy - 260 * math.sin(math.pi * q) - 40
            d.ellipse([tx - 3, ty - 3, tx + 3, ty + 3], fill=g(0.5 * (1 - k / 30)))
        d.line([x - 140 * dx, y - 140 * dy, x, y], fill=g(1), width=6)
        d.polygon([(x + 30 * dx, y + 30 * dy), (x - 14 * dy, y + 14 * dx), (x + 14 * dy, y - 14 * dx)], fill=g(1))
    elif kind == 'moon':
        R = 220; lit = 1 - p
        d.ellipse([cx - R - 10, cy - R - 10, cx + R + 10, cy + R + 10], outline=g(0.6), width=4)
        d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=g(0.55))
        off = (1 - p) * 2.1 * R
        d.ellipse([cx - R + off, cy - R, cx + R + off, cy + R], fill=BG)
        d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=g(0.8), width=3)
    elif kind == 'road':
        hy = cy - 60
        for k in range(-6, 7):
            d.line([cx, hy, cx + k * 260, H], fill=g(0.25), width=2)
        for k in range(12):
            z = ((k / 12) + p) % 1; y = hy + (H - hy) * z ** 2
            d.line([cx - 900 * z ** 2, y, cx + 900 * z ** 2, y], fill=g(0.4 * z), width=2)
        r = random.Random(9)
        for _ in range(90):
            sx, sy = r.uniform(0, W), r.uniform(0, hy - 20)
            tw = 0.4 + 0.4 * math.sin(p * 6 + sx)
            d.rectangle([sx, sy, sx + 3, sy + 3], fill=g(tw))
    elif kind == 'seal':
        R = 240; tin = col((180, 200, 195), a * DIM)
        d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=tin, width=8)
        d.ellipse([cx - R + 26, cy - R + 26, cx + R - 26, cy + R - 26], outline=col((180, 200, 195), a * DIM * 0.5), width=3)
        f = ImageFont.truetype(SYM, 260)
        d.text((cx, cy + 10), '♐', font=f, fill=tin, anchor='mm')
        f2 = ImageFont.truetype(MONO, 26)
        d.text((cx, cy + R + 40), 'XX · THE SEAL OF TIN', font=f2, fill=g(0.6), anchor='ma')
    elif kind == 'keyhole':
        s = 1 + p * 0.6
        d.ellipse([cx - 60 * s, cy - 120 * s, cx + 60 * s, cy], fill=g(0.8))
        d.polygon([(cx - 30 * s, cy - 20 * s), (cx + 30 * s, cy - 20 * s), (cx + 55 * s, cy + 140 * s), (cx - 55 * s, cy + 140 * s)], fill=g(0.8))
        d.ellipse([cx - 260, cy - 260, cx + 260, cy + 260], outline=g(0.3), width=3)

def render(args):
    i, fps, ev, outdir = args
    t = i / fps
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    e = next(x for x in ev if x['t0'] <= t < x['t1']) if t < ev[-1]['t1'] else ev[-1]
    glob = env(t, 0, ev[-1]['t1'], 3.0, 4.0)  # loop seam: fade from and to black
    RAIN.draw(d, t, glob)
    a = env(t, e['t0'], e['t1']) * glob
    if e['kind'] == 'title':
        center_text(d, 'A NEW DOOR', 120, a, y=H / 2 - 150)
        center_text(d, 'SLEEP SUBLIMINAL · 8 HR', 34, a * 0.8, y=H / 2 + 20)
        center_text(d, 'NEW MOON · SAGITTARIUS', 28, a * 0.6, y=H / 2 + 80, font=MONO_R)
    elif e['kind'] == 'bump':
        big = e['text'].isupper()
        center_text(d, e['text'], 96 if big else 64, a)
    elif e['kind'] == 'tail':
        pass
    else:
        scene(d, e['kind'], (t - e['t0']) / (e['t1'] - e['t0']), a)
    lg = LOGOIMG.point(lambda v: int(v * 0.3 * glob)) if LOGOIMG else None
    if LOGOIMG: im.paste(LOGOIMG, (W - 150, H - 150), lg.split()[-1])
    im.save(os.path.join(outdir, f'f{i:05d}.jpg'), quality=88)

RAIN = Rain()
LOGOIMG = None
if False and os.path.exists(LOGO):
    LOGOIMG = Image.open(LOGO).convert('RGBA'); LOGOIMG.thumbnail((110, 110))

if __name__ == '__main__':
    bumps = json.load(open(sys.argv[1])); outdir = sys.argv[2]
    fps = int(sys.argv[3]) if len(sys.argv) > 3 else 24
    secs = float(sys.argv[4]) if len(sys.argv) > 4 else 210
    procs = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    os.makedirs(outdir, exist_ok=True)
    ev = timeline(bumps, secs)
    json.dump(ev, open(os.path.join(outdir, 'timeline.json'), 'w'), indent=1)
    only = os.environ.get('ONLY')
    idx = [int(x) for x in only.split(',')] if only else range(int(secs * fps))
    with Pool(procs) as p: p.map(render, [(i, fps, ev, outdir) for i in idx], chunksize=24)
    print('frames', len(list(idx)))
