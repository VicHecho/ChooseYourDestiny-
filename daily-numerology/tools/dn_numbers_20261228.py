# Daily Numerology · day numbers, 2026-12-28.
# Builds one day's numbers: the date's Universal Day, Month and Year, and the book's two daily codes
# (shopify/book/codes-31.json) reduced the Pythagorean way. 11, 22 and 33 are kept as master numbers.
# Usage: python3 dn_numbers_20261228.py <repo> <YYYY-MM-DD>   -> prints the day's JSON
import sys, json, datetime

MASTER = {11, 22, 33}
MEANING = {
    1: ('NEW BEGINNINGS', 'will, independence, going first'),
    2: ('BALANCE', 'partnership, patience, cooperation'),
    3: ('EXPRESSION', 'joy, words, creativity'),
    4: ('FOUNDATION', 'structure, order, steady work'),
    5: ('CHANGE', 'freedom, movement, the unexpected'),
    6: ('CARE', 'home, responsibility, love'),
    7: ('INNER KNOWING', 'study, quiet, trusting what you sense'),
    8: ('POWER', 'results, money, authority'),
    9: ('COMPLETION', 'release, compassion, endings'),
    11: ('ILLUMINATION', 'intuition, inspiration, the inner voice'),
    22: ('MASTER BUILDER', 'big plans made real'),
    33: ('MASTER TEACHER', 'service, healing, guidance'),
}

def digits(s):
    return [int(c) for c in str(s) if c.isdigit()]

def reduce(n):
    """Return the chain of sums, e.g. 1845421 -> [25, 7]; stops at 1-9 or a master number."""
    chain = []
    while n > 9 and n not in MASTER:
        n = sum(digits(n)); chain.append(n)
    return chain or [n]

def day(repo, iso):
    d = datetime.date.fromisoformat(iso)
    codes = {c['day']: c for c in json.load(open(repo + '/shopify/book/codes-31.json'))}[d.day]
    date_digits = digits('%d%d%d' % (d.month, d.day, d.year))
    date_sum = sum(date_digits)
    uday = reduce(date_sum)[-1] if date_sum > 9 else date_sum
    uyear = reduce(sum(digits(d.year)))[-1]
    umonth = reduce(d.month + uyear)[-1] if d.month + uyear > 9 and d.month + uyear not in MASTER else d.month + uyear
    out = dict(date=iso, day=d.day, of=[31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][d.month - 1] + (1 if d.month == 2 and d.year % 4 == 0 else 0),
               weekday=d.strftime('%a').upper(), month_name=d.strftime('%b').upper(),
               date_digits=date_digits, date_sum=date_sum, universal_day=uday,
               universal_year=uyear, universal_month=umonth, module=codes['module'], codes=[])
    for key in ('num', 'sec'):
        code = codes[key]; s = sum(digits(code)); chain = reduce(s) if s > 9 else [s]
        root = chain[-1]
        out['codes'].append(dict(code=code, sum=s, root=root, chain=[s] + ([] if chain == [s] else chain),
                                 word=MEANING[root][0], keys=MEANING[root][1]))
    out['day_word'], out['day_keys'] = MEANING[uday]
    out['year_word'], out['year_keys'] = MEANING[uyear]
    return out

if __name__ == '__main__':
    print(json.dumps(day(sys.argv[1], sys.argv[2]), indent=1))
