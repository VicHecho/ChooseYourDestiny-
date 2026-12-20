"""Compare the renderer's current sentence map with a paragraph-anchored one, on real voice files (2026-12-19).
Usage: python3 timing_fix_test_20261219.py <posts.md> <voice.wav> <asr.json>

Truth for "where the voice starts each paragraph" is taken independently of both methods: the speech-recognition
line that matches the paragraph's opening words picks the spot, and the pause ending just before it gives the
exact onset. Prints cut-minus-plan for the four scene cuts under the old and the new map.
"""
import difflib, itertools, json, re, subprocess, sys

md = open(sys.argv[1], encoding='utf-8').read(); voice = sys.argv[2]; asr = json.load(open(sys.argv[3]))
lines = asr.get('lines') if isinstance(asr, dict) else asr
SPLASH, TAIL = 0.6, 3.2; LEAD = SPLASH + 0.15

body = md.split('## Voice script', 1)[1]
body = body.split('\n**', 1)[1].split('\n', 1)[1]
paras = [re.sub(r'\s+', ' ', p).strip() for p in re.split(r'\n\s*\n', body) if p.strip() and not p.strip().startswith('**')]
sents = [[s for s in re.split(r'(?<=[.!?:])\s+(?=[A-Z])', p) if s] for p in paras]
D = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', voice]))
log = subprocess.run(['ffmpeg', '-i', voice, '-af', 'silencedetect=noise=-35dB:d=0.22', '-f', 'null', '-'], capture_output=True, text=True).stderr
ss = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)]
se = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
pauses = [(a, b) for a, b in zip(ss, se) if a > 0.15 and b < D - 0.1]
tail_sil = [a for a, b in zip(ss + [0], se + [D]) if b >= D - 0.1 and a > 0.15]
speech_end = tail_sil[0] if tail_sil else D
flat = [(i, j, s) for i, p in enumerate(sents) for j, s in enumerate(p)]
total = sum(len(s) for _, _, s in flat)


def old_map():
    pos, starts, gapstart, last, prev = 0, {}, {}, 0.0, 0
    for i, j, s in flat:
        exp = D * pos / total
        if pos == 0: t, g = 0.0, 0.0
        else:
            floor = last + 0.6 * D * prev / total
            cand = [(abs(b - exp) - (0.5 if j == 0 else 0.2) * min(b - a, 1.2), b, a) for a, b in pauses if b > floor]
            best = min(cand) if cand else None
            t, g = (best[1], best[2]) if best and abs(best[1] - exp) < 2.5 else (max(exp, floor),) * 2
        starts[(i, j)], gapstart[(i, j)] = t, g; last = t; pos += len(s); prev = len(s)
    return starts, gapstart, 'old'


def new_map():
    # ---- the block proposed for zodiac_render_mp4.py ----
    plen = [sum(len(s) for s in p) for p in sents]
    pexp = [D * sum(plen[:i]) / total for i in range(len(sents))]
    nb = len(sents) - 1
    cands = [p for p in pauses if p[1] - p[0] >= 0.5]
    combos = [(sum((b - a) - 0.08 * abs(b - pexp[k + 1]) for k, (a, b) in enumerate(c)), c) for c in itertools.combinations(cands, nb)]
    brk = max(combos)[1] if combos else None
    if not brk or any(abs(b - pexp[k + 1]) > 8 for k, (a, b) in enumerate(brk)):
        return old_map()[:2] + ('new (fell back to old)',)
    starts, gapstart = {}, {}
    pstart = [0.0] + [b for a, b in brk]; pgap = [0.0] + [a for a, b in brk]; pend = [a for a, b in brk] + [speech_end]
    for i, p in enumerate(sents):
        span, done, last, prev = pend[i] - pstart[i], 0, pstart[i], 0
        inner = [(a, b) for a, b in pauses if a > pstart[i] and b < pend[i]]
        for j, s in enumerate(p):
            if j == 0: t, g = pstart[i], pgap[i]
            else:
                exp = pstart[i] + span * done / plen[i]
                floor = last + 0.6 * span * prev / plen[i]
                cand = [(abs(b - exp) - 0.2 * min(b - a, 1.2), b, a) for a, b in inner if b > floor]
                best = min(cand) if cand else None
                t, g = (best[1], best[2]) if best and abs(best[1] - exp) < 2.5 else (max(exp, floor),) * 2
            starts[(i, j)], gapstart[(i, j)] = t, g; last = t; done += len(s); prev = len(s)
    return starts, gapstart, 'new'


norm = lambda s: re.sub(r'[^a-z ]', '', s.lower())
truth, li = [], 0
for i in range(1, len(sents)):
    want = norm(sents[i][0])[:28]
    scored = [(difflib.SequenceMatcher(None, want, norm(l['text'])[:28]).ratio(), n) for n, l in enumerate(lines) if n >= li]
    r, n = max(scored); li = n + 1
    t_asr = lines[n]['start']
    before = [b for a, b in pauses if t_asr - 0.7 <= b <= t_asr + 0.15]
    truth.append((min(before, key=lambda b: abs(b - t_asr)) if before else t_asr, r, lines[n]['text'][:34]))

print(voice.split('/')[-1], '| paragraph openers heard:', ' / '.join('%s (%.0f%%)' % (t[2], t[1] * 100) for t in truth))
for fn in (old_map, new_map):
    starts, gapstart, name = fn()
    S = lambda i, j=0: round(float(LEAD + starts[(i, j)] - (0.2 if (i, j) != (0, 0) else 0)), 2)
    offs = [S(k) - (LEAD + truth[k - 1][0] - 0.2) for k in range(1, len(sents))]
    mono = all(starts[flat[n][:2]] <= starts[flat[n + 1][:2]] + 1e-9 for n in range(len(flat) - 1))
    print('  %-22s cuts %s | cut minus plan: %s | worst %.2f s | order ok: %s' % (
        name, ' '.join('%6.2f' % S(k) for k in range(1, len(sents))), ' '.join('%+5.2f' % o for o in offs), max(abs(o) for o in offs), mono))
