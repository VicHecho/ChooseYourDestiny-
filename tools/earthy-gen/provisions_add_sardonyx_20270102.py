# PROVISIONS.EXE: add the Sardonyx run (Dec 29, 2026 – Jan 4, 2027) to the site build. 2027-01-02
# Reads earthy-provisions/site/provisions-exe-site-20261220.html, writes provisions-exe-site-20270102.html.
# Adds: SARDONYX.STN in Stones (7 episodes, each unlocking at 12:30 PM ET on its air day), its cultures and places,
# a spinning pixel stone (the same sheet as the shop promo), four Met Open Access specimens, and the $24.99 stone in SHOP.EXE.
# Also: the Stones folder and Properties window handle multi-episode stones, and first boot opens the newest run.
import json, re, sys
R = '/home/claude/chooseyourdestiny-/earthy-provisions/site/'
src = open(R + 'provisions-exe-site-20261220.html', encoding='utf-8').read()
CDN = 'https://cdn.shopify.com/s/files/1/0664/8178/2959/files/'

def rep(old, new, count=1):
    global src
    n = src.count(old)
    if n != count:
        sys.exit(f'expected {count} of {old[:60]!r}, found {n}')
    src = src.replace(old, new)

SX = {
 "id": "sardonyx", "kind": "Stone", "file": "SARDONYX.STN", "name": "Sardonyx", "ep": 1, "code": "SX-001",
 "eps": ["s1", "s2", "s3", "s4", "s5", "s6", "s7"],
 "fields": [["SPECIMEN", "SX-001"], ["CLASS", "chalcedony"], ["BANDS", "straight"], ["MOHS", "6.5–7"], ["NAME", "sard + onyx"], ["AUGUST", "birthstone"]],
 "palette": ["#2a0c06", "#5b1b0c", "#8a2f14", "#b4502a", "#d98a5a", "#f1d6bd", "#fff6ec"], "matrix": ["#f4ece2", "#1a0a06"],
 "spin": CDN + "sardonyx-spin-pixel-sheet-20261229.webp",
 "cuts": [
  {"u": CDN + "sardonyx-au-cutout-20270102.webp", "t": "Cameo portrait of the Emperor Augustus, c. 41–54 CE", "m": "The Met 42.11.30"},
  {"u": CDN + "sardonyx-cp-cutout-20270102.webp", "t": "Double Capricorn with a portrait of Augustus, c. 27 BCE–14 CE", "m": "The Met 29.175.4"},
  {"u": CDN + "sardonyx-ar-cutout-20270102.webp", "t": "Aurora driving her chariot, 1st c. BCE–1st c. CE", "m": "The Met 26.60.59"},
  {"u": CDN + "sardonyx-rs-cutout-20270102.webp", "t": "Ring stone, 1st c. CE", "m": "The Met 48.12.3"}],
 "cutSrc": "The Metropolitan Museum of Art, Open Access",
 "tabs": [
  {"t": "General", "ep": "s1", "text": "Sardonyx is chalcedony: quartz grown in crystals too small to see, laid down layer by layer. Sard is the red layer, named for Sardis; onyx is Greek for fingernail. Pliny called it a sarda on a white ground, white like the flesh under a fingernail.",
   "rows": [["Name", "sard (Sardis) + onyx (“fingernail”)"], ["Mineral", "chalcedony, a quartz"], ["Red", "iron in the layers"], ["Straight bands", "onyx · curved bands: agate"], ["Mohs", "6.5–7"], ["Pliny", "Natural History 37.23"]], "pts": ["sardis"], "view": "med"},
  {"t": "Cutters", "ep": "s1", "text": "Pliny’s finest stones came from India and Arabia, and Khambhat in Gujarat still cuts banded stone. Brazil and Uruguay send rough to Idar-Oberstein in Germany, where dyeing agate became an art in the 1800s. Much of today’s “sardonyx” is dyed.",
   "rows": [["Pliny’s best", "India · Arabia"], ["India", "Khambhat, Gujarat"], ["Rough", "Brazil · Uruguay"], ["Germany", "Idar-Oberstein"], ["Today", "much of it dyed"], ["August", "1912 list; spinel added 2016"]], "pts": ["khambhat", "idar", "kansascity"], "view": "all"},
  {"t": "Polycrates", "ep": "s2", "text": "Around 530 BC, Polycrates of Samos never lost. His ally Pharaoh Amasis warned that the gods envy such luck, so he threw his seal ring into the sea, and a gift fish brought it back. Herodotus calls the stone an emerald; Pliny says most agreed it was a sardonyx.",
   "rows": [["Ruler", "Polycrates of Samos, c. 530 BC"], ["Ally", "Amasis II · 26th Dynasty · Sais"], ["Ring", "a seal by Theodorus of Samos"], ["Herodotus", "an emerald"], ["Pliny", "“generally agreed” a sardonyx"], ["The seal", "sardonyx leaves the wax clean"]], "pts": ["samos", "sais", "rome"], "view": "med"},
  {"t": "The Bowl", "ep": "s3", "text": "The Tazza Farnese is one sardonyx bowl, about eight inches across, carved through four layers: the gods of the Nile inside, Medusa outside. Most scholars place it at the Ptolemaic court in Alexandria. Banded stone reached Egypt by the Red Sea trade with India.",
   "rows": [["Object", "Tazza Farnese"], ["Now", "National Archaeological Museum, Naples"], ["Made", "Alexandria, c. 200–31 BC (most scholars)"], ["Inside", "the Nile · Isis on a sphinx · the Etesian winds"], ["Outside", "Medusa"], ["Periplus 48–49", "onyx shipped out of Barygaza"]], "pts": ["alexandria", "naples", "barygaza"], "view": "med"},
  {"t": "Breastplate", "ep": "s4", "text": "Josephus, a priest of the Second Temple, began the high priest’s breastplate with a sardonyx, a topaz and an emerald, and put two more sardonyxes on his shoulders. At the other end of the Bible, Revelation 21 makes sardonyx the fifth foundation of the New Jerusalem.",
   "rows": [["Exodus 28", "12 stones for 12 tribes"], ["Josephus", "“a sardonyx, a topaz, and an emerald”"], ["First stone", "Reuben (rabbinic tradition)"], ["Shoulders", "two more sardonyxes"], ["Revelation 21:20", "“The fifth, sardonyx”"], ["Aberdeen Bestiary", "black, white, red: a sermon"]], "pts": ["jerusalem", "rome", "aberdeen"], "view": "med"},
  {"t": "Planets", "ep": "s5", "text": "The old books split between the Sun and Mars. Kozminsky (1922) gave the fifth breastplate stone to the fifth sign, Leo, and called it royal. Cunningham gives it to Mars and fire. The Aberdeen Bestiary says it brings boldness and victory; Agrippa’s twelve stones begin with “Sardonius.”",
   "rows": [["Kozminsky 1922", "☉ Sun · Leo · royal"], ["Cunningham 1988", "♂ Mars · fire"], ["Powers", "protection · courage · marriage"], ["Aberdeen Bestiary", "boldness and victory"], ["Marbod", "only for the chaste and humble"], ["Agrippa 1533", "twelve stones, “Sardonius” first"]], "pts": ["aberdeen", "rennes", "cologne"], "view": "eu"},
  {"t": "Cameos", "ep": "s6", "text": "Cut into the stone, it is a seal; cut the background away, it is a cameo. Pliny names Scipio Africanus the first Roman to wear sardonyx, and Claudius wore it often. The Great Cameo of France, five layers deep, reached Paris when Louis IX acquired it in 1247.",
   "rows": [["Intaglio", "cut in: a seal"], ["Cameo", "raised: a picture"], ["First Roman", "Scipio Africanus (Pliny)"], ["Great Cameo", "5 layers · 24 figures · c. AD 23"], ["1247", "Louis IX, from Constantinople"], ["Now", "BnF Cabinet des Médailles"]], "pts": ["rome", "constantinople", "paris"], "view": "med"},
  {"t": "The Body", "ep": "s7", "text": "Lilly’s Christian Astrology (1647) gives Leo the heart, back and sides, so a Leo stone sits at the heart. The lore was worn, never swallowed. The real story is the dust: cutting quartz makes silica dust, and agate cutters in Khambhat have suffered silicosis. History, not advice.",
   "rows": [["Leo rules", "heart · back · sides"], ["Lilly", "Christian Astrology, 1647"], ["Lore", "worn, not swallowed"], ["The dust", "crystalline silica"], ["Khambhat", "silicosis among agate cutters"], ["Record", "Chaudhury et al., Lung India 2010"]], "pts": ["khambhat"], "view": "all"}],
 "src": "Pliny, Natural History 37 (tr. Bostock & Riley, 1857) · Herodotus 3.39–43 (tr. Macaulay, 1890) · Periplus 48–49 · Millingen (1826) · Dwyer (1992) · Plantzos (1996) · Belozerskaya (2012) · Josephus, Antiquities 3.7–8 (tr. Whiston) · Revelation 21 (KJV) · Aberdeen Bestiary, MS 24 · Kozminsky (1922) · Cunningham (1988) · Agrippa (1651) · BnF Camée 264 · Lilly (1647) · Chaudhury et al., Lung India (2010) · AGS · GIA · Art: The Met Open Access"}

