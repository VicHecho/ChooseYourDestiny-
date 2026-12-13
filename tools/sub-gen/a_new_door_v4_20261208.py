"""A New Door loop v4 (2026-12-08): Choose-style bumps in Vic's cut-out Shlop alphabet (sword + flower),
alternating with Vic's old "Subliminal 3 · A New Door" door/portal generations, re-graded dark indigo for sleep.
Audio: the approved v3 mix (voice ~-31 dB under the 417 Hz synth bed, -22 LUFS, 210 s).
Usage: python3 a_new_door_v4_20261208.py <workdir> <mix.wav> <out.mp4>
"""
import json, os, subprocess, sys, random
import numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import choose_bump_20261207 as CB

WORK, MIX, OUT = sys.argv[1:4]
os.makedirs(WORK, exist_ok=True)
UP = '/mnt/user-data/uploads/Subliminal_3_-_A_New_Door_Mixdown_1_{}.mov'
W, H, FPS, TOTAL = 1920, 1080, 24, 210.0
INK = '#DCDCEC'   # text a touch under pure white (sleep-dim)
GLOW = '#1238ff'  # Wired blue glow behind the letters, as on the thumbnail
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', str(FPS)]

BUMPS = ["A NEW DOOR", "NEW MOON|SAGITTARIUS", "the last cycle of the year|begins tonight",
 "clear the room|open the window", "close the door behind you", "you owe the old room nothing",
 "what you outgrew|cannot follow you here", "what does not belong|is put out", "there is a door|in front of you",
 "it was always unlocked", "I have been through it all|I am still standing", "my legs carry me through",
 "I walk through it", "I draw the bow|I am on the hunt", "I aim my arrow", "I trust where it lands",
 "my faith is bigger|than my fear", "the horizon is calling|my name", "I say yes to the open road",
 "truth sets me free", "I tell myself the truth", "I am lucky", "luck finds me|without trying",
 "doors open when I arrive", "new people|new places|new chances", "I am guided", "my guides walk ahead of me",
 "the answer comes suddenly", "I hear it clearly", "I look inward|before I leap",
 "what I learned this year|stays with me", "I keep the wisdom|I drop the weight", "I am expanding",
 "there is room for me", "there is more for me", "I was made for bigger rooms",
 "everything I need|is already on its way", "the Moon plants this seed|in the dark", "it grows while I sleep",
 "rest now", "the door stays open", "walk through it|in your dreams", "A NEW DOOR"]

# old generations: (file, start, end) of door/portal shots, picked from the four mixdowns
CLIPS = [('7', 12.75, 15.75), ('7', 18.75, 23.75), ('7', 26.75, 31.75), ('7', 34.75, 39.75), ('7', 66.75, 71.75),
         ('7', 100.75, 105.5), ('7', 108.5, 113.5), ('7', 167.25, 172.0), ('88cf70', 3.25, 8.0), ('88cf70', 37.5, 43.0),
         ('88cf70', 70.25, 75.25), ('88cf70', 86.25, 91.25), ('88cf70', 134.5, 139.5), ('88cf70', 158.5, 163.5), ('88cf70', 174.25, 179.25)]
GRADE = ("scale=1920:1080,fps=24,eq=brightness=-0.05:saturation=0.72:gamma=0.82,"
         "colorbalance=rs=-0.06:gs=-0.03:bs=0.08:rm=-0.04:bm=0.06:rh=-0.03:bh=0.04,vignette=PI/4.5,lutyuv=y=val*0.82")

