#!/usr/bin/env python3
"""A Strange World · score cue 02 (night-time cold-case mood, with percussion) · 2026-12-20

An original two-minute cue synthesized from scratch (no samples, no music model):
1980s analog-synth documentary score, A minor, 85 BPM, instrumental.

   0.0 -  14.1 s   sparse opening: low warm pad, distant shimmer, faint pulse            (bars 0-4)
  14.1 -  45.2 s   percussion enters: heartbeat tom pulse + gated snare; bass, arpeggio  (bars 5-15)
  45.2 -  90.4 s   full arrangement: march percussion, melody, rising pad, swells        (bars 16-31)
  90.4 - 120.0 s   one sustained chord with a timpani accent, reverb tail, unresolved

Usage:  python3 strange_world_score_cue02_20261220.py OUT.wav [--stems]
Needs:  numpy, scipy.   Writes 48 kHz 16-bit stereo. Loudness is set afterwards with ffmpeg.
"""
import sys, wave
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

SR = 48000
BPM = 85.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT
E8 = BEAT / 2
S16 = BEAT / 4
DUR = 120.0
N = int((DUR + 8.0) * SR)
S2, S3, S4 = 5 * BAR, 16 * BAR, 32 * BAR       # 14.12 s, 45.18 s, 90.35 s
rng = np.random.default_rng(1986)

dry = np.zeros((2, N))
snd = np.zeros((2, N))                         # reverb send
STEMS = {}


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


# ---------------------------------------------------------------- pitched instruments (as in cue 01)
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


def lead(notes):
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
    f = f * 2 ** (7.0 * np.sin(2 * np.pi * 5.3 * t) / 1200)
    x = saw(f * 2 ** (-6 / 1200), n, rng.random()) + saw(f * 2 ** (7 / 1200), n, rng.random()) + 0.45 * saw(f / 2, n, rng.random())
    y = lp(x / 2.2, 2800) * lp(amp, 40, 1)
    return chorus(y, 8, 2.2, 0.7, 0.0), chorus(y, 11, 2.6, 0.85, 1.9)


# ---------------------------------------------------------------- percussion
def snare(vel=1.0, gate=0.30):
    """Deep 1980s snare: drum body and wires, plus a held burst of room sound that is cut off abruptly (the 'gate')."""
    n = int((gate + 0.09) * SR); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * np.cumsum(172 + 85 * np.exp(-t / 0.012)) / SR) * np.exp(-t / 0.075) \
        + 0.6 * np.sin(2 * np.pi * np.cumsum(318 + 110 * np.exp(-t / 0.010)) / SR) * np.exp(-t / 0.05)
    wires = lp(hp(rng.standard_normal(n), 1100), 7500, 2) * np.exp(-t / 0.085)
    hit = (0.95 * body + 0.75 * wires) * ramp(n, 0.0008, 0.02)
    hold = np.exp(-t / 0.75) * np.clip((gate - t) / 0.028, 0, 1) * (1 - np.exp(-t / 0.006))
    out = []
    for _ in (0, 1):                                             # the room is different in each ear
        room = lp(hp(rng.standard_normal(n), 230), 4200, 2)
        out.append(vel * (hit + 0.62 * room * hold))
    return out[0], out[1]


def tom(f0, dec=0.22, drop=1.7, click=0.5, room=0.16):
    """Low tom / kick: a sine that falls in pitch, a little grit so it reads on small speakers, a soft stick click."""
    n = int((dec * 3.2 + 0.1) * SR); t = np.arange(n) / SR
    ph = 2 * np.pi * np.cumsum(f0 * (1 + (drop - 1) * np.exp(-t / 0.032))) / SR
    x = (np.sin(ph) + 0.3 * np.sin(1.5 * ph + 0.4) * np.exp(-t / (dec * 0.45))) * np.exp(-t / dec)
    x = np.tanh(1.7 * x) / 1.25
    x += click * lp(hp(rng.standard_normal(n), 700), 3800, 2) * np.exp(-t / 0.0045)
    x += room * lp(rng.standard_normal(n), 1100, 2) * np.exp(-t / 0.5) * np.clip((0.16 - t) / 0.02, 0, 1) * (1 - np.exp(-t / 0.004))
    return x * ramp(n, 0.0008, 0.03)


