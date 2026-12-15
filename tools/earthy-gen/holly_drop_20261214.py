# Build an Earthy Provisions · Holly episode drop (page, posts, Choosebot handoff, cover).
# Same engine and formula as the Utah juniper drops (ep7_drop_20261212.py).
# Usage: python3 tools/earthy-gen/holly_drop_20261214.py <ep 1-7>
# Needs the colour cutouts in earthy-provisions/plants/holly/art/holly-<key>-cutout-20261214.png
# (keys: op = Ilex opaca, vo = I. vomitoria, ca = I. cassine, aq = I. aquifolium) and the holly wallpapers.
import re, json, os, shutil, sys, subprocess
from PIL import Image

EP = int(sys.argv[1])
R0 = '/home/claude/chooseyourdestiny-/earthy-provisions'
SRC = R0 + '/pilot-turquoise-20261204/Earthy Provisions Ep1 Turquoise 20261204.html'
ART = R0 + '/plants/holly/art/'
KEYS = {'op': 'opaca', 'vo': 'vomitoria', 'ca': 'cassine', 'aq': 'aquifolium'}
LATIN = {'op': 'Ilex opaca', 'vo': 'Ilex vomitoria', 'ca': 'Ilex cassine', 'aq': 'Ilex aquifolium'}
missing = [k for k in KEYS if not os.path.exists(ART + 'holly-%s-cutout-20261214.png' % k)]
if missing:
    sys.exit('holly art missing: ' + ', '.join(missing) + ' (need the plates first)')

SE, EU, AM = 'se', 'eu', 'am'
PLACES = {
 'obx': [35.55, -75.47, 'OUTER BANKS'], 'hatteras': [35.22, -75.69, 'HATTERAS'], 'yaupbeach': [33.92, -78.05, 'YAUPON BEACH'],
 'pamlico': [35.20, -76.60, 'PAMLICO'], 'carteret': [34.75, -76.70, 'CARTERET'], 'nc': [35.50, -79.00, 'NORTH CAROLINA'],
 'creek': [32.40, -85.70, 'CREEK'], 'seminole': [27.00, -81.00, 'SEMINOLE'], 'timucua': [29.65, -81.65, 'TIMUCUA'],
 'texas': [29.30, -94.80, 'TEXAS COAST'], 'catawba': [34.90, -80.90, 'CATAWBA'], 'cherokee': [35.48, -83.32, 'CHEROKEE'],
 'choctaw': [32.80, -89.10, 'CHOCTAW'], 'alabama': [32.40, -86.90, 'ALABAMA'], 'koasati': [30.60, -92.80, 'KOASATI'],
 'natchez': [31.56, -91.40, 'NATCHEZ'], 'chitimacha': [29.89, -91.53, 'CHITIMACHA'], 'cahokia': [38.66, -90.06, 'CAHOKIA'],
 'spiro': [35.31, -94.57, 'SPIRO'], 'gulf': [29.60, -88.80, 'GULF COAST'],
 'london': [51.51, -0.13, 'LONDON'], 'rome': [41.90, 12.50, 'ROME'], 'ireland': [53.40, -8.00, 'IRELAND'], 'england': [52.50, -1.50, 'ENGLAND'],
 'paraguay': [-23.40, -58.40, 'GUARANÍ'], 'ecuador': [-1.00, -77.50, 'KICHWA'],
}
def pg(cmd, title, img, rows, view, pts=()):
    return dict(cmd=cmd, ptitle=title, img=img, rows=[list(r) for r in rows], view=view, pts=list(pts))

