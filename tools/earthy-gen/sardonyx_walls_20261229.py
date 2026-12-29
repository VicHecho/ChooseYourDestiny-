# Earthy Provisions free sardonyx-run wallpapers (desktop = the Augustus cameo, phone = the double Capricorn cameo), both The Met Open Access photos. 2026-12-29
import asyncio, base64, os
from playwright.async_api import async_playwright
R0 = '/home/claude/chooseyourdestiny-/earthy-provisions'
OUT = R0 + '/wallpapers'; os.makedirs(OUT, exist_ok=True)
ART = R0 + '/stones/sardonyx/art/'
b64 = lambda p: 'data:image/png;base64,' + base64.b64encode(open(p, 'rb').read()).decode()

def specimen(W, H, cut, latin, common, credit):
    phone = H > W
    return f"""<html><head><style>
*{{margin:0;padding:0}}body{{width:{W}px;height:{H}px;overflow:hidden;background:#f0c98a;font-family:'Liberation Serif',Georgia,serif;color:#3d2f22}}
.wrap{{position:absolute;inset:{60 if not phone else 70}px;border:3px solid #8a5a32;outline:1px solid #8a5a32;outline-offset:8px}}
img{{position:absolute;left:50%;transform:translateX(-50%);{'top:40px;height:calc(100% - 200px);width:auto;max-width:calc(100% - 120px)' if not phone else 'top:150px;height:calc(100% - 420px);width:auto;max-width:calc(100% - 80px)'};object-fit:contain}}
.lab{{position:absolute;{'left:60px;bottom:50px' if not phone else 'left:50px;bottom:60px;right:50px'};font-size:{30 if not phone else 34}px;line-height:1.35}}
.lab b{{font-size:{46 if not phone else 52}px;font-style:italic;font-weight:normal;display:block}}
.tag{{position:absolute;{'right:60px;bottom:50px;text-align:right' if not phone else 'left:50px;top:50px'};font-size:{22 if not phone else 26}px;letter-spacing:3px}}
</style></head><body><div class="wrap"><img src="{cut}">
<div class="lab"><b>{latin}</b>{common}<br>{credit}</div>
<div class="tag">EARTHY PROVISIONS<br>chooseyourdestiny.us</div></div></body></html>"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for kind, (W, H), args in [('desktop', (1920, 1080), (b64(ART + 'sardonyx-au-cutout-20261229.png'), 'Sardonyx', 'banded chalcedony · cameo of Augustus, ca. 41–54 CE', 'The Met 42.11.30 · public domain')),
                                   ('phone', (1080, 1920), (b64(ART + 'sardonyx-cp-cutout-20261229.png'), 'Sardonyx', 'cameo · a double Capricorn with Augustus', 'The Met 29.175.4 · public domain'))]:
            pg = await b.new_page(viewport={'width': W, 'height': H})
            await pg.set_content(specimen(W, H, *args)); await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'{OUT}/sardonyx-specimen-{kind}-20261229.png'); await pg.close()
        await b.close()
asyncio.run(main())
print([f for f in sorted(os.listdir(OUT)) if "sardonyx" in f])
