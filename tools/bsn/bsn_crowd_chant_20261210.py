#!/usr/bin/env python3
"""Studio-audience chant "It's BRAIN! SLUG! NEWS!" for the Brain Slug News intro (2026-12-10).

Layers ~20 Kokoro voices (local TTS) word by word, onsets aligned to a beat grid with small human offsets,
slight pitch and level differences, stereo spread, a room, and a cheer swell on the last word.
  python3 tools/bsn/bsn_crowd_chant_20261210.py out.wav [--kokoro-dir ~/.bsn]
Writes the chant (48 kHz stereo) plus out-onsets.json (word onset times in seconds) for syncing the visuals.
"""
import argparse, json, os
import numpy as np, soundfile as sf

SR = 48000
WORDS = [("It's!", 0.00), ("Brain!", 0.42), ("Slug!", 1.08), ("News!", 1.74)]   # onsets (s) from chant start
VOICES = ['am_adam', 'am_echo', 'am_eric', 'am_fenrir', 'am_liam', 'am_michael', 'am_onyx', 'am_puck',
          'bm_daniel', 'bm_fable', 'bm_george', 'bm_lewis', 'af_alloy', 'af_bella', 'af_jessica', 'af_kore',
          'af_nicole', 'af_sarah', 'bf_emma', 'bf_lily']


def resample(x, factor):  # factor > 1 = higher pitch and shorter
    n = int(len(x) / factor); return np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x).astype(np.float32)


def trim_lead(x, thr=0.02):
    idx = np.argmax(np.abs(x) > thr * np.abs(x).max()); return x[max(0, idx - int(0.005 * SR)):]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('out'); ap.add_argument('--kokoro-dir', default=os.path.expanduser('~/.bsn'))
    a = ap.parse_args()
    from kokoro_onnx import Kokoro
    k = Kokoro(os.path.join(a.kokoro_dir, 'kokoro-v1.0.onnx'), os.path.join(a.kokoro_dir, 'voices-v1.0.bin'))
    rng = np.random.default_rng(12)
    total = int((WORDS[-1][1] + 1.6) * SR); L = np.zeros(total); R = np.zeros(total)
    for v in VOICES:
        lang = 'en-gb' if v.startswith('b') else 'en-us'
        pan = rng.uniform(-0.85, 0.85); gain = rng.uniform(0.6, 1.0)
        pitch = rng.uniform(0.95, 1.07); lag = rng.uniform(0.0, 0.05)        # everyone slightly late, never early
        for word, on in WORDS:
            y, sr = k.create(word, voice=v, speed=1.25, lang=lang)
            y = np.interp(np.linspace(0, len(y) - 1, int(len(y) * SR / sr)), np.arange(len(y)), y).astype(np.float32)
            y = trim_lead(resample(y, pitch))
            y = np.tanh(2.2 * y / (np.abs(y).max() + 1e-9)) * 0.8                 # shouted: drive into soft clip
            i = max(0, int((on + 0.015 + lag + rng.uniform(-0.012, 0.012)) * SR)); j = min(total, i + len(y))
            g = gain * (1.15 if word != "It's!" else 0.85)
            L[i:j] += y[:j - i] * g * np.sqrt(0.5 * (1 - pan)); R[i:j] += y[:j - i] * g * np.sqrt(0.5 * (1 + pan))
    # cheer swell under the last word: band-passed noise with a fast attack and slow decay
    t0 = int((WORDS[-1][1] + 0.1) * SR); n = total - t0
    nz = rng.standard_normal((n, 2)); nz = np.cumsum(nz, axis=0); nz -= np.convolve(nz[:, 0], np.ones(200) / 200, 'same')[:, None]
    nz = np.diff(nz, axis=0, prepend=nz[:1]) ; e = np.minimum(1, np.arange(n) / (0.08 * SR)) * np.exp(-np.arange(n) / (0.7 * SR))
    L[t0:] += nz[:, 0] * e * 0.35; R[t0:] += nz[:, 1] * e * 0.35
    # room: early reflections + short tail
    for d, g in ((0.017, 0.35), (0.029, 0.28), (0.043, 0.22), (0.061, 0.16), (0.089, 0.1)):
        s = int(d * SR); L[s:] += R[:-s] * g; R[s:] += L[:-s] * g
    st = np.stack([L, R], 1); st = st / (np.abs(st).max() + 1e-9) * 0.9
    sf.write(a.out, st.astype(np.float32), SR)
    json.dump({'words': [w for w, _ in WORDS], 'onsets': [o + 0.02 for _, o in WORDS], 'length': total / SR}, open(a.out[:-4] + '-onsets.json', 'w'))
    print('wrote', a.out, round(total / SR, 2), 's')


if __name__ == '__main__':
    main()
