# Daily Numerology · day files from the day's numbers + a short notes file, 2026-12-29.
# Writes, into <out_dir>: dn-dayNN-short-script-<yyyymmdd>.json, dn-dayNN-long-script-<yyyymmdd>.json,
# dn-dayNN-posts-<yyyymmdd>.md. All numbers (and the words the voice says for them) come from dn_numbers; only the
# day's own words come from notes.json, which the daily run writes from that day's book pages:
# {
#  "hook": "screen hook (<= 9 words)", "hook_voice": "the same hook as spoken (numbers in words)",
#  "read_line": "one plain sentence: what to do with today's numbers",
#  "book_line": "one short line from the day's pages, no matrix jargon", "module": "Foundation",
#  "anchor": "the sole of your right foot",          # the day's focus point from the Primary Hack
#  "sign": "BUILD IT<br>TODAY.",                     # 2-3 words for the sign-off card
#  "brief":     {"page": "PAGE 6 · METHOD A (DEEP)", "title": "...", "lines": ["...", "..."], "voice": "..."},
#  "primary":   {"page": "PAGE 6 · METHOD B (QUICK)", "title": "...", "lines": ["1  ...", "2  ..."], "voice": "..."},
#  "expansion": {"page": "PAGE 7 · ADVANCED EXPANSION", "title": "...", "lines": ["...", "..."], "voice": "..."},
#  "recap_last": "Anchor on the sole of your right foot."
# }
# Usage: python3 dn_day_build_20261229.py <repo> <YYYY-MM-DD> <notes.json> <out_dir>
import sys, os, json, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dn_numbers_20261228 import day as day_numbers, MASTER
REPO, ISO, NOTES, OUT = sys.argv[1:5]
N = day_numbers(REPO, ISO); nt = json.load(open(NOTES));
# Vic, Jan 1 2027: never "The book calls day N ..."; say "Day N is ...". Applied to every spoken and shown line of the notes.
import re as _re
def _fix(v):
    if isinstance(v, str): return _re.sub(r"\bThe book calls (day [\w-]+) ", lambda m: m.group(1)[0].upper() + m.group(1)[1:] + ' is ', v)
    if isinstance(v, list): return [_fix(x) for x in v]
    if isinstance(v, dict): return {k: _fix(x) for k, x in v.items()}
    return v
nt = _fix(nt); d = datetime.date.fromisoformat(ISO); ymd = d.strftime('%Y%m%d')
ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = {2: 'twenty', 3: 'thirty', 4: 'forty', 5: 'fifty', 6: 'sixty', 7: 'seventy', 8: 'eighty', 9: 'ninety'}
def w(n):
    if n < 20: return ONES[n]
    t, o = divmod(n, 10); return TENS[t] + ('' if o == 0 else '-' + ONES[o])
def W(n): s = w(n); return s[0].upper() + s[1:]
def a_an(n): return 'an' if w(n)[0] in 'aeiou' or n in (11, 18) else 'a'
digits = lambda s: ', '.join(ONES[int(c)] for c in str(s))
SAY = {1: 'new beginnings: will and going first', 2: 'balance: partnership and patience', 3: 'expression: joy, words and creativity',
       4: 'the foundation: structure and steady work', 5: 'change: freedom and movement', 6: 'care: home, responsibility and love',
       7: 'inner knowing: study, quiet and trusting what you sense', 8: 'power: results, money and authority',
       9: 'completion: release and compassion', 11: 'illumination: intuition and the inner voice',
       22: 'the master builder: big plans made real', 33: 'the master teacher: service and healing'}
def chain_say(total, chain):
    """'That's thirteen, and one plus three is four.' style phrase for a sum and its reduction chain."""
    steps = chain[1:] if chain and chain[0] == total else chain
    if total in MASTER: return "That's %s, a master number, so we keep it whole." % w(total)
    if total < 10: return "That's %s." % w(total)
    s = "That's %s" % w(total); prev = total
    for x in steps:
        parts = ' plus '.join(w(int(c)) for c in str(prev))
        s += ', and %s is %s' % (parts, w(x)) if x not in MASTER else ', and %s is %s, a master number, so we keep it whole' % (parts, w(x))
        prev = x
    return s + '.'
