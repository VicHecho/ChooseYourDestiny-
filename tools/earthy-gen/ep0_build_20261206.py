# Build "Earthy Provisions Ep1 Utah Juniper" episode page from the Turquoise pilot engine.
import re, json, os, shutil
from PIL import Image

R0 = '/home/claude/chooseyourdestiny-/earthy-provisions'
SRC = R0 + '/pilot-turquoise-20261204/Earthy Provisions Ep1 Turquoise 20261204.html'
OUT = R0 + '/series/ep0-20261206'
os.makedirs(OUT, exist_ok=True)
for f in ['cyd-qr-20261204.png', 'vic-doodle-20261204.png', 'earthy-provisions-theme-20261204.m4a', 'cyd-wordmark-glow-20261201.png']:
    shutil.copy(R0 + '/pilot-turquoise-20261204/' + f, OUT)
art = R0 + '/plants/utah-juniper/art/'
for n in ['desk', 'stones', 'cultures', 'episodes']:
    shutil.copy('/home/claude/zgen/ep0shots/%s-20261206.webp' % n, OUT)
for src, dst in [('utah-juniper-branch-cutout-20261206.png', 'uj-branch-20261206.webp'), ('utah-juniper-cones-closeup-20261206.png', 'uj-cones-20261206.webp')]:
    im = Image.open(art + src); im.thumbnail((1400, 1400)); im.save(OUT + '/' + dst, quality=88, method=6)

# ---- script -> sections -> chunks
md = open(R0 + '/series/ep0-series-intro-script-20261206.md', encoding='utf-8').read()
secs = []
for m in re.finditer(r'\[([A-Z :\'’-]+), [0-9:]+\][^\n]*\n(.*?)(?=\n\[|\Z)', md, re.S):
    lines = [l.strip() for l in m.group(2).split('\n') if l.strip() and not l.strip().startswith('(')]
    secs.append((m.group(1), ' '.join(lines)))
assert len(secs) == 7, secs
CH = []
for pi, (_, text) in enumerate(secs):
    sents = re.split(r'(?<=[.!?:"])\s+(?=[A-Z"])', text.strip())
    cur = ''
    for s in sents:
        if cur and len(cur) + 1 + len(s) > 190:
            CH.append([pi, cur]); cur = s
        else:
            cur = (cur + ' ' + s).strip()
    CH.append([pi, cur])
t = 6.0
for c in CH:
    c.append(round(t, 2)); t += len(c[1]) / 14.5 + 0.6
MYTH_END = round(t + 0.6, 2)
TL = [[0, 6, 'title'], [6, MYTH_END, 'myth'], [MYTH_END, MYTH_END + 4.5, 'bump'], [MYTH_END + 4.5, MYTH_END + 11, 'end']]
TOTAL = TL[-1][1]

