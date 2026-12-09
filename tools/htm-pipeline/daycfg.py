# Shared config builder for HTM day N (from day N-1), used by days/dNN/config.py from Day 22 on.
# A day's config.py calls build(...) and does globals().update(...) so gen.py / verify.py see the usual names.
import json

BS = chr(92)
B0 = ('// ══ DAYBLOCK BEGIN 0 ══', '// ══ DAYBLOCK END 0 ══')
CODES = {d['day']: d for d in json.load(open('/home/claude/chooseyourdestiny-/shopify/book/codes-31.json'))}


def pages(day):
    return 6 * day - 1, 6 * day + 4


def build(day, prev, vault_word, title_pair, prev_title_pair, briefing, vault, expansion, glitch,
          date=None, prev_date=None, wall=None, out_name=None, prev_day=None):
    """date / prev_date: 'YYYY-MM-DD' of this day and the previous drop (default 2026-11-DD).
    wall: wallpaper path. out_name: folder under out/ (default dNN)."""
    """prev: dict with the previous day's names: vault_word, brief_comps, exp_comps, glitch_comps.
    briefing/vault/expansion/glitch: dicts with 'scenes' (list of (name, desc)); briefing/expansion 'comps'
    (the two day component names in the root), glitch 'comps' (5 names) and 'stills' (dict)."""
    P, D = (prev_day or (30 if day == 1 else day - 1)), day
    date = date or '2026-11-%02d' % D
    prev_date = prev_date or '2026-11-%02d' % P
    dt, pdt = date.replace('-', ''), prev_date.replace('-', '')
    p0, p1 = pages(P)
    n0, n1 = pages(D)
    cp, cn = CODES[P], CODES[D]
    C = {}
    C['PREV_DAY'], C['DAY'] = P, D
    C['DATE'], C['PREV_DATE'] = date, prev_date
    C['PREV_DIR'] = '/home/claude/chooseyourdestiny-/daily/' + prev_date
    C['OUT_DIR'] = '/home/claude/htm/pipeline/out/' + (out_name or 'd%02d' % D)
    C['WALLPAPER'] = wall or '/home/claude/htm/d%d/cyd-htm-day-%d.jpg' % (D, D)
    C['WALL_QUALITY'] = 80
    C['PAGES_PREV'] = 'day %d · pages %d–%d' % (P, p0, p1)
    C['PAGES_NEW'] = 'day %d · pages %d–%d' % (D, n0, n1)
    C['COMMON'] = [
        ('"day":%d}/*EDITMODE-END*/' % P, '"day":%d}/*EDITMODE-END*/' % D),
        ('const FP_DAY = "%d";' % P, 'const FP_DAY = "%d";' % D),
        ('const FP_PAGES = "day %d ' % P + BS + 'u00b7 pages %d' % p0 + BS + 'u2013%d";' % p1,
         'const FP_PAGES = "day %d ' % D + BS + 'u00b7 pages %d' % n0 + BS + 'u2013%d";' % n1),
        ('const FP_CODES = ["%s", "%s"];' % (cp['num'], cp['sec']), 'const FP_CODES = ["%s", "%s"];' % (cn['num'], cn['sec'])),
        ("const code = ['%s', '%s'];" % (cp['num'], cp['sec']), "const code = ['%s', '%s'];" % (cn['num'], cn['sec'])),
        ('GRID%d' % P, 'GRID%d' % D),
    ]
    q = lambda t: json.dumps(t) if "'" in t else repr(t)
    gt_old = '/*GTITLE*/[' + q(prev_title_pair[0]) + ', ' + q(prev_title_pair[1]) + ']'
    gt_new = '/*GTITLE*/[' + q(title_pair[0]) + ', ' + q(title_pair[1]) + ']'
    pb, pe, pg = prev['brief_comps'], prev['exp_comps'], prev['glitch_comps']
    C['VIDEOS'] = [
        {
            'src': 'HTM Day %d Wired Briefing %s.html' % (P, pdt),
            'out': 'HTM Day %d Wired Briefing %s.html' % (D, dt),
            'blocks': [B0 + ('briefing.jsx',)],
            'replace': [
                ('<title>HTM Day %d Wired Briefing</title>' % P, '<title>HTM Day %d Wired Briefing</title>' % D),
                ('data-src="htm-day-%d-briefing.jsx"' % P, 'data-src="htm-day-%d-briefing.jsx"' % D),
                ('WALL%d' % P, 'WALL%d' % D),
                ('<%s /><%s />' % tuple(pb), '<%s /><%s />' % tuple(briefing['comps'])),
                ('HTMDay%dBriefing' % P, 'HTMDay%dBriefing' % D),
            ],
            'scenes': briefing['scenes'],
        },
        {
            'src': 'HTM Vault Day %d %s %s.html' % (P, prev['vault_word'], pdt),
            'out': 'HTM Vault Day %d %s %s.html' % (D, vault_word, dt),
            'blocks': [B0 + ('vault.jsx',)],
            'replace': [
                ('<title>HTM Vault Day %d %s</title>' % (P, prev['vault_word']), '<title>HTM Vault Day %d %s</title>' % (D, vault_word)),
                ('data-src="htm-vault-%s-d%d.jsx"' % (prev['vault_word'].lower(), P), 'data-src="htm-vault-%s-d%d.jsx"' % (vault_word.lower(), D)),
                ('alt="Day %d wallpaper"' % P, 'alt="Day %d wallpaper"' % D),
                ('HTMVault%s%d' % (prev['vault_word'], P), 'HTMVault%s%d' % (vault_word, D)),
            ],
            'scenes': vault['scenes'],
        },
        {
            'src': 'HTM Day %d Wired Expansion %s.html' % (P, pdt),
            'out': 'HTM Day %d Wired Expansion %s.html' % (D, dt),
            'blocks': [B0 + ('expansion.jsx',)],
            'replace': [
                ('<title>HTM Day %d Wired Expansion</title>' % P, '<title>HTM Day %d Wired Expansion</title>' % D),
                ('<%s /><%s />' % tuple(pe), '<%s /><%s />' % tuple(expansion['comps'])),
                ('HTMDay%dExpansion' % P, 'HTMDay%dExpansion' % D),
            ],
            'scenes': expansion['scenes'],
        },
        {
            'src': 'HTM Day %d Wired Glitch %s.html' % (P, pdt),
            'out': 'HTM Day %d Wired Glitch %s.html' % (D, dt),
            'blocks': [B0 + ('glitch.jsx',)],
            'stills': glitch['stills'],
            'replace': [
                ('<title>HTM Day %d Wired Glitch</title>' % P, '<title>HTM Day %d Wired Glitch</title>' % D),
                ("typed(T, s + 0.9, 'day %d', 8)" % P, "typed(T, s + 0.9, 'day %d', 8)" % D),
                (gt_old, gt_new),
                (''.join('<%s />' % c for c in pg), ''.join('<%s />' % c for c in glitch['comps'])),
                ('HTMDay%dGlitch' % P, 'HTMDay%dGlitch' % D),
            ],
            'scenes': glitch['scenes'],
        },
    ]
    return C
