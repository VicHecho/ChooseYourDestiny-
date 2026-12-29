# Daily Numerology · Full Day video builder (16:9, Holo Chrome), 2026-12-29.
# From a long-script JSON (dn_day_build_20261229.py, or the Day 1 sample): one still per segment drawn in a Holo Chrome page,
# the exercise as one frame per second (timer, progress, the code in use), Kokoro voice per segment and per exercise cue,
# one MP4 per segment joined with -c copy, voice mixed to -16 LUFS. Writes <out>.mp4, <out>-cover.jpg and <out>-chapters.txt.
# Usage: python3 dn_long_build_20261229.py <repo> <long-script.json> <out_without_ext>
import sys, os, json, base64, subprocess, tempfile, shutil, datetime
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dn_tts_20261229 import say
from playwright.sync_api import sync_playwright
REPO, SCRIPT, OUT = sys.argv[1:4]
L = json.load(open(SCRIPT)); FPS = 30
FD = '/mnt/skills/examples/canvas-design/canvas-fonts/'
b64 = lambda p: base64.b64encode(open(p, 'rb').read()).decode()
ff = ''.join("@font-face{font-family:%s;src:url(data:font/ttf;base64,%s)}" % (k, b64(FD + v)) for k, v in
             {'Bold': 'Boldonse-Regular.ttf', 'Out': 'Outfit-Regular.ttf', 'OutB': 'Outfit-Bold.ttf', 'PlexI': 'IBMPlexSerif-Italic.ttf'}.items())
# Holo Chrome palette per planetary day (Sun..Sat), same as the Short builder
DAYS = [('SUN', 'SUN', ['#fff0b8', '#ffd6f1', '#ffe7c2', '#fffbe8'], ['#ffd84a', '#ffb3d9', '#ffcf8a'], '#b77c00'),
        ('MON', 'MOON', ['#eef3fb', '#dfe6f2', '#f3eefe', '#ffffff'], ['#c9d6ea', '#e3d9ff', '#d6eef7'], '#5d6b86'),
        ('TUE', 'MARS', ['#ffd3d3', '#ffd6f1', '#ffe4d6', '#fff4ea'], ['#ff8a8a', '#ffb3d9', '#ffc1a1'], '#c8333b'),
        ('WED', 'MERCURY', ['#ffe2c2', '#fff0c4', '#ffd6e6', '#fff8ec'], ['#ffb066', '#ffe08a', '#ffb3cf'], '#c8620f'),
        ('THU', 'JUPITER', ['#cfe6ff', '#d8d0ff', '#bff3ff', '#eef8ff'], ['#7fb8ff', '#b9a8ff', '#8ae8ff'], '#2a68c8'),
        ('FRI', 'VENUS', ['#ccffe6', '#ffd6f1', '#bff3ff', '#fff4d6'], ['#7dffc0', '#ffb3e6', '#9ff0ff'], '#16935f'),
        ('SAT', 'SATURN', ['#d9d3ff', '#c9ccff', '#ead9ff', '#f5f2ff'], ['#9d8cff', '#b7a3ff', '#c9b8ff'], '#4d40c0')]
d = datetime.date.fromisoformat(L['date']); wd, ruler, stops, blobs, acc = DAYS[(d.weekday() + 1) % 7]
HTML = '''<!DOCTYPE html><html><head><meta charset="utf-8"><style>%s
html,body{margin:0}#st{position:relative;width:1920px;height:1080px;overflow:hidden;font-family:Out;color:#2a2540;background:linear-gradient(160deg,%s 0%%,%s 35%%,%s 70%%,%s 100%%)}
.blob{position:absolute;width:900px;height:900px;border-radius:50%%;filter:blur(120px);opacity:.65}
.grid{position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(255,255,255,.35) 0 2px,transparent 2px 64px),repeating-linear-gradient(90deg,rgba(255,255,255,.35) 0 2px,transparent 2px 64px)}
.glass{position:absolute;background:rgba(255,255,255,.5);border:2.5px solid rgba(255,255,255,.92);border-radius:44px;box-shadow:0 18px 50px rgba(90,79,138,.2)}
.chrome{font-family:Bold;line-height:1.25;background:linear-gradient(180deg,#fff 0%%,#9aa3c7 45%%,#fff 52%%,#6f789e 100%%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 5px 0 rgba(60,50,110,.55)) drop-shadow(0 0 2px rgba(60,50,110,.8))}
.lab{font:700 24px OutB;letter-spacing:.3em;color:#5a4f8a}.pill{display:inline-block;border-radius:999px;padding:12px 26px;font:700 24px OutB}
.dark{background:#2a2540;color:#fff}.light{background:rgba(255,255,255,.75)}.abs{position:absolute}
.row{font:700 40px/1.3 OutB;margin-top:24px}.txt{font:400 40px/1.4 Out;margin-top:22px;color:#3a3458}
</style></head><body><div id="st"><div class="blob" style="left:-200px;top:-200px;background:%s"></div><div class="blob" style="left:1100px;top:200px;background:%s"></div>
<div class="blob" style="left:400px;top:600px;background:%s"></div><div class="grid"></div>
<div class="abs lab" style="left:60px;top:44px" id="top"></div><div class="abs" style="right:60px;top:32px"><span class="pill light" id="chap"></span></div>
<div id="body"></div><div class="abs lab" style="left:0;right:0;bottom:36px;text-align:center;font-size:18px" id="foot"></div></div></body></html>''' % (
    ff, stops[0], stops[1], stops[2], stops[3], blobs[0], blobs[1], blobs[2])