c1, c2 = N['codes']; ud = N['universal_day']
def code_chain(c): return [c['sum']] + ([] if c['root'] == c['sum'] else [c['root']]) if c['sum'] > 9 else [c['sum']]
mon = d.strftime('%b'); nd = N['day']
date_voice = "Welcome to Daily Numerology, day %s. Add up today's date: %s. %s %s is %s." % (w(nd), digits('%d%d%d' % (d.month, d.day, d.year)), chain_say(N['date_sum'], [N['date_sum']] + [x for x in [ud] if x != N['date_sum']]), W(ud), SAY[ud])
def red(c):
    if c['sum'] in MASTER: return "It adds up to %s, a master number." % w(c['sum'])
    if c['sum'] < 10: return "It adds up to %s." % w(c['sum'])
    return "It adds up to %s, and reduces to %s." % (w(c['sum']), w(c['root']))
short = {
 "show": "Daily Numerology", "date": ISO, "day": nd, "format": "Short, 1080x1920, 59 s, Holo Chrome",
 "screen": {"hook": nt['hook'], "read_big": "A %d day carrying %s %d and %s %d." % (ud, a_an(c1['root']), c1['root'], a_an(c2['root']), c2['root']),
            "read_line": nt['read_line'], "book_label": "THE BOOK · DAY %d · %s" % (nd, nt['module'].upper()), "book_line": nt['book_line'],
            "exercise": ["Focus on " + nt['anchor'], "See your result", "Hold the codes in your mind's eye, say them out loud or project them nearby"],
            "sign": nt['sign'], "anchor": nt['anchor']},
 "scenes": [
  {"id": "hook", "voice": nt['hook_voice']},
  {"id": "date", "voice": date_voice},
  {"id": "code1", "voice": "Today's first code: %s. %s %s is %s." % (digits(c1['code']), red(c1), W(c1['root']), c1['word'].lower())},
  {"id": "code2", "voice": "The second code: %s. %s %s is %s." % (digits(c2['code']), red(c2), W(c2['root']), c2['word'].lower())},
  {"id": "read", "voice": "%s %s day carrying %s %s and %s %s. %s" % ((a_an(ud)[0].upper() + a_an(ud)[1:]), w(ud), a_an(c1['root']), w(c1['root']), a_an(c2['root']), w(c2['root']), nt['read_line'])},
  {"id": "exercise", "voice": "Today's concentration exercise: focus on %s and see your result. Hold the codes in your mind's eye, say them out loud, or project them nearby." % nt['anchor']},
  {"id": "sign", "voice": "New numbers every day, at Choose Your Destiny dot U.S."},
  {"id": "promo", "voice": ""}]}
