# Vic, Jan 1, 2027: "instead of legends, I'd like to see an exploration or even a list of influential Capricorns".
# Rewrites the three remaining Sunday Legend episodes (Ep 13, 20, 27) in place as "Influential Capricorns" list
# episodes, and the "Tomorrow/Up next" teasers in Ep 12, 19 and 26. Patches the existing folder files instead of
# regenerating them, so the catch-up wording and the Dec 29 promo lineup already in those folders stay.
# Usage: python3 patch_influential_20270101.py <old episodes_cap file> ; run from the repo root.
import sys, os, re, json, glob, importlib.util
sys.path.insert(0, 'tools/zodiac-gen')
import episodes_cap_20261222 as NEWM
NUM = NEWM.NUM
def title_lines(t):                                     # same as gen_cap_20261222.py (importing that file runs it)
    words, lines, cur = t.upper().replace("'", '’').split(), [], ''
    for w in words:
        if cur and len(cur) + 1 + len(w) > 12: lines.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    lines.append(cur)
    return lines
spec = importlib.util.spec_from_file_location('oldeps', sys.argv[1]); OLDM = importlib.util.module_from_spec(spec); spec.loader.exec_module(OLDM)
OLD = {e['n']: e for e in OLDM.EPS}; NEW = {e['n']: e for e in NEWM.EPS}
def rep(s, a, b, what):
    assert a in s, (what, a[:70]); return s.replace(a, b)
LEGEND_JS_OLD = 'function legendScene(p){const d=AD(),sc=zsc(),'
LEGEND_JS_NEW = 'function legendScene(p){const d0=AD(),d=d0.people?d0.people[Math.min(PG(),d0.people.length-1)]:d0,sc=zsc(),'
for n in (13, 20, 27):
    o, e = OLD[n], NEW[n]; ymd = e['date'].replace('-', ''); folder = 'the-zodiac/' + e['date']
    md_path = glob.glob(folder + '/*-posts-*.md')[0]; md = open(md_path, encoding='utf-8').read()
    md = rep(md, o['title'] + ' · ' + o['strand'], e['title'] + ' · Influential Capricorns (Sunday)', 'md header')
    for a, b in [(o['hook'], e['hook']), (o['main'], e['main']), (' '.join(o['bump']), ' '.join(e['bump'])), (o['tags'], e['tags'])]:
        md = rep(md, a, b, 'md ' + n.__str__())
    md = md.replace(o['title'], e['title'])
    open(md_path, 'w', encoding='utf-8').write(md)
    h_old = glob.glob(folder + '/*.html')[0]; h = open(h_old, encoding='utf-8').read()
    a = h.index('window.EPV=') + len('window.EPV='); b = h.index('};', a) + 1
    epv = json.loads(h[a:b])
    epv.update(titleHTML='EP %d<br>' % n + '<br>'.join(title_lines(e['title'])),
               titleLine='The Zodiac. Capricorn. Episode %s: %s.' % (NUM[n], e['title']), tag='EP %d · CAPRICORNS' % n,
               pages=e['pages'], pageOf=e['pageOf'], src=e['src'], artData=e['artData'],
               bump=[x.upper().replace("'", '’') for x in e['bump']])
    epv['endHTML'] = rep(epv['endHTML'], '<br>'.join(o['src_short']), '<br>'.join(e['src_short']), 'endHTML')
    h = h[:a] + json.dumps(epv, ensure_ascii=False, indent=1) + h[b:]
    h = re.sub(r'<title>[^<]*</title>', '<title>Capricorn · The Zodiac · Ep %d · %s %s</title>' % (n, e['title'], ymd), h)
    if LEGEND_JS_NEW not in h: h = rep(h, LEGEND_JS_OLD, LEGEND_JS_NEW, 'legendScene')
    h_new = '%s/The Zodiac Cap Ep%d %s %s.html' % (folder, n, re.sub(r'[^A-Za-z0-9 ]', '', e['title'].replace(',', '')).title(), ymd)
    open(h_new, 'w', encoding='utf-8').write(h)
    if h_new != h_old: os.remove(h_old)
    print(n, md_path, '->', h_new)
for n in (12, 19, 26):
    o, e = OLD[n], NEW[n]; folder = 'the-zodiac/' + e['date']
    md_path = glob.glob(folder + '/*-posts-*.md')[0]; md = open(md_path, encoding='utf-8').read()
    md = re.sub(r'(Tomorrow|Up next): ' + re.escape(o['next']) + r'\.', lambda m: '%s: %s.' % (m.group(1), e['next']), md)
    assert e['next'] in md, n
    open(md_path, 'w', encoding='utf-8').write(md)
    h_path = glob.glob(folder + '/*.html')[0]; h = open(h_path, encoding='utf-8').read()
    h = re.sub(r'(TOMORROW|UP NEXT) · ' + re.escape(o['next_card']), lambda m: '%s · %s' % (m.group(1), e['next_card']), h)
    assert e['next_card'] in h, n
    open(h_path, 'w', encoding='utf-8').write(h)
    print(n, 'teaser ->', e['next'])
