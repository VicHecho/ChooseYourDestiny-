#!/usr/bin/env python3
"""Brain Slug News: one command per episode (2026-12-10).

  python3 tools/bsn/bsn_episode_20261210.py episode.json out.mp4

episode.json:
{
  "ep": 1, "date": "2026-12-10",
  "headline": "GOAT ELECTED HONORARY MAYOR",          # lower-third, short
  "art": "story-art.png", "art_credit": "",            # optional original art (fal.ai) behind the story card
  # (optional, off by default) "hook"/"clip": only our own or licensed footage,
  "script": ["Sentence one.", "Sentence two.", "..."],   # own-words summary; one caption per item
  "voice": "am_michael", "speed": 1.05,
  "kokoro": "/path/to/kokoro-v1.0.onnx", "voices": "/path/to/voices-v1.0.bin",   # optional, else BSN_KOKORO_DIR
  "music": null                                          # optional licensed bed; default = built-in original theme
}
Core format: opening -> anchor reads the story under a story card -> end card. No third-party clips.

Structure: opening (silhouette -> reveal, original sting) -> hook clip -> anchor desk with the news clip above
the host's head, mouth synced to the voice, captions, lower-third, ticker -> end card. 1080x1920, 30 fps, about -14 LUFS.
Needs: ffmpeg, pillow, numpy, soundfile, kokoro-onnx.
"""
import json, os, subprocess, sys, math, tempfile, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
ART = os.path.join(REPO, 'brand', 'brain-slug-news')
W, H, FPS, SR = 1080, 1920, 30, 48000
GOLD, RED, INK, DARK, NAVY = (255, 201, 40), (206, 32, 41), (255, 255, 255), (12, 14, 24), (18, 34, 74)
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', str(FPS)]


def font(bold, size):
    for p in (['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/Library/Fonts/Arial Bold.ttf', '/System/Library/Fonts/Supplemental/Arial Bold.ttf']
              if bold else ['/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', '/Library/Fonts/Arial.ttf', '/System/Library/Fonts/Supplemental/Arial.ttf']):
        if os.path.exists(p): return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)


def run(cmd): subprocess.run(cmd, check=True)


def probe_dur(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))


def outlined(d, xy, text, f, fill, stroke=6, anchor='mm'):
    d.text(xy, text, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0), anchor=anchor)


def wrap(text, f, maxw):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if f.getlength(t) <= maxw: cur = t
        else: lines.append(cur); cur = w
    return lines + ([cur] if cur else [])


