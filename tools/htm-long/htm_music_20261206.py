"""Hack The Matrix long video: original background music, synthesized (no samples, no licensing issues).

Dark ambient synthwave in A minor at 72 BPM, built around the 111 Hz portal tone.
- Talk sections: warm pad + sub bass + soft pluck arpeggio + light hats.
- Exercise section: pad + drone + slow swell only (no beat), so the room stays quiet to focus.
make_music(total_s, ex_start_s, ex_end_s) -> float32 stereo array at 44.1 kHz.
Run directly to write a preview: python3 htm_music_20261206.py out.wav total ex_start ex_end
"""
import sys, wave
import numpy as np
from scipy.signal import butter, sosfilt

SR = 44100
BPM = 72.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT
# A minor: Am - F - C - G (one chord per bar), root notes in Hz
CHORDS = [(110.00, [220.00, 261.63, 329.63]),   # Am
          (87.31,  [174.61, 220.00, 261.63]),   # F
          (130.81, [196.00, 261.63, 329.63]),   # C
          (98.00,  [196.00, 246.94, 293.66])]   # G

def lp(x, f):
    return sosfilt(butter(2, f, 'low', fs=SR, output='sos'), x)

def saw(f, t, det=0.0):
    ph = (f * (1 + det)) * t
    return 2 * (ph - np.floor(ph + 0.5))

def make_music(total, ex0, ex1, seed=6):
    rng = np.random.default_rng(seed)
    n = int(total * SR) + SR
    t = np.arange(n) / SR
    L = np.zeros(n, np.float32); R = np.zeros(n, np.float32)
    bars = int(total / BAR) + 2
    # 1 in talk sections, 0 in the exercise, with 2 s ramps
    talk = np.interp(t, [0, ex0 - 1, ex0 + 1, ex1 - 1, ex1 + 1, total + 2], [1, 1, 0, 0, 1, 1]).astype(np.float32)
    talk = np.clip(talk, 0, 1)

    for b in range(bars):
        root, notes = CHORDS[b % 4]
        a, z = int(b * BAR * SR), min(n, int((b + 1) * BAR * SR + 1.5 * SR))
        if a >= n: break
        tt = t[a:z] - b * BAR
        env = np.minimum(1, tt / 1.2) * np.clip((BAR + 1.5 - tt) / 1.5, 0, 1)
        pad = sum(saw(f, tt, d) for f in notes for d in (-0.004, 0.004)) / 6
        padL = lp(pad, 900) * env * 0.16
        padR = lp(sum(saw(f, tt, d) for f in notes for d in (-0.006, 0.003)) / 6, 900) * env * 0.16
        L[a:z] += padL; R[a:z] += padR
        sub = np.sin(2 * np.pi * root / 2 * tt) * env * 0.22 * talk[a:z]
        L[a:z] += sub; R[a:z] += sub
        # pluck arpeggio, 8th notes, talk sections only
        arp = [notes[0] * 2, notes[1] * 2, notes[2] * 2, notes[1] * 2]
        for s in range(8):
            st = a + int(s * BEAT / 2 * SR)
            if st >= n: break
            m = min(n, st + int(1.2 * SR)); u = t[st:m] - t[st]
            f = arp[s % 4]
            pl = (np.sin(2 * np.pi * f * u) + 0.3 * np.sin(4 * np.pi * f * u)) * np.exp(-u * 5) * 0.07
            pan = 0.5 + 0.35 * np.sin(s)
            L[st:m] += pl * (1 - pan) * talk[st:m] * 2; R[st:m] += pl * pan * talk[st:m] * 2
        # soft hats on the off-beats, kick-ish thump on 1 and 3 (talk only)
        for s in range(4):
            st = a + int((s + 0.5) * BEAT * SR)
            if st < n:
                m = min(n, st + int(0.06 * SR)); u = t[st:m] - t[st]
                hat = rng.standard_normal(m - st) * np.exp(-u * 90) * 0.035
                hat = hat - lp(hat, 6000)
                L[st:m] += hat * talk[st:m]; R[st:m] += hat * talk[st:m]
            if s in (0, 2):
                st = a + int(s * BEAT * SR)
                if st < n:
                    m = min(n, st + int(0.35 * SR)); u = t[st:m] - t[st]
                    kick = np.sin(2 * np.pi * (48 + 60 * np.exp(-u * 30)) * u) * np.exp(-u * 9) * 0.18
                    L[st:m] += kick * talk[st:m]; R[st:m] += kick * talk[st:m]

    # portal drone (111 + 222 Hz), a little louder in the exercise, slow breathing swell (8 s, matches the on-screen ring)
    ex = 1 - talk
    breath = 0.6 + 0.4 * np.sin(2 * np.pi * t / 8 - np.pi / 2)
    drone = (np.sin(2 * np.pi * 111 * t) * 0.6 + np.sin(2 * np.pi * 222 * t + 0.4) * 0.3) * (0.03 + 0.05 * ex * breath)
    L += drone; R += drone
    # sparkle: high shimmer notes every bar in the exercise
    for b in range(bars):
        st = int((b * BAR + BEAT) * SR)
        if st >= n: break
        m = min(n, st + int(3 * SR)); u = t[st:m] - t[st]
        f = [880.0, 1046.5, 1318.5, 1174.7][b % 4]
        sh = np.sin(2 * np.pi * f * u) * np.exp(-u * 1.2) * 0.025 * ex[st:m]
        L[st:m] += sh * 0.6; R[st:m] += sh
    # simple stereo delay for space
    dly = int(BEAT * 0.75 * SR)
    L[dly:] += R[:-dly] * 0.25; R[dly:] += L[:-dly] * 0.25
    fade = np.clip(np.minimum(t / 3, (total - t) / 4), 0, 1)
    out = np.stack([L * fade, R * fade], 1)[: int(total * SR)]
    return (out / max(1e-6, np.abs(out).max()) * 0.8).astype(np.float32)

def write_wav(path, st):
    with wave.open(path, 'w') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(st, -1, 1) * 32767).astype(np.int16).tobytes())

if __name__ == '__main__':
    out, total, e0, e1 = sys.argv[1], *map(float, sys.argv[2:5])
    write_wav(out, make_music(total, e0, e1))
