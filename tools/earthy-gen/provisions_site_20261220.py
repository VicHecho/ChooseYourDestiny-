# PROVISIONS.EXE (the Earthy Provisions desktop on chooseyourdestiny.us/pages/provisions): Dec 20 update.
# Builds earthy-provisions/site/provisions-exe-site-20261220.html from the Dec 6 version (the one the live page loads):
#  - files unlock on their own at 12:30 PM ET on each episode's air date (no more hand-kept list; the shop
#    metafield cyd_provisions.aired and ?through= previews still work)
#  - Utah juniper: air dates for all seven, episode titles as aired
#  - new herbs: HOLLY.TXT (Dec 15-21) and HASHISH.TXT (Dec 22-28), their episodes, places and cultures
#  - a herb is listed once its first episode has aired; the Herbs folder shows how many of its episodes are out
# Usage: python3 tools/earthy-gen/provisions_site_20261220.py
import os, json
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', '..', 'earthy-provisions', 'site')
h = open(os.path.join(SITE, 'provisions-exe-site-20261206.html'), encoding='utf-8').read()
CDN = 'https://cdn.shopify.com/s/files/1/0664/8178/2959/files/'


def R(a, b, n=1):
    global h
    assert h.count(a) == n, (h.count(a), a[:90])
    h = h.replace(a, b)


J = lambda o: json.dumps(o, ensure_ascii=False)


def tab(t, ep, text, rows, pts=(), view=None):
    d = {'t': t, 'ep': ep, 'text': text, 'rows': [list(r) for r in rows], 'pts': list(pts)}
    if view:
        d['view'] = view
    return d


