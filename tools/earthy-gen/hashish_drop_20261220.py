# Build an Earthy Provisions · hashish episode drop (page, posts, Choosebot handoff, cover). 2026-12-20
# Same engine and formula as the Holly drops (holly_drop_20261214.py); the scripts come from the run's review file
# (earthy-provisions/plants/hashish/hashish-week-scripts-for-review-20261220.md), one "## Ep N" block per episode.
# Usage: python3 tools/earthy-gen/hashish_drop_20261220.py <ep 1-7>
# Needs the cutouts from hashish_art_20261220.py and the wallpapers from hashish_walls_20261220.py.
import re, json, os, shutil, sys, subprocess
from PIL import Image

EP = int(sys.argv[1])
HERE = os.path.dirname(os.path.abspath(__file__))
R0 = os.path.abspath(os.path.join(HERE, '..', '..', 'earthy-provisions'))
SRC = R0 + '/pilot-turquoise-20261204/Earthy Provisions Ep1 Turquoise 20261204.html'
ART = R0 + '/plants/hashish/art/'
SCRIPTS = R0 + '/plants/hashish/hashish-week-scripts-for-review-20261220.md'
KEYS = {'th': 'thome plant', 'tf': 'thome sheet', 'sd': 'thome fruit', 'ko': 'kohler plant'}
LATIN = 'Cannabis sativa'
missing = [k for k in KEYS if not os.path.exists(ART + 'hashish-%s-cutout-20261220.png' % k)]
if missing:
    sys.exit('hashish art missing: ' + ', '.join(missing) + ' (run hashish_art_20261220.py first)')

US, AT, EU, AS, WD = 'us', 'at', 'eu', 'as', 'world'
PLACES = {
 'nyc': [40.71, -74.00, 'NEW YORK'], 'poughkeepsie': [41.70, -73.92, 'POUGHKEEPSIE'], 'boston': [42.36, -71.06, 'BOSTON'],
 'toledo': [41.65, -83.54, 'TOLEDO'], 'kentucky': [38.04, -84.50, 'KENTUCKY'],
 'rio': [-22.91, -43.17, 'RIO'], 'luanda': [-8.84, 13.23, 'ANGOLA'], 'madagascar': [-18.88, 47.51, 'MADAGASCAR'],
 'paris': [48.86, 2.35, 'PARIS'], 'london': [51.51, -0.13, 'ENGLAND'], 'cairo': [30.04, 31.24, 'EGYPT'],
 'alamut': [36.44, 50.59, 'ALAMUT'], 'scythia': [46.50, 34.00, 'SCYTHIA'], 'pazyryk': [50.74, 88.07, 'ALTAI'],
 'china': [34.27, 108.95, 'CHINA'], 'varanasi': [25.32, 82.97, 'VARANASI'], 'calcutta': [22.57, 88.36, 'CALCUTTA'],
}
def pg(cmd, title, img, rows, view, pts=()):
    assert len(rows) == 5, title
    return dict(cmd=cmd, ptitle=title, img=img, rows=[list(r) for r in rows], view=view, pts=list(pts))

E = {}
E[1] = dict(date='2026-12-22', name='THE ROYAL ROAD', fname='The Royal Road', cover='th', stop='ROYAL_ROAD',
 pages=[pg('VIEW', 'The royal road', 'th', [['Episode', '1 of 7'], ['Plant', 'hemp · hashish'], ['Man', 'P. B. Randolph'], ['Date', 'March 29, 1858'], ['Said', 'he left his body']], US, ['nyc']),
        pg('LORE', 'Five Points', 'ko', [['Born', '1825, New York'], ['Streets', 'Five Points'], ['At sea', 'in his teens'], ['Then', 'barber · medium'], ['Later', 'doctor · novelist']], US, ['nyc']),
        pg('CULTURES', 'The names', 'th', [['Mother’s people', 'Native American?'], ['Or', 'Malagasy?'], ['African blood', 'denied · claimed'], ['The labels', 'kept moving'], ['The color line', 'didn’t']], WD, ['nyc', 'madagascar']),
        pg('LORE', 'The royal road', 'tf', [['He called it', '“the royal road”'], ['To', 'the inner senses'], ['China', 'rope · cloth'], ['India', 'bhang for Shiva'], ['Brazil', 'fumo de Angola']], WD, ['china', 'varanasi', 'rio', 'paris']),
        pg('MAP', 'This week', 'ko', [['Ep 2', 'meet the plant'], ['Ep 3', 'the old world'], ['Ep 4', 'Angola to Rio'], ['Ep 5', 'the planets'], ['Ep 6 · 7', 'Paris · Toledo']], AT, ['paris', 'luanda', 'rio', 'toledo']),
        pg('MAP', 'Next: Meet the plant', 'sd', [['Ep 2', 'meet the plant'], ['Resin', 'on female flowers'], ['Names', 'bhang · ganja · kif'], ['“Indian hemp”', 'two plants'], ['Airs', 'Wednesday']], WD, ['varanasi', 'luanda'])],
 nextline='We’re just collecting the sources. Next time: Episode 2, Meet the Plant.',
 text='March 29, 1858: a free man of color says he left his body, and he gives the credit to a plant. Earthy Provisions, Episode 1: The Royal Road. Paschal Beverly Randolph of Five Points, sailor, barber, trance medium, novelist and founder of what’s called America’s first Rosicrucian order, and the hashish he called the royal road to the spirit world. History and lore only. Only at Choose Your Destiny dot U.S\n#earthyprovisions #pbrandolph #hemp #occulthistory #history #folklore',
 threads='Earthy Provisions, Episode 1: The Royal Road. Paschal Beverly Randolph and the plant he credited with opening the spirit world. Only at Choose Your Destiny dot U.S #earthyprovisions #pbrandolph #history',
 srcline='SOURCES · DEVENEY 1996 · HANEGRAAFF 2016 · BANNER OF LIGHT 1860 · GAUTIER 1846 · THOMÉ 1885 · KÖHLER 1887 (ART)',
 srcfull='Deveney, Paschal Beverly Randolph (SUNY, 1996) · Hanegraaff, "The First Psychonaut?" IJSNR 7.2 (2016) · Banner of Light (1860) · Gautier, "Le Club des Hachichins," Revue des Deux Mondes (1846) · Art after O. W. Thomé, Flora von Deutschland (1885) and F. E. Köhler, Medizinal-Pflanzen (1887)')