PL = {"sardis": [38.49, 28.04, "SARDIS"], "samos": [37.69, 26.94, "SAMOS"], "sais": [30.97, 30.77, "SAIS"], "alexandria": [31.2, 29.92, "ALEXANDRIA"],
      "naples": [40.85, 14.27, "NAPLES"], "barygaza": [21.7, 72.98, "BARYGAZA"], "khambhat": [22.31, 72.62, "KHAMBHAT"], "idar": [49.71, 7.31, "IDAR-OBERSTEIN"],
      "kansascity": [39.1, -94.58, "KANSAS CITY"], "jerusalem": [31.78, 35.23, "JERUSALEM"], "aberdeen": [57.15, -2.1, "ABERDEEN"], "rennes": [48.11, -1.68, "RENNES"],
      "cologne": [50.94, 6.96, "COLOGNE"], "constantinople": [41.01, 28.98, "CONSTANTINOPLE"]}

NAT = [
 ["Ancient Israel", "a sardonyx leads Josephus’s breastplate list; two more sit on the high priest’s shoulders", "jerusalem", "s4"],
 ["Byzantium", "the Great Cameo kept in Constantinople before 1247", "constantinople", "s6"],
 ["Early Christians", "Revelation 21: sardonyx, the fifth foundation of the New Jerusalem", "", "s4"],
 ["France", "Louis IX acquires the Great Cameo for the Sainte-Chapelle, 1247", "paris", "s6"],
 ["Germany", "Idar-Oberstein cutters make dyeing agate an art, 1800s", "idar", "s1"],
 ["Greeks (Samos)", "Polycrates’ seal ring, thrown into the sea and found in a fish (Herodotus)", "samos", "s2"],
 ["India", "Pliny’s finest sardonyx; Khambhat still cuts banded stone", "khambhat", "s1"],
 ["India", "onyx shipped out of Barygaza on the Red Sea trade (Periplus)", "barygaza", "s3"],
 ["Kemet (Ancient Egypt)", "Pharaoh Amasis II warns Polycrates about his luck", "sais", "s2"],
 ["Medieval England", "Aberdeen Bestiary: black, white and red read as a sermon", "aberdeen", "s4"],
 ["Medieval France", "Marbod of Rennes: its one virtue needs the chaste and humble", "rennes", "s5"],
 ["Ptolemaic Egypt", "the Tazza Farnese, carved through four layers in Alexandria", "alexandria", "s3"],
 ["Renaissance occultists", "Agrippa opens his twelve stones with “Sardonius” (1533)", "cologne", "s5"],
 ["Rome", "Augustus sets Polycrates’ stone in the Temple of Concord (Pliny)", "rome", "s2"],
 ["Rome", "Scipio Africanus and Claudius wear sardonyx; emperors in cameo", "rome", "s6"],
 ["United States", "Kansas City jewelers make sardonyx an August birthstone, 1912", "kansascity", "s1"]]

