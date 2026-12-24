#!/usr/bin/env python3
"""A Strange World · three theme alternatives, cue 08 · 2026-12-24

Vic, Dec 24: "I hate them. That's not what I meant when referring to strings. Please, take all the creative liberty and give me
3 good alternatives to our current theme." So: real recorded players instead of code pretending to be instruments, and three pieces
that are nothing like each other.

  crossing      D minor, fast. Driving low strings, a long violin melody, horns, a few heavy gated drums. The television one
  parlor        A minor, a slow waltz. An old upright piano, one violin, plucked strings. Small, sad and wrong
  congregation  C minor, slow. A church organ hymn that keeps turning the wrong way, then the whole orchestra stands up

Players: VSCO 2 Community Edition, Versilian Studios (CC0). Upright piano recorded by Simon Dalzell of Ivy Audio. Drums: our CC0 pack.
Every note is written here. No AI music model, no loops.

Usage:  python3 strange_world_themes_cue08_20261224.py crossing|parlor|congregation OUT.wav [--index FILE] [--drums DIR]
Needs:  numpy, scipy, ffmpeg; orchestra-index-20261224.json (made by index_samples_20261224.py), run beside a copy of github.com/sgossner/VSCO-2-CE
"""
import sys, os, json, subprocess, wave
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.ndimage import map_coordinates
SR = 48000; arg = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
INDEX, DRUMS = arg('--index', 'orchestra-index-20261224.json'), arg('--drums', 'samples-cc0-20261220'); rng = np.random.default_rng(1936)
PC = {'C': 0, 'C#': 1, 'Db': 1, 'D': 2, 'D#': 3, 'Eb': 3, 'E': 4, 'F': 5, 'F#': 6, 'Gb': 6, 'G': 7, 'G#': 8, 'Ab': 8, 'A': 9, 'A#': 10, 'Bb': 10, 'B': 11}
M = lambda n: n if isinstance(n, (int, np.integer)) else 12 * (int(n[-1]) + 1) + PC[n[:-1]]
flt = lambda x, kind, f, o=2: sosfilt(butter(o, f, btype=kind, fs=SR, output='sos'), x, axis=-1)