E[2] = dict(date='2026-12-23', name='MEET THE PLANT', fname='Meet the Plant', cover='th', stop='TWO_INDIAN_HEMPS',
 pages=[pg('VIEW', 'Meet the plant', 'th', [['Episode', '2 of 7'], ['Gave', 'rope · sail · paper'], ['Also', 'medicine'], ['Latin', 'Cannabis sativa'], ['Family', 'Cannabaceae']], WD),
        pg('LORE', 'The plant', 'tf', [['Hemp', 'the same species'], ['Bred for', 'fiber or resin'], ['Resin', 'on female flowers'], ['Pressed into', 'dark cakes'], ['That is', 'hashish']], WD),
        pg('CULTURES', 'Its names', 'ko', [['Arabic', 'ḥashīsh, “grass”'], ['India', 'bhang · ganja · charas'], ['Angola', 'diamba'], ['Brazil', 'maconha'], ['U.S. label', '“Indian hemp”']], WD, ['cairo', 'varanasi', 'luanda', 'rio', 'nyc']),
        pg('CULTURES', 'Two Indian hemps', 'sd', [['Pharmacy', 'cannabis from India'], ['Also called it', 'dogbane'], ['Latin', 'Apocynum cannabinum'], ['Native fiber', 'cordage · nets · bags'], ['Good to know', 'dogbane is poisonous']], WD, ['calcutta', 'nyc']),
        pg('LORE', 'The labels', 'th', [['One name', 'two plants'], ['Two “Indians”', 'India’s · America’s'], ['The labels', 'kept moving'], ['On the plant', 'and on the man'], ['He called it', '“the royal road”']], WD),
        pg('MAP', 'Next: The old world', 'ko', [['Ep 3', 'the old world'], ['Steppe', 'a felt tent'], ['Egypt', 'a word in doubt'], ['Persia', 'the Assassins'], ['Airs', 'Thursday']], AS, ['scythia', 'cairo', 'alamut'])],
 nextline='We’re just collecting the sources. Next time: Episode 3, The Old World.',
 text='One plant gave the world rope, sailcloth, paper and medicine. Earthy Provisions, Episode 2: Meet the Plant. Why hemp and hashish are one species, the names it collected from Arabic to Angola to Brazil, and why “Indian hemp” on an old pharmacy shelf and “Indian hemp” in North America are two different plants. Dogbane is poisonous to people and animals. History and lore only. Only at Choose Your Destiny dot U.S\n#earthyprovisions #hemp #ethnobotany #dogbane #history #folklore',
 threads='Earthy Provisions, Episode 2: Meet the Plant. One species, a long list of names, and two plants both called “Indian hemp.” Only at Choose Your Destiny dot U.S #earthyprovisions #hemp #history',
 srcline='SOURCES · O’SHAUGHNESSY 1839 · USDA NRCS · DUVALL 2016 · MOERMAN 2009 · THOMÉ 1885 · KÖHLER 1887 (ART)',
 srcfull='O’Shaughnessy, On the Preparations of the Indian Hemp, or Gunjah (Calcutta, 1839) · USDA NRCS Plant Guide: Indian Hemp (Apocynum cannabinum) · Duvall, "Drugs, Labor, and Knowledge in Western Central Africa," AHA 2016 · Moerman, Native American Medicinal Plants (2009) · Art after O. W. Thomé (1885) and F. E. Köhler (1887)')