def hat(dec=0.013):
    """Metallic tick: six square waves at clashing pitches, band-passed high, very short."""
    n = int((dec * 6 + 0.01) * SR); t = np.arange(n) / SR
    x = np.zeros(n)
    for r_ in (1.0, 1.342, 1.2312, 1.6532, 1.9523, 2.1523):
        x += np.sign(np.sin(2 * np.pi * 3150 * r_ * t + 6.28 * rng.random()))
    x = hp(bp(x, 7400, 1.1), 5200, 2)
    return x / 3.0 * np.exp(-t / dec) * ramp(n, 0.0004, 0.004)


def shaker():
    n = int(0.09 * SR); t = np.arange(n) / SR
    return hp(rng.standard_normal(n), 4800, 2) * (1 - np.exp(-t / 0.006)) * np.exp(-t / 0.022) * ramp(n, 0.001, 0.01)


def timp(f0, dur=3.6):
    """Timpani-style hit: a few drum-head partials with a soft mallet thump and a slight fall in pitch."""
    n = int(dur * SR); t = np.arange(n) / SR
    ph = 2 * np.pi * np.cumsum(f0 * (1 + 0.035 * np.exp(-t / 0.05))) / SR
    x = np.zeros(n)
    for r_, a_, tau in ((1.0, 1.0, 1.25), (1.504, 0.6, 0.85), (1.742, 0.22, 0.55), (2.0, 0.42, 0.7), (2.245, 0.14, 0.4), (2.494, 0.2, 0.42), (3.0, 0.1, 0.3)):
        x += a_ * np.sin(r_ * ph + 0.7 * r_) * np.exp(-t / tau)
    x += 0.9 * lp(rng.standard_normal(n), 280, 2) * np.exp(-t / 0.035) + 0.3 * lp(rng.standard_normal(n), 1600, 2) * np.exp(-t / 0.007)
    return np.tanh(1.2 * x) / 1.2 * ramp(n, 0.002, 0.4)


# ---------------------------------------------------------------- harmony tables
VOICE = {'Am': ['A2', 'E3', 'A3', 'C4', 'E4'], 'F': ['A2', 'F3', 'A3', 'C4', 'F4'], 'Dm': ['A2', 'D3', 'A3', 'D4', 'F4'],
         'E': ['G#2', 'E3', 'B3', 'D4', 'E4'], 'E7b9': ['G#2', 'E3', 'B3', 'D4', 'F4']}
ROOT = {'Am': 'A1', 'F': 'F1', 'Dm': 'D2', 'E': 'E2', 'E7b9': 'E2'}
ARP = {'Am': (['A3', 'C4', 'E4', 'A4', 'C5', 'A4', 'E4', 'C4'], ['A3', 'E4', 'A4', 'B4', 'C5', 'B4', 'A4', 'E4']),
       'F': (['A3', 'C4', 'F4', 'A4', 'C5', 'A4', 'F4', 'C4'], ['A3', 'C4', 'F4', 'B4', 'C5', 'A4', 'F4', 'C4']),
       'Dm': (['A3', 'D4', 'F4', 'A4', 'D5', 'A4', 'F4', 'D4'], ['A3', 'D4', 'F4', 'A4', 'E5', 'D5', 'A4', 'F4']),
       'E': (['G#3', 'B3', 'E4', 'G#4', 'B4', 'G#4', 'E4', 'B3'], ['G#3', 'B3', 'D4', 'F4', 'G#4', 'F4', 'D4', 'B3']),
       'E7b9': (['G#3', 'B3', 'D4', 'F4', 'G#4', 'F4', 'D4', 'B3'], ['B3', 'D4', 'F4', 'G#4', 'B4', 'D5', 'F5', 'G#5'])}
