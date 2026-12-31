# zodiac_render_mp4.py — render a The Zodiac (or The Apothecary) episode: pixel-engine HTML + one voice file + music -> MP4 (1080x1920).
# Same idea as htm_render_mp4.py: seeks the page frame by frame (window.setT) and screenshots it, so every frame is exact.
# - Opens on a 0.6 s glow-logo flash (cyd-wordmark-glow-*.png in the folder), then straight into the hook.
# - Scene cuts follow the narration: the voice script in the posts .md is split into paragraphs and sentences, and each
#   sentence start is snapped to the nearest pause heard in the voice file.
# - Burned-in captions with emojis, timed to the same sentence map.
# - Music ducked under the voice, about -15 LUFS.
# Needs: python3, playwright (chromium), ffmpeg, a colour emoji font (fonts-noto-color-emoji), internet (Google Fonts).
# Usage: python3 zodiac_render_mp4.py <folder> <voice.wav|mp3> <out.mp4> [fps=30]
import sys, os, re, json, glob, shutil, subprocess, tempfile, asyncio, time
from playwright.async_api import async_playwright

folder, voice, out = (os.path.abspath(a) for a in sys.argv[1:4])
fps = int(sys.argv[4]) if len(sys.argv) > 4 else 30
SPLASH, TAIL, WORKERS = 0.6, 3.2, 4                                  # short logo flash; the hook comes right after (first seconds decide retention)
LEAD = SPLASH + 0.15                                                  # voice starts as the flash clears
html = glob.glob(folder + '/*.html')[0]
md = open(glob.glob(folder + '/*-posts-*.md')[0], encoding='utf-8').read()
music = sorted(glob.glob(folder + '/*.m4a') + glob.glob(folder + '/*.wav'))[0]
logo = os.path.basename(sorted(glob.glob(folder + '/cyd-wordmark-glow-*.png'))[-1])

# ---- 1. script: paragraphs -> sentences ----
body = md.split('## Voice script', 1)[1]
body = body.split('\n**', 1)[1].split('\n', 1)[1]                    # skip the instruction line and the **1 · …** heading
paras = [re.sub(r'\s+', ' ', p).strip() for p in re.split(r'\n\s*\n', body) if p.strip() and not p.strip().startswith('**')]
sents = [[s for s in re.split(r'(?<=[.!?:])\s+(?=[A-Z])', p) if s] for p in paras]
assert len(paras) == 5, 'voice script needs 5 paragraphs: title, myth, bump, promos (one sentence per promo card), end — found %d' % len(paras)

# ---- 2. voice: length + pauses -> sentence start/end times ----
def probe(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
D = probe(voice)
log = subprocess.run(['ffmpeg', '-i', voice, '-af', 'silencedetect=noise=-35dB:d=0.22', '-f', 'null', '-'], capture_output=True, text=True).stderr
ss = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)]
se = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
pauses = [(a, b) for a, b in zip(ss, se) if a > 0.15 and b < D - 0.1]
tail_sil = [a for a, b in zip(ss + [0], se + [D]) if b >= D - 0.1 and a > 0.15]
speech_end = tail_sil[0] if tail_sil else D

flat = [(i, j, s) for i, p in enumerate(sents) for j, s in enumerate(p)]
total = sum(len(s) for _, _, s in flat); pos, starts, gapstart, last, prev = 0, {}, {}, 0.0, 0
for i, j, s in flat:
    exp = D * pos / total
    if pos == 0: t, g = 0.0, 0.0
    else:
        floor = last + 0.6 * D * prev / total               # a sentence can't start before most of the previous one is spoken
        cand = [(abs(b - exp) - (0.5 if j == 0 else 0.2) * min(b - a, 1.2), b, a) for a, b in pauses if b > floor]
        best = min(cand) if cand else None
        t, g = (best[1], best[2]) if best and abs(best[1] - exp) < 2.5 else (max(exp, floor),) * 2
    starts[(i, j)], gapstart[(i, j)] = t, g; last = t; pos += len(s); prev = len(s)
# exact timings from the voice tool's sidecar (<voice>.json, tools/zodiac_voice_20261230.py), when present: no guessing from pauses
side = voice + '.json'
if os.path.exists(side):
    sj = {(i, j): (t, g) for i, j, t, g in json.load(open(side))['sentences']}
    if set(sj) == set(starts):
        for k, (t, g) in sj.items():
            if k != (0, 0): starts[k], gapstart[k] = t, g
        print('timings: sidecar', side, file=sys.stderr)
    else:
        print('timings: sidecar does not match the script, snapping to pauses', file=sys.stderr)
S = lambda i, j=0: round(float(LEAD + starts[(i, j)] - (0.2 if (i, j) != (0, 0) else 0)), 2)