E[3] = dict(date='2026-12-24', name='THE OLD WORLD', fname='The Old World', cover='sd', stop='FELT_TENT',
 pages=[pg('VIEW', 'The old world', 'th', [['Episode', '3 of 7'], ['Writer', 'Herodotus'], ['When', 'about 440 BC'], ['People', 'the Scythians'], ['Rite', 'after a burial']], AS, ['scythia']),
        pg('LORE', 'The tent', 'sd', [['Frame', 'three poles'], ['Cover', 'wool felt'], ['Inside', 'red-hot stones'], ['Thrown on', 'hemp seed'], ['Thracians', 'hemp cloth like linen']], AS, ['scythia']),
        pg('LORE', 'The ground agrees', 'sd', [['Where', 'the Altai, Siberia'], ['Dug', '1940s · Pazyryk'], ['Found', 'small tent frames'], ['Also', 'cauldrons of stones'], ['And', 'charred hemp seed']], AS, ['pazyryk']),
        pg('LORE', 'Egypt', 'ko', [['Word', 'shemshemet'], ['In', 'the medical papyri'], ['Some read', 'cannabis'], ['Many Egyptologists', 'don’t'], ['Settled', 'no']], EU, ['cairo']),
        pg('CULTURES', 'East', 'th', [['China', 'cloth · rope'], ['Also', 'early paper'], ['India', 'bhang'], ['Belongs to', 'Shiva'], ['Drunk at', 'Holi · Shivaratri']], AS, ['china', 'varanasi']),
        pg('LORE', 'Legend: the Assassins', 'ko', [['The story', 'drugged killers'], ['The word', 'from hashishi'], ['Used as', 'an insult'], ['Marco Polo', 'never names hashish'], ['Their own books', 'never mention it']], AS, ['alamut']),
        pg('MAP', 'Next: Angola to Rio', 'ko', [['Ep 4', 'Angola to Rio'], ['1830', 'a law about a pipe'], ['Rio', 'three days in jail'], ['Kentucky', 'hemp bagging'], ['Airs', 'Friday']], AT, ['luanda', 'rio', 'kentucky'])],
 nextline='We’re just collecting the sources. Next time: Episode 4, Angola to Rio.',
 text='Around 440 BC, a Greek traveler wrote down how the Scythians threw hemp seed on red-hot stones. Earthy Provisions, Episode 3: The Old World. The felt tent Herodotus described, the frozen Altai tombs that backed him up, a word in the Egyptian papyri nobody can settle, hemp in China and Shiva’s bhang in India, and what the record really shows about the legend of the Assassins. Only at Choose Your Destiny dot U.S\n#earthyprovisions #hemp #herodotus #scythians #history #folklore',
 threads='Earthy Provisions, Episode 3: The Old World. Herodotus, the Scythian tent, the Altai tombs and the legend of the Assassins. Only at Choose Your Destiny dot U.S #earthyprovisions #herodotus #history',
 srcline='SOURCES · HERODOTUS 4.73–75 (GODLEY 1920) · RUDENKO 1953/1970 · MANNICHE 1989 · DAFTARY 1994 · MARCO POLO · THOMÉ 1885 (ART)',
 srcfull='Herodotus, Histories 4.73–75 (tr. Godley, 1920) · Rudenko, Frozen Tombs of Siberia (1953; Eng. 1970) · Manniche, An Ancient Egyptian Herbal (1989) · Daftary, The Assassin Legends (1994) · Marco Polo, The Travels · Art after O. W. Thomé (1885) and F. E. Köhler (1887)')
E[4] = dict(date='2026-12-25', name='ANGOLA TO RIO', fname='Angola to Rio', cover='ko', stop='PITO_DO_PANGO',
 pages=[pg('VIEW', 'Angola to Rio', 'ko', [['Episode', '4 of 7'], ['Date', 'October 4, 1830'], ['City', 'Rio de Janeiro'], ['Law', 'the pito do pango'], ['Pito', 'the cannabis pipe']], AT, ['rio']),
        pg('CULTURES', 'Angola', 'th', [['By', 'the 1600s'], ['Names', 'diamba · liamba'], ['Also', 'riamba'], ['Region', 'West Central Africa'], ['Today', 'Angola']], AT, ['luanda']),
        pg('CULTURES', 'The crossing', 'th', [['Brazil', 'the largest share'], ['People', 'close to 5 million'], ['Most from', 'Angola · Congo'], ['Words kept', 'diamba · maconha'], ['Name', 'fumo de Angola']], AT, ['luanda', 'rio']),
        pg('LORE', 'The rule', 'ko', [['Rio, 1830', 'sellers fined'], ['Fine', 'twenty mil-réis'], ['Users', 'three days in jail'], ['Named first', 'the enslaved'], ['About', 'who held it']], AT, ['rio']),
        pg('SHOP', 'Kentucky', 'tf', [['Cash crop', 'hemp'], ['Broken by', 'enslaved hands'], ['By the task', 'pounds a day'], ['Made', 'rope · bagging'], ['Baled', 'the South’s cotton']], US, ['kentucky']),
        pg('MAP', 'The pattern', 'th', [['Rio', 'jail for users'], ['Kentucky', 'rope for cotton'], ['New York', '“the royal road”'], ['Same plant', 'different hands'], ['Years', '1830 to 1860']], AT, ['rio', 'kentucky', 'nyc']),
        pg('MAP', 'Next: The planets', 'sd', [['Ep 5', 'the planets'], ['Day', 'Saturday'], ['Ruler', '♄ Saturn'], ['Element', 'water'], ['Airs', 'Saturn’s day']], EU, ['london'])],
 nextline='We’re just collecting the sources. Next time: Episode 5, The Planets.',
 text='October 4, 1830: Rio de Janeiro passes a law about a pipe. Earthy Provisions, Episode 4: Angola to Rio. Diamba in Angola, the crossing to Brazil and the name fumo de Angola, three days in jail for the enslaved who used it, and Kentucky hemp baling the South’s cotton. Same plant, different hands. Only at Choose Your Destiny dot U.S\n#earthyprovisions #hemp #blackhistory #brazil #kentucky #history',
 threads='Earthy Provisions, Episode 4: Angola to Rio. A law about a pipe, and the same plant in different hands. Only at Choose Your Destiny dot U.S #earthyprovisions #blackhistory #history',
 srcline='SOURCES · RIO CÂMARA 1830 · DUVALL 2016 · SOUZA 2015 · SLAVEVOYAGES · HOPKINS 1951 · THOMÉ 1885 · KÖHLER 1887 (ART)',
 srcfull='Câmara Municipal do Rio de Janeiro, postura of Oct 4, 1830 · Duvall, AHA 2016 · Souza, Sonhos da diamba (EDUFBA, 2015) · SlaveVoyages (Trans-Atlantic Slave Trade Database) · Hopkins, A History of the Hemp Industry in Kentucky (1951) · Art after O. W. Thomé (1885) and F. E. Köhler (1887)')
