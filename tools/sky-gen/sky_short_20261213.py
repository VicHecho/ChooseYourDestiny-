"""THE SKY · build the contact sheet and the music Short for one day.
Usage: python3 sky_short_20261213.py <day folder> <music.m4a>
Short: every 9x16 JPEG held 4.5 s with a 0.3 s fade in and out (same look as the Dec 8-12 Shorts),
music trimmed to length with a 0.6 s fade in, 2 s fade out, loudnorm I=-16.
"""
import os, sys, glob, subprocess, tempfile, json
from PIL import Image
day = sys.argv[1].rstrip('/'); music = sys.argv[2]
slug = 'the-sky-' + os.path.basename(day).replace('-', '')
slides = sorted(glob.glob(os.path.join(day, f'{slug}-[0-9][0-9].png')))
tall = sorted(glob.glob(os.path.join(day, '9x16', f'{slug}-[0-9][0-9]-9x16.jpg')))
assert slides and len(slides) == len(tall), (len(slides), len(tall))
# contact sheet: 3 per row at 360x450
cols = 3; rows = (len(slides) + cols - 1) // cols
sheet = Image.new('RGB', (1080, 450 * rows), '#0A071C')
for i, p in enumerate(slides):
    sheet.paste(Image.open(p).convert('RGB').resize((360, 450), Image.LANCZOS), ((i % cols) * 360, (i // cols) * 450))
sheet.save(os.path.join(day, f'{slug}-sheet.jpg'), quality=88)
# Short
hold, fade = 4.5, 0.3
tmp = tempfile.mkdtemp()
parts = []
for i, p in enumerate(tall):
    out = os.path.join(tmp, f'p{i:02d}.mp4')
    vf = f"format=yuv420p,loop=-1:1,trim=duration={hold},setpts=PTS-STARTPTS,fade=in:st=0:d={fade},fade=out:st={hold-fade}:d={fade}"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', p, '-vf', vf, '-r', '30', '-c:v', 'libx264',
                    '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', out + '.part.mp4'], check=True)
    os.rename(out + '.part.mp4', out); parts.append(out)
lst = os.path.join(tmp, 'list.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
silent = os.path.join(tmp, 'silent.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', silent], check=True)
dur = hold * len(tall)
final = os.path.join(day, f'{slug}-short.mp4')
af = f"atrim=0:{dur},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.6,afade=t=out:st={dur-2}:d=2,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000"
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-i', music, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                '-af', af, '-c:a', 'aac', '-b:a', '160k', '-t', str(dur), '-movflags', '+faststart', final + '.part.mp4'], check=True)
os.rename(final + '.part.mp4', final)
pr = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', final], capture_output=True, text=True)
print('sheet + short', final, round(float(pr.stdout), 2), 's')