E = {}
E[1] = dict(script='ep1-meet-the-holly-script-20261213.md', date='2026-12-15', name='MEET THE HOLLY', fname='Meet the Holly', cover='op', stop='NOT_BERRIES',
 pages=[pg('VIEW', 'Meet the holly', 'op', [['Episode', '1 of 7'], ['Plant', 'holly (Ilex)'], ['Natives', 'American holly · yaupon'], ['Region', 'the Southeast'], ['Season', 'December']], SE),
        pg('LORE', 'The name', 'aq', [['Genus', 'Ilex'], ['First meant', 'the holm oak'], ['Ours', 'Ilex opaca'], ['Opaca', '“dull” leaves'], ['English holly', 'I. aquifolium']], EU, ['rome']),
        pg('LORE', 'Not berries', 'op', [['Fruit', 'drupes'], ['Inside', 'several hard pits'], ['Trees', 'male or female'], ['Fruit on', 'females only'], ['Pollen', 'carried by bees']], SE),
        pg('CULTURES', 'The cousin', 'vo', [['Yaupon', 'Ilex vomitoria'], ['Leaves', 'small, round-toothed'], ['USDA', 'only native caffeine plant'], ['Relatives', 'yerba mate · guayusa'], ['Grows', 'along the coast']], AM, ['paraguay', 'ecuador']),
        pg('CULTURES', 'Its names', 'vo', [['Catawba', 'yap, “tree”'], ['Creek', 'ássi'], ['Timucua', 'cassine'], ['Chitimacha', 'nu’ut'], ['This run', 'eight nations · Cahokia']], SE, ['catawba', 'creek', 'timucua', 'chitimacha']),
        pg('MAP', 'Close to home', 'op', [['State', 'North Carolina'], ['American holly', 'wild statewide'], ['Yaupon', 'lines the coast'], ['Brunswick Co.', 'Yaupon Beach'], ['Outer Banks', 'Yaupon Hill']], SE, ['yaupbeach', 'obx']),
        pg('MAP', 'Next: The black drink', 'vo', [['Ep 2', 'the black drink'], ['Warning', 'berries are poisonous'], ['To', 'people · dogs · cats · horses'], ['Served', 'from a shell'], ['Region', 'the Southeast']], SE, ['creek'])],
 nextline='We’re just collecting the sources. Next time: Episode 2, The Black Drink.',
 text='Every December it turns up on every door. Earthy Provisions, Episode 1: Meet the Holly. Why the berries aren’t berries, why only half the trees bear them, its coastal cousin yaupon (North America’s only native caffeine plant), the names the Southeast gave it, and where it grows here in North Carolina. Holly berries are poisonous to people and pets. Next time: the black drink. Only at Choose Your Destiny dot U.S\n#earthyprovisions #holly #yaupon #ethnobotany #folklore #northcarolina',
 threads='Earthy Provisions, Episode 1: Meet the Holly. American holly, yaupon, and the names the Southeast gave them. Only at Choose Your Destiny dot U.S #earthyprovisions #holly #yaupon',
 srcline='SOURCES · USDA NRCS · NCpedia · HALE 1891 · ASPCA · SARGENT 1891 · THOMÉ 1885 (ART)',
 srcfull='USDA NRCS Plant Guide: Yaupon · NCpedia, "Yaupon" · Hale, Ilex cassine, the Aboriginal North American Tea (USDA, 1891) · ASPCA Animal Poison Control · Art after C. S. Sargent, The Silva of North America (1891, drawn by C. E. Faxon) and O. W. Thomé, Flora von Deutschland (1885)')
E[2] = dict(script='ep2-black-drink-script-20261213.md', date='2026-12-16', name='THE BLACK DRINK', fname='The Black Drink', cover='vo', stop='SHELL_CUP',
 pages=[pg('VIEW', 'The black drink', 'vo', [['Episode', '2 of 7'], ['Plant', 'yaupon'], ['Drink', 'the black drink'], ['Before', 'councils · ball games · war'], ['Served', 'in a shell']], SE),
        pg('LORE', 'Making it', 'vo', [['Leaves', 'parched over a slow fire'], ['Then', 'boiled till black'], ['Poured', 'vessel to vessel'], ['For', 'a froth'], ['Served', 'hot, in shell cups']], SE, ['creek']),
        pg('CULTURES', 'The square ground', 'vo', [['Creek name', 'ássi'], ['Place', 'the square ground'], ['Witnesses', 'Adair · Bartram'], ['The Busk', 'Green Corn, the new year'], ['Purpose', 'purification']], SE, ['creek', 'seminole']),
        pg('LORE', 'The name it got', 'vo', [['Latin', 'vomitoria'], ['Real cause', 'hot liquid, drunk fast'], ['Not', 'the leaf itself'], ['The leaf', 'caffeine'], ['Purpose', 'emptying the old']], SE),
        pg('CULTURES', 'Florida and Texas', 'ca', [['1564', 'the French in Florida'], ['Utina', 'a Timucua people'], ['Called it', 'cassine'], ['Le Moyne', 'chief served first'], ['Texas', 'Cabeza de Vaca']], SE, ['timucua', 'texas']),
        pg('LORE', 'Osceola', 'vo', [['Leader', 'Osceola (Seminole)'], ['Year', '1837'], ['Source', 'a Creek chief'], ['Name', 'As-sin Yahole'], ['Means', 'singer at the black drink']], SE, ['seminole']),
        pg('MAP', 'Next: Cahokia', 'vo', [['Ep 3', 'Cahokia'], ['When', 'about 1050'], ['Where', 'the Mississippi'], ['Clue', 'residue in beakers'], ['Found', '2012']], SE, ['cahokia'])],
 nextline='We’re just collecting the sources. Next time: Episode 3, Cahokia.',
 text='Before a council, a ball game or a war, men across the Southeast drank something hot and dark from a shell. Earthy Provisions, Episode 2: the Black Drink. How yaupon was parched and brewed, the Creek square ground and the Busk, why Europeans named it vomitoria, the Timucua cassine, and the name behind Osceola. Only at Choose Your Destiny dot U.S\n#earthyprovisions #yaupon #blackdrink #muscogee #history #folklore',
 threads='Earthy Provisions, Episode 2: the Black Drink. Yaupon, the shell cup, the square ground and Osceola’s name. Only at Choose Your Destiny dot U.S #earthyprovisions #yaupon #history',
 srcline='SOURCES · HALE 1891 · ADAIR 1775 · BARTRAM 1791 · LAUDONNIÈRE · CABEZA DE VACA · USDA · SARGENT 1891 (ART)',
 srcfull='Hale, Ilex cassine (USDA, 1891) · Adair, History of the American Indians (1775) · Bartram, Travels (1791) · Laudonnière (1564) · Le Moyne & de Bry (1591) · Cabeza de Vaca, Relación (1542) · USDA NRCS Plant Guide · Auburn University wildflower notes · Art after C. S. Sargent, The Silva of North America (1891)')
