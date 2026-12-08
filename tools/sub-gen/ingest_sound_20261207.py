"""Add uploaded Tera Mangala samples to sound-library/ and append catalog rows.
Usage: python3 ingest_sound_20261207.py <upload.mp3> [...]
"""
import os, re, subprocess, sys, json
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'sound-library')
CAT = os.path.join(ROOT, 'sound-library-catalog-20261207.md')

def tags(p):
    o = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:format_tags', '-of', 'json', p], capture_output=True, text=True).stdout
    j = json.loads(o)['format']; return float(j['duration']), j.get('tags', {})

def lufs(p):
    e = subprocess.run(['ffmpeg', '-nostats', '-i', p, '-af', 'ebur128=framelog=quiet', '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = re.findall(r'I:\s+(-?[\d.]+) LUFS', e); return float(m[-1]) if m else None

def measure(p, hz):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', '48000', '-f', 'f32le', '-'], capture_output=True).stdout
    x = np.frombuffer(raw, np.float32); sp = np.abs(np.fft.rfft(x)); fr = np.fft.rfftfreq(len(x), 1 / 48000)
    m = (fr > hz * 0.85) & (fr < hz * 1.15); i = np.argmax(sp[m]); pk = fr[m][i]
    at = sp[(fr > hz - 1) & (fr < hz + 1)].max()
    return round(pk), round(20 * np.log10(at / sp[m][i]), 1)

for up in sys.argv[1:]:
    dur, t = tags(up)
    title = t.get('title', os.path.basename(up)); track = t.get('track', '0').split('/')[0]
    hz = float(re.search(r'([\d.]+)\s*Hz', title).group(1))
    name = f"tm-{int(track):03d}-" + re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-') + '.mp3'
    dst = os.path.join(ROOT, 'tera-mangala', name)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    subprocess.run(['cp', up, dst], check=True)
    pk, rel = measure(dst, hz); L = lufs(dst)
    note = 'labeled tone is the loudest' if abs(pk - hz) <= 3 else f'strongest near {pk} Hz; {hz} Hz is {abs(float(rel)):.1f} dB lower'
    row = f"| {int(track)} | tera-mangala/{name} | {title} | {int(dur // 60)}:{int(dur % 60):02d} | {L} LUFS | {note} | |"
    s = open(CAT).read()
    if name not in s:
        open(CAT, 'a').write(row + '\n') if s.endswith('\n') else None
    print(row)
