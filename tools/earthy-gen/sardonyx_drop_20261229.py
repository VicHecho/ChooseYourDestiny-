# Build an Earthy Provisions · Sardonyx episode drop (page, posts, Choosebot handoff, cover). 2026-12-29
# Same engine and formula as the Holly drops (holly_drop_20261214.py). Scripts: earthy-provisions/stones/sardonyx/epN-*-script-20261217.md.
# Usage: python3 tools/earthy-gen/sardonyx_drop_20261229.py <ep 1-7>
# Needs the cutouts from sardonyx_art_20261229.py (The Met Open Access photos) and the wallpapers from sardonyx_walls_20261229.py.
import re, json, os, shutil, sys, subprocess
from PIL import Image

EP = int(sys.argv[1])
HERE = os.path.dirname(os.path.abspath(__file__))
R0 = os.path.abspath(os.path.join(HERE, '..', '..', 'earthy-provisions'))
SRC = R0 + '/pilot-turquoise-20261204/Earthy Provisions Ep1 Turquoise 20261204.html'
ART = R0 + '/stones/sardonyx/art/'
KEYS = {'au': 'augustus cameo', 'ar': 'aurora cameo', 'cp': 'capricorn cameo', 'rs': 'ring stone'}
LATIN = {'au': 'cameo of Augustus · The Met', 'ar': 'cameo of Aurora · The Met', 'cp': 'double Capricorn cameo · The Met', 'rs': 'Roman ring stone · The Met'}
missing = [k for k in KEYS if not os.path.exists(ART + 'sardonyx-%s-cutout-20261229.png' % k)]
if missing:
    sys.exit('sardonyx art missing: ' + ', '.join(missing) + ' (run sardonyx_art_20261229.py first)')

ME, WD = 'me', 'world'
PLACES = {
 'rome': [41.90, 12.50, 'ROME'], 'sardis': [38.49, 28.04, 'SARDIS'], 'samos': [37.75, 26.98, 'SAMOS'], 'sais': [30.96, 30.77, 'SAIS'],
 'alexandria': [31.20, 29.92, 'ALEXANDRIA'], 'jerusalem': [31.78, 35.22, 'JERUSALEM'], 'idar': [49.71, 7.31, 'IDAR-OBERSTEIN'],
 'khambhat': [22.31, 72.62, 'KHAMBHAT'], 'arabia': [20.00, 45.00, 'ARABIA'], 'brazil': [-29.70, -53.20, 'BRAZIL'],
 'uruguay': [-30.40, -56.50, 'URUGUAY'], 'kc': [39.10, -94.58, 'KANSAS CITY'], 'paris': [48.86, 2.35, 'PARIS'],
 'naples': [40.85, 14.27, 'NAPLES'], 'florence': [43.77, 11.26, 'FLORENCE'], 'barygaza': [21.70, 72.98, 'BARYGAZA'],
 'aberdeen': [57.15, -2.09, 'ABERDEEN'], 'rennes': [48.11, -1.68, 'RENNES'], 'cologne': [50.94, 6.96, 'COLOGNE'],
 'melbourne': [-37.81, 144.96, 'MELBOURNE'], 'carthage': [36.85, 10.33, 'CARTHAGE'], 'constantinople': [41.01, 28.98, 'CONSTANTINOPLE'],
 'amsterdam': [52.37, 4.90, 'AMSTERDAM'],
}
def pg(cmd, title, img, rows, view, pts=()):
    assert len(rows) == 5, title
    return dict(cmd=cmd, ptitle=title, img=img, rows=[list(r) for r in rows], view=view, pts=list(pts))

E = {}
E[1] = dict(script='ep1-meet-the-sardonyx-script-20261217.md', date='2026-12-29', name='MEET THE SARDONYX', fname='Meet the Sardonyx', cover='au', stop='WHITE_GROUND',
 pages=[pg('VIEW', 'Meet the sardonyx', 'au', [['Episode', '1 of 7'], ['Stone', 'sardonyx'], ['Bands', 'red · white · red'], ['Cut into', 'cameos · seals'], ['Revelation', '21:20 · the fifth']], ME, ['rome']),
        pg('LORE', 'The name', 'rs', [['Sard', 'the red stone'], ['Named for', 'Sardis'], ['Onyx', 'Greek: fingernail'], ['Pliny', 'about AD 77'], ['White like', 'flesh under a nail']], ME, ['sardis', 'rome']),
        pg('LORE', 'What it is', 'ar', [['Mineral', 'quartz'], ['Variety', 'chalcedony'], ['Red from', 'iron'], ['Straight bands', 'onyx · sardonyx'], ['Hardness', '6.5 – 7']], ME),
        pg('MAP', 'Where it comes from', 'cp', [['Pliny’s best', 'India · Arabia'], ['India today', 'Khambhat, Gujarat'], ['Rough from', 'Brazil · Uruguay'], ['Cut in', 'Idar-Oberstein'], ['Today', 'much of it dyed']], WD, ['khambhat', 'arabia', 'brazil', 'uruguay', 'idar']),
        pg('SHOP', 'The birthstone', 'au', [['Year', '1912'], ['Where', 'Kansas City'], ['August', 'sardonyx · peridot'], ['2016', 'spinel added'], ['Sign', 'mostly Leo']], WD, ['kc']),
        pg('MAP', 'This run', 'cp', [['Ep 2', 'the ring of Polycrates'], ['Ep 3', 'the Ptolemies’ bowl'], ['Ep 4', 'the breastplate'], ['Eps 5 · 6', 'planets · cameos'], ['Ep 7', 'the body']], ME, ['samos', 'alexandria', 'jerusalem', 'rome']),
        pg('MAP', 'Next: Polycrates', 'rs', [['Ep 2', 'the ring'], ['Tyrant', 'Polycrates of Samos'], ['Advice', 'Pharaoh Amasis'], ['Ring', 'thrown into the sea'], ['Airs', 'tomorrow · 12:30 PM']], ME, ['samos', 'sais'])],
 nextline='We’re just collecting the sources. Next time: Episode 2, The Ring of Polycrates.',
 text='A stone striped red and white like a sunset in layers. Emperors cut their faces into it, a high priest wore it, and Revelation sets it in the walls of heaven. Earthy Provisions, Episode 1: Meet the Sardonyx. Where the name comes from, what the stone is, where it’s mined and cut, and how it became August’s birthstone. History and lore only. Only at Choose Your Destiny dot U.S\n#earthyprovisions #sardonyx #crystals #gemstones #history',
 threads='Earthy Provisions, Episode 1: Meet the Sardonyx. The red-and-white stone of emperors, priests and the walls of heaven. Only at Choose Your Destiny dot U.S #earthyprovisions #sardonyx #crystals',
 srcline='SOURCES · PLINY 37.23 · MFA CAMEO · AMERICAN GEM SOCIETY · GIA · NATIONAL JEWELER 2016 · THE MET (ART)',
 srcfull='Pliny, Natural History 37.23 (tr. Bostock & Riley, 1857) · MFA Boston CAMEO: Sardonyx · American Gem Society, "Sardonyx" · GIA, "Gem Cutters Reveal Beauty of Chalcedony" · National Jeweler (2016), spinel added to the birthstone list · Art: The Metropolitan Museum of Art, Open Access (42.11.30, 26.60.59, 29.175.4, 48.12.3)')
