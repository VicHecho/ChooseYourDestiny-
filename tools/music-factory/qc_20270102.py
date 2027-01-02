#!/usr/bin/env python3
"""Checks finished WAVs: loudness, true peak, DC, clipping, silence gaps, tonic tuning, brightness, and the loop seam.
   python3 qc_20270102.py <file.wav> [...]   (tuning is read from the "-NNNhz-" in the file name)"""
import sys, re, os, wave, numpy as np
from music_factory_20270102 import ebur, SR, hp
def rd(p):
    w = wave.open(p); assert (w.getframerate(), w.getnchannels(), w.getsampwidth()) == (44100, 2, 2), 'format'
    return np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).T / 32768
if __name__ != '__main__': sys.argv = sys.argv[:1]
bad = 0
for p in sys.argv[1:]:
    x = rd(p); n = os.path.basename(p); m = x.mean(0); L, P = ebur(x); hz = float(re.search(r'-([\d.]+)hz', n).group(1)); f = []
    S = np.abs(np.fft.rfft(m * np.hanning(len(m)), 1 << 23 if len(m) < 1 << 23 else None)); fr = np.fft.rfftfreq(1 << 23 if len(m) < 1 << 23 else len(m), 1 / SR)
    best = None
    for o in range(-4, 2):                                  # strongest octave of the tonic, in cents from where it should be
        t = hz * 2.0 ** o; k = (fr > t * .985) & (fr < t * 1.015); c = (S[k] ** 2); cen = np.sum(fr[k] * c) / c.sum()
        if best is None or c.max() > best[0]: best = (c.max(), o, 1200 * np.log2(cen / t))
    E = S ** 2; tot = E.sum(); band = lambda a, b: 100 * E[(fr >= a) & (fr < b)].sum() / tot
    k = int(.25 * SR); r = np.sqrt(np.mean(m[:len(m) // k * k].reshape(-1, k) ** 2, 1)); gaps = int((r[2:-8] < 10 ** (-55 / 20)).sum())
    corr = np.corrcoef(x[0], x[1])[0, 1]
    if 'stem' not in n and not -16.05 <= L <= -13.95: f.append('LOUDNESS')
    if P > -1.0: f.append('PEAK')
    if (np.abs(x) > .9999).sum(): f.append('CLIP')
    if abs(x.mean()) > 1e-3: f.append('DC')
    if gaps and 'stem' not in n: f.append('GAP')
    if abs(best[2]) > 6 and 'stem' not in n: f.append('TUNING')
    if corr < -.1: f.append('MONO')
    seam = ''
    if '-loop-' in n:
        d = np.abs(np.diff(np.concatenate([m[-2000:], m[:2000]]))); seam = ' seam jump %.4f vs typical max %.4f' % (d[1999], np.percentile(d, 99.9))
        if d[1999] > 1.5 * np.percentile(d, 99.9): f.append('SEAM')
    bad += bool(f)
    print('%-52s %6.2fs %6.1f LUFS %5.1f dBTP tonic %+5.1fc(oct %+d) low<120 %4.1f%% mid %4.1f%% high>2k %4.1f%% L/R %.2f%s %s' % (n[:52], x.shape[1] / SR, L, P, best[2], best[1], band(20, 120), band(120, 2000), band(2000, 20000), corr, seam, ' '.join(f) or 'ok'))
print('files with a problem:', bad)
