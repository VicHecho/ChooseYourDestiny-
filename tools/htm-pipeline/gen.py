#!/usr/bin/env python3
"""Turn the finished day N-1 HTML videos into day N.

usage: python3 gen.py days/d20/config.py

Everything shared (promo ending, book scene, cards, wallpaper-pack clip frames, runtime) is copied
byte for byte. Only the day-specific parts change:
  * day blocks: text between two anchors in the previous file is replaced by a JSX file from the day folder.
    The output wraps each block in DAYBLOCK markers, so the next day can use the markers as anchors.
  * the scene list (OM_SCENES): names and descriptions of the day scenes change, durations are kept,
    so every video stays exactly 59.0 s. Shared scenes (Book, Promo1-4) keep their text, with day/pages updated.
  * simple strings: day number, codes, pages, titles, component names, alt text.
  * images: the day wallpaper (re-encoded like the previous day's) and optional Glitch stills.
"""
import base64, io, json, os, re, runpy, sys
from PIL import Image

BEGIN = '// ══ DAYBLOCK BEGIN {} ══\n'
END = '// ══ DAYBLOCK END {} ══\n'


def datauri(path, quality=None):
    if quality:
        b = io.BytesIO()
        Image.open(path).convert('RGB').save(b, 'JPEG', quality=quality)
        raw = b.getvalue()
    else:
        raw = open(path, 'rb').read()
    return 'data:image/jpeg;base64,' + base64.b64encode(raw).decode()


def must_replace(s, old, new, count=None, label=''):
    n = s.count(old)
    if n == 0 or (count is not None and n != count):
        raise SystemExit('replace failed (%s): found %d of %r' % (label, n, old[:80]))
    return s.replace(old, new)


def main(cfg_path):
    C = runpy.run_path(cfg_path)
    day_dir = os.path.dirname(os.path.abspath(cfg_path))
    prev, cur = C['PREV_DAY'], C['DAY']
    wall_new = datauri(C['WALLPAPER'], C.get('WALL_QUALITY', 80))
    os.makedirs(C['OUT_DIR'], exist_ok=True)
    for v in C['VIDEOS']:
        s = open(os.path.join(C['PREV_DIR'], v['src']), encoding='utf-8').read()

        # 1. day blocks
        for i, (a, b, fn) in enumerate(v['blocks']):
            body = open(os.path.join(day_dir, fn), encoding='utf-8').read()
            ia = s.find(a)
            if ia < 0:
                raise SystemExit('%s: start anchor not found: %r' % (v['src'], a))
            ib = s.find(b, ia + len(a))
            if ib < 0:
                raise SystemExit('%s: end anchor not found: %r' % (v['src'], b))
            # markers from an earlier run are consumed too, so they never pile up
            if a.startswith('// ══ DAYBLOCK BEGIN'):
                end_marker_len = len(b) if b.startswith('// ══ DAYBLOCK END') else 0
                s = s[:ia] + BEGIN.format(i) + body + END.format(i) + s[ib + end_marker_len:]
            else:
                s = s[:ia] + BEGIN.format(i) + body + END.format(i) + s[ib:]

        # 2. scene list (the first OM_SCENES string is the real one)
        m = re.search(r"window\.OM_SCENES = '(\[.*?\])';", s)
        scenes = json.loads(m.group(1).replace("\\'", "'"))  # the page escapes apostrophes as \'
        new = v['scenes']
        shared_from = next(i for i, x in enumerate(scenes) if x['name'] == 'Book')
        if len(new) != shared_from:
            raise SystemExit('%s: %d day scenes given, previous day has %d' % (v['src'], len(new), shared_from))
        out = [{'name': n, 'dur': scenes[i]['dur'], 'desc': d} for i, (n, d) in enumerate(new)]
        for x in scenes[shared_from:]:
            x = dict(x)
            x['desc'] = x['desc'].replace(C['PAGES_PREV'], C['PAGES_NEW'])
            out.append(x)
        total = round(sum(x['dur'] for x in out), 3)
        if total != 59.0:
            raise SystemExit('%s: total %.3f s' % (v['src'], total))
        js = json.dumps(out, ensure_ascii=False, separators=(',', ':')).replace("'", "\\'")
        s = s[:m.start(1)] + js + s[m.end(1):]

        # 3. wallpaper: every copy of the previous day's embedded wallpaper
        old_walls = set(re.findall(r"const WALL(?:%d)? = '(data:image/jpeg;base64,[A-Za-z0-9+/=]+)'" % prev, s))
        for w in old_walls:
            s = s.replace(w, wall_new)

        # 4. glitch stills
        if v.get('stills'):
            m = re.search(r'const GSTILL = (\{.*?\});', s)
            d = {k: datauri(os.path.join(day_dir, p)) for k, p in v['stills'].items()}
            s = s[:m.start(1)] + json.dumps(d) + s[m.end(1):]

        # 5. strings
        for old, new_ in C['COMMON'] + v.get('replace', []):
            s = must_replace(s, old, new_, label=v['src'])
        for old, new_ in C.get('COMMON_OPTIONAL', []):
            s = s.replace(old, new_)

        open(os.path.join(C['OUT_DIR'], v['out']), 'w', encoding='utf-8').write(s)
        print('wrote', v['out'], len(s), 'bytes, total', total, 's')


if __name__ == '__main__':
    main(sys.argv[1])
