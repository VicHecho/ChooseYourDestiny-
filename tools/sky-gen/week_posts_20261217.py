import os
REPO = '/home/claude/chooseyourdestiny-'
FC = "First comment: Today's sky on the blog → https://chooseyourdestiny.us/blogs/news · Daily shows → https://chooseyourdestiny.us"
P = {}
SAG = "The Zodiac Sagittarius theme, sag-theme-remix-20261201.m4a"
CAP = "The Zodiac Capricorn theme, cap-theme-20261222.m4a"
P['2026-12-21'] = dict(nice="Mon Dec 21, 2026", head="The winter solstice", n=6, dur="27 s", music=SAG,
 ig=["The winter solstice ♑",
     "At 3:50 PM ET the Sun enters Capricorn: the shortest day and the longest night. From here the light comes back.",
     "🚪 Macrobius called Capricorn \"the gate of the gods\"",
     "☽ The Moon squares Jupiter at 12:25 PM and enters Gemini at 5:27 PM"],
 cta="Tonight at 6 PM: The Zodiac Ep 20, The Last Degree. Link in bio.",
 tags="#wintersolstice #capricorn #astrology #solstice #occult #chooseyourdestiny",
 fb="The winter solstice: at 3:50 PM ET the Sun enters Capricorn, the shortest day and longest night of the year. The Roman writer Macrobius called Capricorn \"the gate of the gods,\" where souls rise back to the heavens. Swipe for today's sky.",
 th=["The winter solstice ♑", "3:50 PM ET: the Sun enters Capricorn. The longest night, and the light starts back."],
 tt="The winter solstice ♑ 3:50 PM ET. The longest night, then the light comes back. Swipe for \"the gate of the gods\" ➡️\n#wintersolstice #astrology #witchtok #occult",
 ytt="The Winter Solstice ♑ Dec 21 · Today's Sky",
 ytd="The Sun enters Capricorn at 3:50 PM ET (20:50 UTC): the winter solstice, the shortest day and longest night in the Northern Hemisphere. Macrobius (Commentary on the Dream of Scipio I.12) called Capricorn the gate of the gods. The Moon in Taurus squares Jupiter at 12:25 PM, enters Gemini at 5:27 PM and meets Uranus at 9:40 PM. Tonight: The Zodiac Ep 20, The Last Degree. chooseyourdestiny.us")
P['2026-12-22'] = dict(nice="Tue Dec 22, 2026", head="Capricorn season begins", n=6, dur="27 s", music=CAP,
 ig=["Capricorn season begins ♑",
     "The Sun's first full day in the sea-goat's sign, ruled by Saturn. At 6:46 AM ET the Moon in Gemini squares Mars, on Mars's own day.",
     "☽ The Moon walks Agrippa's 6th mansion, \"the little star of great light\"",
     "🌕 The Cold Supermoon peaks tomorrow, 8:28 PM ET"],
 cta="Tonight at 6 PM: The Zodiac · Capricorn Ep 1, The Sea-Goat. Link in bio.",
 tags="#capricorn #capricornseason #astrology #fullmoon #occult #chooseyourdestiny",
 fb="Capricorn season begins. Today is the Sun's first full day in the sea-goat's sign, ruled by Saturn. The nearly full Moon in Gemini squares Mars at 6:46 AM ET, and the Cold Supermoon peaks tomorrow at 8:28 PM. Swipe for today's sky.",
 th=["Capricorn season begins ♑", "The Sun's first full day in Saturn's sign. The Cold Supermoon peaks tomorrow, 8:28 PM ET."],
 tt="Capricorn season begins ♑ Full Cold Supermoon tomorrow at 8:28 PM ET. Swipe ➡️\n#capricorn #astrology #witchtok #occult",
 ytt="Capricorn Season Begins ♑ Dec 22 · Today's Sky",
 ytd="The Sun's first full day in Capricorn, the cardinal earth sign ruled by Saturn. The Moon in Gemini squares Mars in Virgo at 6:46 AM ET and walks Agrippa's 6th mansion, Alhanna, \"the little star of great light.\" The full Cold Supermoon peaks tomorrow at 8:28 PM ET. Tonight: The Zodiac · Capricorn Ep 1, The Sea-Goat. chooseyourdestiny.us")