HOLLY = {'id': 'holly', 'kind': 'Herb', 'file': 'HOLLY.TXT', 'name': 'Holly', 'ep': 1, 'code': 'IL-001', 'eps': ['h%d' % i for i in range(1, 8)],
 'fields': [['SPECIMEN', 'IL-001'], ['FAMILY', 'Aquifoliaceae'], ['GENUS', 'Ilex'], ['SPECIES', 'opaca · vomitoria'], ['HALE 1891', 'I. cassine'], ['SAYS', '“Christmas holly”']],
 'palette': ['#1b2a24', '#2f4a3c', '#3f6b45', '#5f8f5a', '#9db39a'], 'cone': ['#c62828', '#ff7a6b'],
 'tabs': [
  tab('General', 'h1', 'Holly is a whole family of trees, Ilex. Our native Christmas holly is Ilex opaca, American holly: opaca means dull, for its matte leaves. Its “berries” are drupes, each holding several hard pits, and only female trees bear them.',
      [['Genus', 'Ilex'], ['American holly', 'Ilex opaca'], ['English holly', 'Ilex aquifolium'], ['Fruit', 'drupes, several pits'], ['Trees', 'male or female'], ['Warning', 'berries are poisonous']]),
  tab('Yaupon', 'h1', 'Yaupon, Ilex vomitoria, is holly’s coastal cousin and, says the USDA, North America’s only native caffeine plant. The Catawba called it yap, “tree”; the Creek, ássi; the Timucua, cassine; the Chitimacha, nu’ut.',
      [['Latin', 'Ilex vomitoria'], ['Catawba', 'yap, “tree”'], ['Creek', 'ássi'], ['Timucua', 'cassine'], ['Chitimacha', 'nu’ut']], ['catawba', 'creek', 'timucua', 'chitimacha'], 'se'),
  tab('Black Drink', 'h2', 'Before a council, a ball game or a war, men across the Southeast drank yaupon brewed black and frothy, served hot in shell cups. Among the Creek it was ássi, drunk at the square ground and at the Busk, to empty out the old before the new corn.',
      [['Leaves', 'parched, then boiled black'], ['Served', 'hot, in shell cups'], ['Creek', 'ássi · the Busk'], ['Purpose', 'purification'], ['Osceola', 'As-sin Yahole, singer at the black drink']], ['creek', 'seminole', 'timucua'], 'se'),
  tab('Mississippian', 'h3', 'Around 1050, Cahokia rose across the Mississippi from today’s St. Louis. In 2012, residue in its beakers showed caffeine, theobromine and ursolic acid, the signature of holly: yaupon carried hundreds of miles north for one ritual drink.',
      [['Culture', 'Mississippian'], ['Site', 'Cahokia, Illinois'], ['Dated', '1050–1250'], ['Found', 'caffeine · theobromine · ursolic acid'], ['Record', 'Crown, Emerson et al., PNAS 2012']], ['cahokia', 'spiro'], 'world'),
  tab('Medicine', 'h4', 'The same few uses turn up among nations that spoke different languages. The Alabama and Choctaw washed sore eyes with American holly, the Koasati rubbed its bark on itching skin, and the Catawba drank a leaf decoction for measles. History, not advice.',
      [['Alabama', 'bark wash, sore eyes'], ['Choctaw', 'leaf drops, sore eyes'], ['Koasati', 'bark on itching skin'], ['Catawba', 'leaf decoction, measles'], ['Cherokee · Creek · Natchez', 'yaupon for cleansing'], ['Record', 'Taylor 1940 · Moerman 2009']], ['alabama', 'choctaw', 'koasati', 'catawba', 'cherokee', 'natchez'], 'se'),
  tab('Planets', 'h5', 'Culpeper put holly “under the dominion of Saturn,” its berries not ripe until Christmas. Modern magic gives it to Mars and fire: protection, luck, dream magic, a guard against lightning. Pliny called a holly at the house a preservative against sorceries.',
      [['Old herbals', '♄ Saturn'], ['Modern magic', '♂ Mars · fire'], ['Powers', 'protection · luck · dreams'], ['Pliny', 'against sorceries'], ['Ireland', 'cuileann · Ogham tinne']], ['london', 'rome', 'ireland'], 'eu'),
  tab('Carolina Tea', 'h6', 'For two hundred years the Carolina coast drank yaupon as everyday tea. Lawson called it the Indian tea in 1709, Europe bought it as Carolina tea, and in the Civil War blockade the Hatteras yaupon works shipped it across the South.',
      [['1709', 'Lawson: “the Indian tea”'], ['Europe', 'Carolina · South Sea tea'], ['Civil War', 'Hatteras yaupon works'], ['On the map', 'Yaupon Beach · Yaupon Hill'], ['Today', 'small farms sell it again']], ['obx', 'hatteras'], 'se'),
  tab('The Body', 'h7', 'In medical astrology Saturn rules the bones, joints, teeth and spleen, and holly, Saturn’s tree, went into warm compresses for breaks and joints. The berries hold saponins: poisonous to people, and the ASPCA lists holly as toxic to dogs, cats and horses.',
      [['♄ rules', 'bones · joints · teeth · spleen'], ['Culpeper', 'warm compresses'], ['Berries', 'poisonous (saponins)'], ['Pets', 'toxic to dogs, cats, horses'], ['Cousins', 'yerba mate · guayusa']], ['guarani', 'kichwa'], 'all')],
 'cut': CDN + 'holly-cutout-20261220.webp', 'cutSrc': 'Sargent, The Silva of North America (1891), coloured',
 'src': 'Hale (USDA, 1891) · Adair (1775) · Bartram (1791) · Crown, Emerson et al., PNAS (2012) · Taylor (Harvard, 1940) · Moerman (2009) · Culpeper · Cunningham (1985) · Pliny 24.72 · Lawson (1709) · NCpedia · USDA NRCS · ASPCA'}

