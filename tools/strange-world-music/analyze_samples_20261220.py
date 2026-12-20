#!/usr/bin/env python3
"""Look at the downloaded CC0 drum recordings: levels per microphone and loudness layer, timpani pitches, cymbal-roll peak times."""
import sys, subprocess, glob, os
import numpy as np
KIT, VSCO = sys.argv[1], sys.argv[2]
def load(path, sr=48000):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype='<f4').reshape(-1, 2).astype(float)
def pk(x): return 20 * np.log10(np.max(np.abs(x)) + 1e-12)
def onset(x, sr=48000):
    m = np.abs(x).max(axis=1); return np.argmax(m > 0.03 * m.max()) / sr
print('== kit: peak dBFS by mic   (kickmic  snaremic  oh  room)  and onset in the close mic')
for piece, names in [('kick', ['kick_snon_vl3_rr1', 'kick_snon_vl4_rr1']), ('snare', ['snare_rimshot_vl1', 'snare_rimshot_vl6', 'snare_rimshot_vl12', 'snare_center_vl10', 'snare_center_vl20', 'snare_center_vl36']),
                     ('hh', ['hh_closed_vl2_rr1', 'hh_closed_vl4_rr1', 'hh_open_vl4_rr1', 'hh_half_vl3_rr1']), ('htom', ['htom_center_vl10', 'htom_center_vl16']), ('ltom', ['ltom_center_vl10', 'ltom_center_vl16']),
                     ('crash', ['crash_crash_vl2_rr1', 'crash_crash_vl3_rr1'])]:
    for nm in names:
        xs = {m: load('%s/Samples/%s/%s/%s_%s.flac' % (KIT, m, piece, m, nm)) for m in ('kickmic', 'snaremic', 'oh', 'room')}
        close = xs['kickmic'] if piece == 'kick' else (xs['snaremic'] if piece == 'snare' else xs['oh'])
        print('  %-22s %6.1f %6.1f %6.1f %6.1f   onset %.4f s  len %.2f s  room onset %.4f' % (nm, pk(xs['kickmic']), pk(xs['snaremic']), pk(xs['oh']), pk(xs['room']), onset(close), len(close) / 48000, onset(xs['room'])))
print('== timpani: pitch of each drum')
for f in sorted(glob.glob(VSCO + '/Percussion/Timpani/Timpani*_Hit_v*_rr1_Sum.wav')):
    x = load(f).mean(axis=1); o = int(onset(x[:, None].repeat(2, 1)) * 48000); seg = x[o + 4800:o + 4800 + 96000] * np.hanning(96000)
    sp = np.abs(np.fft.rfft(seg, 1 << 19)); fr = np.fft.rfftfreq(1 << 19, 1 / 48000); band = (fr > 55) & (fr < 300)
    f0 = fr[band][np.argmax(sp[band])]; note = 69 + 12 * np.log2(f0 / 440)
    names = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']; n_ = int(round(note))
    print('  %-28s strongest partial %6.1f Hz = %s%d %+.0f cents   peak %.1f dBFS  onset %.3f s' % (os.path.basename(f), f0, names[n_ % 12], n_ // 12 - 1, 100 * (note - n_), pk(x), o / 48000))
print('== rolls and swells: where the loudest moment is')
for f in sorted(glob.glob(VSCO + '/Percussion/Timpani/Rolls/*.wav')) + sorted(glob.glob(VSCO + '/VSCO 1 Percussion/varMetal/Cymbals/susp/*.wav')) + sorted(glob.glob(VSCO + '/VSCO 1 Percussion/varMetal/Gong/*.wav')) + sorted(glob.glob(VSCO + '/VSCO 1 Percussion/drums/bass/*.wav')):
    x = load(f).mean(axis=1); hop = 4800; e = np.array([np.sqrt(np.mean(x[i:i + hop] ** 2)) for i in range(0, len(x) - hop, hop)])
    lv = 20 * np.log10(e + 1e-9); above = np.where(lv > lv.max() - 20)[0]
    print('  %-38s len %5.1f s  peak %.1f dBFS  loudest at %5.1f s  within 20 dB of it: %.1f-%.1f s  onset %.3f' % (os.path.basename(f)[:38], len(x) / 48000, pk(x), np.argmax(e) * 0.1, above[0] * 0.1, above[-1] * 0.1, onset(x[:, None].repeat(2, 1))))
