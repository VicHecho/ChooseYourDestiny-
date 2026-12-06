# Build "Earthy Provisions Ep1 Utah Juniper" episode page from the Turquoise pilot engine.
import re, json, os, shutil
from PIL import Image

R0 = '/home/claude/chooseyourdestiny-/earthy-provisions'
SRC = R0 + '/pilot-turquoise-20261204/Earthy Provisions Ep1 Turquoise 20261204.html'
DATE = '2026-12-06'
OUT = R0 + '/drops/' + DATE
os.makedirs(OUT, exist_ok=True)
for f in ['cyd-qr-20261204.png', 'vic-doodle-20261204.png', 'cyd-wordmark-glow-20261201.png']:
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
assert len(secs) == 8, [x[0] for x in secs]
SPLIT = lambda p: [x for x in re.split(r'(?<=[.!?:])\s+(?=[A-Z])', p) if x]
BOOT = secs[0][1]
first_core = secs[6][1].replace(' This is Earthy Provisions.', '')
mids = [(n, t) for n, t in secs[1:6]] + [(secs[6][0], first_core)]
MYTH = ' '.join(t for _, t in mids)
CH = []
for pi, (_, text) in enumerate(mids):
    for x in SPLIT(text): CH.append([pi + 1, x])
assert [c[1] for c in CH] == SPLIT(MYTH), 'sentence split mismatch'
t = 10.0
for c in CH:
    c.append(round(t, 2)); t += len(c[1]) / 14.5 + 0.6
MYTH_END = round(t + 0.6, 2)
P1 = MYTH_END + 2.5
TL = [[0, 10, 'title'], [10, MYTH_END, 'myth'], [MYTH_END, P1, 'bump'], [P1, P1 + 3.3, 'promo1'], [P1 + 3.3, P1 + 6.6, 'promo2'], [P1 + 6.6, P1 + 10, 'promo3'], [P1 + 10, P1 + 18, 'end']]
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
           src=SRCLINE, bump=['THIS IS EARTHY PROVISIONS.'],
           promos=[{'t': 'HACK_THE_MATRIX.BOOK · chooseyourdestiny.us', 'kind': 'book', 'img': 'htm-cover.jpg', 'h': 'Hack The Matrix', 'sub': 'Our book. Day by day.'},
                   {'t': 'PROVISIONS.EXE · chooseyourdestiny.us', 'kind': 'img', 'img': 'desk-20261206.webp', 'h': 'The Earthy Provisions interactive experience', 'sub': 'Stones · Herbs · Cultures'},
                   {'t': 'WALLPAPER.EXE · chooseyourdestiny.us', 'kind': 'walls', 'img': ['wp-desk-20261206.jpg', 'wp-spec-20261206.jpg', 'wp-spec-phone-20261206.jpg'], 'h': 'Free wallpapers', 'sub': 'Desktop and phone · always free'}],
           shop0={'title': '“Choose Your Destiny” Engraved Crystal Rings', 'price': '$12.99', 'rows': [['Item', 'engraved crystal ring'], ['Stones', 'lapis lazuli & more'], ['Also', 'Shiva’s Eye · $12.99'], ['Where', 'chooseyourdestiny.us']], 'note': 'Carry your stone with you. Each ring is engraved with Choose Your Destiny.'},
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

R("""let ci=0;V.chunks.forEach((c,i)=>{if(t>=c[2]-0.2)ci=i});""","""const CT=(L.ms&&L.ms.length===V.chunks.length)?L.ms:V.chunks.map(c=>c[2]);let ci=0;CT.forEach((x,i)=>{if(t>=x-0.2)ci=i});""")
R("""$('line').textContent=typed(C[1],C[2],t)""","""$('line').textContent=typed(C[1],CT[ci],t)""")
R("""<div class="t"><i class="ic"></i>SHOP.EXE · chooseyourdestiny.us<span class="bx">""","""<div class="t"><i class="ic"></i><span id="shopT">SHOP.EXE</span><span class="bx">""")
R("""if(/^promo/.test(scene)){""","""if(/^promo/.test(scene)){const k=+scene.slice(5)-1,Q=V.promos[k];$('oShop').classList.add('on');setCmd(k===1?'VIEW':'SHOP');$('shopT').textContent=Q.t;
  if($('shopBody').dataset.k!==String(k)){$('shopBody').dataset.k=k;let m='';
   if(Q.kind==='book')m='<div style="height:760px;display:flex;align-items:center;justify-content:center;perspective:1600px;background:#001c1c"><img id="pbook" src="'+Q.img+'" style="height:640px;box-shadow:16px 16px 0 rgba(0,0,0,.5)"></div>';
   else if(Q.kind==='img')m='<div style="height:760px;padding:16px;background:#008080"><img src="'+Q.img+'" style="width:100%;height:100%;object-fit:contain"></div>';
   else m='<div style="height:760px;position:relative;background:#001c1c;overflow:hidden">'+Q.img.map((s,i)=>'<img class="pw" src="'+s+'" style="position:absolute;'+(i<2?'width:600px;left:'+(30+i*200)+'px;top:'+(60+i*260)+'px':'height:600px;right:40px;top:90px')+';border:6px solid #fff;box-shadow:10px 10px 0 rgba(0,0,0,.45)">').join('')+'</div>';
   $('shopBody').innerHTML=m+'<div class="shopNote sunk" style="margin-top:16px"><b style="font-size:40px;color:#000080">'+Q.h+'</b><br>'+Q.sub+'</div>'}
  if(Q.kind==='book'){const b=$('pbook');if(b)b.style.transform='rotateY('+(sp*360-30)+'deg)'}
  if(Q.kind==='walls')document.querySelectorAll('.pw').forEach((e,i)=>{const d=Math.max(0,Math.min(1,(sp-i*0.18)/0.3));e.style.transform='translateX('+((1-d)*900)+'px)';e.style.opacity=d});
  $('spk').textContent='NEW AT CHOOSE YOUR DESTINY';$('line').textContent=Q.h+' · chooseyourdestiny.us';return}
 if(false){""")