# ------------------------------------------------------------------------------------------------ the players
OFF = {'vln': 1, 'vla': 1, 'vc': 1, 'cb': 1, 'solo': 0, 'harp': 0, 'upright': 0, 'horn': 1, 'tbn': 1, 'glock': 1}
BOOK = {}
for r in json.load(open(INDEX)):
    if r['named']: m = 12 * (int(r['named'][-1]) + 1 + OFF[r['kind'].split('_')[0]]) + PC[r['named'][:-1]]; c = r['cents'] if (r['midi'] == m and abs(r['cents']) < 40) else 0.0
    elif r['kind'] == 'piano': m = 21 + 2 * (int(r['path'][-7:-4]) // 1) if False else 21 + int(r['path'][-7:-4]) * 2; c = r['cents'] if abs(r['midi'] - m) < 1 and abs(r['cents']) < 40 else 0.0
    else: m, c = r['midi'], r['cents']
    r.update(m=m, c=c); BOOK.setdefault(r['kind'], []).append(r)
_cache, _rr, _lag = {}, {}, {}


def sample(r):
    if r['path'] not in _cache:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', r['path'], '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout; x = np.frombuffer(raw, '<f4').reshape(-1, 2).T.astype(float)[:, r['on']:]
        x = flt(x, 'highpass', 28); n = min(x.shape[1], int((1.2 if any(k in r['kind'] for k in ('sus', 'trem', 'solo', 'organ', 'horn', 'tbn')) else 0.25) * SR)); _cache[r['path']] = x = x / (np.sqrt(np.mean(x[:, :n] ** 2)) + 1e-9) * 0.1
        held = n > 0.3 * SR; e = np.sqrt(np.convolve((x[:, :int(1.6 * SR)] ** 2).mean(0), np.ones(480) / 480, 'same')); ref = np.percentile(e, 70) * 0.55 if held else e.max() * 0.6; _lag[r['path']] = max(0.0, np.argmax(e > ref) / SR - (0.012 if held else 0.006))   # how long this recording takes to speak
    return _cache[r['path']]


def pick(kind, m, high):
    z = BOOK[kind]; near = min(abs(r['m'] - m) for r in z); c = [r for r in z if abs(r['m'] - m) == near]; c = [r for r in c if r['m'] == c[0]['m']]; lays = sorted({r['lay'] for r in c}); lay = lays[-1] if high >= 0.5 else lays[0]
    if len(lays) == 3 and 0.33 < high < 0.72: lay = lays[1]
    c = [r for r in c if r['lay'] == lay]; k = (kind, m, lay); _rr[k] = _rr.get(k, -1) + 1; return c[_rr[k] % len(c)]


def shift(x, semis, n, start=0.0):
    ratio = 2 ** (semis / 12); i = start * SR + np.arange(n) * ratio; i = i[i < x.shape[1] - 2]
    a = i.astype(int); f = i - a; p = [x[:, np.clip(a + d, 0, x.shape[1] - 1)] for d in (-1, 0, 1, 2)]
    return p[1] + 0.5 * f * (p[2] - p[0] + f * (2 * p[0] - 5 * p[1] + 4 * p[2] - p[3] + f * (3 * (p[1] - p[2]) + p[3] - p[0])))   # smooth (cubic) resampling


class Mix:
    def __init__(s, dur): s.n = int((dur + 6) * SR); s.dur = dur; s.dry = np.zeros((2, s.n)); s.wet = np.zeros((2, s.n)); s.stem = {}; s.log = []
    def put(s, y, t, pan=0.0, gain=1.0, send=0.3, stem='x', width=0.7):
        a = int(max(0, t) * SR); e = min(s.n, a + y.shape[1]); y = y[:, :e - a]
        if y.shape[1] < 2: return
        mid, side = y.mean(0), 0.5 * (y[0] - y[1]) * width; l, r = (mid + side) * np.cos((pan + 1) * np.pi / 4) * 1.414 * gain, (mid - side) * np.sin((pan + 1) * np.pi / 4) * 1.414 * gain
        s.dry[0, a:e] += l; s.dry[1, a:e] += r; s.wet[0, a:e] += l * send; s.wet[1, a:e] += r * send; s.stem.setdefault(stem, np.zeros(s.n, np.float32))[a:e] += (0.5 * (l + r)).astype(np.float32)

    def long(s, kind, note, t, dur, e0=0.5, e1=None, peak=None, legato=False, gain=1.0, atk=0.07, rel=0.30, loose=0.010, tune=4, **k):
        """A bowed, blown or organ note. e0, e1: how hard at the start and the end; peak: how hard in the middle. Soft and loud
        recordings are blended as it swells, the way players change colour, not only volume."""
        m = M(note); e1 = e0 if e1 is None else e1; pk = peak if peak is not None else (e0 + e1) / 2; n = int((dur + rel + 0.09) * SR); u = np.linspace(0, 1, n); e = np.interp(u, [0, 0.45, 1], [e0, pk, e1]); e = np.clip(e, 0, 1); out = np.zeros((2, n)); dt = rng.normal(0, loose); det = rng.normal(0, tune) / 100
        for high, w in ((0.0, np.cos(e * np.pi / 2)), (1.0, np.sin(e * np.pi / 2))):
            r = pick(kind, m, high); x = sample(r); lag = _lag[r['path']]; early = 0.035 if legato else min(0.11, t + dt); y = shift(x, m - r['m'] - r['c'] / 100 + det, n, start=max(0.0, lag - early) + (0.11 if legato else 0.0)); out[:, :y.shape[1]] += y * w[:y.shape[1]]
            if y.shape[1] < n: q = int(0.3 * SR); out[:, y.shape[1] - q:y.shape[1]] *= np.linspace(1, 0, q)
        env = np.ones(n); a = int((atk + (0.03 if legato else 0)) * SR); env[:a] = np.sin(np.linspace(0, np.pi / 2, a)) ** (1 if legato else 1.4); q = int(rel * SR); env[-q:] *= np.cos(np.linspace(0, np.pi / 2, q)) ** 1.5
        s.put(out * env * (0.30 + 0.80 * e), t + dt - early, gain=gain, **k); s.log.append((t, dur, m, kind))

    def short(s, kind, note, t, vel=0.7, gain=1.0, cut=None, loose=0.005, tune=3, **k):
        """A plucked, struck or bounced note."""
        m = M(note); r = pick(kind, m, vel); x = sample(r); lag = _lag[r['path']]; early = min(lag, max(0, t)); n = int(((cut + early) if cut else 6.0) * SR); y = shift(x, m - r['m'] - r['c'] / 100 + rng.normal(0, tune) / 100, n, start=lag - early); q = min(y.shape[1], int((0.12 if cut else 0.4) * SR)); y = y.copy(); y[:, -q:] *= np.linspace(1, 0, q); s.put(y * (0.25 + 0.75 * vel), max(0, t - early + rng.normal(0, loose)), gain=gain, **k)
        s.log.append((t, cut or 0.5, m, kind))

    def line(s, kind, notes, t0, T, legato=True, base=0.5, swell=0.25, over=0.06, **k):
        """A melody: [(note or None, beats[, how hard])], phrased: long notes swell, everything overlaps a little."""
        b = 0.0; first = True
        for z in notes:
            nm, d = z[0], z[1]; h = z[2] if len(z) > 2 else base
            if nm is not None: a, e = T(t0 + b), T(t0 + b + d); s.long(kind, nm, a, e - a + over, e0=h, e1=(0.02 if d > 4 else max(0.05, h - 0.08)), peak=min(1, h + swell * min(1, d / 2)), legato=legato and not first, **k); first = False
            else: first = True
            b += d

    def drum(s, name, t, gain, ratio=1.0, cut=None, **k):
        key = ('drum', name)
        if key not in _cache: raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(DRUMS, name + '.flac'), '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout; _cache[key] = np.frombuffer(raw, '<f4').reshape(-1, 2).T.astype(float)
        x = _cache[key]; y = shift(x, 12 * np.log2(ratio), int(x.shape[1] / ratio) if not cut else int(cut * SR)).copy(); q = min(y.shape[1], int((0.05 if cut else 0.2) * SR)); y[:, -q:] *= np.linspace(1, 0, q); s.put(y, t, gain=gain, stem=k.pop('stem', 'drums'), **k)

    def big(s, t, v, what):
        """The 1980s drum: a real hit, its room squashed and shut like a door."""
        name, ratio = {'low': ('ltom_center_vl16', 0.74), 'mid': ('ltom_center_vl15', 1.0), 'high': ('htom_center_vl15', 0.9), 'snare': ('snare_rimshot_vl11', 0.94), 'kick': ('kick_snon_vl4_rr1', 1.0)}[what]
        s.drum(name + '_close', t, 0.85 * v, ratio, send=0.10); key = ('gated', name, ratio)
        if key not in _cache:
            s.drum(name + '_room', 1e6, 0); x = shift(_cache[('drum', name + '_room')], 12 * np.log2(ratio), int(0.46 * SR)).copy(); e = np.sqrt(np.maximum(1e-9, np.convolve((x ** 2).mean(0), np.ones(480) / 480, 'same'))); x = x / (e + 0.03 * e.max()) ** 0.75; g = np.ones(x.shape[1]); q = int(0.035 * SR); g[int(0.40 * SR):] = 0; g[int(0.40 * SR) - q:int(0.40 * SR)] = np.linspace(1, 0, q); _cache[key] = x * g / np.max(np.abs(x))
        s.put(_cache[key], t, gain=0.46 * v, send=0.12, stem='drums')

    def finish(s, path, room=2.6, wet=0.55, lufs_hint=0.0, fade=2.5):
        """One hall for everybody, then as little processing as possible."""
        r_ = np.random.default_rng(12); n = int((room + 0.6) * SR); t = np.arange(n) / SR; ir = np.zeros((2, n))
        for c in (0, 1):
            z = r_.standard_normal(n)
            for lo, hi, k in ((60, 300, 1.05), (300, 1500, 1.0), (1500, 4500, 0.72), (4500, 10000, 0.42)): ir[c] += flt(z, 'bandpass', [lo, hi]) * np.exp(-6.9 * t / (room * k))
            ir[c] *= 1 - np.exp(-t / 0.018); ir[c] = np.roll(ir[c], int(0.024 * SR)); ir[c][:int(0.024 * SR)] = 0
            for d in r_.uniform(0.011, 0.075, 9): ir[c][int(d * SR)] += r_.choice([-1, 1]) * 5.0 * np.exp(-d / 0.05)
        ir /= np.sqrt(np.sum(ir ** 2, axis=1, keepdims=True)); w = np.stack([fftconvolve(flt(s.wet[c], 'highpass', 140), ir[c])[:s.n] for c in (0, 1)]); x = s.dry + wet * w; x = flt(x, 'highpass', 30); x = x + 0.10 * flt(x, 'highpass', 6000, 1)
        N = int(s.dur * SR); x = x[:, :N]; q = int(fade * SR); x[:, -q:] *= np.cos(np.linspace(0, np.pi / 2, q)) ** 1.3; ref = np.percentile(np.abs(x), 99.95); x = np.tanh(0.85 * x / ref) / np.tanh(0.85); x *= 0.80 / np.max(np.abs(x))
        f = wave.open(path, 'wb'); f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((x.T * 32767).astype('<i2').tobytes()); f.close(); db = lambda y: 20 * np.log10(np.sqrt(np.mean(y.astype(float) ** 2)) + 1e-9)
        print(path, '%.1f s' % s.dur, '| ' + ' '.join('%s %.0f' % (k, db(v[:N])) for k, v in sorted(s.stem.items()))); json.dump([[round(a, 3), round(b, 3), int(c), d] for a, b, c, d in s.log], open(path.replace('.wav', '-notes.json'), 'w'))


def clock(points):
    """points = [(beat, bpm)]: the tempo there, gliding between. Gives beat -> seconds, so the music can breathe and slow down."""
    b = np.linspace(0, points[-1][0] + 40, 60000); bpm = np.interp(b, [p[0] for p in points], [p[1] for p in points]); t = np.r_[0, np.cumsum(60 / bpm[:-1] * np.diff(b))]; return lambda x: float(np.interp(x, b, t))


def synth_pulse(f, dur):
    n = int(dur * SR); t = np.arange(n) / SR; x = sum((1 / k ** 0.9) * np.exp(-t * (1.0 + 1.9 * (k - 1))) * np.sin(2 * np.pi * k * f * t + 0.3 * k) for k in range(1, 22)); x = np.tanh(1.2 * x) * 0.10; a, q = int(0.004 * SR), int(0.03 * SR); x[:a] *= np.linspace(0, 1, a); x[-q:] *= np.linspace(1, 0, q); return np.stack([x, x])


# ------------------------------------------------------------------------------------------------ 1. the crossing
def crossing(path):
    T = clock([(0, 124), (92, 124), (96, 118)]); m = Mix(T(96) + 5.2); bar = lambda b: 4 * b
    CH = {'Dm': (50, 57, 62, 65), 'Bb': (46, 53, 58, 62), 'Gm': (43, 50, 55, 58), 'A': (45, 52, 57, 61), 'Fm': (53, 60, 65, 68), 'Db': (49, 56, 61, 65), 'Bbm': (46, 53, 58, 61), 'C': (48, 55, 60, 64), 'Eb': (51, 58, 63, 67)}   # root, fifth, octave, third
    P = ['Dm'] * 4 + ['Dm', 'Dm', 'Bb', 'Bb', 'Gm', 'Gm', 'A', 'A'] + ['Fm', 'Fm', 'Db', 'Db', 'Bbm', 'Bbm', 'C', 'C'] + ['Dm', 'Bb', 'Gm', 'A']
    CELL = [0, 0, 1, 0, 0, 2, 0, 0, 1, 0, 2, 0, 1, 0, 3, 1]; ACC = [1, .5, .62, 1, .5, .62, 1, .5, .62, 1, .5, .62, .95, .5, .9, .6]
    for b, c in enumerate(P):
        k = 0.55 + 0.45 * min(1, b / 12); r = CH[c]
        for i in range(16):
            t = T(bar(b) + i / 4); nt = r[CELL[i]]; nt += 12 if nt < 48 else 0
            if b >= 1: m.short('vla_spic', nt + 12 if nt < 55 else nt, t, vel=k * ACC[i], gain=0.50, cut=0.30, pan=0.18, send=0.32, stem='low strings')
            m.short('vc_spic', nt - (12 if nt >= 60 else 0), t, vel=k * ACC[i], gain=0.60, cut=0.32, pan=0.42, send=0.28, stem='low strings')
            if b >= 12 and i % 2 == 0: m.short('vln_spic', r[2] + (12 if i % 4 else 24) if r[2] < 60 else r[2] + 12, t, vel=0.8 * ACC[i], gain=0.34, cut=0.25, pan=-0.35, send=0.4, stem='low strings')
        for i in range(8):
            f = 440 * 2 ** (((r[0] - 12 if r[0] > 45 else r[0]) - 69) / 12); m.put(synth_pulse(f, 0.22), T(bar(b) + i / 2), gain=(0.55 if b < 4 else 0.95) * (1.0 if i % 2 == 0 else 0.7), send=0.03, stem='pulse')
        for i in (0, 2.5): m.short('cb_spic', (r[0] - 12) if r[0] >= 45 else r[0], T(bar(b) + i), vel=0.9, gain=0.75, cut=0.5, pan=0.5, send=0.2, stem='low strings')
    A = [('D5', 2, .45), ('E5', 1, .5), ('F5', 1, .55), ('A5', 3, .65), ('G5', 1, .55), ('F5', 2, .6), ('E5', 1, .5), ('D5', 1, .5), ('Bb5', 3, .72), ('A5', 1, .6), ('G5', 2, .6), ('A5', 1, .62), ('Bb5', 1, .68), ('D6', 3, .8), ('C6', 1, .7), ('C#6', 2, .8), ('Bb5', 1, .7), ('A5', 1, .65), ('E5', 3, .6), (None, 1)]
    B = [('F5', 2, .75), ('G5', 1, .75), ('Ab5', 1, .8), ('C6', 3, .88), ('Bb5', 1, .8), ('Ab5', 2, .82), ('G5', 1, .78), ('F5', 1, .78), ('Db6', 3, .95), ('C6', 1, .85), ('Bb5', 2, .85), ('C6', 1, .9), ('Db6', 1, .92), ('F6', 3, 1), ('Eb6', 1, .95), ('E6', 2, 1), ('Db6', 1, .92), ('C6', 1, .9), ('G5', 2, .85), ('Bb5', 2, .9)]
    C_ = [('A5', 3, .95), ('D6', 1, .95), ('F6', 3, 1), ('E6', 1, .95), ('D6', 2, .95), ('Bb5', 1, .9), ('G5', 1, .88), ('C#6', 2, 1), ('E6', 2, 1)]
    dn = lambda z, o: [((None if a[0] is None else M(a[0]) - 12 * o),) + tuple(a[1:]) for a in z]
    for notes, b0, g in ((A, 4, 0.80), (B, 12, 0.92), (C_, 20, 1.0)):
        m.line('vln_sus', notes, bar(b0), T, gain=1.42 * g, pan=-0.30, send=0.50, stem='melody'); m.line('vla_sus', dn(notes, 1), bar(b0), T, gain=0.72 * g, pan=0.05, send=0.45, stem='melody')
        if b0 >= 12: m.line('vln_sus', dn(notes, 1), bar(b0), T, gain=0.50 * g, pan=-0.10, send=0.5, stem='melody', tune=8)
    low = [('D3', 8), ('Bb2', 8), ('G2', 8), ('A2', 8), ('F3', 8), ('Db3', 8), ('Bb2', 8), ('C3', 8), ('D3', 4), ('Bb2', 4), ('G2', 4), ('A2', 4)]; m.line('vc_sus', [(a, d, 0.35 + 0.05 * i) for i, (a, d) in enumerate(low)], bar(4), T, gain=0.52, pan=0.40, send=0.4, stem='cellos')
    for b0, ns, h in ((12, ('C4', 'F4', 'Ab4'), .5), (14, ('Db4', 'F4', 'Ab4'), .55), (16, ('Db4', 'F4', 'Bb4'), .65), (18, ('C4', 'E4', 'G4'), .8)): [m.long('horn', q, T(bar(b0)), T(bar(b0 + 2)) - T(bar(b0)), h - .15, h, peak=h, gain=0.40, pan=-0.12 + 0.12 * j, send=0.6, atk=0.12, stem='horns') for j, q in enumerate(ns)]
    for b0, ns in ((20, ('D4', 'F4', 'A4')), (21, ('D4', 'F4', 'Bb4')), (22, ('D4', 'G4', 'Bb4')), (23, ('C#4', 'E4', 'A4'))): [m.long('horn', q, T(bar(b0)), T(bar(b0 + 1)) - T(bar(b0)), .85, .85, gain=0.42, pan=-0.12 + 0.12 * j, send=0.6, atk=0.08, stem='horns') for j, q in enumerate(ns)]; m.long('tbn', M(ns[0]) - 12, T(bar(b0)), T(bar(b0 + 1)) - T(bar(b0)), .8, .8, gain=0.40, pan=0.3, send=0.5, stem='horns')
    for q in ('A5', 'D6'): m.long('vln_trem', q, T(4), T(16) - T(4), 0.0, 0.75, peak=0.2, gain=0.42, pan=-0.45, send=0.7, atk=1.5, rel=0.2, stem='tremolo')
    m.drum('timp_A2_loud_1', 0, 0.45, 2 ** (5 / 12), send=0.4); m.drum('bassdrum_ff', 0, 0.4, send=0.3); m.drum('cymbal_swell', max(0, T(16) - 2.6), 0.20, cut=2.65, send=0.5); m.drum('cymbal_swell', T(48) - 2.6, 0.24, cut=2.65, send=0.5); m.drum('cymbal_swell', T(96) - 2.6, 0.28, cut=2.65, send=0.5)
    for b in range(4, 24):
        if b % 2 == 0: m.big(T(bar(b)), 1.0, 'low'); m.big(T(bar(b)), 0.9, 'kick')
        else: m.big(T(bar(b) + 1), 0.9, 'snare'); m.big(T(bar(b) + 3), 0.75, 'mid'); m.big(T(bar(b) + 3.5), 0.85, 'low')
        if b >= 12 and b % 2 == 0: m.big(T(bar(b) + 3), 0.85, 'snare')
    for i, w in ((13, 'high'), (14, 'high'), (14.75, 'mid'), (15.5, 'low'), (92.5, 'high'), (93, 'high'), (93.5, 'mid'), (94, 'mid'), (94.5, 'low'), (95, 'low'), (95.5, 'low')): m.big(T(i), 0.9, w)
    e = T(96); m.big(e, 1.1, 'low'); m.big(e, 1.0, 'kick'); m.drum('timp_A2_loud_1', e, 0.7, 2 ** (5 / 12), send=0.5); m.drum('bassdrum_fff', e, 0.6, send=0.3); m.drum('gong_ff', e, 0.16, send=0.6); m.drum('crash_crash_vl3_rr1_room', e, 0.22, send=0.4)
    for q, kd, g, p in (('D6', 'vln_sus', .8, -.4), ('A5', 'vln_sus', .6, -.2), ('D5', 'vla_sus', .6, .05), ('A3', 'vc_sus', .6, .4), ('D2', 'vc_sus', .8, .4), ('D4', 'horn', .45, 0)): m.long(kd, q, e, 2.6, 1.0, 0.1, peak=0.55, gain=g, pan=p, send=0.7, atk=0.03, rel=2.0, stem='last chord')
    m.finish(path, room=2.3, wet=0.50)


# ------------------------------------------------------------------------------------------------ 2. the parlor
def parlor(path):
    T = clock([(0, 88), (2.5, 96), (11, 92), (12, 98), (33, 98), (36, 90), (37, 100), (56, 104), (60, 96), (63, 78), (66, 62), (69, 52)]); m = Mix(T(69) + 6.0); q3 = lambda b: 3 * b
    V = {'Am': ('A2', ('C4', 'E4')), 'F': ('F2', ('C4', 'A3')), 'Dm': ('D2', ('A3', 'F4')), 'E': ('E2', ('B3', 'G#3')), 'E7': ('E2', ('D4', 'G#3')), 'C': ('C3', ('G3', 'E4')), 'Bb': ('Bb2', ('D4', 'F4')), 'AmE': ('E2', ('A3', 'C4')), 'B0': ('B2', ('D4', 'F4'))}
    P = ['Am', 'F', 'Am', 'E7'] + ['Am', 'Am', 'F', 'F', 'Dm', 'Dm', 'E', 'E7'] + ['Am', 'C', 'F', 'Bb', 'Dm', 'B0', 'AmE', 'E7'] + ['Am', 'Bb', 'Am']
    for b, c in enumerate(P[:22]):
        lo, up_ = V[c]; k = 0.42 if b < 12 else 0.58; t = T(q3(b)); m.short('piano', lo, t, vel=k + 0.05, gain=1.15, pan=-0.10, send=0.30, cut=2.4, stem='piano')
        for i in (1, 2): [m.short('piano', n_, T(q3(b) + i) + 0.006 * j, vel=k - 0.12 - 0.04 * (i == 2), gain=0.72, pan=-0.02, send=0.30, cut=0.9, stem='piano') for j, n_ in enumerate(up_)]
        if b >= 12: m.short('cb_pizz', M(lo) - (12 if M(lo) >= 45 else 0), t, vel=0.6, gain=1.1, pan=0.45, send=0.3, cut=1.6, stem='plucked'); [m.short('vla_pizz' if j else 'vln_pizz', M(n_) + (12 if j == 0 else 0), T(q3(b) + i), vel=0.5, gain=0.95, pan=(-0.3, 0.2)[j], send=0.45, stem='plucked') for i in (1, 2) for j, n_ in enumerate(up_)]
    I = [('A4', 1, .4), ('C5', 1, .42), ('E5', 1, .46), ('F5', 1.5, .5), ('E5', .5, .4), ('C5', 1, .4), ('A4', 1, .4), ('B4', 1, .42), ('C5', 1, .42), ('D5', 1.5, .44), ('B4', .5, .36), ('G#4', 1, .36)]; b = 0.0
    for n_, d, v in I: m.short('piano', n_, T(b), vel=v + .10, gain=0.95, pan=0.08, send=0.35, cut=2.2, stem='piano'); m.short('glock', M(n_) + 24, T(b) + 0.01, vel=0.5, gain=0.28, pan=0.25, send=0.7, stem='music box'); b += d
    A = [('C5', 2, .4), ('B4', 1, .38), ('A4', 2, .4), ('E5', 1, .5), ('F5', 2, .58), ('E5', 1, .5), ('C5', 3, .48), ('D5', 2, .5), ('C5', 1, .45), ('A4', 2, .45), ('F5', 1, .58), ('E5', 1.5, .6), ('D5', .5, .5), ('B4', 1, .48), ('G#4', 2.6, .42), (None, .4)]
    B = [('C5', 2, .55), ('B4', 1, .5), ('G5', 2.5, .75), ('E5', .5, .6), ('A5', 2, .85), ('G5', 1, .75), ('F5', 2, .78), ('D5', 1, .65), ('F5', 1, .75), ('E5', 1, .7), ('D5', 1, .68), ('Ab5', 2, .88), ('F5', 1, .75), ('E5', 2, .75), ('C5', 1, .6), ('B4', 1.5, .6), ('D5', .75, .55), ('G#4', .75, .5)]
    E_ = [('A4', 2.0, .5), ('C5', 1, .45), ('Bb4', 2, .45), ('D5', 1, .42), ('E5', 4.2, .34)]
    for notes, b0, g in ((A, 12, 1.0), (B, 36, 1.12), (E_, 60, 0.95)): m.line('solo', notes, b0, T, gain=1.02 * g, pan=-0.22, send=0.55, over=0.05, swell=0.30, stem='violin', loose=0.012)
    b = 36.0
    for z in B:
        if z[1] >= 1: m.short('glock', M(z[0]) + 12, T(b), vel=0.5, gain=0.24, pan=0.35, send=0.8, stem='music box')
        b += z[1]
    for b0, d, ns, h in ((24, 6, ('D3', 'A3'), .15), (30, 6, ('E3', 'B3'), .2), (36, 3, ('A2', 'E3', 'C4'), .35), (39, 3, ('C3', 'G3', 'C4'), .4), (42, 3, ('F2', 'C4', 'A3'), .45), (45, 3, ('Bb2', 'F3', 'D4'), .5), (48, 3, ('D3', 'A3', 'F4'), .5), (51, 3, ('B2', 'F3', 'D4'), .55), (54, 3, ('E3', 'A3', 'C4'), .5), (57, 3, ('E3', 'B3', 'D4'), .5), (60, 3, ('A2', 'E3', 'C4'), .35), (63, 3, ('Bb2', 'F3', 'D4'), .3), (66, 4.5, ('A2', 'E3', 'B3'), .25)):
        for j, n_ in enumerate(ns): kd = 'vc_sus' if j < 2 else 'vla_sus'; m.long(kd, n_, T(b0), T(b0 + d) - T(b0) + 0.08, h, h * .8, peak=h + .12, legato=b0 > 24, gain=0.50, pan=(0.42, 0.30, 0.05)[j], send=0.5, atk=0.16, stem='cellos', rel=0.5 if b0 < 66 else 2.4)
    for n_, h in (('E6', .25), ('F6', .15)): m.long('vln_trem', n_, T(57), T(66) - T(57), 0, .1, peak=h + .1, gain=0.20, pan=-0.5, send=0.9, atk=1.2, rel=1.2, stem='tremolo')
    for i, n_ in enumerate(('A2', 'E3', 'A3', 'C4', 'E4', 'A4', 'B4', 'E5')): m.short('harp', n_, T(66) + 0.075 * i, vel=0.6, gain=0.50, pan=0.35, send=0.6, stem='plucked')
    m.short('piano', 'A1', T(66) + 0.02, vel=0.7, gain=1.0, pan=-0.1, send=0.4, stem='piano'); m.short('piano', 'E5', T(68.2), vel=0.35, gain=0.8, pan=0.1, send=0.5, stem='piano'); m.short('piano', 'D#5', T(69.4), vel=0.30, gain=0.8, pan=0.1, send=0.5, stem='piano')
    m.finish(path, room=2.0, wet=0.50, fade=3.0)


# ------------------------------------------------------------------------------------------------ 3. the congregation
def congregation(path):
    T = clock([(0, 72), (30, 72), (32, 64), (33, 74), (46, 74), (48, 58)]); m = Mix(T(48) + 7.0)
    H = [(('C5', 'D5'), 'G4', 'Eb4', 'C3'), (('Eb5',), 'G4', 'C4', 'Eb3'), (('F5', 'Eb5'), 'Ab4', 'C4', 'F3'), (('D5',), 'G4', 'B3', 'G2'), (('Eb5', 'G5'), 'G4', 'Eb4', 'C3'), (('Ab5',), 'C5', 'Eb4', 'Ab2'), (('F5', 'D5'), 'Ab4', 'D4', 'F3'), (('B4',), 'G4', 'D4', 'G2'),
         (('C5', 'Eb5'), 'G4', 'Eb4', 'C3'), (('F5', 'Db5'), 'Bb4', 'F4', 'Bb2'), (('C5', 'F5'), 'Ab4', 'F4', 'Ab2'), (('Ab5', 'F5'), 'Db5', 'F4', 'Db3'), (('Eb5', 'C5'), 'Ab4', 'Eb4', 'Ab2'), (('C5',), 'F#4', 'Eb4', 'A2'), (('C5',), 'G4', 'D4', 'G2'), (('B4',), 'G4', 'F4', 'G2')]
    seq = H + H[4:12]; n0 = len(H)                                                   # two beats per entry; the second time everyone plays
    for i, (s_, a, t_, b_) in enumerate(seq):
        b = 2 * i; t, d = T(b), T(b + 2) - T(b); full = i >= n0; org = 'organ_loud' if full else 'organ_quiet'; h = 0.5; soft = 1.0 if full else (0.36 + 0.014 * i if i < 8 else 0.55 + 0.012 * i)      # it starts as one organist in an empty church
        for j, x in enumerate((a, t_)): m.long(org, x, t, d - 0.03, h, h, gain=(0.50 if full else 0.62) * soft, pan=(-0.12, 0.12)[j], send=0.65, atk=0.03, rel=0.18, tune=1, loose=0.004, stem='organ')
        m.long(org, M(b_) - (12 if full else 0), t, d - 0.02, h, h, gain=0.70 * soft, pan=0.0, send=0.5, atk=0.04, rel=0.2, tune=1, loose=0.004, stem='organ')
        for k, x in enumerate(s_):
            tt, dd = T(b + k * 2 / len(s_)), T(b + (k + 1) * 2 / len(s_)) - T(b + k * 2 / len(s_)); m.long(org, x, tt, dd - 0.03, h, h, gain=(0.60 if full else 0.80) * soft, pan=0, send=0.65, atk=0.025, rel=0.18, tune=1, loose=0.004, stem='organ')
            if i >= 8: v = 0.35 + 0.05 * (i - 8) if not full else min(1, 0.80 + 0.03 * (i - n0)); m.long('vln_sus', M(x) + (12 if full else 0), tt, dd + 0.06, v, v, peak=min(1, v + .15), legato=k > 0 or i > 8, gain=1.10 if full else 0.75, pan=-0.40, send=0.55, stem='strings'); m.long('vla_sus', x, tt, dd + 0.06, v, v, legato=k > 0 or i > 8, gain=0.50, pan=0.0, send=0.5, stem='strings')
        if i >= 4: v = 0.25 + 0.03 * i if not full else 0.85; m.long('vc_sus', b_, t, d + 0.08, min(1, v), min(1, v), legato=i > 4, gain=0.72 * (0.7 if i < 8 else 1.0), pan=0.42, send=0.45, stem='strings'); m.long('cb_sus', M(b_) - 12, t, d + 0.08, min(1, v), min(1, v), gain=0.62, pan=0.5, send=0.35, stem='strings') if M(b_) - 12 >= 30 else None
        if full: [m.long('horn', x, t, d + 0.05, .8, .8, peak=.95, gain=0.40, pan=-0.2 + 0.2 * j, send=0.6, atk=0.06, stem='brass') for j, x in enumerate((a, t_))]; m.long('tbn', b_, t, d + 0.04, .9, .85, gain=0.55, pan=0.35, send=0.5, atk=0.05, stem='brass')
    for b in range(0, 48, 4):                                                         # the walk to the front of the church
        v = 0.50 if b < 32 else 1.15; m.drum('bassdrum_ff', T(b), 0.62 * v, send=0.45); m.drum('bassdrum_ff', T(b + 2), 0.36 * v, send=0.45); m.drum('bassdrum_ff', T(b + 3.5), 0.24 * v, send=0.45)
        if b >= 32: m.drum('timp_A2_loud_1', T(b), 0.40, 2 ** (3 / 12), send=0.4); m.big(T(b + 2), 0.75, 'low')
    for b in (0, 8, 16, 24, 32, 40): m.short('glock', 'C5', T(b), vel=0.9, gain=0.30, pan=0.3, send=0.9, stem='bell') if False else m.put(shift(sample(pick('glock', 84, 0.9)), -26.0, int(5.5 * SR)) * np.exp(-np.arange(int(5.5 * SR)) / (1.6 * SR))[None, :shift(sample(pick('glock', 84, 0.9)), -26.0, int(5.5 * SR)).shape[1]], T(b), pan=0.3, gain=0.75, send=0.8, stem='bell')
    m.drum('cymbal_swell', T(32) - 2.7, 0.30, cut=2.75, send=0.5); m.drum('crash_crash_vl3_rr1_room', T(32), 0.16, send=0.5); m.drum('cymbal_swell', T(48) - 2.7, 0.26, cut=2.75, send=0.5)
    e = T(48); m.drum('timp_A2_loud_1', e, 0.75, 2 ** (3 / 12), send=0.5); m.drum('bassdrum_fff', e, 0.6, send=0.4); m.drum('gong_ff', e, 0.14, send=0.7)
    for x, kd, g, p, L in (('C2', 'organ_loud', .75, 0, 2.2), ('G3', 'organ_loud', .5, .1, 2.2), ('C4', 'organ_loud', .5, -.1, 2.2), ('Eb4', 'organ_loud', .5, .1, 2.2), ('G4', 'organ_loud', .55, 0, 2.2), ('C5', 'organ_loud', .6, 0, 2.2), ('C6', 'vln_sus', .7, -.4, 2.2), ('C3', 'vc_sus', .7, .4, 2.2), ('C3', 'tbn', .5, .35, 2.0), ('G4', 'horn', .4, -.1, 2.0)): m.long(kd, x, e, L, .95, .8, gain=g, pan=p, send=0.8, atk=0.03, rel=0.35, stem='last chord')
    for x, h in (('C6', .12), ('Db6', .16)): m.long('vln_trem', x, e + 1.6, 4.0, 0.02, 0.0, peak=h, gain=0.30, pan=-0.35, send=1.0, atk=1.2, rel=1.2, stem='tremolo')       # what is left in the air when the organ stops
    m.finish(path, room=3.6, wet=0.62, fade=3.0)


if __name__ == '__main__': {'crossing': crossing, 'parlor': parlor, 'congregation': congregation}[sys.argv[1]](sys.argv[2])
