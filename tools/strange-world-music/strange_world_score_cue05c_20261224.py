#!/usr/bin/env python3
"""A Strange World · score cue 05c (cue 05b sparse, with other instruments) · 2026-12-24

Vic, Dec 24, 2026, about cue 05b with the sparse drums: "2 is much better. I still want to hear a different instrument for the
drums and also the synth. If it doesn't work we can fall back on this one."
Every note, every hit, the speed and every other part stay as they are in cue 05b. Only two things can change:
  --lead saw       the cue 05b synth          --drums kit      the cue 05b drum kit
  --lead glass     a glassy FM bell-synth     --drums field    real big skin drum, tenor drums and marching snare (VSCO 2 CE, CC0)
  --lead whistle   a pure, eerie whistle      --drums machine  an 1980s electronic drum machine, made in code
The field drums need --vsco DIR (the VSCO-2-CE checkout). Notes on cue 05b follow.

A Strange World · score cue 05b (cue 05, reworked slightly) · 2026-12-24

Vic, Dec 24, 2026: "Start with our current theme and rework it slightly. Tweak the drums and the intro is too long imo."
Same tune, same sounds, same key and speed as cue 05. Two changes:
  1. No intro. The first hit and the hook land together at 0.0 s (it was 2.8 s). The full band is in at 11.3 s (it was 45.2 s).
     The whole cue is 58 s instead of 120, so it fits the short trailer.
  2. The drums. The opening kick and low tom sound now: in cue 05 a rounding slip silenced them. Every hit is tighter. Two patterns:
       --beat steady   kick on 1 and the big snare on 3 of every bar, toms only at the ends of phrases
       --beat sparse   the cue 05 pattern, tightened

   0.0 - 11.3 s   the hook over bass; arpeggio and choir join at 5.6 s     (bars 0-3)
  11.3 - 33.9 s   everything                                               (bars 4-11)
  33.9 - 39.5 s   a short breath, almost no drums                          (bars 12-13)
  39.5 - 50.8 s   everything, the hook doubled an octave down, the climb   (bars 14-17)
  50.8 - 58.0 s   the last hit and one unresolved chord

Usage:  python3 strange_world_score_cue05b_20261224.py OUT.wav [--beat steady|sparse] [--samples DIR] [--stems]
Needs:  numpy, scipy, ffmpeg. The CC0 sample pack (samples-cc0-20261220/) is the same one cue 05 uses.
"""
import sys, wave, json, os, subprocess
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

SR = 48000
BPM = 85.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT
E8 = BEAT / 2
S16 = BEAT / 4
DUR = 58.0
N = int((DUR + 8.0) * SR)
SB, SBRK, S3, S4 = 4 * BAR, 12 * BAR, 14 * BAR, 18 * BAR   # 11.29 s, 33.88 s, 39.53 s, 50.82 s
rng = np.random.default_rng(1986)

dry = np.zeros((2, N))
snd = np.zeros((2, N))                         # reverb send
STEMS = {}
opt = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
BEATS = opt('--beat', 'sparse')
LEAD, DRUMS = opt('--lead', 'saw'), opt('--drums', 'kit')


# ---------------------------------------------------------------- helpers
def hz(name):
    semis = {'C': 0, 'C#': 1, 'D': 2, 'D#': 3, 'E': 4, 'F': 5, 'F#': 6, 'G': 7, 'G#': 8, 'A': 9, 'A#': 10, 'Bb': 10, 'B': 11}
    return 440.0 * 2 ** ((12 * (int(name[-1]) + 1) + semis[name[:-1]] - 69) / 12)


def add(xl, t0, pan=0.0, gain=1.0, send=0.3, xr=None, stem='misc', dry_gain=1.0):
    s = int(round(t0 * SR))
    if s >= N or s < 0:
        return
    e = min(N, s + len(xl))
    if xr is None:
        l = xl[:e - s] * gain * np.sqrt(0.5 * (1 - pan)); r = xl[:e - s] * gain * np.sqrt(0.5 * (1 + pan))
    else:
        l = xl[:e - s] * gain; r = xr[:e - s] * gain
    dry[0, s:e] += l * dry_gain; dry[1, s:e] += r * dry_gain
    snd[0, s:e] += l * send; snd[1, s:e] += r * send
    STEMS.setdefault(stem, np.zeros(N, dtype=np.float32))[s:e] += ((l + r) * 0.5 * dry_gain).astype(np.float32)


def ramp(n, a, r, hold=1.0):
    e = np.full(n, hold)
    na = min(n, int(a * SR)); nr = min(n, int(r * SR))
    if na > 0:
        e[:na] *= 0.5 - 0.5 * np.cos(np.pi * np.arange(na) / na)
    if nr > 0:
        e[n - nr:] *= 0.5 + 0.5 * np.cos(np.pi * np.arange(nr) / nr)
    return e


def lp(x, fc, order=4):
    return sosfilt(butter(order, min(fc, SR * 0.45), fs=SR, output='sos'), x)


def hp(x, fc, order=2):
    return sosfilt(butter(order, fc, btype='high', fs=SR, output='sos'), x)


def bp(x, f0, q, order=2):
    return sosfilt(butter(order, [f0 * (1 - 0.5 / q), f0 * (1 + 0.5 / q)], btype='band', fs=SR, output='sos'), x)


def saw(f, n, phase0=0.0):
    """Band-limited (polyBLEP) sawtooth; f in Hz, a number or an array."""
    dt = (np.full(n, float(f)) if np.isscalar(f) else np.asarray(f[:n], dtype=float)) / SR
    ph = (phase0 + np.cumsum(dt)) % 1.0
    y = 2 * ph - 1
    m = ph < dt; t = ph[m] / dt[m]; y[m] -= (t + t - t * t - 1)
    m = ph > 1 - dt; t = (ph[m] - 1) / dt[m]; y[m] -= (t * t + t + t + 1)
    return y


def chorus(x, base_ms, depth_ms, rate, phase=0.0, mix=0.5):
    n = len(x); i = np.arange(n)
    d = (base_ms + depth_ms * np.sin(2 * np.pi * rate * i / SR + phase)) * SR / 1000.0
    return (1 - mix) * x + mix * np.interp(i - d, i, x, left=0.0)


def curve(n, pts):
    ts = np.array([p[0] for p in pts]) * SR; vs = np.array([p[1] for p in pts])
    return np.interp(np.arange(n), ts, vs)


# ---------------------------------------------------------------- pitched instruments
def pad(notes, dur, a=1.5, r=2.5, dark=450, bright=1500, opening=((0, 0.3),), det=(-9, 0, 8)):
    n = int((dur + r) * SR)
    x = np.zeros(n)
    for nm in notes:
        for c in det:
            x += saw(hz(nm) * 2 ** (c / 1200), n, rng.random())
    x /= np.sqrt(len(notes) * len(det))
    o = curve(n, list(opening) if len(opening) > 1 else [(0, opening[0][1]), (dur + r, opening[0][1])])
    y = ((1 - o) * lp(x, dark) + o * lp(x, bright)) * ramp(n, a, r)
    return chorus(y, 11, 3.0, 0.47, 0.0), chorus(y, 14, 3.5, 0.61, 1.7)


