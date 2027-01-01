# Builds the render tool's timing sidecar (<voice>.json) for a voice file that has none, e.g. one Choosebot made.
# Paragraph breaks = the 4 longest pauses (>= 0.8 s). Inside a paragraph, sentence breaks are chosen by a small
# dynamic program: the pauses whose ends best match where each sentence should start (by character count), with a
# preference for pauses near 0.45 s. Without it, tools/zodiac_render_mp4.py guesses from pauses and can cut a scene
# a sentence early or late (Capricorn Ep 7-8 regular voice, Jan 1, 2027).
# Usage: python3 zodiac_sidecar_from_pauses_20270101.py <episode folder> <voice.wav>   -> writes <voice.wav>.json
import sys, re, glob, json, subprocess
folder, voice = sys.argv[1], sys.argv[2]
md = open(glob.glob(folder + '/*-posts-*.md')[0], encoding='utf-8').read()
body = md.split('## Voice script', 1)[1].split('\n**', 1)[1].split('\n', 1)[1]
paras = [re.sub(r'\s+', ' ', p).strip() for p in re.split(r'\n\s*\n', body) if p.strip() and not p.strip().startswith('**')]
sents = [[s for s in re.split(r'(?<=[.!?:])\s+(?=[A-Z])', p) if s] for p in paras]
D = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', voice]))
log = subprocess.run(['ffmpeg', '-i', voice, '-af', 'silencedetect=noise=-35dB:d=0.22', '-f', 'null', '-'], capture_output=True, text=True).stderr
ss = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)]
se = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
pauses = [(a, b) for a, b in zip(ss, se) if a > 0.15 and b < D - 0.1]
tail = [a for a, b in zip(ss + [0], se + [D]) if b >= D - 0.1 and a > 0.15]
speech_end = tail[0] if tail else D
big = sorted(sorted(pauses, key=lambda p: p[1] - p[0])[-(len(paras) - 1):])
assert all(b - a >= 0.8 for a, b in big), 'expected %d paragraph pauses of 0.8 s or more, got %s' % (len(paras) - 1, big)
spans = [(0.0, big[0][0])] + [(big[k][1], big[k + 1][0] if k + 1 < len(big) else speech_end) for k in range(len(big))]
out = []
for i, (p0, p1) in enumerate(spans):
    L = [len(s) for s in sents[i]]; tot = sum(L)
    exp = [p0 + (p1 - p0) * sum(L[:k]) / tot for k in range(1, len(L))]
    cands = [(a, b) for a, b in pauses if p0 < a and b < p1]
    K, C = len(exp), len(cands)
    assert C >= K, 'paragraph %d: %d sentences but only %d pauses' % (i + 1, K + 1, C)
    INF = float('inf'); cost = [[INF] * (C + 1) for _ in range(K + 1)]; back = [[None] * (C + 1) for _ in range(K + 1)]
    for c in range(C + 1): cost[0][c] = 0.0
    for k in range(1, K + 1):
        for c in range(k, C + 1):
            a, b = cands[c - 1]
            here = abs(b - exp[k - 1]) + 2.0 * abs((b - a) - 0.45)
            best = min(range(k - 1, c), key=lambda q: cost[k - 1][q])
            if cost[k - 1][best] + here < cost[k][c]: cost[k][c], back[k][c] = cost[k - 1][best] + here, best
    c = min(range(K, C + 1), key=lambda q: cost[K][q]); pick = []
    for k in range(K, 0, -1): pick.append(cands[c - 1]); c = back[k][c]
    pick.reverse()
    out.append([i, 0, round(0.0 if i == 0 else p0, 3), round(0.0 if i == 0 else big[i - 1][0], 3)])
    for j, (a, b) in enumerate(pick, start=1): out.append([i, j, round(b, 3), round(a, 3)])
json.dump({'sentences': out}, open(voice + '.json', 'w'))
print(voice + '.json', len(out), 'sentences')
