#!/usr/bin/env python3
"""Shorts -> long-form compiler.

Joins a run of vertical (9x16) episodes into one 16:9 YouTube video: each episode plays centred
over a blurred copy of itself, with an info panel and a chapter list beside it, a title card before
each episode, an intro and an outro, loudness-normalised, plus a chapters list and a thumbnail.

Usage:
  python3 compile.py plan.json out.mp4

plan.json:
{
  "series": "MY SERIES",                 // big title on cards
  "subtitle": "The full collection",     // intro card line
  "outro": ["That's the series.", "Thanks for watching."],
  "footer": "yoursite.com",              // shown on panels and outro
  "music": "theme.m4a",                  // optional: bed for cards (licensed)
  "art": "cover-art.png",                // optional: transparent PNG on cards
  "accent": [0, 128, 128],               // card background colour
  "episodes": [
    {"file": "ep1.mp4", "title": "Meet the Tree", "end": null},
    {"file": "ep2.mp4", "title": "Smoke", "end": "auto2"}
  ]
}
"end": null plays the whole episode; a number (seconds) cuts there; "autoN" cuts N pauses before the
end, found with silencedetect (use it to drop a repeated end screen or sign-off from every episode).
Writes out.mp4, out-chapters.txt (paste into the YouTube description) and out-thumb.jpg.
Needs: ffmpeg, pillow. Fonts: DejaVu (Linux) or pass "font"/"font_bold" paths in plan.json.
"""
import json, os, re, subprocess, sys, glob, tempfile
from PIL import Image, ImageDraw, ImageFont

plan = json.load(open(sys.argv[1])); OUT = os.path.abspath(sys.argv[2])
BASE = os.path.dirname(os.path.abspath(sys.argv[1]))
P = lambda f: f if os.path.isabs(f) else os.path.join(BASE, f)
WORK = tempfile.mkdtemp(prefix='longform-')
W, H, FPS = 1920, 1080, 30
def first(*pats):
    for p in pats:
        g = glob.glob(p)
        if g: return g[0]
    sys.exit('no font found; set "font" and "font_bold" in plan.json')
FB = plan.get('font_bold') or first('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/Library/Fonts/Arial Bold.ttf', 'C:/Windows/Fonts/arialbd.ttf')
FR = plan.get('font') or first('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', '/Library/Fonts/Arial.ttf', 'C:/Windows/Fonts/arial.ttf')
F = lambda p, s: ImageFont.truetype(p, s)
ACC = tuple(plan.get('accent', [0, 128, 128])); GREY, NAVY, WHITE, DARK = (192, 192, 192), (0, 0, 128), (255, 255, 255), (12, 18, 16)
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', str(FPS)]
AENC = ['-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2']
EPS = plan['episodes']


def run(cmd): subprocess.run(cmd, check=True)


def dur(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))


def window(d, box, title):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=GREY)
    d.line([x0, y0, x1, y0], fill=WHITE, width=3); d.line([x0, y0, x0, y1], fill=WHITE, width=3)
    d.line([x0, y1, x1, y1], fill=(64, 64, 64), width=3); d.line([x1, y0, x1, y1], fill=(64, 64, 64), width=3)
    d.rectangle([x0 + 6, y0 + 6, x1 - 6, y0 + 46], fill=NAVY)
    d.text((x0 + 18, y0 + 12), title, font=F(FB, 24), fill=WHITE)


def end_time(ep):
    f = P(ep['file']); e = ep.get('end'); total = dur(f)
    if e is None: return total
    if isinstance(e, (int, float)): return float(e)
    n = int(str(e)[4:] or 1)
    log = subprocess.run(['ffmpeg', '-i', f, '-af', 'silencedetect=noise=-35dB:d=0.7', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r'silence_start: ([0-9.]+)', log)]
    return starts[-n] + 0.45 if len(starts) >= n else total


def fit(d, xy, text, font_path, size, maxw, fill):
    while size > 18 and F(font_path, size).getlength(text) > maxw: size -= 2
    d.text(xy, text, font=F(font_path, size), fill=fill)


