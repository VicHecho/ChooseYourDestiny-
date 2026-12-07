"""Hack The Matrix · daily long horizontal YouTube video (1920x1080).

Covers the same book pages as the day's four Shorts, plus a real-time guided exercise.
Usage: python3 htm_long_build_20261206.py <script.json> <out.mp4> [voice_dir] [fps=30]
  voice_dir (optional): <segment id>.wav for each segment, and exercise-cue<N>.wav for each exercise cue
  (Choose_bot's HTM voice). Anything missing falls back to an espeak-ng scratch voice.
Writes <out>.chapters.txt with YouTube chapter timestamps.
"""
import sys, os, json, math, random, subprocess, tempfile, wave, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SCRIPT, OUT = sys.argv[1], sys.argv[2]
VDIR = sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] != '-' else None
FPS = int(sys.argv[4]) if len(sys.argv) > 4 else 30
W, H, SR = 1920, 1080, 44100
S = json.load(open(SCRIPT))
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))

BG = (1, 2, 12); MINT = (125, 255, 196); BLUE = (18, 56, 255); SKY = (159, 212, 255); RED = (232, 32, 42)
WHITE = (246, 244, 239); DIM = (90, 110, 130)
FD = '/usr/share/fonts/truetype/'
def F(name, size):
    p = {'bold': FD + 'liberation/LiberationSans-Bold.ttf', 'reg': FD + 'liberation/LiberationSans-Regular.ttf',
         'mono': FD + 'dejavu/DejaVuSansMono.ttf', 'monob': FD + 'dejavu/DejaVuSansMono-Bold.ttf'}[name]
    return ImageFont.truetype(p, size)

# ---------- audio ----------
tmp = tempfile.mkdtemp()
def wav_load(path):
    o = os.path.join(tmp, 'n_' + os.path.basename(path))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', path, '-ac', '1', '-ar', str(SR), '-sample_fmt', 's16', o], check=True)
    with wave.open(o) as w: a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    return a
def voice(key, text):
    if VDIR and os.path.exists(os.path.join(VDIR, key + '.wav')): return wav_load(os.path.join(VDIR, key + '.wav')), False
    p = os.path.join(tmp, key + '_es.wav')
    subprocess.run(['espeak-ng', '-v', 'en-us+m3', '-s', '150', '-p', '38', '-w', p, text], check=True)
    return wav_load(p), True

PAD0, PAD1 = 0.9, 1.1
segs, t, scratch = [], 0.0, False
for sg in S['segments']:
    if sg['kind'] == 'exercise':
        cues = []
        for n, c in enumerate(sg['cues']):
            a, sc = voice('exercise-cue%d' % (n + 1), c['text']); scratch |= sc
            cues.append((c['at'], a, c['text']))
        dur = PAD0 + sg['seconds'] + PAD1
        segs.append(dict(sg, t0=t, dur=dur, cues=cues, vstart=t + PAD0))
    else:
        a, sc = voice(sg['id'], sg['voice']); scratch |= sc
        dur = PAD0 + len(a) / SR + PAD1
        segs.append(dict(sg, t0=t, dur=dur, audio=a, vstart=t + PAD0, vdur=len(a) / SR))
    t += dur
TOTAL = t
vo = np.zeros(int(TOTAL * SR) + SR, dtype=np.float32)
def put(a, at):
    i = int(at * SR); vo[i:i + len(a)] += a[:len(vo) - i]
for sg in segs:
    if sg['kind'] == 'exercise':
        for at, a, _ in sg['cues']: put(a, sg['vstart'] + at)
    else: put(sg['audio'], sg['vstart'])

# music bed: soft drone at the HTM portal tones (111 + 222 Hz) with slow movement; a touch louder during the exercise
tt = np.arange(len(vo)) / SR
bed = (0.5 * np.sin(2 * np.pi * 111 * tt) + 0.3 * np.sin(2 * np.pi * 222 * tt + 0.5) + 0.15 * np.sin(2 * np.pi * 333.3 * tt)) \
      * (0.6 + 0.4 * np.sin(2 * np.pi * 0.07 * tt)) * 0.05
