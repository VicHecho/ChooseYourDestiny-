# Daily Numerology · Full Day (16:9) look sample: two still frames in the Holo Chrome look, 2026-12-28.
# Not the builder: shows what the Full Day video will look like once tools/htm-long is reskinned.
# Usage: python3 dn_long_frames_sample_20261228.py <repo> <long-script.json> <out_dir>
import sys, os, json, base64
from playwright.sync_api import sync_playwright
REPO, SCRIPT, OUT = sys.argv[1:4]
L = json.load(open(SCRIPT)); seg = {s['id']: s for s in L['segments']}
FD = '/mnt/skills/examples/canvas-design/canvas-fonts/'
b64 = lambda p: base64.b64encode(open(p, 'rb').read()).decode()
ff = ''.join("@font-face{font-family:%s;src:url(data:font/ttf;base64,%s)}" % (k, b64(FD + v)) for k, v in
             {'Bold': 'Boldonse-Regular.ttf', 'Out': 'Outfit-Regular.ttf', 'OutB': 'Outfit-Bold.ttf', 'PlexI': 'IBMPlexSerif-Italic.ttf'}.items())
CSS = ff + '''html,body{margin:0}#st{position:relative;width:1920px;height:1080px;overflow:hidden;font-family:Out;color:#2a2540;
background:linear-gradient(160deg,#ccffe6 0%,#ffd6f1 35%,#bff3ff 70%,#fff4d6 100%)}
.blob{position:absolute;width:900px;height:900px;border-radius:50%;filter:blur(120px);opacity:.65}
.grid{position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(255,255,255,.35) 0 2px,transparent 2px 64px),repeating-linear-gradient(90deg,rgba(255,255,255,.35) 0 2px,transparent 2px 64px)}
.glass{position:absolute;background:rgba(255,255,255,.5);border:2.5px solid rgba(255,255,255,.92);border-radius:44px;box-shadow:0 18px 50px rgba(90,79,138,.2)}
.chrome{font-family:Bold;line-height:1.25;background:linear-gradient(180deg,#fff 0%,#9aa3c7 45%,#fff 52%,#6f789e 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 5px 0 rgba(60,50,110,.55)) drop-shadow(0 0 2px rgba(60,50,110,.8))}
.lab{font:700 24px OutB;letter-spacing:.3em;color:#5a4f8a}.pill{display:inline-block;border-radius:999px;padding:12px 26px;font:700 24px OutB}
.dark{background:#2a2540;color:#fff}.light{background:rgba(255,255,255,.75)}
.abs{position:absolute}'''
def page(body, chapter):
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div id="st">
<div class="blob" style="left:-200px;top:-200px;background:#7dffc0"></div><div class="blob" style="left:1100px;top:200px;background:#ffb3e6"></div>
<div class="blob" style="left:400px;top:600px;background:#9ff0ff"></div><div class="grid"></div>
<div class="abs lab" style="left:60px;top:44px">DAILY NUMEROLOGY ✧ DAY 1 · JAN 01, 2027</div>
<div class="abs" style="right:60px;top:32px"><span class="pill light">{chapter.upper()}</span></div>
{body}<div class="abs lab" style="left:0;right:0;bottom:36px;text-align:center;font-size:18px">CHOOSE YOUR DESTINY · FRI · VENUS</div></div></body></html>'''
num = seg['numbers']; cod = seg['codes']; ex = seg['exercise']
f1 = page(f'''<div class="abs chrome" style="left:90px;top:150px;font-size:150px">JAN 01</div>
<div class="abs chrome" style="left:180px;top:360px;font-size:420px;line-height:1">4</div>
<div class="abs lab" style="left:120px;top:860px">FOUNDATION DAY · 2027 = 11</div>
<div class="glass" style="left:760px;top:150px;width:1060px;padding:40px 50px">
 <div class="lab">{num['title']}</div>
 {''.join(f'<div style="font:700 38px/1.3 OutB;margin-top:26px">{l}</div>' for l in num['lines'])}</div>
<div class="glass" style="left:760px;top:600px;width:1060px;padding:40px 50px">
 <div class="lab">{cod['title']}</div>
 {''.join(f'<div style="font:700 38px/1.3 OutB;margin-top:26px">{l}</div>' for l in cod['lines'])}</div>''', num['chapter'])
f2 = page(f'''<div class="abs lab" style="left:0;right:0;top:150px;text-align:center">{ex['title']}</div>
<div class="abs chrome" style="left:0;right:0;top:220px;text-align:center;font-size:260px;line-height:1">1:12</div>
<div class="abs" style="left:560px;top:520px;width:800px;height:22px;border-radius:11px;background:rgba(255,255,255,.6)"><div style="width:40%;height:100%;border-radius:11px;background:#16935f"></div></div>
<div class="glass" style="left:260px;top:600px;width:1300px;padding:36px 50px;text-align:center">
 <div style="font:400 40px/1.4 Out">{ex['cues'][1]['text']}</div></div>
<div class="abs" style="left:0;right:0;top:880px;display:flex;justify-content:center;gap:24px">
 <span class="pill dark" style="font-size:28px">CODE 1 · 1845421 → 7 · NOW</span><span class="pill light" style="font-size:28px">CODE 2 · 845132489 → 8</span></div>''', ex['chapter'])
os.makedirs(OUT, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 1920, 'height': 1080})
    for name, h in (('numbers', f1), ('exercise', f2)):
        path = os.path.join(OUT, 'dn-day01-fullday-%s-sample-20261228.jpg' % name)
        pg.set_content(h); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(200)
        pg.locator('#st').screenshot(path=path, type='jpeg', quality=92); print(path)
    b.close()
