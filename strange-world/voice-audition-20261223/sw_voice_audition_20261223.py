# sw_voice_audition_20261223.py: A Strange World trailer, narrator voice audition.
# Kokoro TTS (kokoro-onnx, Apache-2.0, runs locally, no credits) reads the trailer's draft narration
# in several voices, each mixed over the opening of score cue 05, plus one labelled reel of all of them.
# Usage: python3 sw_voice_audition_20261223.py <kokoro.onnx> <voices.bin> <score.mp3> <out_dir>
import os, sys, subprocess, json
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

KPATH, VPATH, SCORE, OUT = sys.argv[1:5]
OUT = os.path.abspath(OUT)
os.makedirs(OUT, exist_ok=True)
k = Kokoro(KPATH, VPATH)
SR = 24000

# draft narration lines from TRAILER-shot-list-20261220.md (placeholders until Vic rewrites them)
LINES = [
    "There are places where two roads meet, and people have always said the same thing about them.",
    "In the 1930s, people across the South told what they had seen there. Someone wrote it down.",
    "What would you ask for, if someone was waiting?",
    "These are the stories they told. Decide for yourself.",
]
GAP = 1.1  # seconds of silence between lines

def blend(a, b, wa):
    return (k.get_voice_style(a) * wa + k.get_voice_style(b) * (1 - wa)).astype(np.float32)

CAST = [  # (number, file tag, label, voice, speed, lang)
    (1, 'am_michael', 'Michael: warm, steady American', 'am_michael', 0.92, 'en-us'),
    (2, 'am_fenrir', 'Fenrir: rougher, grainier American', 'am_fenrir', 0.90, 'en-us'),
    (3, 'am_onyx', 'Onyx: deep, low American', 'am_onyx', 0.90, 'en-us'),
    (4, 'bm_george', 'George: older British storyteller', 'bm_george', 0.92, 'en-gb'),
    (5, 'blend-onyx-fenrir', 'Blend: Onyx 60 + Fenrir 40, deep and rough', blend('am_onyx', 'am_fenrir', 0.6), 0.88, 'en-us'),
    (6, 'blend-michael-onyx', 'Blend: Michael 50 + Onyx 50, warm and deep', blend('am_michael', 'am_onyx', 0.5), 0.90, 'en-us'),
]

def speak(text, voice, speed, lang):
    a, sr = k.create(text, voice=voice, speed=speed, lang=lang)
    assert sr == SR
    return a.astype(np.float32)

def silence(s):
    return np.zeros(int(SR * s), np.float32)

def ff(*args):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *args], check=True)

# score: start on the first hit, 0.0 s; the hook comes in at 2.8 s
ff('-i', SCORE, '-ac', '1', '-ar', str(SR), os.path.join(OUT, '_score.wav'))

made = []
for num, tag, label, voice, speed, lang in CAST:
    parts = [silence(2.6)]  # let the opening hit land first
    for i, line in enumerate(LINES):
        parts.append(speak(line, voice, speed, lang))
        parts.append(silence(GAP if i < len(LINES) - 1 else 1.5))
    v = np.concatenate(parts)
    vpath = os.path.join(OUT, '_v%d.wav' % num)
    sf.write(vpath, v, SR)
    dur = len(v) / SR + 1.0
    out = os.path.join(OUT, 'sw-narrator-voice-%d-%s-20261223.mp3' % (num, tag))
    # same chain for every voice: light room, voice levelled, score under it and ducked by the voice
    fc = ('[0:a]highpass=f=70,aecho=0.8:0.6:45:0.12,loudnorm=I=-18:TP=-2:LRA=7,asplit=2[v][sc];'
          '[1:a]atrim=0:%.2f,volume=0.55,afade=t=out:st=%.2f:d=1.5[m];'
          '[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=400[md];'
          '[v][md]amix=inputs=2:normalize=0,alimiter=limit=0.89,loudnorm=I=-16:TP=-1.5:LRA=9[o]') % (dur, dur - 1.5)
    ff('-i', vpath, '-i', os.path.join(OUT, '_score.wav'), '-filter_complex', fc, '-map', '[o]',
       '-ar', '44100', '-ac', '2', '-c:a', 'libmp3lame', '-b:a', '192k', out)
    made.append({'number': num, 'file': os.path.basename(out), 'label': label, 'seconds': round(dur, 1)})
    print(num, label, round(dur, 1), 's', flush=True)

# reel: a neutral announcer (af_heart, not a candidate) says the number before each sample
reel_list = os.path.join(OUT, '_reel.txt')
with open(reel_list, 'w') as f:
    for m in made:
        ann = os.path.join(OUT, '_ann%d.wav' % m['number'])
        sf.write(ann, np.concatenate([speak('Voice %d.' % m['number'], 'af_heart', 1.0, 'en-us'), silence(0.6)]), SR)
        ann_mp3 = ann.replace('.wav', '.mp3')
        ff('-i', ann, '-af', 'loudnorm=I=-18:TP=-2', '-ar', '44100', '-ac', '2', '-c:a', 'libmp3lame', '-b:a', '192k', ann_mp3)
        f.write("file '%s'\nfile '%s'\n" % (ann_mp3, os.path.join(OUT, m['file'])))
reel = os.path.join(OUT, 'sw-narrator-voice-audition-reel-20261223.mp3')
ff('-f', 'concat', '-safe', '0', '-i', reel_list, '-ar', '44100', '-ac', '2', '-c:a', 'libmp3lame', '-b:a', '192k', reel)
json.dump({'lines': LINES, 'voices': made, 'reel': os.path.basename(reel)}, open(os.path.join(OUT, 'audition-20261223.json'), 'w'), indent=1)
print('reel', reel)