pages = '%d–%d' % (6 * nd - 1, 6 * nd + 1)
yr, um = N['universal_year'], N['universal_month']
seg = [
 {"id": "intro", "chapter": "Intro", "kind": "title", "head": "%s %02d · DAY %d" % (mon.upper(), nd, nd), "sub": nt['module'].upper(),
  "note": "FULL DAY · TODAY'S NUMBERS · BOOK PAGES %s · 3-MINUTE CONCENTRATION EXERCISE" % pages,
  "voice": "%s Welcome to Daily Numerology, day %s, the full day. We'll work out today's numbers, walk through the book's pages for day %s, and do a three-minute concentration exercise together." % (nt['hook_voice'], w(nd), w(nd))},
 {"id": "numbers", "chapter": "Today's numbers", "kind": "numbers", "title": "TODAY'S NUMBERS",
  "lines": ["DAY · %s = %s · %s" % (' + '.join(str(x) for x in N['date_digits']), ' → '.join(str(x) for x in ([N['date_sum']] + ([ud] if ud != N['date_sum'] else []))), N['day_word']),
            "YEAR · %s = %d · %s" % (' + '.join(str(d.year)), yr, ('MASTER YEAR OF ' if yr in MASTER else '') + N['year_word']),
            "MONTH · %s (%d) + %d = %s" % (d.strftime('%B').upper(), d.month, yr, ('%d' % (d.month + yr)) + ('' if d.month + yr == um else ' → %d' % um))],
  "voice": date_voice.split('. ', 1)[1] + " The year adds up to %s%s. And %s in %s %s year is %s %s month." % (w(yr), ', a master number, so we keep it whole' if yr in MASTER else '', d.strftime('%B'), a_an(yr), w(yr), a_an(um), w(um))},
 {"id": "codes", "chapter": "Today's codes", "kind": "codes", "title": "TODAY'S TWO CODES",
  "lines": ["CODE 1 · %s · %s · %s" % (c1['code'], ' → '.join(str(x) for x in code_chain(c1)), c1['word']), "CODE 2 · %s · %s · %s" % (c2['code'], ' → '.join(str(x) for x in code_chain(c2)), c2['word'])],
  "voice": "Now today's two codes. These number codes come from a concentration technique made popular in Russia a few decades ago. The first: %s. %s %s is %s. The second: %s. %s %s is %s." % (digits(c1['code']), red(c1), W(c1['root']), SAY[c1['root']], digits(c2['code']), red(c2), W(c2['root']), SAY[c2['root']])},
 dict(nt['brief'], id='brief', chapter='The book: the brief', kind='page'),
 dict(nt['primary'], id='primary', chapter="The book: today's method", kind='steps'),
 {"id": "exercise", "chapter": "Today's exercise", "kind": "exercise", "seconds": 180, "title": "TODAY'S CONCENTRATION EXERCISE · DO IT WITH ME",
  "cues": [
   {"at": 0, "text": "Begin. Bring your attention to %s, and let it rest there. Hold the first code: %s. Its number is %s, %s." % (nt['anchor'], digits(c1['code']), w(c1['root']), c1['word'].lower())},
   {"at": 60, "text": "One minute. Keep your focus on %s, and see your result in your mind's eye. Hold the code in your mind's eye, say it out loud, or project it nearby." % nt['anchor']},
   {"at": 120, "text": "Two minutes. Switch to the second code: %s. Its number is %s, %s. See your result already done." % (digits(c2['code']), w(c2['root']), c2['word'].lower())},
   {"at": 165, "text": "Fifteen seconds. Make your wish."},
   {"at": 178, "text": "Release."}],
  "steps": ["0:00 – 2:00 · CODE 1 · %s → %d · focus on %s, see your result" % (c1['code'], c1['root'], nt['anchor']), "2:00 – 3:00 · CODE 2 · %s → %d · see it already done" % (c2['code'], c2['root'])]},
 dict(nt['expansion'], id='expansion', chapter='The book: expansion', kind='page'),
 {"id": "recap", "chapter": "Recap", "kind": "recap", "title": "DAY %d · RECAP" % nd,
  "lines": ["Today is %s %d: %s." % (a_an(ud), ud, N['day_word'].lower()), "Code 1 → %d: %s." % (c1['root'], c1['word'].lower()), "Code 2 → %d: %s." % (c2['root'], c2['word'].lower()), nt['recap_last']],
  "voice": "Quick recap. Today is %s %s: %s. The first code reduces to %s, %s. The second reduces to %s, %s. %s" % (a_an(ud), w(ud), N['day_word'].lower(), w(c1['root']), c1['word'].lower(), w(c2['root']), c2['word'].lower(), nt['recap_last'])},
 {"id": "outro", "chapter": "Outro", "kind": "outro", "lines": ["New numbers every day: chooseyourdestiny.us", "Sardonyx · $24.99 · in the shop now", "The Metaphysical Dayplanner · $3.33 a month", "The Zodiac · every sign, free"],
  "voice": "That's day %s. New numbers every day at Choose Your Destiny dot U.S. Sardonyx stones are in the shop now. Plan your days with The Metaphysical Dayplanner. And explore every sign in our new interactive Zodiac experience." % w(nd)}]