def card(text, sizes=None):
    """Black card, big sword left + lily right, text lines centred between them."""
    cv = Image.new('RGBA', (W, H), (0, 0, 0, 255))
    for name, pos in (('sword.png', (0, 3)), ('flower.png', (1239, 3))):
        dk = CB.deco(name, (200, 205, 225))
        pad = 60; P = Image.new('RGBA', (dk.width + 2 * pad, dk.height + 2 * pad), (0, 0, 0, 0)); P.alpha_composite(dk, (pad, pad))
        g = CB.tint(P, CB.hexrgb(GLOW), 0.9).filter(ImageFilter.GaussianBlur(12))
        cv.alpha_composite(g, (pos[0] - pad, pos[1] - pad)); cv.alpha_composite(g, (pos[0] - pad, pos[1] - pad))
        cv.alpha_composite(dk, pos)
    lines = [CB.line_img(t.strip()) for t in text.split('|')]
    lines = [L.crop((0, 0, L.width, L.getbbox()[3])) for L in lines]
    cap = CB.META['cap_height']; target = 132 if len(lines) == 1 else 104
    sizes = sizes or [target] * len(lines)
    sc = [min(t / cap, 1040 / L.width) for t, L in zip(sizes, lines)]
    if not any(sizes != [target] * len(lines) for _ in [0]): m = min(sc); sc = [m] * len(lines)
    lines = [L.resize((max(1, round(L.width * q)), max(1, round(L.height * q))), Image.LANCZOS) for q, L in zip(sc, lines)]
    gap = 34; hh = sum(L.height for L in lines) + gap * (len(lines) - 1)
    y = (H - hh) // 2
    for L in lines:
        x = (W - L.width) // 2
        pad = 60; P = Image.new('RGBA', (L.width + 2 * pad, L.height + 2 * pad), (0, 0, 0, 0)); P.alpha_composite(L, (pad, pad))
        g = CB.tint(P, CB.hexrgb(GLOW), 0.85).filter(ImageFilter.GaussianBlur(16))
        cv.alpha_composite(g, (x - pad, y - pad)); cv.alpha_composite(g, (x - pad, y - pad))
        cv.alpha_composite(CB.tint(L, CB.hexrgb(INK)), (x, y)); y += L.height + gap
    return cv.convert('RGB')

def seg_still(img_path, dur, out, fin=0.45, fout=0.45, zoom=0.035):
    n = int(round(dur * FPS)) + 1
    zp = (f"scale=3840:2160,zoompan=z='1+{zoom}*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1920x1080:fps={FPS},"
          if zoom else 'loop=-1:1,')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', img_path, '-vf',
                    f'{zp}format=yuv420p,trim=duration={dur:.3f},fade=t=in:d={fin},fade=t=out:st={dur - fout:.3f}:d={fout}'] + ENC + [out], check=True)

FAL = os.environ.get('FAL_DIR')  # v5: new fal.ai stills replace the old clips when set

def seg_fal(path, dur, out, fin=0.6, fout=0.6):
    n = int(round(dur * FPS)) + 1
    k = _fi[0]; dx = (-1, 1, 0)[k % 3]; dy = (0, 0, -1)[k % 3]
    zx = f"iw/2-(iw/zoom/2)+({dx})*on*3"; zy = f"ih/2-(ih/zoom/2)+({dy})*on*2"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', path, '-vf',
                    f"scale=3840:2160,zoompan=z='1+0.14*on/{n}':x='{zx}':y='{zy}':d={n}:s=1920x1080:fps={FPS},"
                    f"eq=gamma=0.95:saturation=0.95,lutyuv=y=val*0.9,trim=duration={dur:.3f},fade=t=in:d={fin},fade=t=out:st={dur - fout:.3f}:d={fout}"] + ENC + [out], check=True)

VID = os.environ.get('VID_DIR')  # v7: fal.ai image-to-video clips (Kling 2.1) made from the stills

def seg_vid(path, dur, out, fin=0.6, fout=0.6):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '0.3', '-t', f'{dur:.3f}', '-i', path, '-an', '-vf',
                    f"scale=1920:1080,fps={FPS},eq=gamma=0.95:saturation=0.95,lutyuv=y=val*0.9,"
                    f"fade=t=in:d={fin},fade=t=out:st={dur - fout:.3f}:d={fout}"] + ENC + [out], check=True)