R("""$('shopBody').innerHTML='<div class="sb">""","""if(V.shop)$('shopBody').innerHTML='<div class="sb">""")

open(OUT + '/Earthy Provisions Ep0 Welcome 20261206.html', 'w', encoding='utf-8').write(h)
print('chunks', len(CH), 'myth end', MYTH_END, 'total', TOTAL)

# ---- drop kit: promo assets, music bed, posts (voice script), READY
from PIL import Image as _I
shutil.copy('/home/claude/chooseyourdestiny-/the-zodiac/2026-12-07/htm-cover.jpg', OUT)
W = R0 + '/wallpapers/'
for src, dst, size in [('earthy-provisions-desktop-desktop-20261206.png', 'wp-desk-20261206.jpg', (900, 506)),
                       ('utah-juniper-specimen-desktop-20261206.png', 'wp-spec-20261206.jpg', (900, 506)),
                       ('utah-juniper-specimen-phone-20261206.png', 'wp-spec-phone-20261206.jpg', (338, 600))]:
    _I.open(W + src).convert('RGB').resize(size).save(OUT + '/' + dst, quality=88)
import subprocess
theme = R0 + '/pilot-turquoise-20261204/earthy-provisions-theme-20261204.m4a'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-stream_loop', '3', '-i', theme, '-t', '300', '-af', 'afade=t=out:st=296:d=4',
                '-c:a', 'aac', '-b:a', '192k', OUT + '/earthy-provisions-theme-loop-20261206.m4a'], check=True)
SRC_FULL = 'Moerman, Native American Medicinal Plants (2009) · Train, Henrichs & Archer, Medicinal Uses of Plants by Indian Tribes of Nevada (USDA, 1941) · Art after C. S. Sargent (1905)'
posts = f"""# Earthy Provisions · Episode 0 posts
Welcome to the Provisions · {DATE}

## Text posts

**0 · Welcome to the Provisions**
Every stone and every plant has a story older than any empire. Earthy Provisions, Episode 0: Welcome to the Provisions. A new series on the stones and plants of the Earth, and how our distant cousins and other groups interacted with them. Each plant gets its own run of episodes, with astrology, medical astrology and the deep cuts. First file: the Utah juniper. New episodes daily. Only at Choose Your Destiny dot U.S
#earthyprovisions #herbs #ethnobotany #juniper #folklore #astrology

First comment: Sources: {SRC_FULL}

---

## Voice script

One continuous narration in the regular Hack The Matrix voice. Keep a full breath (about 1 second) between paragraphs: the render tool cuts scenes on those pauses.

**0 · Welcome to the Provisions**

{BOOT}

{MYTH}

This is Earthy Provisions.

Our book, Hack The Matrix. The Earthy Provisions interactive experience. And free wallpapers.

All at Choose Your Destiny dot U.S
"""
open(OUT + f'/earthy-provisions-ep0-posts-{DATE.replace("-", "")}.md', 'w', encoding='utf-8').write(posts)
open(OUT + '/CHOOSEBOT-20261206.md', 'w', encoding='utf-8').write(f"""# For Choosebot: Earthy Provisions Ep 0 ({DATE})
Same workflow as The Zodiac:
1. Voice the "## Voice script" in the posts .md with the regular Hack The Matrix voice (5 paragraphs, ~1 s breath between them).
2. Render: python3 tools/zodiac_render_mp4.py "earthy-provisions/drops/{DATE}" <voice.wav> <out.mp4>
   (music bed: earthy-provisions-theme-loop-20261206.m4a in this folder)
3. Push the final mp4 + voice wav to the renders branch at earthy-provisions/{DATE}/final/
   named earthy-provisions-ep0-final-20261206.mp4 and earthy-provisions-ep0-voice-20261206.wav.
4. Claude checks it and schedules it. Do not post it yourself.
""")
open(OUT + '/READY', 'w').write('')
print('drop kit ok', sorted(os.listdir(OUT)))