ex = next(s for s in segs if s['kind'] == 'exercise')
lift = np.where((tt > ex['t0']) & (tt < ex['t0'] + ex['dur']), 1.6, 1.0)
cs = np.concatenate([[0], np.cumsum(lift)]); idx = np.arange(len(lift)); lo = np.clip(idx - SR // 2, 0, len(lift)); hi = np.clip(idx + SR // 2, 0, len(lift))
env = (cs[hi] - cs[lo]) / np.maximum(1, hi - lo)
fade = np.clip(np.minimum(tt / 3, (TOTAL - tt) / 4), 0, 1)
mix = vo + bed * env * fade
mix = mix / max(1e-6, np.abs(mix).max()) * 0.9
mw = os.path.join(tmp, 'mix.wav')
with wave.open(mw, 'w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())

# ---------- captions (2–5 word chunks, timed by characters) ----------
CAPS = []
def add_caps(text, t0, t1):
    words, chunks, cur = text.split(), [], []
    for w in words:
        cur.append(w)
        if len(cur) >= 5 or re.search(r'[,.:!?]$', w): chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    tot = sum(len(' '.join(c)) for c in chunks) or 1; acc = 0
    for c in chunks:
        s = ' '.join(c); a = t0 + (t1 - t0) * acc / tot; acc += len(s); b = t0 + (t1 - t0) * acc / tot
        CAPS.append((a, b + 0.12, re.sub(r'[,.:]$', '', s).replace('dot U.S', 'dot US')))
for sg in segs:
    if sg['kind'] == 'exercise':
        for at, a, txt in sg['cues']: add_caps(txt, sg['vstart'] + at, sg['vstart'] + at + len(a) / SR)
    else: add_caps(sg['voice'], sg['vstart'], sg['vstart'] + sg['vdur'])

# ---------- visuals ----------
random.seed(6)
GL = '01アイウエオカキクケコサシスセソ<>/{}[]#$%=+*'
rain = Image.new('RGB', (W, H * 2), BG)
rd = ImageDraw.Draw(rain); rf = F('mono', 22)
for col in range(0, W, 26):
    y = random.randint(0, H * 2); n = random.randint(8, 40)
    for k in range(n):
        g = int(30 + 90 * (k / n)); rd.text((col, (y + k * 26) % (H * 2)), random.choice(GL), font=rf, fill=(0, g, int(g * 0.6)))
rain = rain.filter(ImageFilter.GaussianBlur(0.6))
rain = Image.blend(rain, Image.new('RGB', rain.size, BG), 0.35).convert('RGBA')
dark = Image.new('RGB', (W, H), BG)

logo = None
lp = os.path.join(REPO, 'assets', 'wordmark-white.png')
if os.path.exists(lp):
    logo = Image.open(lp).convert('RGBA'); logo.thumbnail((900, 240))

def glow_text(img, xy, text, font, fill, glow=MINT, r=10, anchor='la'):
    layer = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    d.text(xy, text, font=font, fill=glow + (200,), anchor=anchor)
    layer = layer.filter(ImageFilter.GaussianBlur(r))
    img.alpha_composite(layer); ImageDraw.Draw(img).text(xy, text, font=font, fill=fill, anchor=anchor)

def wrap(d, text, font, maxw):
    out, cur = [], ''
    for w in text.split():
        t2 = (cur + ' ' + w).strip()
        if d.textlength(t2, font=font) > maxw and cur: out.append(cur); cur = w
        else: cur = t2
    if cur: out.append(cur)
    return out

def panel(d, box, edge=MINT):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(4, 8, 24, 225), outline=edge + (255,), width=3)
    d.line([(x0 + 14, y0 + 8), (x0 + 120, y0 + 8)], fill=edge + (255,), width=3)

# per-segment layers: list of (reveal_time_offset, RGBA layer)
def seg_layers(sg):
    L = []
    base = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(base)
    k = sg['kind']
    if k == 'title':
        glow_text(base, (W // 2, 300), 'HACK THE MATRIX', F('bold', 56), WHITE, BLUE, 14, 'mm')
        glow_text(base, (W // 2, 470), sg['head'], F('bold', 230), MINT, MINT, 22, 'mm')
        glow_text(base, (W // 2, 640), sg['sub'], F('bold', 58), SKY, BLUE, 12, 'mm')
        d.text((W // 2, 730), sg['note'], font=F('mono', 30), fill=DIM + (255,), anchor='mm')
        L.append((0, base)); return L
    if k == 'outro':
        if logo: base.alpha_composite(logo, (W // 2 - logo.width // 2, 150))
        y = 470
        for i, ln in enumerate(sg['lines']):
            f = F('bold', 60 if i == 0 else 48); glow_text(base, (W // 2, y), ln, f, MINT if i == 0 else WHITE, BLUE, 12, 'mm'); y += 110
        L.append((0, base)); return L
    # shared panel + page tag + title
    panel(d, (120, 170, W - 120, 860))
    if sg.get('page'):
        d.rectangle([150, 140, 150 + d.textlength(sg['page'], font=F('monob', 28)) + 40, 196], fill=BLUE + (255,))
        d.text((170, 168), sg['page'], font=F('monob', 28), fill=WHITE + (255,), anchor='lm')
    glow_text(base, (180, 260), sg['title'], F('bold', 66), MINT, MINT, 12)
    L.append((0, base))
    if k in ('page', 'steps', 'recap'):
        n = len(sg['lines']); y = 390
        for i, ln in enumerate(sg['lines']):
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
            f = F('reg' if k != 'steps' else 'bold', 50 if k != 'steps' else 42)
            rows = wrap(ld, ln, f, W - 420)
            ld.text((180, y + 6), '>' if k != 'steps' else '', font=F('monob', 46), fill=MINT + (255,))
            for r in rows:
                ld.text((240, y), r, font=f, fill=WHITE + (255,)); y += int(f.size * 1.35)
            y += 40
            L.append((sg['vdur'] * (i + 0.6) / (n + 0.6) * 0.85 + PAD0 * 0.5, lay))
    if k == 'codes':
        for i, (lab, code) in enumerate([('PRIMARY · 7 DIGITS', S['primary']), ('SECONDARY · 9 DIGITS', S['secondary'])]):
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
            x0 = 200 + i * 780; ld.rectangle([x0, 420, x0 + 700, 760], outline=MINT + (255,), width=4, fill=(0, 20, 14, 230))
            ld.text((x0 + 350, 480), lab, font=F('monob', 34), fill=SKY + (255,), anchor='mm')
            glow_text(lay, (x0 + 350, 620), code, F('monob', 104 if len(code) < 9 else 84), MINT, MINT, 16, 'mm')
            L.append((sg['vdur'] * (0.3 + 0.18 * i), lay))
    return L

LAY = [seg_layers(sg) for sg in segs]
CHAP_FONT, HUD = F('monob', 26), F('mono', 24)
capcache = {}
def cap_img(text):
    if text in capcache: return capcache[text]
    f = F('bold', 44); tmpd = ImageDraw.Draw(Image.new('RGBA', (1, 1)))
    tw = int(tmpd.textlength(text.upper(), font=f))
    im = Image.new('RGBA', (tw + 70, 92), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, tw + 69, 91], fill=(1, 2, 12, 220), outline=BLUE + (255,), width=4)
    d.text((35, 46), text.upper(), font=f, fill=WHITE + (255,), anchor='lm')
    capcache[text] = im; return im

STATIC = {}
def fade(im, k):
    r, g, b, al = im.split(); return Image.merge('RGBA', (r, g, b, al.point(lambda v: int(v * max(0, min(1, k))))))
GLOWC = {}
def glow_cached(fr, xy, text, font, fill, glow, r):
    key = (text, font.size, fill, glow)
    if key not in GLOWC:
        d0 = ImageDraw.Draw(Image.new('RGBA', (1, 1))); bb = d0.textbbox((0, 0), text, font=font)
        w, h = bb[2] - bb[0] + 4 * r, bb[3] - bb[1] + 4 * r
        im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); glow_text(im, (w // 2, h // 2), text, font, fill, glow, r, 'mm')
        GLOWC[key] = im
    im = GLOWC[key]; fr.alpha_composite(im, (xy[0] - im.width // 2, xy[1] - im.height // 2))
def frame(t):
    off = int((t * 40) % H)
    fr = rain.crop((0, off, W, off + H))
    i = next(n for n, s in enumerate(segs) if t < s['t0'] + s['dur'] or n == len(segs) - 1)
    sg = segs[i]; lt = t - sg['t0']
    a_in = min(1, lt / 0.5); a_out = min(1, (sg['dur'] - lt) / 0.4)
    a = max(0, min(a_in, a_out))
    shown = [n for n, (rt, lay) in enumerate(LAY[i]) if lt >= rt + 0.45]
    key = (i, len(shown))
    if key not in STATIC:
        im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        for n in shown: im.alpha_composite(LAY[i][n][1])
        STATIC[key] = im
    fading = [lay for rt, lay in LAY[i] if rt <= lt < rt + 0.45]
    if a >= 0.999 and not fading: fr.alpha_composite(STATIC[key])
    else:
        im = STATIC[key].copy()
        for lay in fading:
            k = (lt - next(rt for rt, l2 in LAY[i] if l2 is lay)) / 0.45
            im.alpha_composite(fade(lay, k))
        fr.alpha_composite(fade(im, a) if a < 0.999 else im)
    d = ImageDraw.Draw(fr)
    if sg['kind'] == 'exercise':
        el = max(0, lt - PAD0); rem = max(0, sg['seconds'] - el)
        prim = el < 120
        mm = '%d:%02d' % (int(math.ceil(rem)) // 60, int(math.ceil(rem)) % 60)
        glow_cached(fr, (560, 575), mm, F('monob', 200), WHITE, BLUE, 18)
        d.rectangle([180, 818, 940, 842], outline=MINT, width=3)
        d.rectangle([183, 821, 183 + int(754 * min(1, el / sg['seconds'])), 839], fill=MINT)
        for j, (lab, code, on) in enumerate([('PRIMARY', S['primary'], prim), ('SECONDARY', S['secondary'], not prim)]):
            y = 380 + j * 240; col = MINT if on else DIM
            d.rectangle([1080, y, 1740, y + 200], outline=col, width=5 if on else 2, fill=(0, 22, 16) if on else (4, 8, 20))
            d.text((1410, y + 45), lab + (' · NOW' if on else ''), font=F('monob', 32), fill=SKY if on else DIM, anchor='mm')
            if on: glow_cached(fr, (1410, y + 130), code, F('monob', 84 if len(code) < 9 else 70), MINT, MINT, 14)
            else: d.text((1410, y + 130), code, font=F('monob', 70 if len(code) < 9 else 58), fill=DIM, anchor='mm')
        d.text((W // 2, 895), sg['steps'][0 if prim else 1], font=F('mono', 30), fill=SKY, anchor='mm')
        breath = 0.5 + 0.5 * math.sin(2 * math.pi * el / 8)
        rr = 205 + breath * 18; d.ellipse([560 - rr, 575 - rr, 560 + rr, 575 + rr], outline=BLUE, width=3)
    # HUD
    d.text((60, 52), 'HACK THE MATRIX · DAY %d' % S['day'], font=CHAP_FONT, fill=MINT, anchor='lm')
    d.text((W - 60, 52), sg['chapter'].upper(), font=CHAP_FONT, fill=SKY, anchor='rm')
    d.line([(60, 82), (W - 60, 82)], fill=(30, 60, 90), width=2)
    # chapter progress bar
    y = H - 34; d.rectangle([60, y, W - 60, y + 8], fill=(20, 30, 50))
    d.rectangle([60, y, 60 + int((W - 120) * t / TOTAL), y + 8], fill=MINT)
    for s in segs[1:]: x = 60 + int((W - 120) * s['t0'] / TOTAL); d.rectangle([x - 1, y - 6, x + 1, y + 14], fill=SKY)
    if scratch: d.text((W - 60, H - 60), 'DEMO · SCRATCH VOICE', font=HUD, fill=RED, anchor='rm')
    c = next((c for c in CAPS if c[0] <= t < c[1]), None)
    if c:
        im = cap_img(c[2]); fr.alpha_composite(im, (W // 2 - im.width // 2, 935 if sg['kind'] != 'exercise' else 960))
    return fr.convert('RGB')

N = int(TOTAL * FPS)
PARTS = int(os.environ.get('HTM_PARTS', '2'))
import multiprocessing as mpc
def render_part(k):
    a, b = N * k // PARTS, N * (k + 1) // PARTS
    po = os.path.join(tmp, 'part%d.mp4' % k)
    e = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', po], stdin=subprocess.PIPE)
    for n in range(a, b): e.stdin.write(frame(n / FPS).tobytes())
    e.stdin.close(); e.wait(); return po
with mpc.Pool(PARTS) as pool: parts = pool.map(render_part, range(PARTS))
lst = os.path.join(tmp, 'parts.txt'); open(lst, 'w').write(''.join("file '%s'\n" % p for p in parts))
vid = os.path.join(tmp, 'video.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', vid], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', vid, '-i', mw, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '192k', '-ac', '2', '-ar', str(SR),
                '-shortest', '-movflags', '+faststart', OUT], check=True)

chap = ['%d:%02d %s' % (int(s['t0']) // 60, int(s['t0']) % 60, s['chapter']) for s in segs]
open(OUT + '.chapters.txt', 'w').write('\n'.join(chap) + '\n')
print(json.dumps({'out': OUT, 'seconds': round(TOTAL, 1), 'scratch_voice': scratch, 'chapters': chap}))