P['2026-12-23'] = dict(nice="Wed Dec 23, 2026", head="The Cold Supermoon", n=6, dur="27 s", music=CAP,
 ig=["The Cold Supermoon tonight 🌕",
     "Full at 8:28 PM ET in Cancer, her own sign, and the closest full Moon since January 2018. Look east at moonrise, about 4:30 PM.",
     "🌲 Old English folk called it the Moon Before Yule",
     "☿ Mercury trines Jupiter at 12:54 PM"],
 cta="Tonight at 6 PM: The Zodiac · Capricorn Ep 2, The Sky. Link in bio.",
 tags="#fullmoon #coldmoon #supermoon #cancer #astrology #chooseyourdestiny",
 fb="The Cold Supermoon is full tonight at 8:28 PM ET, in Cancer, her own sign. It is the closest full Moon since January 2018, so look east at moonrise, about 4:30 PM. Old English folk called it the Moon Before Yule. Swipe for today's sky.",
 th=["The Cold Supermoon tonight 🌕", "Full at 8:28 PM ET in Cancer, the closest full Moon since January 2018. Look east at moonrise."],
 tt="The Cold Supermoon is full tonight at 8:28 PM ET 🌕 The closest since 2018. Swipe ➡️\n#fullmoon #supermoon #witchtok #astrology",
 ytt="The Cold Supermoon 🌕 Dec 23 · Today's Sky",
 ytd="The full Cold Moon peaks at 8:28 PM ET at 2°14′ Cancer, the closest full Moon since January 2018 (Farmers' Almanac, USNO times). Old English: the Moon Before Yule; Celtic: the Oak Moon. Mercury trines Jupiter at 12:54 PM; from 4:58 PM the Moon walks Agrippa's 8th mansion, \"misty or cloudy.\" Tonight: The Zodiac · Capricorn Ep 2, The Sky. chooseyourdestiny.us")
P['2026-12-24'] = dict(nice="Thu Dec 24, 2026", head="The Moon trines Venus", n=6, dur="27 s", music=CAP,
 ig=["Christmas Eve: the Moon trines Venus ☽♀",
     "At 7:09 PM ET the Moon in Cancer, at home in her own sign, trines Venus in Scorpio: water to water. Just past full, she rises about 5:46 PM.",
     "☽ From 1:07 PM she walks Agrippa's 9th mansion, \"the eye of the Lion\""],
 cta="Tonight at 6 PM: The Zodiac · Capricorn Ep 3, Saturn's Metal: Lead. Link in bio.",
 tags="#christmaseve #venus #moon #astrology #occult #chooseyourdestiny",
 fb="A soft Christmas Eve: at 7:09 PM ET the Moon in Cancer, her own sign, trines Venus in Scorpio. Just past full, she rises about 5:46 PM, big and bright. Swipe for today's sky.",
 th=["Christmas Eve: the Moon trines Venus ☽♀", "7:09 PM ET, water to water. She rises about 5:46 PM, just past full."],
 tt="Christmas Eve: the Moon trines Venus at 7:09 PM ET ☽♀ Swipe ➡️\n#christmaseve #astrology #witchtok #occult",
 ytt="Christmas Eve: The Moon Trines Venus ☽♀ Dec 24 · Today's Sky",
 ytd="The Moon in Cancer, her own sign, trines Venus in Scorpio at 7:09 PM ET, after a square to Saturn (5:39 AM) and a sextile to Mars (6:36 AM). From 1:07 PM she walks Agrippa's 9th mansion, Archaam, \"the eye of the Lion.\" Tonight: The Zodiac · Capricorn Ep 3, Saturn's Metal: Lead. chooseyourdestiny.us")
