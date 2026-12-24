#!/usr/bin/env python3
"""A Strange World · theme sketches, cue 07 · 2026-12-24

Vic on cue 06: "I like the string portion. I want something like the unsolved mysteries theme but unique. I don't like these two."
So: no humming, no claps. The slide guitar leads. What we took from that theme is how it works, not its notes: drive from the first
second, a pattern that feels stuck in place, the tritone, and a turn to a chord you do not expect (E minor to C minor). Their synth
howls; ours is a slide guitar. The three tunes are new.

  Tune 1 "the howl"      falls from the top, again and again
  Tune 2 "the question"  climbs and stops, as if asking
  Tune 3 "the circle"    turns around one note and can't get away from it

Usage:  python3 strange_world_score_cue07_20261224.py OUT.wav --tune 1|2|3      needs numpy, scipy, ffmpeg
"""
import sys, wave, json, os, subprocess
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

SR = 48000
BPM = 112.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT
E8 = BEAT / 2
S16 = BEAT / 4
DUR = 27.0
N = int((DUR + 8.0) * SR)
S1, SBRK, S3, S4 = 2 * BAR, 6 * BAR, 8 * BAR, 10 * BAR
rng = np.random.default_rng(1986)

dry = np.zeros((2, N))
snd = np.zeros((2, N))                         # reverb send
STEMS = {}
TUNE = int(sys.argv[sys.argv.index('--tune') + 1]) if '--tune' in sys.argv else 1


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
    f = f * 2 ** (7.0 * np.sin(2 * np.pi * 5.3 * t) / 1200)
    x = saw(f * 2 ** (-6 / 1200), n, rng.random()) + saw(f * 2 ** (7 / 1200), n, rng.random()) + 0.45 * saw(f / 2, n, rng.random())
    y = lp(x / 2.2, bright) * lp(amp, 40, 1)
    return chorus(y, 8, 2.2, 0.7, 0.0), chorus(y, 11, 2.6, 0.85, 1.9)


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


# ---------------------------------------------------------------- people: humming voices, claps, stomps, and a slide guitar
def smooth_noise(n, hz_, r_):
    k = max(2, int(n / SR * hz_) + 3); return np.interp(np.arange(n) / SR * hz_, np.arange(k), r_.standard_normal(k))


def track(notes, glide=0.09, scoop=1.0, late=0.0):
    """Pitch and loudness over time for a line of notes [(name or None, beats)], sliding between notes the way a voice does."""
    n = int((sum(b for _, b in notes) * BEAT + 1.2) * SR); f = np.zeros(n); amp = np.zeros(n); new_ = []; pos = late; prev = None; blue = {}
    for nm, beats in notes:
        a, b = int(pos * SR), min(n, int((pos + beats * BEAT) * SR))
        if nm is not None:
            tgt = hz(nm) * 2 ** (blue.get(nm[:-1], 0) / 1200); tt = np.arange(b - a) / SR; st_ = prev if prev else tgt * 2 ** (-1.6 * scoop / 12); f[a:b] = tgt * (st_ / tgt) ** np.exp(-tt / (glide * (1.0 if prev else 0.8)))
            e = 0.80 + 0.20 * np.sin(np.pi * np.clip(tt / max(0.2, beats * BEAT), 0, 1)); na = int((0.10 if prev is None else 0.03) * SR); e[:na] *= np.linspace(0.0 if prev is None else 0.7, 1, na); amp[a:b] = e; new_.append(a); prev = tgt; last = b
        else: prev = None
        pos += beats * BEAT
    f[f == 0] = np.nan; i = np.arange(n); ok = ~np.isnan(f); f = np.interp(i, i[ok], f[ok]); amp = lp(np.pad(amp, (0, 0)), 9, 1); return f, np.clip(amp, 0, None), new_