E[3] = dict(script='ep3-cahokia-script-20261213.md', date='2026-12-17', name='CAHOKIA', fname='Cahokia', cover='vo', stop='BEAKER_RESIDUE',
 pages=[pg('VIEW', 'Cahokia', 'vo', [['Episode', '3 of 7'], ['City', 'Cahokia'], ['Rose', 'around 1050'], ['Across from', 'today’s St. Louis'], ['Size', 'largest north of Mexico']], SE, ['cahokia']),
        pg('LORE', 'The find', 'vo', [['Year', '2012'], ['Team', 'Crown · Emerson'], ['Tested', 'beaker residue'], ['Dated', '1050–1250'], ['Signature', 'caffeine · theobromine · ursolic acid']], SE, ['cahokia']),
        pg('MAP', 'The distance', 'vo', [['Yaupon', 'grows near the Gulf'], ['Cahokia', 'hundreds of miles north'], ['So', 'leaves carried north'], ['Also traded', 'marine shells'], ['And', 'shark teeth']], SE, ['gulf', 'cahokia']),
        pg('CULTURES', 'The cups', 'vo', [['Beakers', 'small, mug-shaped'], ['Shell cups', 'Gulf whelk'], ['Engraved', 'as far as Spiro'], ['Later', 'Creek council shells'], ['World', 'Mississippian']], SE, ['spiro', 'cahokia']),
        pg('LORE', 'The long line', 'vo', [['Earliest', 'known black drink'], ['Later', 'Creek · Timucua'], ['Same purpose', 'purification'], ['Before', 'councils · ball games'], ['Also', 'war · the new year']], SE, ['cahokia', 'creek', 'timucua']),
        pg('LORE', 'The city', 'vo', [['Writing', 'none left'], ['Evidence', 'a drink in a cup'], ['Age', 'nearly 1,000 years'], ['Still says', 'what it held'], ['Source', 'PNAS 2012']], SE, ['cahokia']),
        pg('MAP', 'Next: Medicine', 'op', [['Ep 4', 'Southeast medicine'], ['Plants', 'American holly · yaupon'], ['Nation by nation', 'Alabama to Natchez'], ['Source', 'Taylor, Harvard 1940'], ['Framed as', 'history, not advice']], SE)],
 nextline='We’re just collecting the sources. Next time: Episode 4, Southeast Medicine.',
 text='Nearly a thousand years ago, a city on the Mississippi drank the black drink. Earthy Provisions, Episode 3: Holly at Cahokia. The 2012 residue tests on Cahokia’s beakers, the chemical signature of holly, why the leaves had to travel hundreds of miles north, and the Gulf shell cups of the Mississippian world. Only at Choose Your Destiny dot U.S\n#earthyprovisions #cahokia #yaupon #archaeology #mississippian #history',
 threads='Earthy Provisions, Episode 3: Holly at Cahokia. The beakers, the residue, and the long road north. Only at Choose Your Destiny dot U.S #earthyprovisions #cahokia #archaeology',
 srcline='SOURCES · CROWN, EMERSON ET AL. PNAS 2012 · U. ILLINOIS 2012 · ARCHAEOLOGY MAG. · SARGENT 1891 (ART)',
 srcfull='Crown, Emerson et al., "Ritual Black Drink consumption at Cahokia," PNAS 109 (2012) · University of Illinois News Bureau (2012) · Archaeology magazine (Nov/Dec 2012) · Art after C. S. Sargent, The Silva of North America (1891)')
