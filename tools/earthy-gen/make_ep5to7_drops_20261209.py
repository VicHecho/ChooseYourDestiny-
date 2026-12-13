"""Writes the Ep 5, 6, 7 drop builders (Utah juniper) from the Ep 4 one (2026-12-09)."""
import re
base = open('tools/earthy-gen/ep4_drop_20261209.py').read()


def mk(ep, date, script, nsec, name, fname, pages, places, srcline, srcfull, posts_text, title, nextline, stop, shortdate):
    s = base

    def R(a, b):
        nonlocal s
        assert a in s, (ep, a[:60]); s = s.replace(a, b, 1)
    R("Ep4 Utah Juniper Colorado Plateau\" episode page", "Ep%d Utah Juniper %s\" episode page" % (ep, fname))
    R("DATE = '2026-12-09'", "DATE = '%s'" % date)
    R("OUTNAME = '2026-12-09-ep4'", "OUTNAME = '%s-ep%d'" % (date, ep))
    R("ep4-colorado-plateau-script-20261209.md", script)
    R("assert len(secs) == 7, secs", "assert len(secs) == %d, secs" % nsec)
    R("mids = secs[1:6]", "mids = secs[1:%d]" % (nsec - 1))
    R("CLOSE = secs[6][1]", "CLOSE = secs[%d][1]" % (nsec - 1))
    a = s.index("PAGES = ["); b = s.index("PLACES = {")
    s = s[:a] + "PAGES = [\n" + ",\n".join(" " + p for p in pages) + ",\n]\n" + s[b:]
    R("'ozark': [36.60, -92.80, 'OZARKS']}", "'ozark': [36.60, -92.80, 'OZARKS'], " + places + "}")
    s = re.sub(r"SRCLINE = '[^']*'", lambda m: "SRCLINE = '%s'" % srcline, s)
    R("ep=4, name='CANYONS'", "ep=%d, name='%s'" % (ep, name))
    R("'am': [-125, -84, 12, 45]}", "'am': [-125, -84, 12, 45], 'eu': [-12, 28, 36, 62]}")
    R("(view==='am'?'NORTH AMERICA · lat/long grid 5°':'COLORADO PLATEAU · grid 1°')",
      "(view==='eu'?'EUROPE · lat/long grid 5°':view==='am'?'NORTH AMERICA · lat/long grid 5°':'COLORADO PLATEAU · GREAT BASIN · grid 1°')")
    R("const step=view==='am'?5:1;", "const step=(view==='am'||view==='eu')?5:1;")
    R("endSub='We’re just collecting the sources. Next time: Episode 5, Daily life.'", "endSub='%s'" % nextline)
    s = re.sub(r"<p><b>Sources:</b>.*?</p><p><b>Stop code:</b> TRACKS_SWEPT</p>",
               lambda m: "<p><b>Sources:</b> %s</p><p><b>Stop code:</b> %s</p>" % (srcfull.replace('&', '&amp;').replace('"', '&quot;').replace("'", '’'), stop), s, flags=re.S)
    R("Earthy Provisions · Ep 4 · Utah Juniper · Colorado Plateau 20261209", "Earthy Provisions · Ep %d · Utah Juniper · %s %s" % (ep, title, shortdate))
    R("/Earthy Provisions Ep4 Utah Juniper Colorado Plateau 20261209.html", "/Earthy Provisions Ep%d Utah Juniper %s %s.html" % (ep, fname, shortdate))
    a = s.index('SRC_FULL = '); b = s.index('\n', a)
    s = s[:a] + 'SRC_FULL = %r' % srcfull + s[b:]
    a = s.index('posts = f"""'); b = s.index('"""\n', a + 12) + 4
    s = s[:a] + 'posts = f"""' + posts_text + '"""\n' + s[b:]
    s = s.replace('earthy-provisions-ep4-posts-20261209.md', 'earthy-provisions-ep%d-posts-%s.md' % (ep, shortdate))
    s = s.replace('CHOOSEBOT-ep4-20261209.md', 'CHOOSEBOT-ep%d-%s.md' % (ep, shortdate))
    s = s.replace('# For Choosebot: Earthy Provisions Ep 4 · Colorado Plateau', '# For Choosebot: Earthy Provisions Ep %d · %s' % (ep, title))
    s = s.replace('render now, airs TODAY', 'render by 11 AM ET on air day (airs 12:30 PM)').replace('Same as Eps 0–3', 'Same as Eps 0–4')
    s = s.replace('earthy-provisions-ep4-final-20261209.mp4 + earthy-provisions-ep4-voice-20261209.wav',
                  'earthy-provisions-ep%d-final-%s.mp4 + earthy-provisions-ep%d-voice-%s.wav' % (ep, shortdate, ep, shortdate))
    open('tools/earthy-gen/ep%d_drop_%s.py' % (ep, shortdate), 'w').write(s)