V = round(LEAD + D + TAIL, 2)
promo = [S(3, k) for k in range(len(sents[3]))] + [S(4)]          # one promo card per sentence of paragraph 4
TL = [[0, S(1), 'title'], [S(1), S(2), 'myth'], [S(2), S(3), 'bump']] + \
     [[promo[k], promo[k + 1], 'promo%d' % (k + 1)] for k in range(len(sents[3]))] + [[S(4), V, 'end']]
LINES = {'t1': LEAD, 'm1': round(S(1) + 0.2, 2), 'm2': round(S(1, 1) + 0.2, 2) if len(sents[1]) > 1 else 1e9,
         'b1': round(S(2) + 0.2, 2), 'b2': round(S(2, 1) + 0.2, 2) if len(sents[2]) > 1 else 1e9,
         'ms': [round(S(1, j) + 0.2, 2) for j in range(len(sents[1]))]}   # every sentence start in the main paragraph (page turns)

# ---- 3. captions: 2–4 word chunks, timed by characters inside each sentence, one emoji per chunk ----
EMOJI = [(r'beethoven|symphony|music|deaf', '🎼'), (r'twain|comet', '☄️'), (r'blake|poet|poem|angels', '✍️'),
         (r'topaz|gem|stone|emerald|sapphire|amethyst|turquoise|peridot', '💎'), (r'tarot|wands|card', '🃏'),
         (r'square|sixteen|thirty-four', '🔢'), (r'tetrahedron|plato|kepler|solid', '🔺'), (r'herb|oak|dandelion|balm|agrimony|culpeper|plant', '🌿'),
         (r'hips|thighs|stride|legs', '🦵'), (r'black hole|galaxy|nebula|teapot|milky', '🌌'), (r'heal|medicine', '⚕️'),
         (r'hertz|note|sound|solfeggio|tone|humming', '🎵'), (r'degree|solstice', '📐'), (r'saturn', '⏳'), (r'galileo|largest|giant', '🔭'),
         (r'hope|feathers', '🪶'), (r'reading|ethics|wrote', '📖'), (r'storm|sail', '⛵'), (r'fortune|rich|luck', '🍀'), (r'capricorn', '♑'),
         (r'alchemist', '⚗️'), (r'element|periodic|stannum', '🧪'), (r'crackle|\bcry\b', '🔊'), (r'\btin\b', '🔩'),
         (r'\bmetal', '⚙️'), (r'voices', '🗣️'), (r'\bbend', '🌀'), (r'break', '💥'), (r'\baim', '🎯'), (r'\b(bow|arrow|archer|hunter)', '🏹'), (r'centaur', '🐎'), (r'scorpion', '🦂'),
         (r'antares|heart', '❤️'), (r'\bstars?\b', '✨'), (r'\bsky\b', '🌌'), (r'chiron|wise|old writers', '📜'),
         (r'heroes', '🦸'), (r'teacher', '📚'), (r'chase', '🏃'), (r'sagittarius', '♐'), (r'zodiac', '🔮'),
         (r'wallpaper', '📱'), (r'dayplanner|hack the matrix', '📖'), (r'moon', '🌙'), (r'decan', '🌗'),
         (r'december', '📅'), (r'planets', '🪐'), (r'wednesday', '🗓️'), (r'vibrate', '⚡'),
         (r'destiny', '⚔️'), (r'draw|true', '🎯'), (r'fire', '🔥'), (r'jupiter', '🪐'), (r'episode', '🎬')]
keys = list(starts)
CAPS = []
for n, (i, j) in enumerate(keys):
    s = sents[i][j]
    t0 = LEAD + starts[(i, j)]
    t1 = LEAD + (gapstart[keys[n + 1]] if n + 1 < len(keys) else speech_end)
    words, chunks, cur = s.split(), [], []
    for w in words:
        cur.append(w)
        if len(cur) >= 4 or (len(' '.join(cur)) >= 14 and len(cur) >= 2) or re.search(r'[,.:!?]$', w):
            chunks.append(cur); cur = []
    if cur:
        if chunks and len(cur) == 1: chunks[-1] += cur
        else: chunks.append(cur)
    tot = sum(len(' '.join(c)) for c in chunks); acc = 0
    for c in chunks:
        txt = ' '.join(c); a = t0 + (t1 - t0) * acc / tot; acc += len(txt); b = t0 + (t1 - t0) * acc / tot
        em = next((e for p, e in EMOJI if re.search(p, txt, re.I)), '')
        CAPS.append([round(a, 2), round(b + 0.15, 2), re.sub(r'[,.:]$', '', txt).replace('dot U.S', 'dot US').upper(), em])