#            centre, width, level   the shape of a closed-mouth hum, and of an open "oo" for when the room swells
FORM = {'mm': ((260, 90, 1.0), (980, 160, 0.10), (2150, 260, 0.055), (3100, 400, 0.02)), 'oo': ((330, 110, 1.0), (800, 140, 0.34), (2350, 260, 0.06), (3200, 400, 0.025)), 'ah': ((640, 140, 1.0), (1080, 160, 0.62), (2500, 260, 0.14), (3300, 380, 0.07))}


def voice(notes, seed, oct_=0, vowel='mm', open_to=None, high=1.0, vib=20, late=0.0):
    """One person humming. Built from the harmonics of a voice, with a scoop into each phrase, late vibrato, unsteady pitch and breath."""
    r_ = np.random.default_rng(seed); f, amp, _ = track(notes, glide=r_.uniform(0.06, 0.12), late=max(0, late + r_.uniform(-0.01, 0.045))); n = len(f); t = np.arange(n) / SR
    vr = r_.uniform(4.6, 5.6); depth = vib * r_.uniform(0.7, 1.2) * np.clip(lp(amp, 1.2, 1), 0, 1)
    f = f * 2 ** oct_ * 2 ** ((depth * np.sin(2 * np.pi * vr * t + 6.28 * r_.random()) + 9 * smooth_noise(n, 3.0, r_) + 4 * smooth_noise(n, 11.0, r_) + r_.uniform(-7, 7)) / 1200)
    ph = 2 * np.pi * np.cumsum(f) / SR; grid = np.linspace(40, 6000, 1500); size = r_.uniform(0.94, 1.07)
    env = lambda v: sum(g * np.exp(-0.5 * ((grid / size - c) / w) ** 2) + g * 0.10 / (1 + ((grid / size - c) / (2.2 * w)) ** 2) for c, w, g in FORM[v])
    e0, e1 = env(vowel), env(open_to or vowel); mixv = np.clip(amp, 0, 1) if open_to else np.zeros(n); x = np.zeros(n)
    for k in range(1, int(5200 / f.min()) + 1):
        fk = f * k; a = (1 - mixv) * np.interp(fk, grid, e0) + mixv * np.interp(fk, grid, e1); x += a * k ** (-0.55 / high) * np.sin(k * ph + 0.7 * k) * (fk < 6000)
    x *= amp * (1 + 0.06 * smooth_noise(n, 7.0, r_)); breath = bp(r_.standard_normal(n), 1500, 0.9) * lp(np.abs(np.diff(amp, prepend=0)) * SR, 6, 1) * 0.010; y = x + np.clip(breath, -0.05, 0.05) + 0.004 * bp(r_.standard_normal(n), 2600, 1.2) * amp
    return y / (np.percentile(np.abs(y), 99.5) + 1e-9)


def people(notes, t0, gain, who, vowel='mm', open_to=None, send=0.5, stem='voices', late=0.0):
    """who = [(octave, how many, level)]"""
    s_ = int(t0 * 1000) % 9973; i = 0
    for oct_, count, lev in who:
        for c in range(count):
            pan = 0.0 if count == 1 else -0.7 + 1.4 * c / (count - 1) + (0.1 if oct_ else -0.1); add(voice(notes, s_ + 31 * i + 7, oct_, vowel, open_to, late=late), t0, pan=float(np.clip(pan, -0.8, 0.8)), gain=gain * lev / np.sqrt(count), send=send, stem=stem); i += 1


def cylinder(x, seed=3):
    """What an old recording cylinder does to a voice: a narrow horn, wobble, a scratch on every turn, crackle."""
    r_ = np.random.default_rng(seed); n = len(x); i = np.arange(n); t = i / SR; d = (5 + 0.55 * np.sin(2 * np.pi * 2.67 * t) + 0.9 * np.sin(2 * np.pi * 0.7 * t)) * SR / 1000; y = np.interp(i - d, i, x, left=0.0)
    y = np.tanh(2.6 * bp(lp(hp(y, 420, 3), 2700, 3), 1100, 0.75)) * 0.8; return y