def bass(f, dur, bright=1.0):
    n = int(dur * SR); t = np.arange(n) / SR
    x = 0.15 * np.sin(2 * np.pi * f * t)
    for k in range(1, int(min(30, 5200 // f)) + 1):
        x += (1.0 / k ** 0.85) * np.exp(-t * (0.9 + 2.3 * (k - 1) ** 1.15 / bright)) * np.sin(2 * np.pi * k * f * t + 0.3 * k)
    x *= ramp(n, 0.006, 0.05) * (0.75 + 0.25 * np.exp(-t * 6))
    return np.tanh(1.3 * x) / 1.3


def pluck(f, dur=1.1, duty=0.32, bright=1.0):
    n = int(dur * SR); t = np.arange(n) / SR
    x = np.zeros(n)
    for k in range(1, int(min(36, 9000 // f)) + 1):
        x += (2 / (k * np.pi)) * np.sin(np.pi * k * duty) * np.exp(-t * (2.6 + 1.5 * (k - 1) / bright)) * np.sin(2 * np.pi * k * f * t)
    return x * ramp(n, 0.004, 0.08)


def choir(notes, dur, a=2.5, r=3.0):
    n = int((dur + r) * SR); t = np.arange(n) / SR
    x = np.zeros(n)
    for nm in notes:
        for c in (-14, -6, 0, 5, 13):
            vib = (c + 11 * np.minimum(1, t / 2.0) * np.sin(2 * np.pi * (4.7 + 0.6 * rng.random()) * t + 6.28 * rng.random())) / 1200
            x += saw(hz(nm) * 2 ** vib, n, rng.random())
    x /= np.sqrt(len(notes) * 5)
    y = 1.0 * bp(x, 520, 4) + 0.7 * bp(x, 950, 5) + 0.22 * bp(x, 2700, 7)
    y = lp(y, 5200, 2) * ramp(n, a, r)
    return chorus(y, 9, 2.5, 0.38, 0.5), chorus(y, 13, 3.0, 0.52, 2.3)


def bell(f, dur=2.2):
    n = int(dur * SR); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) * np.exp(-t * 2.2) + 0.45 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-t * 3.6) \
        + 0.2 * np.sin(2 * np.pi * 5.4 * f * t) * np.exp(-t * 6.0)
    return x * ramp(n, 0.01, 0.1)


def heartbeat():
    def thump(f0, f1, tau, n):
        t = np.arange(n) / SR
        f = f1 + (f0 - f1) * np.exp(-t / 0.03)
        body = np.tanh(2.2 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-t / tau)
        knock = bp(rng.standard_normal(n), 240, 1.4) * np.exp(-t / 0.022) * 0.9
        return (body + knock) * ramp(n, 0.004, 0.03)
    n = int(0.55 * SR); x = np.zeros(n)
    a = thump(68, 44, 0.07, int(0.3 * SR)); b = thump(76, 50, 0.055, int(0.3 * SR))
    x[:len(a)] += a
    s = int(0.19 * SR); x[s:s + len(b)] += 0.62 * b[:n - s]
    return lp(x, 520, 2)


def swell(notes, rise, fall=0.5):
    n = int((rise + fall) * SR); t = np.arange(n) / SR
    x = np.zeros(n)
    for nm in notes:
        for c in (-11, 0, 9):
            x += saw(hz(nm) * 2 ** (c / 1200), n, rng.random())
    x /= np.sqrt(len(notes) * 3)
    o = np.clip(t / rise, 0, 1) ** 2
    y = ((1 - o) * lp(x, 500) + o * lp(x, 2600)) * np.where(t < rise, (t / rise) ** 2.2, 0.5 + 0.5 * np.cos(np.pi * np.clip((t - rise) / fall, 0, 1)))
    return chorus(y, 10, 3, 0.9, 0.0), chorus(y, 12, 3, 1.1, 2.0)


def riser(dur, f0='E3'):
    n = int(dur * SR); t = np.arange(n) / SR
    noise = rng.standard_normal(n); x = np.zeros(n)
    centers = np.geomspace(320, 3800, 9)
    for i, fc in enumerate(centers):
        x += bp(noise, fc, 5) * np.exp(-0.5 * ((t - dur * (i + 0.5) / len(centers)) / (dur / len(centers) * 1.1)) ** 2)
    f = hz(f0) * 2 ** (t / dur)
    g = np.zeros(n)
    for c in (-12, 0, 10):
        g += saw(f * 2 ** (c / 1200), n, rng.random())
    y = (0.55 * x + 0.8 * lp(g / np.sqrt(3), 1400)) * (t / dur) ** 1.6 * ramp(n, 0.5, 0.25)
    return chorus(y, 10, 3, 0.31, 0.0), chorus(y, 13, 3, 0.43, 1.2)


def air(dur):
    n = int(dur * SR); t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 7200, 2.2) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.23 * t)) * (0.75 + 0.25 * np.sin(2 * np.pi * 3.1 * t))
    return x * ramp(n, min(3.0, dur / 3), min(3.5, dur / 3))


def lead(notes, bright=2800):
    """Melody voice: two detuned saws and a sub, gliding between notes, with a slow vibrato. notes = [(name or None, beats)]."""
    total = sum(b for _, b in notes) * BEAT
    n = int((total + 0.7) * SR); t = np.arange(n) / SR
    f = np.full(n, 440.0); amp = np.zeros(n)
    pos, prev = 0.0, None
    for name, beats in notes:
        a, b = int(pos * SR), int((pos + beats * BEAT) * SR)
        if name is None:
            prev = None
        else:
            tgt = hz(name); tt = t[a:b] - pos
            f[a:b] = tgt if prev is None else tgt + (prev - tgt) * np.exp(-tt / 0.028)
            e = 0.82 + 0.18 * np.exp(-tt / 0.45)
            na = int(0.03 * SR); e[:na] *= np.linspace(0.0 if prev is None else 0.45, 1, na)
            nt = int(0.045 * SR); e[-nt:] *= np.linspace(1, 0.6, nt)
            amp[a:b] = e; prev = tgt
        pos += beats * BEAT
    a = int(pos * SR); rel = int(0.55 * SR)
    f[a:] = f[a - 1]; amp[a:a + rel] = amp[a - 1] * np.linspace(1, 0, rel) ** 2
    if LEAD != 'saw':
        ph0 = [rng.random() for _ in range(3)]                   # use up the same random numbers, so every other part stays identical
        return (glass if LEAD == 'glass' else whistle)(f, amp, t, n, notes, bright)
    f = f * 2 ** (7.0 * np.sin(2 * np.pi * 5.3 * t) / 1200)
    x = saw(f * 2 ** (-6 / 1200), n, rng.random()) + saw(f * 2 ** (7 / 1200), n, rng.random()) + 0.45 * saw(f / 2, n, rng.random())
    y = lp(x / 2.2, bright) * lp(amp, 40, 1)
    return chorus(y, 8, 2.2, 0.7, 0.0), chorus(y, 11, 2.6, 0.85, 1.9)


G_LEAD = {'saw': 1.0, 'glass': 1.084, 'whistle': 0.724}              # set by measuring, so the tune sits as loud as it did


def since_note(notes, n):
    """Seconds since the current note began, and how long it lasts."""
    age = np.full(n, 9.0); pos = 0.0
    for name, beats in notes:
        a = int(pos * SR)
        if name is not None:
            age[a:] = np.arange(n - a) / SR
        pos += beats * BEAT
    return age


def glass(f, amp, t, n, notes, bright):
    """Glassy digital synth: two FM pairs a hair apart. Each note is struck like a small bell, then holds and softens."""
    age = since_note(notes, n); k = bright / 3400
    out = []
    for cents, seed in ((-4, 0.0), (4, 1.3)):
        p = 2 * np.pi * np.cumsum(f * 2 ** ((cents + 4.0 * np.sin(2 * np.pi * 4.6 * t + seed) * np.minimum(1, age / 0.6)) / 1200)) / SR
        body = np.sin(p + (0.55 + 1.5 * k * np.exp(-age / 0.28)) * np.sin(2 * p)) + 0.35 * np.sin(p / 2 + 0.6 * np.sin(p / 2))
        ring = np.exp(-age / 0.16) * np.sin(p + 1.1 * k * np.sin(7 * p)) * 0.5 + 0.22 * k * np.exp(-age / 0.09) * np.sin(3.98 * p)
        out.append((body * (0.62 + 0.38 * np.exp(-age / 0.5)) + ring) * lp(amp, 60, 1) * 0.5 * G_LEAD['glass'])
    return chorus(out[0], 8, 1.6, 0.6, 0.0, 0.4), chorus(out[1], 11, 1.9, 0.73, 1.9, 0.4)


def whistle(f, amp, t, n, notes, bright):
    """An eerie whistle: almost a pure tone, sliding slowly between notes, trembling more the longer it holds, with breath in it."""
    age = since_note(notes, n); r_ = np.random.default_rng(77)
    slide = np.exp(sosfilt(butter(1, 5.5, fs=SR, output='sos'), np.log(f) - np.log(f[0])) + np.log(f[0]))
    trem = np.clip((age - 0.12) / 0.5, 0, 1)
    g = slide * 2 ** ((26 * trem * np.sin(2 * np.pi * 5.6 * t)) / 1200)
    p = 2 * np.pi * np.cumsum(g) / SR
    breath = lp(r_.standard_normal(n), 170, 2); breath /= np.std(breath)
    x = np.sin(p) + 0.16 * np.sin(2 * p + 0.4) + 0.07 * np.sin(3 * p) + 0.30 * np.sin(p / 2) + 0.10 * breath * np.sin(p + 0.7)
    x *= (1 + 0.10 * trem * np.sin(2 * np.pi * 5.6 * t + 1.0)) * lp(amp, 16, 1) * 0.6 * G_LEAD['whistle']
    return chorus(x, 9, 1.2, 0.5, 0.0, 0.3), chorus(x, 14, 1.4, 0.62, 2.0, 0.3)


def stab(notes, dur=0.5):
    """Synth-brass stab: a chord of saws whose filter snaps shut."""
    n = int((dur + 0.3) * SR); t = np.arange(n) / SR
    x = np.zeros(n)
    for nm in notes:
        for c in (-10, 0, 9):
            x += saw(hz(nm) * 2 ** (c / 1200), n, rng.random())
    x /= np.sqrt(len(notes) * 3)
    o = np.exp(-t / 0.10)
    y = (o * lp(x, 5200) + (1 - o) * lp(x, 900)) * np.exp(-t / 0.33) * ramp(n, 0.004, 0.15)
    return chorus(y, 9, 2.5, 0.8, 0.0), chorus(y, 12, 3.0, 1.0, 1.9)


# ---------------------------------------------------------------- form and harmony
VOICE = {'Am': ['A2', 'E3', 'A3', 'C4', 'E4'], 'F': ['A2', 'F3', 'A3', 'C4', 'F4'], 'Dm': ['A2', 'D3', 'A3', 'D4', 'F4'],
         'E': ['G#2', 'E3', 'B3', 'D4', 'E4'], 'E7b9': ['G#2', 'E3', 'B3', 'D4', 'F4']}
ROOT = {'Am': 'A1', 'F': 'F1', 'Dm': 'D2', 'E': 'E2', 'E7b9': 'E2'}
ARP = {'Am': (['A3', 'C4', 'E4', 'A4', 'C5', 'A4', 'E4', 'C4'], ['A3', 'E4', 'A4', 'B4', 'C5', 'B4', 'A4', 'E4']),
       'F': (['A3', 'C4', 'F4', 'A4', 'C5', 'A4', 'F4', 'C4'], ['A3', 'C4', 'F4', 'B4', 'C5', 'A4', 'F4', 'C4']),
       'Dm': (['A3', 'D4', 'F4', 'A4', 'D5', 'A4', 'F4', 'D4'], ['A3', 'D4', 'F4', 'A4', 'E5', 'D5', 'A4', 'F4']),
       'E': (['G#3', 'B3', 'E4', 'G#4', 'B4', 'G#4', 'E4', 'B3'], ['G#3', 'B3', 'D4', 'F4', 'G#4', 'F4', 'D4', 'B3']),
       'E7b9': (['G#3', 'B3', 'D4', 'F4', 'G#4', 'F4', 'D4', 'B3'], ['B3', 'D4', 'F4', 'G#4', 'B4', 'D5', 'F5', 'G#5'])}
CHOIR = {'Am': ['E5', 'A5'], 'F': ['F5', 'A5'], 'Dm': ['F5', 'A5'], 'E': ['E5', 'G#5', 'B5'], 'E7b9': ['E5', 'G#5', 'B5']}
STAB = {'Am': ['A3', 'E4', 'A4', 'C5'], 'F': ['F3', 'C4', 'F4', 'A4'], 'Dm': ['D3', 'A3', 'D4', 'F4'], 'E': ['E3', 'B3', 'E4', 'G#4'], 'E7b9': ['E3', 'B3', 'D4', 'F4', 'G#4']}
#          (first bar, bars, chord)
BLOCKS = [(0, 2, 'Am'), (2, 2, 'F'),                                                     # straight in
          (4, 2, 'Am'), (6, 2, 'F'), (8, 2, 'Dm'), (10, 2, 'E'),                         # everything
          (12, 1, 'Dm'), (13, 1, 'E7b9'),                                                # a breath
          (14, 2, 'Am'), (16, 2, 'E7b9')]                                                # everything, and the climb
CH = {b0 + i: c for b0, nb, c in BLOCKS for i in range(nb)}
SECOND = {b0 + 1 for b0, nb, c in BLOCKS if nb == 2}
bt = lambda b: b * BAR                                           # start time of a bar
st = lambda b, i: b * BAR + i * S16                              # time of sixteenth-note step i (0-15) in bar b
brk = lambda b: 12 <= b < 14


def lvl(b):
    """Overall intensity by bar."""
    if b < 4:
        return 0.92 + 0.02 * b
    if b < 12:
        return 1.0 + 0.01 * (b - 4)
    if b < 14:
        return 0.70
    return 1.10 + 0.03 * (b - 14)

FIRST = {b0 for b0, nb, c in BLOCKS if nb == 2}                  # first bar of each two-bar chord block


def kick_steps(b):
    """Where the downbeat thud falls (step, strength). The bass ducks on these steps."""
    if brk(b):
        return [(0, 0.9)] if b == 12 else []
    if BEATS == 'steady' or b >= 4:
        return [(0, 1.0)]
    return [(0, 1.0)] if b in FIRST else []

# ---------------------------------------------------------------- pads and choir, one per chord block
for b0, nb, c in BLOCKS:
    o0 = 0.32 if b0 < 4 else (0.18 if brk(b0) else 0.45 + 0.012 * b0); o1 = o0 + 0.05 * nb
    hard = b0 in (0, 4, 14)                                         # these two arrive with a hit, so no fade-in
    l, r = pad(VOICE[c], nb * BAR, a=0.05 if hard else 0.6, r=1.3, dark=650, bright=2600, opening=((0, min(o0, 0.85)), (nb * BAR + 1.3, min(o1, 0.9))))
    add(l, bt(b0) - (0.0 if hard else 0.2), gain=0.25 * lvl(b0), send=0.5, xr=r, stem='pad')
    if b0 >= 2:
        g = 0.20 if b0 < 4 else (0.16 if brk(b0) else (0.30 if b0 < 12 else 0.42))
        l, r = choir(CHOIR[c], nb * BAR - 0.2, a=1.6, r=1.8)
        add(l, bt(b0) - 0.35, gain=g * (1.25 if b0 >= 16 else 1.0), send=1.0, xr=r, stem='choir')

# ---------------------------------------------------------------- bass: sixteenth notes, the octave on every third one
_bc = {}
for b in range(0, 18):
    root = hz(ROOT[CH[b]]); ks = {i for i, _ in kick_steps(b)}
    bright = round(1.0 + 0.02 * b + (0.3 if b >= 4 else 0.0) - (0.3 if brk(b) else 0.0), 2)
    for i in range(16):
        if brk(b) and i % 2:
            continue                                             # the breakdown keeps only the eighth notes
        f = root * (2.0 if i % 4 == 2 else 1.0)
        g = 0.27 * lvl(b) * (1.15 if i % 4 == 0 else (0.95 if i % 4 == 2 else 0.78))
        if i in ks:
            g *= 0.6                                             # make room for the kick
        key = (round(f, 2), bright)
        if key not in _bc:
            _bc[key] = bass(f, S16 * 0.95, bright=bright)
        add(_bc[key], st(b, i), gain=g, send=0.06, stem='bass')

# ---------------------------------------------------------------- arpeggio (from bar 5; alone in the breakdown)
ECHO = 3 * E8 / 2
for b in range(2, 18):
    pat = ARP[CH[b]][1 if (b in SECOND or b == 13) else 0]
    for i, nm in enumerate(pat):
        t0 = bt(b) + i * E8
        g = 0.30 * (1.0 if i % 2 == 0 else 0.85) * (1.0 if brk(b) else (0.8 if b >= 4 else 0.85) * lvl(b))
        if b in (13, 17):
            g *= 0.9 + 0.5 * i / 7
        v = pluck(hz(nm), 1.1, bright=1.3 + 0.04 * b)
        pan = -0.35 if i % 2 == 0 else 0.35
        add(v, t0, pan=pan, gain=g, send=0.55, stem='arp')
        for k in (1, 2, 3):
            if t0 + k * ECHO < S4 + 1.6:
                add(lp(v, 2600 / k), t0 + k * ECHO, pan=-pan if k % 2 else pan, gain=g * 0.38 ** k, send=0.9, stem='arp')

# ---------------------------------------------------------------- the hook: one two-bar shape over every chord
CELL = {'Am': (['A4', 'C5', 'E5', 'A5', 'G#5'], ['A5', 'E5', 'C5', 'A4']), 'F': (['A4', 'C5', 'F5', 'A5', 'G5'], ['A5', 'F5', 'C5', 'A4']),
        'Dm': (['A4', 'D5', 'F5', 'A5', 'A#5'], ['A5', 'F5', 'D5', 'A4']), 'E': (['G#4', 'B4', 'E5', 'G#5', 'A5'], ['G#5', 'E5', 'D5', 'B4'])}


def hook(chord):
    """Bar 1: climb the chord in a 3 + 3 + 2 rhythm to a held top note with a flick. Bar 2: the top note again, then fall back."""
    a, b_ = CELL[chord]
    return [(a[0], 0.75), (a[1], 0.75), (a[2], 0.5), (a[3], 1.5), (a[4], 0.5), (b_[0], 1.5), (None, 0.5), (b_[1], 0.5), (b_[2], 0.5), (b_[3], 1.0)]


def hook2(chord):
    """The same climb, but the second bar pushes on in the 3 + 3 + 2 rhythm instead of falling straight back."""
    a, b_ = CELL[chord]
    return hook(chord)[:5] + [(b_[0], 0.75), (b_[1], 0.75), (b_[0], 0.5), (b_[2], 1.0), (b_[3], 1.0)]


down = lambda notes: [(None if nm is None else nm[:-1] + str(int(nm[-1]) - 1), d) for nm, d in notes]
MEL_A = hook('Am') + hook('F')
LAST = hook('E')[:5] + [('G#5', 1), ('B5', 1), ('D6', 1), ('F6', 1)]          # the last bar climbs a diminished chord and stops, unresolved
MEL_B1 = hook('Am') + hook2('F') + hook('Dm') + hook2('E')
MEL_B2 = hook('Am') + LAST


def play_lead(notes, t0, gain, bright=3400, echo=True):
    l, r = lead(notes, bright=bright)
    add(l, t0, gain=gain, send=0.6, xr=r, stem='lead')
    if echo:
        for k in (1, 2):                                         # tape echo on the melody
            add(lp(l, 2200 / k), t0 + k * ECHO, gain=gain * 0.3 ** k, send=0.9, xr=lp(r, 2200 / k), stem='lead')


play_lead(MEL_A, 0.0, 0.42)
play_lead(MEL_B1, SB, 0.43)
play_lead(MEL_B2, S3, 0.45)
play_lead(down(MEL_B2), S3, 0.22, bright=2400, echo=False)       # last time round: the same line an octave lower underneath

# ---------------------------------------------------------------- synth-brass stabs
def stab_at(chord, t0, g):
    l, r = stab(STAB[chord])
    add(l, t0, gain=g, send=0.5, xr=r, stem='stab')


stab_at('Am', 0.0, 0.36); stab_at('F', bt(2), 0.24); stab_at('Dm', bt(12), 0.22)
for b0, nb, c in BLOCKS:
    if b0 >= 4 and nb == 2:
        stab_at(c, bt(b0), 0.30 * lvl(b0))
        stab_at(c, st(b0 + 1, 10), 0.20 * lvl(b0))               # an answer late in the second bar

# ---------------------------------------------------------------- risers, dissonant swells, a little shimmer in the breakdown
l, r = riser(S3 - SBRK, 'E3')
add(l, SBRK, gain=0.30, send=0.7, xr=r, stem='riser')
l, r = riser(S4 - S3, 'E3')
add(l, S3, gain=0.36, send=0.7, xr=r, stem='riser')
for peak_bar, notes, rise, g in [(4, ['A#4', 'E5', 'F5'], 2.2, 0.34), (12, ['B4', 'C5'], 2.4, 0.40), (18, ['A#4', 'E5', 'F5'], 2.8, 0.46)]:
    l, r = swell(notes, rise)
    add(l, bt(peak_bar) - rise, gain=g, send=1.1, xr=r, stem='swell')
add(air(S3 - SBRK), SBRK, pan=-0.2, gain=0.07, send=1.6, stem='shimmer')
for t0, nm, pan in [(34.6, 'E6', -0.5), (36.4, 'A6', 0.45), (38.1, 'B6', -0.25)]:
    add(bell(hz(nm)), t0, pan=pan, gain=0.05, send=3.0, stem='shimmer', dry_gain=0.3)
hb = heartbeat()

# ---------------------------------------------------------------- real drums: the sample pack and the kit buses
SAMPLES = sys.argv[sys.argv.index('--samples') + 1] if '--samples' in sys.argv else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'samples-cc0-20261220')
prng = np.random.default_rng(404)
_sc = {}


