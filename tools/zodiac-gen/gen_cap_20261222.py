import json, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(__file__))
from episodes_cap_20261222 import EPS, NUM, PROMO_LINE, PROMO_CAP

REPO = '/home/claude/chooseyourdestiny-/the-zodiac'
ZG = '/home/claude/zgen'
BASE = open(ZG + '/cap-engine-20261222.html', encoding='utf-8').read()
ART = open(ZG + '/art-cap-20261222.js', encoding='utf-8').read()
KIT = ZG + '/cap-kit'   # wall-phone.png, htm-cover.jpg, logo, theme
ASSETS = ['wall-phone.png', 'htm-cover.jpg', 'cyd-wordmark-glow-20261201.png', 'cap-theme-20261222.m4a']
SPLIT = r'(?<=[.!?:])\s+(?=[A-Z])'

eng = BASE.replace('function draw(){', ART + '\nfunction draw(){', 1)
eng = eng.replace("const ART={archer:mythScene,tin:tinScene};(ART[", "(ART_ALL[", 1)
eng = eng.replace("print(true);(ART_ALL[(window.EPV||{}).art]||mythScene)((T-(window._segStart||0))/(window._segDur||30))}", "print(true);cx.save();cx.translate(0,Math.round(H*0.07));(ART_ALL[(window.EPV||{}).art]||mythScene)((T-(window._segStart||0))/(window._segDur||30));cx.restore()}", 1)
assert 'cx.translate(0,Math.round(H*0.07))' in eng
old_myth = eng[eng.index(" if(scene==='myth'){const k=(L.m2"):]
old_myth = old_myth[:old_myth.index('\n') + 1]
new_myth = (" if(scene==='myth'){const ms=L.ms||[L.m1||seg[0]+0.4,L.m2||1e9];let si=0;for(let i=0;i<ms.length;i++)if(t>=ms[i]-0.3)si=i;"
            "const po=V.pageOf||[0,1];const pg=Math.min(po[Math.min(si,po.length-1)],V.pages.length-1);window._page=pg;"
            "const ps=ms[po.indexOf(pg)]||seg[0]+0.4;who.textContent=V.tag;txt.textContent=typed(V.pages[pg],ps,t);src.textContent='SOURCES · '+V.src}\n")
eng = eng.replace(old_myth, new_myth, 1)
assert 'ART_ALL[' in eng and 'window._page=pg' in eng
cfg_start, cfg_end = eng.index('window.EPV={'), eng.index('};\n</script>', eng.index('window.EPV={')) + 2

def title_lines(t):
    words, lines, cur = t.upper().replace("'", '’').split(), [], ''
    for w in words:
        if cur and len(cur) + 1 + len(w) > 12: lines.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    lines.append(cur)
    return lines

def decan(d):
    if d < '2026-12-31': return 1
    if d < '2027-01-10': return 2
    return 3
DEC_HTML = {1: 'NOW · DECAN I · ♃&#xFE0E; JUPITER · DEC 21–30', 2: 'NOW · DECAN II · ♂&#xFE0E; MARS · DEC 31–JAN 9', 3: 'NOW · DECAN III · ☉&#xFE0E; SUN · JAN 10–19'}
DEC_VOICE = {1: "We're in the first decan, ruled by Jupiter.", 2: "We're in the second decan, ruled by Mars.", 3: "We're in the third decan, ruled by the Sun."}
DEC_START = {'2026-12-31': "The second decan begins today, ruled by Mars.", '2027-01-10': "The third decan begins today, ruled by the Sun."}

