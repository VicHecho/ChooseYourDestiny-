# Daily Numerology · film a Short page: step its clock with window.seek(t), JPEG q92 frames, one MP4 per scene, concat.
# Usage: python3 dn_film_20261228.py <page.html> <out.mp4>                    (full 59 s film, silent)
#        python3 dn_film_20261228.py <page.html> <out_dir> --stills t1,t2,...  (check frames)
#        python3 dn_film_20261228.py <page.html> <cover.jpg> --cover          (the 9x16 cover)
import sys, os, subprocess, tempfile, shutil
from playwright.sync_api import sync_playwright
PAGE, OUT = os.path.abspath(sys.argv[1]), sys.argv[2]
STILLS = [float(x) for x in sys.argv[sys.argv.index('--stills') + 1].split(',')] if '--stills' in sys.argv else None
COVER = '--cover' in sys.argv
FPS = 30
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 1080, 'height': 1920}, device_scale_factor=1)
    pg.goto('file://' + PAGE + '#film'); pg.wait_for_function('window.__ready === true', timeout=20000)
    pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
    stage = pg.locator('#stage')
    if COVER:
        pg.evaluate('window.cover()'); pg.wait_for_timeout(100)
        stage.screenshot(path=OUT, type='jpeg', quality=92); print('cover', OUT); b.close(); sys.exit()
    if STILLS:
        os.makedirs(OUT, exist_ok=True)
        for t in STILLS:
            pg.evaluate('t => window.seek(t)', t); stage.screenshot(path='%s/still-%05.1f.jpg' % (OUT, t), type='jpeg', quality=92)
        print('stills', len(STILLS)); b.close(); sys.exit()
    scenes = [(s['s'], s['e']) for s in pg.evaluate('window.SCENES')]
    # --only 2,3 <parts_dir>: re-render just those scenes into parts_dir/sN.mp4 (same timings), then concat all parts
    ONLY = [int(x) for x in sys.argv[sys.argv.index('--only') + 1].split(',')] if '--only' in sys.argv else None
    tmp = sys.argv[sys.argv.index('--only') + 2] if ONLY else tempfile.mkdtemp(); parts = []; done = 0
    for si, (s, e) in enumerate(scenes):
        n = int(round(e * FPS)) - done  # frame-exact boundaries so the total is exactly 59 s
        if ONLY and si not in ONLY:
            parts.append(os.path.join(tmp, 's%d.mp4' % si)); done += n; continue
        fdir = os.path.join(tmp, 's%d' % si); os.makedirs(fdir, exist_ok=True)
        for i in range(n):
            pg.evaluate('t => window.seek(t)', (done + i) / FPS)
            stage.screenshot(path='%s/f%05d.jpg' % (fdir, i), type='jpeg', quality=92)
        done += n
        part = os.path.join(tmp, 's%d.mp4' % si)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', fdir + '/f%05d.jpg', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', part + '.tmp.mp4'], check=True)
        os.replace(part + '.tmp.mp4', part); parts.append(part); shutil.rmtree(fdir)
        print('scene', si, n, 'frames', flush=True)
    b.close()
    lst = os.path.join(tmp, 'list.txt'); open(lst, 'w').write(''.join("file '%s'\n" % q for q in parts))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', OUT + '.tmp.mp4'], check=True)
    os.replace(OUT + '.tmp.mp4', OUT); print('ok', OUT)
