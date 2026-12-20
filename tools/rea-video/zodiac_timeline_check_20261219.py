"""Check scene timing for a The Zodiac / Earthy-style episode BEFORE or AFTER rendering (2026-12-19).

Usage: python3 zodiac_timeline_check_20261219.py <posts.md> <voice.wav|mp3> [--quiet]

It repeats the two timing steps of tools/zodiac_render_mp4.py (script -> sentences, voice pauses -> sentence
starts) without rendering anything, then compares each scene cut with the moment the voice really starts
that paragraph. Paragraph starts are taken from the four longest pauses in the voice file (the script asks
for a full breath between paragraphs, so they stand out).

A scene is flagged when its cut lands more than 0.3 s away from where the renderer means it to be
(0.2 s before the voice starts the paragraph). Exit code 1 when anything is flagged.
Needs: python3, ffmpeg, ffprobe. Reads files only; changes nothing.
"""
import re, subprocess, sys

args = [a for a in sys.argv[1:] if not a.startswith('--')]
quiet = '--quiet' in sys.argv
md = open(args[0], encoding='utf-8').read()
voice = args[1]
SPLASH, TAIL = 0.6, 3.2            # same values as zodiac_render_mp4.py
LEAD = SPLASH + 0.15
TOL = 0.3

body = md.split('## Voice script', 1)[1]
body = body.split('\n**', 1)[1].split('\n', 1)[1]
paras = [re.sub(r'\s+', ' ', p).strip() for p in re.split(r'\n\s*\n', body) if p.strip() and not p.strip().startswith('**')]
sents = [[s for s in re.split(r'(?<=[.!?:])\s+(?=[A-Z])', p) if s] for p in paras]
if len(paras) != 5:
    sys.exit('voice script needs 5 paragraphs, found %d' % len(paras))

D = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', voice]))
log = subprocess.run(['ffmpeg', '-i', voice, '-af', 'silencedetect=noise=-35dB:d=0.22', '-f', 'null', '-'], capture_output=True, text=True).stderr
ss = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)]
se = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
pauses = [(a, b) for a, b in zip(ss, se) if a > 0.15 and b < D - 0.1]

flat = [(i, j, s) for i, p in enumerate(sents) for j, s in enumerate(p)]
total = sum(len(s) for _, _, s in flat); pos, starts, last, prev = 0, {}, 0.0, 0
rows = []
for i, j, s in flat:
    exp = D * pos / total
    if pos == 0:
        t, how = 0.0, 'start'
    else:
        floor = last + 0.6 * D * prev / total
        cand = [(abs(b - exp) - (0.5 if j == 0 else 0.2) * min(b - a, 1.2), b, a) for a, b in pauses if b > floor]
        best = min(cand) if cand else None
        if best and abs(best[1] - exp) < 2.5:
            t, how = best[1], 'pause %.2f-%.2f (%.2f s long)' % (best[2], best[1], best[1] - best[2])
        else:
            t, how = max(exp, floor), 'no pause matched, guessed'
    starts[(i, j)] = t; last = t; pos += len(s); prev = len(s)
    rows.append((i, j, t, how, s))
S = lambda i, j=0: round(float(LEAD + starts[(i, j)] - (0.2 if (i, j) != (0, 0) else 0)), 2)

by_len = sorted(pauses, key=lambda p: p[0] - p[1])           # longest first
breaks = sorted(by_len[:4])                                   # the four paragraph breaks, in time order
gap5 = (by_len[4][1] - by_len[4][0]) if len(by_len) > 4 else 0.0
clear = len(by_len) >= 4 and (by_len[3][1] - by_len[3][0]) >= 1.0 and gap5 < 0.75 * (by_len[3][1] - by_len[3][0])

names = ['title', 'main', 'bump', 'promo', 'end']
bad = 0
print('%s | voice %.2f s | video %.2f s' % (voice.split('/')[-1], D, LEAD + D + TAIL))
if not clear:
    print('  note: the four paragraph pauses do not stand out clearly (4th longest %.2f s, 5th %.2f s); treat the voice-start column with care'
          % ((by_len[3][1] - by_len[3][0]) if len(by_len) >= 4 else 0, gap5))
print('  scene  | cut at | voice starts | cut vs plan')
for k in range(1, 5):
    real = LEAD + breaks[k - 1][1] if len(breaks) >= k else float('nan')
    off = S(k) - (real - 0.2)
    flag = '  <-- LATE' if off > TOL else ('  <-- EARLY' if off < -TOL else '')
    bad += bool(flag)
    print('  %-6s | %6.2f | %12.2f | %+5.2f s%s' % (names[k], S(k), real, off, flag))
if not quiet:
    print('  sentence map (voice-file seconds):')
    for i, j, t, how, s in rows:
        mark = '  !' if how.startswith('no pause') else '   '
        print('%s p%d s%d -> %6.2f  %-34s %s' % (mark, i + 1, j + 1, t, how, s[:48]))
sys.exit(1 if bad else 0)
