# Build "Earthy Provisions Ep5 Utah Juniper Daily Life" episode page from the Turquoise pilot engine.
import re, json, os, shutil
from PIL import Image

R0 = '/home/claude/chooseyourdestiny-/earthy-provisions'
SRC = R0 + '/pilot-turquoise-20261204/Earthy Provisions Ep1 Turquoise 20261204.html'
DATE = '2026-12-10'
OUTNAME = '2026-12-10-ep5'
OUT = R0 + '/drops/' + OUTNAME
os.makedirs(OUT, exist_ok=True)
for f in ['cyd-qr-20261204.png', 'vic-doodle-20261204.png', 'cyd-wordmark-glow-20261201.png']:
    shutil.copy(R0 + '/pilot-turquoise-20261204/' + f, OUT)
art = R0 + '/plants/utah-juniper/art/'
for src, dst in [('utah-juniper-branch-cutout-20261206.png', 'uj-branch-20261206.webp'), ('utah-juniper-cones-closeup-20261206.png', 'uj-cones-20261206.webp')]:
    im = Image.open(art + src); im.thumbnail((1400, 1400)); im.save(OUT + '/' + dst, quality=88, method=6)

# ---- script -> sections -> chunks
md = open(R0 + '/plants/utah-juniper/ep5-daily-life-script-20261210.md', encoding='utf-8').read()
secs = re.findall(r'\[([A-ZÉ :\'’]+), [0-9:]+\]\n(.+?)\n', md)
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
 dict(cmd='VIEW', ptitle='Every day', img='branch', rows=[['Episode', '5 of 7'], ['Plant', 'Utah juniper'], ['Theme', 'daily life'], ['Region', 'Colorado Plateau'], ['Uses', 'fire · shelter · food']], view='sw', pts=[]),
 dict(cmd='CULTURES', ptitle='Fire', img='branch', rows=[['Betatakin', 'juniper fire drills'], ['Tinder', 'shredded bark'], ['Slow match', 'smouldering bark rope'], ['Carried by', 'Havasupai · Navajo · Yavapai'], ['Lasts', 'for hours']], view='sw', pts=['betatakin', 'havasu', 'dine']),
 dict(cmd='CULTURES', ptitle='Shelter', img='branch', rows=[['Betatakin', 'juniper roof beams'], ['Pit houses', 'bark and earth roofs'], ['Diné', 'juniper-log hogans'], ['Ranchers', 'posts and shingles'], ['Bark', 'diapers, sandals, rope']], view='sw', pts=['betatakin', 'dine']),
 dict(cmd='LORE', ptitle='Food', img='cones', rows=[['Hano', 'pan-heated berries'], ['Gum', 'chewed like candy'], ['Havasupai', 'berries, berry cakes'], ['Diné', 'ash in blue corn mush'], ['Begay 2017', '1 g ash ≈ glass of milk']], view='sw', pts=['hano', 'havasu', 'dine']),
 dict(cmd='LORE', ptitle='Ghost beads', img='cones', rows=[['Seeds', 'hollowed by animals'], ['Strung by', 'Navajo artists'], ['Worn', 'against bad dreams'], ['Also', 'against evil spirits'], ['From', 'what was left behind']], view='sw', pts=['dine']),
 dict(cmd='MAP', ptitle='The juniper drink', img='cones', rows=[['Genever', 'Dutch juniper spirit'], ['First sold', 'as medicine'], ['Soldiers', '“Dutch courage”'], ['Became', 'gin'], ['Prohibition', 'bathtub gin']], view='eu', pts=['lowc', 'london']),
 dict(cmd='LORE', ptitle='Job 30:4', img='branch', rows=[['Bible', 'King James'], ['Verse', 'Job 30:4'], ['Says', '“juniper roots”'], ['Hebrew', 'rotem'], ['Really', 'desert broom']], view='am', pts=['dine']),
 dict(cmd='MAP', ptitle='Next: The Sun', img='cones', rows=[['Ep 6', 'juniper and the stars'], ['Ruler', 'the Sun'], ['Element', 'fire'], ['Gathered', 'Sunday at sunrise'], ['Tradition', 'European']], view='eu', pts=['highlands']),
]
PLACES = {'hopi': [35.83, -110.38, 'HOPI'], 'huala': [35.53, -113.42, 'HUALAPAI'], 'ute': [40.30, -109.90, 'UTE'],
          'paiute': [38.95, -118.80, 'PAIUTE'], 'shosh': [39.25, -114.90, 'SHOSHONE'], 'washo': [38.95, -119.75, 'WASHO'],
          'utah': [39.30, -111.70, 'UTAH'], 'pipe': [36.86, -112.74, 'PIPE SPRING'], 'gitxsan': [55.25, -127.60, 'GITXSAN'],
          'npaiute': [39.75, -119.55, 'N. PAIUTE'], 'maya': [17.17, -91.26, 'PIEDRAS NEGRAS'], 'dine': [36.30, -109.20, 'DINÉ'], 'havasu': [36.24, -112.69, 'HAVASUPAI'], 'gcanyon': [36.10, -112.11, 'GRAND CANYON'], 'oraibi': [35.87, -110.64, 'ORAIBI'], 'hano': [35.84, -110.38, 'HANO'], 'ramah': [35.13, -108.49, 'RAMAH'], 'ozark': [36.60, -92.80, 'OZARKS'], 'betatakin': [36.68, -110.53, 'BETATAKIN'], 'lowc': [52.16, 4.49, 'LEIDEN'], 'london': [51.51, -0.13, 'LONDON'], 'highlands': [57.12, -4.71, 'HIGHLANDS'], 'europe': [48.5, 9.0, 'EUROPE']}
