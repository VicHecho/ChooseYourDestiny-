#!/usr/bin/env python3
"""A Strange World · score cue 01 (night-time cold-case mood) · 2026-12-20

An original 50-second cue synthesized from scratch (no samples, no music model):
1980s analog-synth documentary score, A minor, 85 BPM.

  0.0 -  9.9 s   sparse opening: low warm pad, distant shimmer, faint heartbeat
  9.9 - 35.3 s   pulsing bass + slow arpeggio; rising pad, two dissonant swells, ticks, choir pad
 35.3 - 50.0 s   one sustained chord (A minor with a major 7th and 9th), reverb tail, no resolution

Usage:  python3 strange_world_score_20261220.py OUT.wav [--stems]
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
DUR = 50.0
N = int((DUR + 8.0) * SR)                      # working length, with room for tails
S2 = 14 * BEAT                                 # 9.88 s: bass and arpeggio enter
S3 = 50 * BEAT                                 # 35.29 s: the sustained chord
rng = np.random.default_rng(1985)

dry = np.zeros((2, N))
snd = np.zeros((2, N))                         # reverb send
STEMS = {}                                     # mono per-layer copies, for level checks only


# ---------------------------------------------------------------- helpers
def hz(name):
    semis = {'C': 0, 'C#': 1, 'D': 2, 'D#': 3, 'E': 4, 'F': 5, 'F#': 6, 'G': 7, 'G#': 8, 'A': 9, 'A#': 10, 'Bb': 10, 'B': 11}
    return 440.0 * 2 ** ((12 * (int(name[-1]) + 1) + semis[name[:-1]] - 69) / 12)


def add(xl, t0, pan=0.0, gain=1.0, send=0.3, xr=None, stem='misc', dry_gain=1.0):
    """Place a mono (or stereo) signal at t0 seconds. send = how much also goes to the reverb."""
    s = int(round(t0 * SR))
    if s >= N:
        return
    e = min(N, s + len(xl))
    if xr is None:
        l = xl[:e - s] * gain * np.sqrt(0.5 * (1 - pan)); r = xl[:e - s] * gain * np.sqrt(0.5 * (1 + pan))
    else:
        l = xl[:e - s] * gain; r = xr[:e - s] * gain
    dry[0, s:e] += l * dry_gain; dry[1, s:e] += r * dry_gain
    snd[0, s:e] += l * send; snd[1, s:e] += r * send
    STEMS.setdefault(stem, np.zeros(N, dtype=np.float32))[s:e] += ((l + r) * 0.5).astype(np.float32)


def ramp(n, a, r, hold=1.0):
    """Raised-cosine attack (a seconds) and release (r seconds) over n samples."""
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
    lo, hi = f0 * (1 - 0.5 / q), f0 * (1 + 0.5 / q)
    return sosfilt(butter(order, [lo, hi], btype='band', fs=SR, output='sos'), x)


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
    """Piecewise-linear automation: pts = [(seconds, value), ...] over n samples."""
    ts = np.array([p[0] for p in pts]) * SR; vs = np.array([p[1] for p in pts])
    return np.interp(np.arange(n), ts, vs)


# ---------------------------------------------------------------- instruments
def pad(notes, dur, a=1.5, r=2.5, dark=450, bright=1500, opening=((0, 0.3),), det=(-9, 0, 8)):
    """Analog-style pad: detuned saws, two filter settings blended by an automation curve, stereo chorus."""
    n = int((dur + r) * SR)
    x = np.zeros(n)
    for nm in notes:
        f = hz(nm)
        for c in det:
            x += saw(f * 2 ** (c / 1200), n, rng.random())
    x /= np.sqrt(len(notes) * len(det))
    o = curve(n, list(opening) if len(opening) > 1 else [(0, opening[0][1]), (dur + r, opening[0][1])])
    y = (1 - o) * lp(x, dark) + o * lp(x, bright)
    y *= ramp(n, a, r)
    return chorus(y, 11, 3.0, 0.47, 0.0), chorus(y, 14, 3.5, 0.61, 1.7)


def bass(f, dur, bright=1.0):
    """Pulsing synth bass: each partial dies faster the higher it is, like a filter closing on every note."""
    n = int(dur * SR); t = np.arange(n) / SR
    x = 0.15 * np.sin(2 * np.pi * f * t)
    for k in range(1, int(min(30, 5200 // f)) + 1):
        x += (1.0 / k ** 0.85) * np.exp(-t * (0.9 + 2.3 * (k - 1) ** 1.15 / bright)) * np.sin(2 * np.pi * k * f * t + 0.3 * k)
    x *= ramp(n, 0.006, 0.05) * (0.75 + 0.25 * np.exp(-t * 6))
    return np.tanh(1.3 * x) / 1.3


def pluck(f, dur=1.1, duty=0.32, bright=1.0):
    """Arpeggio voice: a pulse wave whose upper partials decay quickly."""
    n = int(dur * SR); t = np.arange(n) / SR
    x = np.zeros(n)
    for k in range(1, int(min(36, 9000 // f)) + 1):
        a = (2 / (k * np.pi)) * np.sin(np.pi * k * duty)
        x += a * np.exp(-t * (2.6 + 1.5 * (k - 1) / bright)) * np.sin(2 * np.pi * k * f * t)
    return x * ramp(n, 0.004, 0.08)


def choir(notes, dur, a=2.5, r=3.0):
    """Choir-like pad: saws with slow vibrato through three vowel formants ("oh")."""
    n = int((dur + r) * SR); t = np.arange(n) / SR
    x = np.zeros(n)
    for nm in notes:
        f = hz(nm)
        for c in (-14, -6, 0, 5, 13):
            vib = (c + 11 * np.minimum(1, t / 2.0) * np.sin(2 * np.pi * (4.7 + 0.6 * rng.random()) * t + 6.28 * rng.random())) / 1200
            x += saw(f * 2 ** vib, n, rng.random())
    x /= np.sqrt(len(notes) * 5)
    y = 1.0 * bp(x, 520, 4) + 0.7 * bp(x, 950, 5) + 0.22 * bp(x, 2700, 7)
    y = lp(y, 5200, 2) * ramp(n, a, r)
    return chorus(y, 9, 2.5, 0.38, 0.5), chorus(y, 13, 3.0, 0.52, 2.3)


def bell(f, dur=2.2):
    """Distant shimmer ping: three inharmonic sine partials."""
    n = int(dur * SR); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) * np.exp(-t * 2.2) + 0.45 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-t * 3.6) \
        + 0.2 * np.sin(2 * np.pi * 5.4 * f * t) * np.exp(-t * 6.0)
    return x * ramp(n, 0.01, 0.1)


def heartbeat():
    """One soft 'lub-dub'. A little low-mid knock is mixed in so it survives small speakers."""
    def thump(f0, f1, tau, n):
        t = np.arange(n) / SR
        f = f1 + (f0 - f1) * np.exp(-t / 0.03)
        body = np.tanh(2.2 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-t / tau)      # a little grit adds overtones
        knock = bp(rng.standard_normal(n), 240, 1.4) * np.exp(-t / 0.022) * 0.9
        return (body + knock) * ramp(n, 0.004, 0.03)
    n = int(0.55 * SR); x = np.zeros(n)
    a = thump(68, 44, 0.07, int(0.3 * SR)); b = thump(76, 50, 0.055, int(0.3 * SR))
    x[:len(a)] += a
    s = int(0.19 * SR); x[s:s + len(b)] += 0.62 * b[:n - s]
    return lp(x, 520, 2)


def tick(kind='hat'):
    if kind == 'hat':
        n = int(0.05 * SR); t = np.arange(n) / SR
        return hp(rng.standard_normal(n), 7000, 4) * np.exp(-t / 0.009) * ramp(n, 0.0005, 0.01)
    n = int(0.09 * SR); t = np.arange(n) / SR                    # 'clock': a small woody click
    return (np.sin(2 * np.pi * 1850 * t) * np.exp(-t / 0.012) + 0.5 * np.sin(2 * np.pi * 2900 * t) * np.exp(-t / 0.006)
            + 0.25 * hp(rng.standard_normal(n), 3000) * np.exp(-t / 0.004)) * ramp(n, 0.0005, 0.02)


def swell(notes, rise, fall=0.5):
    """Dissonant swell: a small cluster that grows, opens up and drops away."""
    n = int((rise + fall) * SR); t = np.arange(n) / SR
    x = np.zeros(n)
    for nm in notes:
        for c in (-11, 0, 9):
            x += saw(hz(nm) * 2 ** (c / 1200), n, rng.random())
    x /= np.sqrt(len(notes) * 3)
    o = np.clip(t / rise, 0, 1) ** 2
    y = (1 - o) * lp(x, 500) + o * lp(x, 2600)
    env = np.where(t < rise, (t / rise) ** 2.2, 0.5 + 0.5 * np.cos(np.pi * np.clip((t - rise) / fall, 0, 1)))
    y *= env
    return chorus(y, 10, 3, 0.9, 0.0), chorus(y, 12, 3, 1.1, 2.0)


def riser(dur):
    """Rising pad: noise bands that hand over to each other from low to high, plus saws gliding up an octave."""
    n = int(dur * SR); t = np.arange(n) / SR
    noise = rng.standard_normal(n); x = np.zeros(n)
    centers = np.geomspace(320, 3800, 9)
    for i, fc in enumerate(centers):
        when = dur * (i + 0.5) / len(centers)
        x += bp(noise, fc, 5) * np.exp(-0.5 * ((t - when) / (dur / len(centers) * 1.1)) ** 2)
    f = hz('E3') * 2 ** (t / dur)
    g = np.zeros(n)
    for c in (-12, 0, 10):
        g += saw(f * 2 ** (c / 1200), n, rng.random())
    g = lp(g / np.sqrt(3), 1400)
    y = (0.55 * x + 0.8 * g) * (t / dur) ** 1.6
    y *= ramp(n, 0.5, 0.25)
    return chorus(y, 10, 3, 0.31, 0.0), chorus(y, 13, 3, 0.43, 1.2)


def air(dur):
    """High, airy bed for the 'distant shimmer'."""
    n = int(dur * SR); t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 7200, 2.2) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.23 * t)) * (0.75 + 0.25 * np.sin(2 * np.pi * 3.1 * t))
    return x * ramp(n, min(3.0, dur / 3), min(3.5, dur / 3))


# ---------------------------------------------------------------- 1. opening, 0 to 9.9 s
l, r = pad(['A2', 'E3', 'A3'], S2 + 1.0, a=4.5, r=2.5, dark=420, bright=1300, opening=((0, 0.08), (6, 0.3), (S2 + 3.5, 0.6)))
add(l, 0.0, gain=0.20, send=0.6, xr=r, stem='pad')
n = int((S2 + 2.0) * SR); t = np.arange(n) / SR                  # a quiet low A underneath
add(np.sin(2 * np.pi * 55 * t) * ramp(n, 5.0, 3.0), 0.0, gain=0.085, send=0.0, stem='pad')
l, r = pad(['C4', 'E4'], S2 - 4.6, a=3.5, r=2.5, dark=600, bright=1700, opening=((0, 0.15), (S2 - 2, 0.55)))
add(l, 5.0, gain=0.15, send=0.8, xr=r, stem='pad')
add(air(11.5), 0.3, pan=-0.2, gain=0.075, send=1.6, stem='shimmer')
for t0, nm, pan in [(2.1, 'E6', -0.5), (3.9, 'A6', 0.45), (5.3, 'B6', -0.25), (6.6, 'E7', 0.6), (7.9, 'C7', -0.6), (8.8, 'A6', 0.2), (9.45, 'E7', -0.35)]:
    add(bell(hz(nm)), t0, pan=pan, gain=0.050, send=3.0, stem='shimmer', dry_gain=0.3)
hb = heartbeat()
for b in range(2, 14):                                           # faint, a little stronger as it goes
    add(hb, b * BEAT, gain=0.13 + 0.007 * (b - 2), send=0.18, stem='heartbeat')
n = int(1.6 * SR); t = np.arange(n) / SR                         # a soft breath of noise into the entry
add(bp(rng.standard_normal(n), 2400, 1.2) * (t / 1.6) ** 3 * ramp(n, 0.01, 0.06), S2 - 1.6, gain=0.07, send=1.0, stem='riser')

# ---------------------------------------------------------------- 2. build, 9.9 to 35.3 s (nine bars)
PADS = [(['A2', 'E3', 'A3', 'C4', 'E4'], 0, 2), (['A2', 'F3', 'A3', 'C4', 'F4'], 2, 2), (['A2', 'D3', 'A3', 'D4', 'F4'], 4, 2),
        (['G#2', 'E3', 'B3', 'D4', 'E4'], 6, 1), (['G#2', 'E3', 'B3', 'D4', 'F4'], 7, 2)]
for notes, b0, nb in PADS:
    lo, hi = 0.25 + 0.065 * b0, 0.25 + 0.065 * (b0 + nb)
    l, r = pad(notes, nb * BAR, a=0.9, r=1.3, dark=650, bright=2600, opening=((0, lo), (nb * BAR + 1.3, hi)))
    add(l, S2 + b0 * BAR - 0.25, gain=0.24 + 0.014 * b0, send=0.5, xr=r, stem='pad')

ROOT = ['A1', 'A1', 'F1', 'F1', 'D2', 'D2', 'E2', 'E2', 'E2']
for b in range(9):
    for i in range(8):
        g = (0.27 + 0.018 * b) * (1.0 if i % 2 == 0 else 0.82) * (1.12 if i == 0 else 1.0)
        if b == 0:
            g *= 0.45 + 0.55 * i / 7                             # fades in over its first bar
        add(bass(hz(ROOT[b]), E8 * 0.92, bright=0.85 + 0.11 * b), S2 + b * BAR + i * E8, gain=g, send=0.10, stem='bass')

ARP = {0: ['A3', 'E4', 'A4', 'C5'], 1: ['B4', 'A4', 'E4', 'C4'],                              # quarter notes first
       2: ['A3', 'C4', 'F4', 'A4', 'C5', 'A4', 'F4', 'C4'], 3: ['A3', 'C4', 'F4', 'B4', 'C5', 'A4', 'F4', 'C4'],
       4: ['A3', 'D4', 'F4', 'A4', 'D5', 'A4', 'F4', 'D4'], 5: ['A3', 'D4', 'F4', 'A4', 'E5', 'D5', 'A4', 'F4'],
       6: ['G#3', 'B3', 'E4', 'G#4', 'B4', 'G#4', 'E4', 'B3'], 7: ['G#3', 'B3', 'D4', 'F4', 'G#4', 'F4', 'D4', 'B3'],
       8: ['B3', 'D4', 'F4', 'G#4', 'B4', 'D5', 'F5', 'G#5']}
ECHO = 3 * E8 / 2                                                # dotted-eighth tape echo
for b, notes in ARP.items():
    step = BAR / len(notes)
    for i, nm in enumerate(notes):
        t0 = S2 + b * BAR + i * step
        g = (0.33 + 0.022 * b) * (1.0 if i % 2 == 0 else 0.85)
        if b == 8:
            g *= 0.9 + 0.5 * i / 7                               # the last bar climbs and gets louder
        v = pluck(hz(nm), 1.1, bright=1.25 + 0.1 * b)
        pan = -0.35 if i % 2 == 0 else 0.35
        add(v, t0, pan=pan, gain=g, send=0.55, stem='arp')
        for k in (1, 2, 3):                                      # echoes: quieter, duller, swapping sides
            if t0 + k * ECHO < S3 + 1.6:
                add(lp(v, 2600 / k), t0 + k * ECHO, pan=-pan if k % 2 else pan, gain=g * 0.38 ** k, send=0.9, stem='arp')

hat, clock = tick('hat'), tick('clock')
for b in range(9):
    for i in range(8):
        add(hat, S2 + b * BAR + i * E8, pan=0.25, gain=(0.150 + 0.010 * b) * (1.0 if i % 2 else 0.55), send=0.25, stem='ticks')
    if b >= 2:
        for beat in (1, 3):
            add(clock, S2 + b * BAR + beat * BEAT, pan=-0.3, gain=0.150 + 0.006 * b, send=0.6, stem='ticks')

l, r = choir(['A5'], 2 * BAR - 0.3, a=3.0, r=1.6)                # choir pad comes in on the D minor bars
add(l, S2 + 4 * BAR, gain=0.40, send=0.9, xr=r, stem='choir')
l, r = choir(['E5', 'G#5', 'B5'], 3 * BAR + 7.2, a=3.2, r=6.0)   # ...then holds E, G sharp, B straight through the last chord
add(l, S2 + 6 * BAR - 0.3, gain=0.56, send=1.0, xr=r, stem='choir')

l, r = riser(S3 - (S2 + 4 * BAR))
add(l, S2 + 4 * BAR, gain=0.35, send=0.7, xr=r, stem='riser')

l, r = swell(['B4', 'C5'], 2.3)                                  # swell 1: B against C over the F chord, peak at 18.4 s
add(l, S2 + 3 * BAR - 2.3, gain=0.42, send=1.1, xr=r, stem='swell')
l, r = swell(['A#4', 'E5', 'F5'], 2.8)                           # swell 2: B flat, E, F over the E chord, peak at 29.6 s
add(l, S2 + 7 * BAR - 2.8, gain=0.50, send=1.1, xr=r, stem='swell')

# ---------------------------------------------------------------- 3. sustained chord, 35.3 to 50 s
l, r = pad(['A2', 'E3', 'C4', 'G#4', 'B4', 'E5'], 6.2, a=0.12, r=6.5, dark=520, bright=2300,
           opening=((0, 0.8), (3.0, 0.55), (12.7, 0.1)))
add(l, S3, gain=0.40, send=0.8, xr=r, stem='pad')
n = int(6.0 * SR); t = np.arange(n) / SR                         # a low A that swells out of the downbeat and sinks away
sub = (np.sin(2 * np.pi * 55 * t) + 0.35 * np.sin(2 * np.pi * 110 * t) * np.exp(-t * 0.9)) * np.exp(-t * 0.55) * ramp(n, 0.02, 1.5)
add(sub, S3, gain=0.20, send=0.0, stem='bass')
add(air(11.0), S3 + 0.5, pan=0.2, gain=0.065, send=1.6, stem='shimmer')
for t0, nm, pan in [(36.9, 'G#6', 0.5), (39.2, 'B6', -0.45), (41.5, 'E7', 0.3), (43.6, 'G#6', -0.2)]:
    add(bell(hz(nm)), t0, pan=pan, gain=0.045, send=3.0, stem='shimmer', dry_gain=0.3)
for k, b in enumerate(range(52, 64)):                            # the heartbeat comes back and fades
    add(hb, b * BEAT, gain=0.13 * (1 - k / 12) ** 1.3, send=0.2, stem='heartbeat')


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


snd = np.stack([hp(snd[0], 170), hp(snd[1], 170)])               # keep the low end out of the hall so it stays clear
wet = np.stack([fftconvolve(snd[0], hall(11))[:N], fftconvolve(snd[1], hall(23))[:N]])
mix = dry + 0.80 * wet

# ---------------------------------------------------------------- 1980s broadcast finish
mix = np.stack([hp(mix[0], 32), hp(mix[1], 32)])
i = np.arange(N); tt = i / SR                                    # tape wow and flutter (a few cents)
d = (2.0 + 0.6 * np.sin(2 * np.pi * 0.55 * tt) + 0.03 * np.sin(2 * np.pi * 6.3 * tt + 1.0)) * SR / 1000.0
mix = np.stack([np.interp(i - d, i, mix[0], left=0.0), np.interp(i - d, i, mix[1], left=0.0)])
peak = np.max(np.abs(mix)); mix = np.tanh(1.25 * mix / peak) / np.tanh(1.25)                  # gentle tape saturation
mix = mix + 0.45 * np.stack([hp(mix[0], 3000), hp(mix[1], 3000)])                              # a little presence
mix = np.stack([lp(mix[0], 10500, 4), lp(mix[1], 10500, 4)])                                   # band-limited like a broadcast master
hiss = np.stack([lp(hp(rng.standard_normal(N), 700), 9000, 2), lp(hp(rng.standard_normal(N), 700), 9000, 2)])
mix += hiss * 10 ** (-60 / 20) / np.sqrt(np.mean(hiss ** 2))                                   # tape hiss, about 60 dB down
mid, side = 0.5 * (mix[0] + mix[1]), 0.5 * (mix[0] - mix[1])
mix = np.stack([mid + 0.8 * side, mid - 0.8 * side])                                           # slightly narrowed stereo

n_out = int(DUR * SR)
out = mix[:, :n_out].copy()
out *= ramp(n_out, 0.03, 3.6)                                    # ends in silence at exactly 50 s
out *= 10 ** (-3 / 20) / np.max(np.abs(out))                     # raw peak at -3 dBFS

pcm = (np.clip(out.T, -1, 1) * 32767).astype('<i2')
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()

# ---------------------------------------------------------------- level report (dry layers, before reverb)
def db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)


print('wrote %s  %.3f s  peak %.1f dBFS' % (sys.argv[1], n_out / SR, 20 * np.log10(np.max(np.abs(out)))))
print('layer levels (dB RMS, dry):   opening | build | chord')
for name, x in sorted(STEMS.items()):
    a, b, c = x[:int(S2 * SR)], x[int(S2 * SR):int(S3 * SR)], x[int(S3 * SR):int(46 * SR)]
    print('  %-10s %7.1f %7.1f %7.1f' % (name, db(a), db(b), db(c)))
print('reverb vs dry in the build: %.1f dB' % (db(0.8 * wet[:, int(S2 * SR):int(S3 * SR)]) - db(dry[:, int(S2 * SR):int(S3 * SR)])))
def at(name, t0, t1):
    a, b = int(t0 * SR), int(t1 * SR)
    others = sum(v[a:b].astype(float) for k, v in STEMS.items() if k != name)
    return db(STEMS[name][a:b].astype(float)) - db(others)
print('against the rest of the dry mix (dB):  swell 1 peak %+.1f | swell 2 peak %+.1f | riser last 2 s %+.1f | choir last bar %+.1f | heartbeat 6-9 s %+.1f | ticks bar 5 %+.1f | arp bar 3 %+.1f' % (
    at('swell', S2 + 3 * BAR - 0.7, S2 + 3 * BAR), at('swell', S2 + 7 * BAR - 0.7, S2 + 7 * BAR), at('riser', S3 - 2, S3),
    at('choir', S3 - BAR, S3), at('heartbeat', 6, 9), at('ticks', S2 + 5 * BAR, S2 + 6 * BAR), at('arp', S2 + 3 * BAR, S2 + 4 * BAR)))
if '--stems' in sys.argv:
    for name, x in STEMS.items():
        p = (np.clip(x[:n_out] / max(1e-9, np.max(np.abs(x))) * 0.7, -1, 1) * 32767).astype('<i2')
        w = wave.open(sys.argv[1].replace('.wav', '-stem-%s.wav' % name), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(p.tobytes()); w.close()