def S(name, ratio=1.0):
    """A recording from the pack as (left, right); ratio < 1 plays it slower and lower."""
    key = (name, ratio)
    if key not in _sc:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(SAMPLES, name + '.flac'), '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
        x = np.frombuffer(raw, dtype='<f4').reshape(-1, 2).astype(float)
        if ratio != 1.0:
            i = np.arange(int(len(x) / ratio)) * ratio
            x = np.stack([np.interp(i, np.arange(len(x)), x[:, c]) for c in (0, 1)], axis=1)
        _sc[key] = (x[:, 0].copy(), x[:, 1].copy())
    return _sc[key]


K_DRY = np.zeros((2, N)); K_ROOM = np.zeros((2, N)); K_NL = np.zeros(N)   # close mics | room mics | send to the gated reverb
GATES, HITS, PERC, _rr = [], [], {'kit'}, {}
G = {'kick': 1.10, 'snare': 1.40, 'hat': 1.0, 'tom': 0.95, 'crash': 0.5}   # balance inside the kit
G_KIT, G_ROOM, G_NL = 1.00, 0.7, 1.25                                     # kit level in the mix | room level | gated reverb level


VSCO = opt('--vsco', 'vsco')
_alt = {}
FIELD = {'low': ('drums/other/ethnic/giant/mallet/EthnicLargeMallet_hit_ff_1', 'drums/other/ethnic/giant/mallet/EthnicLargeMallet_hit_ff_2'),
         'stick': ('drums/other/ethnic/giant/sticks/EthnicLargeSticks_hit_fff_1', 'drums/other/ethnic/giant/sticks/EthnicLargeSticks_hit_f_2'),
         'snare': ('drums/snare/drum3_marching/snare3_fff_1',), 'rim': ('drums/snare/drum3_marching/snare3_rimshot_ff_1',),
         'ten_hi': tuple('drums/tenor/tenor_lower/tenor_fff_%d' % i for i in (1, 2, 4)),
         'ten_lo': tuple('drums/tenor/tenor_higher/tenorH_fff_%d' % i for i in (1, 2, 3))}