EPS = [("s1", "Meet the Sardonyx", "2026-12-29"), ("s2", "The Ring of Polycrates", "2026-12-30"), ("s3", "The Bowl of the Ptolemies", "2026-12-31"),
       ("s4", "The Breastplate and the City", "2027-01-01"), ("s5", "The Planets", "2027-01-02"), ("s6", "The Cameos of Rome", "2027-01-03"), ("s7", "The Body", "2027-01-04")]

J = lambda o: json.dumps(o, ensure_ascii=False)
# data
rep('"src": "Deveney (1996)', '"src": "Deveney (1996)')
i = src.index('(1875)"}];', src.index('"id": "hashish"'))
src = src[:i] + '(1875)"},\n ' + J(SX) + '];' + src[i + len('(1875)"}];'):]
rep('"calcutta": [22.57, 88.36, "CALCUTTA"]});', '"calcutta": [22.57, 88.36, "CALCUTTA"]});\nObject.assign(PLACES,' + J(PL) + ');')
rep("at:[-95,35,-32,55]};", "at:[-95,35,-32,55],med:[-12,80,8,60]};")
rep("dogbane:'hashish'};", "dogbane:'hashish',sardonyx:'sardonyx'};")
nat = ',\n'.join(' ' + J({"n": n, "spec": "sardonyx", "use": u, "place": p, "ep": e}) for n, u, p, e in NAT)
rep('Rio’s 1830 pipe law", "place": "rio", "ep": "x4"}];', 'Rio’s 1830 pipe law", "place": "rio", "ep": "x4"},\n' + nat + '];')
eps = ',\n'.join(' ' + J({"id": i, "f": f"EP0{i[1]}_SARDONYX.AVI", "show": f"Sardonyx {i[1]}/7 · {t}", "s": "sardonyx", "p": "Sardonyx", "air": a}) for i, t, a in EPS)
rep('"air": "2026-12-28"},\n {id:\'tq\'', '"air": "2026-12-28"},\n' + eps + ',\n {id:\'tq\'')
rep("const SHOP=[\n", "const SHOP=[\n {t:'Sardonyx',p:'$24.99',u:'https://chooseyourdestiny.us/products/sardonyx',img:'https://cdn.shopify.com/s/files/1/0664/8178/2959/files/s-l960_8c1edca8-92c9-495a-81b6-f0367ed65e22.jpg?v=1756779612'},\n")