HASHISH = {'id': 'hashish', 'kind': 'Herb', 'file': 'HASHISH.TXT', 'name': 'Hashish', 'ep': 1, 'code': 'CS-001', 'eps': ['x%d' % i for i in range(1, 8)],
 'fields': [['SPECIMEN', 'CS-001'], ['FAMILY', 'Cannabaceae'], ['GENUS', 'Cannabis'], ['SPECIES', 'sativa'], ['ARABIC', 'ḥashīsh, “grass”'], ['RANDOLPH', '“the royal road”']],
 'palette': ['#1d2416', '#3d4a22', '#56662f', '#7d8f45', '#a9b47c'], 'cone': ['#8a9a3a', '#d6dc9a'],
 'tabs': [
  tab('The Royal Road', 'x1', 'March 29, 1858: Paschal Beverly Randolph, a free man of color, said he left his body, and he credited hashish. He called it “the royal road” to the spirit world, and he was one of the first Americans to sell it as one.',
      [['Man', 'P. B. Randolph'], ['Born', '1825, Five Points, New York'], ['Was', 'barber · medium · doctor · novelist'], ['Founded', 'a Rosicrucian order'], ['Called it', '“the royal road”']], ['nyc'], 'us'),
  tab('The Plant', 'x2', 'Hemp grown for rope and cannabis grown for resin are one species, Cannabis sativa; what changed was how people bred it. The resin gathers on the female flowers, and pressed into dark cakes it is hashish, from the Arabic for grass.',
      [['Latin', 'Cannabis sativa'], ['Family', 'Cannabaceae'], ['Resin', 'on female flowers'], ['Arabic', 'ḥashīsh, “grass”'], ['India', 'bhang · ganja · charas'], ['Angola · Brazil', 'diamba · maconha']], ['cairo', 'varanasi', 'luanda', 'rio'], 'all'),
  tab('Two Indian Hemps', 'x2', '“Indian hemp” on an old American pharmacy shelf meant cannabis from India. Across North America it is also the old name for dogbane, Apocynum cannabinum, a native plant whose fiber Native nations twisted into cordage, nets and bags. Dogbane is poisonous.',
      [['Pharmacy', 'cannabis from India'], ['Also', 'dogbane'], ['Latin', 'Apocynum cannabinum'], ['Fiber', 'cordage · nets · bags'], ['Good to know', 'dogbane is poisonous']], ['calcutta', 'nyc'], 'all'),
  tab('Old World', 'x3', 'Around 440 BC Herodotus wrote that the Scythians threw hemp seed on red-hot stones inside a felt tent. In the 1940s the frozen tombs of the Altai turned up tent frames, cauldrons of stones and charred hemp seed. The drugged Assassins are a legend.',
      [['Scythians', 'hemp seed on hot stones'], ['Thracians', 'hemp cloth like linen'], ['Altai', 'Pazyryk tombs, 1940s'], ['China', 'cloth · rope · paper'], ['India', 'bhang for Shiva'], ['Assassins', 'the word real, the drugging a legend']], ['scythia', 'thrace', 'pazyryk', 'china', 'varanasi', 'alamut'], 'as'),
  tab('Angola to Rio', 'x4', 'In Angola the plant was diamba, liamba, riamba. The word crossed to Brazil with the enslaved, where the plant was called fumo de Angola. On October 4, 1830, Rio fined sellers of the pito do pango and jailed the enslaved who used it. In Kentucky, enslaved hands broke hemp for cotton bagging.',
      [['Angola', 'diamba · liamba · riamba'], ['Brazil', 'fumo de Angola · maconha'], ['Rio, 1830', 'three days in jail'], ['Kentucky', 'hemp rope and bagging'], ['Same plant', 'different hands']], ['luanda', 'rio', 'kentucky'], 'at'),
  tab('Planets', 'x5', 'England’s 1652 herbal calls hemp “a plant of Saturn,” good for more than halters, and its old folk names are gallowgrass and neckweed. Modern magical herbals keep Saturn, make it feminine and watery, and give it healing, love, visions and meditation.',
      [['Old herbals', '♄ Saturn'], ['Folk names', 'gallowgrass · neckweed'], ['Element', 'water'], ['Powers', 'healing · love · visions · meditation'], ['India', 'Shiva']], ['london', 'varanasi'], 'world'),
  tab('Hashish Eaters', 'x6', 'In 1839 O’Shaughnessy tested “Indian hemp” in Calcutta. In 1840s Paris, Moreau’s Club des Hashischins met at the Hôtel Pimodan and Gautier wrote it up. In 1850 the U.S. Pharmacopeia listed it, in 1857 Ludlow published The Hasheesh Eater, and around 1855 Randolph found it in Paris.',
      [['1839', 'O’Shaughnessy, Calcutta'], ['Paris', 'Club des Hashischins'], ['1850', 'U.S. Pharmacopeia'], ['1857', 'The Hasheesh Eater'], ['Randolph', 'Cahagnet’s circle, c. 1855']], ['calcutta', 'paris', 'poughkeepsie'], 'all'),
  tab('Toledo, 1875', 'x7', 'July 29, 1875, Toledo: Randolph dead at forty-nine. The paper said by his own hand, the county death record says accidental, and his order later told of a dying friend’s confession. His teachings carried on in the Hermetic Brotherhood of Luxor.',
      [['Died', 'July 29, 1875, Toledo'], ['The Blade', '“By His Own Hand”'], ['County record', 'accidental'], ['His order', 'a deathbed confession'], ['Legacy', 'H. B. of Luxor']], ['toledo', 'boston'], 'us')],
 'cut': CDN + 'hashish-cutout-20261220.webp', 'cutSrc': 'Thomé, Flora von Deutschland (1885)',
 'src': 'Deveney (1996) · Hanegraaff (2016) · Herodotus 4.73–75 · Rudenko (1953) · Daftary (1994) · Duvall (2016) · Rio postura (1830) · Hopkins (1951) · Culpeper (1652) · Cunningham (1985) · O’Shaughnessy (1839) · Gautier (1846) · Ludlow (1857) · Toledo Daily Blade (1875)'}