def panel(i):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    window(d, (40, 60, 620, 470), 'NOW PLAYING')
    fit(d, (70, 130), plan['series'], FB, 40, 520, NAVY)
    d.text((70, 190), 'Part %d of %d' % (i + 1, len(EPS)), font=F(FR, 30), fill=DARK)
    fit(d, (70, 240), EPS[i]['title'], FB, 50, 520, DARK)
    if plan.get('footer'): fit(d, (70, 380), plan['footer'], FR, 26, 520, NAVY)
    rows = min(len(EPS), 13)
    window(d, (1300, 60, 1880, 120 + 62 * rows + 40), 'CHAPTERS')
    lo = max(0, min(i - rows // 2, len(EPS) - rows))
    for k in range(lo, lo + rows):
        y = 130 + (k - lo) * 62
        if k == i: d.rectangle([1316, y - 6, 1864, y + 46], fill=NAVY)
        fit(d, (1334, y), '%d  %s' % (k + 1, EPS[k]['title']), FB if k == i else FR, 30, 520, WHITE if k == i else DARK)
    return im


def card(lines, sub, path):
    im = Image.new('RGB', (W, H), ACC); d = ImageDraw.Draw(im)
    window(d, (260, 160, 1660, 920), plan['series'])
    x = 360
    if plan.get('art'):
        art = Image.open(P(plan['art'])).convert('RGBA'); art.thumbnail((620, 620))
        im.paste(art, (300, 230 + (620 - art.height) // 2), art); x = 960
    y = 300
    for k, t in enumerate(lines):
        fit(d, (x, y), t, FB, 76 if k == 0 else 60, 1620 - x, NAVY if k == 0 else DARK); y += 96
    fit(d, (x, y + 30), sub, FR, 34, 1620 - x, (40, 40, 40))
    im.save(path, quality=92)


def card_clip(img, seconds, out, music_from=0.0):
    vf = 'format=yuv420p,loop=-1:1,trim=duration=%.2f,fade=t=in:d=0.5,fade=t=out:st=%.2f:d=0.5' % (seconds, seconds - 0.5)
    if plan.get('music'):
        run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', img, '-ss', str(music_from), '-i', P(plan['music']),
             '-vf', vf, '-af', 'atrim=0:%.2f,afade=t=in:d=0.5,afade=t=out:st=%.2f:d=0.8,volume=0.6' % (seconds, seconds - 0.8),
             '-map', '0:v', '-map', '1:a'] + ENC + AENC + ['-t', '%.2f' % seconds, out])
    else:
        run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', img, '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo',
             '-vf', vf, '-map', '0:v', '-map', '1:a'] + ENC + AENC + ['-t', '%.2f' % seconds, out])


def ep_clip(i, out):
    src = P(EPS[i]['file']); end = end_time(EPS[i])
    pan = os.path.join(WORK, 'panel%02d.png' % i); panel(i).save(pan)
    fc = ('[0:v]fps=%d,scale=%d:-2,crop=%d:%d,boxblur=40:2,eq=brightness=-0.28:saturation=0.8[bg];'
          '[0:v]fps=%d,scale=-2:%d[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2[v1];[v1][1:v]overlay=0:0,'
          'fade=t=in:d=0.4,fade=t=out:st=%.2f:d=0.6,format=yuv420p[v]') % (FPS, W, W, H, FPS, H, end - 0.6)
    run(['ffmpeg', '-v', 'error', '-y', '-t', '%.2f' % end, '-i', src, '-i', pan, '-filter_complex', fc,
         '-map', '[v]', '-map', '0:a', '-af', 'afade=t=out:st=%.2f:d=0.6' % (end - 0.6)] + ENC + AENC + [out])
    return end


segs, chapters, t = [], [], 0.0
intro = os.path.join(WORK, 'intro.jpg'); card([plan['series'], plan.get('subtitle', '')], '%d parts' % len(EPS), intro)
segs.append(os.path.join(WORK, 's000.mp4')); card_clip(intro, 6, segs[-1]); chapters.append((0.0, 'Intro')); t = 6
for i, ep in enumerate(EPS):
    c = os.path.join(WORK, 'card%02d.jpg' % i); card(['PART %d' % (i + 1), ep['title']], plan['series'], c)
    segs.append(os.path.join(WORK, 'c%03d.mp4' % i)); card_clip(c, 3, segs[-1], music_from=6 + i * 3)
    chapters.append((t, '%d · %s' % (i + 1, ep['title']))); t += 3
    segs.append(os.path.join(WORK, 'e%03d.mp4' % i)); t += ep_clip(i, segs[-1])
outro = os.path.join(WORK, 'outro.jpg'); card(plan.get('outro', ['Thanks for watching.']), plan.get('footer', ''), outro)
segs.append(os.path.join(WORK, 's999.mp4')); card_clip(outro, 8, segs[-1], music_from=40); chapters.append((t, 'Outro'))
lst = os.path.join(WORK, 'list.txt'); open(lst, 'w').write(''.join("file '%s'\n" % s for s in segs))
tmp = OUT[:-4] + '.part.mp4'
run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst] + ENC + AENC +
    ['-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-movflags', '+faststart', tmp])
os.replace(tmp, OUT)
fmt = lambda s: '%d:%02d:%02d' % (s // 3600, s % 3600 // 60, s % 60) if s >= 3600 else '%d:%02d' % (s // 60, s % 60)
open(OUT[:-4] + '-chapters.txt', 'w').write('\n'.join('%s %s' % (fmt(int(a)), b) for a, b in chapters) + '\n')
Image.open(intro).resize((1280, 720), Image.LANCZOS).save(OUT[:-4] + '-thumb.jpg', quality=92)
print('done', OUT, 'length %.1f s' % t)