E[4] = dict(script='ep4-southeast-medicine-script-20261213.md', date='2026-12-18', name='SOUTHEAST MEDICINE', fname='Southeast Medicine', cover='op', stop='SWIMMER_MS',
 pages=[pg('VIEW', 'Southeast medicine', 'op', [['Episode', '4 of 7'], ['Plants', 'American holly · yaupon'], ['Theme', 'historical medicine'], ['Region', 'the Southeast'], ['Note', 'history, not advice']], SE),
        pg('CULTURES', 'The eyes', 'op', [['Alabama', 'bark wash, sore eyes'], ['Choctaw', 'leaf drops, sore eyes'], ['Languages', 'both Muskogean'], ['Plant', 'American holly'], ['Same', 'one remedy']], SE, ['alabama', 'choctaw']),
        pg('CULTURES', 'Skin and fever', 'op', [['Koasati', 'bark rubbed on itching'], ['Catawba', 'leaf decoction'], ['For', 'measles'], ['Language', 'Catawba is Siouan'], ['Plant', 'American holly']], SE, ['koasati', 'catawba']),
        pg('CULTURES', 'Cleansing', 'vo', [['Alabama', 'toasted leaves'], ['Creek', 'leaves and shoots'], ['Cherokee', 'strong infusion'], ['Natchez', 'lower Mississippi'], ['Purpose', 'cleansing']], SE, ['alabama', 'creek', 'cherokee', 'natchez']),
        pg('LORE', 'Other uses', 'op', [['Cherokee', 'holly-wood spoons'], ['Berries', 'dye'], ['Yaupon bark', 'for nightmares'], ['The kind where', 'sleepers see ghosts'], ['Source', 'USDA plant guide']], SE, ['cherokee']),
        pg('LORE', 'Who wrote it down', 'op', [['Study', 'Taylor, Harvard 1940'], ['Fieldwork', 'Choctaw · Koasati'], ['Catawba', 'via Frank Speck'], ['Cherokee', 'Swimmer Manuscript'], ['Later', 'Moerman’s dictionary']], SE, ['choctaw', 'koasati', 'catawba', 'cherokee']),
        pg('MAP', 'Next: The planets', 'aq', [['Ep 5', 'the planets'], ['Old herbals', '♄ Saturn'], ['Modern magic', '♂ Mars'], ['Airs', 'Saturn’s day'], ['Tradition', 'European']], EU)],
 nextline='We’re just collecting the sources. Next time: Episode 5, The Planets.',
 text='The same few remedies turn up among nations that spoke completely different languages. Earthy Provisions, Episode 4: Holly in Southeast medicine. How the Alabama, Choctaw, Koasati, Catawba, Creek, Cherokee and Natchez historically used American holly and yaupon, and who wrote it down. History and lore only, not health advice. Only at Choose Your Destiny dot U.S\n#earthyprovisions #holly #yaupon #ethnobotany #cherokee #history',
 threads='Earthy Provisions, Episode 4: Holly in Southeast medicine, nation by nation. History, not advice. Only at Choose Your Destiny dot U.S #earthyprovisions #ethnobotany #history',
 srcline='SOURCES · TAYLOR 1940 · MOONEY & OLBRECHTS 1932 · SPECK 1937 · MOERMAN 2009 · HAMEL & CHILTOSKEY 1975 · USDA',
 srcfull='Taylor, Plants Used as Curatives by Certain Southeastern Tribes (Harvard, 1940) · Mooney & Olbrechts, The Swimmer Manuscript (1932) · Speck, Catawba Medicines and Curative Practices (1937) · Moerman, Native American Medicinal Plants (2009) · Hamel & Chiltoskey, Cherokee Plants and Their Uses (1975) · USDA NRCS Plant Guide: Yaupon · Art after C. S. Sargent (1891)')