P['2026-12-25'] = dict(nice="Fri Dec 25, 2026", head="The Unconquered Sun", n=6, dur="27 s", music=CAP,
 ig=["Christmas Day: the Unconquered Sun ☉",
     "A Roman calendar of the year 354 marks today as the birthday of Sol Invictus, and lists the birth of Christ on the same day.",
     "☿ Mercury enters Capricorn at 1:19 PM ET",
     "☽ The Moon enters Leo, the Sun's sign, at 4:12 PM"],
 cta="Tonight at 6 PM: The Zodiac · Capricorn Ep 4, Voices. Merry Christmas. Link in bio.",
 tags="#christmas #wintersolstice #solinvictus #astrology #occult #chooseyourdestiny",
 fb="Merry Christmas. A Roman calendar of the year 354, the Chronograph, marks December 25 as the birthday of the Unconquered Sun and lists the birth of Christ on the same day. Mercury enters Capricorn at 1:19 PM ET and the Moon enters Leo at 4:12 PM. Swipe for today's sky.",
 th=["Christmas Day: the Unconquered Sun ☉", "The Chronograph of 354 marks Dec 25 as the birthday of Sol Invictus. Mercury enters Capricorn at 1:19 PM ET."],
 tt="Dec 25, the birthday of the Unconquered Sun ☉ Merry Christmas. Swipe ➡️\n#christmas #astrology #witchtok #history",
 ytt="Christmas Day: The Unconquered Sun ☉ Dec 25 · Today's Sky",
 ytd="The Chronograph of 354 marks December 25 as N·INVICTI, the birthday of Sol Invictus, and lists the birth of Christ on the same day. Mercury enters Capricorn at 1:19 PM ET; the Moon enters Leo at 4:12 PM and trines Neptune at 6:51 PM. Agrippa's 10th mansion, Algelioche, \"the neck of Leo.\" Tonight: The Zodiac · Capricorn Ep 4, Voices. chooseyourdestiny.us")
P['2026-12-26'] = dict(nice="Sat Dec 26, 2026", head="The Moon trines Saturn", n=6, dur="27 s", music=CAP,
 ig=["The Moon trines Saturn on Saturn's day ☽♄",
     "At 5:15 AM ET the Moon in Leo trines Saturn in Aries, fire to fire, with the Sun in Saturn's Capricorn. At 2:42 PM Mercury squares Neptune: reread before you send.",
     "☽ She walks Agrippa's 11th mansion, \"the hair of the Lion's head\""],
 cta="Tonight at 6 PM: The Zodiac · Capricorn Ep 5, Earth and the Cube. Link in bio.",
 tags="#saturn #astrology #leo #capricorn #occult #chooseyourdestiny",
 fb="On Saturn's own day the Moon in Leo trines Saturn in Aries at 5:15 AM ET, fire to fire. At 2:42 PM Mercury squares Neptune, so reread before you send. Swipe for today's sky.",
 th=["The Moon trines Saturn on Saturn's day ☽♄", "5:15 AM ET, fire to fire. Mercury squares Neptune at 2:42 PM: reread before you send."],
 tt="The Moon trines Saturn on Saturn's day ☽♄ Mercury squares Neptune at 2:42 PM ET. Swipe ➡️\n#saturn #astrology #witchtok #occult",
 ytt="The Moon Trines Saturn ☽♄ Dec 26 · Today's Sky",
 ytd="On Saturday, Saturn's day, the Moon in Leo trines Saturn in Aries at 5:15 AM ET. Mercury squares Neptune at 2:42 PM and the Moon squares Venus at 10:29 PM. From 5:56 AM she walks Agrippa's 11th mansion, Azobra, \"the hair of the Lion's head.\" Tonight: The Zodiac · Capricorn Ep 5, Earth and the Cube. chooseyourdestiny.us")
