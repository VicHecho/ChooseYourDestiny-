import json, os
REPO = '/home/claude/chooseyourdestiny-'
CAP1 = ["SUN DECAN", "♑ I · ruled by ♃ Jupiter", "2 of Pentacles · Dec 21–30"]
AGR = "Agrippa, Three Books of Occult Philosophy (1533; Eng. 1651) Bk II ch. 33, 46"
LILLY = "Medical astrology · Lilly, Christian Astrology (1647)"
EPH = "Times: ephemeris, Eastern Time"
def cta(title, ep, sign, htm_day, htm_title, earthy, sub2="6 PM ET"):
    return {"kind": "cta", "kicker": "OUT TODAY", "title": title,
            "sub": [f"The Zodiac · {sign} Ep {ep}", sub2],
            "more": [f"Hack The Matrix · Day {htm_day}", htm_title, earthy], "button": "LINK IN BIO"}
days = {}

days['2026-12-21'] = {"slug": "the-sky-20261221", "date_label": "MON · DEC 21", "slides": [
 {"kind": "cover", "kicker": "TODAY · 3:50 PM ET", "glyph": "♑", "title": ["THE", "WINTER", "SOLSTICE"],
  "sub": ["☉ enters ♑ · the longest night"]},
 {"kind": "grid", "title": "TODAY'S SKY", "rows": [
  ["MOON", "☽ gibbous · ♉, then ♊ 5:27 PM", "about 91% lit · rises ~2:30 PM"],
  ["SUN DECAN", "♐ III, then ♑ I at 3:50 PM", "♑ I ruled by ♃ · 2 of Pentacles"],
  ["LUNAR MANSION", "5 of 28 · Alchatay", "from 3:30 AM"],
  ["DAY", "Monday · ☽ Moon", "feeling · home · the tides"],
  ["SUNSET", "~5:00 PM in Greenville NC", "the year's longest night"]]},
 {"kind": "text", "title": "THE EVENT", "head": "The Sun stands still and turns back north.",
  "body": ["At 3:50 PM ET the Sun enters Capricorn: the winter solstice, the shortest day and longest night of the year in the north.",
           "The Moon in Taurus squares Jupiter at 12:25 PM, enters Gemini at 5:27 PM and meets Uranus at 9:40 PM."],
  "source": EPH + " · solstice 20:50 UTC"},
 {"kind": "text", "title": "OLD BOOK LORE", "head": "Capricorn, the gate of the gods.",
  "body": ["The Roman writer Macrobius taught that souls come down into bodies through Cancer, the gate of men.",
           "They rise back to the heavens through Capricorn, the gate of the gods. The Sun walks through that gate today."],
  "quote": "the gate of the gods",
  "source": "Macrobius, Commentary on the Dream of Scipio I.12 (c. AD 430)"},
 {"kind": "text", "title": "THE BODY", "head": "From the throat to the arms; the Sun to the knees.",
  "body": ["The Moon leaves Taurus, the neck and throat, for Gemini, the shoulders, arms and hands.",
           "The Sun moves from Sagittarius, the thighs, to Capricorn, the knees: the joints that carry the climb."],
  "source": LILLY},
 cta(["THE LAST", "DEGREE"], 20, "Sagittarius", 21, "The Architect's Hand", "Earthy Provisions · Holly Ep 7")]}