E[5] = dict(script='ep5-the-planets-script-20261213.md', date='2026-12-19', name='THE PLANETS', fname='The Planets', cover='aq', stop='GREEN_KNIGHT',
 pages=[pg('VIEW', 'The planets', 'aq', [['Episode', '5 of 7'], ['Plant', 'holly'], ['Theme', 'astrology'], ['Tradition', 'European'], ['Ruler', '♄ Saturn']], EU),
        pg('LORE', 'Saturn', 'aq', [['Culpeper', '“dominion of Saturn”'], ['Berries', 'ripe at Christmas'], ['♄ rules', 'the cold and dark'], ['Solstice', 'Sun into ♑'], ['Saturnalia', 'from Dec 17']], EU, ['london', 'rome']),
        pg('LORE', 'Mars', 'aq', [['Cunningham', '♂ Mars · fire'], ['Powers', 'protection · luck'], ['Also', 'dream magic'], ['Kept', 'in and around the home'], ['Against', 'lightning']], EU),
        pg('LORE', 'Pliny', 'aq', [['When', 'around AD 77'], ['At a house', 'against sorceries'], ['Blossom', 'freezes water'], ['Thrown staff', 'rolls back'], ['Cunningham', 'animals lie down']], EU, ['rome']),
        pg('LORE', 'The Green Knight', 'aq', [['Poem', 'Sir Gawain'], ['Century', '14th'], ['Feast', 'New Year at Camelot'], ['One hand', 'an axe'], ['The other', 'a holly bough']], EU, ['england']),
        pg('CULTURES', 'Old alphabets', 'aq', [['Irish', 'cuileann'], ['Ogham', 'T · tinne'], ['Tree lists', 'medieval Irish'], ['Holly King', 'rules the dark half'], ['Until', 'the solstice']], EU, ['ireland']),
        pg('MAP', 'Next: Carolina tea', 'vo', [['Ep 6', 'Carolina tea'], ['Plant', 'yaupon'], ['Coast', 'North Carolina'], ['Span', 'two centuries'], ['Since', 'Lawson, 1709']], SE, ['obx'])],
 nextline='We’re just collecting the sources. Next time: Episode 6, Carolina Tea.',
 text='On Saturn’s day, the plant of Saturn. Earthy Provisions, Episode 5: Holly and the planets. Why Culpeper put holly “under the dominion of Saturn,” why modern magic gives it to Mars, Pliny’s house protection, the Green Knight’s holly bough, the Ogham letter tinne and the Holly King. Only at Choose Your Destiny dot U.S\n#earthyprovisions #holly #astrology #saturn #folklore #wintersolstice',
 threads='Earthy Provisions, Episode 5: Holly and the planets. Saturn, Mars, Pliny and the Green Knight. Only at Choose Your Destiny dot U.S #earthyprovisions #holly #astrology',
 srcline='SOURCES · CULPEPER · CUNNINGHAM · PLINY 24.72 · SIR GAWAIN (WESTON 1898) · THOMÉ 1885 (ART)',
 srcfull='Culpeper, The Complete Herbal (1653; 1814 ed.) · Cunningham, Encyclopedia of Magical Herbs (1985) · Pliny, Natural History 24.72 (tr. Bostock & Riley, 1856) · Sir Gawain and the Green Knight (tr. Weston, 1898) · Art after O. W. Thomé, Flora von Deutschland (1885)')