out = []
for e in EPS:
    d = e['date']; n = e['n']; dk = decan(d); ymd = d.replace('-', '')
    sents = [s for s in re.split(SPLIT, e['main']) if s]
    assert len(sents) == len(e['pageOf']), (n, len(sents), len(e['pageOf']), sents)
    assert max(e['pageOf']) == len(e['pages']) - 1, (n, 'pages')
    if e.get('finale'):
        end_html = '<span class=dec>SEASON COMPLETE · ♑&#xFE0E; → ♒&#xFE0E;</span><br><br>SOURCES<br>' + '<br>'.join(e['src_short']) + '<br><br><b>CHOOSEYOURDESTINY.US</b><br><br>THANK YOU FOR CLIMBING WITH THE SEA-GOAT<br><b>TOMORROW · AQUARIUS BEGINS</b>'
    else:
        end_html = '<span class=dec>' + DEC_HTML[dk] + '</span><br><br>SOURCES<br>' + '<br>'.join(e['src_short']) + '<br><br><b>CHOOSEYOURDESTINY.US</b><br><br>NEW EPISODE EVERY DAY<br><b>TOMORROW · ' + e['next_card'] + '</b>'
    strand_tag = e['strand'].split(' (')[0].upper()
    epv = dict(titleHTML='EP %d<br>' % n + '<br>'.join(title_lines(e['title'])), titleWho='THE ZODIAC · CAPRICORN',
               titleLine='The Zodiac. Capricorn. Episode %s: %s.' % (NUM[n], e['title'].replace("'", '’')),
               tag='EP %d · %s' % (n, strand_tag), pages=e['pages'], pageOf=e['pageOf'], src=e['src'], art=e['art'],
               artData=e['artData'], bump=[b.upper().replace("'", '’') for b in e['bump']], endHTML=end_html, promos=[e['promo']])
    html = eng[:cfg_start] + 'window.EPV=' + json.dumps(epv, ensure_ascii=False, indent=1) + ';' + eng[cfg_end:]
    html = re.sub(r'<title>[^<]*</title>', '<title>Capricorn · The Zodiac · Ep %d · %s %s</title>' % (n, e['title'], ymd), html)
    folder = '%s/%s' % (REPO, d); os.makedirs(folder, exist_ok=True)
    for f in os.listdir(folder):
        if f.endswith('.html') or f.endswith('.md'): os.remove(os.path.join(folder, f))
    for a in ASSETS: shutil.copy(os.path.join(KIT, a), folder)
    fname = 'The Zodiac Cap Ep%d %s %s.html' % (n, re.sub(r"[^A-Za-z0-9 ]", '', e['title']).title(), ymd)
    open(os.path.join(folder, fname), 'w', encoding='utf-8').write(html)

    if e.get('finale'):
        end = "That's the season of the sea-goat. Tomorrow, Aquarius begins. Vibrate high my friends. Only at Choose Your Destiny dot U.S"
    else:
        dec = DEC_START.get(d, DEC_VOICE[dk])
        end = ' '.join(x for x in [dec, e.get('end_extra', ''), 'Tomorrow: %s.' % e['next'], 'Vibrate high my friends. Only at Choose Your Destiny dot U.S'] if x)
    p1 = '%s Welcome to The Zodiac. Capricorn, episode %s: %s.' % (e['hook'], NUM[n], e['title'])
    voice = [p1, e['main'], ' '.join(e['bump']), PROMO_LINE[e['promo']], end]
    caption = '%s The Zodiac · Capricorn, Episode %d: %s. %s %s New episode every day. %s Only at Choose Your Destiny dot U.S\n%s' % (
        e['hook'], n, e['title'], e['main'], ' '.join(e['bump']), PROMO_CAP[e['promo']], e['tags'])
    md = ('# The Zodiac · Capricorn · Episode %d posts\n%s · %s · %s\n\n## Text posts\n\n**%d · %s**\n%s\n\n---\n\n## Voice script\n\n'
          'One continuous narration in the regular Hack The Matrix voice. Keep a full breath (about 1 second) between paragraphs: the render tool cuts scenes on those pauses.\n\n**%d · %s**\n\n%s\n') % (
        n, e['title'], e['strand'], d, n, e['title'], caption, n, e['title'], '\n\n'.join(voice))
    open(os.path.join(folder, 'the-zodiac-cap-ep%d-posts-%s.md' % (n, ymd)), 'w', encoding='utf-8').write(md)
    srcline = '📚 Sources: ' + e['src'].title().replace(' · ', ' · ')
    threads = '%s The Zodiac · Capricorn, Ep %d: %s. %s New episode every day.\n%s' % (e['hook'], n, e['title'], ' '.join(e['bump']), e['tags'])
    if len(threads) > 480: threads = threads[:470] + '…'
    json.dump(dict(n=n, date=d, title=e['title'], caption=caption, yt='The Zodiac · Capricorn Ep %d: %s' % (n, e['title']), threads=threads, sources=srcline),
              open(ZG + '/meta-cap-ep%02d.json' % n, 'w'), ensure_ascii=False)
    open(os.path.join(folder, 'READY'), 'w').close()
    out.append((n, d, e['title'], e['strand'], len(sents)))
for o in out: print(*o)
