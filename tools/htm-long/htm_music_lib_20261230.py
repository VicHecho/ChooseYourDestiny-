"""Hack The Matrix long video: background music played from the CYD sound library (2026-12-30).

Vic (Dec 30): "Redo the music using my Mac mini sound library." The Mac mini was offline, so this uses the copy of
that library already in the repo (sound-library/tera-mangala/, Tera Mangala "365 Solfeggio Frequencies Samples",
pulled from the Mac on Dec 7). Same shape as htm_music_20261206.py so the builder can swap it in:
    make_music(total_s, ex_start_s, ex_end_s) -> float32 stereo array at 44.1 kHz
Preview: python3 htm_music_lib_20261230.py out.wav total ex_start ex_end

Sound: A minor at 72 BPM, Am-F-C-G, one chord a bar, like the original, but tuned to A = 444 Hz so that
  - A2 is exactly 111 Hz (the portal tone),
  - the 528 Hz celesta bell is C5 and the 396 Hz tubular bell is G4, so those two play at their true solfeggio pitch.
Layers (all sampled from the library except the sub and the 111 Hz tone):
  pad   528 Hz Rev Strings, resampled to each chord's three notes, slow swell per bar
  arp   639 Hz Kalimba one-shots, resampled to the chord tones, 8th notes (talk sections only)
  bells 528 Hz Celesta Bell on the C bar, 396 Hz Tubular Bell on the G bar, true pitch, no resampling
  hats  396 Hz Hand Cymbals hits, high-passed, on the off-beats (talk sections only)
  sub   sine on the chord root, plus a steady 111 Hz portal tone
  exercise: arp, hats and sub drop out; pad, portal tone, bells (every other cycle) and 396 Hz Windchimes stay.
Licence: the pack says royalty-free, commercial use (see sound-library/sound-library-catalog-20261207.md).
"""
import os, subprocess, sys, wave
from fractions import Fraction
import numpy as np
from scipy.signal import butter, sosfilt, resample_poly

SR = 44100
BPM = 72.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT
A4 = 444.0
LIB = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'sound-library', 'tera-mangala')

def hz(midi):
    return A4 * 2 ** ((midi - 69) / 12)

# A minor: Am - F - C - G (root MIDI for the sub, triad MIDI for pad/arp)
CHORDS = [(45, [57, 60, 64]),   # Am: A2 = 111 Hz; A3 C4 E4
          (41, [53, 57, 60]),   # F
          (48, [55, 60, 64]),   # C
          (43, [55, 59, 62])]   # G

def load(name):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(LIB, name), '-ac', '1', '-ar', str(SR),
                          '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()

def filt(x, f, kind):
    return sosfilt(butter(2, f, kind, fs=SR, output='sos'), x)

def envelope_db(x, win=0.01):
    h = int(win * SR)
    e = np.sqrt(np.convolve(x ** 2, np.ones(h) / h, 'same')[::h] + 1e-12)
    return 20 * np.log10(e), h

def hits(x, gap=0.9, within=8.0):
    """Onsets followed by at least `gap` s without another onset, loudest first."""
    db, h = envelope_db(x / (np.abs(x).max() + 1e-9))
    on = [i for i in range(4, len(db)) if db[i] - db[i - 4] > 8 and db[i] > -50]
    ons = []
    for i in on:
        if not ons or i - ons[-1] > 5:
            ons.append(i)
    keep = []
    for k, i in enumerate(ons):
        nxt = ons[k + 1] if k + 1 < len(ons) else len(db)
        if (nxt - i) * h / SR >= gap:
            keep.append((db[i:i + 10].max(), i * h))
    if not keep:
        return []
    top = max(p for p, _ in keep)
    return [s for p, s in sorted(keep, reverse=True) if p >= top - within]

def f0(x, s, label):
    seg = x[s + int(0.03 * SR): s + int(0.33 * SR)]
    sp = np.abs(np.fft.rfft(seg * np.hanning(len(seg)), 1 << 16)); fr = np.fft.rfftfreq(1 << 16, 1 / SR)
    m = (fr > label * 0.94) & (fr < label * 1.06)
    return float(fr[m][np.argmax(sp[m])])

