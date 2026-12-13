# Silent-voice preview render: frames via setT at FPS, theme music looped, mp4 1080x1920.
import sys, os, glob, asyncio, subprocess, urllib.parse, shutil
from playwright.async_api import async_playwright
folder, out = sys.argv[1], sys.argv[2]; FPS = 15; WORKERS = 4
html = glob.glob(folder + '/*.html')[0]; music = glob.glob(folder + '/*.m4a')[0]
tmp = '/home/claude/zgen/frames'; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
async def work(b, idxs):
    pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
    await pg.goto('file://' + urllib.parse.quote(html) + '?video=1'); await pg.wait_for_timeout(1500)
    for i in idxs:
        await pg.evaluate(f'setT({i / FPS})'); await pg.screenshot(path=f'{tmp}/f{i:05d}.jpg', type='jpeg', quality=88)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(); await pg.goto('file://' + urllib.parse.quote(html) + '?video=1'); await pg.wait_for_timeout(800)
        total = await pg.evaluate('EPV.total'); await pg.close()
        n = int(total * FPS)
        await asyncio.gather(*[work(b, range(k, n, WORKERS)) for k in range(WORKERS)])
        await b.close(); return total
total = asyncio.run(main())
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', tmp + '/f%05d.jpg', '-stream_loop', '-1', '-i', music,
    '-t', str(total), '-filter_complex', f'[1:a]volume=0.8,afade=t=in:d=1,afade=t=out:st={total-3}:d=3[a]', '-map', '0:v', '-map', '[a]',
    '-r', '30', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out], check=True)
print('done', total)
