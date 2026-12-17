#!/usr/bin/env python3
"""Build HTM December Day N (14-20) day folders from spec7.py: briefing/vault/expansion/glitch JSX, pix stills,
config.py and the posts file.  usage: python3 mk7.py 14 [15 ...]"""
import json, os, sys, re, importlib
HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import pixlib
spec7 = importlib.import_module('spec7')
spec7.DAYS.update(importlib.import_module('spec8').DAYS)   # Days 21-31 (built Dec 17)
J = lambda s: json.dumps(s, ensure_ascii=False)
WORDS = {21: 'twenty one', 22: 'twenty two', 23: 'twenty three', 24: 'twenty four', 25: 'twenty five', 26: 'twenty six', 27: 'twenty seven', 28: 'twenty eight', 29: 'twenty nine', 30: 'thirty', 31: 'thirty one', 13: 'thirteen', 14: 'fourteen', 15: 'fifteen', 16: 'sixteen', 17: 'seventeen', 18: 'eighteen', 19: 'nineteen', 20: 'twenty'}
ICONS = open(os.path.join(HERE, 'icons.jsx')).read()
WALLV = {21: '1790570234', 22: '1790537918', 23: '1790570234', 24: '1790570234', 25: '1790570234', 26: '1790570234', 27: '1790570234', 28: '1790570234', 29: '1790570234', 30: '1790570234', 31: '1790537918', 14: '1790570232', 15: '1790537918', 16: '1790570232', 17: '1790570232', 18: '1790570234', 19: '1790570234', 20: '1790570234', 13: '1790537918'}


def jsx_text(s):
    return s.replace('&', '&amp;').replace('&amp;amp;', '&amp;')


def title_node(s):
    # a string, or JSX when it holds a line break
    return '<span>' + s + '</span>' if '<br />' in s else J(s)


STEP = open(os.path.join(HERE, 'tpl_step.jsx')).read()
HDR = open(os.path.join(HERE, 'tpl_hdr.jsx')).read()


def fill(tpl, m):
    for k, v in m.items():
        tpl = tpl.replace('@@' + k + '@@', str(v))
    left = re.findall(r'@@[A-Z0-9]+@@', tpl)
    if left:
        raise SystemExit('unfilled tokens: %s' % sorted(set(left)))
    return tpl


def step_scene(comp, scene, n, v, mid):
    return fill(STEP, dict(NOTE=v.get('note', ''), COMP=comp, SCENE=scene, MID=mid, VARS=v.get('vars', ''), SVG=v['svg'],
                           HTML=v.get('html', ''), TAG=v['tag'], N=n, TITLE=v['title'], G1=J(v['g1']), G2=J(v['g2']), SERIF=v['serif']))


def hdr_scene(comp, scene, v, mid):
    return fill(HDR, dict(NOTE=v.get('note', ''), COMP=comp, SCENE=scene, MID=mid, VARS=v.get('vars', ''), SVG=v['svg'],
                          HTML=v.get('html', ''), TAG=v['tag'], K=J(v['kicker']), TT=title_node(v['title']), G1=J(v['g1']), G2=J(v['g2']), SERIF=v['serif']))


def scan_svg(kind):
    return spec7.SCAN[kind]


def harm_svg(kind):
    return spec7.HARM[kind]


