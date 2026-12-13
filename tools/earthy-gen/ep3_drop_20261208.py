# Build "Earthy Provisions Ep3 Utah Juniper Great Basin Medicine" episode page from the Turquoise pilot engine.
import re, json, os, shutil
from PIL import Image

R0 = '/home/claude/chooseyourdestiny-/earthy-provisions'
SRC = R0 + '/pilot-turquoise-20261204/Earthy Provisions Ep1 Turquoise 20261204.html'
DATE = '2026-12-08'
OUTNAME = '2026-12-08-ep3'
OUT = R0 + '/drops/' + OUTNAME
os.makedirs(OUT, exist_ok=True)
for f in ['cyd-qr-20261204.png', 'vic-doodle-20261204.png', 'cyd-wordmark-glow-20261201.png']:
    shutil.copy(R0 + '/pilot-turquoise-20261204/' + f, OUT)
art = R0 + '/plants/utah-juniper/art/'
for src, dst in [('utah-juniper-branch-cutout-20261206.png', 'uj-branch-20261206.webp'), ('utah-juniper-cones-closeup-20261206.png', 'uj-cones-20261206.webp')]:
    im = Image.open(art + src); im.thumbnail((1400, 1400)); im.save(OUT + '/' + dst, quality=88, method=6)

# ---- script -> sections -> chunks
md = open(R0 + '/plants/utah-juniper/ep3-great-basin-medicine-script-20261208.md', encoding='utf-8').read()
secs = re.findall(r'\[([A-Z :\'’]+), [0-9:]+\]\n(.+?)\n', md)
assert len(secs) == 8, secs
SPLIT = lambda p: [x for x in re.split(r'(?<=[.!?:])\s+(?=[A-Z])', p) if x]
TITLE = secs[0][1]
mids = secs[1:7]
MYTH = ' '.join(t for _, t in mids)
CH = []
for pi, (_, text) in enumerate(mids):
    for x in SPLIT(text): CH.append([pi + 1, x])
assert [c[1] for c in CH] == SPLIT(MYTH), 'split mismatch'
CLOSE = secs[7][1]
t = 12.0
for c in CH:
    c.append(round(t, 2)); t += len(c[1]) / 14.5 + 0.6
MYTH_END = round(t + 0.6, 2)
TL = [[0, 12, 'title'], [12, MYTH_END, 'myth'], [MYTH_END, MYTH_END + 3, 'bump'], [MYTH_END + 3, MYTH_END + 6, 'promo1'], [MYTH_END + 6, MYTH_END + 16, 'end']]
TOTAL = TL[-1][1]