def posts(ep, title, text, threads, ytitle):
    return f"""# Earthy Provisions · Episode {ep} posts
Utah Juniper {ep}/7 · {title} · {{DATE}}

## Text posts

**1 · Utah Juniper: {title}**
{text}

**Threads:** {threads}

**YouTube/TikTok title:** {ytitle}

First comment: Sources: {{SRC_FULL}}

---

## Voice script

One continuous narration in the regular Hack The Matrix voice. Keep a full breath (about 1 second) between paragraphs: the render tool cuts scenes on those pauses.

**1 · Utah Juniper: {title}**

{{TITLE}}

{{MYTH}}

Utah juniper. One of the Earth's provisions.

Grab the free Utah juniper wallpapers.

{{CLOSE}}
"""


PL = "'betatakin': [36.68, -110.53, 'BETATAKIN'], 'lowc': [52.16, 4.49, 'LEIDEN'], 'london': [51.51, -0.13, 'LONDON'], 'highlands': [57.12, -4.71, 'HIGHLANDS'], 'europe': [48.5, 9.0, 'EUROPE']"

S5 = "NPS / Navajo National Monument, Betatakin juniper marker · McHenry, Grand Canyon Nature Notes (NPS, 1934) · Spier, Havasupai Ethnography (1928) · Weber & Seaman, Havasupai Habitat (1985) · NPS Canyonlands, \"The Indomitable Juniper\" · NPR/KJZZ, \"To Get Calcium, Navajos Burn Juniper Branches\" (2017) · Universiteit Leiden, \"The dubious Leiden roots of genever and gin\" (2016) · KJV Job 30:4 · Art after C. S. Sargent (1905)"
P5 = ["dict(cmd='VIEW', ptitle='Every day', img='branch', rows=[['Episode', '5 of 7'], ['Plant', 'Utah juniper'], ['Theme', 'daily life'], ['Region', 'Colorado Plateau'], ['Uses', 'fire · shelter · food']], view='sw', pts=[])",
      "dict(cmd='CULTURES', ptitle='Fire', img='branch', rows=[['Betatakin', 'juniper fire drills'], ['Tinder', 'shredded bark'], ['Slow match', 'smouldering bark rope'], ['Carried by', 'Havasupai · Navajo · Yavapai'], ['Lasts', 'for hours']], view='sw', pts=['betatakin', 'havasu', 'dine'])",
      "dict(cmd='CULTURES', ptitle='Shelter', img='branch', rows=[['Betatakin', 'juniper roof beams'], ['Pit houses', 'bark and earth roofs'], ['Diné', 'juniper-log hogans'], ['Ranchers', 'posts and shingles'], ['Bark', 'diapers, sandals, rope']], view='sw', pts=['betatakin', 'dine'])",
      "dict(cmd='LORE', ptitle='Food', img='cones', rows=[['Hano', 'pan-heated berries'], ['Gum', 'chewed like candy'], ['Havasupai', 'berries, berry cakes'], ['Diné', 'ash in blue corn mush'], ['Begay 2017', '1 g ash ≈ glass of milk']], view='sw', pts=['hano', 'havasu', 'dine'])",
      "dict(cmd='LORE', ptitle='Ghost beads', img='cones', rows=[['Seeds', 'hollowed by animals'], ['Strung by', 'Navajo artists'], ['Worn', 'against bad dreams'], ['Also', 'against evil spirits'], ['From', 'what was left behind']], view='sw', pts=['dine'])",
      "dict(cmd='MAP', ptitle='The juniper drink', img='cones', rows=[['Genever', 'Dutch juniper spirit'], ['First sold', 'as medicine'], ['Soldiers', '“Dutch courage”'], ['Became', 'gin'], ['Prohibition', 'bathtub gin']], view='eu', pts=['lowc', 'london'])",
      "dict(cmd='LORE', ptitle='Job 30:4', img='branch', rows=[['Bible', 'King James'], ['Verse', 'Job 30:4'], ['Says', '“juniper roots”'], ['Hebrew', 'rotem'], ['Really', 'desert broom']], view='am', pts=['dine'])",
      "dict(cmd='MAP', ptitle='Next: The Sun', img='cones', rows=[['Ep 6', 'juniper and the stars'], ['Ruler', 'the Sun'], ['Element', 'fire'], ['Gathered', 'Sunday at sunrise'], ['Tradition', 'European']], view='eu', pts=['highlands'])"]