CHOIR = {'Am': ['E5', 'A5'], 'F': ['F5', 'A5'], 'Dm': ['F5', 'A5'], 'E': ['E5', 'G#5', 'B5'], 'E7b9': ['E5', 'G#5', 'B5']}
#        bar:  5     6     7    8    9     10    11   12   13   14    15
SEC2 = ['Am', 'Am', 'F', 'F', 'Dm', 'Dm', 'E', 'E', 'F', 'Dm', 'E7b9']
#        bar:  16    17    18   19   20    21    22   23   24    25    26   27   28    29    30      31
SEC3 = ['Am', 'Am', 'F', 'F', 'Dm', 'Dm', 'E', 'E', 'Am', 'Am', 'F', 'F', 'Dm', 'Dm', 'E7b9', 'E7b9']
CH = {5 + i: c for i, c in enumerate(SEC2)}
CH.update({16 + i: c for i, c in enumerate(SEC3)})
bt = lambda b: b * BAR                                          # start time of a bar
second = lambda b: b > 5 and CH.get(b - 1) == CH[b] and not (b > 6 and CH.get(b - 2) == CH[b])   # 2nd bar of a chord


def lvl(b):
    """Overall intensity by bar: grows through section 2, steps up for section 3, peaks in the last phrase."""
    return 0.72 + 0.026 * (b - 5) if b < 16 else 1.0 + 0.012 * (b - 16) + (0.05 * (b - 27) if b > 27 else 0.0)


# ---------------------------------------------------------------- 1. opening, 0 to 14.1 s
l, r = pad(['A2', 'E3', 'A3'], S2 + 1.0, a=5.5, r=2.5, dark=420, bright=1300, opening=((0, 0.08), (8, 0.3), (S2 + 3.5, 0.6)))
add(l, 0.0, gain=0.20, send=0.6, xr=r, stem='pad')
n = int((S2 + 2.0) * SR); t = np.arange(n) / SR
add(np.sin(2 * np.pi * 55 * t) * ramp(n, 6.0, 3.0), 0.0, gain=0.085, send=0.0, stem='pad')
l, r = pad(['C4', 'E4'], S2 - 6.6, a=4.0, r=2.5, dark=600, bright=1700, opening=((0, 0.15), (S2 - 2, 0.55)))
add(l, 7.0, gain=0.15, send=0.8, xr=r, stem='pad')
add(air(S2 + 1.5), 0.3, pan=-0.2, gain=0.075, send=1.6, stem='shimmer')
for t0, nm, pan in [(2.4, 'E6', -0.5), (4.3, 'A6', 0.45), (5.9, 'B6', -0.25), (7.3, 'E7', 0.6), (8.7, 'C7', -0.6), (10.0, 'A6', 0.2),
                    (11.2, 'E7', -0.35), (12.3, 'B6', 0.5), (13.2, 'E7', -0.1)]:
    add(bell(hz(nm)), t0, pan=pan, gain=0.050, send=3.0, stem='shimmer', dry_gain=0.3)
hb = heartbeat()
for b in range(4, 20):                                           # the faint pulse, from 2.8 s
    add(hb, b * BEAT, gain=0.12 + 0.008 * (b - 4), send=0.18, stem='heartbeat')
n = int(2.0 * SR); t = np.arange(n) / SR
add(bp(rng.standard_normal(n), 2400, 1.2) * (t / 2.0) ** 3 * ramp(n, 0.01, 0.06), S2 - 2.0, gain=0.07, send=1.0, stem='riser')