PAGES = [
 dict(cmd='VIEW', ptitle='Great Basin medicine', img='branch', rows=[['Episode', '3 of 7'], ['Plant', 'Utah juniper'], ['Theme', 'medicine'], ['Region', 'Great Basin'], ['Record', 'USDA, 1941']], view='sw', pts=[]),
 dict(cmd='VIEW', ptitle='The record', img='branch', rows=[['Record', 'USDA, 1941'], ['Authors', 'Train · Henrichs · Archer'], ['Groups', 'Paiute · Shoshone'], ['Parts', 'twigs, leaves, berries'], ['Plant', 'Utah juniper']], view='sw', pts=['paiute', 'shosh']),
 dict(cmd='LORE', ptitle='Teas', img='cones', rows=[['Twig tea', 'stomach, fever, colds, flu'], ['Also', 'sore throat'], ['Paiute berries', 'cramps, tonic, kidneys'], ['Shoshone', 'coughs, worms'], ['N. Paiute', 'leaf tea for colds']], view='sw', pts=['paiute', 'shosh', 'npaiute']),
 dict(cmd='LORE', ptitle='Washes', img='branch', rows=[['Shoshone wash', 'measles, smallpox'], ['Shoshone', 'burns, swellings'], ['Paiute', 'gums, toothache'], ['Paiute', 'boils, slivers'], ['Form', 'boiled twigs']], view='sw', pts=['paiute', 'shosh']),
 dict(cmd='VIEW', ptitle='The hot bed', img='branch', rows=[['For', 'rheumatism'], ['Paiute', 'sweat bath, poultice'], ['N. Paiute', '“hot bed”'], ['Layers', 'hot stones, boughs, blankets'], ['Also', 'roasted-berry steam']], view='sw', pts=['npaiute', 'paiute']),
 dict(cmd='MAP', ptitle='The sweat house', img='branch', rows=[['Maya', 'stone sweat baths'], ['City', 'Piedras Negras'], ['When', '1,000+ years ago'], ['Today', 'the temazcal'], ['Idea', 'steam carries the plant']], view='am', pts=['npaiute', 'maya']),
 dict(cmd='LORE', ptitle='Honest note', img='cones', rows=[['This is', 'history'], ['Not', 'a prescription'], ['Juniper', 'strong medicine'], ['Avoid', 'pregnancy'], ['Avoid', 'kidney disease']], view='sw', pts=[]),
 dict(cmd='MAP', ptitle='Next: Colorado Plateau', img='cones', rows=[['Ep 4', 'Colorado Plateau'], ['Hopi', 'NE Arizona'], ['Diné', 'Four Corners'], ['Havasupai', 'Grand Canyon'], ['Land', 'canyon country']], view='sw', pts=['hopi', 'dine', 'havasu']),
]
PLACES = {'hopi': [35.83, -110.38, 'HOPI'], 'huala': [35.53, -113.42, 'HUALAPAI'], 'ute': [40.30, -109.90, 'UTE'],
          'paiute': [38.95, -118.80, 'PAIUTE'], 'shosh': [39.25, -114.90, 'SHOSHONE'], 'washo': [38.95, -119.75, 'WASHO'],
          'utah': [39.30, -111.70, 'UTAH'], 'pipe': [36.86, -112.74, 'PIPE SPRING'], 'gitxsan': [55.25, -127.60, 'GITXSAN'],
          'npaiute': [39.75, -119.55, 'N. PAIUTE'], 'maya': [17.17, -91.26, 'PIEDRAS NEGRAS'], 'dine': [36.30, -109.20, 'DINÉ'], 'havasu': [36.24, -112.69, 'HAVASUPAI']}
SRCLINE = 'SOURCES · USDA 1941 · MOERMAN 2009 · FOWLER/PARK 1989 · NHMU · PIEDRAS NEGRAS · SARGENT 1905 (ART)'

EPV = dict(palette=['#1b2a24','#4a6b55','#9db39a'], matrix=['#3d2f22','#5a4632'], show='EARTHY PROVISIONS', ep=3, name='MEDICINE', file='UTAH_JUNIPER.TXT', kind='HERBS',
           titleLine='C:\\PROVISIONS> open utah_juniper.txt',
           fields=[['SPECIMEN', 'UJ-001'], ['FAMILY', 'Cupressaceae'], ['GENUS', 'Juniperus'], ['SPECIES', 'osteosperma'], ['OLD NAME', 'J. utahensis'], ['SAYS', '“cedar”']],
           vstat=['utah_juniper.txt', 'Sargent 1905 · coloured', 'zoom 100%'],
           cmds=['VIEW', 'MAP', 'CULTURES', 'LORE', 'SHOP', 'SOURCES'],
           imgs={'branch': 'uj-branch-20261206.webp', 'cones': 'uj-cones-20261206.webp'},
           pages=PAGES, chunks=CH, places=PLACES, views={'sw': [-121, -104, 33, 42.5], 'na': [-132, -104, 33, 57], 'am': [-125, -84, 12, 45]},
           src=SRCLINE, bump=['UTAH JUNIPER.', 'ONE OF THE EARTH’S PROVISIONS.'],
           promos=[{'t': 'WALLPAPER.EXE · chooseyourdestiny.us', 'kind': 'walls', 'img': ['wp-spec-20261206.jpg', 'wp-desk-20261206.jpg', 'wp-spec-phone-20261206.jpg'], 'h': 'Free Utah juniper wallpapers', 'sub': 'Still and animated · desktop and phone'}],
           shop0={'title': '“Choose Your Destiny” Engraved Crystal Rings', 'price': '$12.99', 'rows': [['Item', 'engraved crystal ring'], ['Stones', 'lapis lazuli & more'], ['Also', 'Shiva’s Eye · $12.99'], ['Where', 'chooseyourdestiny.us']], 'note': 'Carry your stone with you. Each ring is engraved with Choose Your Destiny.'},
           endMsg='Your mind ran into something old and needs to restart.',
           endSub='We’re just collecting the sources. Next time: Episode 4, Colorado Plateau.',
           endInfo='<p>Open the files yourself at <em>chooseyourdestiny.us</em></p><p>If you call a support person, give them this info:</p><p><b>Sources:</b> Train, Henrichs &amp; Archer, USDA (1941) · Moerman (2009) · Fowler, Park’s Northern Paiute notes (1989) · NHMU · Piedras Negras · Art after Sargent (1905)</p><p><b>Stop code:</b> HOT_BED_READY</p>',
           TL=TL, total=TOTAL)

