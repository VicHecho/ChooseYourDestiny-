"""Destiny Status promo music v2 (2026-12-08). Original chiptune/synthwave bed, 120 BPM, A minor.
Hits land on the promo's scene cuts: 3.5 (drop), 9.5, 14.5 (breakdown), 20.0 (back in), 25.0 (end stab), 29.0 end.
Usage: python3 music_destiny_status_20261208.py out.wav
"""
import sys, numpy as np, wave

SR = 44100; DUR = 29.0; BEAT = 0.5
N = int(SR * DUR)
L = np.zeros(N); R = np.zeros(N)
rng = np.random.default_rng(8)

def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def env(n, a=.005, d=.1, s=.6, r=.08, hold=None):
    hold = n if hold is None else hold
    t = np.arange(n) / SR
    e = np.where(t < a, t / a, np.maximum(s, 1 - (1 - s) * (t - a) / d))
    rel = np.clip((t - hold / SR) / r, 0, 1); return e * (1 - rel)
def add(sig, t0, pan=0.0, g=1.0):
    i = int(t0 * SR); j = min(N, i + len(sig))
    if i >= N: return
    s = sig[:j - i] * g
    L[i:j] += s * np.sqrt(.5 - pan / 2) * 1.414; R[i:j] += s * np.sqrt(.5 + pan / 2) * 1.414
def lp(x, a):  # one-pole lowpass
    y = np.empty_like(x); acc = 0.0
    for k in range(len(x)): acc += a * (x[k] - acc); y[k] = acc
    return y
def pulse(f, n, duty=.25):
    ph = (np.arange(n) * f / SR) % 1; return np.where(ph < duty, 1.0, -1.0)
def saw(f, n, det=0.0):
    t = np.arange(n) / SR
    return sum(2 * ((t * f * (1 + d)) % 1) - 1 for d in (-det, 0, det)) / 3

# --- instruments
def kick():
    n = int(.35 * SR); t = np.arange(n) / SR
    f = 50 + 110 * np.exp(-t * 28); ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t * 9)
def snare():
    n = int(.22 * SR); t = np.arange(n) / SR
    return (rng.standard_normal(n) * .7 * np.exp(-t * 18) + np.sin(2 * np.pi * 190 * t) * .5 * np.exp(-t * 25))
def hat(open_=False):
    n = int((.18 if open_ else .05) * SR); t = np.arange(n) / SR
    x = rng.standard_normal(n); x = x - lp(x, .35)
    return x * np.exp(-t * (14 if open_ else 70))
def crash():
    n = int(1.6 * SR); t = np.arange(n) / SR
    x = rng.standard_normal(n); x = x - lp(x, .2); return x * np.exp(-t * 2.6) * .6
def bass(m, dur):
    n = int(dur * SR); x = saw(hz(m), n, .004); x = lp(x, .08)
    return x * env(n, .004, .12, .7, .03, n - int(.03 * SR))
def arp(m, dur):
    n = int(dur * SR); return pulse(hz(m), n, .25) * env(n, .002, .08, .35, .02, n - int(.02 * SR))