E[5] = dict(date='2026-12-26', name='THE PLANETS', fname='The Planets', cover='th', stop='SATURNS_ROPE',
 pages=[pg('VIEW', 'The planets', 'th', [['Episode', '5 of 7'], ['Tradition', 'the old herbals'], ['Ruler', '♄ Saturn'], ['Planet of', 'the slow and cold'], ['Airs on', 'Saturn’s day']], EU, ['london']),
        pg('LORE', 'Saturn’s rope', 'th', [['Herbal', 'England, 1652'], ['Says', '“a plant of Saturn”'], ['Halters', 'rope · the hangman’s'], ['Folk names', 'gallowgrass · neckweed'], ['♄ rules', 'binding · endings']], EU, ['london']),
        pg('LORE', 'Saturn’s body', 'sd', [['♄ holds', 'bones · joints'], ['Also', 'the spleen'], ['Hemp root', 'historically'], ['For', 'gout · knotted joints'], ['And', 'pains of the hips']], EU, ['london']),
        pg('LORE', 'Four powers', 'tf', [['Gender', 'feminine'], ['Element', 'water'], ['Powers', 'healing · love'], ['And', 'visions · meditation'], ['Mirror', 'with mugwort']], WD, ['london', 'china']),
        pg('CULTURES', 'Two skies', 'ko', [['India', 'Shiva'], ['The poison', 'held in his throat'], ['West', 'Saturn’s discipline'], ['East', 'Shiva’s fire'], ['One plant', 'two skies']], WD, ['varanasi', 'london']),
        pg('LORE', 'Saturn’s day', 'th', [['♄ Saturn', 'the hermit’s planet'], ['Solitude', 'study'], ['Knowledge', 'the hard way'], ['A road', 'walked alone'], ['Randolph', 'walked most of his']], EU),
        pg('MAP', 'Next: The hashish eaters', 'ko', [['Ep 6', 'the hashish eaters'], ['Paris', 'the 1840s'], ['Club', 'Hôtel Pimodan'], ['U.S.', 'The Hasheesh Eater'], ['Airs', 'Sunday']], EU, ['paris'])],
 nextline='We’re just collecting the sources. Next time: Episode 6, The Hashish Eaters.',
 text='On Saturn’s day, the plant of Saturn. Earthy Provisions, Episode 5: The Planets. Why the old herbals gave hemp to Saturn, the folk names gallowgrass and neckweed, hemp and the body in medical astrology, its four powers in modern magic, the hempseed love charm and the magic mirror, and Shiva’s sky in the East. Only at Choose Your Destiny dot U.S\n#earthyprovisions #hemp #astrology #saturn #medicalastrology #folklore',
 threads='Earthy Provisions, Episode 5: The Planets. Saturn’s rope, gallowgrass, and two skies over one plant. Only at Choose Your Destiny dot U.S #earthyprovisions #astrology #saturn',
 srcline='SOURCES · CULPEPER 1652 · CUNNINGHAM 1985 · BHAGAVATA PURANA · THOMÉ 1885 · KÖHLER 1887 (ART)',
 srcfull='Culpeper, The English Physitian (1652) / The Complete Herbal (1653; 1814 ed.) · Cunningham, Encyclopedia of Magical Herbs (1985) · the Bhagavata Purana (the churning of the ocean) · Art after O. W. Thomé (1885) and F. E. Köhler (1887)')