def build(D):
    sp = spec7.DAYS[D]
    P = D - 1
    pv = spec7.DAYS.get(P) or spec7.PREV13
    date, pdate = '2026-12-%02d' % D, '2026-12-%02d' % P
    out = os.path.join(PIPE, 'days', 'dec%02d' % D)
    os.makedirs(os.path.join(out, 'stills'), exist_ok=True)
    b, v, x, g = sp['briefing'], sp['vault'], sp['expansion'], sp['glitch']
    # ── briefing
    tb = open(os.path.join(HERE, 'tpl_briefing.jsx')).read()
    t1 = b['T1']
    evlaw = ICONS + '\n' + step_scene('Event%d' % D, 'Event', 1, b['event'], 4.2) + '\n' + step_scene('Law%d' % D, 'Law', 2, b['law'], 5.8)
    for k in ('B1', 'B2', 'B3', 'B4', 'B5', 'B6', 'B7', 'H2'):
        tb = tb.replace("'@@%s@@'" % k, J(b[k]))
    tb = fill(tb, dict(D=D, MODLOWER=sp['title_pair'][0].lower() + ' & ' + sp['title_pair'][1].lower(), EXE=b['EXE'], T1=jsx_text(t1),
                       T1SIZE=62 if len(t1) <= 19 else 54, T2=jsx_text(b['T2']), PROG=b['PROG'], DONE=b['DONE'],
                       CONV=b['CONV'], CONVSIZE=170 if len(b['CONV']) <= 4 else (150 if len(b['CONV']) <= 6 else 120), SEED=3100 + D,
                       B8=b['B8'], H1=b['H1'], H3=b['H3'], HTAGS=J(b['HTAGS']), EVENTLAW=evlaw))
    open(os.path.join(out, 'briefing.jsx'), 'w').write(tb)
    # ── vault
    tv = open(os.path.join(HERE, 'tpl_vault.jsx')).read()
    tv = fill(tv, dict(SCANLABEL=v['scan_label'], SCANNOTE=v['scan_note'], SCANTITLE=J('code 01 · ' + v['scan_label']),
                       SCANSVG=scan_svg(v['scan']), SCANDONE=J(v['scan_done']), SCANUNIT=J(v['scan_unit']),
                       IMLINES=J(['two gates, two codes', v['im1'], v['im2']]), THROUGH=J([[220, 1, v['th'][0]], [1500, -1, v['th'][1]]]),
                       HARMLABEL=v['harm_label'], HARMNOTE=v['harm_note'], HARMTITLE=J('code 02 · ' + v['harm_label']),
                       HARMSVG=harm_svg(v['harm']), HS1=J(v['hs1']), HS2=v['hs2']))
    open(os.path.join(out, 'vault.jsx'), 'w').write(ICONS + '\n' + tv)
    # ── expansion
    te = open(os.path.join(HERE, 'tpl_expansion.jsx')).read()
    tm, nw = x['time'], x['now']
    xt1 = x['XT1']
    te = fill(te, dict(D=D, XEXE=x['XEXE'], XT1=jsx_text(xt1), XT1SIZE=66 if len(xt1) <= 20 else 56, XPROG=J(x['XPROG']), XDONE=J(x['XDONE']),
                       CONTROL=hdr_scene('Control', 'Control', x['control'], 4.6), MERGE=hdr_scene('Merge', 'Merge', x['merge'], 4.4),
                       TIMENOTE=tm['note'], R1=J(tm['R'][0]), R2=J(tm['R'][1]), R3=J(tm['R'][2]), TONE=J(tm['one']), TMANY=J(tm['many']),
                       TK=J(tm['kicker']), TT=title_node(tm['title']), TG1=J(tm['g1']), TG2=J(tm['g2']), TS=tm['serif'],
                       N1=J(nw['lines'][0]), N2=J(nw['lines'][1]), N3=J(nw['lines'][2]), NQ=J(nw['q']), NK=J(nw['kicker']), NT=title_node(nw['title']),
                       NS1=nw['s1'], NS2=nw['s2']))
    open(os.path.join(out, 'expansion.jsx'), 'w').write(ICONS + '\n' + te)
    # ── glitch
    gl = []
    for i, (comp, name, img, ghost, text) in enumerate(g['stills']):
        mv = ['in', 'up', 'out', 'left', 'right'][i]
        gl.append('const %s = () => <GStill name="%s" img="%s" move="%s" n={%d} ghost=%s dir={%d}>%s</GStill>;' % (comp, name, img, mv, i + 1, J(ghost), 1 if i % 2 == 0 else -1, jsx_text(text)))
        pixlib.ALL[img](os.path.join(out, 'stills', 'gs_%s.jpg' % img))
    open(os.path.join(out, 'glitch.jsx'), 'w').write('\n'.join(gl) + '\n')
    # ── config
    tp = sp['title_pair']
    def sc(lst):
        return '[\n' + ''.join('        (%s, %s),\n' % (J(a), J(bb)) for a, bb in lst) + '    ]'
    bsc = [('Hook', 'Hook: break the cycle today; a loop draws itself and breaks open; or the loop will repeat tomorrow'),
           ('Boot', '%s boots: %s & %s; %s' % (b['EXE'], t1, b['T2'].replace('& ', ''), b['DONE'])),
           ('Brief', 'Mission brief: %s %s; the word %s assembles; %s, %s; then %s %s %s' % (b['B1'], b['B2'], b['CONV'], b['B3'], b['B4'], b['B5'], b['B6'], b['B7'])),
           ('Hack', 'Primary hack, %s: scanner reads the Day %d wallpaper; %s; %s' % (b['H1'].replace('<br />', ' '), D, ', '.join(b['HTAGS']), b['H2'])),
           ('Event', 'Step 1, %s: %s' % (b['event']['title'].replace('<br />', ' '), b['event']['note'])),
           ('Law', 'Step 2, %s: %s' % (b['law']['title'].replace('<br />', ' '), b['law']['note']))]
    vsc = [('Hook', 'Hook: you become; one ring traced over and over, each pass brighter, until it holds solid; what you repeatedly do'),
           ('Open', 'Day %d types on; %s · %s, centred on two lines' % (D, tp[0], tp[1])),
           ('Growth', 'Code 01, %s: %s' % (v['scan_label'], v['scan_note'])),
           ('Focus', 'Two gates, two codes; %s and %s; dive in' % (v['im1'], v['im2'].replace('and ', ''))),
           ('Through', 'Tunnel; %s / %s' % tuple(v['th'])),
           ('Network', 'Code 02, %s: %s' % (v['harm_label'], v['harm_note'])),
           ('Light', 'Frequency accessed: %s; %s; white out' % (v['hs1'], v['hs2'].replace('<br />', ' '))),
           ('Wallpaper', 'Day %d wallpaper glitches in: save the wallpaper' % D)]
    xsc = [('Hook', 'Hook: the do’er alone; a moving point unlocks a path of locked nodes as it passes; learneth, my friend'),
           ('Boot', '%s boots: %s, advanced exercise; %s' % (x['XEXE'], xt1, x['XDONE'])),
           ('Control', '%s %s: %s' % (x['control']['kicker'], x['control']['title'].replace('<br />', ' '), x['control']['note'])),
           ('Merge', '%s %s: %s' % (x['merge']['kicker'], x['merge']['title'].replace('<br />', ' '), x['merge']['note'])),
           ('Time', '%s %s: %s slide together into one ring; %s' % (tm['kicker'], tm['title'].replace('<br />', ' '), ', '.join(tm['R']), tm['serif'].replace('<br />', ' '))),
           ('Now', 'Terminal: %s %s; %s Y; %s' % (nw['kicker'], nw['title'].replace('<br />', ' '), nw['q'].lstrip('> '), nw['s2'].replace('<br />', ' ')))]
    gsc = [('Hook', 'Hook: next year; a year ring races to full, snaps and restarts at now; starts right now'),
           ('Boot', 'Blue CRT boot: hack the matrix, day %d, %s · %s centred on two lines' % (D, tp[0], tp[1]))]
    gsc += [(name, 'Pixel %s: %s' % (img, text)) for comp, name, img, ghost, text in g['stills']]
    gsc += [('Codes', 'Both codes for day %d glitch in; say them out loud, project them nearby, use them in mind speak' % D)]
    prev = {'vault_word': pv['vault_word'], 'brief_comps': ['Event%d' % P, 'Law%d' % P], 'exp_comps': ['Time%d' % P, 'Now%d' % P],
            'glitch_comps': [c for c, *_ in pv['glitch']['stills']]}
    cfg = '''# December Day %(D)d · %(t0)s / %(t1)s · codes %(num)s / %(sec)s (built by gen7/mk7.py)
import sys; sys.path.insert(0, '/home/claude/htm/pipeline')
from daycfg import build

globals().update(build(
    %(D)d,
    prev=%(prev)s,
    vault_word=%(vw)s,
    title_pair=%(tp)s,
    prev_title_pair=%(ptp)s,
    date='%(date)s', prev_date='%(pdate)s', wall='/home/claude/htm/wall/%(date)s.jpg', out_name='dec%(D)02d',
    briefing={'comps': ['Event%(D)d', 'Law%(D)d'], 'scenes': %(bsc)s},
    vault={'scenes': %(vsc)s},
    expansion={'comps': ['Time%(D)d', 'Now%(D)d'], 'scenes': %(xsc)s},
    glitch={'comps': %(gcomps)s,
            'stills': {k: 'stills/gs_%%s.jpg' %% k for k in %(gimgs)s},
            'scenes': %(gsc)s},
))
# the previous Glitch carries an (unused) WALL<prev> URL constant; point it at this day's wallpaper so verify.py stays clean.
VIDEOS[3]['replace'].append(("const WALL%(P)d = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-%(P)02d.jpg?v=%(pv)s';",
                             "const WALL%(D)d = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-%(D)02d.jpg?v=%(dv)s';"))
%(prevdir)s''' % dict(D=D, P=P, t0=tp[0], t1=tp[1], num=sp['codes'][0], sec=sp['codes'][1], prev=repr(prev), vw=repr(sp['vault_word']),
           tp=repr(list(tp)), ptp=repr(list(pv['title_pair'])), date=date, pdate=pdate, bsc=sc(bsc), vsc=sc(vsc), xsc=sc(xsc),
           gcomps=repr([c for c, *_ in g['stills']]), gimgs=repr([i for c, n, i, *_ in g['stills']]), gsc=sc(gsc), pv=WALLV[P], dv=WALLV[D],
           prevdir='' if D == 14 else "# previous day's finished pages come from the pipeline's own out folder\nPREV_DIR = '/home/claude/htm/pipeline/out/dec%02d'\n" % P)
    open(os.path.join(out, 'config.py'), 'w').write(cfg)
    # pix.py record (stills are drawn by gen7/pixlib.py)
    open(os.path.join(out, 'pix.py'), 'w').write('# Day %d (December) glitch stills: drawn by gen7/pixlib.py (%s)\n' % (D, ', '.join(i for c, n, i, *_ in g['stills'])))
    # ── posts
    po = sp['posts']; W_ = WORDS[D]; num, sec = sp['codes']
    freq = sp.get('freq') or '%s and %s' % (tp[0].lower(), tp[1].replace('The ', 'the '))
    vcap = ("You become what you repeatedly do. Day %d of The Metaphysical Dayplanner — Hack The Matrix. This is the vault exercise. Two gates, two codes: %s and %s. "
            "Today's frequency is %s. Say them out loud, project them nearby, settle into your soul's seat and hyper-fixate for three minutes. "
            "Monthly classes to get the most out of your copy are $33. Only at choose your Destiny dot us.\n#hackthematrix #numerology #manifestation") % (D, num, sec, freq)
    vvoice = ("You become what you repeatedly do. Welcome to day %s of The Metaphysical Dayplanner, Hack The Matrix. This is the vault exercise. Two gates, two codes, "
              "to strip away whatever may be holding you back, self inflicted or otherwise, and get two levels closer to your full potential every single day. "
              "Today's frequency: %s. Settle into your soul's seat, the imagination, the throne of your internal world, where all of the real magic takes place. "
              "Hyper-fixate on these for three minutes. Say them out loud, rhyme with them, use mind speak or project them onto your environment nearby. "
              "Because name one thing in this world that didn't first exist only as a thought. Monthly classes to get the most out of your copy are thirty three dollars. "
              "Only at choose your Destiny dot us.") % (W_, freq)
    md = '''# Hack The Matrix · Day %(D)d posts (December)
%(t0)s & %(t1)s · Codes: %(num)s / %(sec)s

## Text posts

**1 · Briefing**
Break the cycle today or the loop will repeat tomorrow. Day %(D)d of The Metaphysical Dayplanner — Hack The Matrix: %(t0)s & %(t1)s. %(bc)s Run it in The Metaphysical Dayplanner, Hack The Matrix web app. Only at Choose Your Destiny dot U.S
#hackthematrix #metaphysical #manifestation

**2 · Vault**
%(vcap)s

**3 · Expansion**
The do'er alone learneth, my friend. Day %(D)d of The Metaphysical Dayplanner — Hack The Matrix. Advanced Exercise: %(xt)s. %(xc)s Vibrate high my friends. Run it live on choose your Destiny dot us.
#hackthematrix #spirituality #consciousness

**4 · Glitch**
Next year starts right now. Day %(D)d of The Metaphysical Dayplanner — Hack The Matrix. %(gc)s Grab some merch, or book me with code choose30 for a free first reading. Only at Choose Your Destiny dot U.S
#hackthematrix #books #metaphysical

---

## Voice scripts

**1 · Briefing**
Break the cycle today or the loop will repeat tomorrow. Welcome to day %(W)s of The Metaphysical Dayplanner, Hack The Matrix. %(t0)s and %(t1v)s. %(bv)s Run today's exercise in The Metaphysical Dayplanner, Hack The Matrix interactive experience on Choose Your Destiny dot U.S

**2 · Vault**
%(vvoice)s

**3 · Expansion**
The do'er alone learneth, my friend. Welcome back to The Metaphysical Dayplanner, Hack The Matrix. Day %(W)s: Advanced Exercise. %(xtv)s. %(xv)s Vibrate high my friends. Run it live in The Metaphysical Dayplanner, Hack The Matrix web app, only at choose your Destiny dot us.

**4 · Glitch**
Next year starts right now. Welcome to the day %(W)s glitch video. This is The Metaphysical Dayplanner, Hack The Matrix. %(gv)s Grab some merch while you're at it, or book me with code choose thirty for a free first reading. Only at Choose Your Destiny dot U.S
''' % dict(D=D, t0=tp[0], t1=tp[1], t1v=tp[1].replace('The ', 'the '), num=num, sec=sec, bc=po['bc'], vcap=vcap, xt=po['xt'], xc=po['xc'], gc=po['gc'],
           W=W_, bv=po['bv'], vvoice=vvoice, xtv=po['xt'], xv=po['xv'], gv=po['gv'])
    pf = '/home/claude/htm/htm-day-%02d-posts-%s.md' % (D, date.replace('-', ''))
    open(pf, 'w').write(md)
    print('built day', D, '->', out, pf)


if __name__ == '__main__':
    for a in sys.argv[1:]:
        build(int(a))