def field_rec(kind, i, ratio):
    """One real recording, trimmed to its first contact, at an even loudness; ratio < 1 plays it lower."""
    names = FIELD[kind]; nm = names[i % len(names)]
    if (nm, ratio) not in _alt:
        import glob
        path = glob.glob(os.path.join(VSCO, '**', 'VSCO 1 Percussion', nm + '.wav'), recursive=True)[0]
        x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, dtype='<f4').reshape(-1, 2).astype(float).T
        m = np.abs(x).max(axis=0); a = max(0, int(np.argmax(m > 0.08 * m.max())) - 48); x = x[:, a:]
        i_ = np.arange(int(x.shape[1] / ratio)) * ratio
        x = np.stack([np.interp(i_, np.arange(x.shape[1]), c) for c in x])
        x[:, :48] *= np.linspace(0, 1, 48); nf = min(x.shape[1], int(0.08 * SR)); x[:, -nf:] *= np.linspace(1, 0, nf)
        _alt[(nm, ratio)] = x / np.max(np.abs(x))
    return _alt[(nm, ratio)]


def machine_voice(kind, f=0.0):
    """1980s electronic drums: a tone that drops in pitch, plus a burst of noise."""
    if (kind, f) not in _alt:
        r_ = np.random.default_rng(int(1000 + f)); n = int(0.9 * SR); t = np.arange(n) / SR; nz = r_.standard_normal(n)
        if kind == 'kick':
            p = 2 * np.pi * np.cumsum(48 + 150 * np.exp(-t / 0.022)) / SR
            x = np.tanh(1.8 * np.sin(p)) * np.exp(-t / 0.17) + 0.5 * bp(nz, 3200, 1.2) * np.exp(-t / 0.006)
        elif kind == 'tom':
            p = 2 * np.pi * np.cumsum(f * (1 + 1.1 * np.exp(-t / 0.055))) / SR
            x = (np.sin(p) + 0.25 * np.sin(2 * p)) * np.exp(-t / 0.20) + 0.35 * bp(nz, 1800, 1.0) * np.exp(-t / 0.045)
        else:
            p = 2 * np.pi * np.cumsum(185 * (1 + 0.6 * np.exp(-t / 0.02))) / SR
            clap = sum(np.where(t >= d, np.exp(-(t - d).clip(0) / (0.007 if d < 0.03 else 0.10)), 0) for d in (0.0, 0.011, 0.022, 0.033))
            x = 0.8 * np.sin(p) * np.exp(-t / 0.07) + 0.75 * bp(nz, 2300, 0.9) * np.exp(-t / 0.12) + 0.45 * bp(r_.standard_normal(n), 1250, 2.0) * clap
        x *= ramp(n, 0.0004, 0.08)
        _alt[(kind, f)] = np.stack([x, x]) / np.max(np.abs(x))
    return _alt[(kind, f)]