PLACES = {
 'creek': [32.40, -85.70, 'CREEK'], 'seminole': [27.00, -81.00, 'SEMINOLE'], 'timucua': [29.65, -81.65, 'TIMUCUA'], 'catawba': [34.90, -80.90, 'CATAWBA'],
 'cherokee': [35.48, -83.32, 'CHEROKEE'], 'choctaw': [32.80, -89.10, 'CHOCTAW'], 'alabama': [32.40, -86.90, 'ALABAMA'], 'koasati': [30.60, -92.80, 'KOASATI'],
 'natchez': [31.56, -91.40, 'NATCHEZ'], 'chitimacha': [29.89, -91.53, 'CHITIMACHA'], 'spiro': [35.31, -94.57, 'SPIRO'], 'obx': [35.55, -75.47, 'OUTER BANKS'],
 'hatteras': [35.22, -75.69, 'HATTERAS'], 'rome': [41.90, 12.50, 'ROME'], 'ireland': [53.40, -8.00, 'IRELAND'], 'london': [51.51, -0.13, 'ENGLAND'],
 'guarani': [-23.40, -58.40, 'GUARANÍ'], 'kichwa': [-1.00, -77.50, 'KICHWA'],
 'nyc': [40.71, -74.00, 'NEW YORK'], 'toledo': [41.65, -83.54, 'TOLEDO'], 'boston': [42.36, -71.06, 'BOSTON'], 'poughkeepsie': [41.70, -73.92, 'POUGHKEEPSIE'],
 'kentucky': [38.04, -84.50, 'KENTUCKY'], 'rio': [-22.91, -43.17, 'RIO'], 'luanda': [-8.84, 13.23, 'ANGOLA'], 'paris': [48.86, 2.35, 'PARIS'],
 'cairo': [30.04, 31.24, 'EGYPT'], 'alamut': [36.44, 50.59, 'ALAMUT'], 'scythia': [46.50, 34.00, 'SCYTHIA'], 'thrace': [42.00, 25.50, 'THRACE'],
 'pazyryk': [50.74, 88.07, 'ALTAI'], 'china': [34.27, 108.95, 'CHINA'], 'varanasi': [25.32, 82.97, 'VARANASI'], 'calcutta': [22.57, 88.36, 'CALCUTTA']}

