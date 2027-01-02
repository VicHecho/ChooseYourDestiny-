# Daily Numerology · re-render an already-built day from its saved scripts (no notes needed), 2026-12-29.
# Used to swap in the shared promo lineup (Sardonyx · The Metaphysical Dayplanner · The Zodiac) on days that were built before it.
# Usage: python3 dn_rerender_day_20261229.py <repo> <YYYY-MM-DD>
#   - rewrites the outro of daily-numerology/<date>/dn-dayNN-long-script-*.json to the shared lineup
#   - Short: voices -> page -> film -> voice track (same steps as dn_render_day_20261229.py)
#   - Full Day: dn_long_build; replaces the "Chapters:" block of the posts file
#   - writes /tmp/dn-<date>/final/dn-dayNN-short-<ymd>.mp4 and dn-dayNN-fullday-<ymd>.mp4 (covers are kept)
import sys, os, json, re, subprocess, datetime
import numpy as np, soundfile as sf
T = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, T)
from dn_tts_20261229 import say
REPO, ISO = sys.argv[1:3]
d = datetime.date.fromisoformat(ISO); ymd = d.strftime('%Y%m%d'); nd = d.day
OUTD = os.path.join(REPO, 'daily-numerology', ISO); W = '/tmp/dn-%s' % ISO; FIN = W + '/final'
os.makedirs(FIN, exist_ok=True)
run = lambda *a: subprocess.run(list(a), check=True)
SS = os.path.join(OUTD, 'dn-day%02d-short-script-%s.json' % (nd, ymd)); LS = os.path.join(OUTD, 'dn-day%02d-long-script-%s.json' % (nd, ymd))
PO = os.path.join(OUTD, 'dn-day%02d-posts-%s.md' % (nd, ymd))
NUM = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen',
       'sixteen', 'seventeen', 'eighteen', 'nineteen', 'twenty', 'twenty-one', 'twenty-two', 'twenty-three', 'twenty-four', 'twenty-five', 'twenty-six',
       'twenty-seven', 'twenty-eight', 'twenty-nine', 'thirty', 'thirty-one']
L = json.load(open(LS))
for s in L['segments']:
    if s['kind'] == 'outro':
        s['lines'] = ["New numbers every day: chooseyourdestiny.us", "Sardonyx · $24.99 · in the shop now", "The Metaphysical Dayplanner · $3.33 a month", "The Zodiac · every sign, free"]
        s['voice'] = ("That's day %s. New numbers every day at Choose Your Destiny dot U.S. Sardonyx stones are in the shop now. "
                      "Plan your days with The Metaphysical Dayplanner. And explore every sign in our new interactive Zodiac experience." % NUM[nd])
json.dump(L, open(LS, 'w'), ensure_ascii=False, indent=1)
# ---- Short
scenes = json.load(open(SS))['scenes']
for speed, cap in ((1.1, 53.0), (1.16, 53.0), (1.22, 53.0), (1.22, 54.0)):   # 6 s for the three promo cards, or 5 s at worst
    durs = {}
    for s in scenes:
        if not s['voice']: durs[s['id']] = 0.0; continue
        a, sr = say(s['voice'], speed); sf.write('%s/v-%s.wav' % (W, s['id']), a, sr); durs[s['id']] = round(len(a) / sr, 2)
    if sum(max(3.0, v + 0.6) for k, v in durs.items() if k != 'promo') <= cap: break
else:
    sys.exit('Short voice is too long even at speed 1.22')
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
# ---- Full Day
base = '%s/dn-day%02d-fullday-%s' % (FIN, nd, ymd)
run('python3', T + '/dn_long_build_20261229.py', REPO, LS, base)
if os.path.exists(base + '-cover.jpg'): os.remove(base + '-cover.jpg')
chap = open(base + '-chapters.txt').read().strip(); os.remove(base + '-chapters.txt')
p = open(PO).read()
p = re.sub(r'\n+Chapters:\n.*\Z', '', p, flags=re.S).rstrip() + '\n\nChapters:\n' + chap + '\n'
open(PO, 'w').write(p)
# ---- Background music (Vic, Jan 1, 2027): rotation in daily-numerology/music-rotation-20270101.json
from dn_add_bgm_20270101 import day as add_music
add_music(REPO, ISO, short, base + '.mp4')
for f in (short, base + '.mp4'):
    dur = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip()
    print('built', f, dur, 's')
