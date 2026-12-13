"""Utah Juniper long-form YouTube compilation (16:9) from the vertical Earthy Provisions episodes (2026-12-09).
Usage: python3 juniper_longform_20261209.py <src_dir> <work_dir> <out.mp4> [episodes, e.g. 1,2,3,4,5,6,7]
<src_dir> holds earthy-provisions-epN-final-*.mp4 and earthy-provisions-epN-voice-*.wav from the renders branch.
Each episode is cut right after its "Utah juniper. One of the Earth's provisions." line (found from the narration
pauses), so the wallpaper plug and end screen don't repeat. Writes <out>.mp4, <out>-chapters.txt and <out>-thumb.jpg.
"""
import glob, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
SRC, WORK, OUT = sys.argv[1:4]
EPS = [int(x) for x in (sys.argv[4] if len(sys.argv) > 4 else '1,2,3,4,5,6,7').split(',')]
WORK = os.path.abspath(WORK); os.makedirs(WORK, exist_ok=True)
W, H, FPS = 1920, 1080, 30
TITLES = {1: 'Meet the Tree', 2: 'Suffumigation', 3: 'Great Basin Medicine', 4: 'Colorado Plateau',
          5: 'Daily Life', 6: 'The Sun', 7: 'The Body'}
TEAL, GREY, NAVY, WHITE, DARK = (0, 128, 128), (192, 192, 192), (0, 0, 128), (255, 255, 255), (12, 18, 16)
THEME = os.path.join(REPO, 'earthy-provisions', 'pilot-turquoise-20261204', 'earthy-provisions-theme-20261204.m4a')
ART = os.path.join(REPO, 'earthy-provisions', 'plants', 'utah-juniper', 'art', 'utah-juniper-branch-cutout-20261206.png')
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


def cut_point(ep):
    wav = glob.glob(os.path.join(SRC, 'earthy-provisions-ep%d-voice-*.wav' % ep))[0]
    log = subprocess.run(['ffmpeg', '-i', wav, '-af', 'silencedetect=noise=-35dB:d=0.7', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r'silence_start: ([0-9.]+)', log)]
    return starts[-2] + 0.45  # pauses: ...myth | bump | wallpaper line | close -> cut after the bump line


def panel(ep, n):
    """Transparent overlay: left info window, right chapter list (the episode plays in the centre 608 px)."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    window(d, (40, 60, 620, 470), 'UTAH_JUNIPER.TXT')
    d.text((70, 130), 'EARTHY PROVISIONS', font=F(DJB, 40), fill=NAVY)
    d.text((70, 190), 'File %d of %d' % (n, len(EPS)), font=F(DJ, 30), fill=DARK)
    title = TITLES[ep]
    d.text((70, 240), title, font=F(DJB, 50 if len(title) < 14 else 40), fill=DARK)
    d.text((70, 330), 'Juniperus osteosperma', font=F(DJ, 26), fill=(40, 40, 40))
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
    src = glob.glob(os.path.join(SRC, 'earthy-provisions-ep%d-final-*.mp4' % ep))[0]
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
card(['UTAH JUNIPER', 'All %d files' % len(EPS)], 'Earthy Provisions · the full series', intro)
segs.append(os.path.join(WORK, 's00.mp4')); card_clip(intro, 6, segs[-1]); chapters.append((0.0, 'Intro')); t += 6
for n, ep in enumerate(EPS, 1):
    cimg = os.path.join(WORK, 'card%d.jpg' % ep)
    card(['FILE %d' % n, TITLES[ep]], 'Utah juniper · Juniperus osteosperma', cimg)
    segs.append(os.path.join(WORK, 'c%02d.mp4' % n)); card_clip(cimg, 3, segs[-1], music_from=6 + n * 3)
    chapters.append((t, '%d · %s' % (n, TITLES[ep]))); t += 3
    segs.append(os.path.join(WORK, 'e%02d.mp4' % n)); t += ep_clip(ep, n, segs[-1])
outro = os.path.join(WORK, 'outro.jpg')
card(["That's Utah juniper.", "One of the Earth's provisions."], 'New Earthy Provisions daily · chooseyourdestiny.us', outro)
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
