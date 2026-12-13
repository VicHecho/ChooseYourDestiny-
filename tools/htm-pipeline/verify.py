#!/usr/bin/env python3
"""Check a built day before it ships.

usage: python3 verify.py days/d20/config.py [html_dir]

Checks every video: total runtime 59.0 s (first OM_SCENES string), the day's codes and pages are present,
no text left over from the previous day (its codes outside the shared 31-day table, its day label,
its module words, its wallpaper), and no "Discord" or "your dayplanner".
Exits non-zero on any failure.
"""
import glob, json, os, re, runpy, sys


def main(cfg_path, html_dir=None):
    C = runpy.run_path(cfg_path)
    html_dir = html_dir or C['OUT_DIR']
    codes = json.load(open('/home/claude/chooseyourdestiny-/shopify/book/codes-31.json'))
    cur = codes[C['DAY'] - 1]
    prv = codes[C['PREV_DAY'] - 1]
    prev_words = [w.strip() for w in re.split(r'[/·]', prv['module']) if len(w.strip()) > 3]
    prev_wall_sample = None
    for f in glob.glob(os.path.join(C['PREV_DIR'], '*.html')):
        m = re.search(r"const WALL(?:%d)? = 'data:image/jpeg;base64,([A-Za-z0-9+/=]{4000,})" % C['PREV_DAY'], open(f).read())
        if m:
            # sample from the middle of the image data: wallpapers that share a top design encode the same first few KB
            data = m.group(1)
            prev_wall_sample = data[len(data) // 2:len(data) // 2 + 200]
            break
    bad = 0
    for f in sorted(glob.glob(os.path.join(html_dir, '*.html'))):
        s = open(f, encoding='utf-8').read()
        probs = []
        sc = json.loads(re.search(r"window\.OM_SCENES = '(\[.*?\])';", s).group(1).replace("\\'", "'"))
        total = round(sum(x['dur'] for x in sc), 3)
        if total != 59.0:
            probs.append('total %.3f' % total)
        # strip the shared 31-day code table before looking for leftovers
        body = re.sub(r'const VAULT_CODES = \[.*?\];', '', s, flags=re.S)
        # shared code comments that name old days (history notes, not on screen)
        body = re.sub(r'// expansion opener from Day 30 on[^\n]*', '', body)
        body = re.sub(r'// ── std: promo-style background \(panning code field \+ affirmations\), Day 5 onward ──', '', body)
        for c in (cur['num'], cur['sec']):
            if body.count(c) < 1:
                probs.append('missing code ' + c)
        for c in (prv['num'], prv['sec']):
            if c in body:
                probs.append('previous code %s x%d' % (c, body.count(c)))
        pages_ok = C['PAGES_NEW'] in s
        if not pages_ok:
            probs.append('missing ' + C['PAGES_NEW'])
        for w in ['day %d' % C['PREV_DAY'], 'Day %d' % C['PREV_DAY'], 'GRID%d' % C['PREV_DAY'], 'WALL%d' % C['PREV_DAY']] + prev_words:
            n = len(re.findall(r'(?<![\w])' + re.escape(w) + r'(?![\w])', body))
            if n:
                probs.append('leftover %r x%d' % (w, n))
        if prev_wall_sample and prev_wall_sample in s:
            probs.append('previous wallpaper still embedded')
        for w in ['discord', 'your dayplanner']:
            if w in s.lower():
                probs.append('contains ' + w)
        codes_n = body.count(cur['num'])
        print(('OK  ' if not probs else 'FAIL') + '  %-45s %.1f s  code1 x%d  pages %s  %s' % (os.path.basename(f), total, codes_n, 'yes' if pages_ok else 'no', '; '.join(probs)))
        bad += bool(probs)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main(*sys.argv[1:])