P['2026-12-27'] = dict(nice="Sun Dec 27, 2026", head="The Moon meets Jupiter", n=6, dur="27 s", music=CAP,
 ig=["The Moon meets Jupiter ☽♃",
     "At 11:38 AM ET the Moon conjoins Jupiter ℞ at 26°40′ Leo. With Jupiter retrograde, count what you already have. At 5:13 PM she enters Virgo.",
     "☽ She walks Agrippa's 12th mansion, \"the tail of Leo\"",
     "🔭 Johannes Kepler was born today in 1571"],
 cta="Tonight at 6 PM: The Zodiac · Capricorn Ep 6, Legend: Johannes Kepler. Link in bio.",
 tags="#jupiter #astrology #leo #kepler #occult #chooseyourdestiny",
 fb="The Moon meets Jupiter at 11:38 AM ET at 26° Leo. Jupiter is retrograde, so the luck turns inward: count what you already have. At 5:13 PM the Moon enters Virgo. Swipe for today's sky.",
 th=["The Moon meets Jupiter ☽♃", "11:38 AM ET at 26° Leo. Jupiter is retrograde: count what you already have."],
 tt="The Moon meets Jupiter at 11:38 AM ET ☽♃ Swipe for \"the tail of Leo\" ➡️\n#jupiter #astrology #witchtok #occult",
 ytt="The Moon Meets Jupiter ☽♃ Dec 27 · Today's Sky",
 ytd="The Moon conjoins Jupiter ℞ at 26°40′ Leo at 11:38 AM ET, then enters Virgo at 5:13 PM and squares Uranus at 9:17 PM. From 2:55 AM she walks Agrippa's 12th mansion, Alzarpha, \"the tail of Leo.\" Johannes Kepler was born on this day in 1571. Tonight: The Zodiac · Capricorn Ep 6, Legend: Johannes Kepler. chooseyourdestiny.us")

def build(d, p):
    slug = 'the-sky-' + d.replace('-', '')
    ig = '\n'.join(p['ig'] + ["Swipe for today's sky ➡️", p['cta'], p['tags']])
    reel = '\n'.join(p['ig'] + ["Today's sky in 30 seconds ✨", p['cta'], p['tags']])
    th = '\n'.join(p['th'] + ["Swipe for today's sky ➡️"])
    when = p.get('when', "9:30 AM ET carousels; 10:30 AM Reels + YouTube Short.")
    status = p.get('status', "DRAFT · waiting for Vic's approval (built Dec 17 by Claude). Nothing is scheduled.")
    md = f"""# THE SKY · Daily · {p['nice']} · {p['head']}
Slides: {slug}-01…{p['n']:02d}.png (1080x1350) · 9x16/*.jpg (TikTok photo mode) · {slug}-short.mp4 (YouTube Short, {p['dur']})
Proposed post time: {when} Also: website News blog + Discord.
{status}

## Instagram (carousel)
{ig}

## Facebook (no link in caption; link goes in the first comment)
{p['fb']}
{FC}

## Threads
{th}

## TikTok (photo mode)
{p['tt']}

## YouTube Short
Title: {p['ytt']}
Description: {p['ytd']}


## Music (Vic, Dec 11): carousel + Reel
- TikTok photo mode: post with tiktokData.autoAddMusic = true.
- Instagram Reel + Facebook Reel (about an hour after the carousel): {slug}-short.mp4 (music: {p['music']}), cover 9x16 slide 1 (9x16/{slug}-01-9x16.jpg).

### Instagram/Facebook Reel caption
{reel}
(Facebook: same text without hashtags; link https://chooseyourdestiny.us/blogs/news in the first comment.)

See the-sky/POSTING-the-sky-20261211.md for the full recipe.
"""
    open(f'{REPO}/the-sky/{d}/{slug}-posts.md', 'w').write(md)
    return len(ig), len(reel), len(th), len(p['fb']), len(p['ytt'])
for d, p in P.items():
    print(d, 'IG/Reel/Threads/FB/YTtitle chars:', build(d, p))
