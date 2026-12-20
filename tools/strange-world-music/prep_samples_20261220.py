#!/usr/bin/env python3
"""Build the small drum sample pack used by A Strange World score cue 04.   2026-12-20

Source recordings (both CC0 1.0, public domain dedication):
  - Virtuosity Drums (github.com/sfzinstruments/virtuosity_drums): a real drum kit, six microphone positions.
  - VSCO 2 Community Edition (github.com/sgossner/VSCO-2-CE): orchestral timpani, bass drum, gong, suspended cymbal.

Usage: python3 prep_samples_20261220.py KIT_DIR VSCO_DIR OUT_DIR
Each kit hit becomes two stereo files that start together: NAME_close.flac (close microphones + overheads)
and NAME_room.flac (the room microphones, which the score gates and compresses for the 1980s sound).
Timpani are tuned by resampling to A2 and E2. manifest.json lists every file, its source and what was done to it.
"""
import sys, os, json, subprocess
from fractions import Fraction
import numpy as np
from scipy.signal import resample_poly

KIT, VSCO, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
SR = 48000
os.makedirs(OUT, exist_ok=True)
MAN = {'license': 'CC0 1.0 Universal (public domain dedication) for every file in this folder',
       'sources': {'kit': 'https://github.com/sfzinstruments/virtuosity_drums', 'orchestra': 'https://github.com/sgossner/VSCO-2-CE'}, 'files': {}}


def load(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype='<f4').reshape(-1, 2).astype(float)


def save(name, x, **info):
    pcm = (np.clip(x, -1, 1) * 32767).astype('<i2').tobytes()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'flac', '-compression_level', '8', os.path.join(OUT, name + '.flac')], input=pcm, check=True)
    MAN['files'][name + '.flac'] = dict(info, seconds=round(len(x) / SR, 3), peak_dbfs=round(float(20 * np.log10(np.max(np.abs(x)) + 1e-12)), 1))


def onset(x):
    m = np.abs(x).max(axis=1)
    return int(np.argmax(m > 0.03 * m.max()))


def cut(x, start, seconds, fade=0.04):
    y = x[start:start + int(seconds * SR)].copy()
    n = min(len(y), int(fade * SR))
    y[-n:] *= np.linspace(1, 0, n)[:, None] ** 2
    return y


# ------------------------------------------------------------------ the drum kit
#        piece    recipe for the close stem: {microphone: gain}          seconds
PIECES = {'kick': ({'kickmic': 1.0, 'oh': 0.5}, 0.9), 'snare': ({'snaremic': 1.0, 'oh': 0.6}, 1.3), 'hh': ({'oh': 1.0}, 0.5),
          'htom': ({'oh': 1.0, 'snaremic': 1.0, 'kickmic': 0.6}, 2.0), 'ltom': ({'oh': 1.0, 'kickmic': 1.0, 'snaremic': 0.6}, 3.0), 'crash': ({'oh': 1.0}, 6.0)}
HITS = {'kick': ['kick_snon_vl%d_rr%d' % (v, r) for v in (3, 4) for r in (1, 2, 3, 4)],
        'snare': ['snare_rimshot_vl%d' % v for v in (7, 8, 9, 10, 11, 12)] + ['snare_center_vl%d' % v for v in (12, 16, 20, 24, 28, 32, 36)],
        'hh': ['hh_closed_vl%d_rr%d' % (v, r) for v in (2, 3, 4) for r in (1, 2, 3, 4)] + ['hh_open_vl3_rr%d' % r for r in (1, 2, 3)] + ['hh_open_vl4_rr1']
              + ['hh_half_vl3_rr%d' % r for r in (1, 2, 3, 4)] + ['hh_half_vl4_rr1', 'hh_half_vl4_rr2'],
        'htom': ['htom_center_vl%d' % v for v in (11, 13, 15, 16)], 'ltom': ['ltom_center_vl%d' % v for v in (11, 13, 15, 16)],
        'crash': ['crash_crash_vl3_rr%d' % r for r in (1, 2, 3, 4)] + ['crash_crash_vl2_rr1', 'crash_crash_vl2_rr2']}