NATIONS = [
 ('Alabama', 'holly', 'American holly bark boiled into a wash for sore eyes', 'alabama', 'h4'),
 ('Alabama', 'yaupon', 'toasted leaves brewed for cleansing', 'alabama', 'h4'),
 ('Carolina coast', 'yaupon', 'Carolina tea: two hundred years of everyday yaupon', 'obx', 'h6'),
 ('Catawba', 'yaupon', 'calls it yap, “tree”', 'catawba', 'h1'),
 ('Catawba', 'holly', 'leaf decoction for measles', 'catawba', 'h4'),
 ('Cherokee', 'yaupon', 'a strong infusion of the leaves, for cleansing', 'cherokee', 'h4'),
 ('Cherokee', 'holly', 'holly-wood spoons and tools; berries for dye', 'cherokee', 'h4'),
 ('Chitimacha', 'yaupon', 'calls it nu’ut', 'chitimacha', 'h1'),
 ('Choctaw', 'holly', 'leaf drops for sore eyes', 'choctaw', 'h4'),
 ('Creek (Muscogee)', 'yaupon', 'ássi, the black drink of the square ground and the Busk', 'creek', 'h2'),
 ('Guaraní', 'yerba mate', 'mate, a holly cousin, sipped through a metal straw', 'guarani', 'h7'),
 ('Ireland', 'holly', 'cuileann; the Ogham letter tinne', 'ireland', 'h5'),
 ('Kichwa', 'guayusa', 'guayusa, a holly cousin, brewed before dawn', 'kichwa', 'h7'),
 ('Koasati', 'holly', 'bark rubbed on itching skin', 'koasati', 'h4'),
 ('Mississippian (Cahokia)', 'yaupon', 'the black drink in Cahokia’s beakers, 1050–1250', 'cahokia', 'h3'),
 ('Natchez', 'yaupon', 'leaves brewed for cleansing', 'natchez', 'h4'),
 ('Rome', 'holly', 'Pliny: a holly at the house guards against sorceries', 'rome', 'h5'),
 ('Seminole', 'yaupon', 'Osceola’s name, As-sin Yahole: singer at the black drink', 'seminole', 'h2'),
 ('Timucua (Utina)', 'yaupon', 'cassine, served to the chief first from a shell (1564)', 'timucua', 'h2'),
 ('Native nations of North America', 'dogbane', 'dogbane (“Indian hemp”) fiber twisted into cordage, nets and bags', '', 'x2'),
 ('Scythians', 'hemp', 'hemp seed thrown on red-hot stones in a felt tent (Herodotus)', 'scythia', 'x3'),
 ('Thracians', 'hemp', 'hemp cloth so fine it passed for linen', 'thrace', 'x3'),
 ('Pazyryk (Altai)', 'hemp', 'tent frames, stone-filled cauldrons and charred hemp seed in frozen tombs', 'pazyryk', 'x3'),
 ('Kemet (Ancient Egypt)', 'hemp?', 'shemshemet in the medical papyri: cannabis or not, still unsettled', 'cairo', 'x3'),
 ('China', 'hemp', 'hemp for cloth, rope and some of the oldest paper', 'china', 'x3'),
 ('India', 'bhang', 'bhang for Shiva, at Holi and Maha Shivaratri', 'varanasi', 'x3'),
 ('Nizari Ismailis (Alamut)', 'hashish', 'called hashishi by their enemies; the drugged-assassin story is legend', 'alamut', 'x3'),
 ('Angola', 'diamba', 'diamba, liamba, riamba: the plant’s names by the 1600s', 'luanda', 'x4'),
 ('Brazil', 'diamba', 'diamba and fumo de Angola crossed with the enslaved; Rio’s 1830 pipe law', 'rio', 'x4')]

EPS = [("{id:'e0',f:'EP00_WELCOME.AVI',show:'Welcome to the Provisions',s:'',air:''}", "{id:'e0',f:'EP00_WELCOME.AVI',show:'Welcome to the Provisions',s:'',air:'2026-12-06'}")]
JUN = [('Meet the Tree', '06'), ('Suffumigation', '07'), ('Great Basin Medicine', '08'), ('Colorado Plateau', '09'), ('Daily Life', '10'), ('Astrology', '11'), ('Medical Astrology', '12')]
JUN_AIRED = {6: 'The Sun', 7: 'The Body'}
NEW_EPISODES = []
for i, (title, day) in enumerate(JUN, 1):
    EPS.append(("{id:'j%d',f:'EP0%d_UTAH_JUNIPER.AVI',show:'Utah Juniper %d/7 · %s',s:'juniper',air:''}" % (i, i, i, title),
                "{id:'j%d',f:'EP0%d_UTAH_JUNIPER.AVI',show:'Utah Juniper %d/7 · %s',s:'juniper',p:'Utah Juniper',air:'2026-12-%s'}" % (i, i, i, JUN_AIRED.get(i, title), day)))