OVERLAY_CSS = """
#zsplash{position:fixed;inset:0;z-index:9999;background:#000;display:flex;align-items:center;justify-content:center}
#zsplash img{width:88%;filter:drop-shadow(0 0 18px rgba(18,56,255,.85))}
#zcap{position:fixed;left:0;right:0;top:1340px;z-index:9000;display:flex;justify-content:center;pointer-events:none}
#zcap .b{display:inline-block;max-width:900px;padding:22px 30px 24px;background:rgba(10,7,28,.88);border:6px solid #9D7BFF;
 box-shadow:0 0 0 6px #0A071C,0 8px 0 6px rgba(0,0,0,.5);text-align:center;font:400 44px/1.4 'Press Start 2P',monospace;color:#F4F2FA}
#zcap .b:empty{display:none}
#zcap .e{font:60px/1 'Noto Color Emoji';margin-right:18px;vertical-align:-8px}
#zcap.pop{animation:none}
"""
OVERLAY_JS = """([caps, splash, logo, tl]) => {
 const st = document.createElement('style'); st.textContent = %s + (window.CAP_CSS || ''); document.head.appendChild(st);   // a show can bring its own caption style
 const sp = document.createElement('div'); sp.id = 'zsplash'; sp.innerHTML = '<img src="' + logo + '">'; document.body.appendChild(sp);
 const cp = document.createElement('div'); cp.id = 'zcap'; document.body.appendChild(cp);
 const img = sp.querySelector('img');
 window.__ov = t => {
  if (t < splash) {                                  // neon flicker on, slow push, fade out
   sp.style.display = 'flex';
   const on = t < 0.04 ? 0 : t < 0.10 ? 1 : t < 0.14 ? 0.3 : 1;          // quick neon flicker
   const out = t > splash - 0.2 ? Math.max(0, (splash - t) / 0.2) : 1;
   img.style.opacity = on; sp.style.opacity = out; img.style.transform = 'scale(' + (1 + 0.05 * t / splash) + ')';
  } else sp.style.display = 'none';
  const seg = tl.find(x => t >= x[0] && t < x[1]) || tl[tl.length - 1];
  if (seg[2] === 'bump') { cp.innerHTML = ''; return; }            // the bump card already shows the line, big
  const CT = window.CAP_TOP || {};                                     // a show can set its own caption heights
  cp.style.top = /promo|end/.test(seg[2]) ? (CT.low || '1560px') : (CT.main || '1340px');  // no dialog box on promo/end cards: sit lower
  const c = caps.find(c => t >= c[0] && t < c[1]);
  if (!c) { cp.innerHTML = ''; return; }
  const box = '<span class="b">' + (c[3] ? '<span class="e">' + c[3] + '</span>' : '') + c[2].replace(/&/g, '&amp;').replace(/</g, '&lt;') + '</span>';
  const k = Math.min(1, (t - c[0]) / 0.12);           // quick pop-in
  cp.style.transform = 'scale(' + (0.85 + 0.15 * k) + ')';
  cp.innerHTML = box;
 };
}""" % json.dumps(OVERLAY_CSS)

# ---- 4. frames ----
tmp = tempfile.mkdtemp(); N = int(round(V * fps)); url = 'file://' + html.replace(' ', '%20') + '?video=1&t=0'
async def worker(b, k):
    pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
    await pg.goto(url); await pg.wait_for_timeout(2500)
    await pg.evaluate('([tl, ln]) => { setTL(tl); window.LINES = ln; }', [TL, LINES])
    await pg.evaluate(OVERLAY_JS, [CAPS, SPLASH, logo, TL]); await pg.wait_for_timeout(600)
    for i in range(k, N, WORKERS):
        await pg.evaluate('t => { setT(t); __ov(t); }', i / fps)
        await pg.screenshot(path='%s/f%05d.jpg' % (tmp, i), type='jpeg', quality=92)
async def frames():
    async with async_playwright() as p:
        b = await p.chromium.launch(); await asyncio.gather(*[worker(b, k) for k in range(WORKERS)]); await b.close()
t0 = time.time(); asyncio.run(frames())

# ---- 5. mix + encode ----
d = int(LEAD * 1000)
fc = ('[1:a]aresample=44100,aformat=channel_layouts=stereo,atrim=0:{V},volume=0.8[m];'
      '[2:a]aresample=44100,aformat=channel_layouts=stereo,adelay={d}|{d},apad=whole_dur={V},asplit=2[vs][vm];'
      '[m][vs]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=350[duck];'
      '[duck][vm]amix=inputs=2:normalize=0:duration=first,afade=t=out:st={f}:d=2.5,loudnorm=I=-15:TP=-1.5:LRA=11[a]').format(V=V, d=d, f=V - 2.5)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(fps), '-i', tmp + '/f%05d.jpg', '-i', music, '-i', voice,
                '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
                '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-t', str(V), '-movflags', '+faststart', out], check=True)
shutil.rmtree(tmp)
print(json.dumps({'out': out, 'seconds': V, 'voice_s': round(D, 2), 'pauses_found': len(pauses), 'captions': len(CAPS),
                  'timeline': TL, 'render_s': round(time.time() - t0)}))