# ---------------------------------------------------------------- 2 + 3. pads, bass, arpeggio, choir (bars 5 to 31)
b = 5
while b < 32:                                                    # one pad per run of the same chord
    e = b
    while e + 1 < 32 and CH[e + 1] == CH[b] and (e + 1) != 16:
        e += 1
    nb = e - b + 1
    o0 = 0.25 + 0.02 * (b - 5); o1 = o0 + 0.05 * nb
    l, r = pad(VOICE[CH[b]], nb * BAR, a=0.9, r=1.3, dark=650, bright=2600, opening=((0, min(o0, 0.85)), (nb * BAR + 1.3, min(o1, 0.9))))
    add(l, bt(b) - 0.25, gain=0.25 * lvl(b), send=0.5, xr=r, stem='pad')
    if b >= 9:                                                   # choir pad from the middle of section 2
        g = 0.20 if b < 16 else (0.30 if b < 24 else 0.42)
        l, r = choir(CHOIR[CH[b]], nb * BAR - 0.2, a=1.8, r=1.8)
        add(l, bt(b) - 0.4, gain=g * (1.25 if b >= 30 else 1.0), send=1.0, xr=r, stem='choir')
    b = e + 1

for b in range(5, 32):
    root = hz(ROOT[CH[b]])
    for i in range(8):
        g = 0.27 * lvl(b) * (1.0 if i % 2 == 0 else 0.82) * (1.12 if i == 0 else 1.0)
        if b == 5:
            g *= 0.45 + 0.55 * i / 7
        f = root * (2.0 if (b >= 16 and i in (2, 6)) else 1.0)   # octave jumps drive section 3
        add(bass(f, E8 * 0.92, bright=0.85 + 0.035 * (b - 5) + (0.25 if b >= 16 else 0)), bt(b) + i * E8, gain=g, send=0.08, stem='bass')

ECHO = 3 * E8 / 2
for b in range(7, 32):                                           # arpeggio: quarter notes for two bars, then eighths
    pat = ARP[CH[b]][1 if (second(b) or b in (15, 31)) else 0]
    if b in (7, 8):
        pat = pat[0:8:2]
    step = BAR / len(pat)
    for i, nm in enumerate(pat):
        t0 = bt(b) + i * step
        g = 0.30 * lvl(b) * (1.0 if i % 2 == 0 else 0.85) * (0.8 if b >= 16 else 1.0)       # sits under the melody later
        if b in (15, 31):
            g *= 0.9 + 0.5 * i / 7
        v = pluck(hz(nm), 1.1, bright=1.25 + 0.04 * (b - 7))
        pan = -0.35 if i % 2 == 0 else 0.35
        add(v, t0, pan=pan, gain=g, send=0.55, stem='arp')
        for k in (1, 2, 3):
            if t0 + k * ECHO < S4 + 1.6:
                add(lp(v, 2600 / k), t0 + k * ECHO, pan=-pan if k % 2 else pan, gain=g * 0.38 ** k, send=0.9, stem='arp')

# ---------------------------------------------------------------- 3. melody (bars 16 to 31)
MEL = [('E5', 2), ('D5', 1), ('C5', 1), ('B4', 3), ('A4', 1),             # A minor
       ('C5', 2), ('A4', 1), ('F4', 1), ('A4', 3), (None, 1),             # F
       ('D5', 2), ('F5', 1), ('E5', 1), ('D5', 3), ('A4', 1),             # D minor
       ('G#4', 2), ('B4', 1), ('D5', 1), ('E5', 3), (None, 1),            # E
       ('E5', 2), ('D5', 1), ('C5', 1), ('B4', 2), ('C5', 1), ('E5', 1),  # A minor, restated and pushed on
       ('F5', 2), ('E5', 1), ('C5', 1), ('A4', 3), ('C5', 1),             # F
       ('D5', 2), ('F5', 1), ('A5', 1), ('A5', 2), ('F5', 1), ('D5', 1),  # D minor, the highest point
       ('G#5', 2), ('F5', 1), ('D5', 1), ('E5', 1), ('F5', 1), ('G#5', 2)]  # E7 flat 9: climbs to the leading note and stops
l, r = lead(MEL)
add(l, S3, gain=0.46, send=0.6, xr=r, stem='lead')
n_e = int(ECHO * SR)
for k in (1, 2):                                                 # tape echo on the melody
    add(lp(l, 2200 / k), S3 + k * ECHO, gain=0.46 * 0.3 ** k, send=0.9, xr=lp(r, 2200 / k), stem='lead')