def oneshot(x, s, length):
    a = max(0, s - int(0.004 * SR)); y = x[a:a + int(length * SR)].copy()
    y[:int(0.004 * SR)] *= np.linspace(0, 1, int(0.004 * SR))
    tail = int(len(y) * 0.35); y[-tail:] *= np.linspace(1, 0, tail) ** 2
    return y / (np.abs(y).max() + 1e-9)

def shift(y, ratio):
    """Play y faster/slower so its pitch moves by `ratio` (sampler-style resampling)."""
    if abs(ratio - 1) < 1e-4:
        return y
    fr = Fraction(ratio).limit_denominator(200)
    return resample_poly(y, fr.denominator, fr.numerator).astype(np.float32)

def add(buf, y, at, gain, pan=0.5):
    i = int(at * SR)
    if i >= len(buf) or i + len(y) <= 0:
        return
    j = min(len(buf), i + len(y)); y = y[:j - i]
    buf[i:j, 0] += y * gain * np.cos(pan * np.pi / 2) * 1.41
    buf[i:j, 1] += y * gain * np.sin(pan * np.pi / 2) * 1.41

_KIT = None
def kit():
    global _KIT
    if _KIT:
        return _KIT
    k = {}
    x = load('tm-231-639hz-kalimba.mp3')
    hs = hits(x)[:4]
    k['arp'] = [(oneshot(x, s, 1.3), f0(x, s, 639)) for s in hs]
    x = load('tm-186-528hz-celesta-bell.mp3'); s = hits(x, gap=1.5)[0]
    k['celesta'] = (oneshot(x, s, 3.2), 528.0)
    x = load('tm-136-396hz-tubular-bells-1.mp3'); s = hits(x, gap=1.5)[0]
    k['tubular'] = (oneshot(x, s, 3.2), 396.0)
    x = filt(load('tm-121-396hz-hand-cymbals.mp3'), 2000, 'high')
    k['hat'] = [oneshot(x, s, 0.28) for s in hits(x, gap=0.3, within=10)[:6]]
    x = load('tm-206-528hz-rev-strings.mp3')
    k['pad'] = (filt(x, 3000, 'low'), f0(x, hits(x, gap=0.5, within=20)[0], 528))
    x = load('tm-140-396hz-windchimes1.mp3')
    k['chimes'] = filt(x, 1500, 'high')
    _KIT = k
    return k