E[2] = dict(script='ep2-ring-of-polycrates-script-20261217.md', date='2026-12-30', name='THE RING OF POLYCRATES', fname='The Ring of Polycrates', cover='rs', stop='RING_RETURNED',
 pages=[pg('VIEW', 'The luckiest man', 'rs', [['Episode', '2 of 7'], ['Story', 'the ring of Polycrates'], ['Told by', 'Herodotus'], ['Island', 'Samos'], ['Around', '530 BC']], ME, ['samos']),
        pg('MAP', 'Polycrates', 'au', [['Ruled', 'Samos'], ['Around', '530 BC'], ['Ally', 'Pharaoh Amasis'], ['Amasis ruled from', 'Sais, Nile Delta'], ['Advice', 'throw away what you love']], ME, ['samos', 'sais']),
        pg('LORE', 'The ring', 'rs', [['Ring', 'a seal ring'], ['Setting', 'gold'], ['Made by', 'Theodorus of Samos'], ['Thrown', 'into the sea'], ['Came back', 'inside a fish']], ME, ['samos']),
        pg('CULTURES', 'The Pharaoh’s answer', 'ar', [['Amasis', 'ends the friendship'], ['His reason', 'luck that can’t be lost'], ['Lured by', 'Oroetes'], ['Oroetes', 'Persian governor'], ['The end', 'put to death']], ME, ['sais', 'sardis', 'samos']),
        pg('LORE', 'Which stone', 'cp', [['Herodotus', 'an emerald'], ['Pliny', 'a sardonyx'], ['Pliny wrote', 'about AD 77'], ['Shown in', 'the Temple of Concord'], ['Set in', 'a horn of gold']], ME, ['rome']),
        pg('VIEW', 'The seal', 'rs', [['A seal', 'a signature in wax'], ['Sardonyx', 'leaves the wax clean'], ['Source', 'Pliny 37.23'], ['Used for', 'signet rings'], ['Hardness', '6.5 – 7']], ME, ['rome']),
        pg('MAP', 'Next: the Ptolemies’ bowl', 'au', [['Ep 3', 'the stone bowl'], ['Where', 'Egypt'], ['Made for', 'the Ptolemies'], ['Stone', 'sardonyx'], ['Airs', 'tomorrow · 12:30 PM']], ME, ['alexandria'])],
 nextline='We’re just collecting the sources. Next time: Episode 3, the stone bowl of the Ptolemies.',
 text='The luckiest man in the Greek world tried to throw his luck into the sea, and the sea sent it back. Earthy Provisions, Episode 2: The Ring of Polycrates. Herodotus tells how the ruler of Samos threw away his seal ring and found it again inside a fish. Pliny says the stone was a sardonyx, the gem that leaves a clean seal in wax. History and lore only. Only at Choose Your Destiny dot U.S\n#earthyprovisions #sardonyx #crystals #history #herodotus',
 threads='Earthy Provisions, Episode 2: The Ring of Polycrates. A ruler threw his luckiest ring into the sea, and a fish brought it back. Only at Choose Your Destiny dot U.S #earthyprovisions #sardonyx #crystals',
 srcline='SOURCES · HERODOTUS 3.39–43, 3.120–125 · PLINY 37.2, 37.23 · THE MET (ART)',
 srcfull='Herodotus, Histories 3.39–43, 3.120–125 (tr. Macaulay, 1890) · Pliny, Natural History 37.2, 37.23 (tr. Bostock & Riley, 1857) · Art: The Metropolitan Museum of Art, Open Access (42.11.30, 26.60.59, 29.175.4, 48.12.3)')
