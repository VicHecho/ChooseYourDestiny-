# Film the HTM 2027 example page: step its clock with window.seek(t), JPEG q92 frames, one MP4 per scene, concat.
# Usage: python3 film_htm2027_example_20261222.py <page.html> <out.mp4>       (full film)
#        python3 film_htm2027_example_20261222.py <page.html> <out_dir> --stills t1,t2,...
import sys, os, subprocess, tempfile, shutil
from playwright.sync_api import sync_playwright
PAGE, OUT = os.path.abspath(sys.argv[1]), sys.argv[2]
STILLS = [float(x) for x in sys.argv[sys.argv.index('--stills') + 1].split(',')] if '--stills' in sys.argv else None
FPS = 30
SCENES = [(0, 3.4), (3.4, 7.4), (7.4, 14.6), (14.6, 23.2), (23.2, 26.0), (26.0, 34.0)]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 1080, 'height': 1920}, device_scale_factor=1)
    pg.goto('file://' + PAGE + '#film'); pg.wait_for_function('window.__ready === true', timeout=20000)
    pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
    stage = pg.locator('#stage')
    if STILLS:
        os.makedirs(OUT, exist_ok=True)
        for t in STILLS:
            pg.evaluate('t => window.seek(t)', t); stage.screenshot(path='%s/still-%05.1f.jpg' % (OUT, t), type='jpeg', quality=92)
        print('stills', len(STILLS)); b.close(); sys.exit()
    tmp = tempfile.mkdtemp(); parts = []
    for si, (s, e) in enumerate(SCENES):
        fdir = os.path.join(tmp, 's%d' % si); os.makedirs(fdir)
        n = int(round((e - s) * FPS))
        for i in range(n):
            pg.evaluate('t => window.seek(t)', s + i / FPS)
            stage.screenshot(path='%s/f%05d.jpg' % (fdir, i), type='jpeg', quality=92)
        part = os.path.join(tmp, 's%d.mp4' % si)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', fdir + '/f%05d.jpg', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', part + '.tmp.mp4'], check=True)
        os.replace(part + '.tmp.mp4', part); parts.append(part); shutil.rmtree(fdir)
        print('scene', si, n, 'frames', flush=True)
    b.close()
    lst = os.path.join(tmp, 'list.txt'); open(lst, 'w').write(''.join("file '%s'\n" % q for q in parts))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', OUT + '.tmp.mp4'], check=True)
    os.replace(OUT + '.tmp.mp4', OUT); print('ok', OUT)
