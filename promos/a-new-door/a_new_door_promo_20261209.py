"""A New Door 60 s vertical promo (2026-12-09). Strict bump/clip alternation, 5 s each, Shlop text with Wired blue glow.
Usage: python3 a_new_door_promo_20261209.py <workdir> <mix.wav> <out.mp4>
"""
import os, subprocess, sys
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(REPO, 'tools', 'sub-gen'))
import choose_bump_20261207 as CB

WORK, MIX, OUT = sys.argv[1:4]
os.makedirs(WORK, exist_ok=True)
W, H, FPS, SEG = 1080, 1920, 30, 5.0
INK, GLOW = '#DCDCEC', '#1238ff'
CLIPS = os.path.join(REPO, 'subliminals', 'a-new-door-sag-newmoon-20261208', 'fal-clips')
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', str(FPS)]

SEQ = [('b', 'A NEW DOOR|eight hour|sleep subliminal'), ('c', '03-door-meadow'),
       ('b', 'close the door|behind you'), ('c', '01-arrow'),
       ('b', 'I aim|my arrow'), ('c', '05-newmoon'),
       ('b', 'the Moon plants|this seed|in the dark'), ('c', '08-desert-door'),
       ('b', 'it grows|while I sleep'), ('c', '15-horse'),
       ('b', 'doors open|when I arrive'), ('b', 'A NEW DOOR|now on|youtube')]

def glow_paste(cv, im, x, y, blur, a):
    pad = 70; P = Image.new('RGBA', (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0)); P.alpha_composite(im, (pad, pad))
    g = CB.tint(P, CB.hexrgb(GLOW), a).filter(ImageFilter.GaussianBlur(blur))
    cv.alpha_composite(g, (x - pad, y - pad)); cv.alpha_composite(g, (x - pad, y - pad))

def card(text):
    cv = Image.new('RGBA', (W, H), (0, 0, 0, 255))
    for name, x in (('sword.png', 40), ('flower.png', W - 40)):
        d = CB.deco(name, (200, 205, 225)); s = 560 / d.height
        d = d.resize((round(d.width * s), 560), Image.LANCZOS)
        xx = x if name == 'sword.png' else x - d.width
        glow_paste(cv, d, xx, H - 560 - 90, 12, 0.9); cv.alpha_composite(d, (xx, H - 560 - 90))
    lines = [CB.line_img(t.strip()) for t in text.split('|')]
    lines = [L.crop((0, 0, L.width, L.getbbox()[3])) for L in lines]
    cap = CB.META['cap_height']
    q = min([150 / cap] + [940 / L.width for L in lines])
    lines = [L.resize((max(1, round(L.width * q)), max(1, round(L.height * q))), Image.LANCZOS) for L in lines]
    gap = 40; hh = sum(L.height for L in lines) + gap * (len(lines) - 1)
    y = (1200 - hh) // 2 + 60
    for L in lines:
        x = (W - L.width) // 2
        glow_paste(cv, L, x, y, 16, 0.85); cv.alpha_composite(CB.tint(L, CB.hexrgb(INK)), (x, y)); y += L.height + gap
    return cv.convert('RGB')

segs = []
for i, (k, v) in enumerate(SEQ):
    out = os.path.join(WORK, f's{i:02d}.mp4'); tmp = out[:-4] + '.tmp.mp4'
    last = i == len(SEQ) - 1
    if k == 'b':
        png = os.path.join(WORK, f'b{i:02d}.png'); card(v).save(png)
        zoom = f"scale=2160:3840,zoompan=z='1+0.03*on/{int(SEG*FPS)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={int(SEG*FPS)}:s={W}x{H}:fps={FPS},"
        vf = f"{zoom}format=yuv420p,trim=duration={SEG},fade=t=in:d=0.4" + ('' if last else f",fade=t=out:st={SEG-0.4}:d=0.4")
        cmd = ['ffmpeg', '-v', 'error', '-y', '-i', png, '-vf', vf]
    else:
        src = os.path.join(CLIPS, f'and-vid-{v}-20261208.mp4')
        vf = (f"scale=-2:{H},crop={W}:{H},fps={FPS},trim=duration={SEG},setpts=PTS-STARTPTS,"
              f"eq=brightness=-0.02:saturation=0.9,fade=t=in:d=0.4,fade=t=out:st={SEG-0.4}:d=0.4,format=yuv420p")
        cmd = ['ffmpeg', '-v', 'error', '-y', '-i', src, '-an', '-vf', vf]
    subprocess.run(cmd + ENC + [tmp], check=True); os.replace(tmp, out); segs.append(out)

lst = os.path.join(WORK, 'list.txt')
open(lst, 'w').write(''.join(f"file '{s}'\n" for s in segs))
silent = os.path.join(WORK, 'video.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', silent], check=True)
total = SEG * len(SEQ)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-i', MIX, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                '-af', f'atrim=0:{total},afade=t=in:d=1,afade=t=out:st={total-2.5}:d=2.5,loudnorm=I=-16:TP=-1.5:LRA=11',
                '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', '-t', str(total), '-movflags', '+faststart', OUT], check=True)
print('done', OUT)