E[3] = dict(script='ep3-tazza-farnese-script-20261217.md', date='2026-12-31', name='THE BOWL OF THE PTOLEMIES', fname='The Bowl of the Ptolemies', cover='ar', stop='NILE_FLOOD',
 pages=[pg('VIEW', 'The Tazza Farnese', 'ar', [['Episode', '3 of 7'], ['Object', 'the Tazza Farnese'], ['Stone', 'one piece of sardonyx'], ['Width', 'about 8 inches'], ['Where', 'Naples']], ME, ['naples']),
        pg('MAP', 'The Ptolemies', 'au', [['Ruled', 'Egypt'], ['From', 'Alexandria'], ['Dynasty', 'Greek · after Alexander'], ['Titles', 'the Pharaohs’'], ['Paris cameo', 'king in the double crown']], ME, ['alexandria', 'paris']),
        pg('LORE', 'The bowl', 'cp', [['Layers', 'four'], ['Carved', 'light over dark'], ['Made', 'Alexandria (most say)'], ['Date', 'about 200 – 31 BC'], ['A few say', 'under Augustus']], ME, ['alexandria']),
        pg('CULTURES', 'What it shows', 'ar', [['The Nile', 'old man · horn of plenty'], ['Isis', 'on a sphinx'], ['Two nymphs', 'daughters of the Nile'], ['Flying', 'the Etesian winds'], ['Subject', 'flood · harvest · plenty']], ME, ['alexandria']),
        pg('MAP', 'The trade', 'rs', [['Pliny’s best', 'India · Arabia'], ['Route', 'the Red Sea'], ['Port', 'Barygaza'], ['Guide', 'the Periplus · 1st c.'], ['Cargo', 'onyx']], WD, ['alexandria', 'arabia', 'barygaza']),
        pg('MAP', 'Its journey', 'au', [['1450s', 'Naples'], ['Then', 'Lorenzo de’ Medici'], ['Then', 'the Farnese family'], ['Now', 'Naples museum'], ['Inventory', '27611']], ME, ['naples', 'florence', 'rome']),
        pg('MAP', 'Next: the breastplate', 'rs', [['Ep 4', 'the breastplate'], ['Worn by', 'the high priest'], ['Stones', 'twelve'], ['Also', 'the heavenly city'], ['Airs', 'tomorrow · 12:30 PM']], ME, ['jerusalem'])],
 nextline='We’re just collecting the sources. Next time: Episode 4, the breastplate and the heavenly city.',
 text='A bowl cut from one piece of sardonyx, with the gods of Egypt inside and Medusa outside. Earthy Provisions, Episode 3: The Bowl of the Ptolemies. The Tazza Farnese, the court of Alexandria, the Nile flood it shows, and the Red Sea trade that brought banded stones west. History and lore only. Only at Choose Your Destiny dot U.S\n#earthyprovisions #sardonyx #crystals #history #ancientegypt',
 threads='Earthy Provisions, Episode 3: The Bowl of the Ptolemies. One piece of sardonyx, the gods of Egypt inside and Medusa outside. Only at Choose Your Destiny dot U.S #earthyprovisions #sardonyx #crystals',
 srcline='SOURCES · MANN NAPLES 27611 · MILLINGEN 1826 · DWYER 1992 · PLANTZOS 1996 · BELOZERSKAYA 2012 · PLINY 37.23 · PERIPLUS 48–49 · THE MET (ART)',
 srcfull='Museo Archeologico Nazionale di Napoli, inv. 27611 · Millingen, Ancient Unedited Monuments (1826) · Dwyer, "The Temporal Allegory of the Tazza Farnese," AJA 96 (1992) · Plantzos, "Ptolemaic Cameos of the Second and First Centuries BC," Oxford Journal of Archaeology (1996) · Belozerskaya, Medusa’s Gaze (2012) · Pliny, Natural History 37.23 (tr. Bostock & Riley, 1857) · Periplus of the Erythraean Sea 48–49 · Art: The Metropolitan Museum of Art, Open Access (42.11.30, 26.60.59, 29.175.4, 48.12.3)')
E[4] = dict(script='ep4-breastplate-script-20261217.md', date='2027-01-01', name='THE BREASTPLATE AND THE CITY', fname='The Breastplate and the City', cover='rs', stop='FIFTH_FOUNDATION',
 pages=[pg('VIEW', 'Both ends of the Bible', 'rs', [['Episode', '4 of 7'], ['First', 'the high priest'], ['Last', 'the heavenly city'], ['Book', 'Exodus 28'], ['And', 'Revelation 21']], ME, ['jerusalem']),
        pg('LORE', 'The breastplate', 'cp', [['Worn by', 'Aaron'], ['Woven', 'gold · blue · purple · scarlet'], ['Stones', 'twelve in four rows'], ['Engraved', 'the twelve tribes'], ['Which stones', 'still argued']], ME, ['jerusalem']),
        pg('CULTURES', 'Josephus', 'au', [['Priest', 'of the Second Temple'], ['Wrote', 'Rome · about AD 93'], ['First three', 'sardonyx · topaz · emerald'], ['First name', 'Reuben (rabbinic)'], ['Shoulders', 'two more sardonyxes']], ME, ['jerusalem', 'rome']),
        pg('LORE', 'The stone that shone', 'rs', [['Shone', 'one shoulder stone'], ['When', 'God was present'], ['Seen', 'from far off'], ['Stopped', '200 years before'], ['Source', 'Antiquities 3.8.9']], ME, ['jerusalem']),
        pg('MAP', 'The city', 'ar', [['Book', 'Revelation 21'], ['City', 'the New Jerusalem'], ['Foundations', 'twelve stones'], ['The fifth', 'sardonyx'], ['Verses', '21:19–20']], ME, ['jerusalem']),
        pg('LORE', 'The monks’ reading', 'cp', [['Book', 'Aberdeen Bestiary'], ['Made', 'England · about 1200'], ['Black', 'the world'], ['White', 'an innocent heart'], ['Red', 'the martyrs']], WD, ['aberdeen']),
        pg('MAP', 'Next: the planets', 'cp', [['Ep 5', 'the planets'], ['Day', 'Saturday · Saturn’s day'], ['Question', 'Sun or Mars?'], ['Sources', 'Kozminsky · Agrippa'], ['Airs', 'tomorrow · 12:30 PM']], ME)],
 nextline='We’re just collecting the sources. Next time: Episode 5, sardonyx and the planets.',
 text='Sardonyx sits at both ends of the Bible: on the high priest’s chest and in the walls of the heavenly city. Earthy Provisions, Episode 4: The Breastplate and the City. Exodus, Josephus and the shoulder stone that shone, Revelation’s fifth foundation, and how medieval monks read its three colors. History and lore only. Only at Choose Your Destiny dot U.S\n#earthyprovisions #sardonyx #crystals #history #bible',
 threads='Earthy Provisions, Episode 4: The Breastplate and the City. Sardonyx on the high priest’s chest and in the walls of the heavenly city. Only at Choose Your Destiny dot U.S #earthyprovisions #sardonyx #crystals',
 srcline='SOURCES · EXODUS 28 · REVELATION 21 · JOSEPHUS, ANTIQUITIES 3.7.5, 3.8.9 · JEWISH ENCYCLOPEDIA 1906 · ABERDEEN BESTIARY · THE MET (ART)',
 srcfull='Exodus 28:15–21 · Revelation 21:19–20 (KJV) · Josephus, Antiquities of the Jews 3.7.5 and 3.8.9 (tr. Whiston, 1737) · Jewish Encyclopedia (1906), "Gems" · Aberdeen Bestiary, Univ. of Aberdeen MS 24, f. 98r · Art: The Metropolitan Museum of Art, Open Access (42.11.30, 26.60.59, 29.175.4, 48.12.3)')