PAGES = [
 dict(cmd='VIEW', ptitle='Boot-up', img='desk', rows=[['Folders', 'Stones · Herbs · Cultures'], ['Tools', 'LOCATOR.EXE · Find Files'], ['Files', 'one at a time'], ['Rule', 'every fact shows its source']], view='world', pts=[]),
 dict(cmd='VIEW', ptitle='What this is', img='stones', rows=[['Show', 'stones and plants of the Earth'], ['Pace', '7 episodes, possibly more'], ['Stones', 'Olmec jade · Kemet turquoise'], ['Length', 'under 3 minutes each']], view='world', pts=['saqqara', 'laventa']),
 dict(cmd='CULTURES', ptitle='Groups and cultures', img='cultures', rows=[['Range', 'desert nations to river towns'], ['Also', 'healers, farmers, conjure workers'], ['Credit', 'where possible, every use'], ['Old reports', 'read as written']], view='world', pts=['saqqara', 'cahokia', 'laventa']),
 dict(cmd='VIEW', ptitle='Every plant gets', img='branch', rows=[['Who it is', 'names, range, look-alikes'], ['What it did', 'medicine, smoke, food, shelter'], ['', 'ceremony, group by group'], ['The sky', 'astrology + medical astrology']], view='world', pts=[]),
 dict(cmd='LORE', ptitle='The deep cuts', img='episodes', rows=[['Sky', 'Maya and the Americas'], ['Lost worlds', 'Donnelly, Atlantis · Ragnarok'], ['Desert', 'Castaneda, as he wrote it'], ['Folk', 'New Orleans · Southern gothic'], ['Tales', 'Voodoo Tales, when the plant appears']], view='world', pts=['maya', 'nola']),
 dict(cmd='SOURCES', ptitle='The rules', img='desk', rows=[['We', 'tell the story'], ['You', 'and who you trust to guide you'], ['', 'Choose Your Destiny']], view='world', pts=[]),
 dict(cmd='MAP', ptitle='First file', img='branch', rows=[['File', 'UTAH_JUNIPER.TXT'], ['Groups', 'seven'], ['Episodes', 'seven'], ['Open', 'chooseyourdestiny.us']], view='sw', pts=['ujrange']),
]
PLACES = {'saqqara': [29.87, 31.22, 'SAQQARA'], 'cahokia': [38.66, -90.06, 'CAHOKIA'], 'laventa': [18.10, -94.04, 'LA VENTA'],
          'maya': [20.68, -88.57, 'CHICHÉN ITZÁ'], 'nola': [29.95, -90.07, 'NEW ORLEANS'], 'ujrange': [39.3, -112.0, 'UTAH JUNIPER']}
SRCLINE = 'SOURCES · MOERMAN 2009 · TRAIN, HENRICHS & ARCHER, USDA 1941 · SARGENT 1905 (ART)'

EPV = dict(palette=['#1b2a24','#4a6b55','#9db39a'], matrix=['#3d2f22','#5a4632'], show='EARTHY PROVISIONS', ep=0, name='WELCOME', file='WELCOME.TXT', kind='ALL FILES',
           titleLine='C:\\PROVISIONS> dir /s',
           fields=[['FOLDERS', 'Stones · Herbs · Cultures'], ['FIRST FILE', 'Utah juniper'], ['EPISODES', '7 + more'], ['STONES', 'Olmec jade · Kemet turquoise'], ['CULTURES', 'A to Z'], ['LENGTH', 'under 3:00']],
           vstat=['provisions.exe', 'desktop · 1995', 'zoom 100%'],
           cmds=['VIEW', 'MAP', 'CULTURES', 'LORE', 'SHOP', 'SOURCES'],
           imgs={'branch': 'uj-branch-20261206.webp', 'cones': 'uj-cones-20261206.webp', 'desk': 'desk-20261206.webp', 'stones': 'stones-20261206.webp', 'cultures': 'cultures-20261206.webp', 'episodes': 'episodes-20261206.webp'},
           pages=PAGES, chunks=CH, places=PLACES, views={'sw': [-121, -104, 33, 42.5], 'world': [-130, 45, 5, 55]},
           src=SRCLINE, bump=['EMPIRES FALL.', 'THE STONE STAYS.'],
           shop={'title': '“Choose Your Destiny” Engraved Crystal Rings', 'price': '$12.99', 'rows': [['Item', 'engraved crystal ring'], ['Stones', 'lapis lazuli & more'], ['Also', 'Shiva’s Eye · $12.99'], ['Where', 'chooseyourdestiny.us']], 'note': 'Carry your stone with you. Each ring is engraved with Choose Your Destiny.'},
           endMsg='Your mind ran into something old and needs to restart.',
           endSub='We’re just collecting the sources, then we’ll be back with Episode 1: Utah Juniper.',
           endInfo='<p>Open the files yourself at <em>chooseyourdestiny.us</em></p><p>If you call a support person, give them this info:</p><p><b>Sources:</b> Moerman, Native American Medicinal Plants (2009) · Train, Henrichs &amp; Archer, USDA (1941) · Art after Sargent (1905)</p><p><b>Stop code:</b> EMPIRES_FALL_THE_STONE_STAYS</p>',
           TL=TL, total=TOTAL)