# ---------------------------------------------------------------- rising pads and dissonant swells
l, r = riser(S3 - bt(13), 'E3')
add(l, bt(13), gain=0.20, send=0.7, xr=r, stem='riser')
l, r = riser(S4 - bt(24), 'E3')
add(l, bt(24), gain=0.36, send=0.7, xr=r, stem='riser')
for peak_bar, notes, rise, g in [(8, ['B4', 'C5'], 2.3, 0.26), (12, ['A#4', 'E5', 'F5'], 2.8, 0.40),
                                 (19, ['B4', 'C5'], 2.4, 0.44), (27, ['B4', 'C5', 'F#5'], 2.8, 0.50), (31, ['A#4', 'E5', 'F5'], 2.8, 0.50)]:
    l, r = swell(notes, rise)
    add(l, bt(peak_bar) - rise, gain=g, send=1.1, xr=r, stem='swell')

# ---------------------------------------------------------------- percussion (from bar 5, 14.1 s)
KICK = tom(52, dec=0.17, drop=2.7, click=0.65, room=0.12)
TOM = {n_: tom(hz(n_), dec=0.25, drop=1.6, click=0.45) for n_ in ('A2', 'G2', 'E2', 'D2')}
SN = [snare(1.0, 0.30) for _ in range(4)]                        # a few takes so repeats are not identical
SN_SOFT = [snare(1.0, 0.11) for _ in range(4)]
HAT, HAT_LONG, SHK = hat(0.011), hat(0.03), shaker()
PG = 1.0                                                         # percussion master level


def kick(t0, v):
    add(KICK, t0, gain=0.54 * v * PG, send=0.06, stem='kick+toms')


def tomhit(name, t0, v, pan=0.0):
    add(TOM[name], t0, pan=pan, gain=0.46 * v * PG, send=0.12, stem='kick+toms')


def snr(t0, v, soft=False):
    l_, r_ = (SN_SOFT if soft else SN)[int(rng.integers(4))]
    add(l_, t0, gain=0.42 * v * PG, send=0.14, xr=r_, stem='snare')


def tick(t0, v, long_=False, pan=0.25):
    add(HAT_LONG if long_ else HAT, t0, pan=pan, gain=0.30 * v * PG, send=0.15, stem='hat')


for b in range(5, 16):                                           # section 2: a heartbeat that grows
    t0 = bt(b); k = max(lvl(b), 0.88)                           # the drums arrive at full voice, the music grows under them
    kick(t0, 0.95 * k); kick(t0 + E8, 0.6 * k)                   # lub-dub
    snr(t0 + 2 * BEAT, 0.9 * k)                                  # gated snare on beat 3: slow and deliberate
    if b >= 9:
        tomhit('E2', t0 + 6 * E8, 0.7 * k, -0.3); tomhit('D2', t0 + 7 * E8, 0.85 * k, 0.3)   # pickup into the next bar
    if b >= 13:
        kick(t0 + 3 * E8, 0.6 * k); kick(t0 + 5 * E8, 0.65 * k)
        snr(t0 + 7 * E8 + S16, 0.4 * k, soft=True)               # ghost note
    for i in range(16):                                          # ticking: quarters, then eighths, then sixteenths
        on = (i % 4 == 0) if b < 7 else ((i % 2 == 0) if b < 11 else True)
        if on:
            tick(t0 + i * S16, (0.55 if i % 4 == 0 else (0.9 if i % 4 == 2 else 0.4)) * (0.8 + 0.03 * (b - 5)))
    if b >= 11:
        for i in range(8):
            add(SHK, t0 + i * E8 + S16, pan=-0.35, gain=0.055 * k * PG, send=0.2, stem='hat')
for i, nm in enumerate(['A2', 'G2', 'E2', 'D2']):                # bar 15: tom fill into section 3
    tomhit(nm, bt(15) + 3 * BEAT + i * S16, 0.75 + 0.1 * i, pan=-0.45 + 0.3 * i)