SRCLINE = 'SOURCES · NPS · McHENRY 1934 · SPIER 1928 · BEGAY 2017 (NPR) · LEIDEN UNIV. · KJV · SARGENT 1905 (ART)'

EPV = dict(palette=['#1b2a24','#4a6b55','#9db39a'], matrix=['#3d2f22','#5a4632'], show='EARTHY PROVISIONS', ep=5, name='DAILY LIFE', file='UTAH_JUNIPER.TXT', kind='HERBS',
           titleLine='C:\\PROVISIONS> open utah_juniper.txt',
           fields=[['SPECIMEN', 'UJ-001'], ['FAMILY', 'Cupressaceae'], ['GENUS', 'Juniperus'], ['SPECIES', 'osteosperma'], ['OLD NAME', 'J. utahensis'], ['SAYS', '“cedar”']],
           vstat=['utah_juniper.txt', 'Sargent 1905 · coloured', 'zoom 100%'],
           cmds=['VIEW', 'MAP', 'CULTURES', 'LORE', 'SHOP', 'SOURCES'],
           imgs={'branch': 'uj-branch-20261206.webp', 'cones': 'uj-cones-20261206.webp'},
           pages=PAGES, chunks=CH, places=PLACES, views={'sw': [-121, -104, 33, 42.5], 'na': [-132, -104, 33, 57], 'am': [-125, -84, 12, 45], 'eu': [-12, 28, 36, 62]},
           src=SRCLINE, bump=['UTAH JUNIPER.', 'ONE OF THE EARTH’S PROVISIONS.'],
           promos=[{'t': 'WALLPAPER.EXE · chooseyourdestiny.us', 'kind': 'walls', 'img': ['wp-spec-20261206.jpg', 'wp-desk-20261206.jpg', 'wp-spec-phone-20261206.jpg'], 'h': 'Free Utah juniper wallpapers', 'sub': 'Still and animated · desktop and phone'}],
           shop0={'title': '“Choose Your Destiny” Engraved Crystal Rings', 'price': '$12.99', 'rows': [['Item', 'engraved crystal ring'], ['Stones', 'lapis lazuli & more'], ['Also', 'Shiva’s Eye · $12.99'], ['Where', 'chooseyourdestiny.us']], 'note': 'Carry your stone with you. Each ring is engraved with Choose Your Destiny.'},
           endMsg='Your mind ran into something old and needs to restart.',
           endSub='We’re just collecting the sources. Next time: Episode 6, The Sun.',
           endInfo='<p>Open the files yourself at <em>chooseyourdestiny.us</em></p><p>If you call a support person, give them this info:</p><p><b>Sources:</b> NPS / Navajo National Monument, Betatakin juniper marker · McHenry, Grand Canyon Nature Notes (NPS, 1934) · Spier, Havasupai Ethnography (1928) · Weber &amp; Seaman, Havasupai Habitat (1985) · NPS Canyonlands, &quot;The Indomitable Juniper&quot; · NPR/KJZZ, &quot;To Get Calcium, Navajos Burn Juniper Branches&quot; (2017) · Universiteit Leiden, &quot;The dubious Leiden roots of genever and gin&quot; (2016) · KJV Job 30:4 · Art after C. S. Sargent (1905)</p><p><b>Stop code:</b> GHOST_BEADS</p>',
           TL=TL, total=TOTAL)

