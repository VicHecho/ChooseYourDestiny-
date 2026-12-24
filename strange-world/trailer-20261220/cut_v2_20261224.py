#!/usr/bin/env python3
"""A Strange World · trailer v2, 54-second cut · 2026-12-24

Vic on v1: two minutes is too long for what we have. This one is under a minute, one idea per shot, with words on screen, cut to
the reworked theme (cue 06). Every cut is on a bar or a beat, and the three lightning strikes land on the three thuds.

  python3 cut_v2_20261224.py RENDERS_DIR V2_DIR THEME.wav OUT.mp4 [--same-picture EARLIER.mp4]
RENDERS_DIR: the v1 shots (01b.mp4 ... 18.mp4). V2_DIR: cabin.mp4, silhouette.mp4, lean.mp4, host.png
"""
import sys, os, math, subprocess, wave
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.signal import butter, sosfilt
R, V, THEME, OUT = sys.argv[1:5]; W, H, FPS, DUR = 1920, 1080, 24, 54.0; BEAT = 60 / 85; BAR = 4 * BEAT; bt = lambda b, k=0: b * BAR + k * BEAT
font = lambda n, s: ImageFont.truetype(str(next(Path('/usr/share/fonts').rglob(n))), s)


class Clip:
    def __init__(s, p): s.c = cv2.VideoCapture(p); s.i = -1; s.n = int(s.c.get(7)); s.fr = None; assert s.n > 0, p
    def get(s, k):
        k = max(0, min(k, s.n - 1))
        if k < s.i: s.c.set(1, k); s.i = k - 1
        while s.i < k:
            ok, f = s.c.read(); s.i += 1
            if ok: s.fr = f
        f = cv2.cvtColor(s.fr, cv2.COLOR_BGR2RGB); return (cv2.resize(f, (W, H), interpolation=cv2.INTER_LANCZOS4) if f.shape[1] != W else f).astype(np.float32) / 255


C = {}
def clip(name): 
    if name not in C: C[name] = Clip(os.path.join(V if name in ('cabin', 'silhouette', 'lean') else R, name + '.mp4'))
    return C[name]
HOST = cv2.cvtColor(cv2.imread(os.path.join(V, 'host.png')), cv2.COLOR_BGR2RGB).astype(np.float32) / 255
def host(z, cx=0.5, cy=0.42):                                       # slow push on the portrait, until his real shot is rendered
    h, w = HOST.shape[:2]; ww, hh = w / z, h / z; x, y = (w - ww) * cx, (h - hh) * cy; M = np.float32([[W / ww, 0, -x * W / ww], [0, H / hh, -y * H / hh]]); return cv2.warpAffine(HOST, M, (W, H), flags=cv2.INTER_CUBIC)
ease = lambda x: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, x)))
src = lambda name, s0, gain=1.0: (lambda u: clip(name).get(int(round((s0 + u) * FPS))) * gain)
black = lambda u: np.zeros((H, W, 3), np.float32)
def appears(u): a, b = clip('07a').get(int((1.6 + u) * FPS)), clip('07b').get(int((1.6 + u) * FPS)); w = ease((u - 1.1) / 2.6); return a * (1 - w) + b * w
SHOTS = [(0.0, bt(0, 1), black), (bt(0, 1), bt(1), src('13b', 0.2)),                                      # the old recording, a lantern
         (bt(1), bt(3), src('02', 0.0)), (bt(3), bt(5), src('silhouette', 0.6)),
         (bt(5), bt(5, 3), src('cabin', 1.31, 1.25)), (bt(5, 3), bt(6, 1), src('cabin', 4.56, 1.25)), (bt(6, 1), bt(6, 1) + 1.42, src('cabin', 7.42, 1.25)), (bt(6, 1) + 1.42, bt(7), black),
         (bt(7), bt(9), appears), (bt(9), bt(10), src('lean', 1.7)), (bt(10), bt(11), src('10', 1.4)), (bt(11), bt(12), src('11', 2.8)),
         (bt(12), bt(14), lambda u: host(1.0 + 0.035 * u) * ease(u / 0.9)),
         (bt(14), bt(14, 1), src('04b', 0.8)), (bt(14, 1), bt(14, 2), src('13c', 0.6)), (bt(14, 2), bt(14, 3), src('cabin', 4.60, 1.25)), (bt(14, 3), bt(15), src('lean', 5.6)),
         (bt(15), bt(15, 1), src('12a', 0.7)), (bt(15, 1), bt(15, 2), src('13d', 0.8)), (bt(15, 2), bt(15, 3), lambda u: host(1.9 + 0.1 * u, 0.5, 0.10)), (bt(15, 3), bt(15, 3.75), src('cabin', 7.44, 1.3)), (bt(15, 3.75), bt(16), black)]
