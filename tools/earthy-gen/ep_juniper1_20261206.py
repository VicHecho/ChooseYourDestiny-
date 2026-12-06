# Build "Earthy Provisions Ep1 Utah Juniper" episode page from the Turquoise pilot engine.
import re, json, os, shutil
from PIL import Image

R0 = '/home/claude/chooseyourdestiny-/earthy-provisions'
SRC = R0 + '/pilot-turquoise-20261204/Earthy Provisions Ep1 Turquoise 20261204.html'
OUT = R0 + '/plants/utah-juniper/ep1-20261206'
os.makedirs(OUT, exist_ok=True)
for f in ['cyd-qr-20261204.png', 'vic-doodle-20261204.png', 'earthy-provisions-theme-20261204.m4a', 'cyd-wordmark-glow-20261201.png']:
    shutil.copy(R0 + '/pilot-turquoise-20261204/' + f, OUT)
art = R0 + '/plants/utah-juniper/art/'
for src, dst in [('utah-juniper-branch-cutout-20261206.png', 'uj-branch-20261206.webp'), ('utah-juniper-cones-closeup-20261206.png', 'uj-cones-20261206.webp')]:
    im = Image.open(art + src); im.thumbnail((1400, 1400)); im.save(OUT + '/' + dst, quality=88, method=6)

# ---- script -> sections -> chunks
md = open(R0 + '/plants/utah-juniper/ep1-meet-the-tree-script-20261205.md', encoding='utf-8').read()
secs = re.findall(r'\[([A-Z :\'’]+), [0-9:]+\]\n(.+?)\n', md)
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
TL = [[0, 6, 'title'], [6, MYTH_END, 'myth'], [MYTH_END, MYTH_END + 4.5, 'bump'], [MYTH_END + 4.5, MYTH_END + 10.5, 'promo1'], [MYTH_END + 10.5, MYTH_END + 17, 'end']]
TOTAL = TL[-1][1]

PAGES = [
 dict(cmd='VIEW', ptitle='The tree', img='branch', rows=[['Range', 'Great Basin, Colorado Plateau'], ['Height', '3–6 m, rarely 9'], ['Form', 'gray, twisted, slow'], ['Local name', 'cedar']], view='sw', pts=[]),
 dict(cmd='VIEW', ptitle='The name', img='branch', rows=[['Old name', 'J. utahensis'], ['Today', 'J. osteosperma'], ['osteo', 'bone'], ['sperma', 'seed'], ['Seed', 'hard as a pebble']], view='sw', pts=[]),
 dict(cmd='VIEW', ptitle='The cones', img='cones', rows=[['“Berries”', 'fleshy seed cones'], ['Colour', 'bluish brown'], ['Bloom', 'whitish, waxy'], ['Seeds', 'usually one'], ['Spread by', 'birds']], view='sw', pts=[]),
 dict(cmd='LORE', ptitle='Tell it apart', img='branch', rows=[['Rocky Mtn.', 'thin, drooping tips'], ['Utah', 'stout tips, out or up'], ['Utah', 'bigger cones'], ['One-seed', 'white resin on leaves'], ['Utah', 'no white resin']], view='sw', pts=[]),
 dict(cmd='CULTURES', ptitle='Its names', img='branch', rows=[['Hopi', 'hohu'], ['Hualapai', 'joq'], ['Ute', 'wah up’'], ['Healing', '7 groups in our sources'], ['Next', 'one by one, Ep 2–7']], view='sw', pts=['hopi', 'huala', 'ute']),
 dict(cmd='LORE', ptitle='Scripture', img='branch', rows=[['Book', '1 Kings 19:4–5 (KJV)'], ['Who', 'Elijah'], ['Hebrew', 'rotem'], ['rotem', 'a desert broom'], ['Picture', 'shelter in the desert']], view='sw', pts=[]),
 dict(cmd='MAP', ptitle='Next: Smoke', img='branch', rows=[['Ep 2', 'Smoke'], ['Paiute', 'Nevada'], ['Shoshone', 'Nevada'], ['Washo', 'Nevada · Tahoe'], ['Record', 'USDA, 1941']], view='sw', pts=['paiute', 'shosh', 'washo']),
]
PLACES = {'hopi': [35.83, -110.38, 'HOPI'], 'huala': [35.53, -113.42, 'HUALAPAI'], 'ute': [40.30, -109.90, 'UTE'],
          'paiute': [38.95, -118.80, 'PAIUTE'], 'shosh': [39.25, -114.90, 'SHOSHONE'], 'washo': [38.95, -119.75, 'WASHO']}