h = open(SRC, encoding='utf-8').read()
def R(a, b):
    global h
    assert a in h, a[:70]
    h = h.replace(a, b, 1)

R('<title>Earthy Provisions · Ep 1 · Turquoise 20261204</title>', '<title>Earthy Provisions · Ep 5 · Utah Juniper · Daily Life 20261210</title>')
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
R("(view==='world'?'WORLD VIEW · lat/long grid 15°':'SOUTHWEST · lat/long grid 1°')", "(view==='eu'?'EUROPE · lat/long grid 5°':view==='am'?'NORTH AMERICA · lat/long grid 5°':'COLORADO PLATEAU · GREAT BASIN · grid 1°')")
R("setT((performance.now()-t0)/1000%66)", "setT((performance.now()-t0)/1000%V.total)")
R("const step=view==='world'?15:1;", "const step=(view==='am'||view==='eu')?5:1;")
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

open(OUT + '/Earthy Provisions Ep5 Utah Juniper Daily Life 20261210.html', 'w', encoding='utf-8').write(h)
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
SRC_FULL = 'NPS / Navajo National Monument, Betatakin juniper marker · McHenry, Grand Canyon Nature Notes (NPS, 1934) · Spier, Havasupai Ethnography (1928) · Weber & Seaman, Havasupai Habitat (1985) · NPS Canyonlands, "The Indomitable Juniper" · NPR/KJZZ, "To Get Calcium, Navajos Burn Juniper Branches" (2017) · Universiteit Leiden, "The dubious Leiden roots of genever and gin" (2016) · KJV Job 30:4 · Art after C. S. Sargent (1905)'
posts = f"""# Earthy Provisions · Episode 5 posts
Utah Juniper 5/7 · Daily Life · {DATE}

## Text posts

**1 · Utah Juniper: Daily Life**
Medicine and ceremony are only half the story. Earthy Provisions, Episode 5: Utah Juniper in daily life. Fire drills and slow matches, juniper roof beams and hogans, bark diapers and sandals, Hopi-mesa berry treats, Diné juniper ash in blue corn mush, ghost beads, and how a Dutch juniper spirit became gin. Next time: juniper and the Sun. Only at Choose Your Destiny dot U.S
#earthyprovisions #utahjuniper #juniper #ethnobotany #folklore #gin

**Threads:** Earthy Provisions, Episode 5: Utah Juniper in daily life. Fire, shelter, food, ghost beads and gin. Only at Choose Your Destiny dot U.S #earthyprovisions #utahjuniper #ethnobotany

**YouTube/TikTok title:** Earthy Provisions · Ep 5: Utah Juniper, Daily Life

First comment: Sources: {SRC_FULL}

---

## Voice script

One continuous narration in the regular Hack The Matrix voice. Keep a full breath (about 1 second) between paragraphs: the render tool cuts scenes on those pauses.

**1 · Utah Juniper: Daily Life**

{TITLE}

{MYTH}

Utah juniper. One of the Earth's provisions.

Grab the free Utah juniper wallpapers.

{CLOSE}
"""
open(OUT + '/earthy-provisions-ep5-posts-20261210.md', 'w', encoding='utf-8').write(posts)
open(OUT + '/CHOOSEBOT-ep5-20261210.md', 'w', encoding='utf-8').write(f"""# For Choosebot: Earthy Provisions Ep 5 · Daily Life ({DATE}) · render by 11 AM ET on air day (airs 12:30 PM)
Same as Eps 0–4: voice the "## Voice script" (regular Hack The Matrix voice, 5 paragraphs, ~1 s breaths),
render with tools/zodiac_render_mp4.py "earthy-provisions/drops/{OUTNAME}" <voice.wav> <out.mp4>,
push to renders at earthy-provisions/{OUTNAME}/final/ as earthy-provisions-ep5-final-20261210.mp4 + earthy-provisions-ep5-voice-20261210.wav.
Do not post it to the socials. Claude schedules it. Post to Discord once it is live on the other platforms.
""")
open(OUT + '/READY', 'w').write('')
print('drop ok', len(CH))
