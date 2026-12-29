# Daily Numerology · scene voices with Kokoro (af_heart), 2026-12-29.
# Writes <out_dir>/v-<scene>.wav for each scene in a short-script JSON and <out_dir>/durs.json ({scene: seconds}).
# Pronunciation fixes: Kokoro reads "project them" as the noun (PRO-ject); we always mean the verb (pro-JECT).
# Usage: python3 dn_voice_20261229.py <short-script.json> <out_dir> [--only exercise,code1] [--speed 1.1] [--max exercise=9.7]
import sys, os, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
SCRIPT, OUT = sys.argv[1:3]
arg = lambda f, d=None: sys.argv[sys.argv.index(f) + 1] if f in sys.argv else d
ONLY = arg('--only'); ONLY = ONLY.split(',') if ONLY else None
SPEED = float(arg('--speed', '1.1'))
MAXS = dict(x.split('=') for x in arg('--max', '').split(',') if x)  # scene=max seconds; speeds up a little to fit
MODELS = os.environ.get('KOKORO_DIR', '/home/claude/kokoro-models')
FIX = {  # espeak phonemes -> what we mean
    'pɹˈɑːdʒɛkt ðˌɛm': 'pɹədʒˈɛkt ðˌɛm', 'pɹˈɑːdʒɛkt ɪt': 'pɹədʒˈɛkt ɪt', 'pɹˈɑːdʒɛkt ðɛm': 'pɹədʒˈɛkt ðɛm',
}
k = Kokoro(MODELS + '/kokoro-v1.0.onnx', MODELS + '/voices-v1.0.bin')
os.makedirs(OUT, exist_ok=True)
dp = os.path.join(OUT, 'durs.json'); durs = json.load(open(dp)) if os.path.exists(dp) else {}
for s in json.load(open(SCRIPT))['scenes']:
    if ONLY and s['id'] not in ONLY: continue
    if not s['voice']: durs[s['id']] = 0.0; continue
    ph = k.tokenizer.phonemize(s['voice'], 'en-us')
    for a, b in FIX.items(): ph = ph.replace(a, b)
    sp = SPEED
    while True:
        a, sr = k.create(ph, voice='af_heart', speed=sp, lang='en-us', is_phonemes=True)
        nz = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, nz[0] - 800): nz[-1] + 1600]
        if s['id'] not in MAXS or len(a) / sr <= float(MAXS[s['id']]) or sp >= SPEED + 0.12: break
        sp = round(sp + 0.02, 2)
    sf.write(os.path.join(OUT, 'v-%s.wav' % s['id']), a, sr)
    print(s['id'], round(len(a) / sr, 2), 'speed', sp, '|', ph)
    if s['id'] not in MAXS: durs[s['id']] = round(len(a) / sr, 2)
json.dump(durs, open(dp, 'w'))