E[5] = dict(script='ep5-the-planets-script-20261217.md', date='2027-01-02', name='THE PLANETS', fname='The Planets', cover='cp', stop='SATURNS_DAY',
 pages=[pg('VIEW', 'Which planet?', 'cp', [['Episode', '5 of 7'], ['Question', 'which planet rules it'], ['Answer one', 'the Sun'], ['Answer two', 'Mars'], ['Today', 'Saturn’s day']], ME),
        pg('LORE', 'The Sun and Leo', 'au', [['Kozminsky', '1922'], ['Breastplate', 'the fifth stone'], ['Sign', 'Leo · the fifth'], ['Leo’s ruler', 'the Sun'], ['Called', 'a royal stone']], WD, ['melbourne']),
        pg('LORE', 'Mars', 'cp', [['Book', 'Cunningham · 1988'], ['Planet', 'Mars'], ['Element', 'fire'], ['Powers', 'protection · courage'], ['Also', 'a happy marriage']], ME, ['rome']),
        pg('CULTURES', 'The medieval lapidaries', 'rs', [['Book', 'Aberdeen Bestiary'], ['About', '1200'], ['It gives', 'boldness · victory'], ['Marbod says', 'one virtue only'], ['That virtue', 'won’t stick to wax']], ME, ['rennes']),
        pg('LORE', 'Agrippa', 'ar', [['Book', 'Occult Philosophy'], ['Year', '1533'], ['Number', 'twelve'], ['Twelves', 'signs · tribes · apostles'], ['First stone', 'Sardonius']], ME, ['cologne']),
        pg('VIEW', 'Saturn’s day', 'cp', [['Day', 'Saturday'], ['Ruled by', 'Saturn'], ['Sun in', 'Capricorn'], ['Capricorn’s ruler', 'Saturn'], ['Moon in', 'Scorpio · Mars’ sign']], ME),
        pg('MAP', 'Next: the cameos of Rome', 'au', [['Ep 6', 'the cameos of Rome'], ['Biggest', 'the Great Cameo'], ['Where', 'Paris'], ['Layers', 'five'], ['Airs', 'tomorrow · 12:30 PM']], ME, ['rome', 'paris'])],
 nextline='We’re just collecting the sources. Next time: Episode 6, the cameos of Rome.',
 text='Which planet rules sardonyx? The old books split between the Sun and Mars. Earthy Provisions, Episode 5: The Planets. Kozminsky’s royal stone of Leo, Cunningham’s stone of Mars, the medieval lapidaries, Agrippa’s table of twelves, and today’s sky on Saturn’s day. History and lore only. Only at Choose Your Destiny dot U.S\n#earthyprovisions #sardonyx #crystals #astrology #history',
 threads='Earthy Provisions, Episode 5: The Planets. Which planet rules sardonyx? The old books split between the Sun and Mars. Only at Choose Your Destiny dot U.S #earthyprovisions #sardonyx #astrology',
 srcline='SOURCES · KOZMINSKY 1922 · CUNNINGHAM 1988 · ABERDEEN BESTIARY · AGRIPPA II.14 · AMERICAN GEM SOCIETY · THE MET (ART)',
 srcfull='Kozminsky, The Magic and Science of Jewels and Stones (1922) · Cunningham, Encyclopedia of Crystal, Gem & Metal Magic (1988) · Aberdeen Bestiary, MS 24, ff. 100v, 101v · Agrippa, Three Books of Occult Philosophy II.14 (tr. J.F., 1651; ed. Peterson) · American Gem Society, "The Folklore of Sardonyx" · Art: The Metropolitan Museum of Art, Open Access (42.11.30, 26.60.59, 29.175.4, 48.12.3)')
