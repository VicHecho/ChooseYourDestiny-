"""Earthy Provisions wallpaper pack v2 (2026-12-08): six designs, phone 1170x2532 + desktop 2560x1440 (JPEG).
Designs: desktop95 (Win95 desktop), specimen (paper plate), night (dark specimen), bsod (end screen),
cones (seed cones close-up), plate (Sargent 1905 original). Art: Sargent 1905, public domain, recoloured in code.
Out: shopify/wallpapers/earthy-20261208/cyd-wp-earthy-<design>-phone.jpg / -desktop.jpg
"""
import asyncio, base64, os
from playwright.async_api import async_playwright

R = '/home/claude/chooseyourdestiny-'
A = R + '/earthy-provisions/plants/utah-juniper/art/'
OUT = R + '/shopify/wallpapers/earthy-20261208'; os.makedirs(OUT, exist_ok=True)
b64 = lambda p: 'data:image/png;base64,' + base64.b64encode(open(p, 'rb').read()).decode()
CUT = b64(A + 'utah-juniper-branch-cutout-20261206.png')
CONES = b64(A + 'utah-juniper-cones-closeup-20261206.png')
PLATE = b64(A + 'sargent-utah-juniper-1905-20261206.png')
DOOD = b64(R + '/earthy-provisions/pilot-turquoise-20261204/vic-doodle-20261204.png')

BASE = "*{margin:0;padding:0;box-sizing:border-box}body{width:100vw;height:100vh;overflow:hidden;position:relative}"

def desktop95(p):
    ico = ''.join(f'<div class="ic"><i style="background:{c}"></i><span>{n}</span></div>' for n, c in
                  [('Stones', '#3fd0c0'), ('Herbs', '#6ac46a'), ('Cultures', '#d7a35a'), ('LOCATOR.EXE', '#1e5fd0'), ('README.TXT', '#fff')])
    if p:
        lay = ".icons{left:5vw;top:8vh}.w{left:6vw;right:6vw;top:52vh}.f div{height:24vh}.logo{right:6vw;top:9vh;text-align:right}.logo h1{font-size:10.5vw}.logo p{font-size:3.4vw}"
    else:
        lay = ".icons{left:2.2vw;top:4vh}.w{right:4vw;top:10vh;width:44vw}.f div{height:50vh}.logo{left:11vw;bottom:14vh}.logo h1{font-size:5.4vw}.logo p{font-size:1.6vw}"
    return f"""<style>{BASE}body{{font-family:Tahoma,'Liberation Sans',Arial;background:#008080 repeating-linear-gradient(0deg,rgba(0,0,0,.05) 0 2px,transparent 2px 4px)}}
.icons{{position:absolute;display:flex;flex-direction:column;gap:{'3.4vh' if p else '4vh'}}}.ic{{width:{'20vw' if p else '7vw'};text-align:center;color:#fff;font-size:{'3vw' if p else '1.05vw'}}}
.ic i{{display:block;width:{'11vw' if p else '3.4vw'};height:{'8.5vw' if p else '2.6vw'};margin:0 auto 6px;border:2px solid #000;box-shadow:inset 0 -6px 0 rgba(0,0,0,.2)}}
.w{{position:absolute;background:#c0c0c0;border:3px solid;border-color:#fff #000 #000 #fff;box-shadow:8px 8px 0 rgba(0,0,0,.35)}}
.t{{height:{'5.6vw' if p else '2.4vw'};background:linear-gradient(90deg,#000080,#1084d0);color:#fff;font-weight:bold;font-size:{'3vw' if p else '1.15vw'};display:flex;align-items:center;padding:0 10px}}
.t b{{margin-left:auto;display:flex;gap:4px}}.t b i{{width:{'3.4vw' if p else '1.4vw'};height:{'3vw' if p else '1.3vw'};background:#c0c0c0;border:2px solid;border-color:#fff #000 #000 #fff}}
.f{{margin:10px;padding:10px;background:linear-gradient(#5b1b12,#8a2a1b);border:6px double #d7a35a}}.f div{{background:#f0c98a;display:flex;align-items:center;justify-content:center}}
.f img{{max-width:96%;max-height:96%}}.cap{{padding:0 12px 10px;font-size:{'2.6vw' if p else '1vw'};color:#222}}
.task{{position:absolute;left:0;right:0;bottom:0;height:{'6vh' if p else '5vh'};background:#c0c0c0;border-top:2px solid #fff;display:flex;align-items:center;padding:0 8px;gap:8px;font-weight:bold;font-size:{'3.2vw' if p else '1.1vw'}}}
.task span{{border:2px solid;border-color:#fff #000 #000 #fff;padding:4px 12px}}.task em{{margin-left:auto;font-style:normal;border:2px solid;border-color:#808080 #fff #fff #808080;padding:4px 12px;font-weight:normal}}
.logo{{position:absolute;color:#fff;text-shadow:3px 3px 0 #003c3c}}.logo h1{{letter-spacing:2px;line-height:1}}.logo p{{margin-top:8px;opacity:.9}}{lay}</style>
<div class="icons">{ico}</div><div class="logo"><h1>EARTHY<br>PROVISIONS</h1><p>chooseyourdestiny.us</p></div>
<div class="w"><div class="t">UTAH_JUNIPER.TXT · Specimen<b><i></i><i></i><i></i></b></div><div class="f"><div><img src="{CUT}"></div></div>
<div class="cap">Juniperus osteosperma · after Sargent (1905)</div></div>
<div class="task"><span>▣ Start</span><span>UTAH_JUNIPER.TXT</span><em>12:30 PM</em></div>"""