for i, title in enumerate(['Meet the Holly', 'The Black Drink', 'Cahokia', 'Southeast Medicine', 'The Planets', 'Carolina Tea', 'The Body'], 1):
    NEW_EPISODES.append({'id': 'h%d' % i, 'f': 'EP0%d_HOLLY.AVI' % i, 'show': 'Holly %d/7 · %s' % (i, title), 's': 'holly', 'p': 'Holly', 'air': '2026-12-%02d' % (14 + i)})
for i, title in enumerate(['The Royal Road', 'Meet the Plant', 'The Old World', 'Angola to Rio', 'The Planets', 'The Hashish Eaters', 'Toledo, 1875'], 1):
    NEW_EPISODES.append({'id': 'x%d' % i, 'f': 'EP0%d_HASHISH.AVI' % i, 'show': 'Hashish %d/7 · %s' % (i, title), 's': 'hashish', 'p': 'Hashish', 'air': '2026-12-%02d' % (21 + i)})

# ---- data
R("{id:'juniper',kind:'Herb',file:'UTAH_JUNIPER.TXT',name:'Utah Juniper',ep:1,code:'UJ-001',status:'Ep 1 of 7',",
  "{id:'juniper',kind:'Herb',file:'UTAH_JUNIPER.TXT',name:'Utah Juniper',ep:1,code:'UJ-001',eps:['j1','j2','j3','j4','j5','j6','j7'],")
R("""  src:'Moerman, Native American Medicinal Plants (2009) · Train, Henrichs & Archer, USDA (1941) · Rageot et al., Nature (2023) · Cahokia Mounds State Historic Site · KJV 1 Kings 19'},
];""", """  src:'Moerman, Native American Medicinal Plants (2009) · Train, Henrichs & Archer, USDA (1941) · Rageot et al., Nature (2023) · Cahokia Mounds State Historic Site · KJV 1 Kings 19'},
 %s,
 %s];""" % (J(HOLLY), J(HASHISH)))
R("dine:[35.68,-109.05,'DINÉ'],havasu:[36.24,-112.69,'HAVASUPAI']};", "dine:[35.68,-109.05,'DINÉ'],havasu:[36.24,-112.69,'HAVASUPAI']};\nObject.assign(PLACES,%s);" % J(PLACES))
R("const VIEWS={sw:[-122,-102,31,43],world:[-130,80,0,60],all:[-170,180,-50,70]};",
  "const VIEWS={sw:[-122,-102,31,43],world:[-130,80,0,60],all:[-170,180,-50,70],se:[-98,-74,24,40],us:[-92,-68,35,45],eu:[-12,56,22,58],as:[20,120,10,58],at:[-95,35,-32,55]};")
R(""" {n:'Zuni',spec:'turquoise',use:'needlepoint and inlay jewelry',place:'zuni',ep:'tq'}];""",
  """ {n:'Zuni',spec:'turquoise',use:'needlepoint and inlay jewelry',place:'zuni',ep:'tq'},
 """ + ',\n '.join(J({'n': n, 'spec': s, 'use': u, 'place': p, 'ep': e}) for n, s, u, p, e in NATIONS) + "];")
for a, b in EPS:
    R(a, b)
R(""" {id:'tq',f:'PILOT_TURQUOISE.AVI',show:'Turquoise (pilot)',s:'turquoise',air:''}];""",
  """ """ + ',\n '.join(J(e) for e in NEW_EPISODES) + """,
 {id:'tq',f:'PILOT_TURQUOISE.AVI',show:'Turquoise (pilot)',s:'turquoise',air:''}];""")
# Culture rows open the herb they belong to: the spec field holds the herb name; map holly/hashish rows to their file
R("const NATIONS=[", "const SPEC_OF={holly:'holly',yaupon:'holly','yerba mate':'holly',guayusa:'holly',hemp:'hashish','hemp?':'hashish',bhang:'hashish',hashish:'hashish',diamba:'hashish',dogbane:'hashish'};\nconst NATIONS=[")

