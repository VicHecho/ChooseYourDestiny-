#!/usr/bin/env python3
"""Contact sheet of one HTM video: seeks to each time and screenshots the 1080x1920 stage.

usage: python3 shoot.py "<file.html>" <out.jpg> [t1,t2,...]   (default 8 frames spread over the day scenes)

unpkg (React, Babel, three) is served from rt/node_modules, so no outside network is needed.
Google Fonts requests are dropped (fallback fonts render instead; layout is close but not exact).
Prints any page errors; exits 1 if there are some.
"""
import os, sys, functools, http.server, threading, socketserver
from playwright.sync_api import sync_playwright
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
NM = os.path.join(HERE, 'rt', 'node_modules')
MIME = {'.js': 'application/javascript', '.mjs': 'application/javascript', '.css': 'text/css'}


def unpkg(route):
    url = route.request.url.split('?')[0]
    rest = url.split('unpkg.com/', 1)[1]
    pkg, path = (rest.split('/', 2)[0] + '/' + rest.split('/', 2)[1], rest.split('/', 2)[2]) if rest.startswith('@') else (rest.split('/', 1)[0], rest.split('/', 1)[1])
    name = pkg.rsplit('@', 1)[0]
    f = os.path.join(NM, name, path)
    if not os.path.exists(f):
        return route.fulfill(status=404, body='missing ' + f)
    route.fulfill(status=200, body=open(f, 'rb').read(), headers={'content-type': MIME.get(os.path.splitext(f)[1], 'application/octet-stream'), 'access-control-allow-origin': '*'})


def main(html, out, times=None):
    d, name = os.path.split(os.path.abspath(html))
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=d)
    handler.log_message = lambda *a: None
    srv = socketserver.TCPServer(('127.0.0.1', 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    port = srv.server_address[1]
    errs = []
    times = [float(x) for x in times.split(',')] if times else [1.5, 6, 12, 18, 24, 30, 36, 44]
    shots = []
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader'])
        pg = b.new_page(viewport={'width': 1300, 'height': 2300}, device_scale_factor=1)
        pg.route('https://unpkg.com/**', unpkg)
        pg.route('https://fonts.googleapis.com/**', lambda r: r.fulfill(status=200, body='', headers={'content-type': 'text/css'}))
        pg.route('https://fonts.gstatic.com/**', lambda r: r.abort())
        pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:300]))
        pg.on('console', lambda m: m.type == 'error' and errs.append('console: ' + m.text[:300]))
        from urllib.parse import quote
        pg.goto('http://127.0.0.1:%d/%s' % (port, quote(name)), wait_until='load', timeout=120000)
        pg.wait_for_selector('[data-om-sync-seek]', timeout=120000)
        pg.wait_for_timeout(1500)
        root = pg.locator('[data-om-exportable-video-with-duration-secs]').first
        for t in times:
            pg.evaluate("t => { const el = document.querySelector('[data-om-sync-seek]'); el.dispatchEvent(new CustomEvent('data-om-seek-to-time-frame', {detail: {time: t, sync: true}})); }", t)
            pg.evaluate("() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))")
            pg.wait_for_timeout(150)
            fn = out + '.%05.1f.png' % t
            root.screenshot(path=fn)
            shots.append(fn)
        b.close()
    srv.shutdown()
    ims = [Image.open(f).convert('RGB').resize((270, 480)) for f in shots]
    cols = 4
    sheet = Image.new('RGB', (270 * cols, 480 * ((len(ims) + cols - 1) // cols)), (0, 0, 0))
    for i, im in enumerate(ims):
        sheet.paste(im, ((i % cols) * 270, (i // cols) * 480))
    sheet.save(out, quality=88)
    for f in shots:
        os.remove(f)
    for e in errs:
        print(e)
    print('sheet', out, 'errors', len(errs))
    return 1 if errs else 0


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:]))