def crackle(dur, seed=4):
    r_ = np.random.default_rng(seed); n = int(dur * SR); x = np.zeros(n); k = int(dur * 55); x[r_.integers(0, n, k)] = r_.standard_normal(k) * r_.random(k) ** 3 * 9; turn = 60 / 160
    for m in range(int(dur / turn) + 1):
        a = int((m * turn + r_.uniform(-.004, .004)) * SR)
        if a < n: x[a:a + 40] += 2.2 * r_.standard_normal(len(x[a:a + 40]))
    return bp(x, 2400, 0.7) + 0.05 * bp(r_.standard_normal(n), 1800, 0.6)


def slide(notes, seed=1, bright=1.0, glide=0.055):
    """A steel-bodied guitar played with a slide: every note is picked and slid into, then shaken at the end."""
    r_ = np.random.default_rng(seed); f, amp, hits = track(notes, glide=glide, scoop=1.25); n = len(f); t = np.arange(n) / SR; since = np.zeros(n); last = 0
    idx = np.zeros(n, int)
    for h in hits: idx[h:] = h
    since = (np.arange(n) - idx) / SR; f = f * 2 ** ((26 * np.clip((since - 0.28) / 0.3, 0, 1) * np.sin(2 * np.pi * 5.7 * t)) / 1200); ph = 2 * np.pi * np.cumsum(f) / SR; x = np.zeros(n)
    for k in range(1, 26):
        fk = f * k; x += np.abs(np.sin(np.pi * k * 0.17)) * k ** -0.75 * np.exp(-since * (0.55 + 0.30 * k / bright)) * np.sin(k * ph * (1 + 0.00008 * k * k)) * (fk < 9000)
    on = np.zeros(n); on[hits[0]:] = 1; end = int((sum(b for _, b in notes) * BEAT + 0.55) * SR); on[end:] *= np.exp(-(np.arange(n - end)) / (0.12 * SR)) if end < n else 1
    for h in hits: m = min(n - h, int(0.03 * SR)); x[h:h + m] += 0.55 * bp(r_.standard_normal(int(0.03 * SR)), 2400, 0.8)[:m] * np.exp(-np.arange(m) / (0.006 * SR))
    gaps = lp((amp > 0.12).astype(float), 14, 1); x = x * on * (0.25 + 0.75 * gaps); scrape = 0.02 * bp(r_.standard_normal(n), 3300, 1.5) * np.clip(np.abs(np.gradient(np.log2(f)) * SR) * 0.6, 0, 1); x = x + scrape * on
    y = 0.55 * x + 0.75 * bp(x, 410, 2.2) + 0.55 * bp(x, 980, 2.6) + 0.35 * bp(x, 2300, 2.4); return np.tanh(1.5 * y / (np.percentile(np.abs(y), 99.7) + 1e-9)) / 1.05


def clap(t0, v, seed):
    """Five people clapping, not quite together."""
    r_ = np.random.default_rng(seed)
    for p in range(5):
        n = int(0.16 * SR); t = np.arange(n) / SR; x = np.zeros(n); fc = r_.uniform(900, 1900)
        for q in range(3): a = int(r_.uniform(0, 0.007) * SR); x[a:] += r_.standard_normal(n - a) * np.exp(-t[:n - a] / r_.uniform(0.006, 0.016))
        y = bp(x, fc, 1.2) + 0.45 * bp(x, fc * 2.1, 1.4); add(y / np.max(np.abs(y)), t0 + r_.uniform(-0.012, 0.018), pan=-0.8 + 0.4 * p, gain=0.40 * v, send=0.75, stem='claps')
    HITS.append(('clap', round(float(t0), 4), v))