SRCLINE = 'SOURCES · MOERMAN 2009 · TRAIN, HENRICHS & ARCHER, USDA 1941 · SARGENT 1905 (ART) · KJV 1 KINGS 19'

EPV = dict(palette=['#1b2a24','#4a6b55','#9db39a'], matrix=['#3d2f22','#5a4632'], show='EARTHY PROVISIONS', ep=1, name='UTAH JUNIPER', file='UTAH_JUNIPER.TXT', kind='HERBS',
           titleLine='C:\\PROVISIONS> open utah_juniper.txt',
           fields=[['SPECIMEN', 'UJ-001'], ['FAMILY', 'Cupressaceae'], ['GENUS', 'Juniperus'], ['SPECIES', 'osteosperma'], ['OLD NAME', 'J. utahensis'], ['SAYS', '“cedar”']],
           vstat=['utah_juniper.txt', 'Sargent 1905 · coloured', 'zoom 100%'],
           cmds=['VIEW', 'MAP', 'CULTURES', 'LORE', 'SHOP', 'SOURCES'],
           imgs={'branch': 'uj-branch-20261206.webp', 'cones': 'uj-cones-20261206.webp'},
           pages=PAGES, chunks=CH, places=PLACES, views={'sw': [-121, -104, 33, 42.5], 'world': [-130, 80, 5, 55]},
           src=SRCLINE, bump=['SHELTER FIRST.', 'THEN SMOKE.'],
           shop={'title': '“Choose Your Destiny” Engraved Crystal Rings', 'price': '$12.99', 'rows': [['Item', 'engraved crystal ring'], ['Stones', 'lapis lazuli & more'], ['Also', 'Shiva’s Eye · $12.99'], ['Where', 'chooseyourdestiny.us']], 'note': 'Carry your stone with you. Each ring is engraved with Choose Your Destiny.'},
           endMsg='Your mind ran into something old and needs to restart.',
           endSub='We’re just collecting the sources, then we’ll be back with Episode 2: Smoke.',
           endInfo='<p>Open the files yourself at <em>chooseyourdestiny.us</em></p><p>If you call a support person, give them this info:</p><p><b>Sources:</b> Moerman, Native American Medicinal Plants (2009) · Train, Henrichs &amp; Archer, USDA (1941) · KJV 1 Kings 19 · Art after Sargent (1905)</p><p><b>Stop code:</b> BONE_SEED_STILL_GROWING</p>',
           TL=TL, total=TOTAL)

h = open(SRC, encoding='utf-8').read()
def R(a, b):
    global h
    assert a in h, a[:70]
    h = h.replace(a, b, 1)

R('<title>Earthy Provisions · Ep 1 · Turquoise 20261204</title>', '<title>Earthy Provisions · Ep 1 · Utah Juniper 20261206</title>')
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
R("$('spk').textContent='PROVISIONS · '+P.ptitle.toUpperCase();", "$('spk').textContent='UTAH JUNIPER · '+P.ptitle.toUpperCase();")
# preload images
R("$('hdrT').textContent=", "Object.values(V.imgs).forEach(s=>{const im=new Image();im.src=s});$('hdrT').textContent=")
open(OUT + '/Earthy Provisions Ep1 Utah Juniper 20261206.html', 'w', encoding='utf-8').write(h)
print('chunks', len(CH), 'myth end', MYTH_END, 'total', TOTAL)