esc = lambda s: str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
N = L['numbers']; DAY = L['day']; MON = d.strftime('%b').upper()
def body(seg, extra=None):
    k = seg['kind']
    if k == 'title':
        return f'''<div class="abs chrome" style="left:90px;top:190px;font-size:120px">{esc(seg['head'])}</div>
<div class="abs" style="left:96px;top:420px"><span class="pill dark" style="font-size:34px">{esc(seg['sub'])}</span></div>
<div class="abs" style="left:96px;top:520px;width:900px;font:700 34px/1.5 OutB;color:#3a3458">{esc(seg['note'])}</div>
<div class="abs chrome" style="right:180px;top:150px;font-size:520px;line-height:1">{N['universal_day']}</div>
<div class="abs lab" style="right:150px;top:760px">TODAY'S NUMBER · {N['universal_year']} YEAR</div>'''
    if k in ('numbers', 'codes'):
        big = N['universal_day'] if k == 'numbers' else '%d · %d' % (N['primary_chain'][-1], N['secondary_chain'][-1])
        fs = 420 if k == 'numbers' else 230
        return f'''<div class="abs chrome" style="left:90px;top:160px;font-size:{fs}px;line-height:1">{big}</div>
<div class="abs lab" style="left:110px;top:{720 if k == 'numbers' else 560}px">{'TODAY · ' + MON + ' %02d' % DAY if k == 'numbers' else 'CODE 1 · CODE 2'}</div>
<div class="glass" style="left:{780 if k == 'numbers' else 760}px;top:190px;width:{1050 if k == 'numbers' else 1070}px;padding:44px 54px"><div class="lab">{esc(seg['title'])}</div>
{''.join('<div class="row">%s</div>' % esc(l) for l in seg['lines'])}</div>'''
    if k in ('page', 'steps', 'recap'):
        lab = esc(seg.get('page', 'DAY %d' % DAY)); ttl = esc(seg['title'])
        rows = ''.join(('<div class="row" style="font-size:42px">%s</div>' if k != 'page' else '<div class="txt">%s</div>') % esc(l) for l in seg['lines'])
        return f'''<div class="glass" style="left:200px;top:150px;width:1420px;padding:50px 64px"><div class="lab">{lab}</div>
<div style="font:700 60px/1.2 OutB;margin-top:18px">{ttl}</div>{rows}</div>'''
    if k == 'exercise':
        s, n = extra['s'], seg['seconds']; left = n - s; cue = extra['cue']; second = s >= 120
        return f'''<div class="abs lab" style="left:0;right:0;top:130px;text-align:center">{esc(seg['title'])}</div>
<div class="abs chrome" style="left:0;right:0;top:190px;text-align:center;font-size:250px;line-height:1">{left // 60}:{left % 60:02d}</div>
<div class="abs" style="left:560px;top:500px;width:800px;height:22px;border-radius:11px;background:rgba(255,255,255,.6)"><div style="width:{s / n * 100:.1f}%;height:100%;border-radius:11px;background:{acc}"></div></div>
<div class="glass" style="left:260px;top:590px;width:1300px;padding:34px 50px;text-align:center;min-height:120px"><div style="font:400 40px/1.4 Out">{esc(cue)}</div></div>
<div class="abs" style="left:0;right:0;top:900px;display:flex;justify-content:center;gap:24px">
<span class="pill {'light' if second else 'dark'}" style="font-size:28px">CODE 1 · {L['primary']} → {N['primary_chain'][-1]}{'' if second else ' · NOW'}</span>
<span class="pill {'dark' if second else 'light'}" style="font-size:28px">CODE 2 · {L['secondary']} → {N['secondary_chain'][-1]}{' · NOW' if second else ''}</span></div>'''
    if k == 'outro':
        return f'''<div class="abs chrome" style="left:0;right:0;top:250px;text-align:center;font-size:110px">SEE YOU TOMORROW</div>
<div class="abs" style="left:0;right:0;top:560px;text-align:center">{''.join('<div class="row" style="font-size:46px">%s</div>' % esc(l) for l in seg['lines'])}</div>'''
    raise SystemExit('unknown kind ' + k)