def stomp(t0, v, seed):
    """Boots on floorboards."""
    r_ = np.random.default_rng(seed)
    for p in range(3):
        n = int(0.34 * SR); t = np.arange(n) / SR; f0 = r_.uniform(62, 78); x = np.sin(2 * np.pi * np.cumsum(f0 * (1 + 0.9 * np.exp(-t / 0.018))) / SR) * np.exp(-t / 0.075) + 0.55 * bp(r_.standard_normal(n), r_.uniform(210, 330), 1.3) * np.exp(-t / 0.028) + 0.10 * bp(r_.standard_normal(n), 1400, 1.2) * np.exp(-t / 0.010)
        add(np.tanh(1.6 * x), max(0, t0 + r_.uniform(-0.008, 0.012)), pan=-0.4 + 0.4 * p, gain=0.26 * v, send=0.30, stem='stomps')
    HITS.append(('stomp', round(float(t0), 4), v))


def bowed(f, dur, seed, bite=1.0):
    """A short bow stroke by a small group of low strings."""
    r_ = np.random.default_rng(seed); n = int((dur + 0.12) * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for c in (-13, -5, 2, 9, 15): x += saw(f * 2 ** ((c + r_.uniform(-3, 3)) / 1200) * (1 + 0.004 * np.exp(-t / 0.02)), n, r_.random())
    x = x / 2.2 + 0.22 * bite * bp(r_.standard_normal(n), 3000, 0.8) * np.exp(-t / 0.018); o = np.exp(-t / 0.09); y = o * lp(x, 4200) + (1 - o) * lp(x, 1300); y = 0.5 * y + 0.7 * bp(y, 290, 1.6) + 0.5 * bp(y, 640, 1.8) + 0.35 * bp(y, 1500, 1.6)
    return y * ramp(n, 0.010, 0.09) * (0.35 + 0.65 * np.exp(-t / (0.55 * dur)))


def shiver(notes, dur, seed, a=1.0, r=0.5):
    """High strings trembling on a held note."""
    r_ = np.random.default_rng(seed); n = int((dur + r) * SR); t = np.arange(n) / SR; out_ = [np.zeros(n), np.zeros(n)]
    for nm in notes:
        for p in range(6):
            x = lp(saw(hz(nm) * 2 ** ((r_.uniform(-12, 12) + 6 * np.sin(2 * np.pi * r_.uniform(4.8, 6) * t)) / 1200), n, r_.random()), 5200); trem = 0.45 + 0.55 * np.clip(np.sin(2 * np.pi * np.cumsum(r_.uniform(10.5, 13.5) + 0.8 * smooth_noise(n, 2, r_)) / SR + 6.28 * r_.random()), -0.6, 1)
            for c in (0, 1): out_[c] += x * trem * (0.8 if p % 2 == c else 0.35)
    k = np.sqrt(6 * len(notes)); e_ = ramp(n, a, r); return hp(out_[0] / k * e_, 300), hp(out_[1] / k * e_, 300)


# ---------------------------------------------------------------- form: ten bars and a last hit, E minor
#   bars 0-1  the hit; the engine starts at once; the guitar's opening howl      bars 2-5  the tune over a chord that will not move
#   bars 6-7  C minor, from nowhere                                              bars 8-9  the climb       bar 10  the last hit
CH = ['Em', 'Em', 'Em', 'Em', 'Em', 'Em', 'Cm', 'Cm', 'B', 'B']
VOICE = {'Em': ['E2', 'B2', 'E3', 'G3', 'B3'], 'Cm': ['C2', 'C3', 'G3', 'C4', 'D#4'], 'B': ['B1', 'F#3', 'A3', 'C4', 'D#4']}
ROOT = {'Em': 'E1', 'Cm': 'C2', 'B': 'B1'}
#        the stuck pattern: eight strokes a bar, with the sour note (the tritone) landing off the beat
PAT = {'Em': ['E3', 'E3', 'B3', 'E3', 'E3', 'A#3', 'E3', 'G3'], 'Cm': ['C3', 'C3', 'G3', 'C3', 'C3', 'F#3', 'C3', 'D#3'], 'B': ['B2', 'B2', 'F#3', 'B2', 'B2', 'F3', 'B2', 'C3']}
bt = lambda b: b * BAR
st = lambda b, i: b * BAR + i * S16
TUNES = {1: ([('E5', 2.0), ('A#4', 5.0), (None, 1)],
             [('E5', 2.5), ('D5', 0.5), ('B4', 1), ('A#4', 3), (None, 1), ('E5', 2.5), ('D5', 0.5), ('G4', 1), ('A4', 1), ('A#4', 1), ('B4', 2), ('G5', 3), ('D#5', 1), ('D5', 1), ('C5', 1), ('G4', 2), ('F#5', 2), ('D#5', 1), ('C5', 1), ('B4', 2), ('C5', 1), ('D#5', 1)], [('E5', 1.5), ('A#4', 5)]),
         2: ([('E4', 1.0), ('A#4', 2.0), ('E5', 4.0), (None, 1)],
             [('E4', 0.75), ('G4', 0.75), ('A#4', 1.5), ('A4', 1), ('B4', 3), (None, 1), ('E4', 0.75), ('G4', 0.75), ('A#4', 1.5), ('D5', 1), ('E5', 3), (None, 1), ('G4', 0.75), ('C5', 0.75), ('D#5', 1.5), ('D5', 1), ('G5', 3), (None, 1),
              ('F#5', 0.75), ('D#5', 0.75), ('C5', 1.5), ('A4', 1), ('B4', 1), ('D#5', 1), ('F#5', 1), ('A5', 1)], [('B5', 5)]),
         3: ([('B4', 3.0), ('A#4', 1.0), ('B4', 3.0), (None, 1)],
             [('B4', 1.5), ('C5', 0.5), ('B4', 1), ('A#4', 1), ('B4', 1.5), ('E5', 1.5), (None, 1), ('B4', 1.5), ('C5', 0.5), ('B4', 1), ('A#4', 1), ('G4', 1.5), ('A4', 0.5), ('B4', 2), ('C5', 1.5), ('D5', 0.5), ('C5', 1), ('B4', 1), ('D#5', 1.5), ('G5', 1.5), (None, 1),
              ('F#5', 1.5), ('G5', 0.5), ('F#5', 1), ('D#5', 1), ('C5', 1), ('B4', 1), ('A4', 1), ('D#5', 1)], [('E5', 5)])}
HOWL, MEL, LASTN = TUNES[TUNE]; assert sum(b for _, b in MEL) == 32, sum(b for _, b in MEL)
drop = lambda notes, o=1: [(None if a is None else a[:-1] + str(int(a[-1]) - o), d) for a, d in notes]


def guitar(notes, t0, gain, glide=0.075, echo=True):
    """The lead: one slide guitar in the middle, a darker one an octave down on the left, and a long echo."""
    g_ = slide(notes, int(t0 * 100) + TUNE, bright=1.15, glide=glide); add(g_, t0, pan=0.05, gain=gain, send=0.60, stem='guitar'); g2 = slide(drop(notes), int(t0 * 100) + 50, bright=0.8, glide=glide * 1.2); add(g2, t0 + 0.014, pan=-0.45, gain=gain * 0.42, send=0.5, stem='guitar')
    if echo:
        for k in (1, 2, 3): add(lp(g_, 2600 / k), t0 + k * 1.5 * E8 * 2, pan=0.6 if k % 2 else -0.6, gain=gain * 0.34 ** k, send=0.9, stem='guitar-echo')


guitar(HOWL, bt(0) + 0.02, 0.50, glide=0.16); guitar(MEL, bt(2), 0.56); guitar(LASTN, S4, 0.56, glide=0.13)
l, r = lead(MEL, bright=3000); add(l, bt(2), gain=0.085, send=0.8, xr=r, stem='synth-double')       # a thin 80s synth shadows the guitar

for b in range(10):                                              # the engine
    c = CH[b]; k = 0.85 + 0.03 * b
    for i, nm in enumerate(PAT[c]):
        acc = 1.0 if i in (0, 3, 6) else 0.72                    # leans 3 + 3 + 2 against the beat
        add(bowed(hz(nm), E8 * 0.62, 1000 * b + i), bt(b) + i * E8 + 0.002, pan=-0.30, gain=0.47 * k * acc, send=0.32, stem='strings-low'); add(bowed(hz(nm) / 2, E8 * 0.62, 5000 + 1000 * b + i, 0.6), bt(b) + i * E8 + 0.002, pan=0.30, gain=0.47 * k * acc, send=0.25, stem='strings-low')
        if b >= 2: add(pluck(hz(nm) * 2, 0.5, bright=1.2), bt(b) + i * E8, pan=0.5 if i % 2 else -0.5, gain=0.16 * k, send=0.6, stem='arp')
    for i in range(16): add(bass(hz(ROOT[c]) * (2 if hz(ROOT[c]) < 45 and i % 8 == 6 else 1), S16 * 1.1, bright=0.9), st(b, i), gain=0.20 * k * (1.2 if i % 4 == 0 else 0.75) * (0.6 if i == 0 else 1), send=0.05, stem='bass')
for b0, nb, c in ((0, 6, 'Em'), (6, 2, 'Cm'), (8, 2, 'B')): l, r = pad(VOICE[c], nb * BAR, a=0.05 if b0 else 0.4, r=0.6, dark=480, bright=1800, opening=((0, 0.15), (nb * BAR + 0.6, 0.45))); add(l, bt(b0), gain=0.15, send=0.5, xr=r, stem='pad')
for notes, b0, nb, g in ((['B5'], 4, 2, 0.13), (['G5', 'C6'], 6, 2, 0.24), (['F#5', 'C6'], 8, 2, 0.28)): l, r = shiver(notes, nb * BAR, b0, a=0.9 if b0 == 4 else 0.08); add(l, bt(b0), gain=g, send=0.8, xr=r, stem='strings-high')
stab_n = ['C4', 'D#4', 'G4', 'C5']; l, r = stab(stab_n, 0.6); add(l, bt(6), gain=0.32, send=0.6, xr=r, stem='stab')
l, r = riser(S4 - bt(8), 'B3'); add(l, bt(8), gain=0.28, send=0.7, xr=r, stem='riser')
l, r = pad(['E2', 'B2', 'E3', 'B3', 'F#4'], 3.2, a=0.05, r=2.2, dark=480, bright=1900, opening=((0, 0.75), (5.4, 0.08))); add(l, S4, gain=0.34, send=0.8, xr=r, stem='pad'); l, r = shiver(['B5', 'E6'], 3.0, 77, a=0.05, r=2.2); add(l, S4, gain=0.16, send=1.0, xr=r, stem='strings-high')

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
G = {'kick': 0.85, 'snare': 1.35, 'hat': 1.0, 'tom': 1.0, 'crash': 0.5}   # balance inside the kit
G_KIT, G_ROOM, G_NL = 1.00, 0.7, 1.25                                     # kit level in the mix | room level | gated reverb level


def rr(key, n):
    _rr[key] = (_rr.get(key, -1) + 1) % n
    return _rr[key] + 1


def drum(name, t0, vel=1.0, gain=1.0, room=1.0, nl=0.0, gate=None, log=None, ratio=1.0, cut=None):
    """One recorded hit. Close stem to the kit bus, room stem to the room bus; nl = send to the gated reverb;
    gate = (seconds, depth): how long and how far this hit opens the room gate; cut = stop the recording after this many seconds."""
    s = int(round(t0 * SR))
    if s < 0 or s >= N:                                          # see the note at the cold open: this is why the very first kick and tom are silent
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
    lay, sc = (4, v) if v >= 0.7 else (3, v / 0.46)
    drum('kick_snon_vl%d_rr%d' % (lay, rr('k%d' % lay, 4)), t0 + prng.uniform(-0.002, 0.002), sc, G['kick'], room=0.8, gate=(0.20, 0.7), log='kick')


def snare(t0, v):
    """The backbeat: a rimshot, wide open in the gated room."""
    drum('snare_rimshot_vl%d' % (10, 11, 12, 11)[rr('s', 4) - 1], t0 + prng.uniform(-0.002, 0.002), v, G['snare'], room=1.0, nl=1.0, gate=(0.38, 1.0), log='snare')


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
    piece, ratio = TOMS[which]
    lay = 16 if v > 0.9 else (15 if v > 0.75 else 13)
    drum('%s_center_vl%d' % (piece, lay), t0 + prng.uniform(-0.002, 0.002), v, G['tom'], room=1.0, nl=0.8, gate=(0.42, 1.0), log='toms', ratio=ratio)


# ---------------------------------------------------------------- drums: few and heavy
def thud(t0, v): kick(t0, v); tom(t0, 3, 0.9 * v)


for b in (0, 2, 4, 6, 8, 9, 10): thud(bt(b) + 0.003, 1.0)
for b in (1, 3, 5, 7): snare(st(b, 4), 0.95); tom(st(b, 12), 2, 0.88); tom(st(b, 14), 3, 0.97)
snare(st(8, 12), 1.0)
for i, w_, v in ((8, 1, 0.85), (10, 1, 0.88), (12, 2, 0.95), (13, 2, 0.95), (14, 3, 1.0), (15, 3, 1.0)): tom(st(9, i), w_, v)
snare(st(9, 15), 1.0); crash(bt(0) + 0.003, 1.0); crash(bt(6), 0.8); crash(S4, 1.0)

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


def nonlin(seed, length=0.36):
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


PG = 1.0
swell_peak = json.load(open(os.path.join(SAMPLES, 'manifest.json')))['files']['cymbal_swell.flac']['loudest_at_seconds']
for t0, g in ((0.0, 0.50), (S4, 0.70)): orch('timp_E2_1', t0, g); orch('bassdrum_fff', t0, 0.8 * g, send=0.3, stem='bass drum')
orch('timp_E2_2', bt(6), 0.34); orch('gong_mf', 0.0, 0.12, send=0.8, stem='gong', cut=6.0); orch('gong_ff', S4, 0.24, send=0.9, stem='gong')
orch('cymbal_swell', bt(6) - swell_peak, 0.20, send=0.6, stem='cymbal', log=False); orch('cymbal_swell', S4 - swell_peak, 0.26, send=0.6, stem='cymbal', log=False)
timp_roll(bt(9), S4, 0.10, 0.44)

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
out *= ramp(n_out, 0.03, 2.2)
out *= 10 ** (-1.5 / 20) / np.max(np.abs(out))

pcm = (np.clip(out.T, -1, 1) * 32767).astype('<i2')
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()


# ---------------------------------------------------------------- level report (dry layers, before reverb)
def db(x):
    return 20 * np.log10(np.sqrt(np.mean(np.asarray(x, dtype=float) ** 2)) + 1e-12)


json.dump(HITS, open(sys.argv[1].replace('.wav', '-hits.json'), 'w'))
print('tune', TUNE, 'wrote %s  %.2f s  peak %.1f dBFS' % (sys.argv[1], n_out / SR, 20 * np.log10(np.max(np.abs(out)))))
SECS = [('howl', 0, S1), ('tune', S1, SBRK), ('Cm', SBRK, S3), ('climb', S3, S4), ('end', S4, 26)]
print('dry layer levels, dB RMS   ' + ' '.join('%7s' % a for a, _, _ in SECS))
for name, x in sorted(STEMS.items()): print('  %-18s' % name + ' '.join('%7.1f' % db(x[int(a * SR):int(b * SR)]) for _, a, b in SECS))
if '--stems' in sys.argv:
    for name in ('guitar', 'strings-low', 'strings-high'):
        if name in STEMS: x = STEMS[name][:n_out]; p = (x / max(1e-9, np.max(np.abs(x))) * 0.7 * 32767).astype('<i2'); w = wave.open(sys.argv[1].replace('.wav', '-stem-%s.wav' % name), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(p.tobytes()); w.close()
