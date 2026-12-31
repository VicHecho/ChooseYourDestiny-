"""Voice take for a The Zodiac / Earthy Provisions episode, made here when Choosebot can't (Vic, Dec 30 2026).
Kokoro bf_emma (British), which matches the Ep 1 narration most closely (pitch ~185 Hz, 24 kHz).
Sentences 0.38 s apart, paragraphs 1.0 s apart, so tools/zodiac_render_mp4.py can find every cut.
Usage: python3 tools/zodiac_voice_20261230.py <episode folder> <out.wav> [speed=1.25]"""
import sys, os, re, glob, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
folder, out = sys.argv[1], sys.argv[2]
speed = float(sys.argv[3]) if len(sys.argv) > 3 else 1.25
md = open(sorted(glob.glob(os.path.join(folder, '*-posts-*.md')))[-1]).read()
body = md.split('## Voice script', 1)[1]
body = body.split('\n**', 1)[1].split('\n', 1)[1]          # same parsing as zodiac_render_mp4.py
paras = [re.sub(r'\s+', ' ', p).strip() for p in re.split(r'\n\s*\n', body) if p.strip() and not p.strip().startswith('**')]
sents = [[s for s in re.split(r'(?<=[.!?:])\s+(?=[A-Z])', p) if s] for p in paras]
SAY = [(r'\bdot U\.S\b\.?', 'dot U.S.'), (r'\bdecan\b', 'deckan'),
       # Earthy Provisions · Sardonyx names the voice gets wrong (checked against its phonemes, Dec 30 2026)
       (r'\bPtolemies\b', 'Tolamies'), (r'\bPtolemaic\b', 'Tolamaic'), (r'\bJosephus\b', 'Jo seefus'), (r'\bAgrippa\b', 'a Grippa'),
       (r"\bMedici\b", 'Meddy-chee'), (r'\bSainte-Chapelle\b', 'Sant-Shapelle'), (r'\bTazza Farnese\b', 'Tatsa Farnayzeh')]
k = Kokoro(os.environ.get('KOKORO_DIR', '/home/claude/kokoro-models') + '/kokoro-v1.0.onnx',
           os.environ.get('KOKORO_DIR', '/home/claude/kokoro-models') + '/voices-v1.0.bin')
sr = 24000; parts = [np.zeros(int(.15 * sr), np.float32)]
cur, prev_end, T = .15 * sr, .15 * sr, []      # sample cursor; T = exact sentence timings for the render tool (sidecar <out>.json)
for pi, ss in enumerate(sents):
    for si, s in enumerate(ss):
        t = s
        for a, b in SAY: t = re.sub(a, b, t)
        a, sr = k.create(t, voice='bf_emma', speed=speed, lang='en-gb')
        nz = np.where(np.abs(a) > 0.01)[0]
        if len(nz): a = a[max(0, nz[0] - 600): nz[-1] + 1200]
        T.append([pi, si, round(cur / sr, 3), round(prev_end / sr, 3)])
        parts.append(a.astype(np.float32)); cur += len(a); prev_end = cur
        gap = np.zeros(int((0.38 if si < len(ss) - 1 else 1.0) * sr), np.float32); parts.append(gap); cur += len(gap)
y = np.concatenate(parts[:-1] + [np.zeros(int(.4 * sr), np.float32)])
y = y / max(1e-6, np.abs(y).max()) * 0.89
sf.write(out, y, sr)
import json; json.dump({'sentences': T}, open(out + '.json', 'w'))   # [paragraph, sentence, start s, end of previous speech s]
print(len(paras), 'paragraphs', sum(map(len, sents)), 'sentences', round(len(y) / sr, 1), 's')