E[6] = dict(script='ep6-cameos-of-rome-script-20261217.md', date='2027-01-03', name='THE CAMEOS OF ROME', fname='The Cameos of Rome', cover='au', stop='GREAT_CAMEO',
 pages=[pg('VIEW', 'Two ways to cut it', 'au', [['Episode', '6 of 7'], ['Intaglio', 'cut down · a seal'], ['Cameo', 'cut away · raised'], ['Stone', 'sardonyx'], ['City', 'Rome']], ME, ['rome']),
        pg('CULTURES', 'The first Roman', 'rs', [['First to wear it', 'Scipio Africanus'], ['Source', 'Demostratus, in Pliny'], ['Beat', 'Hannibal · 202 BC'], ['Later', 'Emperor Claudius'], ['Claudius wore', 'emerald · sardonyx']], ME, ['rome', 'carthage']),
        pg('LORE', 'How a cameo works', 'cp', [['White band', 'the face'], ['Dark band', 'the shadow'], ['Red skin', 'crown · cloak'], ['One slip', 'stone ruined'], ['Tools', 'drills · abrasive']], ME, ['rome']),
        pg('VIEW', 'The Great Cameo', 'au', [['Where', 'Paris'], ['Layers', 'five'], ['Size', 'about 12 × 10 in'], ['Date', 'about AD 23 (or 50s)'], ['Figures', '24 in three tiers']], ME, ['paris']),
        pg('MAP', 'Its journey', 'ar', [['From', 'Constantinople'], ['1247', 'King Louis IX'], ['Shown as', 'the triumph of Joseph'], ['Stolen', 'once'], ['Found', 'Amsterdam · no frame']], ME, ['constantinople', 'paris', 'amsterdam']),
        pg('VIEW', 'Rome’s many faces', 'rs', [['Cabinet', 'Paris'], ['Claudius', 'cameo'], ['Messalina', 'with her children'], ['Trajan', 'about AD 100'], ['A gallery', 'of emperors']], ME, ['paris']),
        pg('MAP', 'Next: the body', 'cp', [['Ep 7', 'sardonyx and the body'], ['File', 'the last one'], ['Run', 'seven episodes'], ['Shop', 'sardonyx · $24.99'], ['Airs', 'next time']], ME)],
 nextline='We’re just collecting the sources. Next time: Episode 7, sardonyx and the body.',
 text='Rome cut its emperors’ faces into sardonyx. Earthy Provisions, Episode 6: The Cameos of Rome. Pliny on the first Roman to wear it, how a carver reads the layers, and the Great Cameo of France, the largest cameo to survive from the ancient world, once shown in Paris as a Bible scene. History and lore only. Only at Choose Your Destiny dot U.S\n#earthyprovisions #sardonyx #crystals #history #ancientrome',
 threads='Earthy Provisions, Episode 6: The Cameos of Rome. Emperors’ faces cut into sardonyx, and the largest cameo to survive from the ancient world. Only at Choose Your Destiny dot U.S #earthyprovisions #sardonyx #crystals',
 srcline='SOURCES · PLINY 37.23 · BnF CABINET DES MÉDAILLES, CAMÉE 264 · GIARD 1998 · GIULIANI & SCHMIDT 2010 · THE MET (ART)',
 srcfull='Pliny, Natural History 37.23 (tr. Bostock & Riley, 1857) · Bibliothèque nationale de France, Cabinet des Médailles, Camée 264 · Giard, Le Grand Camée de France (1998) · Giuliani & Schmidt, Ein Geschenk für den Kaiser (2010) · Art: The Metropolitan Museum of Art, Open Access (42.11.30, 26.60.59, 29.175.4, 48.12.3)')
C = E[EP]
DATE = C['date']; SD = DATE.replace('-', '')
OUTNAME = '%s-ep%d-sardonyx' % (DATE, EP)
OUT = os.environ.get('SARD_OUT') or (R0 + '/drops/' + OUTNAME)   # SARD_OUT: build a preview somewhere else
os.makedirs(OUT, exist_ok=True)
for f in ['cyd-qr-20261204.png', 'vic-doodle-20261204.png', 'cyd-wordmark-glow-20261201.png']:
    shutil.copy(R0 + '/pilot-turquoise-20261204/' + f, OUT)
IMGS = {}
for k in KEYS:
    im = Image.open(ART + 'sardonyx-%s-cutout-20261229.png' % k); im.thumbnail((1400, 1400))
    IMGS[k] = 'sardonyx-%s-20261229.webp' % k; im.save(OUT + '/' + IMGS[k], quality=88, method=6)

# ---- script -> sections -> chunks
md = open(R0 + '/stones/sardonyx/' + C['script'], encoding='utf-8').read()
secs = re.findall(r'\[([A-ZÉ :\'’]+), [0-9:]+\]\n(.+?)\n', md)
N = len(secs)
assert N >= 7 and len(C['pages']) == N, (N, len(C['pages']))
SPLIT = lambda p: [x for x in re.split(r'(?<=[.!?:])\s+(?=[A-Z])', p) if x]
TITLE = secs[0][1]
mids = secs[1:N - 1]
MYTH = ' '.join(t for _, t in mids)
# chunks = the render tool's own sentence split of the whole narration, so page turns line up with the voice;
# each sentence shows the page of the section it starts in
starts, pos = [], 0
for _, text in mids:
    starts.append(pos); pos += len(text) + 1
CH, ptr = [], 0
for x in SPLIT(MYTH):
    i = MYTH.index(x, ptr); ptr = i + len(x)
    CH.append([max(k for k, st in enumerate(starts) if st <= i) + 1, x])
TAG = "Sardonyx. One of the Earth's provisions."
CLOSE = secs[N - 1][1].replace(TAG, '').strip() or 'That’s all seven files on sardonyx.'
t = 12.0
for c in CH:
    c.append(round(t, 2)); t += len(c[1]) / 14.5 + 0.6
