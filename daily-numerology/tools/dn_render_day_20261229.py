# Daily Numerology · build one whole day: scripts, Short (59 s, 9x16) and Full Day (16:9), 2026-12-29.
# Usage: python3 dn_render_day_20261229.py <repo> <YYYY-MM-DD> <notes.json>
#   writes daily-numerology/<date>/ on main: notes, short + long scripts, posts (with chapters), 9x16 cover, 16:9 cover
#   writes /tmp/dn-<date>/final/: dn-dayNN-short-<ymd>.mp4 and dn-dayNN-fullday-<ymd>.mp4 (push them to branch renders
#   at daily-numerology/<date>/final/ with dn_push_renders_20261229.sh)
# Music: each day's Short and Full Day get the tracks from daily-numerology/music-rotation-20270101.json.
# Needs: kokoro-onnx + soundfile (pip), the Kokoro models ($KOKORO_DIR), Playwright with /usr/bin/google-chrome, ffmpeg.
import sys, os, json, re, shutil, subprocess, datetime
import numpy as np, soundfile as sf
T = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, T)
from dn_tts_20261229 import say
REPO, ISO, NOTES = sys.argv[1:4]
d = datetime.date.fromisoformat(ISO); ymd = d.strftime('%Y%m%d'); nd = d.day
OUTD = os.path.join(REPO, 'daily-numerology', ISO); W = '/tmp/dn-%s' % ISO; FIN = W + '/final'
os.makedirs(OUTD, exist_ok=True); os.makedirs(FIN, exist_ok=True)
shutil.copy(NOTES, os.path.join(OUTD, 'dn-day%02d-notes-%s.json' % (nd, ymd)))
run = lambda *a: subprocess.run(list(a), check=True)
run('python3', T + '/dn_day_build_20261229.py', REPO, ISO, NOTES, OUTD)
SS = os.path.join(OUTD, 'dn-day%02d-short-script-%s.json' % (nd, ymd)); LS = os.path.join(OUTD, 'dn-day%02d-long-script-%s.json' % (nd, ymd))
PO = os.path.join(OUTD, 'dn-day%02d-posts-%s.md' % (nd, ymd))
# ---- Short: voices -> page -> film -> voice track -> cover
scenes = json.load(open(SS))['scenes']
for speed, cap in ((1.1, 53.0), (1.16, 53.0), (1.22, 53.0), (1.22, 54.0)):   # 6 s for the three promo cards, or 5 s at worst
    durs = {}
    for s in scenes:
        if not s['voice']: durs[s['id']] = 0.0; continue
        a, sr = say(s['voice'], speed); sf.write('%s/v-%s.wav' % (W, s['id']), a, sr); durs[s['id']] = round(len(a) / sr, 2)
    if sum(max(3.0, v + 0.6) for k, v in durs.items() if k != 'promo') <= cap: break
else:
    sys.exit('Short voice is too long even at speed 1.22: shorten hook_voice or read_line in the notes')
json.dump(durs, open(W + '/durs.json', 'w'))
page = W + '/short.html'
run('python3', T + '/dn_short_build_20261228.py', REPO, SS, W + '/durs.json', page)
run('python3', T + '/dn_film_20261228.py', page, W + '/short-silent.mp4')
S = json.loads(re.search(r'"S": (\[.*?\])\}', open(page).read()).group(1))
sr = 24000; track = np.zeros(int(59.0 * sr), np.float32)
for s in S:
    if s['n'] == 'promo': continue
    a, r = sf.read('%s/v-%s.wav' % (W, s['n']), dtype='float32'); i = int((s['s'] + 0.2) * sr); track[i:i + len(a)] += a[:len(track) - i]
sf.write(W + '/short-voice.wav', track, sr)
short = '%s/dn-day%02d-short-%s.mp4' % (FIN, nd, ymd)
run('ffmpeg', '-y', '-loglevel', 'error', '-i', W + '/short-silent.mp4', '-i', W + '/short-voice.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
    '-af', 'highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', short + '.tmp.mp4')
os.replace(short + '.tmp.mp4', short)
run('python3', T + '/dn_film_20261228.py', page, os.path.join(OUTD, 'dn-day%02d-cover-%s.jpg' % (nd, ymd)), '--cover')
# ---- Full Day
base = '%s/dn-day%02d-fullday-%s' % (FIN, nd, ymd)
run('python3', T + '/dn_long_build_20261229.py', REPO, LS, base)
shutil.move(base + '-cover.jpg', os.path.join(OUTD, 'dn-day%02d-fullday-cover-%s.jpg' % (nd, ymd)))
chap = open(base + '-chapters.txt').read().strip(); os.remove(base + '-chapters.txt')
p = open(PO).read().rstrip() + '\n\nChapters:\n' + chap + '\n'
open(PO, 'w').write(p)
# ---- Background music (Vic, Jan 1, 2027): rotation in daily-numerology/music-rotation-20270101.json
from dn_add_bgm_20270101 import day as add_music
add_music(REPO, ISO, short, base + '.mp4')
for f in (short, base + '.mp4'):
    dur = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip()
    print('built', f, dur, 's')
print('day files in', OUTD)
