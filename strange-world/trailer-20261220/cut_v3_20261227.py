#!/usr/bin/env python3
"""A Strange World · preview, version 3 · 58 seconds · 2026-12-27

Cut to cue 05b/05c, the reworked theme Vic liked. The full band comes in on the first lightning strike (0:11), the host has the quiet
part to himself (0:31 to 0:39), and the title lands on the last hit (0:50.8). Every cut is on a drum hit or a beat.

  python3 cut_v3_20261227.py RENDERS_DIR V2_DIR THEME.wav OUT.mp4 [--same-picture EARLIER.mp4] [--stills 2.0,14.1,...]
RENDERS_DIR: the v1 shots. V2_DIR: cabin.mp4, silhouette.mp4, lean.mp4 and host-arrives.mp4 (or host-tests/ with test stills named
by their time, until the real shot is rendered).
"""
import sys, os, subprocess, wave, glob
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.signal import butter, sosfilt
R, V, THEME, OUT = sys.argv[1:5]; W, H, FPS, DUR = 1920, 1080, 24, 58.0; BEAT = 60 / 85; BAR = 4 * BEAT; bt = lambda b, k=0: b * BAR + k * BEAT
font = lambda n, s: ImageFont.truetype(str(next(Path('/usr/share/fonts').rglob(n))), s)
ease = lambda x: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, x)))


class Clip:
    def __init__(s, p): s.c = cv2.VideoCapture(p); s.i = -1; s.n = int(s.c.get(7)); s.fr = None; assert s.n > 0, p
    def get(s, k):
        k = max(0, min(k, s.n - 1))
        if k < s.i: s.c.set(1, k); s.i = k - 1
        while s.i < k:
            ok, f = s.c.read(); s.i += 1
            if ok: s.fr = f
        f = s.fr if s.fr.shape[1] == W else cv2.resize(s.fr, (W, H), interpolation=cv2.INTER_CUBIC); return cv2.cvtColor(f, cv2.COLOR_BGR2RGB)


C = {}
def clip(name):
    if name not in C: C[name] = Clip(os.path.join(V if name in ('cabin', 'silhouette', 'lean', 'host-arrives') else R, name + '.mp4'))
    return C[name]
mul = {}
def gain(f, g):
    if g == 1: return f
    if g not in mul: mul[g] = np.clip(np.arange(256) * g + 0.5, 0, 255).astype(np.uint8)
    return cv2.LUT(f, mul[g])
src = lambda name, s0, g=1.0: (lambda u: gain(clip(name).get(int(round((s0 + u) * FPS))), g))
BLACK = np.zeros((H, W, 3), np.uint8); black = lambda u: BLACK
def appears(u): k = int((1.6 + u) * FPS); w = ease((u - 1.1) / 2.6); return cv2.addWeighted(clip('07a').get(k), 1 - w, clip('07b').get(k), w, 0)
NIGHT = np.clip((np.arange(256) / 255) ** 1.42 * 0.97 * 255 + 0.5, 0, 255).astype(np.uint8)      # his thicker mist is paler than the other shots: bring it down to their night
REAL = os.path.exists(os.path.join(V, 'host-arrives.mp4'))
if not REAL:
    ST = sorted((float(Path(p).stem), cv2.cvtColor(cv2.resize(cv2.imread(p), (W, H), interpolation=cv2.INTER_CUBIC), cv2.COLOR_BGR2RGB)) for p in glob.glob(os.path.join(V, 'host-tests', '*.png')))
def host(u):                                                         # his three bars
    if REAL: return cv2.LUT(clip('host-arrives').get(int(round(u * FPS))), NIGHT)
    k = max(0, max([i for i, (t, _) in enumerate(ST) if t <= u], default=0)); a = ST[k]; b = ST[min(k + 1, len(ST) - 1)]; w = ease((u - (a[0] + b[0]) / 2) / 0.30 + 0.5) if b[0] > a[0] else 0; return cv2.LUT(cv2.addWeighted(a[1], 1 - w, b[1], w, 0), NIGHT)