MYTH_END = round(t + 0.6, 2)
TL = [[0, 12, 'title'], [12, MYTH_END, 'myth'], [MYTH_END, MYTH_END + 3, 'bump'], [MYTH_END + 3, MYTH_END + 6, 'promo1'], [MYTH_END + 6, MYTH_END + 9, 'promo2'], [MYTH_END + 9, MYTH_END + 12, 'promo3'], [MYTH_END + 12, MYTH_END + 22, 'end']]
TOTAL = TL[-1][1]
esc = lambda s: s.replace('&', '&amp;').replace('"', '&quot;').replace("'", '’')

EPV = dict(palette=['#2a1512', '#7a3527', '#d8a184'], matrix=['#3d2f22', '#5a4632'], show='EARTHY PROVISIONS', ep=EP, name=C['name'], file='SARDONYX.TXT', kind='STONES',
           titleLine='C:\\PROVISIONS> open sardonyx.txt',
           fields=[['SPECIMEN', 'SX-001'], ['MINERAL', 'quartz'], ['VARIETY', 'chalcedony'], ['BANDS', 'sard · onyx'], ['HARDNESS', '6.5 – 7'], ['BIRTHSTONE', 'August']],
           vstat=['sardonyx.txt', 'The Met · Open Access photos', 'zoom 100%'],
           cmds=['VIEW', 'MAP', 'CULTURES', 'LORE', 'SHOP', 'SOURCES'],
           imgs=IMGS, pages=C['pages'], chunks=CH, places=PLACES,
           views={'me': [-10, 50, 18, 54], 'world': [-130, 150, -40, 62]},
           src=C['srcline'], bump=['SARDONYX.', 'ONE OF THE EARTH’S PROVISIONS.'],
           # Shared promo lineup after every show (Vic, Dec 29, 2026): Sardonyx in the shop · The Metaphysical Dayplanner · the Zodiac page
           promos=[{'t': 'SARDONYX.STN · chooseyourdestiny.us', 'kind': 'spin', 'sheet': 'sardonyx-spin-sheet-20261229.webp', 'h': 'Sardonyx', 'price': '$24.99', 'sub': 'Tumbled sardonyx stones · in the shop now', 'url': 'chooseyourdestiny.us/products/sardonyx'},
                   {'t': 'DAYPLANNER.EXE · chooseyourdestiny.us', 'kind': 'card', 'img': 'promo-dayplanner-orb-20261229.jpg', 'h': 'The Metaphysical Dayplanner', 'price': '$3.33/mo', 'btn': 'JOIN', 'sub': 'Today’s codes, the loop, the oracle orb and your check-ins', 'url': 'chooseyourdestiny.us/pages/dayplanner'},
                   {'t': 'ZODIAC.EXE · chooseyourdestiny.us', 'kind': 'card', 'img': 'promo-zodiac-capricorn-wall-20261229.png', 'h': 'The Zodiac', 'price': 'FREE', 'btn': 'OPEN', 'sub': 'Every sign, interactive: myth, stars, planets and decans', 'url': 'chooseyourdestiny.us/pages/zodiac'}],
           shop0={'title': '“Choose Your Destiny” Engraved Crystal Rings', 'price': '$12.99', 'rows': [['Item', 'engraved crystal ring'], ['Stones', 'lapis lazuli & more'], ['Also', 'Shiva’s Eye · $12.99'], ['Where', 'chooseyourdestiny.us']], 'note': 'Carry your stone with you. Each ring is engraved with Choose Your Destiny.'},
           endMsg='Your mind ran into something old and needs to restart.',
           endSub=C['nextline'],
           endInfo='<p>Open the files yourself at <em>chooseyourdestiny.us</em></p><p>If you call a support person, give them this info:</p><p><b>Sources:</b> %s</p><p><b>Stop code:</b> %s</p>' % (esc(C['srcfull']), C['stop']),
           TL=TL, total=TOTAL)

h = open(SRC, encoding='utf-8').read()
def R(a, b):
    global h
    assert a in h, a[:70]
    h = h.replace(a, b, 1)

R('<title>Earthy Provisions · Ep 1 · Turquoise 20261204</title>', '<title>Earthy Provisions · Sardonyx Ep %d · %s %s</title>' % (EP, C['fname'], SD))
R('<span><u>N</u>ations</span>', '<span><u>C</u>ultures</span>')
R('<div class="frame"><canvas id="stone" width="160" height="100"></canvas></div>', '<div class="frame" style="position:relative"><canvas id="stone" width="160" height="100"></canvas><img id="cut" alt="" style="position:absolute;left:50%;top:20px;transform:translateX(-50%);width:944px;height:590px;object-fit:contain;background:#f0c98a"></div>')
a = h.index('window.EPV={'); b = h.index('</script>', a)
h = h[:a] + 'window.EPV=' + json.dumps(EPV, ensure_ascii=False) + ';\nwindow.LINES={b1:%s,b2:%s};\n' % (round(MYTH_END + 0.3, 2), round(MYTH_END + 2.3, 2)) + h[b:]
R("let TL=[[0,7,'title'],[7,50,'myth'],[50,53,'bump'],[53,58,'promo1'],[58,66,'end']];", "let TL=V.TL;")
R("function drawStone(t,reveal){", "function drawStone(t,reveal){const ci=$('cut');ci.style.clipPath='inset(0 0 '+Math.max(0,100-reveal/(SH-1)*100)+'% 0)';return;")
R("props(V.pages[0]);setCmd('VIEW');", "$('cut').src=V.imgs[V.pages[0].img];props(V.pages[0]);setCmd('VIEW');")
R("const pi=scene==='myth'?Math.min(V.pageOf[Math.min(si,V.pageOf.length-1)],V.pages.length-1):V.pages.length-1,P=V.pages[pi];",
  "let ci=0;V.chunks.forEach((c,i)=>{if(t>=c[2]-0.2)ci=i});const C=V.chunks[ci],pi=scene==='myth'?C[0]:V.pages.length-1,P=V.pages[pi];if($('cut').getAttribute('src')!==V.imgs[P.img])$('cut').src=V.imgs[P.img];")