days['2026-12-22'] = {"slug": "the-sky-20261222", "date_label": "TUE · DEC 22", "slides": [
 {"kind": "cover", "kicker": "TODAY · THE SEA-GOAT'S SEASON", "glyph": "♑", "title": ["CAPRICORN", "SEASON", "BEGINS"],
  "sub": ["☉ 0°44′ ♑ · full Moon tomorrow"]},
 {"kind": "grid", "title": "TODAY'S SKY", "rows": [
  ["MOON", "☽ gibbous in ♊ all day", "about 97% lit · rises ~3:25 PM"], CAP1,
  ["LUNAR MANSION", "6 of 28 · Alhanna", "Agrippa: 'little star of great light'"],
  ["DAY", "Tuesday · ♂ Mars", "drive · courage · cutting"],
  ["TOMORROW", "full Cold Supermoon", "8:28 PM ET · in ♋"]]},
 {"kind": "text", "title": "THE EVENT", "head": "Saturn's sign takes the Sun.",
  "body": ["Today is the Sun's first full day in Capricorn, the cardinal earth sign ruled by Saturn.",
           "At 6:46 AM ET the Moon in Gemini squares Mars in Virgo, on Mars's own day. She is nearly full: the Cold Moon peaks tomorrow night."],
  "source": EPH + " · Lilly, Christian Astrology (1647)"},
 {"kind": "text", "title": "OLD BOOK LORE", "head": "Agrippa's 6th mansion: \"the little star of great light.\"",
  "body": ["From 12:20 AM the Moon walks Alhanna. Agrippa says it helps hunting, sieges and the revenge of princes, but destroys harvests and hinders physicians.",
           "Its image, for love between two people: two figures embracing, sealed in white wax and perfumed with lignum aloes and amber."],
  "quote": "the little star of great light", "source": AGR},
 {"kind": "text", "title": "THE BODY", "head": "Gemini rules the shoulders, arms and hands.",
  "body": ["The Moon stays in Gemini all day: the shoulders, the arms, the hands.",
           "The Sun in Capricorn holds the knees. Stretch both before the cold sets in."],
  "source": LILLY},
 cta(["THE", "SEA-GOAT"], 1, "Capricorn", 22, "The Architecture of Love", "Earthy Provisions · Sardonyx begins")]}

days['2026-12-23'] = {"slug": "the-sky-20261223", "date_label": "WED · DEC 23", "slides": [
 {"kind": "cover", "kicker": "TONIGHT · 8:28 PM ET", "glyph": "☽", "title": ["THE COLD", "SUPER", "MOON"],
  "sub": ["full in ♋ · closest since 2018"]},
 {"kind": "grid", "title": "TODAY'S SKY", "rows": [
  ["MOON", "☽ full · ♊, then ♋ 4:58 PM", "rises ~4:31 PM · up all night"], CAP1,
  ["LUNAR MANSION", "7 of 28 · Aldimiach", "Agrippa: 'the arm of Gemini'"],
  ["DAY", "Wednesday · ☿ Mercury", "words · trade · travel"],
  ["ALSO", "☿ △ ♃ 12:54 PM", "Mercury trines Jupiter"]]},
 {"kind": "text", "title": "THE EVENT", "head": "The last full Moon of the year, and the closest.",
  "body": ["The Moon is full at 8:28 PM ET at 2° Cancer, her own sign, facing the Sun in Capricorn.",
           "She is closer than at any full Moon since January 2018, so she looks a little bigger and brighter. Look east at moonrise, about 4:30 PM."],
  "source": EPH + " · Farmers' Almanac · timeanddate"},
 {"kind": "text", "title": "OLD NAMES", "head": "The Moon Before Yule.",
  "body": ["The December full Moon is the Cold Moon. Old English folk called it the Moon Before Yule, and the Celts the Oak Moon.",
           "From 4:58 PM she walks Agrippa's 8th mansion, \"misty or cloudy,\" which he says causes love and friendship among travellers."],
  "quote": "misty or cloudy", "source": "Space.com / timeanddate (moon names) · " + AGR},
 {"kind": "text", "title": "THE BODY", "head": "Cancer rules the breast and stomach.",
  "body": ["The full Moon in Cancer falls on the breast, the stomach and the ribs: the house of nourishment.",
           "Cook something warm tonight and eat it under the Moon."],
  "source": LILLY},
 cta(["THE SKY"], 2, "Capricorn", 23, "The Unified Field", "Earthy Provisions · Sardonyx Ep 2")]}