def host_face(u):                                                    # close on him, for the last run
    f = host(7.4 + u); return cv2.resize(f[int(H * .06):int(H * .06) + H * 2 // 5, int(W * .31):int(W * .31) + W * 2 // 5], (W, H), interpolation=cv2.INTER_CUBIC)


SHOTS = [(0.0, bt(0, 1), src('13b', 0.2)), (bt(0, 1), bt(2), src('02', 0.0)), (bt(2), bt(4), src('silhouette', 0.6)),
         (bt(4), bt(4, 3), src('cabin', 1.333, 1.25)), (bt(4, 3), bt(5, 1), src('cabin', 4.583, 1.25)), (bt(5, 1), bt(5, 3), src('cabin', 7.417, 1.25)), (bt(5, 3), bt(5, 3.5), src('01c', 0, 1.25)), (bt(5, 3.5), bt(6), src('03c', 0, 1.15)),
         (bt(6), bt(8), appears), (bt(8), bt(9), src('10', 1.4)), (bt(9), bt(10), src('11', 2.8)), (bt(10), bt(11), src('lean', 1.7)), (bt(11), bt(14), host),
         (bt(14), bt(14, 3), src('14', 4.6)), (bt(14, 3), bt(15, 1), src('04b', 0.62)), (bt(15, 1), bt(15, 3), src('cabin', 4.583, 1.3)), (bt(15, 3), bt(15, 3.5), src('08a', 0.1)), (bt(15, 3.5), bt(16), src('08b', 0.0)),
         (bt(16), bt(16, 2), src('12a', 0.45)), (bt(16, 2), bt(16, 3), src('12c', 0.0)), (bt(16, 3), bt(17), src('lean', 5.6)), (bt(17), bt(17, 1), src('13c', 0.6)), (bt(17, 1), bt(17, 3), src('13d', 0.8)),
         (bt(17, 3), bt(17, 3.25), src('15a', 0.1)), (bt(17, 3.25), bt(17, 3.5), src('cabin', 7.417, 1.3)), (bt(17, 3.5), bt(17, 3.75), host_face), (bt(17, 3.75), bt(18), black)]
assert all(abs(a[1] - b[0]) < 1e-9 for a, b in zip(SHOTS, SHOTS[1:]))
#        in, out, lines                                              words on screen. Placeholders until Vic puts them in his own words
WORDS = [(bt(0, 2), bt(2) - 0.35, ['In the 1930s, people across the South', 'told what they had seen.']), (bt(2) + 0.8, bt(4) - 0.6, ['Someone wrote it down.']), (bt(4) + 0.7, bt(5, 1) + 1.0, ['She started to climb the wall.']),
         (bt(6) + 1.0, bt(8) - 0.4, ['What would you ask for,', 'if someone was waiting?']), (bt(11) + 6.1, bt(14) - 0.25, ['Decide for yourself.'])]


def spaced(d, xy, s, f, fill, tr):
    w = sum(d.textlength(c, font=f) for c in s) + tr * (len(s) - 1); x = xy[0] - w / 2
    for c in s: d.text((x, xy[1]), c, font=f, fill=fill, anchor='ls'); x += d.textlength(c, font=f) + tr
Y0, Y1 = 740, 1010                                                   # the words live in this band, so only this band is blended
def words_layer(lines):
    im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im); f = font('Cardo-Regular.ttf', 62); y = 930 - 78 * (len(lines) - 1)
    for l in lines: d.text((W / 2, y), l, font=f, fill=255, anchor='ms'); y += 78
    return (np.asarray(im)[Y0:Y1, :, None] / 255).astype(np.float32), np.clip(np.asarray(im.filter(ImageFilter.GaussianBlur(16)))[Y0:Y1, :, None].astype(np.float32) / 255 * 2.2, 0, 0.75)
LAYERS = [words_layer(l) for _, _, l in WORDS]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); GLOW = np.exp(-(((xx - W / 2) / 620) ** 2 + ((yy - H / 2) / 330) ** 2))[..., None] * np.array([0.050, 0.052, 0.085], np.float32) * 255; GLOW = (GLOW + np.random.default_rng(1).random(GLOW.shape, np.float32)).astype(np.uint8)
def card(kind):
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); ink = (236, 228, 208)
    if kind == 'title': spaced(d, (W / 2, 560), 'A STRANGE WORLD', font('Cardo-Regular.ttf', 128), ink, 16); d.line([(W / 2 - 280, 612), (W / 2 + 280, 612)], fill=(120, 112, 96), width=2)
    else:
        spaced(d, (W / 2, 500), 'CHOOSE YOUR DESTINY', font('AnonymousPro-Bold.ttf', 66), ink, 14); d.text((W / 2, 590), 'Coming soon', font=font('CrimsonText-Italic.ttf', 58), fill=(206, 196, 172), anchor='ms'); d.text((W / 2, 672), 'chooseyourdestiny.us', font=font('AnonymousPro-Regular.ttf', 32), fill=(150, 144, 130), anchor='ms')
        for k, l in enumerate(('Inspired by testimony collected by Harry M. Hyatt,', 'Hoodoo-Conjuration-Witchcraft-Rootwork, Vol. 1. Retold in our own words.')): d.text((W / 2, 960 + 34 * k), l, font=font('AnonymousPro-Regular.ttf', 24), fill=(120, 116, 106), anchor='ms')
    return np.asarray(im).copy()