def specimen(p, dark=False):
    bg, ink, line = ('#0f1d17', '#e9dcc0', '#6f8f6a') if dark else ('#f0c98a', '#3d2f22', '#8a5a32')
    img = (".im{left:50%;top:45%;width:96vh;transform:translate(-50%,-50%) rotate(-58deg)}" if p
           else ".im{left:50%;top:44%;height:74vh;transform:translate(-50%,-50%)}")
    lab = ".lab{left:7vw;bottom:5vh;font-size:4.2vw}.lab b{font-size:6.4vw}.tag{left:7vw;top:4.5vh;font-size:3vw}" if p else \
          ".lab{left:4vw;bottom:6vh;font-size:1.7vw}.lab b{font-size:2.6vw}.tag{right:4vw;bottom:6vh;text-align:right;font-size:1.15vw}"
    glow = "filter:drop-shadow(0 0 30px rgba(150,200,140,.25))" if dark else ""
    return f"""<style>{BASE}body{{background:{bg};font-family:'Liberation Serif',Georgia,serif;color:{ink}}}
.wrap{{position:absolute;inset:{'3.2vh 5vw' if p else '4vh 2.6vw'};border:2px solid {line};outline:1px solid {line};outline-offset:6px}}
.im{{position:absolute;{glow}}}.lab,.tag{{position:absolute;line-height:1.35;background:{bg}e6;padding:{'1.2vh 3vw' if p else '0'};box-shadow:0 0 24px 18px {bg}e6}}.lab b{{font-style:italic;font-weight:normal;display:block}}.tag{{letter-spacing:3px}}{img}{lab}</style>
<div class="wrap"><img class="im" src="{CUT}"><div class="lab"><b>Juniperus osteosperma</b>Utah juniper · bone seed<br>after C. S. Sargent, 1905</div>
<div class="tag">EARTHY PROVISIONS<br>chooseyourdestiny.us</div></div>"""