days['2026-12-24'] = {"slug": "the-sky-20261224", "date_label": "THU · DEC 24", "slides": [
 {"kind": "cover", "kicker": "CHRISTMAS EVE · 7:09 PM ET", "glyph": "♀", "title": ["THE MOON", "TRINES", "VENUS"],
  "sub": ["☽ in ♋ △ ♀ in ♏ · water to water"]},
 {"kind": "grid", "title": "TODAY'S SKY", "rows": [
  ["MOON", "☽ waning in ♋, her own sign", "about 99% lit · rises ~5:46 PM"], CAP1,
  ["LUNAR MANSION", "8, then 9 at 1:07 PM", "Agrippa: 'the eye of the Lion'"],
  ["DAY", "Thursday · ♃ Jupiter", "growth · faith · generosity"],
  ["ALSO", "☽ ⚹ ♂ 6:36 AM · ☽ □ ♄ 5:39 AM", "an early start"]]},
 {"kind": "text", "title": "THE EVENT", "head": "A soft evening for the eve.",
  "body": ["At 7:09 PM ET the Moon in Cancer, at home in her own sign, trines Venus in Scorpio: water to water.",
           "Just past full, she rises about 5:46 PM, big and bright for the drive to the family."],
  "source": EPH + " · Lilly, Christian Astrology (1647)"},
 {"kind": "text", "title": "OLD BOOK LORE", "head": "Agrippa's 9th mansion: \"the eye of the Lion.\"",
  "body": ["From 1:07 PM the Moon walks Archaam. Agrippa says it hinders harvests and travellers and sows discord among men.",
           "Earlier, in the 8th mansion, his image for victory in war is an eagle with a man's face, sealed in tin and perfumed with brimstone."],
  "quote": "the eye of the Lion", "source": AGR},
 {"kind": "text", "title": "THE BODY", "head": "The breast and the stomach, again.",
  "body": ["The Moon stays in Cancer all day: the breast, the stomach, the house of the meal.",
           "It is a night for feasting, and the old astrologers would say: eat slowly."],
  "source": LILLY},
 cta(["SATURN'S", "METAL: LEAD"], 3, "Capricorn", 24, "The Love Imperative", "Earthy Provisions · Sardonyx Ep 3")]}

days['2026-12-25'] = {"slug": "the-sky-20261225", "date_label": "FRI · DEC 25", "slides": [
 {"kind": "cover", "kicker": "CHRISTMAS DAY", "glyph": "☉", "title": ["THE", "UNCONQUERED", "SUN"],
  "sub": ["☿ into ♑ · ☽ into ♌"]},
 {"kind": "grid", "title": "TODAY'S SKY", "rows": [
  ["MOON", "☽ waning · ♋, then ♌ 4:12 PM", "about 96% lit · rises ~7:04 PM"], CAP1,
  ["LUNAR MANSION", "10 of 28 · Algelioche", "Agrippa: 'the neck of Leo'"],
  ["DAY", "Friday · ♀ Venus", "love · art · harmony"],
  ["MERCURY", "☿ enters ♑ 1:19 PM", "plain words · long plans"]]},
 {"kind": "text", "title": "THE EVENT", "head": "Mercury and the Moon change signs.",
  "body": ["At 1:19 PM ET Mercury follows the Sun into Capricorn: plain words and long plans.",
           "At 4:12 PM the Moon enters Leo, the Sun's own sign, and trines Neptune at 6:51 PM."],
  "source": EPH},
 {"kind": "text", "title": "OLD BOOK LORE", "head": "The birthday of the Unconquered.",
  "body": ["A Roman calendar of the year 354, the Chronograph, marks December 25 as N·INVICTI: the birthday of Sol Invictus, the Unconquered Sun.",
           "The same book lists the birth of Christ on that day. Both mark the light returning after the solstice."],
  "quote": "N · INVICTI", "source": "Chronograph of 354 (Philocalian calendar)"},
 {"kind": "text", "title": "THE BODY", "head": "Leo rules the heart and the back.",
  "body": ["From 4:12 PM the Moon is in Leo, the Sun's sign: the heart, the spine, the back.",
           "The Moon in Agrippa's 10th mansion is good for love and benevolence. Merry Christmas."],
  "source": LILLY + " · " + AGR.split(' (')[0]},
 cta(["VOICES"], 4, "Capricorn", 25, "The Eternal Observer", "Earthy Provisions · Sardonyx Ep 4")]}