h = open(SRC, encoding='utf-8').read()
def R(a, b):
    global h
    assert a in h, a[:70]
    h = h.replace(a, b, 1)

R('<title>Earthy Provisions · Ep 1 · Turquoise 20261204</title>', '<title>Earthy Provisions · Ep 0 · Welcome 20261206</title>')
R('<span><u>N</u>ations</span>', '<span><u>C</u>ultures</span>')
R('<div class="frame"><canvas id="stone" width="160" height="100"></canvas></div>', '<div class="frame" style="position:relative"><canvas id="stone" width="160" height="100"></canvas><img id="cut" alt="" style="position:absolute;left:50%;top:20px;transform:translateX(-50%);width:944px;height:590px;object-fit:contain;background:#f0c98a"></div>')
a = h.index('window.EPV={'); b = h.index('</script>', a)
h = h[:a] + 'window.EPV=' + json.dumps(EPV, ensure_ascii=False) + ';\nwindow.LINES={b1:%s,b2:%s};\n' % (round(MYTH_END + 0.3, 2), round(MYTH_END + 2.3, 2)) + h[b:]
R("let TL=[[0,7,'title'],[7,50,'myth'],[50,53,'bump'],[53,58,'promo1'],[58,66,'end']];", "let TL=V.TL;")
# image viewer instead of the pixel stone
R("function drawStone(t,reveal){", "function drawStone(t,reveal){const ci=$('cut');ci.style.clipPath='inset(0 0 '+Math.max(0,100-reveal/(SH-1)*100)+'% 0)';return;")
R("props(V.pages[0]);setCmd('VIEW');", "$('cut').src=V.imgs[V.pages[0].img];props(V.pages[0]);setCmd('VIEW');")
# chunked narration
R("const pi=scene==='myth'?Math.min(V.pageOf[Math.min(si,V.pageOf.length-1)],V.pages.length-1):V.pages.length-1,P=V.pages[pi];",
  "let ci=0;V.chunks.forEach((c,i)=>{if(t>=c[2]-0.2)ci=i});const C=V.chunks[ci],pi=scene==='myth'?C[0]:V.pages.length-1,P=V.pages[pi];if($('cut').getAttribute('src')!==V.imgs[P.img])$('cut').src=V.imgs[P.img];")
R("const ps=ms[V.pageOf.indexOf(pi)]||seg[0]+0.4;$('line').textContent=typed(P.text,ps,t)", "$('line').textContent=typed(C[1],C[2],t)")
R("$('tb1').textContent=V.file.replace('.BMP','.EXE');", "$('tb1').textContent=V.file;")
R("drawLoc(P.view,P.pts.length?P.pts:['cer'],t,P.pts[P.pts.length-1]||null)", "drawLoc(P.view,P.pts,t,P.pts[P.pts.length-1]||null)")
R("drawLoc('sw',['cer','tsoo','zuni'],t,null)", "drawLoc('sw',[],t,null)")
R("(view==='world'?'WORLD VIEW · lat/long grid 15°':'SOUTHWEST · lat/long grid 1°')", "(view==='world'?'WORLD VIEW · lat/long grid 15°':'GREAT BASIN · PLATEAU · grid 1°')")
R("setT((performance.now()-t0)/1000%66)", "setT((performance.now()-t0)/1000%V.total)")
# typing speed a bit slower than the pilot, closer to speech
R("s.slice(0,Math.floor((t-t0)*40))", "s.slice(0,Math.floor((t-t0)*26))")
R("$('spk').textContent='PROVISIONS · '+P.ptitle.toUpperCase();", "$('spk').textContent='WELCOME · '+P.ptitle.toUpperCase();")
# preload images
R("$('hdrT').textContent=", "Object.values(V.imgs).forEach(s=>{const im=new Image();im.src=s});$('hdrT').textContent=")
open(OUT + '/Earthy Provisions Ep0 Welcome 20261206.html', 'w', encoding='utf-8').write(h)
print('chunks', len(CH), 'myth end', MYTH_END, 'total', TOTAL)