h = open(SRC, encoding='utf-8').read()
def R(a, b):
    global h
    assert a in h, a[:70]
    h = h.replace(a, b, 1)

R('<title>Earthy Provisions · Ep 1 · Turquoise 20261204</title>', '<title>Earthy Provisions · Ep 3 · Utah Juniper · Great Basin Medicine 20261208</title>')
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
R("(view==='world'?'WORLD VIEW · lat/long grid 15°':'SOUTHWEST · lat/long grid 1°')", "(view==='am'?'THE AMERICAS · lat/long grid 5°':'GREAT BASIN · PLATEAU · grid 1°')")
R("setT((performance.now()-t0)/1000%66)", "setT((performance.now()-t0)/1000%V.total)")
R("const step=view==='world'?15:1;", "const step=view==='am'?5:1;")
# typing speed a bit slower than the pilot, closer to speech
R("s.slice(0,Math.floor((t-t0)*40))", "s.slice(0,Math.floor((t-t0)*26))")
R("$('spk').textContent='PROVISIONS · '+P.ptitle.toUpperCase();", "$('spk').textContent='UTAH JUNIPER · '+P.ptitle.toUpperCase();")
# preload images
R("$('hdrT').textContent=", "Object.values(V.imgs).forEach(s=>{const im=new Image();im.src=s});$('hdrT').textContent=")

R("""let ci=0;V.chunks.forEach((c,i)=>{if(t>=c[2]-0.2)ci=i});""","""const CT=(L.ms&&L.ms.length===V.chunks.length)?L.ms:V.chunks.map(c=>c[2]);let ci=0;CT.forEach((x,i)=>{if(t>=x-0.2)ci=i});""")
R("""$('line').textContent=typed(C[1],C[2],t)""","""$('line').textContent=typed(C[1],CT[ci],t)""")
R("""<div class="t"><i class="ic"></i>SHOP.EXE · chooseyourdestiny.us<span class="bx">""","""<div class="t"><i class="ic"></i><span id="shopT">SHOP.EXE</span><span class="bx">""")
R("""if(/^promo/.test(scene)){""","""if(/^promo/.test(scene)){const k=+scene.slice(5)-1,Q=V.promos[k];$('oShop').classList.add('on');setCmd('SHOP');$('shopT').textContent=Q.t;
  if($('shopBody').dataset.k!==String(k)){$('shopBody').dataset.k=k;
   const m='<div style="height:760px;position:relative;background:#001c1c;overflow:hidden">'+Q.img.map((s,i)=>'<img class="pw" src="'+s+'" style="position:absolute;'+(i<2?'width:600px;left:'+(30+i*200)+'px;top:'+(60+i*260)+'px':'height:600px;right:40px;top:90px')+';border:6px solid #fff;box-shadow:10px 10px 0 rgba(0,0,0,.45)">').join('')+'</div>';
   $('shopBody').innerHTML=m+'<div class="shopNote sunk" style="margin-top:16px"><b style="font-size:40px;color:#000080">'+Q.h+'</b><br>'+Q.sub+'</div>'}
  document.querySelectorAll('.pw').forEach((e,i)=>{const d=Math.max(0,Math.min(1,(sp-i*0.18)/0.3));e.style.transform='translateX('+((1-d)*900)+'px)';e.style.opacity=d});
  $('spk').textContent='FREE AT CHOOSE YOUR DESTINY';$('line').textContent=Q.h+' · chooseyourdestiny.us';return}
 if(false){""")
R("""$('shopBody').innerHTML='<div class="sb">""","""if(V.shop)$('shopBody').innerHTML='<div class="sb">""")