_sr = {}


def small_room(x, key):
    """The same hit heard by microphones across a wooden room."""
    if key not in _sr:
        out = []
        for c in (0, 1):
            r_ = np.random.default_rng(31 + c); n = int(0.45 * SR); t = np.arange(n) / SR
            ir = lp(r_.standard_normal(n), 5200, 2) * np.exp(-t / 0.085); ir = np.concatenate([np.zeros(int(0.007 * SR)), ir / np.sqrt(np.sum(ir ** 2))])
            out.append(fftconvolve(x[c], ir))
        _sr[key] = np.stack(out)
    return _sr[key]


def alt(x, key, t0, g, nl=0.0, gate=None, room=0.5):
    s = max(0, int(round(t0 * SR)))
    if s >= N:
        return
    y = small_room(x, key)
    e = min(N, s + x.shape[1]); K_DRY[:, s:e] += x[:, :e - s] * g; K_NL[s:e] += x[:, :e - s].mean(axis=0) * g * nl
    e = min(N, s + y.shape[1]); K_ROOM[:, s:e] += y[:, :e - s] * g * room
    if gate:
        GATES.append((t0, gate[0], gate[1]))


# loudness of each new hit: (kick, snare, toms), set by measuring against the cue 05b kit
G_ALT = {'field': (1.14, 0.90, 0.85), 'machine': (0.62, 0.53, 0.50)}