# ---- logic
R("return !!e.air&&e.air<=TODAY}", "return !!e.air&&Date.now()>=Date.parse(e.air+'T12:30:00-05:00')}/* each episode airs at 12:30 PM Eastern */")
R("const epLabel=id=>{const e=EPISODES.find(x=>x.id===id);return e?(e.id==='tq'?'the Turquoise pilot':'EP '+e.f.slice(2,4)):''};",
  "const epLabel=id=>{const e=EPISODES.find(x=>x.id===id);return e?(e.id==='tq'?'the Turquoise pilot':(e.p?e.p+' ':'')+'EP '+e.f.slice(2,4)):''};\n"
  "const airDay=e=>new Date(e.air+'T12:30:00-05:00').toLocaleDateString([],{month:'short',day:'numeric'});\n"
  "const herbOut=s=>!s.eps||aired(s.eps[0]);\n"
  "const herbStatus=s=>{if(!s.eps)return s.status||'';const n=s.eps.filter(aired).length;return n>=s.eps.length?'All '+n+' out':'Ep '+n+' of '+s.eps.length};")
R("""SPEC.filter(s=>s.kind==='Herb').map(s=>'<tr class="row" tabindex="0" data-s="'+s.id+'"><td>🌿 '+s.file+'</td><td>'+s.code+'</td><td>EP 1–7</td><td class="dim">'+s.status+'</td></tr>').join('')""",
  """SPEC.filter(s=>s.kind==='Herb'&&herbOut(s)).map(s=>'<tr class="row" tabindex="0" data-s="'+s.id+'"><td>🌿 '+s.file+'</td><td>'+s.code+'</td><td>EP 1–7</td><td class="dim">'+herbStatus(s)+'</td></tr>').join('')""")
R("""stat:[SPEC.filter(s=>s.kind==='Herb').length+' object(s)','Herbs']""", """stat:[SPEC.filter(s=>s.kind==='Herb'&&herbOut(s)).length+' object(s)','Herbs']""")
R("""(aired(e.id)?'Out now':'Coming soon')""", """(aired(e.id)?'Out now':(e.air?'Coming '+airDay(e):'Coming soon'))""")
R("""SPEC.forEach(x=>{if(!s||""", """SPEC.forEach(x=>{if(!herbOut(x))return;if(!s||""")
R("""rows.map(n=>aired(n.ep)?'<tr class="row" tabindex="0" data-s="'+n.spec+'" data-p="'+n.place+'">""",
  """rows.map(n=>aired(n.ep)?'<tr class="row" tabindex="0" data-s="'+(SPEC_OF[n.spec]||n.spec)+'" data-p="'+n.place+'">""")
R("""NATIONS.forEach(n=>{if(aired(n.ep)&&s&&(n.n+n.use).toLowerCase().includes(s))hits.push(['🏺 '+n.n,n.spec])});""",
  """NATIONS.forEach(n=>{if(aired(n.ep)&&s&&(n.n+n.use).toLowerCase().includes(s))hits.push(['🏺 '+n.n,SPEC_OF[n.spec]||n.spec])});""")
R("""const i=S.tabs.findIndex(t=>t.pts.includes(place)&&['Cultures','Great Basin','Plateau','Kemet','Mississippian'].includes(t.t)&&aired(t.ep));""",
  """const i=S.tabs.findIndex(t=>t.pts.includes(place)&&aired(t.ep));""")
R("const step=view==='sw'?1:10;", "const step=view==='sw'?1:(view==='se'||view==='us')?2:10;")
R("drawMap(w.querySelector('#locC'),Math.abs(p[1])<120&&p[1]<-100?'sw':'world',[b.dataset.k]);",
  "drawMap(w.querySelector('#locC'),(p[1]<-100&&p[1]>-125&&p[0]>30)?'sw':(p[1]>=-130&&p[1]<=80&&p[0]>=0&&p[0]<=60)?'world':'all',[b.dataset.k]);")
R("/* first boot: README + Utah Juniper */\nOPEN.readme();openSpec('juniper');",
  "/* first boot: README + the newest herb that has aired */\nOPEN.readme();openSpec((SPEC.filter(s=>s.kind==='Herb'&&herbOut(s)).pop()||{id:'juniper'}).id);")

out = os.path.join(SITE, 'provisions-exe-site-20261220.html')
open(out, 'w', encoding='utf-8').write(h)
print('wrote', out, len(h), 'bytes')