#        in, out, lines                                       words on screen. Placeholders until Vic puts them in his own words
WORDS = [(bt(1) + 0.55, bt(3) - 0.45, ['In the 1930s, people across the South', 'told what they had seen.']), (bt(3) + 0.8, bt(5) - 0.7, ['Someone wrote it down.']), (bt(5) + 0.7, bt(6, 1) + 1.1, ['She started to climb the wall.']),
         (bt(7) + 1.0, bt(9) - 0.4, ['What would you ask for,', 'if someone was waiting?']), (bt(12) + 1.6, bt(14) - 0.35, ['Decide for yourself.'])]


def spaced(d, xy, s, f, fill, tr):
    w = sum(d.textlength(c, font=f) for c in s) + tr * (len(s) - 1); x = xy[0] - w / 2
    for c in s: d.text((x, xy[1]), c, font=f, fill=fill, anchor='ls'); x += d.textlength(c, font=f) + tr
    return w
def words_layer(lines):
    im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im); f = font('Cardo-Regular.ttf', 62); y = 930 - 78 * (len(lines) - 1)
    for l in lines: d.text((W / 2, y), l, font=f, fill=255, anchor='ms'); y += 78
    a = np.asarray(im, np.float32) / 255; sh = np.asarray(im.filter(ImageFilter.GaussianBlur(16)), np.float32) / 255; return a[..., None], np.clip(sh * 2.2, 0, 0.75)[..., None]
LAYERS = [words_layer(l) for _, _, l in WORDS]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); glow = np.exp(-(((xx - W / 2) / 620) ** 2 + ((yy - H / 2) / 330) ** 2))[..., None] * np.array([0.050, 0.052, 0.085], np.float32)
def card(kind):
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); ink = (236, 228, 208)
    if kind == 'title': w = spaced(d, (W / 2, 560), 'A STRANGE WORLD', font('Cardo-Regular.ttf', 128), ink, 16); d.line([(W / 2 - 280, 612), (W / 2 + 280, 612)], fill=(120, 112, 96), width=2)
    else:
        spaced(d, (W / 2, 500), 'CHOOSE YOUR DESTINY', font('AnonymousPro-Bold.ttf', 66), ink, 14); d.text((W / 2, 590), 'Coming soon', font=font('CrimsonText-Italic.ttf', 58), fill=(206, 196, 172), anchor='ms'); d.text((W / 2, 672), 'chooseyourdestiny.us', font=font('AnonymousPro-Regular.ttf', 32), fill=(150, 144, 130), anchor='ms')
        for k, l in enumerate(('Inspired by testimony collected by Harry M. Hyatt,', 'Hoodoo-Conjuration-Witchcraft-Rootwork, Vol. 1. Retold in our own words.')): d.text((W / 2, 960 + 34 * k), l, font=font('AnonymousPro-Regular.ttf', 24), fill=(120, 116, 106), anchor='ms')
    return np.asarray(im, np.float32) / 255
