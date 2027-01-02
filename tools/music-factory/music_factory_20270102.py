#!/usr/bin/env python3
"""Music factory · one recipe file per track, one command for every cut · Jan 2, 2027

Lane A only: every sound is synthesized here from math (no samples, no loops, no music model), plus whatever
Vic records himself. Nothing from the Tera Mangala packs, CC0 packs or TikTok clips may be added to a recipe.

  python3 music_factory_20270102.py sketch  <recipe.json> [...] --out DIR     one-minute sketch (MP3)
  python3 music_factory_20270102.py deliver <recipe.json> [...] --out DIR     full, 60/30/15 s, loop, stems, MP3
  python3 music_factory_20270102.py guide   <recipe.json> [...] --out DIR     backing for Vic to hum or play over
  python3 music_factory_20270102.py check   <recipe.json> [...]               notes that clash with their chord
  python3 music_factory_20270102.py catalog <recipe.json> [...] --out music-catalog   catalog row and creation log

Needs numpy, scipy, ffmpeg. Masters: 44.1 kHz 16-bit stereo WAV, -15 LUFS, true peak at or under -1 dBTP.
Recipe format and the weekly routine: README-music-factory-20270102.md
"""
import sys, os, re, json, subprocess, argparse, wave, hashlib
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, lfilter, resample_poly
from scipy.ndimage import minimum_filter1d, uniform_filter1d

SR = 44100
DATE = '20270102'
LUFS = -15.0
CEIL = -1.0
TAU = 2 * np.pi


# ------------------------------------------------------------------ small DSP helpers
def ramp(n, a, r):
    e = np.ones(n); na = min(n, int(a * SR)); nr = min(n, int(r * SR))
    if na: e[:na] *= 0.5 - 0.5 * np.cos(np.pi * np.arange(na) / na)
    if nr: e[n - nr:] *= 0.5 + 0.5 * np.cos(np.pi * np.arange(nr) / nr)
    return e

def lp(x, fc, o=2): return sosfilt(butter(o, min(fc, SR * .45), fs=SR, output='sos'), x)
def hp(x, fc, o=2): return sosfilt(butter(o, fc, btype='high', fs=SR, output='sos'), x)
def bp(x, f0, q, o=2): return sosfilt(butter(o, [f0 * (1 - .5 / q), f0 * (1 + .5 / q)], btype='band', fs=SR, output='sos'), x)

def saw(f, n, ph0=0.0):
    """Band-limited (polyBLEP) sawtooth; f is a number or an array."""
    dt = (np.full(n, float(f)) if np.isscalar(f) else np.asarray(f[:n], float)) / SR
    ph = (ph0 + np.cumsum(dt)) % 1.0
    y = 2 * ph - 1
    m = ph < dt; t = ph[m] / dt[m]; y[m] -= t + t - t * t - 1
    m = ph > 1 - dt; t = (ph[m] - 1) / dt[m]; y[m] -= t * t + t + t + 1
    return y

def pink(rng, n):
    w = rng.standard_normal(n)
    return lfilter([0.049922, -0.095993, 0.050612, -0.004408], [1, -2.494956, 2.017265, -0.522189], w) * 4

def level(x):
    """How loud a layer sounds while it is playing: 90th percentile of 100 ms RMS, lightly ear-weighted (dB)."""
    m = x[0] + x[1] if x.ndim == 2 else x
    w = hp(m, 70, 1); w = w + 0.58 * hp(w, 1500, 1)
    k = int(.1 * SR); n = len(w) // k
    r = np.sqrt(np.mean(w[:n * k].reshape(n, k) ** 2, 1)) * .5
    r = r[r > 1e-6]
    return 20 * np.log10(np.percentile(r, 90)) if len(r) else -120.0