E[6] = dict(date='2026-12-27', name='THE HASHISH EATERS', fname='The Hashish Eaters', cover='ko', stop='HOTEL_PIMODAN',
 pages=[pg('VIEW', 'The hashish eaters', 'ko', [['Episode', '6 of 7'], ['City', 'Paris, the 1840s'], ['House', 'Hôtel Pimodan'], ['Island', 'Île Saint-Louis'], ['Monthly', 'a green paste']], EU, ['paris']),
        pg('LORE', 'Calcutta', 'th', [['Year', '1839'], ['Doctor', 'W. O’Shaughnessy'], ['Trials', '“Indian hemp”'], ['As', 'a medicine'], ['In Europe', 'almost unknown']], WD, ['calcutta']),
        pg('CULTURES', 'The club', 'ko', [['Doctor', 'J.-J. Moreau'], ['Travels', 'Egypt · Near East'], ['Studied', 'dreams and madness'], ['Gautier', 'wrote it up, 1846'], ['Baudelaire', 'a whole book']], EU, ['paris', 'cairo']),
        pg('SHOP', 'America', 'tf', [['1850', 'U.S. Pharmacopeia'], ['Listed', 'extract of hemp'], ['Ludlow', 'Poughkeepsie'], ['1857', 'The Hasheesh Eater'], ['Sold as', '“Hasheesh Candy”']], US, ['poughkeepsie', 'nyc']),
        pg('LORE', 'Randolph in Paris', 'sd', [['When', 'around 1855'], ['Looking for', 'the mystics'], ['Found', 'Cahagnet’s circle'], ['Cahagnet', 'a magnetizer'], ['Took home', '“the royal road”']], EU, ['paris']),
        pg('MAP', 'Next: Toledo, 1875', 'th', [['Ep 7', 'the last file'], ['City', 'Toledo, Ohio'], ['Year', '1875'], ['Headline', 'three words'], ['Airs', 'Monday']], US, ['toledo'])],
 nextline='We’re just collecting the sources. Next time: Episode 7, Toledo, 1875.',
 text='Paris, the 1840s: some of France’s best-known writers eat a green paste and write down what they see. Earthy Provisions, Episode 6: The Hashish Eaters. O’Shaughnessy’s Calcutta trials, Moreau and the Club des Hashischins at the Hôtel Pimodan, the U.S. Pharmacopeia and The Hasheesh Eater, and how Randolph found his road in Paris. History and lore only. Only at Choose Your Destiny dot U.S\n#earthyprovisions #paris #baudelaire #occulthistory #pbrandolph #history',
 threads='Earthy Provisions, Episode 6: The Hashish Eaters. Calcutta, the Paris club, and how Randolph found his road. Only at Choose Your Destiny dot U.S #earthyprovisions #paris #history',
 srcline='SOURCES · O’SHAUGHNESSY 1839 · MOREAU 1845 · GAUTIER 1846 · BAUDELAIRE 1860 · LUDLOW 1857 · USP 1850 · HANEGRAAFF 2016',
 srcfull='O’Shaughnessy (1839) · Moreau, Du Hachisch et de l’aliénation mentale (1845) · Gautier, Revue des Deux Mondes (1846) · Baudelaire, Les Paradis artificiels (1860) · Ludlow, The Hasheesh Eater (1857) · USP (1850) · Hanegraaff, IJSNR 7.2 (2016) · Art after O. W. Thomé (1885) and F. E. Köhler (1887)')
E[7] = dict(date='2026-12-28', name='TOLEDO, 1875', fname='Toledo, 1875', cover='th', stop='BY_HIS_OWN_HAND',
 pages=[pg('VIEW', 'Toledo, 1875', 'ko', [['Episode', '7 of 7'], ['Date', 'July 29, 1875'], ['City', 'Toledo, Ohio'], ['Age', 'forty-nine'], ['Headline', '“By His Own Hand”']], US, ['toledo']),
        pg('LORE', 'The road', 'th', [['Paris', 'the royal road'], ['1860', 'Banner of Light'], ['Said', 'a road to “mediumship”'], ['Some answered', 'with warnings'], ['He', 'kept going']], US, ['boston']),
        pg('SHOP', 'The business', 'ko', [['Sold', 'hashish tonics'], ['Also', 'books with formulas'], ['And', 'magic mirrors'], ['Founded', 'a Rosicrucian order'], ['Taught', 'train your own will']], US, ['boston', 'toledo']),
        pg('LORE', 'Three stories', 'sd', [['The paper', 'by his own hand'], ['County record', 'accidental'], ['His order', 'a confession'], ['From', 'a dying friend'], ['Settled', 'never']], US, ['toledo']),
        pg('CULTURES', 'Who took his work', 'tf', [['Order', 'H. B. of Luxor'], ['Taught', 'the will · the mirror'], ['Also', 'sexual magic'], ['His name', 'mostly left off'], ['His widow', 'kept his books in print']], WD, ['london', 'toledo']),
        pg('MAP', 'All 7 files', 'th', [['Series', 'hashish'], ['Files', '7'], ['Planet', '♄ Saturn'], ['Road', 'to the spirit world'], ['Next', 'a new plant']], AT, ['nyc', 'paris', 'rio', 'toledo'])],
 nextline='That’s hashish. All 7 files are done.',
 text='July 29, 1875, Toledo, Ohio. Earthy Provisions, Episode 7: Toledo, 1875. The last file: Paschal Beverly Randolph’s tonics, magic mirrors and Rosicrucian order, three different records of how he died, and the order that carried on his work, mostly under other names. History and lore only. Only at Choose Your Destiny dot U.S\n#earthyprovisions #pbrandolph #rosicrucian #occulthistory #toledo #history',
 threads='Earthy Provisions, Episode 7: Toledo, 1875. Three stories of one death, and who took his work. Only at Choose Your Destiny dot U.S #earthyprovisions #pbrandolph #history',
 srcline='SOURCES · TOLEDO DAILY BLADE 1875 · HANEGRAAFF 2016 · DEVENEY 1996 · GODWIN ET AL. 1995 · WAITE 1924 · THOMÉ 1885 (ART)',
 srcfull='Toledo Daily Blade, "By His Own Hand" (July 29, 1875) · Lucas County Probate Court death records · Hanegraaff, IJSNR 7.2 (2016) · Deveney, Paschal Beverly Randolph (1996) · Godwin, Chanel & Deveney, The Hermetic Brotherhood of Luxor (1995) · Waite, The Brotherhood of the Rosy Cross (1924) · Art after O. W. Thomé (1885) and F. E. Köhler (1887)')