TITLE, BRAND = card('title'), card('brand'); T0, T1 = bt(18), bt(18) + 3.7; rng = np.random.default_rng(6)
GR = [np.repeat((cv2.GaussianBlur(rng.standard_normal((H, W)).astype(np.float32), (0, 0), 0.8) * 5.0).round().astype(np.int16)[..., None], 3, 2) for _ in range(12)]
GAM = np.clip((np.arange(256) / 255) ** (1 / 1.10) * 255 + 0.5, 0, 255).astype(np.uint8)


def frame(t):
    t += 1e-6
    if t >= T0:
        a = min(1, 0.35 + (t - T0) / 0.5) * (1 - ease((t - T1 + 0.6) / 0.6)) if t < T1 else ease((t - T1) / 0.8); out = 1 - ease((t - DUR + 1.0) / 0.9); f = cv2.addWeighted(GLOW, (1.6 if t - T0 < 0.12 else 1.0) * out, TITLE if t < T1 else BRAND, a * out, 0)
    else: f = cv2.LUT(next(fn(t - a) for a, b, fn in SHOTS if a <= t < b), GAM)
    for (a, b, _), (ink, sh) in zip(WORDS, LAYERS):
        if a <= t < b: k = ease((t - a) / 0.45) * ease((b - t) / 0.4); f = f.copy(); z = f[Y0:Y1].astype(np.float32) * (1 - sh * k); f[Y0:Y1] = (z * (1 - ink * k) + ink * k * np.array([242, 235, 214], np.float32) + 0.5).astype(np.uint8)
    return cv2.add(f, GR[int(t * FPS) % 12], dtype=cv2.CV_8U)


if '--stills' in sys.argv:
    T = [float(x) for x in sys.argv[sys.argv.index('--stills') + 1].split(',')]; c = 5; r = -(-len(T) // c); sh = np.zeros((r * 216, c * 384, 3), np.uint8)
    for i, t in enumerate(T): sh[i // c * 216:i // c * 216 + 216, i % c * 384:i % c * 384 + 384] = cv2.resize(frame(t), (384, 216), interpolation=cv2.INTER_AREA)
    Image.fromarray(sh).save(OUT); sys.exit()
# ---- weather for the wall, under the music: rain, and thunder just behind each strike
SR = 48000; w = wave.open(THEME); m = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).astype(float) / 32768; n = len(m); fx = np.zeros((n, 2)); r = np.random.default_rng(8); bpf = lambda x, a, b: sosfilt(butter(2, [a, b], btype='band', fs=SR, output='sos'), x)
a, b = int((bt(4) - 0.3) * SR), int((bt(5, 3) + 0.3) * SR); env = np.ones(b - a); k = int(0.4 * SR); env[:k] = np.linspace(0, 1, k); env[-k:] = np.linspace(1, 0, k)
for c in (0, 1): fx[a:b, c] += bpf(r.standard_normal(b - a), 900, 7000) * env * 0.030
def thunder(t0, g):
    N = int(3.2 * SR); t = np.arange(N) / SR; roll = bpf(r.standard_normal(N), 35, 150) * np.exp(-t / 0.9) * (1 + 0.7 * np.interp(t * 9, np.arange(40), r.standard_normal(40))) * 1.9 + bpf(r.standard_normal(N), 300, 2600) * np.exp(-t / 0.10) * 0.35; s = int(t0 * SR); e = min(n, s + N)
    for c in (0, 1): fx[s:e, c] += np.roll(roll, c * 700)[:e - s] * np.clip(t[:e - s] / 0.01, 0, 1) * g
for t0, g in ((bt(4) + 0.10, 0.28), (bt(4, 3) + 0.08, 0.22), (bt(5, 1) + 0.05, 0.32), (bt(15, 1) + 0.03, 0.14), (bt(17, 3.25) + 0.02, 0.12)): thunder(t0, g)
mix = np.tanh((m * 0.95 + fx) * 1.02) / 1.02; ww = wave.open(OUT + '.wav', 'wb'); ww.setnchannels(2); ww.setsampwidth(2); ww.setframerate(SR); ww.writeframes((np.clip(mix, -0.98, 0.98) * 32767).astype('<i2').tobytes()); ww.close()
if '--same-picture' in sys.argv:                                     # only the music changed: reuse the picture of an earlier cut
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', sys.argv[sys.argv.index('--same-picture') + 1], '-i', OUT + '.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-t', str(DUR), OUT], check=True); os.remove(OUT + '.wav'); print('wrote', OUT); sys.exit()
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-i', OUT + '.wav', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-maxrate', '6M', '-bufsize', '12M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-t', str(DUR), OUT], stdin=subprocess.PIPE)
for i in range(int(DUR * FPS)): enc.stdin.write(frame(i / FPS).tobytes())
enc.stdin.close(); assert enc.wait() == 0; os.remove(OUT + '.wav'); print('wrote', OUT)