E[6] = dict(script='ep6-carolina-tea-script-20261213.md', date='2026-12-20', name='CAROLINA TEA', fname='Carolina Tea', cover='vo', stop='SOUTH_SEA_TEA',
 pages=[pg('VIEW', 'Carolina tea', 'vo', [['Episode', '6 of 7'], ['Plant', 'yaupon'], ['Drink', 'everyday tea'], ['Where', 'the Carolina coast'], ['For', 'two hundred years']], SE, ['nc']),
        pg('LORE', 'Lawson, 1709', 'vo', [['Surveyor', 'John Lawson'], ['Grows', 'sand banks · islands'], ['Called', 'the Indian tea'], ['Traded', 'to inland nations'], ['Price', '“considerable”']], SE, ['obx']),
        pg('SHOP', 'The colonies', 'vo', [['Cost', 'cheap, grew wild'], ['Drunk in', 'Carolinas · Georgia'], ['Europe', 'Carolina · South Sea tea'], ['Families', 'dried a year’s leaves'], ['Some', 'brewed in sound water']], SE, ['nc']),
        pg('LORE', 'The war', 'vo', [['Blockade', 'no imported tea'], ['Yaupon', 'came back hard'], ['Works', 'Hatteras Island'], ['Shipped', 'across the South'], ['Soldiers', 'brewed it in camp']], SE, ['hatteras']),
        pg('LORE', 'Why it faded', 'vo', [['Label', 'poor folks’ tea'], ['Rivals', 'coffee · Asian tea'], ['Later', 'soft drinks'], ['Name', 'vomitoria'], ['Outer Banks', 'into the 1900s']], SE, ['obx']),
        pg('MAP', 'On the map', 'vo', [['Brunswick', 'Yaupon Beach'], ['Pamlico', 'Yaupon Creek'], ['Carteret', 'Yaupon Hammock Gut'], ['Dare', 'Yaupon Hill'], ['State', 'North Carolina']], SE, ['yaupbeach', 'pamlico', 'carteret', 'obx']),
        pg('SHOP', 'Coming back', 'vo', [['Today', 'small farms'], ['From', 'Texas to the Carolinas'], ['Sold as', 'yaupon tea'], ['Caffeine', 'North America’s own'], ['Found', 'in a yard shrub']], SE, ['texas', 'nc']),
        pg('MAP', 'Next: The body', 'op', [['Ep 7', 'the last file'], ['Old map', 'medical astrology'], ['Ruler', '♄ Saturn'], ['Warning', 'berries poisonous'], ['Today', 'what’s made from it']], EU)],
 nextline='We’re just collecting the sources. Next time: Episode 7, The Body.',
 text='For two hundred years, people on the Carolina coast drank holly as their everyday tea. Earthy Provisions, Episode 6: Carolina Tea. John Lawson’s 1709 “Indian tea,” colonial Carolina and South Sea tea, the Civil War blockade and the Hatteras yaupon works, why it faded, the Yaupon place names on our map, and why it’s coming back. Only at Choose Your Destiny dot U.S\n#earthyprovisions #yaupon #carolinatea #outerbanks #northcarolina #history',
 threads='Earthy Provisions, Episode 6: Carolina Tea. Two hundred years of drinking holly on the North Carolina coast. Only at Choose Your Destiny dot U.S #earthyprovisions #yaupon #outerbanks',
 srcline='SOURCES · LAWSON 1709 · NCPEDIA · HALE 1891 · COASTAL REVIEW 2014 · FOLCH 2021 · SARGENT 1891 (ART)',
 srcfull='Lawson, A New Voyage to Carolina (1709) · NCpedia, "Yaupon" · Hale, Ilex cassine (USDA, 1891) · Coastal Review (2014) · Folch, Comparative Studies in Society and History (2021) · Art after C. S. Sargent, The Silva of North America (1891)')
E[7] = dict(script='ep7-the-body-script-20261213.md', date='2026-12-21', name='THE BODY', fname='The Body', cover='op', stop='SATURNS_TREE',
 pages=[pg('VIEW', 'The body', 'op', [['Episode', '7 of 7'], ['Plant', 'holly'], ['Theme', 'the body'], ['Tradition', 'European'], ['Note', 'history, not advice']], EU),
        pg('LORE', 'Medical astrology', 'aq', [['♄ Saturn rules', 'bones · joints'], ['Also', 'teeth · spleen'], ['Holly', 'Saturn’s tree'], ['Culpeper', 'warm compresses'], ['Historically for', 'breaks · joints']], EU, ['london']),
        pg('LORE', 'The berries', 'op', [['Old herbals', 'purge or bind'], ['Active', 'saponins'], ['USDA', 'nausea · vomiting'], ['ASPCA', 'toxic to pets · horses'], ['So', 'keep sprigs out of reach']], SE),
        pg('CULTURES', 'The leaf', 'vo', [['Yaupon', 'caffeine · theobromine'], ['Yerba mate', 'the Guaraní'], ['Sipped', 'through a metal straw'], ['Guayusa', 'the Kichwa, Ecuador'], ['Brewed', 'before dawn']], AM, ['paraguay', 'ecuador']),
        pg('SHOP', 'Still made today', 'vo', [['Yaupon', 'sold as tea again'], ['Mate · guayusa', 'worldwide'], ['Holly wood', 'hard, nearly white'], ['Used for', 'inlay · carving'], ['Also', 'chess pieces']], AM),
        pg('MAP', 'Seven files', 'op', [['Cahokia', 'beakers'], ['Creek', 'the square ground'], ['Southeast', 'eye washes'], ['Coast', 'Carolina tea'], ['Europe', 'Saturn’s tree']], SE, ['cahokia', 'creek', 'obx']),
        pg('MAP', 'All 7 files', 'op', [['Series', 'holly'], ['Files', '7'], ['Daily', 'new provisions'], ['Site', 'chooseyourdestiny.us'], ['Next', 'a new plant']], SE, ['nc'])],
 nextline='That’s holly. All 7 files are done.',
 text='Last file. Earthy Provisions, Episode 7: Holly and the body. Where holly sits on the old map of medical astrology, why the berries are poisonous, the caffeine in yaupon’s leaf and its cousins yerba mate and guayusa, and what is still made from holly today. History and lore only, not health advice. Only at Choose Your Destiny dot U.S\n#earthyprovisions #holly #yaupon #medicalastrology #herbalism #folklore',
 threads='Earthy Provisions, Episode 7: Holly and the body. Medical astrology, the berries, the leaf, and what’s made from it today. Only at Choose Your Destiny dot U.S #earthyprovisions #holly #herbalism',
 srcline='SOURCES · CULPEPER · LILLY 1647 · USDA NRCS · ASPCA · PALUMBO ET AL. 2009 · SARGENT 1891 (ART)',
 srcfull='Culpeper, The Complete Herbal (1653; 1814 ed.) · Lilly, Christian Astrology (1647) · USDA NRCS Plant Guide: Yaupon · ASPCA Animal Poison Control · Palumbo et al., "Ilex vomitoria Ait. (Yaupon)," Economic Botany 63 (2009) · Art after C. S. Sargent (1891) and O. W. Thomé (1885)')