R("const ps=ms[V.pageOf.indexOf(pi)]||seg[0]+0.4;$('line').textContent=typed(P.text,ps,t)", "$('line').textContent=typed(C[1],C[2],t)")
R("$('tb1').textContent=V.file.replace('.BMP','.EXE');", "$('tb1').textContent=V.file;")
R("drawLoc(P.view,P.pts.length?P.pts:['cer'],t,P.pts[P.pts.length-1]||null)", "drawLoc(P.view,P.pts,t,P.pts[P.pts.length-1]||null)")
R("drawLoc('sw',['cer','tsoo','zuni'],t,null)", "drawLoc('me',[],t,null)")
R("(view==='world'?'WORLD VIEW · lat/long grid 15°':'SOUTHWEST · lat/long grid 1°')", "(view==='world'?'WORLD VIEW · lat/long grid 15°':'THE MEDITERRANEAN · lat/long grid 5°')")
R("setT((performance.now()-t0)/1000%66)", "setT((performance.now()-t0)/1000%V.total)")
R("const step=view==='world'?15:1;", "const step=view==='world'?15:5;")
R("s.slice(0,Math.floor((t-t0)*40))", "s.slice(0,Math.floor((t-t0)*26))")
R("$('spk').textContent='PROVISIONS · '+P.ptitle.toUpperCase();", "$('spk').textContent='SARDONYX · '+P.ptitle.toUpperCase();")
R("$('big').innerHTML='EP '+V.ep+' · '+V.name;", "$('big').innerHTML='EP '+V.ep+' · '+V.name;$('big').style.fontSize=Math.min(84,Math.floor(990/(('EP '+V.ep+' · '+V.name).length*0.64)))+'px';")
R("$('hdrT').textContent=", "Object.values(V.imgs).forEach(s=>{const im=new Image();im.src=s});(V.promos||[]).forEach(q=>{[q.sheet,q.img].forEach(s=>{if(typeof s==='string'){const im=new Image();im.src=s}})});$('hdrT').textContent=")
R("""let ci=0;V.chunks.forEach((c,i)=>{if(t>=c[2]-0.2)ci=i});""", """const CT=(L.ms&&L.ms.length===V.chunks.length)?L.ms:V.chunks.map(c=>c[2]);let ci=0;CT.forEach((x,i)=>{if(t>=x-0.2)ci=i});""")
R("""$('line').textContent=typed(C[1],C[2],t)""", """$('line').textContent=typed(C[1],CT[ci],t)""")
R("""<div class="t"><i class="ic"></i>SHOP.EXE · chooseyourdestiny.us<span class="bx">""", """<div class="t"><i class="ic"></i><span id="shopT">SHOP.EXE</span><span class="bx">""")
R("""if(/^promo/.test(scene)){""", """if(/^promo/.test(scene)){const k=+scene.slice(5)-1,Q=V.promos[k];$('oShop').classList.add('on');setCmd('SHOP');$('shopT').textContent=Q.t;
  if($('shopBody').dataset.k!==String(k)){$('shopBody').dataset.k=k;
   if(Q.kind==='card'){$('shopBody').innerHTML='<div style="height:640px;position:relative;background:#001c1c;overflow:hidden;display:grid;place-items:center"><img id="cardI" src="'+Q.img+'" style="max-width:860px;max-height:580px;border:6px solid #fff;box-shadow:10px 10px 0 rgba(0,0,0,.45)"></div><div class="sb" style="align-items:center;padding:18px 24px"><div class="info"><h2>'+Q.h+'</h2><div class="price">'+Q.price+'</div></div><div class="cart">'+Q.btn+'</div></div><div class="shopNote sunk">'+Q.sub+'<br><b>'+Q.url+'</b></div>'}
   else if(Q.kind==='spin'){$('shopBody').innerHTML='<div style="height:640px;position:relative;background:radial-gradient(circle at 50% 46%,#0b4a4a,#001c1c 68%);overflow:hidden"><div id="spinS" style="position:absolute;left:50%;top:50%;width:580px;height:580px;margin:-290px 0 0 -290px;background:url('+Q.sheet+') 0 0/4640px 3480px no-repeat"></div><div style="position:absolute;left:24px;top:18px;font:bold 26px Tahoma,sans-serif;color:#7fffff">360° VIEW</div></div><div class="sb" style="align-items:center;padding:18px 24px"><div class="info"><h2>'+Q.h+'</h2><div class="price">'+Q.price+'</div></div><div class="cart">ADD TO CART</div></div><div class="shopNote sunk">'+Q.sub+'<br><b>'+Q.url+'</b></div>'}
   else{const m='<div style="height:760px;position:relative;background:#001c1c;overflow:hidden">'+Q.img.map((s,i)=>'<img class="pw" src="'+s+'" style="position:absolute;'+(i<2?'width:600px;left:'+(30+i*200)+'px;top:'+(60+i*260)+'px':'height:600px;right:40px;top:90px')+';border:6px solid #fff;box-shadow:10px 10px 0 rgba(0,0,0,.45)">').join('')+'</div>';
   $('shopBody').innerHTML=m+'<div class="shopNote sunk" style="margin-top:16px"><b style="font-size:40px;color:#000080">'+Q.h+'</b><br>'+Q.sub+'</div>'}}
  if(Q.kind==='card'){const e=$('cardI'),d=Math.min(1,sp/0.15);e.style.transform='scale('+(0.85+0.15*d)+')';e.style.opacity=d;
   $('spk').textContent='AT CHOOSE YOUR DESTINY';$('line').textContent=Q.h+' · '+Q.price+' · chooseyourdestiny.us';return}
  if(Q.kind==='spin'){const f=Math.floor(t*16)%48,e=$('spinS'),d=Math.min(1,sp/0.15);e.style.backgroundPosition=(-(f%8)*580)+'px '+(-Math.floor(f/8)*580)+'px';e.style.transform='scale('+(0.6+0.4*d)+')';e.style.opacity=d;
   $('spk').textContent='IN THE SHOP AT CHOOSE YOUR DESTINY';$('line').textContent=Q.h+' · '+Q.price+' · chooseyourdestiny.us';return}
  document.querySelectorAll('.pw').forEach((e,i)=>{const d=Math.max(0,Math.min(1,(sp-i*0.18)/0.3));e.style.transform='translateX('+((1-d)*900)+'px)';e.style.opacity=d});
  $('spk').textContent='FREE AT CHOOSE YOUR DESTINY';$('line').textContent=Q.h+' · chooseyourdestiny.us';return}
 if(false){""")
