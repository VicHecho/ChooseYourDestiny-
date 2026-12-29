# Daily Numerology · shared Kokoro voice (af_heart) with pronunciation fixes, 2026-12-29.
# say(text, speed) -> (float32 audio, sample_rate), trimmed. Models: $KOKORO_DIR or /home/claude/kokoro-models
# (kokoro-v1.0.onnx + voices-v1.0.bin from github.com/thewh1teagle/kokoro-onnx releases, tag model-files-v1.0).
import os, numpy as np
from kokoro_onnx import Kokoro
MODELS = os.environ.get('KOKORO_DIR', '/home/claude/kokoro-models')
FIX = {  # espeak phonemes -> what we mean ("project them" is the verb: pro-JECT)
    'pɹˈɑːdʒɛkt ðˌɛm': 'pɹədʒˈɛkt ðˌɛm', 'pɹˈɑːdʒɛkt ɪt': 'pɹədʒˈɛkt ɪt', 'pɹˈɑːdʒɛkt ðɛm': 'pɹədʒˈɛkt ðɛm',
}
_k = None
def say(text, speed=1.1, voice='af_heart'):
    global _k
    if _k is None: _k = Kokoro(MODELS + '/kokoro-v1.0.onnx', MODELS + '/voices-v1.0.bin')
    ph = _k.tokenizer.phonemize(text, 'en-us')
    for a, b in FIX.items(): ph = ph.replace(a, b)
    a, sr = _k.create(ph, voice=voice, speed=speed, lang='en-us', is_phonemes=True)
    nz = np.where(np.abs(a) > 0.01)[0]
    if len(nz): a = a[max(0, nz[0] - 800): nz[-1] + 1600]
    return a.astype(np.float32), sr