TITLE, BRAND = card('title'), card('brand'); T0, T1 = bt(16), bt(16) + 4.3; rng = np.random.default_rng(6); GR = [cv2.GaussianBlur(rng.standard_normal((H, W, 1)).astype(np.float32), (0, 0), 0.8)[..., None] * 0.020 for _ in range(12)]


def frame(t):
    if t >= T0:
        a = min(1, 0.35 + (t - T0) / 0.5) if t < T1 else 1; f = glow * (1.6 if t - T0 < 0.12 else 1.0) + (TITLE * a * (1 - ease((t - T1 + 0.7) / 0.7)) if t < T1 else BRAND * ease((t - T1) / 0.9)); f = f * (1 - ease((t - DUR + 1.1) / 1.0))
    else:
        f = next(fn(t - a) for a, b, fn in SHOTS if a <= t < b); f = np.clip(f, 0, 1) ** (1 / 1.10)
    for (a, b, _), (ink, sh) in zip(WORDS, LAYERS):
        if a <= t < b: k = ease((t - a) / 0.45) * ease((b - t) / 0.4); f = f * (1 - sh * k); f = f * (1 - ink * k) + ink * k * np.array([0.95, 0.92, 0.84], np.float32)
    return (np.clip(f + GR[int(t * FPS) % 12] * (0.6 + 0.4 * (t < T0)), 0, 1) * 255 + 0.5).astype(np.uint8)


# ---- weather for the wall, under the music: rain, and thunder just behind each strike
SR = 48000; w = wave.open(THEME); m = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).astype(float) / 32768; n = len(m); fx = np.zeros((n, 2)); r = np.random.default_rng(8); bpf = lambda x, a, b: sosfilt(butter(2, [a, b], btype='band', fs=SR, output='sos'), x)
a, b = int((bt(5) - 0.3) * SR), int((bt(7) + 0.3) * SR); env = np.ones(b - a); k = int(0.4 * SR); env[:k] = np.linspace(0, 1, k); env[-k:] = np.linspace(1, 0, k)
for c in (0, 1): fx[a:b, c] += bpf(r.standard_normal(b - a), 900, 7000) * env * 0.030
def thunder(t0, g):
    N = int(3.2 * SR); t = np.arange(N) / SR; roll = bpf(r.standard_normal(N), 35, 150) * np.exp(-t / 0.9) * (1 + 0.7 * np.interp(t * 9, np.arange(40), r.standard_normal(40))) * 1.9 + bpf(r.standard_normal(N), 300, 2600) * np.exp(-t / 0.10) * 0.35; s = int(t0 * SR); e = min(n, s + N)
    for c in (0, 1): fx[s:e, c] += np.roll(roll, c * 700)[:e - s] * np.clip(t[:e - s] / 0.01, 0, 1) * g
for t0, g in ((bt(5) + 0.10, 0.30), (bt(5, 3) + 0.08, 0.24), (bt(6, 1) + 0.05, 0.36), (bt(14, 2) + 0.03, 0.14), (bt(15, 3) + 0.03, 0.18)): thunder(t0, g)
mix = m * 0.93 + fx; mix = np.tanh(mix * 1.02) / 1.02; ww = wave.open(OUT + '.wav', 'wb'); ww.setnchannels(2); ww.setsampwidth(2); ww.setframerate(SR); ww.writeframes((np.clip(mix, -0.98, 0.98) * 32767).astype('<i2').tobytes()); ww.close()
if '--same-picture' in sys.argv:                                     # only the music changed: reuse the picture of an earlier cut
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', sys.argv[sys.argv.index('--same-picture') + 1], '-i', OUT + '.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-t', str(DUR), OUT], check=True); os.remove(OUT + '.wav'); print('wrote', OUT); sys.exit()
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-i', OUT + '.wav', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-t', str(DUR), OUT], stdin=subprocess.PIPE)
for i in range(int(DUR * FPS)): enc.stdin.write(frame(i / FPS).tobytes())
enc.stdin.close(); assert enc.wait() == 0; os.remove(OUT + '.wav'); print('wrote', OUT)