def alt_hit(what, t0, v, which=0):
    gk, gs, gt = G_ALT[DRUMS]
    if DRUMS == 'field':
        if what == 'kick':
            i = rr('fk', 2); alt(field_rec('low', i, 0.62), ('low', i, 0.62), t0, gk * v, gate=(0.16, 0.75)); alt(field_rec('stick', i, 0.8), ('stick', i, 0.8), t0, 0.35 * gk * v)
        elif what == 'snare':
            alt(field_rec('snare', 0, 1.0), ('snare', 0, 1.0), t0, gs * v, nl=0.9, gate=(0.25, 1.0)); alt(field_rec('rim', 0, 0.9), ('rim', 0, 0.9), t0, 0.5 * gs * v, nl=0.5)
        else:
            kind, ratio = (('ten_hi', 0.80), ('ten_hi', 0.66), ('ten_lo', 1.12), ('ten_lo', 0.84))[which]; i = rr('ft', 3)
            alt(field_rec(kind, i, ratio), (kind, i, ratio), t0, gt * v, nl=0.6, gate=(0.26, 1.0))
    else:
        if what == 'kick':
            alt(machine_voice('kick'), 'mk', t0, gk * v, gate=(0.12, 0.5), room=0.25)
        elif what == 'snare':
            alt(machine_voice('snare'), 'ms', t0, gs * v, nl=1.0, gate=(0.25, 1.0))
        else:
            f = (196.0, 164.8, 123.5, 82.4)[which]; alt(machine_voice('tom', f), ('mt', f), t0, gt * v, nl=0.6, gate=(0.22, 0.8), room=0.35)


def rr(key, n):
    _rr[key] = (_rr.get(key, -1) + 1) % n
    return _rr[key] + 1


def drum(name, t0, vel=1.0, gain=1.0, room=1.0, nl=0.0, gate=None, log=None, ratio=1.0, cut=None):
    """One recorded hit. Close stem to the kit bus, room stem to the room bus; nl = send to the gated reverb;
    gate = (seconds, depth): how long and how far this hit opens the room gate; cut = stop the recording after this many seconds."""
    s = max(0, int(round(t0 * SR)))                              # a hit nudged just before 0.0 s starts at 0.0 (cue 05 dropped it, which silenced its opening)
    if s >= N:
        return
    for bus, stem, g in ((K_DRY, '_close', gain * vel), (K_ROOM, '_room', gain * vel * room)):
        l, r = S(name + stem, ratio)
        if cut:
            n = min(len(l), int(cut * SR)); f = np.ones(n); nf = min(n, int(0.04 * SR)); f[-nf:] = np.linspace(1, 0, nf)
            l, r = l[:n] * f, r[:n] * f
        e = min(N, s + len(l))
        bus[0, s:e] += l[:e - s] * g; bus[1, s:e] += r[:e - s] * g
        if stem == '_close' and nl:
            K_NL[s:e] += 0.5 * (l[:e - s] + r[:e - s]) * g * nl
    if gate:
        GATES.append((t0, gate[0], gate[1]))
    if log:
        HITS.append((log, round(float(t0), 4), round(float(vel), 3)))


def kick(t0, v):
    if DRUMS != 'kit':
        t1 = t0 + prng.uniform(-0.002, 0.002); HITS.append(('kick', round(float(t0), 4), round(float(v), 3)))
        return alt_hit('kick', t1, v)
    lay, sc = (4, v) if v >= 0.7 else (3, v / 0.46)
    drum('kick_snon_vl%d_rr%d' % (lay, rr('k%d' % lay, 4)), t0 + prng.uniform(-0.002, 0.002), sc, G['kick'], room=0.8, gate=(0.15, 0.75), log='kick')


def snare(t0, v):
    """The backbeat: a rimshot, wide open in the gated room."""
    if DRUMS != 'kit':
        t1 = t0 + prng.uniform(-0.002, 0.002); HITS.append(('snare', round(float(t0), 4), round(float(v), 3)))
        return alt_hit('snare', t1, v)
    drum('snare_rimshot_vl%d' % (10, 11, 12, 11)[rr('s', 4) - 1], t0 + prng.uniform(-0.002, 0.002), v, G['snare'], room=1.0, nl=1.0, gate=(0.25, 1.0), log='snare')


def snare_soft(t0, v):
    """Ghost notes and rolls: centre hits, the recording layer chosen by how hard (so soft really is soft)."""
    lay = (12, 16, 20, 24, 28, 32, 36)[int(np.clip(round(v * 6), 0, 6))]
    drum('snare_center_vl%d' % lay, t0 + prng.uniform(-0.003, 0.003), 1.0, G['snare'] * 0.9, room=0.7, nl=0.6 * v, gate=(0.16, 0.7 * v) if v > 0.5 else None)


def hat(t0, kind):
    lay, sc = {'s': (2, 1.5), 'm': (3, 1.0), 'l': (4, 0.85)}[kind]
    drum('hh_closed_vl%d_rr%d' % (lay, rr('h%d' % lay, 4)), t0 + prng.uniform(-0.003, 0.003), sc, G['hat'], room=0.5, log='hat')


def hat_open(t0, dur, v=0.5):
    drum('hh_open_vl3_rr%d' % rr('ho', 3), t0, v, G['hat'], room=0.5, cut=dur, log='hat')


def hat_half(t0, v=0.9):
    drum('hh_half_vl3_rr%d' % rr('hh', 4), t0, v, G['hat'], room=0.5, cut=0.5, log='hat')


def crash(t0, v, big=True):
    drum('crash_crash_vl%d_rr%d' % ((3, rr('c3', 4)) if big else (2, rr('c2', 2))), t0, v, G['crash'], room=0.35, log='crash')


TOMS = [('htom', 1.0), ('htom', round(2 ** (-3 / 12), 4)), ('ltom', 1.0), ('ltom', round(2 ** (-4 / 12), 4))]   # four toms from two: each also tuned lower


def tom(t0, which, v):
    if DRUMS != 'kit':
        t1 = t0 + prng.uniform(-0.002, 0.002); HITS.append(('toms', round(float(t0), 4), round(float(v), 3)))
        return alt_hit('tom', t1, v, which)
    piece, ratio = TOMS[which]
    lay = 16 if v > 0.9 else (15 if v > 0.75 else 13)
    drum('%s_center_vl%d' % (piece, lay), t0 + prng.uniform(-0.002, 0.002), v, G['tom'], room=1.0, nl=0.8, gate=(0.26, 1.0), log='toms', ratio=ratio)


# ---------------------------------------------------------------- drum patterns: a few heavy hits, no steady beat, no hi-hat
def thud(t0, v):
    """One heavy low hit: the kick and the lowest tom together."""
    kick(t0, v); tom(t0, 3, 0.9 * v)


def fill(b, steps):
    for i, w, v in steps:
        tom(st(b, i), w, v)