def make_music(total, ex0, ex1, seed=30):
    rng = np.random.default_rng(seed)
    k = kit()
    n = int((total + 1) * SR)
    out = np.zeros((n, 2), np.float32)
    t = np.arange(n) / SR
    talk = np.clip(np.interp(t, [0, ex0 - 1, ex0 + 1, ex1 - 1, ex1 + 1, total + 2], [1, 1, 0, 0, 1, 1]), 0, 1).astype(np.float32)
    in_ex = lambda at: ex0 + 1 <= at <= ex1 - 1
    bars = int(total / BAR) + 2
    pad, pad_f = k['pad']
    for b in range(bars):
        t0 = b * BAR
        if t0 >= total + 1:
            break
        root, notes = CHORDS[b % 4]
        cyc = b // 4
        # pad: three voices from the Rev Strings sample, each from a different spot, slow swell, spread L/R
        for v, m in enumerate(notes):
            r = hz(m) / pad_f
            need = int((BAR + 1.6) * SR * r) + 1
            st = int(rng.uniform(1.0, len(pad) / SR - need / SR - 1.0) * SR)
            g = shift(pad[st:st + need], r)[:int((BAR + 1.6) * SR)]
            u = np.arange(len(g)) / SR
            env = np.minimum(1, u / 0.9) * np.clip((BAR + 1.6 - u) / 1.6, 0, 1)
            g = g / (np.sqrt(np.mean(g ** 2)) + 1e-9) * env
            add(out, g, t0, 0.030 if not in_ex(t0 + 1) else 0.034, pan=[0.25, 0.5, 0.75][v])
        # arp: kalimba 8ths, talk sections only (the talk curve below fades it around the exercise)
        arp = [notes[0] + 12, notes[1] + 12, notes[2] + 12, notes[1] + 12]
        for s8 in range(8):
            at = t0 + s8 * BEAT / 2
            if at >= total or in_ex(at):
                continue
            y, sf = k['arp'][rng.integers(len(k['arp']))]
            vel = 0.20 * (1.0 if s8 % 2 == 0 else 0.75) * rng.uniform(0.85, 1.0)
            add(out, shift(y, hz(arp[s8 % 4]) / sf), at, vel, pan=0.5 + 0.3 * np.sin(s8 * 1.7))
        # hats: hand-cymbal hits on the off-beats, talk sections only
        for s8 in range(1, 8, 2):
            at = t0 + s8 * BEAT / 2
            if at < total and not in_ex(at):
                add(out, k['hat'][rng.integers(len(k['hat']))], at, 0.05 * rng.uniform(0.7, 1.0), pan=0.62)
        # bells at true solfeggio pitch: 528 Hz celesta on the C bar, 396 Hz tubular on the G bar
        if not in_ex(t0) or cyc % 2 == 0:
            if b % 4 == 2:
                add(out, k['celesta'][0], t0, 0.13 if not in_ex(t0) else 0.09, pan=0.4)
            if b % 4 == 3:
                add(out, k['tubular'][0], t0, 0.11 if not in_ex(t0) else 0.08, pan=0.6)
        # sub on the chord root (an octave under the root), faded out for the exercise
        a, z = int(t0 * SR), min(n, int((t0 + BAR + 0.3) * SR))
        u = t[a:z] - t0
        env = np.minimum(1, u / 0.25) * np.clip((BAR + 0.3 - u) / 0.6, 0, 1)
        sub = np.sin(2 * np.pi * hz(root - 12) * u) * env * 0.16 * talk[a:z]
        out[a:z, 0] += sub; out[a:z, 1] += sub
    # the 111 Hz portal tone (A2), steady and quiet, slow breathing
    portal = np.sin(2 * np.pi * 111.0 * t) * (0.035 + 0.01 * np.sin(2 * np.pi * t / 13.3))
    out[:, 0] += portal; out[:, 1] += portal
    # exercise: 396 Hz windchimes as air, in and out with the exercise
    ch = k['chimes']
    exw = np.clip(np.interp(t, [ex0, ex0 + 4, ex1 - 4, ex1], [0, 1, 1, 0]), 0, 1)
    if ex1 > ex0 + 8:
        a = int(ex0 * SR); L = min(int((ex1 - ex0) * SR), n - a)
        xf = int(1.0 * SR); src = ch.copy()          # loop the chimes with a 1 s crossfade at each seam
        while len(src) < L:
            src = np.concatenate([src[:-xf], src[-xf:] * np.linspace(1, 0, xf) + ch[:xf] * np.linspace(0, 1, xf), ch[xf:]])
        src = src[:L]
        out[a:a + L, 0] += src * 0.18 * exw[a:a + L]
        out[a:a + L, 1] += np.roll(src, int(0.37 * SR)) * 0.18 * exw[a:a + L]
    # fade in/out, gentle level
    fade = np.clip(np.minimum(t / 1.5, (total - t) / 2.5), 0, 1)
    out *= fade[:, None]
    out = out[:int(total * SR)] * 1.25          # level matched to htm_music_20261206 (talk RMS about 0.2)
    pk = np.abs(out).max()
    if pk > 0.95:
        out *= 0.95 / pk
    return out.astype(np.float32)

if __name__ == '__main__':
    path, total, ex0, ex1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
    m = make_music(total, ex0, ex1)
    with wave.open(path, 'w') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(m, -1, 1) * 32767).astype(np.int16).tobytes())
    print('wrote', path, round(len(m) / SR, 1), 's')