for b in range(16, 32):                                          # section 3: the march
    t0 = bt(b); k = lvl(b)
    for beat in range(4):
        kick(t0 + beat * BEAT, (1.0 if beat == 0 else 0.82) * k)
    snr(t0 + BEAT, 0.95 * k); snr(t0 + 3 * BEAT, 1.0 * k)        # backbeat on 2 and 4
    for i in (1, 3, 5, 7):                                       # low toms on the off-beats
        tomhit('E2' if i in (1, 5) else 'A2', t0 + i * E8, (0.42 if i in (1, 5) else 0.62) * k, -0.3 if i in (1, 5) else 0.3)
    if b % 2 == 1:                                               # a drag into beat 4 every second bar
        snr(t0 + 3 * BEAT - 2 * S16, 0.35 * k, soft=True); snr(t0 + 3 * BEAT - S16, 0.5 * k, soft=True)
    for i in range(16):
        tick(t0 + i * S16, (0.6 if i % 4 == 0 else (1.0 if i % 4 == 2 else 0.42)) * k, long_=(i == 14))
    for i in range(8):
        add(SHK, t0 + i * E8 + S16, pan=-0.35, gain=0.065 * k * PG, send=0.2, stem='hat')
    if b in (19, 23, 27):                                        # fills at the end of each phrase
        for i, nm in enumerate(['A2', 'G2', 'E2', 'D2']):
            tomhit(nm, t0 + 3 * BEAT + i * S16, 0.8 + 0.08 * i, pan=-0.45 + 0.3 * i)