def lead(m, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    vib = 1 + .006 * np.sin(2 * np.pi * 5.5 * t) * np.clip(t / .15, 0, 1)
    ph = np.cumsum(hz(m) * vib) / SR % 1
    x = np.where(ph < .5, 1.0, -1.0) * .6 + (2 * ph - 1) * .4
    return lp(x, .25) * env(n, .01, .15, .65, .06, n - int(.06 * SR))
def pad(ms, dur):
    n = int(dur * SR); x = sum(saw(hz(m), n, .006) for m in ms) / len(ms)
    return lp(x, .03) * env(n, .25, .4, .8, .4, n - int(.4 * SR))
def riser(t0, t1):
    n = int((t1 - t0) * SR); t = np.arange(n) / SR
    x = rng.standard_normal(n); k = np.linspace(.02, .5, n)
    y = np.empty(n); acc = 0.0
    for i in range(n): acc += k[i] * (x[i] - acc); y[i] = acc
    add(y * (t / t[-1]) ** 2 * .5, t0)

# A minor: Am F C G (one chord per bar = 2 s)
PROG = [(57, [57, 60, 64]), (53, [53, 57, 60]), (48, [55, 60, 64]), (55, [55, 59, 62])]
def chord_at(t): return PROG[int(t // 2) % 4]

# Sections
def full(t): return 3.5 <= t < 14.5 or 20.0 <= t < 25.0
def brk(t): return 14.5 <= t < 20.0

# Pads across whole track (bars), quiet
for b in range(15):
    t0 = b * 2.0
    if t0 >= 25.0: break
    add(pad([m + 12 for m in chord_at(t0)[1]], 2.1), t0, 0, .16)

# Arp: 16ths, chord tones over two octaves
pat = [0, 1, 2, 1, 0, 2, 1, 2]
for i in range(int(25.0 / (BEAT / 4))):
    t = i * BEAT / 4
    if t < 1.0: continue  # arp fades in after the first second
    root, tones = chord_at(t)
    m = tones[pat[i % 8]] + 12 + (12 if (i // 8) % 2 else 0)
    g = .09 if t < 3.5 else (.07 if brk(t) else .11)
    add(arp(m, BEAT / 4 * .9), t, -.35 if i % 2 else .35, g)

riser(1.5, 3.5)

# Drums + bass
for i in range(int(25.0 / (BEAT / 2))):  # 8ths
    t = i * BEAT / 2; beat = i // 2; off = i % 2
    root = chord_at(t)[0] - 12
    if full(t):
        if not off and beat % 1 == 0: add(kick(), t, 0, .95)
        if not off and beat % 2 == 1: add(snare(), t, .05, .45)
        add(hat(open_=off == 1 and beat % 2 == 1), t, .3, .18 if off else .12)
        add(bass(root + (12 if off else 0), BEAT / 2 * .9), t, 0, .42)
    elif brk(t):  # half-time: kick on 1, snare on 3, sustained bass
        if not off and beat % 4 == 0: add(kick(), t, 0, .8)
        if not off and beat % 4 == 2: add(snare(), t, .05, .3)
        if not off and beat % 2 == 0: add(bass(root, BEAT * .95), t, 0, .35)

# Lead melody (beats from 0; notes: (beat, midi, length in beats))
MEL = [(7, 69, 1), (8, 72, 1), (9, 76, 1.5), (10.5, 74, .5), (11, 72, 1), (12, 69, 2),
       (15, 72, .5), (15.5, 74, .5), (16, 76, 1), (17, 79, 1), (18, 76, 1),
       (19, 81, 1.5), (20.5, 79, .5), (21, 76, 1), (22, 74, 1), (23, 72, 1), (24, 74, 1), (25, 71, 2),
       (40, 69, 1), (41, 72, 1), (42, 76, 1), (43, 79, 1), (44, 81, 2), (46, 79, 1), (47, 76, 1), (48, 74, 1), (49, 71, 1)]
for b, m, ln in MEL: add(lead(m, ln * BEAT * .95), b * BEAT, .1, .17)
# breakdown motif, softer and an octave down
for b, m, ln in [(30, 64, 2), (32, 67, 2), (34, 69, 3), (38, 67, 2)]: add(lead(m, ln * BEAT * .95), b * BEAT, -.1, .11)

# Cut hits
for t in (3.5, 9.5, 20.0): add(crash(), t, 0, .7)
add(crash(), 25.0, 0, .9); add(kick(), 25.0, 0, 1.0)
add(pad([57, 64, 69, 72, 76], 3.8), 25.0, 0, .32)
add(bass(45, 3.0), 25.0, 0, .4)
for k, m in enumerate([81, 76, 72, 69]): add(arp(m, .2), 25.0 + .25 * (k + 1), .3 if k % 2 else -.3, .06)

# Master: soft clip, fade out last 1.2 s
mix = np.stack([L, R], 1)
mix = np.tanh(mix * 1.1) / np.tanh(1.1)
t = np.arange(N) / SR
mix *= np.clip((DUR - t) / 1.2, 0, 1)[:, None] * np.clip(t / .05, 0, 1)[:, None]
mix /= np.abs(mix).max() / .89
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype('<i2').tobytes())
print('ok', sys.argv[1])