C = E[EP]
DATE = C['date']; SD = DATE.replace('-', '')
OUTNAME = '%s-ep%d-hashish' % (DATE, EP)
OUT = R0 + '/drops/' + OUTNAME
os.makedirs(OUT, exist_ok=True)
for f in ['cyd-qr-20261204.png', 'vic-doodle-20261204.png', 'cyd-wordmark-glow-20261201.png']:
    shutil.copy(R0 + '/pilot-turquoise-20261204/' + f, OUT)
IMGS = {}
for k in KEYS:
    im = Image.open(ART + 'hashish-%s-cutout-20261220.png' % k); im.thumbnail((1400, 1400))
    IMGS[k] = 'hashish-%s-20261220.webp' % k; im.save(OUT + '/' + IMGS[k], quality=88, method=6)

# ---- the episode's block in the review file -> sections
doc = open(SCRIPTS, encoding='utf-8').read()
blk = re.search(r'^## Ep %d · .*?$(.*?)(?=^## |\Z)' % EP, doc, re.S | re.M).group(1)
secs, cur = [], None
for line in blk.split('\n'):
    m = re.match(r'^\*\*\[([^\],]+),[^\]]*\]\*\*\s*(.*)$', line)
    if m:
        name, rest = m.group(1).strip(), m.group(2).strip()
        if name == 'CARD':            # Ep 2's silent safety card: spoken instead, at the end of the section before it
            assert 'Dogbane is poisonous' in rest, rest
            secs[-1][1] += ' Good to know: dogbane is poisonous, to people and animals.'
            cur = None; continue
        cur = [name, '']; secs.append(cur); continue
    if line.startswith('Sources:') or line.startswith('---'):
        cur = None; continue
    if cur is not None and line.strip() and not line.startswith('['):
        cur[1] = (cur[1] + ' ' + line.strip()).strip()
N = len(secs)
assert N >= 6 and len(C['pages']) == N, (EP, N, len(C['pages']), [s[0] for s in secs])
assert secs[0][0] == 'COLD OPEN' and secs[-1][0] == 'CLOSE', [s[0] for s in secs]
SPLIT = lambda p: [x for x in re.split(r'(?<=[.!?:])\s+(?=[A-Z])', p) if x]
TAG = "Hashish. One of the Earth's provisions."
close = secs[N - 1][1]
if EP == 7:
    # Ep 7 ends on its own line: the summing-up sentence stays in the story, the provisions line becomes the bump
    last, tag7 = close.split(" That's hashish. ")
    secs[N - 2][1] += ' ' + last.strip()
    TAG = "That's hashish. One of the Earth's provisions."
    CLOSE = 'That’s all seven files on hashish.'
else:
    assert TAG in close, close
    CLOSE = close.replace(TAG, '').strip()
TITLE = secs[0][1]
mids = secs[1:N - 1]
MYTH = ' '.join(t for _, t in mids)
starts, pos = [], 0
for _, text in mids:
    starts.append(pos); pos += len(text) + 1
CH, ptr = [], 0
for x in SPLIT(MYTH):
    i = MYTH.index(x, ptr); ptr = i + len(x)
    CH.append([max(k for k, st in enumerate(starts) if st <= i) + 1, x])
t = 12.0
for c in CH:
    c.append(round(t, 2)); t += len(c[1]) / 14.5 + 0.6