# ------------------------------------------------------------------ instruments (mono array, or a stereo pair)
class Voices:
    def __init__(self, seed):
        self.rng = np.random.default_rng(seed); self.cache = {}

    def get(self, name, f, d):
        k = (name, round(f, 3), round(d, 2))
        if k not in self.cache: self.cache[k] = getattr(self, name)(f, d)
        return self.cache[k]

    # sustained
    def _pad(self, f, d, a, r, dark, bright, det, vib=0.0):
        n = int((d + r) * SR); t = np.arange(n) / SR; out = []
        for ch in (0, 1):
            x = np.zeros(n)
            for c in det:
                v = vib * np.minimum(1, t / 1.2) * np.sin(TAU * (4.6 + .5 * self.rng.random()) * t + TAU * self.rng.random()) if vib else 0
                x += saw(f * 2 ** ((c + (1.7 if ch else -1.7) + v) / 1200) * np.ones(n), n, self.rng.random())
            o = .5 - .5 * np.cos(TAU * np.clip(t / (d + r), 0, 1))           # the filter opens and closes once per chord
            y = (1 - .7 * o) * lp(x, dark, 4) + .7 * o * lp(x, bright, 4)
            out.append(y * ramp(n, a, r) / np.sqrt(len(det)))
        return np.stack(out)
    def warm(self, f, d): return self._pad(f, d, min(1.4, d * .4), 2.2, 520, 1700, (-8, 0, 7))
    def silk(self, f, d): return self._pad(f, d, min(1.8, d * .45), 2.6, 800, 3000, (-11, -3, 4, 10))
    def strings(self, f, d): return self._pad(f, d, min(.9, d * .35), 1.6, 1000, 2600, (-7, 0, 6), vib=7)

    def choir(self, f, d):
        n = int((d + 2.4) * SR); t = np.arange(n) / SR; out = []
        for ch in (0, 1):
            x = np.zeros(n)
            for c in (-13, -5, 4, 12):
                v = 10 * np.minimum(1, t / 2) * np.sin(TAU * (4.7 + .6 * self.rng.random()) * t + TAU * self.rng.random())
                x += saw(f * 2 ** ((c + v) / 1200), n, self.rng.random())
            y = bp(x, 540, 4) + .65 * bp(x, 980, 5) + .2 * bp(x, 2700, 7) + .25 * lp(x, 420)
            out.append(y * ramp(n, min(1.6, d * .4), 2.4) * .8)
        return np.stack(out)

    def drone(self, f, d):
        n = int((d + 2.0) * SR); t = np.arange(n) / SR; out = []
        for ch in (0, 1):
            y = sum(g * np.sin(TAU * f * k * (1 + (.0006 if ch else -.0006) * (k > 1)) * t + TAU * self.rng.random())
                    for k, g in ((1, 1), (2, .42), (3, .16), (4, .07)))
            out.append(y * ramp(n, min(1.5, d * .3), 2.0))
        return np.stack(out)

    # melodic
    def breath(self, f, d):
        """Flute-like lead: soft harmonics, a little breath, vibrato that arrives late."""
        n = int((d + .35) * SR); t = np.arange(n) / SR
        v = .0045 * np.clip((t - .25) / .6, 0, 1) * np.sin(TAU * 4.9 * t)
        ph = TAU * np.cumsum(f * (1 + v - .012 * np.exp(-t / .03))) / SR
        y = np.sin(ph) + .22 * np.sin(2 * ph + .4) + .09 * np.sin(3 * ph) + .03 * np.sin(4 * ph)
        y += .5 * bp(self.rng.standard_normal(n), min(f * 2, 6000), 3) * (.10 + .30 * np.exp(-t / .05))
        return y * ramp(n, .07, .38)

    def lead(self, f, d):
        n = int((d + .25) * SR); t = np.arange(n) / SR
        v = .004 * np.clip((t - .2) / .5, 0, 1) * np.sin(TAU * 5.1 * t)
        x = .6 * saw(f * (1 + v), n) + .4 * saw(f * 1.004 * (1 + v), n, .37)
        return (lp(x, min(2400, f * 5), 4) + .35 * np.sin(TAU * f * t)) * ramp(n, .03, .25)

    def bow(self, f, d):
        n = int((d + .6) * SR); t = np.arange(n) / SR
        v = .0038 * np.clip((t - .3) / .7, 0, 1) * np.sin(TAU * 5.3 * t)
        x = saw(f * (1 + v), n) + .7 * saw(f * .998 * (1 + v), n, .6)
        y = lp(x, 1700, 2) + .5 * bp(x, 1150, 3) + .25 * bp(x, 2600, 4)
        return y * ramp(n, .22, .6)

    def _partials(self, f, n, ps):
        t = np.arange(n) / SR; y = np.zeros(n)
        for r, g, tau in ps:
            if f * r < SR * .42: y += g * np.sin(TAU * f * r * t) * np.exp(-t / tau)
        return y * ramp(n, .002, .05)
    def glass(self, f, d): return self._partials(f, int(4.2 * SR), ((1, 1, 1.3), (1.003, .5, 1.5), (2.003, .35, .8), (3.01, .16, .5), (4.18, .10, .3), (5.43, .07, .2)))
    def bowl(self, f, d): return self._partials(f, int(7 * SR), ((1, 1, 2.6), (1.0035, .7, 2.9), (2.71, .3, 1.3), (5.15, .10, .6)))
    def kalimba(self, f, d):
        y = self._partials(f, int(2.2 * SR), ((1, 1, .55), (2.0, .18, .3), (5.9, .14, .06), (9.2, .05, .03)))
        k = int(.012 * SR); y[:k] += .18 * lp(self.rng.standard_normal(k), 2500) * np.linspace(1, 0, k); return y
    def marimba(self, f, d): return self._partials(f, int(1.6 * SR), ((1, 1, .38 * (300 / f) ** .35), (3.93, .22, .07), (9.6, .06, .025)))
    def musicbox(self, f, d): return self._partials(f, int(2.6 * SR), ((1, 1, .7), (2.0, .3, .5), (3.0, .12, .25), (6.3, .12, .05)))

    def epiano(self, f, d):
        """Electric piano: two FM pairs, mellow body plus a short tine."""
        n = int((d + .5) * SR); t = np.arange(n) / SR
        y = np.sin(TAU * f * t + (1.1 * np.exp(-t / .45) + .18) * np.sin(TAU * f * t))
        y += .16 * np.exp(-t / .12) * np.sin(TAU * f * t + .8 * np.sin(TAU * f * min(14, .4 * SR / f) * t))
        return y * np.exp(-t / 1.5) * ramp(n, .003, .45)

    def harp(self, f, d):
        """Plucked string (Karplus-Strong) with exact tuning."""
        n = int(3.2 * SR); P = SR / f - 1.0; N = int(P); fr = P - N
        ex = np.zeros(n); k = int(SR / f); b = lp(self.rng.uniform(-1, 1, k + 1), 5200); ex[:k + 1] = b - b.mean()
        g = .001 ** (1 / (f * 3.0)); loop = np.convolve([1 - fr, fr], [.12, .76, .12]) * g
        a = np.zeros(N + 5); a[0] = 1; a[N:N + 4] -= loop
        return lfilter([1], a, ex) * ramp(n, .001, .6)

    def arp(self, f, d):
        n = int(.55 * SR); t = np.arange(n) / SR; y = np.zeros(n)
        for k in range(1, int(min(24, 8000 // f)) + 1):
            y += 2 / (k * np.pi) * np.sin(np.pi * k * .3) * np.exp(-t * (5 + 2.2 * (k - 1))) * np.sin(TAU * k * f * t)
        return y * ramp(n, .003, .08)

    # low end and percussion
    def bass(self, f, d):
        n = int((d + .12) * SR); t = np.arange(n) / SR
        y = np.sin(TAU * f * t) + .38 * np.sin(TAU * 2 * f * t) * np.exp(-t / .9) + .16 * np.sin(TAU * 3 * f * t) * np.exp(-t / .5)
        return np.tanh(1.2 * y) * ramp(n, .012, .14)
    def pulsebass(self, f, d):
        n = int(d * SR); t = np.arange(n) / SR; y = np.zeros(n)
        for k in range(1, int(min(22, 3600 // f)) + 1): y += k ** -.9 * np.exp(-t * (1 + 2.4 * (k - 1))) * np.sin(TAU * k * f * t + .3 * k)
        return y * ramp(n, .006, .05)

    def hit(self, kind):
        k = ('hit', kind)
        if k in self.cache: return self.cache[k]
        r = self.rng
        def body(f0, f1, tau, n):
            t = np.arange(n) / SR
            return np.sin(TAU * np.cumsum(f1 + (f0 - f1) * np.exp(-t / .03)) / SR) * np.exp(-t / tau) * ramp(n, .003, .03)
        if kind == 'heart':
            n = int(.6 * SR); y = np.zeros(n); a = body(78, 52, .11, int(.35 * SR)); b = body(86, 58, .08, int(.35 * SR))
            a = np.tanh(2.0 * a); b = np.tanh(2.0 * b); y[:len(a)] += a; s = int(.22 * SR); y[s:s + len(b)] += .55 * b[:n - s]; y = lp(y, 480)
        elif kind == 'kick':
            y = np.tanh(1.5 * body(118, 50, .16, int(.4 * SR))); y = lp(y, 900)
        elif kind == 'tom':
            y = np.tanh(1.3 * body(128, 88, .22, int(.55 * SR)))
        elif kind == 'brush':
            n = int(.28 * SR); t = np.arange(n) / SR; y = bp(r.standard_normal(n), 2600, .8) * (1 - np.exp(-t / .006)) * np.exp(-t / .07)
        elif kind == 'rim':
            n = int(.09 * SR); t = np.arange(n) / SR
            y = (np.sin(TAU * 1700 * t) * np.exp(-t / .010) + .5 * np.sin(TAU * 2450 * t) * np.exp(-t / .006)) * ramp(n, .0005, .02)
        elif kind == 'hat':
            n = int(.06 * SR); t = np.arange(n) / SR; y = hp(r.standard_normal(n), 7000, 4) * np.exp(-t / .012) * ramp(n, .0005, .01)
        elif kind == 'shaker':
            n = int(.13 * SR); t = np.arange(n) / SR; y = bp(r.standard_normal(n), 5600, 1.3) * np.sin(np.pi * np.clip(t / .11, 0, 1)) ** 1.5
        self.cache[k] = y
        return y

    # background textures, d seconds, with a 2 s equal-power fade at both ends so a loop has no seam
    def texture(self, kind, d):
        x2 = 2.0; n = int((d + x2) * SR); t = np.arange(n) / SR; out = []; r = self.rng
        ph = TAU * r.random(4)
        for ch in (0, 1):
            if kind == 'ocean':
                sw = (.5 + .5 * np.sin(TAU * t / 9.3 + ph[0] + .25 * ch)) ** 2
                y = lp(pink(r, n), 700) * (.35 + .5 * sw) + bp(pink(r, n), 2300, .8) * .5 * sw ** 2
            elif kind == 'wind':
                a = .5 + .5 * np.sin(TAU * t / 11 + ph[0] + .5 * ch); b = .5 + .5 * np.sin(TAU * t / 7.3 + ph[1] + .4 * ch)
                y = a * bp(pink(r, n), 420, 1.6) + .7 * b * bp(pink(r, n), 820, 2.2)
            elif kind == 'rain':
                y = .5 * hp(lp(pink(r, n), 6500), 900); imp = np.zeros(n)
                idx = r.integers(0, n, int(d * 34)); imp[idx] = r.random(len(idx)) ** 2
                y += 2.2 * bp(imp * r.choice([-1, 1], n), 3300, 1.2)
            elif kind == 'dust':
                imp = np.zeros(n); idx = r.integers(0, n, int(d * 9)); imp[idx] = r.random(len(idx)) ** 3 * r.choice([-1, 1], len(idx))
                y = 1.6 * bp(imp, 2400, .9) + .05 * bp(r.standard_normal(n), 3800, .8)
            elif kind == 'crickets':
                y = .14 * lp(pink(r, n), 900)
                for f0, rate, per, p in ((4150, 31, 1.15, .1), (4480, 27, 1.62, .55)):
                    gate = (((t / per + p + .07 * ch) % 1) < .42).astype(float); gate = uniform_filter1d(gate, int(.02 * SR))
                    y += (.075 if (f0 > 4300) == bool(ch) else .035) * np.sin(TAU * f0 * t) * (.5 - .5 * np.cos(TAU * rate * t)) * gate
            else:                                                             # 'air'
                y = bp(r.standard_normal(n), 6800, 1.6) * (.6 + .4 * np.sin(TAU * .19 * t + ph[2])) * .5 + .4 * lp(pink(r, n), 500)
            k = int(x2 * SR); w = np.ones(n); w[:k] = np.sin(.5 * np.pi * np.arange(k) / k); w[n - k:] = np.cos(.5 * np.pi * np.arange(k) / k)
            out.append(y * w)
        return np.stack(out)


def hall(seed, rt, n=None):
    r = np.random.default_rng(seed); n = int(min(rt * 1.15, 7.5) * SR); t = np.arange(n) / SR; w = r.standard_normal(n); y = np.zeros(n)
    for lo, hi, k in ((None, 400, 1.0), (400, 1500, .9), (1500, 4200, .6), (4200, 9500, .34)):
        b = lp(w, hi) if lo is None else sosfilt(butter(2, [lo, hi], btype='band', fs=SR, output='sos'), w)
        y += b * np.exp(-6.908 * t / (rt * k))
    y *= 1 - np.exp(-t / .015); y = np.concatenate([np.zeros(int(.024 * SR)), y])
    return y / np.sqrt(np.sum(y ** 2))


# ------------------------------------------------------------------ recipe -> arrangement
LAYER_STEM = dict(pad='pad', drone='pad', melody='melody', counter='melody', ostinato='pulse', bass='pulse', perc='pulse',
                  texture='texture', vic='vic')
MIX = dict(pad=-21, drone=-27, melody=-18, counter=-25, ostinato=-24, bass=-23, perc=-25, texture=-38, vic=-17)
SEND = dict(pad=.30, drone=.05, melody=.45, counter=.6, ostinato=.35, bass=.04, perc=.14, texture=.1, vic=.4)
# which layers play in each kind of section
ON = {
    'intro': 'pad drone texture ostinato', 'A': 'pad drone texture ostinato melody bass',
    'A2': 'pad drone texture ostinato melody bass perc', 'B': 'pad drone texture ostinato melody counter bass perc',
    'break': 'pad drone texture melody', 'outro': 'pad drone texture ostinato', 'end': 'pad drone texture melody bass'}

def form(rc, cut):
    """Bars for a cut: list of (section, phrase, bar inside the phrase). Returns bars, total seconds (None for the loop)."""
    bar = rc['beats'] * 60 / rc['bpm']
    ph = lambda sec, name, bars=(0, 1, 2, 3): [(sec, name, b) for b in bars]
    if cut == 'loop':
        return ph('A', 'A') + ph('A2', 'A2') + ph('B', 'B') + ph('A2', 'A2'), None
    if cut == 'full':
        seq = ph('intro', 'A') + ph('A', 'A') + ph('A', 'A2') + ph('A2', 'A') + ph('A2', 'A2') + ph('B', 'B') + ph('B', 'B')
        seq += ph('break', 'A') + ph('A2', 'A') + ph('A2', 'A2')
        while (len(seq) + 5) * bar < 122: seq += ph('B', 'B') + ph('A2', 'A2')
        seq += ph('outro', 'A')[:2 if (len(seq) + 5) * bar > 200 else 4] + [('end', 'end', 0)]
        return seq, round(len(seq) * bar + 5.5, 2)
    secs = float(cut); tail = 3.2 if secs >= 30 else 2.0
    n = int((secs - tail) // bar); body = 2 * ((n - (2 if secs >= 30 else 1)) // 2); intro = n - 1 - body
    if secs >= 60 and intro < 2: body -= 2; intro += 2
    order = [('A', 'A'), ('A2', 'A2'), ('B', 'B'), ('A2', 'A2'), ('B', 'B'), ('A2', 'A2')] if secs >= 60 else [('A2', 'A'), ('A2', 'A2'), ('B', 'B')]
    seq = []
    for sec, name in order:
        left = body - len(seq)
        if left >= 4: seq += ph(sec, name)
        elif left == 2: seq += ph(sec, name, (2, 3))
        if len(seq) >= body: break
    return [('intro', 'A', (4 - intro + i) % 4 if intro < 4 else i % 4) for i in range(intro)] + seq + [('end', 'end', 0)], secs


class Track:
    def __init__(self, rc):
        self.rc = rc; self.V = Voices(rc['seed']); self.rng = np.random.default_rng(rc['seed'] + 1)
        self.beat = 60 / rc['bpm']; self.bar = rc['beats'] * self.beat

    def hz(self, semi, octv): return self.rc['hz'] * 2 ** (octv + semi / 12)

    def put(self, layer, x, t, gain=1.0, pan=0.0):
        i = max(0, int(round(t * SR))); buf = self.L.setdefault(layer, np.zeros((2, self.N)))
        if i >= self.N: return
        if x.ndim == 1: x = np.stack([x * np.cos((pan + 1) * np.pi / 4), x * np.sin((pan + 1) * np.pi / 4)]) * 1.414
        m = min(x.shape[1], self.N - i); buf[:, i:i + m] += gain * x[:, :m]

    def arrange(self, cut, layers=None):
        rc, V, beat, bar = self.rc, self.V, self.beat, self.bar
        seq, secs = form(rc, cut); self.L = {}
        self.loop_n = int(round(len(seq) * bar * SR)) if secs is None else None
        self.N = self.loop_n + int(12 * SR) if secs is None else int(round(secs * SR))
        end_t = (self.N / SR) if secs else len(seq) * bar
        sw = rc.get('swing', 0) * beat
        pos = lambda b: b * beat + (sw if abs((b % 1) - .5) < 1e-6 else 0)
        jit = lambda s: float(np.clip(self.rng.normal(0, s), -2 * s, 2 * s))
        for bi, (sec, name, b) in enumerate(seq):
            t0 = bi * bar; on = ON[sec].split()
            if sec == 'intro' and bi < 2 and len(seq) > 12: on = [l for l in on if l != 'ostinato']
            last = sec == 'end'
            ch = rc['end_chord'] if last else rc['chords']['B' if name == 'B' else 'A'][b]
            root = 0 if last else ch[0]
            d = (end_t - t0 - 2.0 if secs else bar) if last else bar
            lift = {'intro': .8, 'B': 1.12, 'break': .9}.get(sec, 1.0)
            hits = [[0, d / beat, 1]] if last else rc['pad'].get('pattern', [[0, rc['beats'], 1]])
            for hp_, hl, hg in hits:                                          # held chords, or a played rhythm for electric piano
                for k, s in enumerate(ch):
                    self.put('pad', V.get(rc['pad']['inst'], self.hz(s, rc['pad']['oct']), hl * beat), t0 + pos(hp_) + (.012 * k if 'pattern' in rc['pad'] else 0), lift * hg, (-.35, .2, -.1, .35)[k % 4])
            if 'drone' in rc and (bi % 2 == 0 or last):
                self.put('drone', V.get('drone', self.hz(0, rc['drone']['oct']), d if last else 2 * bar), t0)
            if 'bass' in on and 'bass' in rc:
                bs = rc['bass']; r0 = root + 12 * bs['oct']
                while rc['hz'] * 2 ** (r0 / 12) > 92: r0 -= 12
                while rc['hz'] * 2 ** (r0 / 12) < 41: r0 += 12
                f = rc['hz'] * 2 ** (r0 / 12)
                for p, ln, g in ([[0, min(d / beat, 6), 1]] if last else bs['pattern']):
                    x = V.get(bs['inst'], f, ln * beat * .95)
                    if last: x = x * np.exp(-np.arange(len(x)) / SR / 1.3)        # the last bass note rings out instead of stopping
                    self.put('bass', x, t0 + pos(p), g)
            if 'ostinato' in on and 'ostinato' in rc and not last:
                o = rc['ostinato']; tones = sorted(s % 12 for s in set(x % 12 for x in ch))
                pool = [x + 12 * k for k in range(4) for x in tones]
                for j, (p, ix, g) in enumerate(o['pattern']):
                    s = pool[ix]; pan = o.get('width', .5) * (-1 if j % 2 else 1)
                    self.put('ostinato', V.get(o['inst'], self.hz(s, o['oct']), .5), t0 + pos(p) + jit(.004), g * (1 + jit(.05)) * (.75 if sec == 'intro' else 1), pan)
            if 'perc' in on and 'perc' in rc:
                for kind, hits in rc['perc'].items():
                    for p, g in hits:
                        self.put('perc', V.hit(kind), t0 + pos(p) + (jit(.004) if kind not in ('kick', 'heart') else 0), g, {'hat': .3, 'shaker': -.35, 'rim': -.25, 'brush': .1}.get(kind, 0))
        # melody and counter-line: one 4-bar phrase at a time
        mel = rc['melody']; nb = rc['beats']; rep = 0
        for bi, (sec, name, b) in enumerate(seq):
            if 'melody' not in ON[sec]: continue
            t0 = bi * bar
            if sec == 'end':
                self.put('melody', V.get(mel['inst'], self.hz(rc['end_note'], mel['oct']), min(3.5, max(1.2, end_t - t0 - 1.5))), t0, .9); continue
            for p, s, ln, *g in rc['phrases'][name]:
                if b * nb <= p < (b + 1) * nb:
                    self.put('melody', V.get(mel['inst'], self.hz(s, mel['oct']), ln * beat), t0 + pos(p - b * nb) + jit(.006), (g[0] if g else .85 + .15 * (p % nb == 0)) * (1 + jit(.04)), mel.get('pan', -.08))
            if 'counter' in ON[sec] and 'counter' in rc:
                c = rc['counter']
                for p, s, ln in c['notes']:
                    if b * nb <= p < (b + 1) * nb:
                        self.put('counter', V.get(c['inst'], self.hz(s, c['oct']), ln * beat), t0 + pos(p - b * nb) + jit(.006), .9, .4)
        if 'texture' in rc:
            self.put('texture', V.texture(rc['texture']['kind'], (self.loop_n / SR) if secs is None else end_t), 0)
        for h in rc.get('vic', []):                                           # Vic's own recordings, one per phrase
            x = load_part(h, self.rc)
            for bi, (sec, name, b) in enumerate(seq):
                if b == 0 and name == h['phrase'] and sec in h.get('sections', ['A', 'A2', 'B', 'break']):
                    self.put('vic', x, bi * bar - h.get('offset_s', 0), 1.0, h.get('pan', .06))
        if any(h.get('replaces_melody') for h in rc.get('vic', [])): self.L.pop('melody', None)
        if layers: self.L = {k: v for k, v in self.L.items() if k in layers}
        return secs

    def render(self, cut, layers=None, mixdb=None):
        rc = self.rc; secs = self.arrange(cut, layers); target = {**MIX, **rc.get('mix', {}), **(mixdb or {})}
        rt = rc.get('reverb_s', 3.2); ir = [hall(rc['seed'] + 11, rt), hall(rc['seed'] + 23, rt)]; stems = {}
        for name, x in self.L.items():
            x = np.stack([hp(c, {'drone': 28, 'bass': 32, 'perc': 30}.get(name, 110)) for c in x])
            x *= 10 ** ((target[name] - level(x)) / 20)
            if name in ('melody', 'ostinato', 'counter') and rc.get('echo', .3) > 0:
                dt = int(.75 * self.beat * SR); e = x.copy(); fb = rc.get('echo', .3) * (1 if name == 'melody' else .7)
                for k in (1, 2, 3):
                    if dt * k < x.shape[1]:
                        s = np.zeros_like(x); s[:, dt * k:] = x[:, :-dt * k]; s = np.stack([lp(c, 3600 / k) for c in s])
                        e += (s[::-1] if k % 2 else s) * fb ** k
                x = e
            send = np.stack([hp(c, 190) for c in x]) * SEND[name] * rc.get('wet', 1.0)
            wet = np.stack([fftconvolve(send[c], ir[c])[:self.N] for c in (0, 1)])
            y = x + wet
            if self.loop_n:                                                   # fold the tail back onto the start
                n = self.loop_n; z = y[:, :n].copy(); rest = y[:, n:]; m = min(n, rest.shape[1]); z[:, :m] += rest[:, :m]; y = z
            g = LAYER_STEM[name]; stems[g] = stems.get(g, 0) + y
        if secs:
            n = self.N; f = ramp(n, .01, 1.0 if secs < 20 else 1.8 if secs <= 60 else 3.0)
            stems = {k: v * f for k, v in stems.items()}
        return stems


def load_part(h, rc):
    """Vic's recording: mono, cleaned a little, nudged by a few cents so an ordinary keyboard matches the track's tuning."""
    cents = nearest_key(rc['hz'])[1] if h.get('match_tuning', True) else 0
    af = 'highpass=f=90,afftdn=nr=10' + (f',rubberband=pitch={2 ** (cents / 1200):.6f}' if abs(cents) > 1 else '')
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.expanduser(h['file']), '-af', af, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, '<f4').astype(float)
    return x / (np.abs(x).max() + 1e-9) * ramp(len(x), .01, .05)

def nearest_key(hz):
    m = 69 + 12 * np.log2(hz / 440); k = int(round(m))
    return ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'][k % 12], float((m - k) * 100)


# ------------------------------------------------------------------ master and files
def ebur(x):
    p = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       input=x.T.astype('<f4').tobytes(), capture_output=True).stderr.decode()
    s = p[p.rfind('Summary'):]
    return float(re.search(r'I:\s+(-?[\d.]+|-inf)', s).group(1)), float(re.search(r'Peak:\s+(-?[\d.]+|-inf)', s).group(1))

def limit(x, ceil_db):
    c = 10 ** (ceil_db / 20); up = np.abs(resample_poly(x, 4, 1, axis=1)).max(0); up = up[:len(up) // 4 * 4].reshape(-1, 4).max(1)
    g = np.minimum(1, c / np.maximum(up, 1e-9)); w = int(.05 * SR) | 1
    g = uniform_filter1d(minimum_filter1d(g, w, mode='nearest'), w, mode='nearest')
    return x * g[:x.shape[1]]

def master(stems, loop=False):
    mix = sum(stems.values()); n = mix.shape[1]
    if loop: mix = np.tile(mix, 3)
    L, _ = ebur(mix); g0 = 10 ** ((LUFS - L) / 20); y = mix * g0
    for _ in range(3):
        z = limit(y, CEIL - .25); L, _ = ebur(z)
        if abs(L - LUFS) < .15: break
        y = y * 10 ** ((LUFS - L) / 20)
    if loop: z = z[:, n:2 * n]
    return z, g0

def write_wav(path, x, rng=np.random.default_rng(3)):
    d = (rng.random(x.shape) - rng.random(x.shape)) / 32768                   # dither
    s = np.clip(np.round((x + d) * 32767), -32768, 32767).astype('<i2')
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(s.T.tobytes())

def mp3(wav, out, rc, br='320k', extra=''):
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', wav, '-c:a', 'libmp3lame', '-b:a', br, '-metadata', 'title=' + rc['title'] + extra,
                    '-metadata', 'artist=' + rc['artist'], '-metadata', 'album=' + rc['series'], '-metadata', 'comment=Composed with AI assistance (code synthesis). No samples.', out], check=True)

def base(rc): return '%s-%s-%ghz' % (rc['id'], re.sub(r'[^a-z0-9]+', '-', rc['title'].lower()).strip('-'), rc['hz'])

def report(name, x):
    L, P = ebur(x); print(json.dumps(dict(file=name, seconds=round(x.shape[1] / SR, 2), lufs=L, true_peak=P))); return L, P

def cmd_sketch(rc, out):
    st = Track(rc).render('60'); x, _ = master(st); p = os.path.join(out, base(rc) + '-sketch-%s' % DATE)
    write_wav(p + '.wav', x); mp3(p + '.wav', p + '.mp3', rc, '256k', ' (sketch)'); report(os.path.basename(p), x)

def cmd_deliver(rc, out):
    d = os.path.join(out, base(rc) + '-' + DATE); os.makedirs(d, exist_ok=True)
    for cut, tag in (('full', 'full'), ('60', '60s'), ('30', '30s'), ('15', '15s'), ('loop', 'loop')):
        st = Track(rc).render(cut); x, g = master(st, cut == 'loop'); p = os.path.join(d, '%s-%s-%s' % (base(rc), tag, DATE))
        write_wav(p + '.wav', x); mp3(p + '.wav', p + '.mp3', rc, '320k', '' if tag == 'full' else ' (%s)' % tag); report(os.path.basename(p), x)
        if cut == 'full':
            pk = max(np.abs(s).max() for s in st.values()) * g; k = g * min(1, .89 / pk)
            for name, s in st.items():
                write_wav(os.path.join(d, '%s-stem-%s-%s.wav' % (base(rc), name, DATE)), s * k)

def cmd_guide(rc, out):
    """Count-in of one bar of clicks, then A, A2 and B with the tune played quietly, for Vic to hum or play over."""
    T = Track(rc); st = T.render('loop', layers=('pad', 'drone', 'melody', 'bass'), mixdb=dict(melody=-20, pad=-23)); x = sum(st.values())[:, :int(12 * T.bar * SR)]
    k = int(T.bar * SR); y = np.zeros((2, x.shape[1] + k)); y[:, k:] = x; click = Voices(1).hit('rim') * .25
    for b in range(rc['beats']): i = int(b * T.beat * SR); y[:, i:i + len(click)] += click
    key, cents = nearest_key(rc['hz']); z, _ = master(dict(a=y)); p = os.path.join(out, '%s-hum-guide-%s' % (base(rc), DATE))
    write_wav(p + '.wav', z); mp3(p + '.wav', p + '.mp3', rc, '192k', ' (guide)'); os.remove(p + '.wav'); print(os.path.basename(p) + '.mp3', '| keyboard key of', key)

def cmd_check(rc, _):
    nb = rc['beats']; n = 0
    for name, notes in rc['phrases'].items():
        for p, s, ln, *_g in notes:
            b = int(p // nb); ch = rc['chords']['B' if name == 'B' else 'A'][b]; iv = {(s - c) % 12 for c in ch}
            if 0 not in iv and (1 in iv or 11 in iv) and ln >= 1: n += 1; print(rc['id'], rc['title'], name, 'beat', p, 'note', s, 'rubs against chord', ch)
        if max(p + ln for p, _, ln, *_g in notes) > 4 * nb + .01: print(rc['id'], name, 'runs past its four bars')
    print(rc['id'], rc['title'], 'clashes:', n)

def cmd_catalog(rc, out):
    """Writes or updates this track's row in the catalog and starts its creation log (an existing log is never touched)."""
    import csv
    path = os.path.join(out, 'catalog-%s.csv' % DATE); logs = os.path.join(out, 'logs'); os.makedirs(logs, exist_ok=True)
    key, cents = nearest_key(rc['hz']); bar = rc['beats'] * 60 / rc['bpm']; log = 'logs/%s-%s.md' % (rc['id'], DATE)
    inst = sorted({rc[k]['inst'] for k in ('pad', 'melody', 'counter', 'ostinato', 'bass') if k in rc} | set(rc.get('perc', {})))
    row = dict(id=rc['id'], title=rc['title'], artist=rc['artist'], series=rc['series'], lane=rc['lane'], route=rc['route'], frequency_hz=rc['hz'],
               nearest_key='%s %+.0f cents' % (key, cents), bpm=rc['bpm'], meter='%d/4' % rc['beats'], mood=rc['mood'], genre_tags=rc['tags'],
               instruments=', '.join(inst) + ' (all synthesized)', full_s=form(rc, 'full')[1], cut_60_s=60, cut_30_s=30, cut_15_s=15,
               loop_s=round(len(form(rc, 'loop')[0]) * bar, 2), vic_part='yes' if rc.get('vic') else 'not recorded yet', status=rc.get('status', 'sketch, waiting on Vic'),
               listed_at=rc.get('listed_at', ''), ai_note='Composed with AI assistance (Claude), built in code; no samples', creation_log=log)
    rows = {r['id']: r for r in csv.DictReader(open(path, encoding='utf-8'))} if os.path.exists(path) else {}
    rows[rc['id']] = row
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, list(row)); w.writeheader(); w.writerows(rows[k] for k in sorted(rows))
    lp_ = os.path.join(out, log)
    if not os.path.exists(lp_):
        open(lp_, 'w', encoding='utf-8').write("""# Creation log: %s (%s)

Keep this honest. It is the record of who made what, for copyright and for any form that asks about AI.

- **Made by Claude, Jan 2, 2027:** chords, melody, arrangement, sounds and mix, written as a recipe and rendered by code.
  Recipe: `tools/music-factory/recipes/%s-%s-%s.json`. Engine: `tools/music-factory/music_factory_%s.py`.
- **Outside recordings or samples:** none.
- **Chosen by Vic:** (date, picked or passed, in his words)
- **Changed by Vic:** (date, what he asked for)
- **Performed by Vic:** (date, what he hummed, sang or played, file name)
- **Route:** store or release, never both (see the README)
- **Listed at:**
""" % (rc['title'], rc['id'], rc['id'], re.sub(r'[^a-z0-9]+', '-', rc['title'].lower()), DATE, DATE))
    print('catalog:', rc['id'], rc['title'])

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('cmd', choices=['sketch', 'deliver', 'guide', 'check', 'catalog']); ap.add_argument('recipes', nargs='+'); ap.add_argument('--out', default='.')
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    for r in a.recipes: globals()['cmd_' + a.cmd](json.load(open(r)), a.out)