long = {"show": "Daily Numerology", "date": ISO, "day": nd, "module": nt['module'], "pages": pages, "primary": c1['code'], "secondary": c2['code'],
        "numbers": {"date_sum": N['date_sum'], "universal_day": ud, "universal_year": yr, "universal_month": um, "primary_chain": code_chain(c1), "secondary_chain": code_chain(c2)},
        "segments": seg}
plus = '+'.join(str(x) for x in N['date_digits'])
cap = ("%s Day %d of Daily Numerology: %s = %d → %d, %s. Today's codes: %s adds to %d → %d (%s), and %s adds to %d → %d (%s). %s "
       "Today's concentration exercise: focus on %s, see your result, and hold the codes in your mind's eye, say them out loud or project them nearby. "
       "New numbers every day at Choose Your Destiny dot U.S. #numerology #dailynumerology #2027") % (
       nt['hook'], nd, plus, N['date_sum'], ud, N['day_word'].lower(), c1['code'], c1['sum'], c1['root'], c1['word'].lower(), c2['code'], c2['sum'], c2['root'], c2['word'].lower(), nt['read_line'], nt['anchor'])
if len(cap) > 500:  # drop the exercise sentence if needed
    cap = cap.replace("Today's concentration exercise: focus on %s, see your result, and hold the codes in your mind's eye, say them out loud or project them nearby. " % nt['anchor'], '')
assert len(cap) <= 500, 'caption too long (%d): shorten hook or read_line' % len(cap)
title = "Daily Numerology · %s %d, %d: %s %s Day" % (mon, nd, d.year, a_an(ud).capitalize(), ud)
posts = f"""# Daily Numerology · Day {nd} · {d.strftime('%a %b')} {nd}, {d.year}

Numbers (daily-numerology/tools/dn_numbers_20261228.py): date {plus} = {N['date_sum']} → {ud} ({N['day_word'].title()}); year {d.year} = {yr}; {d.strftime('%B')} = {um}.
Codes (shopify/book/codes-31.json): {c1['code']} → {' → '.join(str(x) for x in code_chain(c1))} ({c1['word'].title()}) · {c2['code']} → {' → '.join(str(x) for x in code_chain(c2))} ({c2['word'].title()}). Book pages {pages}, module "{nt['module']}".

## Short · YouTube Short, Instagram Reel + TikTok, Facebook Reel, Threads (8:00 AM ET)

**Text post ({len(cap)} characters):**
{cap}

**Threads:** {nt['hook']} Today's codes reduce to {c1['root']} and {c2['root']}. {nt['read_line']} #dailynumerology

**YouTube/TikTok title:** {title}

**Facebook:** the text post without hashtags; https://chooseyourdestiny.us in the first comment.

## Full Day · YouTube + Facebook, regular 16:9 video (8:30 PM ET)

**Title:** Daily Numerology · Day {nd} ({mon} {nd}, {d.year}): {nt['module']} (Full Day)

**Caption:**
Day {nd} of Daily Numerology, {mon} {nd}, {d.year}: today's numbers ({a_an(ud)} {ud} day in {a_an(yr)} {yr} year), today's two codes worked out ({c1['root']} and {c2['root']}), book pages {pages}, and a 3-minute concentration exercise done together in real time. New numbers every day at chooseyourdestiny.us
"""
os.makedirs(OUT, exist_ok=True)
for name, obj in (('short-script', short), ('long-script', long)):
    json.dump(obj, open(os.path.join(OUT, 'dn-day%02d-%s-%s.json' % (nd, name, ymd)), 'w'), indent=1, ensure_ascii=False)
open(os.path.join(OUT, 'dn-day%02d-posts-%s.md' % (nd, ymd)), 'w').write(posts)
print('ok', OUT, 'caption', len(cap))