open(OUT + '/Earthy Provisions Ep3 Utah Juniper Great Basin Medicine 20261208.html', 'w', encoding='utf-8').write(h)
print('chunks', len(CH), 'myth end', MYTH_END, 'total', TOTAL)

from PIL import Image as _I
import subprocess
W = R0 + '/wallpapers/'
for src, dst, size in [('earthy-provisions-desktop-desktop-20261206.png', 'wp-desk-20261206.jpg', (900, 506)),
                       ('utah-juniper-specimen-desktop-20261206.png', 'wp-spec-20261206.jpg', (900, 506)),
                       ('utah-juniper-specimen-phone-20261206.png', 'wp-spec-phone-20261206.jpg', (338, 600))]:
    _I.open(W + src).convert('RGB').resize(size).save(OUT + '/' + dst, quality=88)
theme = R0 + '/pilot-turquoise-20261204/earthy-provisions-theme-20261204.m4a'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-stream_loop', '3', '-i', theme, '-t', '300', '-af', 'afade=t=out:st=296:d=4', '-c:a', 'aac', '-b:a', '192k', OUT + '/earthy-provisions-theme-loop-20261206.m4a'], check=True)
SRC_FULL = "Train, Henrichs & Archer, Medicinal Uses of Plants by Indian Tribes of Nevada (USDA, 1941) · Moerman, Native American Medicinal Plants (2009), pp. 255–256 · Fowler, Willard Z. Park's Ethnographic Notes on the Northern Paiute of Western Nevada 1933–1940 (1989) · Natural History Museum of Utah, juniper ethnobotany notes · Piedras Negras sweat baths (Classic Maya archaeology) · Art after C. S. Sargent (1905)"
posts = f"""# Earthy Provisions · Episode 3 posts
Utah Juniper 3/7 · Great Basin Medicine · {DATE}

## Text posts

**1 · Utah Juniper: Great Basin Medicine**
In the Great Basin, the juniper on the hill was the medicine cabinet. Earthy Provisions, Episode 3: Utah Juniper, Great Basin Medicine. Paiute and Shoshone teas and washes from a 1941 USDA record, the Northern Paiute "hot bed" of juniper boughs, and the Maya sweat bath. History only, not medical advice. Next time: the Colorado Plateau. Only at Choose Your Destiny dot U.S
#earthyprovisions #utahjuniper #juniper #ethnobotany #herbs #folklore

**Threads:** Earthy Provisions, Episode 3: Utah Juniper, Great Basin Medicine. Teas, washes and the hot bed of juniper boughs. History only, not medical advice. Only at Choose Your Destiny dot U.S #earthyprovisions #utahjuniper #ethnobotany

**YouTube/TikTok title:** Earthy Provisions · Ep 3: Utah Juniper, Great Basin Medicine

First comment: Sources: {SRC_FULL}

---

## Voice script

One continuous narration in the regular Hack The Matrix voice. Keep a full breath (about 1 second) between paragraphs: the render tool cuts scenes on those pauses.

**1 · Utah Juniper: Great Basin Medicine**

{TITLE}

{MYTH}

Utah juniper. One of the Earth's provisions.

Grab the free Utah juniper wallpapers.

{CLOSE}
"""
open(OUT + '/earthy-provisions-ep3-posts-20261208.md', 'w', encoding='utf-8').write(posts)
open(OUT + '/CHOOSEBOT-ep3-20261208.md', 'w', encoding='utf-8').write(f"""# For Choosebot: Earthy Provisions Ep 3 · Great Basin Medicine ({DATE}) · render now, airs TODAY
Same as Eps 0–2: voice the "## Voice script" (regular Hack The Matrix voice, 5 paragraphs, ~1 s breaths),
render with tools/zodiac_render_mp4.py "earthy-provisions/drops/{OUTNAME}" <voice.wav> <out.mp4>,
push to renders at earthy-provisions/{OUTNAME}/final/ as earthy-provisions-ep3-final-20261208.mp4 + earthy-provisions-ep3-voice-20261208.wav.
Do not post it to the socials. Claude schedules it. Post to Discord once it is live on the other platforms.
""")
open(OUT + '/READY', 'w').write('')
print('drop ok', len(CH))