C = E[EP]
DATE = C['date']; SD = DATE.replace('-', '')
OUTNAME = '%s-ep%d-holly' % (DATE, EP)
OUT = R0 + '/drops/' + OUTNAME
os.makedirs(OUT, exist_ok=True)
for f in ['cyd-qr-20261204.png', 'vic-doodle-20261204.png', 'cyd-wordmark-glow-20261201.png']:
    shutil.copy(R0 + '/pilot-turquoise-20261204/' + f, OUT)
IMGS = {}
for k in KEYS:
    im = Image.open(ART + 'holly-%s-cutout-20261214.png' % k); im.thumbnail((1400, 1400))
    IMGS[k] = 'holly-%s-20261214.webp' % k; im.save(OUT + '/' + IMGS[k], quality=88, method=6)

# ---- script -> sections -> chunks
md = open(R0 + '/plants/holly/' + C['script'], encoding='utf-8').read()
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
TAG = "Holly. One of the Earth's provisions."
CLOSE = secs[N - 1][1].replace(TAG, '').strip() or 'That’s all seven files on holly.'
t = 12.0
for c in CH:
    c.append(round(t, 2)); t += len(c[1]) / 14.5 + 0.6
MYTH_END = round(t + 0.6, 2)
TL = [[0, 12, 'title'], [12, MYTH_END, 'myth'], [MYTH_END, MYTH_END + 3, 'bump'], [MYTH_END + 3, MYTH_END + 6, 'promo1'], [MYTH_END + 6, MYTH_END + 16, 'end']]
TOTAL = TL[-1][1]
esc = lambda s: s.replace('&', '&amp;').replace('"', '&quot;').replace("'", '’')

