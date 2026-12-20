#!/usr/bin/env python3
"""How clearly does each drum stand out in the finished mix?   2026-12-20

Usage: python3 perc_standout_20261220.py MIX.wav HITS.json [S2 S3 S4]
For every logged hit, compares the level right after the hit with the level just before it,
inside the frequency band where that drum lives. Prints the median and the weakest hit per drum and section.
"""
import sys, json, wave
import numpy as np
from scipy.signal import butter, sosfilt

BANDS = {'kick': (40, 160), 'drums': (50, 250), 'toms': (60, 300), 'snare': (800, 4500), 'claps': (800, 3500), 'rim': (1300, 2200),
         'sticks': (1200, 2600), 'hat': (6000, 10000), 'tambourine': (5000, 10000), 'impact': (30, 120), 'timpani': (60, 260), 'crash': (3000, 10000), 'bass drum': (30, 120), 'gong': (150, 1200)}
w = wave.open(sys.argv[1]); sr = w.getframerate()
x = np.frombuffer(w.readframes(w.getnframes()), dtype='<i2').astype(float).reshape(-1, 2).mean(axis=1) / 32768
hits = json.load(open(sys.argv[2]))
S = [float(a) for a in sys.argv[3:6]] or [14.118, 45.176, 90.353]
hop = 96                                                         # 2 ms
print('%-11s %-9s %5s %8s %8s' % ('drum', 'section', 'hits', 'median', 'weakest'))
for stem in sorted({h[0] for h in hits}):
    lo, hi = BANDS[stem]
    y = sosfilt(butter(4, [lo, hi], btype='band', fs=sr, output='sos'), x)
    e = np.sqrt(np.convolve(y ** 2, np.ones(hop) / hop, mode='same'))[::hop]; fr = sr / hop
    pre = 0.12 if stem in ('hat', 'sticks', 'tambourine', 'rim') else 0.25
    for name, a, b in (('15-45 s', S[0], S[1]), ('45-90 s', S[1], S[2]), ('90 s on', S[2], 1e9)):
        vals = []
        for _, t, _v in hits:
            if _ != stem or not (a - 0.01 <= t < b - 0.01):
                continue
            i = int(t * fr)
            pk = e[i:i + int(0.07 * fr)].max(); base = np.median(e[max(0, i - int(pre * fr)):max(1, i - int(0.015 * fr))])
            vals.append(20 * np.log10(pk / (base + 1e-9)))
        if vals:
            print('%-11s %-9s %5d %+7.1f dB %+6.1f dB' % (stem, name, len(vals), np.median(vals), min(vals)))
