"""Hashish long-form YouTube compilation (16:9) from the vertical Earthy Provisions episodes (2026-12-20).
Same as holly_longform_20261219.py. Usage: python3 hashish_longform_20261220.py <src_dir> <work_dir> <out.mp4> [episodes, e.g. 1,2,3,4,5,6,7]
<src_dir> holds the episode finals + voice wavs from the renders branch (earthy-provisions-[hashish-]epN-final-*.mp4 / -voice-*.wav).
Each episode is cut right after its "Hashish. One of the Earth's provisions." line ("That's hashish..." in Ep 7), so the
wallpaper plug and end screen don't repeat. Writes <out>.mp4, <out>-chapters.txt and <out>-thumb.jpg.
PREP=1 builds the clips of the episodes already rendered and skips the join; run again with REUSE=1 once all seven exist.
"""
import glob, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
SRC, WORK, OUT = sys.argv[1:4]
EPS = [int(x) for x in (sys.argv[4] if len(sys.argv) > 4 else '1,2,3,4,5,6,7').split(',')]
WORK = os.path.abspath(WORK); os.makedirs(WORK, exist_ok=True)
W, H, FPS = 1920, 1080, 30
TITLES = {1: 'The Royal Road', 2: 'Meet the Plant', 3: 'The Old World', 4: 'Angola to Rio',
          5: 'The Planets', 6: 'The Hashish Eaters', 7: 'Toledo, 1875'}
LATIN = 'Cannabis sativa'
# Cut = right after "Hashish. One of the Earth's provisions." The TTS line is the same audio in every episode, so it is
# found in each voice wav by correlation with a reference copy of the line (as in the Holly build: 0.97-1.0 on Holly).
# There is no reference before Choosebot voices Ep 1, so the first run cuts it out of Ep 1's own voice: Ep 1 ends
# "...Hashish. One of the Earth's provisions. | Grab the free hemp wallpapers. | Next time: meet the plant.", three short
# paragraphs. The first speech run near its end that the other episodes repeat word for word is the line (the next one
# is the wallpaper line). Checked on the Holly voices (2026-12-20): it finds the line in Ep 1, and the cuts land within
# 0.01 s of the Holly build's for Eps 1-6.
# Override with CUTS="6:101.2,7:99.0" (video seconds) if a check shows a miss, or REF=<wav> to use another reference.
REF = os.environ.get('REF') or os.path.join(HERE, 'hashish-provisions-line-ref-20261222.wav')
LEAD = 0.75
CUT = {}
CUT.update({int(a): float(b) for a, b in (x.split(':') for x in os.environ.get('CUTS', '').split(',') if x)})
TEAL, GREY, NAVY, WHITE, DARK = (0, 128, 128), (192, 192, 192), (0, 0, 128), (255, 255, 255), (12, 18, 16)
THEME = os.path.join(REPO, 'earthy-provisions', 'pilot-turquoise-20261204', 'earthy-provisions-theme-20261204.m4a')
ART = os.path.join(REPO, 'earthy-provisions', 'plants', 'hashish', 'art', 'hashish-th-cutout-20261220.png')
DJB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
DJ = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', str(FPS)]
AENC = ['-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2']
F = lambda p, s: ImageFont.truetype(p, s)


def run(cmd):
    subprocess.run(cmd, check=True)


def window(d, box, title):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=GREY)
    d.line([x0, y0, x1, y0], fill=WHITE, width=3); d.line([x0, y0, x0, y1], fill=WHITE, width=3)
    d.line([x0, y1, x1, y1], fill=(64, 64, 64), width=3); d.line([x1, y0, x1, y1], fill=(64, 64, 64), width=3)
    d.rectangle([x0 + 6, y0 + 6, x1 - 6, y0 + 46], fill=NAVY)
    d.text((x0 + 18, y0 + 12), title, font=F(DJB, 24), fill=WHITE)


def pcm8k(path):
    import numpy as np
    out = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', '8000', '-f', 's16le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(out, np.int16).astype(np.float32)


def find(ep, kind):
    g = glob.glob(os.path.join(SRC, 'earthy-provisions-ep%d-%s-*' % (ep, kind))) + glob.glob(os.path.join(SRC, 'earthy-provisions-hashish-ep%d-%s-*' % (ep, kind)))
    return sorted(g)[0] if g else None


def match(x, ref, tail=40):
    """Best normalized match of ref in the last `tail` seconds of x (8 kHz). Returns (score, end of the match in s)."""
    import numpy as np
    st = max(0, len(x) - int(tail * 8000)); seg = x[st:]
    if len(seg) <= len(ref):
        return 0.0, 0.0
    n = 1 << (len(seg) + len(ref)).bit_length()
    c = np.fft.irfft(np.fft.rfft(seg, n) * np.conj(np.fft.rfft(ref, n)), n)[:len(seg) - len(ref) + 1]
    e = np.concatenate([[0.0], np.cumsum(seg.astype(np.float64) ** 2)])
    norm = np.sqrt(np.maximum(e[len(ref):] - e[:-len(ref)], 0)) * np.linalg.norm(ref) + 1e-9
    r = c / norm; k = int(np.argmax(r))
    return float(r[k]), (st + k + len(ref)) / 8000.0


