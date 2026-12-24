#!/usr/bin/env python3
"""A Strange World · theme rework, cue 06 · 2026-12-24

Vic on cue 05, Dec 24: "we need to rework the theme. It's missing something." Cue 05 is all synthesizers and drums. This one puts
people in it. The tune is new and simple enough to hum, and it is hummed: first alone, thin and crackling like an old field
recording, then by a room of voices, with foot stomps, hand claps and a slide guitar. The heavy sparse thuds, the bass pulse and
the minor key stay from cue 05, so it is still the same show. 54 seconds, cut for the short trailer.

  Take A "voices": the hum carries the tune, the slide guitar answers it.
  Take B "strings": the slide guitar carries the tune, the voices are a low drone under it.

Everything is synthesized here except the drums (the CC0 pack). No recording of anyone, no AI music model. The tune is our own.

Usage:  python3 strange_world_score_cue06_20261224.py OUT.wav --take A|B      needs numpy, scipy, ffmpeg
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
DUR = 54.0
N = int((DUR + 8.0) * SR)
S1, SBRK, S3, S4 = 1 * BAR, 12 * BAR, 14 * BAR, 16 * BAR
rng = np.random.default_rng(1986)

dry = np.zeros((2, N))
snd = np.zeros((2, N))                         # reverb send
STEMS = {}
TAKE = sys.argv[sys.argv.index('--take') + 1].upper() if '--take' in sys.argv else 'A'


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
    n = int((sum(b for _, b in notes) * BEAT + 1.2) * SR); f = np.zeros(n); amp = np.zeros(n); new_ = []; pos = late; prev = None; blue = {'C': -18, 'G': -12, 'D#': -10}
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


# ---------------------------------------------------------------- form: 16 bars and a last chord
#   bar 0        one voice on an old cylinder
#   bars 1-4     the hit; the voice opens up; stomps and claps
#   bars 5-6     the wall: the room holds one uneasy note, thuds on the lightning
#   bars 7-11    the tune again, wider each time; the synth pulse and arpeggio of cue 05 come in under it
#   bars 12-13   everything stops; the one voice again
#   bars 14-15   all of it climbs
#   bar 16       the last hit. The voices hold an open fifth: neither happy nor sad
VOICE = {'Am': ['A2', 'E3', 'A3', 'C4', 'E4'], 'F': ['A2', 'F3', 'A3', 'C4', 'F4'], 'Dm': ['A2', 'D3', 'A3', 'D4', 'F4'], 'E': ['G#2', 'E3', 'B3', 'D4', 'E4'], 'E7b9': ['G#2', 'E3', 'B3', 'D4', 'F4']}
ROOT = {'Am': 'A1', 'F': 'F1', 'Dm': 'D2', 'E': 'E2', 'E7b9': 'E2'}
ARP = {'Am': ['A3', 'C4', 'E4', 'A4', 'C5', 'A4', 'E4', 'C4'], 'F': ['A3', 'C4', 'F4', 'A4', 'C5', 'A4', 'F4', 'C4'], 'Dm': ['A3', 'D4', 'F4', 'A4', 'D5', 'A4', 'F4', 'D4'], 'E': ['G#3', 'B3', 'E4', 'G#4', 'B4', 'G#4', 'E4', 'B3'], 'E7b9': ['G#3', 'B3', 'D4', 'F4', 'G#4', 'F4', 'D4', 'B3']}
CH = dict(zip(range(16), ['Am', 'Am', 'Am', 'Am', 'Am', 'Am', 'E7b9', 'F', 'F', 'Dm', 'F', 'E', 'Am', 'Am', 'Dm', 'E7b9']))
bt = lambda b: b * BAR
st = lambda b, i: b * BAR + i * S16
P0 = [('A3', 1.5), ('C4', 0.5), ('D4', 1), ('C4', 1)]
P0B = [('A3', 2.5), ('G3', 0.5), ('A3', 1)]
T1 = [('E4', 1.5), ('D4', 0.5), ('C4', 1), ('A3', 1), ('C4', 1), ('A3', 2), (None, 1)]
T2 = P0 + [('A3', 2.5), (None, 1.5)]
WALL = [('E4', 4), ('F4', 3.5), (None, 0.5)]
T3 = [('A3', 1.5), ('C4', 0.5), ('F4', 1), ('E4', 1), ('C4', 3), (None, 1)]
T4 = [('D4', 1.5), ('E4', 0.5), ('F4', 1), ('D4', 1), ('C4', 1.5), ('A3', 0.5), ('C4', 2), ('B3', 2), ('G#3', 1), ('B3', 1)]
CLIMB = [('D4', 1.5), ('F4', 0.5), ('E4', 1), ('D4', 1), ('B3', 1), ('D4', 1), ('E4', 1), ('G#4', 1)]
up = lambda notes, o=1: [(None if a is None else a[:-1] + str(int(a[-1]) + o), d) for a, d in notes]

# ---- the old recording: bar 0 and bars 12-13
for t0, notes, g in ((0.12, P0, 0.62), (bt(12) + 0.05, P0 + P0B, 0.50)):
    v = voice(notes, 77, 0, 'mm', 'oo', vib=24); add(cylinder(v), t0, gain=g * 1.05, send=0.12, stem='cylinder')
    cr = crackle(sum(b for _, b in notes) * BEAT + 0.4); add(cr * ramp(len(cr), 0.05, 0.4), max(0, t0 - 0.1), gain=0.16, send=0.05, stem='cylinder')

ROOM1 = [(0, 2, 1.0), (-1, 3, 0.8)]; ROOM2 = [(0, 4, 1.0), (-1, 4, 0.9), (1, 2, 0.28)]
if TAKE == 'A':
    people(T1, bt(1), 0.40, [(0, 1, 1.0), (-1, 1, 0.45)], 'mm', 'oo', send=0.45); people(T2, bt(3), 0.38, ROOM1, 'mm', 'oo')
    people(T3, bt(7), 0.40, ROOM2, 'mm', 'oo'); people(T4, bt(9), 0.42, ROOM2, 'oo', 'ah'); people(CLIMB, bt(14), 0.46, ROOM2, 'oo', 'ah', send=0.7)
    for t0, notes in ((bt(2) + 1.5 * BEAT, [('E4', 0.5), ('G4', 0.5), ('A4', 1.5)]), (bt(4) + 2.5 * BEAT, [('C4', 0.5), ('D4', 0.5), ('E4', 1.0)]), (bt(8) + 2 * BEAT, [('A4', 0.75), ('C5', 0.75), ('A4', 1.0)]), (bt(10) + 2 * BEAT, [('F4', 0.5), ('E4', 0.5), ('C4', 1.0)])):
        g_ = slide(notes, int(t0 * 10)); add(g_, t0, pan=0.32, gain=0.46, send=0.45, stem='guitar')
else:
    for t0, notes, g in ((bt(1), T1, 0.50), (bt(3), T2, 0.50), (bt(7), T3, 0.54), (bt(9), T4, 0.56), (bt(14), CLIMB, 0.58)):
        g_ = slide(notes, int(t0 * 10)); add(g_, t0, pan=0.12, gain=g, send=0.42, stem='guitar')
        if t0 > bt(6): g2 = slide(up(notes), int(t0 * 10) + 5, bright=1.2); add(g2, t0 + 0.012, pan=-0.45, gain=g * 0.34, send=0.6, stem='guitar')
    for b0, nb, nm in ((1, 4, 'A3'), (7, 2, 'A3'), (9, 1, 'A3'), (10, 1, 'A3'), (11, 1, 'B3'), (14, 1, 'A3'), (15, 1, 'B3')): people([(nm, 4 * nb)], bt(b0), 0.26 + 0.012 * b0, [(-1, 3, 1.0), (0, 2, 0.45)], 'mm', send=0.7)
# the wall: a semitone rub that never settles, in both takes
people(WALL, bt(5), 0.25, [(0, 3, 0.9), (-1, 2, 0.6)], 'mm', 'oo', send=1.0); people([('E4', 8)], bt(5), 0.18, [(0, 2, 0.8)], 'mm', send=1.0)
# the last chord: A and E only
for nm, w, g in (('A3', [(-1, 4, 1.0), (0, 3, 0.8)], 0.50), ('E4', [(-1, 3, 0.7), (0, 3, 0.7)], 0.44)): people([(nm, 8.5)], S4, g, w, 'ah', send=1.0)
if TAKE == 'B': g_ = slide([('A3', 1.0), ('A4', 5.0)], 9, glide=0.12); add(g_, S4 + 2 * BEAT, pan=0.15, gain=0.42, send=0.7, stem='guitar')

# ---------------------------------------------------------------- what stays from cue 05: pad, bass pulse, arpeggio (quieter, under the people)
for b in range(1, 16):
    if b in (12, 13): continue
    c = CH[b]; lift = 0.6 if b < 5 else (0.75 if b < 7 else 1.0)
    l, r = pad(VOICE[c], BAR, a=0.05 if b in (1, 7, 14) else 0.5, r=1.1, dark=520, bright=1900, opening=((0, 0.18 + 0.02 * b), (BAR + 1.1, 0.22 + 0.02 * b))); add(l, bt(b) - (0 if b in (1, 7, 14) else 0.15), gain=0.17 * lift, send=0.5, xr=r, stem='pad')
_bc = {}
for b in range(1, 16):
    if b in (12, 13): continue
    root = hz(ROOT[CH[b]]); steps = range(0, 16, 2) if b < 7 else range(16)
    for i in steps:
        f = root * (2.0 if i % 4 == 2 and b >= 7 else 1.0); g = (0.17 if b < 7 else 0.22) * (1.15 if i % 4 == 0 else 0.8) * (0.6 if i == 0 else 1.0); key = round(f, 2)
        if key not in _bc: _bc[key] = bass(f, S16 * 1.3, bright=0.8)
        add(_bc[key], st(b, i), gain=g, send=0.06, stem='bass')
for b in (7, 8, 9, 10, 11, 14, 15):
    for i, nm in enumerate(ARP[CH[b]]): add(pluck(hz(nm), 1.1, bright=1.3), bt(b) + i * E8, pan=-0.4 if i % 2 == 0 else 0.4, gain=0.13 * (1.0 if b < 14 else 1.3), send=0.7, stem='arp')
l, r = riser(S4 - bt(14), 'E3'); add(l, bt(14), gain=0.30, send=0.7, xr=r, stem='riser')
for peak, notes, rise, g in ((5, ['A#4', 'E5', 'F5'], 2.2, 0.30), (12, ['A#4', 'E5', 'F5'], 2.4, 0.34), (16, ['A#4', 'E5', 'F5'], 2.6, 0.42)): l, r = swell(notes, rise); add(l, bt(peak) - rise, gain=g, send=1.1, xr=r, stem='swell')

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


# ---------------------------------------------------------------- drums: boots and hands first, the big gated hits only where it counts
def thud(t0, v): kick(t0, v); tom(t0, 3, 0.9 * v)


thud(bt(1) + 0.003, 1.0); crash(bt(1), 0.9)
for b in (1, 2, 3, 4, 7, 8, 9, 10, 11, 14, 15):
    v = 0.75 + 0.02 * b; stomp(st(b, 0), v, 100 + b); stomp(st(b, 6), 0.7 * v, 200 + b); stomp(st(b, 8), 0.85 * v, 300 + b); clap(st(b, 4), v, 400 + b); clap(st(b, 12), 1.05 * v, 500 + b)
    if b in (14, 15): clap(st(b, 14), 0.8 * v, 600 + b)
for b in (3, 9, 10, 11, 14, 15): thud(st(b, 0), 0.95)
thud(bt(7), 1.0); crash(bt(7), 0.7)
for b, i in ((4, 12), (4, 14), (8, 12), (8, 14)): tom(st(b, i), 2 if i == 12 else 3, 0.9)
for b in (2, 8, 10): snare(st(b, 4), 0.8)
for t0, v in ((bt(5), 1.0), (bt(5) + 3 * BEAT, 0.9), (bt(5) + 5 * BEAT, 1.0)): thud(t0, v)       # the three lightning strikes in the picture
for i, w_, v in ((8, 1, 0.85), (12, 2, 0.95), (14, 3, 1.0), (15, 3, 1.0)): tom(st(11, i), w_, v)
for i, w_, v in ((8, 1, 0.85), (10, 1, 0.85), (12, 2, 0.95), (13, 2, 0.95), (14, 3, 1.0), (15, 3, 1.0)): tom(st(15, i), w_, v)
snare(st(15, 15), 1.0); thud(S4, 1.0); crash(S4, 1.0)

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
orch('timp_A2_loud_1', bt(1), 0.45); orch('bassdrum_ff', bt(1), 0.36, send=0.3, stem='bass drum'); orch('gong_mf', bt(1), 0.12, send=0.8, stem='gong', cut=7.0)
for t0, g in ((bt(5), 0.42), (bt(5) + 3 * BEAT, 0.34), (bt(5) + 5 * BEAT, 0.46)): orch('bassdrum_fff', t0, g, send=0.5, stem='bass drum')
orch('cymbal_swell', bt(7) - swell_peak, 0.22, send=0.6, stem='cymbal', log=False); orch('cymbal_swell', S4 - swell_peak, 0.28, send=0.6, stem='cymbal', log=False)
timp_roll(bt(15), S4, 0.10, 0.46); orch('timp_A2_loud_1', S4, 0.70); orch('bassdrum_fff', S4, 0.50, send=0.3, stem='bass drum'); orch('gong_ff', S4, 0.26, send=0.9, stem='gong')
l, r = pad(['A2', 'E3', 'A3', 'E4'], 6.0, a=0.1, r=2.5, dark=480, bright=1700, opening=((0, 0.7), (8.0, 0.1))); add(l, S4, gain=0.26, send=0.8, xr=r, stem='pad')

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
print('take', TAKE, 'wrote %s  %.2f s  peak %.1f dBFS' % (sys.argv[1], n_out / SR, 20 * np.log10(np.max(np.abs(out)))))
SECS = [('bar 0', 0, S1), ('1-4', S1, bt(5)), ('wall', bt(5), bt(7)), ('7-11', bt(7), bt(12)), ('alone', bt(12), bt(14)), ('climb', bt(14), S4), ('end', S4, 52)]
print('dry layer levels, dB RMS   ' + ' '.join('%7s' % a for a, _, _ in SECS))
for name, x in sorted(STEMS.items()): print('  %-18s' % name + ' '.join('%7.1f' % db(x[int(a * SR):int(b * SR)]) for _, a, b in SECS))
if '--stems' in sys.argv:
    for name in ('voices', 'cylinder', 'guitar', 'claps', 'stomps'):
        if name in STEMS: x = STEMS[name][:n_out]; p = (x / max(1e-9, np.max(np.abs(x))) * 0.7 * 32767).astype('<i2'); w = wave.open(sys.argv[1].replace('.wav', '-stem-%s.wav' % name), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(p.tobytes()); w.close()