MYTH_END = round(t + 0.6, 2)
TL = [[0, 12, 'title'], [12, MYTH_END, 'myth'], [MYTH_END, MYTH_END + 3, 'bump'], [MYTH_END + 3, MYTH_END + 6, 'promo1'], [MYTH_END + 6, MYTH_END + 16, 'end']]
TOTAL = TL[-1][1]
esc = lambda s: s.replace('&', '&amp;').replace('"', '&quot;').replace("'", '’')

VIEWS = {'us': [-92, -68, 35, 45], 'at': [-90, 30, -30, 55], 'eu': [-12, 56, 22, 58], 'as': [25, 115, 12, 56], 'world': [-130, 150, -40, 62]}
STEPS = {'us': 1, 'at': 10, 'eu': 5, 'as': 10, 'world': 15}
VLAB = {'us': 'THE EASTERN U.S. · lat/long grid 1°', 'at': 'THE ATLANTIC · lat/long grid 10°', 'eu': 'EUROPE · NEAR EAST · lat/long grid 5°',
        'as': 'ASIA · lat/long grid 10°', 'world': 'WORLD VIEW · lat/long grid 15°'}
EPV = dict(palette=['#1d2416', '#56662f', '#a9b47c'], matrix=['#3d2f22', '#5a4632'], show='EARTHY PROVISIONS', ep=EP, name=C['name'], file='HASHISH.TXT', kind='HERBS',
           titleLine='C:\\PROVISIONS> open hashish.txt',
           fields=[['SPECIMEN', 'CS-001'], ['FAMILY', 'Cannabaceae'], ['GENUS', 'Cannabis'], ['SPECIES', 'sativa'], ['ARABIC', 'ḥashīsh, “grass”'], ['RANDOLPH', '“the royal road”']],
           vstat=['hashish.txt', 'Thomé 1885 · Köhler 1887 · coloured plates', 'zoom 100%'],
           cmds=['VIEW', 'MAP', 'CULTURES', 'LORE', 'SHOP', 'SOURCES'],
           imgs=IMGS, pages=C['pages'], chunks=CH, places=PLACES, views=VIEWS, steps=STEPS, vlabels=VLAB,
           src=C['srcline'], bump=['HASHISH.', 'ONE OF THE EARTH’S PROVISIONS.'],
           promos=[{'t': 'WALLPAPER.EXE · chooseyourdestiny.us', 'kind': 'walls', 'img': ['wp-hashish-spec-20261220.jpg', 'wp-hashish-desk-20261220.jpg', 'wp-hashish-phone-20261220.jpg'], 'h': 'Free hemp wallpapers', 'sub': 'Desktop and phone'}],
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

R('<title>Earthy Provisions · Ep 1 · Turquoise 20261204</title>', '<title>Earthy Provisions · Hashish Ep %d · %s %s</title>' % (EP, C['fname'], SD))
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
R("drawLoc('sw',['cer','tsoo','zuni'],t,null)", "drawLoc('world',[],t,null)")
R("(view==='world'?'WORLD VIEW · lat/long grid 15°':'SOUTHWEST · lat/long grid 1°')", "(V.vlabels[view]||'')")
R("setT((performance.now()-t0)/1000%66)", "setT((performance.now()-t0)/1000%V.total)")
R("const step=view==='world'?15:1;", "const step=V.steps[view]||1;")
R("s.slice(0,Math.floor((t-t0)*40))", "s.slice(0,Math.floor((t-t0)*26))")
R("$('spk').textContent='PROVISIONS · '+P.ptitle.toUpperCase();", "$('spk').textContent='HASHISH · '+P.ptitle.toUpperCase();")
R("$('big').innerHTML='EP '+V.ep+' · '+V.name;", "$('big').innerHTML='EP '+V.ep+' · '+V.name;$('big').style.fontSize=Math.min(84,Math.floor(990/(('EP '+V.ep+' · '+V.name).length*0.64)))+'px';")
R("$('hdrT').textContent=", "Object.values(V.imgs).forEach(s=>{const im=new Image();im.src=s});$('hdrT').textContent=")
R("""let ci=0;V.chunks.forEach((c,i)=>{if(t>=c[2]-0.2)ci=i});""", """const CT=(L.ms&&L.ms.length===V.chunks.length)?L.ms:V.chunks.map(c=>c[2]);let ci=0;CT.forEach((x,i)=>{if(t>=x-0.2)ci=i});""")
R("""$('line').textContent=typed(C[1],C[2],t)""", """$('line').textContent=typed(C[1],CT[ci],t)""")
R("""<div class="t"><i class="ic"></i>SHOP.EXE · chooseyourdestiny.us<span class="bx">""", """<div class="t"><i class="ic"></i><span id="shopT">SHOP.EXE</span><span class="bx">""")
R("""if(/^promo/.test(scene)){""", """if(/^promo/.test(scene)){const k=+scene.slice(5)-1,Q=V.promos[k];$('oShop').classList.add('on');setCmd('SHOP');$('shopT').textContent=Q.t;
  if($('shopBody').dataset.k!==String(k)){$('shopBody').dataset.k=k;
   const m='<div style="height:760px;position:relative;background:#001c1c;overflow:hidden">'+Q.img.map((s,i)=>'<img class="pw" src="'+s+'" style="position:absolute;'+(i<2?'width:600px;left:'+(30+i*200)+'px;top:'+(60+i*260)+'px':'height:600px;right:40px;top:90px')+';border:6px solid #fff;box-shadow:10px 10px 0 rgba(0,0,0,.45)">').join('')+'</div>';
   $('shopBody').innerHTML=m+'<div class="shopNote sunk" style="margin-top:16px"><b style="font-size:40px;color:#000080">'+Q.h+'</b><br>'+Q.sub+'</div>'}
  document.querySelectorAll('.pw').forEach((e,i)=>{const d=Math.max(0,Math.min(1,(sp-i*0.18)/0.3));e.style.transform='translateX('+((1-d)*900)+'px)';e.style.opacity=d});
  $('spk').textContent='FREE AT CHOOSE YOUR DESTINY';$('line').textContent=Q.h+' · chooseyourdestiny.us';return}
 if(false){""")
R("""$('shopBody').innerHTML='<div class="sb">""", """if(V.shop)$('shopBody').innerHTML='<div class="sb">""")
PAGE = 'Earthy Provisions Hashish Ep%d %s %s.html' % (EP, C['fname'].replace(',', ''), SD)
open(OUT + '/' + PAGE, 'w', encoding='utf-8').write(h)

# wallpapers (promo) + theme
W = R0 + '/wallpapers/'
for src, dst, size in [('hashish-specimen-desktop-20261220.png', 'wp-hashish-spec-20261220.jpg', (900, 506)),
                       ('earthy-provisions-desktop-desktop-20261206.png', 'wp-hashish-desk-20261220.jpg', (900, 506)),
                       ('hashish-specimen-phone-20261220.png', 'wp-hashish-phone-20261220.jpg', (338, 600))]:
    Image.open(W + src).convert('RGB').resize(size).save(OUT + '/' + dst, quality=88)
shutil.copy(R0 + '/drops/2026-12-12-ep7/earthy-provisions-theme-loop-20261206.m4a', OUT)

# cover (standing rule: every post gets a cover)
cover = OUT + '/earthy-provisions-hashish-ep%d-cover-%s.jpg' % (EP, SD)
subprocess.run(['python3', os.path.join(HERE, 'cover_template_20261206.py'), ART + 'hashish-%s-cutout-20261220.png' % C['cover'],
                'HASHISH.HRB', 'EP %d' % EP, C['fname'], LATIN, cover], check=True)

ytitle = 'Earthy Provisions · Hashish Ep %d: %s' % (EP, C['fname'])
assert len(ytitle) <= 100
assert len(C['text']) <= 500, len(C['text'])
posts = f"""# Earthy Provisions · Hashish · Episode {EP} posts
Hashish {EP}/7 · {C['fname']} · {DATE} · airs 12:30 PM ET
Cover: earthy-provisions-hashish-ep{EP}-cover-{SD}.jpg (videoThumbnailUrl on every video post)
Hashtags avoid drug terms on purpose (platforms hide or limit them); the plant is named in the text.

## Text posts

**{EP} · Hashish: {C['fname']}**
{C['text']}

**Threads:** {C['threads']}

**YouTube/TikTok title:** {ytitle}

First comment: Sources: {C['srcfull']}

---

## Voice script

One continuous narration in the regular Hack The Matrix voice. Keep a full breath (about 1 second) between paragraphs: the render tool cuts scenes on those pauses.

**{EP} · Hashish: {C['fname']}**

{TITLE}

{MYTH}

{TAG}

Grab the free hemp wallpapers.

{CLOSE}
"""
open(OUT + '/earthy-provisions-hashish-ep%d-posts-%s.md' % (EP, SD), 'w', encoding='utf-8').write(posts)
open(OUT + '/CHOOSEBOT-hashish-ep%d-%s.md' % (EP, SD), 'w', encoding='utf-8').write(f"""# For Choosebot: Earthy Provisions · Hashish Ep {EP} · {C['fname']} ({DATE}) · render by 11 AM ET on air day (airs 12:30 PM)
Same as the Holly episodes: voice the "## Voice script" (regular Hack The Matrix voice, 5 paragraphs, ~1 s breaths),
render with tools/zodiac_render_mp4.py "earthy-provisions/drops/{OUTNAME}" <voice.wav> <out.mp4>,
push to renders at earthy-provisions/{OUTNAME}/final/ as earthy-provisions-hashish-ep{EP}-final-{SD}.mp4 + earthy-provisions-hashish-ep{EP}-voice-{SD}.wav.
Music: only our own Earthy Provisions theme (in this folder). Do not post it to the socials. Claude schedules it.
""")
open(OUT + '/READY', 'w').write('')
words = len(re.findall(r"[A-Za-z0-9'’]+", ' '.join([TITLE, MYTH, TAG, 'Grab the free hemp wallpapers.', CLOSE])))
print('drop ok', OUTNAME, 'sections', N, 'chunks', len(CH), 'voice words', words, 'post chars', len(C['text']))
