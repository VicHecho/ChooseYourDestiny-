# sign_render_mp4.py — render a Sign Season episode: pixel-engine HTML + one voice file + music -> MP4 (1080x1920).
# Same idea as htm_render_mp4.py: seeks the page frame by frame (window.setT) and screenshots it, so every frame is exact.
# The scene cuts follow the narration: the voice script in the posts .md is split into paragraphs and sentences, and each
# sentence start is snapped to the nearest pause the tool hears in the voice file. Music is ducked under the voice.
# Needs: python3, playwright (chromium), ffmpeg, internet (Google Fonts).
# Usage: python3 sign_render_mp4.py <folder> <voice.wav|mp3> <out.mp4> [fps=30]
#   <folder> holds the episode .html, the *-posts-*.md, and the music (.m4a/.wav).
import sys, os, re, json, glob, shutil, subprocess, tempfile, asyncio, time
from playwright.async_api import async_playwright

folder, voice, out = (os.path.abspath(a) for a in sys.argv[1:4])
fps = int(sys.argv[4]) if len(sys.argv) > 4 else 30
LEAD, TAIL, WORKERS = 0.6, 3.2, 4
html = [f for f in glob.glob(folder + '/*.html')][0]
md = open(glob.glob(folder + '/*-posts-*.md')[0], encoding='utf-8').read()
music = sorted(glob.glob(folder + '/*.m4a') + glob.glob(folder + '/*.wav'))[0]

# ---- 1. script: paragraphs -> sentences ----
body = md.split('## Voice script', 1)[1]
body = body.split('\n**', 1)[1].split('\n', 1)[1]                    # skip the instruction line and the **1 · …** heading
paras = [re.sub(r'\s+', ' ', p).strip() for p in re.split(r'\n\s*\n', body) if p.strip() and not p.strip().startswith('**')]
sents = [[s for s in re.split(r'(?<=[.!?:])\s+(?=[A-Z])', p) if s] for p in paras]
assert len(paras) == 5, 'voice script needs 5 paragraphs: title, myth, bump, promos (3 sentences), end — found %d' % len(paras)

# ---- 2. voice: length + pauses ----
def probe(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
D = probe(voice)
log = subprocess.run(['ffmpeg', '-i', voice, '-af', 'silencedetect=noise=-35dB:d=0.22', '-f', 'null', '-'], capture_output=True, text=True).stderr
ss = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)]
se = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
pauses = [(a, b) for a, b in zip(ss, se) if a > 0.15 and b < D - 0.1]

# expected start of every sentence from its character position, then snap to the nearest pause end (speech restart)
flat = [(i, j, s) for i, p in enumerate(sents) for j, s in enumerate(p)]
total = sum(len(s) for _, _, s in flat); pos, starts, last, prev = 0, {}, 0.0, 0
for i, j, s in flat:
    exp = D * pos / total
    if pos == 0: t = 0.0
    else:
        floor = last + 0.6 * D * prev / total               # a sentence can't start before most of the previous one is spoken
        cand = [(abs(b - exp) - (0.5 if j == 0 else 0.2) * min(b - a, 1.2), b) for a, b in pauses if b > floor]
        best = min(cand) if cand else None
        t = best[1] if best and abs(best[1] - exp) < 2.5 else max(exp, floor)
    starts[(i, j)] = last = t; pos += len(s); prev = len(s)
S = lambda i, j=0: round(float(LEAD + starts[(i, j)] - (0.2 if (i, j) != (0, 0) else 0)), 2)

V = round(LEAD + D + TAIL, 2)
promo = [S(3, k) for k in range(min(3, len(sents[3])))] + [S(4)]
while len(promo) < 4: promo.insert(-1, round((promo[-2] + promo[-1]) / 2, 2))
TL = [[0, S(1), 'title'], [S(1), S(2), 'myth'], [S(2), S(3), 'bump'],
      [promo[0], promo[1], 'promo1'], [promo[1], promo[2], 'promo2'], [promo[2], promo[3], 'promo3'], [S(4), V, 'end']]
LINES = {'t1': LEAD, 'm1': round(S(1) + 0.2, 2), 'm2': round(S(1, 1) + 0.2, 2) if len(sents[1]) > 1 else 1e9,
         'b1': round(S(2) + 0.2, 2), 'b2': round(S(2, 1) + 0.2, 2) if len(sents[2]) > 1 else 1e9}

# ---- 3. frames ----
tmp = tempfile.mkdtemp(); N = int(round(V * fps)); url = 'file://' + html.replace(' ', '%20') + '?video=1&t=0'
async def worker(b, k):
    pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
    await pg.goto(url); await pg.wait_for_timeout(2500)
    await pg.evaluate('([tl, ln]) => { setTL(tl); window.LINES = ln; }', [TL, LINES])
    for i in range(k, N, WORKERS):
        await pg.evaluate('t => setT(t)', i / fps)
        await pg.screenshot(path='%s/f%05d.jpg' % (tmp, i), type='jpeg', quality=92)
async def frames():
    async with async_playwright() as p:
        b = await p.chromium.launch(); await asyncio.gather(*[worker(b, k) for k in range(WORKERS)]); await b.close()
t0 = time.time(); asyncio.run(frames())

# ---- 4. mix + encode ----
d = int(LEAD * 1000)
fc = ('[1:a]aresample=44100,aformat=channel_layouts=stereo,atrim=0:{V},volume=0.8[m];'
      '[2:a]aresample=44100,aformat=channel_layouts=stereo,adelay={d}|{d},apad=whole_dur={V},asplit=2[vs][vm];'
      '[m][vs]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=350[duck];'
      '[duck][vm]amix=inputs=2:normalize=0:duration=first,afade=t=out:st={f}:d=2.5,loudnorm=I=-15:TP=-1.5:LRA=11[a]').format(V=V, d=d, f=V - 2.5)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(fps), '-i', tmp + '/f%05d.jpg', '-i', music, '-i', voice,
                '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
                '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-t', str(V), '-movflags', '+faststart', out], check=True)
shutil.rmtree(tmp)
print(json.dumps({'out': out, 'seconds': V, 'voice_s': round(D, 2), 'pauses_found': len(pauses), 'timeline': TL, 'lines': LINES,
                  'render_s': round(time.time() - t0)}))