mk(5, '2026-12-10', 'ep5-daily-life-script-20261210.md', 8, 'DAILY LIFE', 'Daily Life', P5, PL,
   'SOURCES · NPS · McHENRY 1934 · SPIER 1928 · BEGAY 2017 (NPR) · LEIDEN UNIV. · KJV · SARGENT 1905 (ART)', S5,
   posts(5, 'Daily Life', 'Medicine and ceremony are only half the story. Earthy Provisions, Episode 5: Utah Juniper in daily life. Fire drills and slow matches, juniper roof beams and hogans, bark diapers and sandals, Hopi-mesa berry treats, Diné juniper ash in blue corn mush, ghost beads, and how a Dutch juniper spirit became gin. Next time: juniper and the Sun. Only at Choose Your Destiny dot U.S\n#earthyprovisions #utahjuniper #juniper #ethnobotany #folklore #gin',
         'Earthy Provisions, Episode 5: Utah Juniper in daily life. Fire, shelter, food, ghost beads and gin. Only at Choose Your Destiny dot U.S #earthyprovisions #utahjuniper #ethnobotany',
         'Earthy Provisions · Ep 5: Utah Juniper, Daily Life'),
   'Daily Life', 'We’re just collecting the sources. Next time: Episode 6, The Sun.', 'GHOST_BEADS', '20261210')

S6 = "Culpeper, The Complete Herbal (1814 ed., Juniper Bush) · Cunningham, Encyclopedia of Magical Herbs · Tobyn, \"Dr Reason and Dr Experience: Culpeper's assignation of planetary rulers\" (UCLan) · Stewart, The Popular Superstitions and Festive Amusements of the Highlanders of Scotland (1823) · McNeill, The Silver Bough · Art after C. S. Sargent (1905)"
P6 = ["dict(cmd='VIEW', ptitle='The brightest planet', img='branch', rows=[['Episode', '6 of 7'], ['Plant', 'Utah juniper'], ['Theme', 'astrology'], ['Tradition', 'European'], ['Ruler', '☉ the Sun']], view='eu', pts=[])",
      "dict(cmd='LORE', ptitle='The old system', img='branch', rows=[['Every herb', 'a ruling planet'], ['♄ Saturn', 'cold, slow, binding'], ['♂ Mars', 'thorns and heat'], ['♀ Venus', 'softens, soothes'], ['Written', '1600s England']], view='eu', pts=['london'])",
      "dict(cmd='LORE', ptitle='The Sun’s shrub', img='cones', rows=[['Ruler', '☉ the Sun'], ['Element', 'fire'], ['Status', 'most useful shrub'], ['So common', 'nobody described it'], ['Used in', 'almost everything']], view='eu', pts=['europe'])",
      "dict(cmd='LORE', ptitle='Why the Sun', img='branch', rows=[['Temper', 'hot III · dry'], ['Evergreen', 'green all winter'], ['Scent', 'fills a room'], ['Berries', 'warm the body'], ['Used for', 'protection · purifying']], view='eu', pts=['europe'])",
      "dict(cmd='LORE', ptitle='Timing', img='cones', rows=[['Rule', 'gather in its planet’s hour'], ['Planet', 'strong in the sky'], ['Day', '☉ Sunday'], ['Hour', 'the Sun’s hour'], ['So', 'Sunday at sunrise']], view='eu', pts=['europe'])",
      "dict(cmd='MAP', ptitle='Saining', img='branch', rows=[['Where', 'Scottish Highlands'], ['When', 'Hogmanay'], ['How', 'juniper burned indoors'], ['Then', 'doors thrown open'], ['Meaning', 'blessing the house']], view='eu', pts=['highlands'])",
      "dict(cmd='MAP', ptitle='Next: The Body', img='cones', rows=[['Ep 7', 'the last file'], ['Uses', 'as medicine'], ['Map', 'medical astrology'], ['Today', 'what’s made from it'], ['Then', 'all 7 files together']], view='eu', pts=['europe'])"]