for i in range(16):                                              # bar 31: snare roll and toms climbing into the last chord
    t0 = bt(31) + 2 * BEAT + i * S16 / 2
    snr(t0, 0.35 + 0.045 * i, soft=True)
    if i % 2 == 0:
        tomhit(['A2', 'G2', 'E2', 'D2'][(i // 2) % 4], t0, 0.6 + 0.04 * i, pan=-0.4 + 0.1 * (i // 2))

# ---------------------------------------------------------------- timpani at the section changes
def timpani(name, t0, v, pan=0.0, dur=3.6):
    add(timp(hz(name), dur), t0, pan=pan, gain=0.60 * v * PG, send=0.55, stem='timpani')


def roll(name, t0, t1, v0, v1):
    k = int((t1 - t0) / (S16 / 2))
    for i in range(k):
        timpani(name, t0 + i * S16 / 2 + rng.uniform(-0.006, 0.006), (v0 + (v1 - v0) * i / max(1, k - 1)) * rng.uniform(0.9, 1.05), pan=0.1, dur=1.3)


timpani('A2', S2, 0.75)                                          # percussion arrives
roll('E2', bt(15) + 2 * BEAT, S3, 0.12, 0.5)
timpani('A2', S3, 1.0); timpani('A1', S3, 0.45)                  # the full arrangement arrives
timpani('D2', bt(20), 0.7); timpani('A2', bt(24), 0.85); timpani('D2', bt(28), 0.8)
timpani('E2', bt(30), 0.7)
roll('E2', bt(31), S4, 0.15, 0.7)
timpani('A2', S4, 1.15, dur=5.5); timpani('A1', S4, 0.6, dur=5.5)   # the accent under the last chord
timpani('E2', S4 + 4 * BAR, 0.32, pan=-0.2, dur=4.5)             # one distant answer on E, which keeps it open

# ---------------------------------------------------------------- 4. sustained chord, 90.4 to 120 s
l, r = pad(['A2', 'E3', 'C4', 'G#4', 'B4', 'E5'], 16.5, a=0.12, r=12.0, dark=520, bright=2300,
           opening=((0, 0.85), (4.0, 0.6), (28.5, 0.08)))
add(l, S4, gain=0.44, send=0.8, xr=r, stem='pad')
l, r = choir(['E5', 'G#5', 'B5'], 15.5, a=0.6, r=11.0)
add(l, S4 - 0.1, gain=0.46, send=1.0, xr=r, stem='choir')
n = int(8.0 * SR); t = np.arange(n) / SR
sub = (np.sin(2 * np.pi * 55 * t) + 0.35 * np.sin(2 * np.pi * 110 * t) * np.exp(-t * 0.9)) * np.exp(-t * 0.45) * ramp(n, 0.02, 2.0)
add(sub, S4, gain=0.22, send=0.0, stem='bass')
add(air(22.0), S4 + 0.5, pan=0.2, gain=0.065, send=1.6, stem='shimmer')
for t0, nm, pan in [(92.4, 'G#6', 0.5), (95.1, 'B6', -0.45), (97.9, 'E7', 0.3), (100.6, 'G#6', -0.2), (103.8, 'B6', 0.4),
                    (107.0, 'E7', -0.5), (110.3, 'G#6', 0.1)]:
    add(bell(hz(nm)), t0, pan=pan, gain=0.045, send=3.0, stem='shimmer', dry_gain=0.3)
first = int(np.ceil((S4 + 5.0) / BEAT))
for k, bb in enumerate(range(first, first + 22)):                # the pulse returns alone and fades out
    add(hb, bb * BEAT, gain=0.14 * (1 - k / 22) ** 1.2, send=0.2, stem='heartbeat')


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
mix = np.stack([lp(mix[0], 10500, 4), lp(mix[1], 10500, 4)])
hiss = np.stack([lp(hp(rng.standard_normal(N), 700), 9000, 2), lp(hp(rng.standard_normal(N), 700), 9000, 2)])
mix += hiss * 10 ** (-58 / 20) / np.sqrt(np.mean(hiss ** 2))                                   # tape hiss, about 58 dB down
mid, side = 0.5 * (mix[0] + mix[1]), 0.5 * (mix[0] - mix[1])
mix = np.stack([mid + 0.8 * side, mid - 0.8 * side])

n_out = int(DUR * SR)
out = mix[:, :n_out].copy()
out *= ramp(n_out, 0.03, 4.0)
out *= 10 ** (-1.5 / 20) / np.max(np.abs(out))

pcm = (np.clip(out.T, -1, 1) * 32767).astype('<i2')
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()


# ---------------------------------------------------------------- level report (dry layers, before reverb)
def db(x):
    return 20 * np.log10(np.sqrt(np.mean(np.asarray(x, dtype=float) ** 2)) + 1e-12)


print('wrote %s  %.3f s  peak %.1f dBFS' % (sys.argv[1], n_out / SR, 20 * np.log10(np.max(np.abs(out)))))
SECS = [('opening', 0, S2), ('sec2', S2, S3), ('sec3', S3, S4), ('chord', S4, 115)]
print('layer levels (dB RMS, dry):  ' + ' | '.join(s[0] for s in SECS))
for name, x in sorted(STEMS.items()):
    print('  %-11s' % name + ' '.join('%7.1f' % db(x[int(a * SR):int(b * SR)]) for _, a, b in SECS))
PERC = ('kick+toms', 'snare', 'hat', 'timpani')
for nm, a, b in SECS[1:3]:
    p = sum(STEMS[k][int(a * SR):int(b * SR)].astype(float) for k in PERC)
    o = sum(v[int(a * SR):int(b * SR)].astype(float) for k, v in STEMS.items() if k not in PERC)
    print('percussion against everything else, %s: %+.1f dB' % (nm, db(p) - db(o)))
a, b = int(S3 * SR), int(S4 * SR)
o = sum(v[a:b].astype(float) for k, v in STEMS.items() if k != 'lead')
print('melody against everything else, sec3: %+.1f dB | reverb vs dry, sec3: %+.1f dB' % (db(STEMS['lead'][a:b]) - db(o), db(0.8 * wet[:, a:b]) - db(dry[:, a:b])))
if '--stems' in sys.argv:
    for name, x in STEMS.items():
        p = (np.clip(x[:n_out] / max(1e-9, np.max(np.abs(x))) * 0.7, -1, 1) * 32767).astype('<i2')
        w = wave.open(sys.argv[1].replace('.wav', '-stem-%s.wav' % name.replace('+', '-')), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(p.tobytes()); w.close()