def seg_clip(f, a, dur, out, fin=0.6, fout=0.6):
    if VID:
        vids = sorted(x for x in os.listdir(VID) if x.endswith('.mp4')); seg_vid(os.path.join(VID, vids[_fal_i()]), dur, out, fin, fout); return
    if FAL:
        seg_fal(sorted(p for p in os.listdir(FAL) if p.endswith('.jpg')) and os.path.join(FAL, sorted(x for x in os.listdir(FAL) if x.endswith('.jpg'))[CLIPS.index((f, a - 0.2 if False else a, None)) if False else _fal_i()]), dur, out, fin, fout); return
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-t', f'{dur:.3f}', '-i', UP.format(f), '-an', '-vf',
                    GRADE + f',fade=t=in:d={fin},fade=t=out:st={dur - fout:.3f}:d={fout}'] + ENC + [out], check=True)

_fi = [0]
def _fal_i():
    i = _fi[0]; _fi[0] += 1; return i

# timeline: title 6 s, then bumps with a clip after roughly every third bump, tail fades to black
r = random.Random(8)
clip_d = 4.2; title_d = 6.0; tail_d = 2.0
nb = len(BUMPS) - 1          # first bump is the title card
budget = TOTAL - title_d - tail_d - clip_d * len(CLIPS)
base = budget / nb
durs = [base + r.uniform(-0.5, 0.5) for _ in range(nb)]; k = budget / sum(durs); durs = [d * k for d in durs]
insert_at = set(round((i + 1) * nb / (len(CLIPS) + 1)) for i in range(len(CLIPS)))

parts = []; n = 0
def add(p): global n; parts.append(p); n += 1
title = card('A NEW DOOR|NEW MOON IN SAGITTARIUS', sizes=[190, 70]); title.save(f'{WORK}/title.jpg', quality=95)
seg_still(f'{WORK}/title.jpg', title_d, f'{WORK}/s{n:03d}.mp4', fin=2.5); add(f'{WORK}/s{n:03d}.mp4')
ci = 0
for i, (b, d) in enumerate(zip(BUMPS[1:], durs)):
    card(b).save(f'{WORK}/b{i:02d}.jpg', quality=95)
    seg_still(f'{WORK}/b{i:02d}.jpg', d, f'{WORK}/s{n:03d}.mp4', fout=(2.5 if i == nb - 1 else 0.45)); add(f'{WORK}/s{n:03d}.mp4')
    if (i + 1) in insert_at and ci < len(CLIPS):
        f, a, e = CLIPS[ci]; ci += 1
        seg_clip(f, a + 0.2, clip_d, f'{WORK}/s{n:03d}.mp4'); add(f'{WORK}/s{n:03d}.mp4')
while ci < len(CLIPS):  # any left over
    f, a, e = CLIPS[ci]; ci += 1; seg_clip(f, a + 0.2, clip_d, f'{WORK}/s{n:03d}.mp4'); add(f'{WORK}/s{n:03d}.mp4')
Image.new('RGB', (W, H)).save(f'{WORK}/black.jpg')
used = sum(float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout) for p in parts)
seg_still(f'{WORK}/black.jpg', max(0.5, TOTAL - used), f'{WORK}/s{n:03d}.mp4', fin=0.01, fout=0.01, zoom=0); add(f'{WORK}/s{n:03d}.mp4')
open(f'{WORK}/list.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{WORK}/list.txt', '-c', 'copy', f'{WORK}/video.mp4'], check=True)
tmp = OUT[:-4] + '.part.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{WORK}/video.mp4', '-i', MIX, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                '-c:a', 'aac', '-b:a', '192k', '-t', str(TOTAL), '-movflags', '+faststart', tmp], check=True)
os.replace(tmp, OUT)
print('ok', OUT, 'clips', ci, 'parts', len(parts))