R("""$('shopBody').innerHTML='<div class="sb">""", """if(V.shop)$('shopBody').innerHTML='<div class="sb">""")
PAGE = 'Earthy Provisions Sardonyx Ep%d %s %s.html' % (EP, C['fname'], SD)
open(OUT + '/' + PAGE, 'w', encoding='utf-8').write(h)

# wallpapers (promo) + theme
W = R0 + '/wallpapers/'
for src, dst, size in [('sardonyx-specimen-desktop-20261229.png', 'wp-sardonyx-spec-20261229.jpg', (900, 506)),
                       ('earthy-provisions-desktop-desktop-20261206.png', 'wp-sardonyx-desk-20261229.jpg', (900, 506)),
                       ('sardonyx-specimen-phone-20261229.png', 'wp-sardonyx-phone-20261229.jpg', (338, 600))]:
    Image.open(W + src).convert('RGB').resize(size).save(OUT + '/' + dst, quality=88)
shutil.copy(R0 + '/drops/2026-12-12-ep7/earthy-provisions-theme-loop-20261206.m4a', OUT)
shutil.copy(R0 + '/stones/sardonyx/spin/sardonyx-spin-sheet-20261229.webp', OUT)   # spinning stone for the shop promo
for f in ['promo-dayplanner-orb-20261229.jpg', 'promo-zodiac-capricorn-wall-20261229.png']:
    shutil.copy(R0 + '/../promos/cards/' + f, OUT)

# cover (standing rule: every post gets a cover)
cover = OUT + '/earthy-provisions-sardonyx-ep%d-cover-%s.jpg' % (EP, SD)
subprocess.run(['python3', os.path.join(HERE, 'cover_template_20261206.py'), ART + 'sardonyx-%s-cutout-20261229.png' % C['cover'],
                'SARDONYX.STN', 'EP %d' % EP, C['fname'], LATIN[C['cover']], cover], check=True)

ytitle = 'Earthy Provisions · Sardonyx Ep %d: %s' % (EP, C['fname'])
assert len(ytitle) <= 100
posts = f"""# Earthy Provisions · Sardonyx · Episode {EP} posts
Sardonyx {EP}/7 · {C['fname']} · {DATE} · airs 12:30 PM ET
Cover: earthy-provisions-sardonyx-ep{EP}-cover-{SD}.jpg (videoThumbnailUrl on every video post)

## Text posts

**{EP} · Sardonyx: {C['fname']}**
{C['text']}

**Threads:** {C['threads']}

**YouTube/TikTok title:** {ytitle}

First comment: Sources: {C['srcfull']}

---

## Voice script

One continuous narration in the regular Hack The Matrix voice. Keep a full breath (about 1 second) between paragraphs: the render tool cuts scenes on those pauses.

**{EP} · Sardonyx: {C['fname']}**

{TITLE}

{MYTH}

{TAG}

Sardonyx stones are in the shop now. Plan your days with The Metaphysical Dayplanner. Explore every sign in our new interactive Zodiac experience.

{CLOSE}
"""
for line in [C['text']]:
    assert len(line) <= 500, len(line)
open(OUT + '/earthy-provisions-sardonyx-ep%d-posts-%s.md' % (EP, SD), 'w', encoding='utf-8').write(posts)
open(OUT + '/CHOOSEBOT-sardonyx-ep%d-%s.md' % (EP, SD), 'w', encoding='utf-8').write(f"""# For Choosebot: Earthy Provisions · Sardonyx Ep {EP} · {C['fname']} ({DATE}) · render by 11 AM ET on air day (airs 12:30 PM)
Same as the Utah juniper episodes: voice the "## Voice script" (regular Hack The Matrix voice, 5 paragraphs, ~1 s breaths),
render with tools/zodiac_render_mp4.py "earthy-provisions/drops/{OUTNAME}" <voice.wav> <out.mp4>,
push to renders at earthy-provisions/{OUTNAME}/final/ as earthy-provisions-sardonyx-ep{EP}-final-{SD}.mp4 + earthy-provisions-sardonyx-ep{EP}-voice-{SD}.wav.
Music: only our own Earthy Provisions theme (in this folder). Do not post it to the socials. Claude schedules it.
""")
open(OUT + '/READY', 'w').write('')
print('drop ok', OUTNAME, 'chunks', len(CH), 'myth end', MYTH_END, 'total', TOTAL, 'post chars', len(C['text']))