mk(6, '2026-12-11', 'ep6-astrology-script-20261211.md', 7, 'THE SUN', 'The Sun', P6, PL,
   'SOURCES · CULPEPER (1814 ED.) · CUNNINGHAM · TOBYN · STEWART 1823 · McNEILL · SARGENT 1905 (ART)', S6,
   posts(6, 'The Sun', 'Every plant in the old herbals answers to a planet. Juniper answers to the brightest one. Earthy Provisions, Episode 6: Utah Juniper and the Sun. Why juniper is a solar herb of fire, what it is typically used for in magical herbalism, when to gather it, and the Highland Hogmanay "saining" with burning juniper. Next time, the last file: juniper and the body. Only at Choose Your Destiny dot U.S\n#earthyprovisions #utahjuniper #juniper #astrology #herbalism #folklore',
         'Earthy Provisions, Episode 6: Utah Juniper and the Sun. The solar shrub of fire, and the Hogmanay saining. Only at Choose Your Destiny dot U.S #earthyprovisions #utahjuniper #astrology',
         'Earthy Provisions · Ep 6: Utah Juniper, The Sun'),
   'The Sun', 'We’re just collecting the sources. Next time: Episode 7, The Body.', 'SOLAR_SHRUB', '20261211')

S7 = "Culpeper, The Complete Herbal (1814 ed., Juniper Bush and planetary rules) · European Medicines Agency, EU herbal monograph on juniper berry (Juniperus communis, galbulus) · German Commission E monograph (juniper berry) · Ellingwood, American Materia Medica (oil of juniper, oil of cade) · Lilly, Christian Astrology (1647) · Art after C. S. Sargent (1905)"
P7 = ["dict(cmd='VIEW', ptitle='The body', img='branch', rows=[['Episode', '7 of 7'], ['Plant', 'Utah juniper'], ['Theme', 'the body'], ['Tradition', 'European'], ['Cousin', 'J. communis']], view='eu', pts=[])",
      "dict(cmd='LORE', ptitle='The old uses', img='cones', rows=[['Digestion', 'warming, eases wind'], ['Waterworks', 'helps pass water'], ['Old lists', 'poisons, plague'], ['Also', 'coughs, cramps'], ['Childbirth', 'a safe delivery']], view='eu', pts=['europe'])",
      "dict(cmd='LORE', ptitle='Outside the body', img='branch', rows=[['Ash lye', 'baths for itch'], ['Ash', 'rubbed on gums'], ['For', 'scurvy'], ['Smoke', 'sickroom air'], ['Echoes', 'Nevada · Highlands']], view='eu', pts=['europe'])",
      "dict(cmd='LORE', ptitle='Medical astrology', img='cones', rows=[['☉ Sun rules', 'heart · eyes · vitality'], ['Said to', 'help memory, sight'], ['Gout', 'and sciatica'], ['♐ rules', 'hips · thighs'], ['Sun now', 'in Sagittarius']], view='eu', pts=['europe'])",
      "dict(cmd='SHOP', ptitle='Still made today', img='branch', rows=[['Flavor', 'gin · sauerkraut'], ['Berry oil', 'perfume · cosmetics'], ['EU', 'traditional herbal medicine'], ['For', 'indigestion, bloating'], ['Oil of cade', 'prickly juniper tar']], view='eu', pts=['europe'])",
      "dict(cmd='MAP', ptitle='Where the roads meet', img='cones', rows=[['Nevada', 'fumes after sickness'], ['Highlands', 'New Year smoke'], ['Plateau', 'cradles and graves'], ['Herbals', 'the Sun’s shrub'], ['One tree', 'clean · protect · strengthen']], view='am', pts=['paiute', 'dine', 'havasu'])",
      "dict(cmd='MAP', ptitle='All 7 files', img='branch', rows=[['Series', 'Utah juniper'], ['Files', '7'], ['Long-form', 'on YouTube'], ['Daily', 'new provisions'], ['Site', 'chooseyourdestiny.us']], view='sw', pts=['utah'])"]
mk(7, '2026-12-12', 'ep7-medical-astrology-script-20261212.md', 7, 'THE BODY', 'The Body', P7, PL,
   'SOURCES · CULPEPER (1814 ED.) · EMA HERBAL MONOGRAPH · COMMISSION E · ELLINGWOOD · LILLY 1647 · SARGENT 1905 (ART)', S7,
   posts(7, 'The Body', 'Last file. Earthy Provisions, Episode 7: Utah Juniper and the body. What juniper was historically used for, where it sits on the old map of medical astrology, and what is still made from it today: gin, berry oil, a registered traditional herbal medicine in Europe, and oil of cade. All seven files are now together on our YouTube channel. Only at Choose Your Destiny dot U.S\n#earthyprovisions #utahjuniper #juniper #herbalism #medicalastrology #folklore',
         'Earthy Provisions, Episode 7: Utah Juniper and the body. Old uses, medical astrology, and what is still made from it. Only at Choose Your Destiny dot U.S #earthyprovisions #utahjuniper #herbalism',
         'Earthy Provisions · Ep 7: Utah Juniper, The Body'),
   'The Body', 'That’s Utah juniper. All 7 files together on YouTube.', 'ONE_TREE', '20261212')
print('tools written')