days['2026-12-26'] = {"slug": "the-sky-20261226", "date_label": "SAT · DEC 26", "slides": [
 {"kind": "cover", "kicker": "SATURN'S DAY · 5:15 AM ET", "glyph": "♄", "title": ["THE MOON", "TRINES", "SATURN"],
  "sub": ["☽ in ♌ △ ♄ in ♈ · fire to fire"]},
 {"kind": "grid", "title": "TODAY'S SKY", "rows": [
  ["MOON", "☽ waning gibbous in ♌", "about 91% lit · rises ~8:20 PM"], CAP1,
  ["LUNAR MANSION", "11 of 28 · Azobra", "Agrippa: 'the hair of the Lion's head'"],
  ["DAY", "Saturday · ♄ Saturn", "structure · patience · endings"],
  ["ALSO", "☿ □ ♆ 2:42 PM · ☽ □ ♀ 10:29 PM", "check the details twice"]]},
 {"kind": "text", "title": "THE EVENT", "head": "The Moon salutes Saturn on Saturn's day.",
  "body": ["At 5:15 AM ET the Moon in Leo trines Saturn in Aries, fire to fire, on Saturn's own day, with the Sun in Saturn's Capricorn.",
           "At 2:42 PM Mercury squares Neptune: reread before you send."],
  "source": EPH + " · Lilly, Christian Astrology (1647)"},
 {"kind": "text", "title": "OLD BOOK LORE", "head": "Agrippa's 11th mansion: \"the hair of the Lion's head.\"",
  "body": ["From 5:56 AM the Moon walks Azobra. Agrippa says it is good for voyages, gain by merchandise and the redeeming of captives.",
           "Its image, for fear, reverence and worship: a man riding a lion, holding a golden bracelet, perfumed with saffron."],
  "quote": "the hair of the Lion's head", "source": AGR},
 {"kind": "text", "title": "THE BODY", "head": "The heart and the spine.",
  "body": ["The Moon stays in Leo all day: the heart and the back.",
           "Saturn rules the bones. Sit up straight today."],
  "source": LILLY},
 cta(["EARTH AND", "THE CUBE"], 5, "Capricorn", 26, "The Eternity Engine", "Earthy Provisions · Sardonyx Ep 5")]}

days['2026-12-27'] = {"slug": "the-sky-20261227", "date_label": "SUN · DEC 27", "slides": [
 {"kind": "cover", "kicker": "TODAY · 11:38 AM ET", "glyph": "♃", "title": ["THE MOON", "MEETS", "JUPITER"],
  "sub": ["☽ ☌ ♃ ℞ · 26°40′ ♌"]},
 {"kind": "grid", "title": "TODAY'S SKY", "rows": [
  ["MOON", "☽ waning · ♌, then ♍ 5:13 PM", "about 83% lit · rises ~9:32 PM"], CAP1,
  ["LUNAR MANSION", "12 of 28 · Alzarpha", "Agrippa: 'the tail of Leo'"],
  ["DAY", "Sunday · ☉ Sun", "vitality · purpose · being seen"],
  ["BORN TODAY", "Johannes Kepler, 1571", "Sun in Capricorn"]]},
 {"kind": "text", "title": "THE EVENT", "head": "The Moon meets the great benefic.",
  "body": ["At 11:38 AM ET the Moon conjoins Jupiter at 26°40′ Leo. Jupiter is retrograde, so the luck turns inward: count what you already have.",
           "At 5:13 PM she enters Virgo and squares Uranus at 9:17 PM."],
  "source": EPH + " · Lilly, Christian Astrology (1647)"},
 {"kind": "text", "title": "OLD BOOK LORE", "head": "Agrippa's 12th mansion: \"the tail of Leo.\"",
  "body": ["From 2:55 AM the Moon walks Alzarpha. Agrippa says it brings prosperity to harvests and plantings and helps servants, captives and companions, but hinders sailors.",
           "In the 10th mansion his image for healing is a lion's head, sealed in gold and perfumed with amber."],
  "quote": "the tail of Leo", "source": AGR},
 {"kind": "text", "title": "THE BODY", "head": "From the heart to the belly.",
  "body": ["The Moon leaves Leo, the heart and back, for Virgo at 5:13 PM: the belly and the bowels.",
           "After the holiday feasts, Virgo asks for something simple."],
  "source": LILLY},
 cta(["KEPLER"], 6, "Capricorn", 27, "The Ecology of Help", "Earthy Provisions · Sardonyx Ep 6", "Legend · 6 PM ET")]}

for d, c in days.items():
    os.makedirs(f'{REPO}/the-sky/{d}', exist_ok=True)
    json.dump(c, open(f"{REPO}/the-sky/{d}/{c['slug']}.json", 'w'), ensure_ascii=False, indent=0)
print('wrote', len(days))
