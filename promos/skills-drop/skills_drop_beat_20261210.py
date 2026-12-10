"""Original music bed for the skills drop promo (2026-12-10): melodic minor-key pads, bell arps and a lead motif,
plus sparse half-time trap percussion (808, hats with rolls, claps). 140 BPM, 59 s, laid out on the promo's beats.
Fully synthesized here, so no sample licence is needed.
Usage: python3 skills_drop_beat_20261210.py out.wav [seconds=59]"""
import sys, numpy as np, wave

SR = 48000; BPM = 140; B = 60 / BPM; BAR = 4 * B
DUR = float(sys.argv[2]) if len(sys.argv) > 2 else 59.0
N = int(SR * DUR); L = np.zeros(N); R = np.zeros(N)
rng = np.random.default_rng(7)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)

def add(sig, t, pan=0.0, g=1.0):
    i = int(t * SR)
    if i >= N: return
    s = sig[:N - i] * g
    L[i:i + len(s)] += s * np.sqrt(0.5 * (1 - pan)); R[i:i + len(s)] += s * np.sqrt(0.5 * (1 + pan))

def env(n, a, d, s=0.0, rel=0.0):
    e = np.ones(n); na = max(1, int(a * SR)); e[:na] = np.linspace(0, 1, na)
    nd = int(d * SR); x = np.arange(n - na)
    e[na:] = s + (1 - s) * np.exp(-x / max(1, nd))
    if rel: nr = int(rel * SR); e[-nr:] *= np.linspace(1, 0, nr)
    return e

def bell(m, dur=1.6):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    mod = np.sin(2 * np.pi * f * 3.5 * t) * 1.8 * np.exp(-t * 4)
    return np.sin(2 * np.pi * f * t + mod) * env(n, 0.004, 0.45) * 0.5

def pluck(m, dur=0.5):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    s = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t) + 0.12 * np.sin(2 * np.pi * 3 * f * t)
    return s * env(n, 0.003, 0.12) * 0.35

def pad(notes, dur):
    n = int(dur * SR); t = np.arange(n) / SR; s = np.zeros(n)
    for m in notes:
        for det in (-0.12, 0.0, 0.12):
            f = hz(m) * 2 ** (det / 12)
            s += np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t + 0.3)
    s *= 0.6 + 0.4 * np.sin(2 * np.pi * 0.25 * t) ** 2  # slow swell
    e = np.ones(n); a = int(0.6 * SR); r = int(0.8 * SR); e[:a] = np.linspace(0, 1, a); e[-r:] = np.linspace(1, 0, r)
    return s * e * 0.05

def k808(m, dur=1.2):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    fr = f * (1 + 2.5 * np.exp(-t * 40)); ph = 2 * np.cumsum(np.pi * fr) / SR
    s = np.tanh(1.6 * np.sin(ph)) * env(n, 0.002, 0.55, rel=0.05)
    return s * 0.55

def hat(open_=False):
    n = int((0.22 if open_ else 0.05) * SR); x = rng.standard_normal(n)
    x = np.diff(np.diff(np.concatenate([[0, 0], x])))  # steeper high-pass
    return x * env(n, 0.001, 0.07 if open_ else 0.01) * 0.022

def clap():
    n = int(0.3 * SR); x = rng.standard_normal(n); e = np.zeros(n)
    for o in (0, 0.011, 0.022):
        i = int(o * SR); e[i:] += np.exp(-np.arange(n - i) / (0.012 * SR)) * 0.6
    e += 0.5 * np.exp(-np.arange(n) / (0.09 * SR))
    x = np.diff(np.concatenate([[0], x])) * 0.6 + x * 0.4
    return x * e * 0.16

# chords: Cm - Ab - Eb - Bb (i VI III VII), one per bar; roots for the 808
CH = [[60, 63, 67, 70], [56, 60, 63, 67], [55, 58, 63, 67], [58, 62, 65, 70]]
ROOT = [36, 32, 39, 34]
MOTIF = [(0, 75), (0.75, 79), (1.5, 77), (2, 75), (3, 72)]  # beats, midi
bars = int(np.ceil(DUR / BAR))

def drums_on(t):  # promo layout: intro 0-5, sting 38-41 and the end card have no drums
    return 5.0 <= t < 38.0 or 41.0 <= t < 53.5

for b in range(bars):
    t0 = b * BAR; c = CH[b % 4]
    add(pad([m - 12 for m in c[:3]] + [c[3]], BAR + 0.8), t0, 0.0)
    # bell arp, 8ths, up-down over the chord an octave up
    seq = [c[0] + 12, c[1] + 12, c[2] + 12, c[3] + 12, c[2] + 12, c[1] + 12, c[2] + 12, c[3] + 12]
    for i, m in enumerate(seq):
        add(pluck(m), t0 + i * B / 2, pan=0.35 if i % 2 else -0.35, g=0.9 if i % 4 == 0 else 0.65)
        add(pluck(m) * 0.35, t0 + i * B / 2 + 3 * B / 4, pan=-0.6 if i % 2 else 0.6)  # dotted-8th echo
    if b % 2 == 1 and t0 > 4:  # lead motif every other bar
        for beat, m in MOTIF:
            add(bell(m), t0 + beat * B, pan=0.1, g=0.55)
    # trap drums, half-time feel
    for st in range(16):
        t = t0 + st * B / 4
        if not drums_on(t): continue
        if st in (0, 10) or (st == 7 and b % 2):  # 808 hits
            add(k808(ROOT[b % 4], 1.0 if st else 1.4), t, g=0.9)
        if st == 8: add(clap(), t, pan=0.05)
        if st % 4 == 0: add(hat(), t, pan=0.2, g=1.0 if st % 8 == 0 else 0.75)
        if b % 8 == 7 and st in (13, 14, 15):  # sparse roll at the end of every 4th bar
            for r in range(2): add(hat(), t + r * B / 8, pan=0.25, g=0.55 + 0.1 * r)
        if b % 4 == 1 and st == 6: add(hat(True), t, pan=-0.3, g=0.8)

# sting accent at 38 s and end chime at 54 s
for tt in (38.0, 54.0):
    for i, m in enumerate([72, 75, 79, 84]): add(bell(m, 3.0), tt + i * 0.06, pan=(-0.3 + 0.2 * i), g=0.6)

# light stereo room: short multi-tap delay
for d, g in ((0.031, 0.18), (0.047, 0.14), (0.071, 0.1)):
    k = int(d * SR); L[k:] += R[:-k] * g; R[k:] += L[:-k] * g
fade = int(2.5 * SR); L[-fade:] *= np.linspace(1, 0, fade); R[-fade:] *= np.linspace(1, 0, fade)
fi = int(0.3 * SR); L[:fi] *= np.linspace(0, 1, fi); R[:fi] *= np.linspace(0, 1, fi)
pk = max(np.abs(L).max(), np.abs(R).max()); st = np.stack([L, R], 1) / pk * 0.89
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype('<i2').tobytes())
print('wrote', sys.argv[1], DUR, 's')