def bsod(p):
    return f"""<style>{BASE}body{{background:#000;color:#e8e8e8;font-family:'DejaVu Sans Mono',monospace;display:flex;flex-direction:column;justify-content:center;padding:{'0 8vw' if p else '0 9vw'}}}
.d{{width:{'62vw' if p else '22vw'};opacity:.95;margin-bottom:{'4vh' if p else '5vh'}}}
h1{{font-size:{'4.6vw' if p else '1.9vw'};font-weight:normal;line-height:1.5;max-width:{'84vw' if p else '52vw'}}}
.pc{{margin:{'4vh' if p else '5vh'} 0;font-size:{'4vw' if p else '1.6vw'}}}
.sm{{font-size:{'2.9vw' if p else '1.05vw'};line-height:1.7;color:#9a9a9a;max-width:{'84vw' if p else '48vw'}}}
.sm b{{color:#e8e8e8;font-weight:normal}}.br{{color:#3fd0c0}}</style>
<img class="d" src="{DOOD}">
<h1>Your mind ran into something old and needs to restart. We're just collecting the sources.</h1>
<div class="pc">100% complete</div>
<div class="sm">Open the files yourself at <b>chooseyourdestiny.us</b><br>If you call a support person, give them this info:<br>Show: <b class="br">EARTHY PROVISIONS</b><br>Stop code: <b>ONE_OF_THE_EARTHS_PROVISIONS</b></div>"""

def cones(p):
    return f"""<style>{BASE}body{{background:radial-gradient(ellipse at 50% 45%,#f4d9a6 0,#e0b674 55%,#a9773f 100%);font-family:'Liberation Serif',Georgia,serif;color:#3d2f22}}
img{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);{'height:104vh' if p else 'width:104vw'}}}
.lab{{background:rgba(240,201,138,.88);padding:{'2.4vh 5vw' if p else '2.2vh 2vw'};border-radius:4px}}
.lab{{position:absolute;{'left:5vw;right:5vw;bottom:4vh;font-size:3.6vw' if p else 'right:3vw;bottom:5vh;text-align:right;font-size:1.3vw'};line-height:1.4}}.lab b{{display:block;font-style:italic;font-weight:normal;font-size:{'6vw' if p else '2.3vw'}}}</style>
<img src="{CONES}"><div class="lab"><b>Bone seed</b>Utah juniper cones · bluish brown under a waxy bloom<br>EARTHY PROVISIONS · chooseyourdestiny.us</div>"""

def plate(p):
    return f"""<style>{BASE}body{{background:#efe6d2;font-family:'Liberation Serif',Georgia,serif;color:#2b2620}}
.pl{{position:absolute;left:50%;top:{'44%' if p else '46%'};transform:translate(-50%,-50%) {'rotate(90deg)' if p else ''};{'width:84vh;max-width:none' if p else 'height:78vh'};mix-blend-mode:multiply}}
.cap{{position:absolute;z-index:2;left:0;right:0;bottom:{'4.5vh' if p else '5vh'};text-align:center;font-size:{'3.4vw' if p else '1.25vw'};letter-spacing:2px}}
.cap b{{display:block;font-size:{'5.4vw' if p else '2vw'};font-weight:normal;font-style:italic;letter-spacing:0;margin-bottom:6px}}
.no{{position:absolute;z-index:2;{'top:3.5vh' if p else 'top:5vh'};left:0;right:0;text-align:center;font-size:{'3vw' if p else '1.1vw'};letter-spacing:6px}}</style>
<div class="no"><span style="background:#efe6d2;padding:4px 14px">PLATE · UTAH JUNIPER</span></div><img class="pl" src="{PLATE}">
<div class="cap"><b>Branch of Utah Juniper</b>C. S. SARGENT · MANUAL OF THE TREES OF NORTH AMERICA · 1905</div>"""

DESIGNS = {'desktop95': desktop95, 'specimen': specimen, 'night': lambda p: specimen(p, dark=True), 'bsod': bsod, 'cones': cones, 'plate': plate}

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        for name, fn in DESIGNS.items():
            for kind, (W, H) in [('phone', (585, 1266)), ('desktop', (1280, 720))]:
                pg = await b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=2)
                await pg.set_content('<html><body>' + fn(kind == 'phone') + '</body></html>'); await pg.wait_for_timeout(300)
                await pg.screenshot(path=f'{OUT}/cyd-wp-earthy-{name}-{kind}.jpg', type='jpeg', quality=92); await pg.close()
            print('ok', name)
        await b.close()
asyncio.run(main())
