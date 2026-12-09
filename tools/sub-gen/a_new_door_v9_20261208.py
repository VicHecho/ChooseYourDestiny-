"""A New Door loop v9 (2026-12-08): strict alternation bump, clip, bump, clip... every segment exactly 5 s
(rule for sleep subliminals: bumps match the clip length, 5 s). 42 segments = 210 s: 21 bumps (title + 20 affirmations)
and 21 clips (all 15 fal.ai Kling clips once, 6 of them again, repeats kept far apart). Reuses card() and the encoders from the v4 builder.
Usage: python3 a_new_door_v9_20261208.py <workdir> <mix.wav> <vid_dir> <out.mp4>
"""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
WORK, MIX, VIDDIR, OUT = sys.argv[1:5]
sys.argv = [sys.argv[0], WORK, MIX, OUT]
src = open(os.path.join(HERE, 'a_new_door_v4_20261208.py')).read().split('_fi = [0]')[0]
__file__ = os.path.join(HERE, 'a_new_door_v4_20261208.py')
exec(src)  # brings in card(), ENC, FPS, W, H, Image, CB

SEG = 5.0
BUMPS8 = ["A NEW DOOR|NEW MOON IN SAGITTARIUS",
 "the last cycle of the year|begins tonight", "close the door behind you", "you owe the old room nothing",
 "what you outgrew|cannot follow you here", "there is a door|in front of you", "it was always unlocked",
 "I have been through it all|I am still standing", "I walk through it", "I draw the bow|I am on the hunt",
 "I aim my arrow", "my faith is bigger|than my fear", "the horizon is calling|my name", "I am lucky",
 "doors open when I arrive", "I am guided", "I keep the wisdom|I drop the weight", "I was made for bigger rooms",
 "the Moon plants this seed|in the dark", "it grows while I sleep", "walk through it|in your dreams"]
assert len(BUMPS8) == 21
vids = sorted(os.path.join(VIDDIR, x) for x in os.listdir(VIDDIR) if x.endswith('.mp4'))
assert len(vids) == 15
order = [(v, 0.0) for v in vids] + [(v, 0.0) for v in [vids[1], vids[6], vids[8], vids[9], vids[12], vids[2]]]  # repeats come 15+ clips after their first showing

def still(img, out, first=False, last=False):
    n = int(SEG * FPS)
    fin = 1.5 if first else 0.4
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', img, '-vf',
                    f"scale=3840:2160,zoompan=z='1+0.035*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1920x1080:fps={FPS},"
                    f"format=yuv420p,fade=t=in:d={fin},fade=t=out:st={SEG - 0.4}:d=0.4"] + ENC + ['-frames:v', str(n), out], check=True)

def clip(path, ss, out, last=False):
    n = int(SEG * FPS)
    fout = 2.0 if last else 0.4
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.2f}', '-i', path, '-an', '-vf',
                    f"scale=1920:1080,fps={FPS},eq=gamma=0.95:saturation=0.95,lutyuv=y=val*0.9,"
                    f"fade=t=in:d=0.4,fade=t=out:st={SEG - fout}:d={fout}"] + ENC + ['-frames:v', str(n), out], check=True)

os.makedirs(WORK, exist_ok=True); parts = []
for i, b in enumerate(BUMPS8):
    img = f'{WORK}/b{i:02d}.jpg'
    (card(b, sizes=[190, 70]) if i == 0 else card(b)).save(img, quality=95)
    p = f'{WORK}/s{2 * i:03d}.mp4'; still(img, p, first=(i == 0)); parts.append(p)
    v, ss = order[i]
    p = f'{WORK}/s{2 * i + 1:03d}.mp4'; clip(v, ss, p, last=(i == len(BUMPS8) - 1)); parts.append(p)
open(f'{WORK}/list.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{WORK}/list.txt', '-c', 'copy', f'{WORK}/video.mp4'], check=True)
tmp = OUT[:-4] + '.part.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{WORK}/video.mp4', '-i', MIX, '-map', '0:v', '-map', '1:a', '-t', '210',
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '25', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-g', '48',
                '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', tmp], check=True)
os.replace(tmp, OUT); print('ok', OUT, len(parts), 'segments')