crash(0.0, 1.0); crash(bt(4), 0.95); crash(S3, 1.0)
for b in list(range(0, 12)) + list(range(14, 18)):
    k = lvl(b)
    if BEATS == 'steady':                                        # one, and three. The same every bar, so the tune can move on top of it
        thud(st(b, 0), 1.0 * k); snare(st(b, 8), 1.0 * k)
        if b in (7, 15):
            tom(st(b, 12), 2, 0.88); tom(st(b, 14), 3, 0.97)
    elif b < 4:
        if b in FIRST:
            thud(st(b, 0), 1.0 * k)
        else:
            snare(st(b, 4), 1.0 * k); tom(st(b, 12), 2, 0.88); tom(st(b, 14), 3, 0.97)
    else:
        thud(st(b, 0), 1.0 if b in FIRST else 0.8)
        if b in FIRST:
            snare(st(b, 12), 1.0)
        else:
            snare(st(b, 4), 1.0)
            if b not in (11, 17):
                tom(st(b, 12), 2, 0.88); tom(st(b, 14), 3, 0.97)
if BEATS == 'steady':
    fill(3, ((12, 1, 0.85), (13, 1, 0.85), (14, 2, 0.95), (15, 3, 1.0)))
fill(11, ((12, 1, 0.85), (14, 2, 0.9), (15, 3, 1.0)))
thud(bt(12), 0.9); kick(bt(13), 0.65)                            # the breath: one thud, one soft kick, then the build
fill(13, ((8, 1, 0.75), (10, 1, 0.8), (12, 2, 0.88), (14, 3, 0.95), (15, 3, 1.0)))
fill(17, ((12, 1, 0.88), (13, 2, 0.92), (14, 3, 0.97), (15, 3, 1.0)))
thud(S4, 1.0); crash(S4, 1.0)                                    # the last hit, under the timpani

# ---------------------------------------------------------------- the 1980s drum sound: squashed, gated room and a gated reverb
def squash(x, thr_db=-30.0, ratio=8.0, atk=0.003, rel=0.12, hop=48):
    """Hard compressor on a stereo bus (level measured every millisecond)."""
    m = np.sqrt(np.mean(x ** 2, axis=0)); nfr = len(m) // hop
    e = np.sqrt(np.mean(m[:nfr * hop].reshape(nfr, hop) ** 2, axis=1))
    over = np.maximum(0, 20 * np.log10(e + 1e-9) - thr_db) * (1 - 1 / ratio)       # dB to take off
    ca, cr = np.exp(-hop / SR / atk), np.exp(-hop / SR / rel); gr = np.zeros(nfr); s_ = 0.0
    for i in range(nfr):
        c = ca if over[i] > s_ else cr
        s_ = c * s_ + (1 - c) * over[i]; gr[i] = s_
    return x * 10 ** (-np.interp(np.arange(x.shape[1]), np.arange(nfr) * hop + hop / 2, gr) / 20)


def gate_env(gates, floor=0.05, atk=0.002, rel=0.035):
    g = np.full(N, floor)
    for t0, hold, depth in gates:
        a = int((t0 - 0.001) * SR); na, nh, nr = int(atk * SR), int(hold * SR), int(rel * SR)
        w = np.concatenate([np.linspace(0, 1, na), np.ones(nh), 0.5 + 0.5 * np.cos(np.pi * np.arange(nr) / nr)]) * (depth - floor) + floor
        if a < 0:
            w = w[-a:]; a = 0
        e = min(N, a + len(w))
        g[a:e] = np.maximum(g[a:e], w[:e - a])
    return g


def nonlin(seed, length=0.25):
    """Gated-reverb impulse: a dense burst that holds its level, even swells a little, then stops dead."""
    r_ = np.random.default_rng(seed); n = int(length * SR); t = np.arange(n) / SR
    x = sosfilt(butter(2, [250, 6500], btype='band', fs=SR, output='sos'), r_.standard_normal(n))
    ir = x * (1 - np.exp(-t / 0.004)) * (0.75 + 0.25 * t / length) * np.clip((length - t) / 0.012, 0, 1)
    return np.concatenate([np.zeros(int(0.008 * SR)), ir]) / np.sqrt(np.sum(ir ** 2))


room = squash(K_ROOM) * 10 ** (20 / 20) * gate_env(GATES)
nlv = np.stack([fftconvolve(K_NL, nonlin(5))[:N], fftconvolve(K_NL, nonlin(9))[:N]])
kit = K_DRY + G_ROOM * room + G_NL * nlv
kit = np.tanh(1.1 * kit) / 1.1                                   # a little glue
dry += G_KIT * kit; snd += 0.14 * G_KIT * kit
STEMS['kit'] = (G_KIT * kit.mean(axis=0)).astype(np.float32)
STEMS['kit-room'] = (G_KIT * G_ROOM * room.mean(axis=0)).astype(np.float32)
STEMS['kit-gated-reverb'] = (G_KIT * G_NL * nlv.mean(axis=0)).astype(np.float32)

# ---------------------------------------------------------------- orchestral percussion (real): timpani, bass drum, gong, cymbal swell
def orch(name, t0, g, send=0.5, stem='timpani', cut=None, log=True, skip=0.0):
    PERC.add(stem)
    l, r = S(name)
    a = int(skip * SR); l, r = l[a:], r[a:]
    if skip:
        nf = int(0.25 * SR); l = l.copy(); r = r.copy(); l[:nf] *= np.linspace(0, 1, nf); r[:nf] *= np.linspace(0, 1, nf)
    if cut:
        n = min(len(l), int(cut * SR)); f = np.ones(n); nf = int(0.3 * n); f[-nf:] = np.linspace(1, 0, nf) ** 2
        l, r = l[:n] * f, r[:n] * f
    if log:
        HITS.append((stem, round(float(t0), 4), round(float(g), 3)))
    add(l, t0, gain=g * PG, send=send, xr=r, stem=stem)


def timp_roll(t0, t1, v0, v1):
    k_ = int((t1 - t0) / (S16 / 2))
    for i in range(k_):
        orch('timp_E2_%d' % (1 + i % 2), t0 + i * S16 / 2 + prng.uniform(-0.006, 0.006), (v0 + (v1 - v0) * i / max(1, k_ - 1)) * prng.uniform(0.9, 1.05), cut=1.2, log=False)


PG = 1.0                                                         # level of the orchestral percussion
swell_peak = json.load(open(os.path.join(SAMPLES, 'manifest.json')))['files']['cymbal_swell.flac']['loudest_at_seconds']
orch('timp_A2_loud_1', 0.0, 0.55); orch('bassdrum_ff', 0.0, 0.40, send=0.3, stem='bass drum'); orch('gong_mf', 0.0, 0.16, send=0.8, stem='gong', cut=9.0)
orch('cymbal_swell', SB - swell_peak, 0.22, send=0.6, stem='cymbal', log=False)
orch('cymbal_swell', S3 - swell_peak, 0.26, send=0.6, stem='cymbal', log=False)
orch('cymbal_swell', S4 - swell_peak, 0.30, send=0.6, stem='cymbal', log=False)
orch('timp_A2_loud_2', SB, 0.45); orch('bassdrum_fff', SB, 0.30, send=0.3, stem='bass drum')
timp_roll(bt(13) + 2 * BEAT, S3, 0.08, 0.34)
orch('timp_A2_loud_2', S3, 0.55); orch('bassdrum_fff', S3, 0.36, send=0.3, stem='bass drum')
timp_roll(bt(17), S4, 0.10, 0.50)
orch('timp_A2_loud_1', S4, 0.70); orch('bassdrum_fff', S4, 0.50, send=0.3, stem='bass drum'); orch('gong_ff', S4, 0.30, send=0.9, stem='gong')