tmp = tempfile.mkdtemp(); sr = 24000; parts = []; t0 = 0.0; chapters = []; track = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 1920, 'height': 1080}); pg.set_content(HTML); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
    pg.evaluate('([a,c]) => { document.getElementById("top").textContent = a; document.getElementById("foot").textContent = c }',
                ['DAILY NUMEROLOGY ✧ DAY %d · %s %02d, %d' % (DAY, MON, DAY, d.year), 'CHOOSE YOUR DESTINY · %s · %s' % (wd, ruler)])
    def shot(seg, path, extra=None):
        pg.evaluate('([h,c]) => { document.getElementById("body").innerHTML = h; document.getElementById("chap").textContent = c }', [body(seg, extra), seg['chapter'].upper()])
        pg.locator('#st').screenshot(path=path, type='jpeg', quality=92)
    for i, seg in enumerate(L['segments']):
        part = os.path.join(tmp, 'p%02d.mp4' % i)
        if seg['kind'] == 'exercise':
            n = seg['seconds']; cues = sorted(seg['cues'], key=lambda c: c['at']); fdir = os.path.join(tmp, 'ex'); os.makedirs(fdir)
            for s in range(n + 1):
                cue = [c for c in cues if c['at'] <= s][-1]['text'] if any(c['at'] <= s for c in cues) else ''
                shot(seg, '%s/f%03d.jpg' % (fdir, s), dict(s=s, cue=cue))
            dur = n + 2.0
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '1', '-i', fdir + '/f%03d.jpg', '-vf', 'fps=%d,format=yuv420p,tpad=stop_mode=clone:stop_duration=1' % FPS,
                            '-t', str(dur), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', part + '.tmp.mp4'], check=True)
            for c in cues:
                a, _ = say(c['text']); track.append((t0 + c['at'] + 0.3, a))
        else:
            a, _ = say(seg['voice']); dur = max(4.0, round(len(a) / sr + 1.4, 2)); track.append((t0 + 0.6, a))
            still = os.path.join(tmp, 's%02d.jpg' % i); shot(seg, still)
            if i == 0: shutil.copy(still, OUT + '-cover.jpg')
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', still, '-vf', 'format=yuv420p,loop=-1:1,trim=duration=%s,fade=t=in:st=0:d=0.4:color=white' % dur,
                            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', part + '.tmp.mp4'], check=True)
        os.replace(part + '.tmp.mp4', part); parts.append(part); chapters.append((t0, seg['chapter'])); t0 += dur
        print('segment', i, seg['kind'], round(dur, 1), flush=True)
    b.close()
lst = os.path.join(tmp, 'list.txt'); open(lst, 'w').write(''.join("file '%s'\n" % q for q in parts))
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', os.path.join(tmp, 'v.mp4')], check=True)
total = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', os.path.join(tmp, 'v.mp4')], capture_output=True, text=True).stdout)
mix = np.zeros(int((total + 1) * sr), np.float32)
for st, a in track:
    i = int(st * sr); mix[i:i + len(a)] += a[:len(mix) - i]
sf.write(os.path.join(tmp, 'voice.wav'), mix[:int(total * sr)], sr)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(tmp, 'v.mp4'), '-i', os.path.join(tmp, 'voice.wav'), '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                '-af', 'highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', OUT + '.tmp.mp4'], check=True)
os.replace(OUT + '.tmp.mp4', OUT + '.mp4')
# YouTube chapters: first at 0:00, each at least 10 s (short ones fold into the next)
ch = []
for st, name in chapters:
    if ch and st - ch[-1][0] < 10: continue
    ch.append((st, name))
fmt = lambda s: '%d:%02d' % (int(s) // 60, int(s) % 60)
open(OUT + '-chapters.txt', 'w').write('\n'.join('%s %s' % (fmt(0 if i == 0 else s), n) for i, (s, n) in enumerate(ch)) + '\n')
shutil.rmtree(tmp); print('ok', OUT + '.mp4', round(total, 1), 's')