# Stones folder: multi-episode stones show like herbs (EP 1–7, Ep n of 7, hidden until Ep 1 airs)
rep("SPEC.filter(s=>s.kind==='Stone').map(s=>'<tr class=\"row\" tabindex=\"0\" data-s=\"'+s.id+'\"><td>💎 '+s.file+'</td><td>'+s.code+'</td><td>EP '+s.ep+'</td><td class=\"dim\">'+s.status+'</td></tr>')",
    "SPEC.filter(s=>s.kind==='Stone'&&herbOut(s)).map(s=>'<tr class=\"row\" tabindex=\"0\" data-s=\"'+s.id+'\"><td>💎 '+s.file+'</td><td>'+s.code+'</td><td>'+(s.eps?'EP 1–'+s.eps.length:'EP '+s.ep)+'</td><td class=\"dim\">'+herbStatus(s)+'</td></tr>')")
rep("stat:[SPEC.length+' object(s)','Stones']", "stat:[SPEC.filter(s=>s.kind==='Stone'&&herbOut(s)).length+' object(s)','Stones']")
rep("(S.kind==='Herb'?S.name.toUpperCase()+' · EP 1–7':'EP '+S.ep)", "(S.eps?S.name.toUpperCase()+' · EP 1–'+S.eps.length:'EP '+S.ep)")
rep("stat:[S.file.toLowerCase(),'160×100 · 16 col','EP '+S.ep]", "stat:[S.file.toLowerCase(),S.spin?'48 frames · spinning':'160×100 · 16 col',S.eps?'EP 1–'+S.eps.length:'EP '+S.ep]")