EPV = dict(palette=['#1b2a24', '#4a6b55', '#9db39a'], matrix=['#3d2f22', '#5a4632'], show='EARTHY PROVISIONS', ep=EP, name=C['name'], file='HOLLY.TXT', kind='HERBS',
           titleLine='C:\\PROVISIONS> open holly.txt',
           fields=[['SPECIMEN', 'IL-001'], ['FAMILY', 'Aquifoliaceae'], ['GENUS', 'Ilex'], ['SPECIES', 'opaca · vomitoria'], ['HALE 1891', 'I. cassine'], ['SAYS', '“Christmas holly”']],
           vstat=['holly.txt', 'Sargent 1891 · Thomé 1885 · coloured', 'zoom 100%'],
           cmds=['VIEW', 'MAP', 'CULTURES', 'LORE', 'SHOP', 'SOURCES'],
           imgs=IMGS, pages=C['pages'], chunks=CH, places=PLACES,
           views={'se': [-98, -74, 24, 40], 'am': [-110, -34, -35, 45], 'eu': [-12, 28, 36, 62]},
           src=C['srcline'], bump=['HOLLY.', 'ONE OF THE EARTH’S PROVISIONS.'],
           promos=[{'t': 'WALLPAPER.EXE · chooseyourdestiny.us', 'kind': 'walls', 'img': ['wp-holly-spec-20261214.jpg', 'wp-holly-desk-20261214.jpg', 'wp-holly-phone-20261214.jpg'], 'h': 'Free holly wallpapers', 'sub': 'Desktop and phone'}],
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

R('<title>Earthy Provisions · Ep 1 · Turquoise 20261204</title>', '<title>Earthy Provisions · Holly Ep %d · %s %s</title>' % (EP, C['fname'], SD))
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
R("drawLoc('sw',['cer','tsoo','zuni'],t,null)", "drawLoc('se',[],t,null)")
R("(view==='world'?'WORLD VIEW · lat/long grid 15°':'SOUTHWEST · lat/long grid 1°')", "(view==='eu'?'EUROPE · lat/long grid 5°':view==='am'?'THE AMERICAS · lat/long grid 5°':'THE SOUTHEAST · lat/long grid 1°')")
R("setT((performance.now()-t0)/1000%66)", "setT((performance.now()-t0)/1000%V.total)")
R("const step=view==='world'?15:1;", "const step=(view==='am'||view==='eu')?5:1;")
R("s.slice(0,Math.floor((t-t0)*40))", "s.slice(0,Math.floor((t-t0)*26))")
R("$('spk').textContent='PROVISIONS · '+P.ptitle.toUpperCase();", "$('spk').textContent='HOLLY · '+P.ptitle.toUpperCase();")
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
PAGE = 'Earthy Provisions Holly Ep%d %s %s.html' % (EP, C['fname'], SD)
open(OUT + '/' + PAGE, 'w', encoding='utf-8').write(h)

# wallpapers (promo) + theme
W = R0 + '/wallpapers/'
for src, dst, size in [('holly-specimen-desktop-20261214.png', 'wp-holly-spec-20261214.jpg', (900, 506)),
                       ('earthy-provisions-desktop-desktop-20261206.png', 'wp-holly-desk-20261214.jpg', (900, 506)),
                       ('holly-specimen-phone-20261214.png', 'wp-holly-phone-20261214.jpg', (338, 600))]:
    Image.open(W + src).convert('RGB').resize(size).save(OUT + '/' + dst, quality=88)
shutil.copy(R0 + '/drops/2026-12-12-ep7/earthy-provisions-theme-loop-20261206.m4a', OUT)

# cover (standing rule: every post gets a cover)
cover = OUT + '/earthy-provisions-holly-ep%d-cover-%s.jpg' % (EP, SD)
subprocess.run(['python3', '/home/claude/chooseyourdestiny-/tools/earthy-gen/cover_template_20261206.py', ART + 'holly-%s-cutout-20261214.png' % C['cover'],
                'HOLLY.HRB', 'EP %d' % EP, C['fname'], LATIN[C['cover']], cover], check=True)

ytitle = 'Earthy Provisions · Holly Ep %d: %s' % (EP, C['fname'])
assert len(ytitle) <= 100
posts = f"""# Earthy Provisions · Holly · Episode {EP} posts
Holly {EP}/7 · {C['fname']} · {DATE} · airs 12:30 PM ET
Cover: earthy-provisions-holly-ep{EP}-cover-{SD}.jpg (videoThumbnailUrl on every video post)

## Text posts

**{EP} · Holly: {C['fname']}**
{C['text']}

**Threads:** {C['threads']}

**YouTube/TikTok title:** {ytitle}

First comment: Sources: {C['srcfull']}

---

## Voice script

One continuous narration in the regular Hack The Matrix voice. Keep a full breath (about 1 second) between paragraphs: the render tool cuts scenes on those pauses.

**{EP} · Holly: {C['fname']}**

{TITLE}

{MYTH}

{TAG}

Grab the free holly wallpapers.

{CLOSE}
"""
for line in [C['text']]:
    assert len(line) <= 500, len(line)
open(OUT + '/earthy-provisions-holly-ep%d-posts-%s.md' % (EP, SD), 'w', encoding='utf-8').write(posts)
open(OUT + '/CHOOSEBOT-holly-ep%d-%s.md' % (EP, SD), 'w', encoding='utf-8').write(f"""# For Choosebot: Earthy Provisions · Holly Ep {EP} · {C['fname']} ({DATE}) · render by 11 AM ET on air day (airs 12:30 PM)
Same as the Utah juniper episodes: voice the "## Voice script" (regular Hack The Matrix voice, 5 paragraphs, ~1 s breaths),
render with tools/zodiac_render_mp4.py "earthy-provisions/drops/{OUTNAME}" <voice.wav> <out.mp4>,
push to renders at earthy-provisions/{OUTNAME}/final/ as earthy-provisions-holly-ep{EP}-final-{SD}.mp4 + earthy-provisions-holly-ep{EP}-voice-{SD}.wav.
Music: only our own Earthy Provisions theme (in this folder). Do not post it to the socials. Claude schedules it.
""")
open(OUT + '/READY', 'w').write('')
print('drop ok', OUTNAME, 'chunks', len(CH), 'myth end', MYTH_END, 'total', TOTAL, 'post chars', len(C['text']))