def make_ref():
    """Cut the provisions line out of Ep 1's voice (see the note at REF) and save it as the reference.
    With other episodes rendered, the line is the first speech run near the end of Ep 1 that the others repeat
    word for word (the next one is the wallpaper line); with none, it falls back to the breath rule."""
    import re as _re
    wav = find(1, 'voice')
    if not wav:
        sys.exit('no reference line and no Ep 1 voice to make one from: pass REF or CUTS')
    log = subprocess.run(['ffmpeg', '-i', wav, '-af', 'silencedetect=noise=-35dB:d=0.25', '-f', 'null', '-'], capture_output=True, text=True).stderr
    ss = [float(x) for x in _re.findall(r'silence_start: ([\d.]+)', log)]; se = [float(x) for x in _re.findall(r'silence_end: ([\d.]+)', log)]
    x1 = pcm8k(wav); D = len(x1) / 8000.0
    runs, prev = [], 0.0
    for a, b in zip(ss, se):
        if a > prev:
            runs.append((prev, a))
        prev = b
    if prev < D - 0.1:
        runs.append((prev, D))
    others = [pcm8k(w) for w in (find(e, 'voice') for e in range(2, 7)) if w][:3]
    pick = None
    if others:
        for a, b in [r for r in runs if r[1] > D - 30 and 0.9 <= r[1] - r[0] <= 4.5]:
            ref = x1[int(a * 8000):int(b * 8000)]
            score = min(match(y, ref)[0] for y in others)
            print('  Ep 1 %.2f-%.2f s: repeated in the other episodes at %.3f' % (a, b, score))
            if score >= 0.9:
                pick = (a, b)
                break
        if not pick:
            print('no repeated line found at the end of Ep 1; using the breath rule')
    if not pick:
        br = [(a, b) for a, b in zip(ss, se) if b - a >= 0.9]
        if len(br) < 3:
            sys.exit('could not find the paragraph breaks in Ep 1: pass REF or CUTS')
        pick = (br[-3][1], br[-2][0])
    a, b = pick
    if not 0.9 <= b - a < 4.5:
        sys.exit('Ep 1 provisions line looks wrong (%.2f s long): pass REF or CUTS' % (b - a))
    out = os.path.join(WORK, 'hashish-provisions-line-ref.wav')
    run(['ffmpeg', '-v', 'error', '-y', '-i', wav, '-ss', '%.3f' % a, '-to', '%.3f' % b, '-ac', '1', out])
    print('reference line cut from Ep 1: %.2f-%.2f s (%.2f s) -> %s' % (a, b, b - a, out))
    return out


def cut_point(ep):
    global REF
    if ep in CUT:
        return CUT[ep]
    if not os.path.exists(REF):
        REF = make_ref()
    score, end = match(pcm8k(find(ep, 'voice')), pcm8k(REF))
    print('ep%d provisions line ends at %.2f s in the voice (match %.3f) -> cut %.2f s' % (ep, end, score, LEAD + end + 0.7))
    if score < 0.75 or (score < 0.9 and ep != 7):  # Ep 7 says "That's hashish. One of..." so it matches a little lower
        sys.exit('ep%d: provisions line not found (match %.3f); check and pass CUTS' % (ep, score))
    return LEAD + end + 0.7


