# Earthy Provisions free wallpapers (desktop 1920x1080, phone 1080x1920): PROVISIONS desktop + Utah juniper specimen.
import asyncio, base64, os
from playwright.async_api import async_playwright
R0 = '/home/claude/chooseyourdestiny-/earthy-provisions'
OUT = R0 + '/wallpapers'; os.makedirs(OUT, exist_ok=True)
b64 = lambda p: 'data:image/png;base64,' + base64.b64encode(open(p, 'rb').read()).decode()
CUT = b64(R0 + '/plants/utah-juniper/art/utah-juniper-branch-cutout-20261206.png')
DOOD = b64(R0 + '/pilot-turquoise-20261204/vic-doodle-20261204.png')

def desk(W, H):
    phone = H > W
    ico = ''.join('<div class="ic"><i style="background:%s"></i><span>%s</span></div>' % (c, n) for n, c in
                  [('Stones', '#3fd0c0'), ('Herbs', '#6ac46a'), ('Cultures', '#d7a35a'), ('LOCATOR.EXE', '#1e5fd0'), ('README.TXT', '#fff')])
    return f"""<html><head><style>
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:{W}px;height:{H}px;overflow:hidden;font-family:Tahoma,'Liberation Sans',Arial;
background:#008080 repeating-linear-gradient(0deg,rgba(0,0,0,.05) 0 2px,transparent 2px 4px)}}
.icons{{position:absolute;left:{40 if not phone else 50}px;top:{40 if not phone else 160}px;display:flex;flex-direction:column;gap:{34 if not phone else 46}px}}
.ic{{width:{120 if not phone else 150}px;text-align:center;color:#fff;font-size:{18 if not phone else 24}px}}
.ic i{{display:block;width:{56 if not phone else 70}px;height:{44 if not phone else 56}px;margin:0 auto 8px;border:3px solid #000;box-shadow:inset 0 -10px 0 rgba(0,0,0,.2)}}
.w{{position:absolute;{'right:70px;top:110px;width:960px' if not phone else 'left:60px;right:60px;top:820px'};background:#c0c0c0;border:4px solid;border-color:#fff #000 #000 #fff;box-shadow:10px 10px 0 rgba(0,0,0,.35)}}
.t{{height:{46 if not phone else 56}px;background:linear-gradient(90deg,#000080,#1084d0);color:#fff;font-weight:bold;font-size:{24 if not phone else 28}px;display:flex;align-items:center;padding:0 14px}}
.t b{{margin-left:auto;display:flex;gap:6px}}.t b i{{width:30px;height:28px;background:#c0c0c0;border:2px solid;border-color:#fff #000 #000 #fff}}
.f{{margin:16px;padding:16px;background:linear-gradient(#5b1b12,#8a2a1b);border:8px double #d7a35a}}
.f div{{background:#f0c98a;height:{560 if not phone else 600}px;display:flex;align-items:center;justify-content:center}}
.f img{{max-width:96%;max-height:96%}}
.cap{{padding:0 18px 16px;font-size:{20 if not phone else 24}px;color:#222}}
.task{{position:absolute;left:0;right:0;bottom:0;height:{56 if not phone else 90}px;background:#c0c0c0;border-top:3px solid #fff;display:flex;align-items:center;padding:0 10px;gap:10px;font-weight:bold;font-size:{22 if not phone else 28}px}}
.task span{{border:3px solid;border-color:#fff #000 #000 #fff;padding:6px 16px}}
.logo{{position:absolute;{'left:200px;bottom:110px' if not phone else 'left:60px;top:200px;right:60px;text-align:right'};color:#fff;text-shadow:4px 4px 0 #003c3c}}
.logo h1{{font-size:{86 if not phone else 92}px;letter-spacing:4px;line-height:1}}.logo p{{font-size:{28 if not phone else 32}px;margin-top:12px;opacity:.9}}
</style></head><body>
<div class="icons">{ico}</div>
<div class="logo"><h1>EARTHY<br>PROVISIONS</h1><p>chooseyourdestiny.us</p></div>
<div class="w"><div class="t">UTAH_JUNIPER.TXT · Specimen<b><i></i><i></i><i></i></b></div><div class="f"><div><img src="{CUT}"></div></div>
<div class="cap">Juniperus osteosperma · after Sargent (1905)</div></div>
<div class="task"><span>▣ Start</span><span>UTAH_JUNIPER.TXT</span></div></body></html>"""

def specimen(W, H):
    phone = H > W
    return f"""<html><head><style>
*{{margin:0;padding:0}}body{{width:{W}px;height:{H}px;overflow:hidden;background:#f0c98a;font-family:'Liberation Serif',Georgia,serif;color:#3d2f22}}
.wrap{{position:absolute;inset:{60 if not phone else 70}px;border:3px solid #8a5a32;outline:1px solid #8a5a32;outline-offset:8px}}
img{{position:absolute;{'left:50%;top:40px;transform:translateX(-50%);height:calc(100% - 200px);width:auto;max-width:calc(100% - 120px);object-fit:contain' if not phone else 'left:-40px;top:330px;width:1180px;transform:rotate(-58deg);transform-origin:center'}}}
.lab{{position:absolute;{'left:60px;bottom:50px' if not phone else 'left:50px;bottom:60px;right:50px'};font-size:{30 if not phone else 34}px;line-height:1.35}}
.lab b{{font-size:{46 if not phone else 52}px;font-style:italic;font-weight:normal;display:block}}
.tag{{position:absolute;{'right:60px;bottom:50px;text-align:right' if not phone else 'left:50px;top:50px'};font-size:{22 if not phone else 26}px;letter-spacing:3px}}
</style></head><body><div class="wrap"><img src="{CUT}">
<div class="lab"><b>Juniperus osteosperma</b>Utah juniper · bone seed<br>after C. S. Sargent, 1905</div>
<div class="tag">EARTHY PROVISIONS<br>chooseyourdestiny.us</div></div></body></html>"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, fn in [('earthy-provisions-desktop', desk), ('utah-juniper-specimen', specimen)]:
            for kind, (W, H) in [('desktop', (1920, 1080)), ('phone', (1080, 1920))]:
                pg = await b.new_page(viewport={'width': W, 'height': H})
                await pg.set_content(fn(W, H)); await pg.wait_for_timeout(500)
                await pg.screenshot(path=f'{OUT}/{name}-{kind}-20261206.png'); await pg.close()
        await b.close()
asyncio.run(main())
print(sorted(os.listdir(OUT)))