# ---------------- art ----------------
def cover(im, w, h):
    s = max(w / im.width, h / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    return im.crop(((im.width - w) // 2, (im.height - h) // 2, (im.width - w) // 2 + w, (im.height - h) // 2 + h))


def host_frames():
    """closed = clean cutout; open = cutout with the open-mouth patch from the talking GIF (GIF sits 676 px lower)."""
    cut = Image.open(os.path.join(ART, 'host-desk-cutout.png')).convert('RGBA')
    g = Image.open(os.path.join(ART, 'bsn-talking.gif')); g.seek(1); op = g.convert('RGBA')
    box = (394, 1331, 448, 1356); patch = op.crop(box)
    opened = cut.copy(); opened.paste(patch, (box[0], box[1] - 676))
    bb = cut.getchannel('A').getbbox()  # figure + desk
    return cut.crop(bb), opened.crop(bb)


def studio_bg():
    # navy studio gradient with the blurred newsroom (its opaque part) behind the host
    g = np.linspace(0, 1, H)[:, None]
    top, bot = np.array([10, 18, 44]), np.array([4, 6, 14])
    arr = (top * (1 - g) + bot * g)[:, None, :].repeat(W, 1).astype(np.uint8)
    bg = Image.fromarray(arr, 'RGB')
    news = Image.open(os.path.join(ART, 'host-newsroom.png')).convert('RGBA')
    bb = news.getchannel('A').getbbox(); news = news.crop(bb)
    news = news.resize((W, round(news.height * W / news.width)), Image.LANCZOS).filter(ImageFilter.GaussianBlur(14))
    news = Image.blend(news, Image.new('RGBA', news.size, (10, 18, 44, 255)), 0.5)
    bg.paste(news, (0, 1690 - news.height), news)
    d = ImageDraw.Draw(bg); d.rectangle([0, 1612, W, H], fill=(4, 6, 14))
    return bg


def build_static():
    bg = studio_bg()
    closed, opened = host_frames()
    s = W / closed.width; hw, hh = W, round(closed.height * s)
    closed, opened = closed.resize((hw, hh), Image.LANCZOS), opened.resize((hw, hh), Image.LANCZOS)
    hy = 1690 - hh  # desk bottom at y=1690
    word = Image.open(os.path.join(ART, 'bsn-logo-wordmark.png')).convert('RGBA'); word = word.resize((640, round(word.height * 640 / word.width)), Image.LANCZOS)
    frames = []
    for host in (closed, opened):
        im = bg.copy(); d = ImageDraw.Draw(im)
        im.paste(host, (0, hy), host)
        # clip window frame (clip is overlaid by ffmpeg at 60,150 960x540)
        d.rectangle([50, 140, 1030, 700], fill=(0, 0, 0), outline=GOLD, width=6)
        d.rectangle([50, 96, 260, 140], fill=RED); d.text((155, 118), 'LIVE', font=font(True, 30), fill=INK, anchor='mm')
        im.paste(word, ((W - word.width) // 2, 20), word)
        frames.append(im)
    return frames


def lower_third(im, headline):
    d = ImageDraw.Draw(im)
    d.rectangle([0, 1470, W, 1560], fill=NAVY); d.rectangle([0, 1470, 230, 1560], fill=RED)
    d.text((115, 1515), 'BREAKING', font=font(True, 34), fill=INK, anchor='mm')
    f = font(True, 46)
    while f.getlength(headline) > W - 280 and f.size > 26: f = font(True, f.size - 2)
    d.text((255, 1515), headline, font=f, fill=INK, anchor='lm')


def ticker(im, t, text):
    d = ImageDraw.Draw(im); d.rectangle([0, 1560, W, 1612], fill=(0, 0, 0))
    f = font(True, 30); unit = text + '   ●   '; uw = f.getlength(unit); x = -((t * 160) % uw)
    while x < W: d.text((x, 1586), unit, font=f, fill=GOLD, anchor='lm'); x += uw


def caption(im, text):
    if not text: return
    d = ImageDraw.Draw(im); f = font(True, 58)
    lines = wrap(text, f, 940)[-2:]
    y = 1420 - len(lines) * 72
    for ln in lines: outlined(d, (W // 2, y), ln, f, INK, stroke=7); y += 72


def credit(im, text):
    if text: ImageDraw.Draw(im).text((1030, 712), text, font=font(False, 26), fill=(220, 220, 220), anchor='ra')


# ---------------- audio ----------------
def tts(script, voice, speed, kpath, vpath, work):
    from kokoro_onnx import Kokoro
    import soundfile as sf
    k = Kokoro(kpath, vpath); lang = 'en-gb' if voice.startswith('b') else 'en-us'
    parts, spans, t = [], [], 0.6
    gap = np.zeros(int(0.28 * SR), dtype=np.float32)
    parts.append(np.zeros(int(0.6 * SR), dtype=np.float32))
    for line in script:
        a, sr = k.create(line, voice=voice, speed=speed, lang=lang)
        if sr != SR:
            x = np.linspace(0, len(a) - 1, int(len(a) * SR / sr)); a = np.interp(x, np.arange(len(a)), a).astype(np.float32)
        words = line.split(); chunks = [' '.join(words[i:i + 8]) for i in range(0, len(words), 8)]
        if len(chunks) > 1 and len(chunks[-1].split()) < 3: last = chunks.pop(); chunks[-1] += ' ' + last
        tot = sum(len(c) for c in chunks); dt = len(a) / SR; c0 = t
        for ch in chunks:
            spans.append((c0, c0 + dt * len(ch) / tot, ch)); c0 += dt * len(ch) / tot
        parts += [a, gap]; t += len(a) / SR + len(gap) / SR
    parts.append(np.zeros(int(0.5 * SR), dtype=np.float32))
    v = np.concatenate(parts); v = v / (np.abs(v).max() + 1e-9) * 0.9
    sf.write(os.path.join(work, 'voice.wav'), v, SR)
    return v, spans


def mouth_track(v, n):
    """open/closed per frame from voice loudness, with a short hold so the mouth doesn't flicker."""
    hop = SR // FPS; env = np.array([np.sqrt(np.mean(v[i * hop:(i + 1) * hop] ** 2)) if i * hop < len(v) else 0 for i in range(n)])
    thr = max(0.02, np.percentile(env[env > 0.005], 35) if (env > 0.005).any() else 0.02)
    st, hold, cur = [], 0, 0
    for i, e in enumerate(env):
        want = 1 if e > thr else 0
        if want != cur and hold <= 0: cur, hold = want, 3   # min 3 frames (100 ms) per state
        elif cur == 1 and hold <= 0 and i % 5 == 4: cur, hold = 0, 1  # brief closures while talking
        st.append(cur); hold -= 1
    return st


def theme(dur, seed=3):
    """Original news-theme bed: driving 120 BPM pulse, minor brass-like stabs, timpani on the 1."""
    n = int(dur * SR); t = np.arange(n) / SR; out = np.zeros(n); B = 0.5
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    chords = [[57, 60, 64], [53, 57, 60], [55, 59, 62], [52, 56, 59]]  # Am F G E
    for b in range(int(dur / B) + 1):
        i0 = int(b * B * SR)
        if i0 >= n: break
        c = chords[(b // 4) % 4]
        # pulse (8ths) on the root an octave down
        for half in (0, 1):
            j = i0 + int(half * B / 2 * SR); L = int(0.18 * SR)
            if j + L < n:
                tt = np.arange(L) / SR; f = hz(c[0] - 12)
                out[j:j + L] += 0.18 * np.sign(np.sin(2 * np.pi * f * tt)) * np.exp(-tt * 14) * 0.5
        if b % 4 == 0:  # stab chord + timpani
            L = int(0.6 * SR)
            if i0 + L < n:
                tt = np.arange(L) / SR; e = np.exp(-tt * 5)
                s = sum(np.sin(2 * np.pi * hz(m) * tt) + 0.5 * np.sin(2 * np.pi * 2 * hz(m) * tt) + 0.25 * np.sin(2 * np.pi * 3 * hz(m) * tt) for m in c)
                out[i0:i0 + L] += 0.10 * s * e
                fr = hz(c[0] - 24) * (1 + 0.6 * np.exp(-tt * 20)); ph = 2 * np.pi * np.cumsum(fr) / SR
                out[i0:i0 + L] += 0.35 * np.sin(ph) * np.exp(-tt * 6)
        if b % 2 == 1:  # tick
            L = int(0.03 * SR)
            if i0 + L < n: out[i0:i0 + L] += 0.05 * np.random.default_rng(b).standard_normal(L) * np.exp(-np.arange(L) / (0.006 * SR))
    return out / (np.abs(out).max() + 1e-9) * 0.8


def sting(dur=3.6):
    n = int(dur * SR); t = np.arange(n) / SR; out = np.zeros(n)
    sweep = np.sin(2 * np.pi * np.cumsum(200 + 1400 * (t / 2.2) ** 2) / SR) * np.clip(t / 2.2, 0, 1) * (t < 2.2)
    out += 0.25 * sweep
    i = int(2.2 * SR); L = n - i; tt = np.arange(L) / SR
    for m in (69, 73, 76, 81): out[i:] += 0.14 * np.sin(2 * np.pi * 440 * 2 ** ((m - 69) / 12) * tt) * np.exp(-tt * 1.6)
    out[i:i + int(0.05 * SR)] += 0.4 * np.random.default_rng(1).standard_normal(int(0.05 * SR)) * np.linspace(1, 0, int(0.05 * SR))
    return out / (np.abs(out).max() + 1e-9) * 0.85


def write_wav(path, x):
    import soundfile as sf
    if x.ndim == 1: x = np.stack([x, x], 1)
    sf.write(path, x.astype(np.float32), SR)


# ---------------- video segments ----------------
def pipe(out, n, draw, audio=None, extra_inputs=(), fc=None):
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-']
    for x in extra_inputs: cmd += x
    if audio: cmd += ['-i', audio]
    if fc: cmd += ['-filter_complex', fc, '-map', '[v]']
    else: cmd += ['-map', '0:v']
    if audio: cmd += ['-map', f'{1 + len(extra_inputs)}:a', '-c:a', 'aac', '-b:a', '192k', '-ar', str(SR), '-ac', '2']
    tmp = out[:-4] + '.part.mp4'; cmd += ENC + ['-shortest' if audio else '-an', tmp]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(draw(i).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, out)


def opening(work):
    """Who's-that-slug intro: original Web Audio cue (brain-slug-news/audio/bsn-intro-cue-*.html) under the silhouette,
    flash + host reveal on the unresolved chord, studio-audience chant "It's BRAIN! SLUG! NEWS!" with word pops."""
    import soundfile as sf
    AUD = os.path.join(REPO, 'brain-slug-news', 'audio')
    cue, sr = sf.read(os.path.join(AUD, 'bsn-intro-cue-20261210.wav'))
    chant, _ = sf.read(os.path.join(AUD, 'bsn-crowd-chant-20261210.wav'))
    on = json.load(open(os.path.join(AUD, 'bsn-crowd-chant-20261210-onsets.json')))
    REVEAL = 8.5115
    mix = np.zeros((max(len(cue), int(REVEAL * sr) + len(chant)), 2)); mix[:len(cue)] += cue
    i = int(REVEAL * sr); mix[i:i + len(chant)] += chant * 0.95; mix /= np.abs(mix).max() / 0.9
    write_wav(os.path.join(work, 'sting.wav'), mix)
    dur = len(mix) / SR; n = int(dur * FPS)
    burst = cover(Image.open(os.path.join(ART, 'opening-burst-bg.jpg')).convert('RGB'), W, H)
    from psd_tools import PSDImage
    p = PSDImage.open(os.path.join(ART, 'brainslugopening.psd'))
    sil = [l for l in p.descendants() if l.name == 'brainslugnewlogo'][0].composite().convert('RGBA')
    sil = sil.resize((900, round(sil.height * 900 / sil.width)), Image.LANCZOS)
    word = Image.open(os.path.join(ART, 'bsn-logo-wordmark.png')).convert('RGBA'); word = word.resize((1000, round(word.height * 1000 / word.width)), Image.LANCZOS)
    host = host_frames()[0]; host = host.resize((760, round(host.height * 760 / host.width)), Image.LANCZOS)
    fb = font(True, 78); pops = [(REVEAL + o, w.upper().replace("'S!", "'S")) for w, o in zip(on['words'], on['onsets'])]

    def draw(i):
        t = i / FPS; im = burst.copy(); d = ImageDraw.Draw(im)
        if t < REVEAL:
            bounce = 0.94 + 0.04 * abs(math.sin(t * math.pi * 156 / 60))      # bobs on the beat
            s = sil.resize((round(sil.width * bounce), round(sil.height * bounce)))
            im.paste(s, ((W - s.width) // 2, 560 + (sil.height - s.height) // 2), s)
            outlined(d, (W // 2, 330), "WHO'S THAT SLUG?", fb, GOLD, stroke=9)
            return im
        if t < REVEAL + 0.12: return Image.new('RGB', (W, H), (255, 255, 255))
        im.paste(host, ((W - host.width) // 2, 760), host)
        plate = Image.new('RGBA', (word.width + 60, word.height + 50), (8, 10, 22, 215))
        im.paste(plate, ((W - plate.width) // 2, 560 - 25), plate); im.paste(word, ((W - word.width) // 2, 560), word)
        cur = [w for ts, w in pops if t >= ts]
        if cur:
            k = len(cur) - 1; age = t - pops[k][0]; sc = 1.0 + 0.35 * max(0, 1 - age / 0.18)
            outlined(d, (W // 2, 330), cur[-1], font(True, int(120 * sc)), GOLD if k % 2 else INK, stroke=11)
        return im
    out = os.path.join(work, 's1-open.mp4'); pipe(out, n, draw, audio=os.path.join(work, 'sting.wav')); return out


def placeholder(label, dur, w, h, work, name):
    path = os.path.join(work, name)
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'testsrc2=s={w}x{h}:r={FPS}:d={dur}', '-f', 'lavfi', '-i', f'anullsrc=r={SR}:cl=stereo',
         '-vf', f"drawbox=x=0:y=ih/2-60:w=iw:h=120:color=black@0.7:t=fill,drawtext=text='{label}':fontcolor=white:fontsize={max(28, w // 22)}:x=(w-tw)/2:y=(h-th)/2",
         '-t', str(dur), '-shortest'] + ENC + ['-c:a', 'aac', path])
    return path


def story_card(ep, work, dur):
    """Original visual for the window above the host: optional art (fal.ai, our own) + headline card, slow push-in."""
    cw, ch = 960, 540
    art = ep.get('art')
    if art and os.path.exists(art):
        base = cover(Image.open(art).convert('RGB'), cw, ch)
        base = Image.blend(base, Image.new('RGB', (cw, ch), (0, 0, 0)), 0.35)
    else:
        g = np.linspace(0, 1, ch)[:, None]; arr = (np.array([30, 12, 60]) * (1 - g) + np.array([120, 20, 40]) * g)[:, None, :].repeat(cw, 1)
        base = Image.fromarray(arr.astype(np.uint8), 'RGB'); d0 = ImageDraw.Draw(base)
        for i in range(0, cw + ch, 46): d0.line([(i, 0), (i - ch, ch)], fill=(255, 255, 255), width=2)
        base = Image.blend(base, Image.fromarray(arr.astype(np.uint8), 'RGB'), 0.88)
    d = ImageDraw.Draw(base)
    d.rectangle([0, 0, cw, 64], fill=(0, 0, 0)); d.text((70, 32), ep.get('kicker', 'TONIGHT'), font=font(True, 34), fill=GOLD, anchor='lm')
    d.text((cw - 70, 32), ep.get('date', ''), font=font(False, 28), fill=INK, anchor='rm')
    f = font(True, 70); lines = wrap(ep.get('headline', '').upper(), f, cw - 80)
    while len(lines) > 3 and f.size > 40: f = font(True, f.size - 6); lines = wrap(ep.get('headline', '').upper(), f, cw - 80)
    y = 300 - len(lines) * f.size * 0.6
    for ln in lines: outlined(d, (cw // 2, y), ln, f, INK, stroke=5); y += f.size * 1.2
    if ep.get('art_credit'): d.text((cw - 16, ch - 14), ep['art_credit'], font=font(False, 22), fill=(220, 220, 220), anchor='rb')
    big = base.resize((int(cw * 1.08), int(ch * 1.08)), Image.LANCZOS); p = os.path.join(work, 'card.png'); big.save(p)
    out = os.path.join(work, 'card.mp4')
    run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', str(FPS), '-i', p, '-vf',
         f"zoompan=z='min(1+0.0006*on,1.08)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={cw}x{ch}:fps={FPS},format=yuv420p",
         '-t', '%.2f' % (dur + 0.5)] + ENC + ['-an', out])
    return out


def hook_seg(ep, work):
    h = ep.get('hook') or {}; dur = float(h.get('dur', 6))
    src = h.get('file')
    if not src or not os.path.exists(src): src = placeholder('VIRAL HOOK CLIP GOES HERE', dur, 1080, 1080, work, 'ph-hook.mp4'); start = 0
    else: start = float(h.get('start', 0))
    out = os.path.join(work, 's2-hook.mp4'); tmp = out[:-4] + '.part.mp4'
    cred = (h.get('credit') or '').replace("'", "’").replace(':', '\\:')
    fc = (f"[0:v]fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:2,eq=brightness=-0.25[bg];"
          f"[0:v]fps={FPS},scale={W}:{H}:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,"
          f"drawtext=text='{cred}':fontcolor=white:fontsize=30:x=w-tw-40:y=h-430:box=1:boxcolor=black@0.5:boxborderw=10,format=yuv420p[v]")
    has_audio = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout.strip()
    cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', str(start), '-t', str(dur), '-i', src]
    if not has_audio: cmd += ['-f', 'lavfi', '-t', str(dur), '-i', f'anullsrc=r={SR}:cl=stereo']
    cmd += ['-filter_complex', fc, '-map', '[v]', '-map', '0:a' if has_audio else '1:a', '-af', 'afade=t=out:st=%.2f:d=0.4' % (dur - 0.4)] + ENC + ['-c:a', 'aac', '-ar', str(SR), '-ac', '2', '-t', str(dur), tmp]
    run(cmd); os.replace(tmp, out); return out


def anchor_seg(ep, work, statics):
    kdir = os.environ.get('BSN_KOKORO_DIR', os.path.expanduser('~/.bsn'))
    v, spans = tts(ep['script'], ep.get('voice', 'am_michael'), float(ep.get('speed', 1.05)),
                   ep.get('kokoro') or os.path.join(kdir, 'kokoro-v1.0.onnx'), ep.get('voices') or os.path.join(kdir, 'voices-v1.0.bin'), work)
    dur = len(v) / SR; n = int(dur * FPS)
    bed = theme(dur) if not ep.get('music') else None
    if bed is not None:
        env = np.array([np.sqrt(np.mean(v[max(0, i - 2400):i + 2400] ** 2)) for i in range(0, len(v), 480)])
        duck = np.interp(np.arange(len(v)), np.arange(0, len(v), 480), np.where(env > 0.01, 0.16, 0.4))
        mix = v * 1.0 + bed[:len(v)] * duck
        write_wav(os.path.join(work, 'anchor-mix.wav'), mix / (np.abs(mix).max() + 1e-9) * 0.9)
    mouth = mouth_track(v, n)
    c = ep.get('clip') or {}; src = c.get('file')
    if not src or not os.path.exists(src): src = story_card(ep, work, dur); start = 0; c = {}
    else: start = float(c.get('start', 0))
    head = ep.get('headline', 'BRAIN SLUG NEWS').upper(); tick = ep.get('ticker', 'BRAIN SLUG NEWS · WEIRD NEWS DAILY · CHOOSEYOURDESTINY.US')

    def draw(i):
        t = i / FPS; im = statics[mouth[i] if i < len(mouth) else 0].copy()
        lower_third(im, head); ticker(im, t, tick); credit(im, c.get('credit', ''))
        cap = next((s[2] for s in spans if s[0] - 0.05 <= t < s[1] + 0.12), '')
        caption(im, cap); return im
    out = os.path.join(work, 's3-anchor.mp4')
    fc = (f"[1:v]fps={FPS},scale=960:540:force_original_aspect_ratio=increase,crop=960:540,setpts=PTS-STARTPTS[cl];"
          f"[0:v][cl]overlay=60:150:shortest=0:eof_action=repeat,format=yuv420p[v]")
    pipe(out, n, draw, audio=os.path.join(work, 'anchor-mix.wav'), extra_inputs=[['-stream_loop', '-1', '-ss', str(start), '-i', src]], fc=fc)
    return out, dur


def end_seg(work):
    word = Image.open(os.path.join(ART, 'bsn-logo-wordmark.png')).convert('RGBA'); word = word.resize((960, round(word.height * 960 / word.width)), Image.LANCZOS)
    bg = studio_bg().filter(ImageFilter.GaussianBlur(6))
    im = bg.copy(); d = ImageDraw.Draw(im); im.paste(word, ((W - word.width) // 2, 520), word)
    outlined(d, (W // 2, 820), 'WEIRD NEWS. DAILY.', font(True, 64), INK)
    outlined(d, (W // 2, 960), 'chooseyourdestiny.us', font(True, 58), GOLD)
    outlined(d, (W // 2, 1080), 'Follow for more', font(False, 46), INK, stroke=5)
    write_wav(os.path.join(work, 'end.wav'), theme(4.0) * np.linspace(1, 0, int(4.0 * SR)) * 0.6)
    out = os.path.join(work, 's4-end.mp4'); pipe(out, 4 * FPS, lambda i: im, audio=os.path.join(work, 'end.wav')); return out


def main():
    ep = json.load(open(sys.argv[1])); out = os.path.abspath(sys.argv[2])
    base = os.path.dirname(os.path.abspath(sys.argv[1]))
    for k in ('hook', 'clip'):
        if ep.get(k) and ep[k].get('file') and not os.path.isabs(ep[k]['file']): ep[k]['file'] = os.path.join(base, ep[k]['file'])
    work = tempfile.mkdtemp(prefix='bsn-')
    statics = build_static()
    h = ep.get('hook') or {}
    segs = [opening(work)] + ([hook_seg(ep, work)] if h.get('file') and os.path.exists(h['file']) else [])
    a, dur = anchor_seg(ep, work, statics); segs += [a, end_seg(work)]
    lst = os.path.join(work, 'list.txt'); open(lst, 'w').write(''.join(f"file '{s}'\n" for s in segs))
    joined = os.path.join(work, 'joined.mp4')
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c:v', 'copy', '-c:a', 'aac', '-ar', str(SR), joined])
    tmp = out[:-4] + '.part.mp4'
    run(['ffmpeg', '-v', 'error', '-y', '-i', joined, '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '192k', '-ar', str(SR), '-movflags', '+faststart', tmp])
    os.replace(tmp, out)
    # cover = anchor frame with the headline
    cov = statics[1].copy(); lower_third(cov, ep.get('headline', 'BRAIN SLUG NEWS').upper()); cov.save(out[:-4] + '-cover.jpg', quality=92)
    print('done', out, 'length %.1f s' % probe_dur(out))


if __name__ == '__main__':
    main()