# ---------------------------------------------------------------- 4. sustained chord, 90.4 to 120 s
l, r = pad(['A2', 'E3', 'C4', 'G#4', 'B4', 'E5'], 3.6, a=0.12, r=4.2, dark=520, bright=2300,
           opening=((0, 0.85), (2.5, 0.6), (7.8, 0.08)))
add(l, S4, gain=0.44, send=0.8, xr=r, stem='pad')
l, r = choir(['E5', 'G#5', 'B5'], 3.4, a=0.4, r=4.0)
add(l, S4 - 0.1, gain=0.46, send=1.0, xr=r, stem='choir')
n = int(8.0 * SR); t = np.arange(n) / SR
sub = (np.sin(2 * np.pi * 55 * t) + 0.35 * np.sin(2 * np.pi * 110 * t) * np.exp(-t * 0.9)) * np.exp(-t * 0.45) * ramp(n, 0.02, 2.0)
add(sub, S4, gain=0.22, send=0.0, stem='bass')
add(air(6.5), S4 + 0.5, pan=0.2, gain=0.065, send=1.6, stem='shimmer')
for t0, nm, pan in [(S4 + 2.0, 'G#6', 0.5), (S4 + 4.2, 'B6', -0.45)]:
    add(bell(hz(nm)), t0, pan=pan, gain=0.045, send=3.0, stem='shimmer', dry_gain=0.3)
# ---------------------------------------------------------------- reverb (one long, dark hall)
def hall(seed, length=6.5):
    r_ = np.random.default_rng(seed); n = int(length * SR); t = np.arange(n) / SR
    noise = r_.standard_normal(n); ir = np.zeros(n)
    for lo, hi, rt in [(None, 350, 6.0), (350, 1400, 5.2), (1400, 4000, 3.4), (4000, 9000, 1.9)]:
        band = lp(noise, hi, 2) if lo is None else sosfilt(butter(2, [lo, hi], btype='band', fs=SR, output='sos'), noise)
        ir += band * np.exp(-6.908 * t / rt)
    ir *= 1 - np.exp(-t / 0.02)
    ir = np.concatenate([np.zeros(int(0.032 * SR)), ir])
    return ir / np.sqrt(np.sum(ir ** 2))


snd = np.stack([hp(snd[0], 170), hp(snd[1], 170)])
wet = np.stack([fftconvolve(snd[0], hall(11))[:N], fftconvolve(snd[1], hall(23))[:N]])
mix = dry + 0.80 * wet

# ---------------------------------------------------------------- 1980s broadcast finish
mix = np.stack([hp(mix[0], 32), hp(mix[1], 32)])
i = np.arange(N); tt = i / SR
d = (2.0 + 0.6 * np.sin(2 * np.pi * 0.55 * tt) + 0.03 * np.sin(2 * np.pi * 6.3 * tt + 1.0)) * SR / 1000.0
mix = np.stack([np.interp(i - d, i, mix[0], left=0.0), np.interp(i - d, i, mix[1], left=0.0)])
ref = np.percentile(np.abs(mix), 99.9)                           # tape saturation, set by the body of the music not one drum peak
mix = np.tanh(0.9 * mix / ref) / np.tanh(0.9)
mix = mix + 0.45 * np.stack([hp(mix[0], 3000), hp(mix[1], 3000)])
mix = np.stack([lp(mix[0], 12500, 4), lp(mix[1], 12500, 4)])
hiss = np.stack([lp(hp(rng.standard_normal(N), 700), 9000, 2), lp(hp(rng.standard_normal(N), 700), 9000, 2)])
mix += hiss * 10 ** (-58 / 20) / np.sqrt(np.mean(hiss ** 2))                                   # tape hiss, about 58 dB down
mid, side = 0.5 * (mix[0] + mix[1]), 0.5 * (mix[0] - mix[1])
mix = np.stack([mid + 0.8 * side, mid - 0.8 * side])

n_out = int(DUR * SR)
out = mix[:, :n_out].copy()
out *= ramp(n_out, 0.002, 3.0)
out *= 10 ** (-1.5 / 20) / np.max(np.abs(out))

pcm = (np.clip(out.T, -1, 1) * 32767).astype('<i2')
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()


# ---------------------------------------------------------------- level report (dry layers, before reverb)
def db(x):
    return 20 * np.log10(np.sqrt(np.mean(np.asarray(x, dtype=float) ** 2)) + 1e-12)


json.dump(HITS, open(sys.argv[1].replace('.wav', '-hits.json'), 'w'))
print('wrote %s  %.3f s  peak %.1f dBFS' % (sys.argv[1], n_out / SR, 20 * np.log10(np.max(np.abs(out)))))
SECS = [('start', 0, SB), ('full', SB, SBRK), ('breath', SBRK, S3), ('last', S3, S4), ('chord', S4, 57)]
print('layer levels (dB RMS, dry):  ' + ' | '.join(s[0] for s in SECS))
for name, x in sorted(STEMS.items()):
    print('  %-17s' % name + ' '.join('%7.1f' % db(x[int(a * SR):int(b * SR)]) for _, a, b in SECS))
SUB = ('kit-room', 'kit-gated-reverb')                           # already inside 'kit'
for nm, a, b in (SECS[0], SECS[1], SECS[3]):
    p = sum(STEMS[k][int(a * SR):int(b * SR)].astype(float) for k in PERC)
    o = sum(v[int(a * SR):int(b * SR)].astype(float) for k, v in STEMS.items() if k not in PERC and k not in SUB)
    l_ = STEMS['lead'][int(a * SR):int(b * SR)].astype(float)
    o2 = sum(v[int(a * SR):int(b * SR)].astype(float) for k, v in STEMS.items() if k != 'lead' and k not in SUB)
    print('%s: drums against everything else %+.1f dB | melody against everything else %+.1f dB' % (nm, db(p) - db(o), db(l_) - db(o2)))
a, b = int(S3 * SR), int(S4 * SR)
print('part B: reverb vs dry %+.1f dB | room mics vs close mics %+.1f dB | gated reverb vs close mics %+.1f dB' % (
    db(0.8 * wet[:, a:b]) - db(dry[:, a:b]), db(G_ROOM * room[:, a:b]) - db(K_DRY[:, a:b]), db(G_NL * nlv[:, a:b]) - db(K_DRY[:, a:b])))
if '--npz' in sys.argv:
    np.savez(sys.argv[1].replace('.wav', '.npz'), **{k.replace(' ', '_'): v for k, v in STEMS.items()})
if '--stems' in sys.argv:
    for name, x in STEMS.items():
        p = (np.clip(x[:n_out] / max(1e-9, np.max(np.abs(x))) * 0.7, -1, 1) * 32767).astype('<i2')
        w = wave.open(sys.argv[1].replace('.wav', '-stem-%s.wav' % name.replace('+', '-').replace(' ', '-')), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(p.tobytes()); w.close()
