"""Mall World bed (2026-12-19): 963 Hz solfeggio + a real binaural beat + a slow melodic pad, 210 s, seamless loop.
Usage: python3 mall_world_bed_20261219.py <out.wav> [seconds, even, default 210]
  (Dec 20: length is an argument so the bed matches the picture loop, e.g. 310 s for the all-video cut.)
- Seamless: every layer is placed on a circle (tails wrap to the start) and every steady tone completes whole cycles
  in 210 s, so the loop repeats for 8 hours with no fade and no click at the seam (Vic, Dec 9).
- Binaural: carrier 160.5 Hz left / 164.5 Hz right (963/6 and +4 Hz) = a 4 Hz theta beat. Real L/R difference.
- Solfeggio: a steady 963 Hz sine plus Tera Mangala 963 Hz bells (labelled tone, no pitch-shift).
- Melody: a soft just-intonation pad on 963/4 = 240.75 Hz (Imaj7, vi7, IVmaj7, V), with sparse music-box notes
  from the chord tones, dim and slow for sleep ("empty mall after hours").
"""
import os, subprocess, sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import fftconvolve

SR = 48000
T = int(sys.argv[2]) if len(sys.argv) > 2 else 210
assert T % 2 == 0, "160.5 Hz and 164.5 Hz need an even loop length for whole cycles"
N = SR * T
t = np.arange(N) / SR
LIB = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'sound-library', 'tera-mangala')
rng = np.random.default_rng(963)
out = np.zeros((N, 2))
db = lambda g: 10 ** (g / 20)


def add_circ(x, start):
    """Add stereo x starting at `start` seconds, wrapping around the loop."""
    s = int(start * SR) % N
    n = len(x)
    while n > 0:
        m = min(n, N - s)
        out[s:s + m] += x[:m]
        x = x[m:]; n -= m; s = 0


def pan(x, p):  # p 0 = left, 1 = right, equal power
    return np.stack([x * np.cos(p * np.pi / 2), x * np.sin(p * np.pi / 2)], 1)


def load(name):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(LIB, name), '-ac', '1', '-ar', str(SR),
                          '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).astype(np.float64)
    return x / (np.sqrt((x ** 2).mean()) + 1e-9)


# 1. binaural carrier (whole cycles in 210 s: 160.5*210 and 164.5*210 are integers)
out[:, 0] += np.sin(2 * np.pi * 160.5 * t) * db(-27)
out[:, 1] += np.sin(2 * np.pi * 164.5 * t) * db(-27)

# 2. steady 963 Hz (963*210 cycles)
tone = np.sin(2 * np.pi * 963 * t) * db(-33)
out += np.stack([tone, tone], 1)

# 3. pad: just-intonation chords on r = 240.75 Hz, 8 chords x 26.25 s, 9 s crossfades
r = 963 / 4
CH = [(1, 5/4, 3/2, 15/8), (5/6, 1, 5/4, 3/2), (2/3, 5/6, 1, 5/4), (3/4, 15/16, 9/8, 3/2)] * 2
dur, xf = T / len(CH), 9.0
for i, chord in enumerate(CH):
    L = int((dur + xf) * SR); tt = np.arange(L) / SR
    env = np.minimum(1, np.minimum(tt / xf, (dur + xf - tt) / xf)) ** 1.5
    lfo = 1 + 0.25 * np.sin(2 * np.pi * tt / 11 + i)
    left = np.zeros(L); right = np.zeros(L)
    for f in chord:
        for k, det in enumerate((-0.0018, 0.0, 0.0018)):
            ph = rng.uniform(0, 2 * np.pi)
            v = np.sin(2 * np.pi * f * r * (1 + det) * tt + ph) + 0.18 * np.sin(4 * np.pi * f * r * (1 + det) * tt + ph)
            (left if k != 2 else right)[:] += v * (1.0 if k == 1 else 0.6)
            if k == 1:
                right += v
    add_circ(np.stack([left, right], 1) * (env * lfo)[:, None] * db(-36), i * dur - xf / 2)

# 4. music-box notes: chord tones two octaves up, sparse and soft
for i, chord in enumerate(CH):
    nper = max(5, round(5 * T / 210))
    for j in range(nper):
        f = chord[rng.integers(len(chord))] * r * 4
        st = i * dur + j * dur / nper + rng.uniform(0, 2.5)
        L = int(4.5 * SR); tt = np.arange(L) / SR
        v = (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2 * f * tt) * np.exp(-tt * 3)) * np.exp(-tt * 1.1)
        v *= np.minimum(1, tt / 0.01)
        add_circ(pan(v, rng.uniform(0.2, 0.8)) * db(-37), st)

# 5. 963 Hz bells (Tera Mangala, labelled tone, no pitch-shift), sparse accents
bells = ['tm-344-963hz-night-bell.mp3', 'tm-338-963hz-ice-bell.mp3', 'tm-353-963hz-sine-bell.mp3',
         'tm-335-963hz-glass7-bell.mp3', 'tm-343-963hz-mystery-bell.mp3']
B = [load(b) for b in bells]
for k, st in enumerate(x0 * T / 210 for x0 in (4, 31, 57, 84, 109, 136, 162, 188)):
    x = B[k % len(B)][:int(14 * SR)]
    n = len(x); fo = min(n // 2, int(6 * SR)); env = np.ones(n); env[-fo:] = np.linspace(1, 0, fo)
    add_circ(pan(x * env, [0.3, 0.7, 0.45, 0.6, 0.35, 0.65, 0.5, 0.4][k]) * db(-38), st)

# 6. reverb on everything except the binaural carrier and the steady tone (circular convolution)
dry = out.copy()
carrier = np.stack([np.sin(2 * np.pi * 160.5 * t) * db(-27), np.sin(2 * np.pi * 164.5 * t) * db(-27)], 1) \
    + np.stack([tone, tone], 1)
mus = dry - carrier
irl = int(4.5 * SR); ti = np.arange(irl) / SR
wet = np.zeros_like(mus)
for c in range(2):
    ir = rng.standard_normal(irl) * np.exp(-ti * 1.6); ir /= np.sqrt((ir ** 2).sum())
    y = fftconvolve(mus[:, c], ir)
    y[:N] += np.pad(y[N:], (0, max(0, 2 * N - len(y))))[:N] if len(y) > N else 0
    wet[:, c] = y[:N]
out = carrier + mus * 0.55 + wet * 0.65
out /= np.abs(out).max() * 1.12
wavfile.write(sys.argv[1], SR, (out * 32767).astype(np.int16))
print('wrote', sys.argv[1])
