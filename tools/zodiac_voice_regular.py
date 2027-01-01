#!/usr/bin/env python3
"""Voice a The Zodiac episode in the REGULAR Hack The Matrix voice (70/30 blend)
at Sagittarius pace. Adapted from tools/zodiac_voice_20261230.py but using the
locked HTM voice (KPipeline 70% bf_emma + 30% af_heart) instead of the bf_emma stand-in.

Usage: python3 zodiac_voice_regular.py <episode folder> <out.wav> [speed=0.92]
"""
import sys, os, re, glob, json
import numpy as np, soundfile as sf
from kokoro import KPipeline

folder, out = sys.argv[1], sys.argv[2]
speed = float(sys.argv[3]) if len(sys.argv) > 3 else 0.92

if folder.endswith('.md'):
    md = open(folder).read()
else:
    md = open(sorted(glob.glob(os.path.join(folder, '*-posts-*.md')))[-1]).read()
body = md.split('## Voice script', 1)[1]
body = body.split('\n**', 1)[1].split('\n', 1)[1]          # same parsing as zodiac_render_mp4.py
paras = [re.sub(r'\s+', ' ', p).strip() for p in re.split(r'\n\s*\n', body) if p.strip() and not p.strip().startswith('**')]
sents = [[s for s in re.split(r'(?<=[.!?:])\s+(?=[A-Z])', p) if s] for p in paras]

# Pronunciation fixes (regular-voice respellings; see htm-voice-render skill + handoff Jan 1).
SAY = [
    (r'\bdot U\.S\b\.?', 'dot U S'),
    (r'\bU\.S\b', 'U S'),
    (r'\bdecan\b', 'deckan'),
    (r'\bDayplanner\b', 'day planner'),
    (r'\bdayplanner\b', 'day planner'),
    (r'\bMadam CJ Walker\b', 'Madam C J Walker'),
    (r'\bMary J Blige\b', 'Mary J Blige'),
    (r'\bKunz\b', 'Koonts'),
    # 4-digit years: espeak reads them as "one thousand eight hundred ..."; spell them as spoken.
    (r'\b1867\b', 'eighteen sixty seven'),
    (r'\b1954\b', 'nineteen fifty four'),
    (r'\b1984\b', 'nineteen eighty four'),
    (r'\b1643\b', 'sixteen forty three'),
    (r'\b1533\b', 'fifteen thirty three'),
    (r'\b1913\b', 'nineteen thirteen'),
]

p = KPipeline(lang_code='a')
v = 0.7 * p.load_single_voice('bf_emma') + 0.3 * p.load_single_voice('af_heart')

sr = 24000
parts = [np.zeros(int(.15 * sr), np.float32)]
cur = .15 * sr
T = []
for pi, ss in enumerate(sents):
    for si, s in enumerate(ss):
        t = s
        for a, b in SAY:
            t = re.sub(a, b, t)
        res = list(p(t, voice=v, speed=speed))
        a = np.concatenate([r.audio.numpy() for r in res]).astype(np.float32)
        nz = np.where(np.abs(a) > 0.01)[0]
        if len(nz):
            a = a[max(0, nz[0] - 600): nz[-1] + 1200]
        T.append([pi, si, round(cur / sr, 3)])
        parts.append(a); cur += len(a)
        gap = np.zeros(int((0.38 if si < len(ss) - 1 else 1.0) * sr), np.float32)
        parts.append(gap); cur += len(gap)

y = np.concatenate(parts[:-1] + [np.zeros(int(.4 * sr), np.float32)])
y = y / max(1e-6, np.abs(y).max()) * 0.89
sf.write(out, y, sr)
json.dump({'sentences': T}, open(out + '.json', 'w'))
wc = sum(len(s.split()) for ss in sents for s in ss)
print(f"{len(paras)} paragraphs, {wc} words, {round(len(y)/sr,1)}s, ~{round(wc/(len(y)/sr)*60)} wpm")