# Properties window: spinning stone (Pixel) and a cycle of museum pieces (Specimen)
rep("'</div>'+(S.cut?'<div style=\"display:flex;gap:6px;margin:6px 0\">",
    "(S.spin?'<div class=\"spinS\" role=\"img\" aria-label=\"A '+esc(S.name.toLowerCase())+' stone spinning\" style=\"position:absolute;inset:6px;display:flex;justify-content:center;align-items:center;pointer-events:none\"><span style=\"height:100%;aspect-ratio:1;background:url('+S.spin+') 0 0/800% 600% no-repeat;image-rendering:pixelated\"></span></div>':'')"
    "+(S.cuts?'<img class=\"cutImg\" src=\"'+S.cuts[0].u+'\" alt=\"'+esc(S.cuts[0].t)+'\" style=\"display:none;position:absolute;inset:6px;width:calc(100% - 12px);height:calc(100% - 12px);object-fit:contain;background:#f0c98a\">':'')"
    "+'</div>'+(S.cuts?'<div style=\"display:flex;gap:6px;margin:6px 0\"><button class=\"btn\" data-vw=\"px\" aria-pressed=\"true\">Pixel</button><button class=\"btn\" data-vw=\"sp\" aria-pressed=\"false\">Specimen</button><button class=\"btn\" data-nx aria-label=\"Next specimen\">▸</button></div><div class=\"cap\" style=\"font-size:11px;color:#444;min-height:2.4em\"></div>':'')"
    "+(S.cut?'<div style=\"display:flex;gap:6px;margin:6px 0\">")
rep("   (S.kind==='Herb'?drawHerb:drawStone)(w.querySelector('.stoneC'),S,S.ep*7);",
    "   if(S.spin){const cv=w.querySelector('.stoneC'),g=cv.getContext('2d');for(let y=0;y<cv.height;y++)for(let X=0;X<cv.width;X++){g.fillStyle=(B4[y%4][X%4]>8)?'#2a1410':'#1a0c09';g.fillRect(X,y,1,1)}\n"
    "    const sp=w.querySelector('.spinS span');let f=0;if(!matchMedia('(prefers-reduced-motion: reduce)').matches){const iv=setInterval(()=>{if(!document.body.contains(sp)){clearInterval(iv);return}f=(f+1)%48;sp.style.backgroundPosition=(f%8*100/7)+'% '+(Math.floor(f/8)*20)+'%'},80)}}\n"
    "   else (S.kind==='Herb'?drawHerb:drawStone)(w.querySelector('.stoneC'),S,S.ep*7);\n"
    "   if(S.cuts){let k=0;const im=w.querySelector('.cutImg'),sp=w.querySelector('.spinS'),cap=w.querySelector('.cap');\n"
    "    const setK=()=>{const c=S.cuts[k];im.src=c.u;im.alt=c.t;cap.textContent=c.t+' · '+c.m+' · '+(k+1)+' of '+S.cuts.length};\n"
    "    const mode=spec=>{im.style.display=spec?'block':'none';sp.style.display=spec?'none':'flex';w.querySelector('[data-vw=sp]').setAttribute('aria-pressed',spec);w.querySelector('[data-vw=px]').setAttribute('aria-pressed',!spec);if(spec)setK();else cap.textContent='Pixel stone, spinning. Specimen: real sardonyx, '+S.cutSrc+'.'};\n"
    "    w.querySelector('[data-vw=px]').onclick=()=>mode(false);w.querySelector('[data-vw=sp]').onclick=()=>mode(true);w.querySelector('[data-nx]').onclick=()=>{k=(k+1)%S.cuts.length;mode(true)};mode(false)}")

rep("   w.querySelectorAll('[data-vw]').forEach(b=>b.onclick=()=>{const sp=b.dataset.vw==='sp';", "   if(S.cut)w.querySelectorAll('[data-vw]').forEach(b=>b.onclick=()=>{const sp=b.dataset.vw==='sp';")

# first boot: README + the run whose latest episode has aired
rep("OPEN.readme();openSpec((SPEC.filter(s=>s.kind==='Herb'&&herbOut(s)).pop()||{id:'juniper'}).id);",
    "OPEN.readme();openSpec((EPISODES.filter(e=>e.s&&e.air&&aired(e.id)).pop()||{s:'juniper'}).s);")
rep("<p style=\"margin-top:8px;color:#444\">Double-click a file to open its Properties. More stones are on the way",
    "<p style=\"margin-top:8px;color:#444\">Double-click a file to open its Properties. One stone may take several episodes. More stones are on the way")

open(R + 'provisions-exe-site-20270102.html', 'w', encoding='utf-8').write(src)
print('ok', len(src))
