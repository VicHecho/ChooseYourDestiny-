# Capricorn wallpaper options (Dec 17): scene stills (summit, lead tile) + looping motion backgrounds,
# drawn from the Capricorn engine (cap-engine-20261222.html) by stepping its clock.
# Usage: python3 cap_walls_options_20261217.py <engine.html> <outdir>
import asyncio, sys, os, subprocess
from playwright.async_api import async_playwright
ENG, OUT = sys.argv[1], sys.argv[2]
FPS, LOOP = 30, 64/6          # print drifts one 64-px tile every 10.667 s
async def page(b, w, h):
    pg = await b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=3)
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto('file://' + ENG + '?video&t=0'); await pg.wait_for_timeout(1200)
    await pg.add_style_tag(content='body>*:not(canvas){display:none!important}')
    await pg.wait_for_timeout(200)
    return pg, errs
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, (w, h) in {'phone': (360, 780), 'desktop': (640, 360)}.items():
            pg, errs = await page(b, w, h)
            for scene, js in {'summit': "EPV.art='archer';setTL([[0,10,'myth']]);setT(9.6)", 'lead': "EPV.art='tin';setTL([[0,10,'myth']]);setT(2)"}.items():
                await pg.evaluate(js); await pg.wait_for_timeout(100)
                await pg.screenshot(path=f'{OUT}/capricorn-{scene}-{name}-20261217.png')
            print(name, errs); await pg.close()
        for name, (w, h) in {'tiktok': (360, 640), 'horizontal': (640, 360)}.items():
            pg, errs = await page(b, w, h)
            fr = f'{OUT}/fr-{name}'; os.makedirs(fr, exist_ok=True)
            n = round(LOOP * FPS)
            for i in range(n):
                await pg.evaluate(f"setTL([[0,999,'codex']]);setT({i/FPS})")
                await pg.screenshot(path=f'{fr}/{i:04d}.jpg', type='jpeg', quality=92)
            print(name, n, errs); await pg.close()
        await b.close()
asyncio.run(main())
for name in ('tiktok', 'horizontal'):
    fr = f'{OUT}/fr-{name}'; mp4 = f'{OUT}/capricorn-{name}-motion-bg-20261217.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{fr}/%04d.jpg', '-c:v', 'libx264',
                    '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', mp4 + '.tmp.mp4'], check=True)
    os.replace(mp4 + '.tmp.mp4', mp4)
    gif = f'{OUT}/capricorn-{name}-motion-bg-20261217.gif'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mp4, '-vf',
                    'fps=15,scale=iw/2:-1:flags=neighbor,split[a][b];[a]palettegen=max_colors=32[p];[b][p]paletteuse=dither=none', gif], check=True)