for piece, names in HITS.items():
    recipe, secs = PIECES[piece]
    loaded = {}
    for nm in names:
        mics = {m: load('%s/Samples/%s/%s/%s_%s.flac' % (KIT, m, piece, m, nm)) for m in set(recipe) | {'room'}}
        n = min(len(v) for v in mics.values())
        close = sum(g * mics[m][:n] for m, g in recipe.items())
        loaded[nm] = (close, mics['room'][:n])
    ref = max(max(np.max(np.abs(c)), np.max(np.abs(r))) for c, r in loaded.values())   # one gain per piece: layers keep their real difference, nothing clips
    g = 0.9 / ref
    for nm, (close, room) in loaded.items():
        s = max(0, onset(close) - int(0.001 * SR))
        ln = 2.5 if 'hh_open' in nm else (1.2 if 'hh_half' in nm else secs)
        save(nm + '_close', cut(close, s, ln) * g, source='Virtuosity Drums: %s' % nm, mics=recipe, gain=round(g, 3))
        save(nm + '_room', cut(room, s, ln) * g, source='Virtuosity Drums: room mics, %s' % nm, gain=round(g, 3))
    print('%-6s %2d hits, gain %.2f' % (piece, len(names), g))


# ------------------------------------------------------------------ orchestral percussion
def tuned(x, f_from, f_to):
    fr = Fraction(f_from / f_to).limit_denominator(400)               # play it slower to go lower
    return np.stack([resample_poly(x[:, c], fr.numerator, fr.denominator) for c in (0, 1)], axis=1)


T = VSCO + '/Percussion/Timpani/'
for out, src, f_from, f_to, secs in [('timp_A2_loud_1', 'Timpani2_Hit_v4_rr1_Sum.wav', 122.1, 110.0, 6.0), ('timp_A2_loud_2', 'Timpani2_Hit_v4_rr2_Sum.wav', 122.1, 110.0, 6.0),
                                     ('timp_A2_soft_1', 'Timpani2_Hit_v3_rr1_Sum.wav', 122.0, 110.0, 5.0), ('timp_A2_soft_2', 'Timpani2_Hit_v3_rr2_Sum.wav', 122.0, 110.0, 5.0),
                                     ('timp_E2_1', 'Timpani1_Hit_v3_rr1_Sum.wav', 89.6, 82.41, 5.0), ('timp_E2_2', 'Timpani1_Hit_v3_rr2_Sum.wav', 89.6, 82.41, 5.0)]:
    x = tuned(load(T + src), f_from, f_to); x = cut(x, max(0, onset(x) - 48), secs, 0.5)
    g = (0.9 if 'loud' in out else (0.55 if 'soft' in out else 0.7)) / np.max(np.abs(x))
    save(out, x * g, source='VSCO 2 CE: Percussion/Timpani/%s' % src, tuned='%.1f Hz -> %.2f Hz by resampling' % (f_from, f_to), gain=round(float(g), 2))
P = VSCO + '/VSCO 1 Percussion/'
for out, src, secs, fade in [('bassdrum_ff', 'drums/bass/bdrum_ff_1.wav', 4.0, 0.6), ('bassdrum_fff', 'drums/bass/bdrum_fff_1.wav', 4.5, 0.6),
                             ('gong_ff', 'varMetal/Gong/gong_hit_ff.wav', 20.0, 6.0), ('gong_mf', 'varMetal/Gong/gong_hit_mf.wav', 12.0, 4.0)]:
    x = load(P + src); x = cut(x, max(0, onset(x) - 48), secs, fade)
    g = 0.9 / np.max(np.abs(x))
    save(out, x * g, source='VSCO 2 CE: VSCO 1 Percussion/%s' % src, gain=round(float(g), 2))
x = load(P + 'varMetal/Cymbals/susp/susp_hit_softmall_roll2_cresc.wav')
e = np.array([np.sqrt(np.mean(x[i:i + 2400] ** 2)) for i in range(0, len(x) - 2400, 2400)]); pk = int(np.argmax(e)) * 2400 + 1200
a = max(0, pk - int(3.3 * SR)); y = x[a:pk + int(1.8 * SR)].copy()
y[:int(0.3 * SR)] *= np.linspace(0, 1, int(0.3 * SR))[:, None]; n = int(1.5 * SR); y[-n:] *= np.linspace(1, 0, n)[:, None] ** 2
save('cymbal_swell', y * 0.9 / np.max(np.abs(y)), source='VSCO 2 CE: VSCO 1 Percussion/varMetal/Cymbals/susp/susp_hit_softmall_roll2_cresc.wav', loudest_at_seconds=round((pk - a) / SR, 3))
json.dump(MAN, open(os.path.join(OUT, 'manifest.json'), 'w'), indent=1)
print(len(MAN['files']), 'files written to', OUT)