def panel(ep, n):
    """Transparent overlay: left info window, right chapter list (the episode plays in the centre 608 px)."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    window(d, (40, 60, 620, 470), 'HASHISH.TXT')
    d.text((70, 130), 'EARTHY PROVISIONS', font=F(DJB, 40), fill=NAVY)
    d.text((70, 190), 'File %d of %d' % (n, len(EPS)), font=F(DJ, 30), fill=DARK)
    title = TITLES[ep]
    d.text((70, 240), title, font=F(DJB, 50 if len(title) < 14 else 40), fill=DARK)
    d.text((70, 330), LATIN, font=F(DJ, 26), fill=(40, 40, 40))
    d.text((70, 380), 'chooseyourdestiny.us', font=F(MONO, 26), fill=NAVY)
    window(d, (1300, 60, 1880, 120 + 62 * len(EPS) + 40), 'FILES')
    for i, e in enumerate(EPS):
        y = 130 + i * 62
        on = e == ep
        if on:
            d.rectangle([1316, y - 6, 1864, y + 46], fill=NAVY)
        d.text((1334, y), '%d  %s' % (i + 1, TITLES[e]), font=F(DJB if on else DJ, 30), fill=WHITE if on else DARK)
    return im


def card(lines, sub, path):
    im = Image.new('RGB', (W, H), TEAL); d = ImageDraw.Draw(im)
    window(d, (260, 160, 1660, 920), 'C:\\PROVISIONS\\HERBS')
    art = Image.open(ART).convert('RGBA'); art.thumbnail((620, 620))
    im.paste(art, (300, 230 + (620 - art.height) // 2), art)
    y = 300
    room = 1660 - 40 - 960  # text column inside the window

    def fit(path, size, text):
        while size > 18 and d.textlength(text, font=F(path, size)) > room:
            size -= 2
        return F(path, size)
    for i, t in enumerate(lines):
        f = fit(DJB, 76 if i == 0 else 60, t)
        d.text((960, y), t, font=f, fill=NAVY if i == 0 else DARK); y += 96
    d.text((960, y + 30), sub, font=fit(DJ, 34, sub), fill=(40, 40, 40))
    d.rectangle([0, H - 56, W, H], fill=GREY); d.text((24, H - 46), 'Start   ·   EARTHY_PROVISIONS.EXE', font=F(DJB, 28), fill=DARK)
    im.save(path, quality=92)


def card_clip(img, dur, out, music_from=0.0):
    run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', img, '-ss', str(music_from), '-i', THEME,
         '-vf', 'format=yuv420p,loop=-1:1,trim=duration=%.2f,fade=t=in:d=0.5,fade=t=out:st=%.2f:d=0.5' % (dur, dur - 0.5),
         '-af', 'atrim=0:%.2f,afade=t=in:d=0.5,afade=t=out:st=%.2f:d=0.8,volume=0.6' % (dur, dur - 0.8),
         '-map', '0:v', '-map', '1:a'] + ENC + AENC + ['-t', '%.2f' % dur, out])


def ep_clip(ep, n, out):
    if os.environ.get('REUSE') and os.path.exists(out):  # rebuild cards/join only
        return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out],
                                    capture_output=True, text=True).stdout)
    src = find(ep, 'final')
    end = cut_point(ep)
    pan = os.path.join(WORK, 'panel%d.png' % ep); panel(ep, n).save(pan)
    fc = ('[0:v]fps=%d,scale=%d:-2,crop=%d:%d,boxblur=40:2,eq=brightness=-0.28:saturation=0.8[bg];'
          '[0:v]fps=%d,scale=-2:%d[fg];[bg][fg]overlay=(W-w)/2:0[v1];[v1][1:v]overlay=0:0,'
          'fade=t=in:d=0.4,fade=t=out:st=%.2f:d=0.6,format=yuv420p[v]') % (FPS, W, W, H, FPS, H, end - 0.6)
    run(['ffmpeg', '-v', 'error', '-y', '-t', '%.2f' % end, '-i', src, '-i', pan, '-filter_complex', fc,
         '-map', '[v]', '-map', '0:a', '-af', 'afade=t=out:st=%.2f:d=0.6' % (end - 0.6)] + ENC + AENC + [out])
    return end


segs, chapters, t = [], [], 0.0
intro = os.path.join(WORK, 'intro.jpg')
card(['HASHISH', 'All %d files' % len(EPS)], 'Earthy Provisions · the full series', intro)
segs.append(os.path.join(WORK, 's00.mp4')); card_clip(intro, 6, segs[-1]); chapters.append((0.0, 'Intro')); t += 6
PREP = os.environ.get('PREP')  # PREP=1: build the episode clips that already have a render, skip the rest and the join (run again with REUSE=1 when all exist)
for n, ep in enumerate(EPS, 1):
    if PREP and not find(ep, 'final'):
        print('ep%d not rendered yet: skipped (PREP)' % ep); continue
    cimg = os.path.join(WORK, 'card%d.jpg' % ep)
    card(['FILE %d' % n, TITLES[ep]], 'Hashish · ' + LATIN, cimg)
    segs.append(os.path.join(WORK, 'c%02d.mp4' % n)); card_clip(cimg, 3, segs[-1], music_from=6 + n * 3)
    chapters.append((t, '%d · %s' % (n, TITLES[ep]))); t += 3
    segs.append(os.path.join(WORK, 'e%02d.mp4' % n)); t += ep_clip(ep, n, segs[-1])
if PREP:
    print('PREP done: episode clips are in', WORK); sys.exit(0)
outro = os.path.join(WORK, 'outro.jpg')
card(["That's hashish.", "One of the Earth's provisions."], 'New Earthy Provisions daily · chooseyourdestiny.us', outro)
segs.append(os.path.join(WORK, 's99.mp4')); card_clip(outro, 8, segs[-1], music_from=40); chapters.append((t, 'Outro'))
lst = os.path.join(WORK, 'list.txt')
open(lst, 'w').write(''.join("file '%s'\n" % s for s in segs))
# re-encode the join so every segment's timestamps line up exactly
run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst] + ENC + AENC +
    ['-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-movflags', '+faststart', OUT])
fmt = lambda s: '%d:%02d' % (int(s) // 60, int(s) % 60)
open(OUT[:-4] + '-chapters.txt', 'w').write('\n'.join('%s %s' % (fmt(a), b) for a, b in chapters) + '\n')
thumb = Image.open(intro).resize((1280, 720), Image.LANCZOS); thumb.save(OUT[:-4] + '-thumb.jpg', quality=92)
print('done', OUT, 'length %.1f s' % t)
