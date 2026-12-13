"""THE SKY · timed events for one ET calendar day (tropical, geocentric).
Moon ingresses, Moon aspects to the planets, planet-to-planet aspects, lunations, mansion changes
(Agrippa's 28 equal mansions from 0° Aries), stations, and Sun/Moon rise and set for Greenville NC.
Usage: python3 sky_events_20261213.py 2026-12-14 [--json out.json]
"""
import ephem, math, sys, json, datetime as dt
from zoneinfo import ZoneInfo
ET = ZoneInfo('America/New_York')
SIGNS = ['Aries','Taurus','Gemini','Cancer','Leo','Virgo','Libra','Scorpio','Sagittarius','Capricorn','Aquarius','Pisces']
GLY = ['♈','♉','♊','♋','♌','♍','♎','♏','♐','♑','♒','♓']
PG = {'Sun':'☉','Moon':'☽','Mercury':'☿','Venus':'♀','Mars':'♂','Jupiter':'♃','Saturn':'♄','Uranus':'♅','Neptune':'♆','Pluto':'♇'}
B = {'Sun':ephem.Sun,'Moon':ephem.Moon,'Mercury':ephem.Mercury,'Venus':ephem.Venus,'Mars':ephem.Mars,
     'Jupiter':ephem.Jupiter,'Saturn':ephem.Saturn,'Uranus':ephem.Uranus,'Neptune':ephem.Neptune,'Pluto':ephem.Pluto}
ASP = {0:'conjunct',60:'sextile',90:'square',120:'trine',180:'opposite'}
ASG = {0:'☌',60:'⚹',90:'□',120:'△',180:'☍'}
MANS = 360/28

def lon(n, t):  # t: naive UTC datetime
    b = B[n](); d = ephem.Date(t); b.compute(d, epoch=d)
    return math.degrees(ephem.Ecliptic(b, epoch=d).lon) % 360
def dms(l):
    s = int(l // 30); m = int(round((l - 30*s) * 60))
    if m == 1800: s, m = (s + 1) % 12, 0
    return f"{m//60}°{m%60:02d}′ {SIGNS[s]}"
def et(t): return t.replace(tzinfo=dt.timezone.utc).astimezone(ET)
def hm(t): return et(t).strftime('%-I:%M %p')
def root(f, a, b, it=40):
    fa = f(a)
    for _ in range(it):
        m = a + (b - a) / 2; fm = f(m)
        if (fa <= 0) == (fm <= 0): a, fa = m, fm
        else: b = m
    return a + (b - a) / 2
def wrap(x): return (x + 180) % 360 - 180

def day_events(day):
    t0 = dt.datetime(day.year, day.month, day.day, tzinfo=ET).astimezone(dt.timezone.utc).replace(tzinfo=None)
    t1 = t0 + dt.timedelta(days=1)
    step = dt.timedelta(minutes=20)
    ts = []; t = t0
    while t <= t1: ts.append(t); t += step
    ev = []
    names = list(B)
    # aspects between every pair (Moon included)
    for i, a in enumerate(names):
        for bn in names[i+1:]:
            for ang in ASP:
                def g(t, a=a, bn=bn, ang=ang):
                    return wrap(abs(wrap(lon(a, t) - lon(bn, t))) - ang) if ang not in (0, 180) else wrap(wrap(lon(a, t) - lon(bn, t)) - ang)
                # use signed difference for conj/opp, unsigned for others (two roots per cycle)
                vals = [g(x) for x in ts]
                for k in range(len(ts) - 1):
                    if vals[k] == 0 or (vals[k] < 0) != (vals[k+1] < 0):
                        if abs(vals[k] - vals[k+1]) > 90: continue  # wrap jump, not a root
                        r = root(g, ts[k], ts[k+1])
                        ev.append(dict(t=r, kind='aspect', a=a, b=bn, ang=ang,
                                       text=f"{a} {ASP[ang]} {bn}", glyph=f"{PG[a]}{ASG[ang]}{PG[bn]}",
                                       pos=f"{dms(lon(a, r))} / {dms(lon(bn, r))}"))
    # sign ingresses and mansion changes
    for n in names:
        for k in range(len(ts) - 1):
            l0, l1 = lon(n, ts[k]), lon(n, ts[k+1])
            if int(l0 // 30) != int(l1 // 30):
                s1 = int(l1 // 30) if wrap(l1 - l0) > 0 else int(l0 // 30)
                edge = (s1 * 30) % 360 if wrap(l1 - l0) > 0 else (int(l0 // 30) * 30) % 360
                r = root(lambda t: wrap(lon(n, t) - edge), ts[k], ts[k+1])
                ev.append(dict(t=r, kind='ingress', a=n, text=f"{n} enters {SIGNS[int(l1 // 30)]}", sign=SIGNS[int(l1 // 30)]))
            if n == 'Moon' and int(l0 // MANS) != int(l1 // MANS):
                m1 = int(l1 // MANS) + 1; edge = int(l1 // MANS) * MANS
                r = root(lambda t: wrap(lon('Moon', t) - edge), ts[k], ts[k+1])
                ev.append(dict(t=r, kind='mansion', a='Moon', text=f"Moon enters mansion {m1}", mansion=m1))
    # stations (sign change of daily motion)
    for n in names:
        if n in ('Sun', 'Moon'): continue
        sp = lambda t, n=n: wrap(lon(n, t + dt.timedelta(hours=6)) - lon(n, t - dt.timedelta(hours=6)))
        if (sp(t0) > 0) != (sp(t1) > 0):
            r = root(sp, t0, t1)
            ev.append(dict(t=r, kind='station', a=n, text=f"{n} stations {'direct' if sp(t1) > 0 else 'retrograde'}", pos=dms(lon(n, r))))
    # lunations
    for nm, f in [('New Moon', ephem.next_new_moon), ('First Quarter', ephem.next_first_quarter_moon),
                  ('Full Moon', ephem.next_full_moon), ('Last Quarter', ephem.next_last_quarter_moon)]:
        r = f(ephem.Date(t0)).datetime()
        if r < t1: ev.append(dict(t=r, kind='lunation', a='Moon', text=nm, pos=dms(lon('Moon', r))))
    # rise / set, Greenville NC
    obs = ephem.Observer(); obs.lat, obs.lon, obs.elevation = '35.6127', '-77.3664', 20
    obs.date = ephem.Date(t0)
    for n in ('Sun', 'Moon'):
        for what, fn in (('rises', obs.next_rising), ('sets', obs.next_setting)):
            try:
                r = fn(B[n]()).datetime()
                if r < t1: ev.append(dict(t=r, kind='riseset', a=n, text=f"{n} {what} (Greenville NC)"))
            except ephem.CircumpolarError: pass
    ev.sort(key=lambda e: e['t'])
    # de-duplicate near-identical roots
    out = []
    for e in ev:
        if out and out[-1]['text'] == e['text'] and abs((out[-1]['t'] - e['t']).total_seconds()) < 1800: continue
        out.append(e)
    return out

def snapshot(day, hour=9):
    t = dt.datetime(day.year, day.month, day.day, hour, tzinfo=ET).astimezone(dt.timezone.utc).replace(tzinfo=None)
    d = {}
    for n in B:
        l = lon(n, t); rx = wrap(lon(n, t + dt.timedelta(hours=6)) - lon(n, t - dt.timedelta(hours=6))) < 0
        d[n] = dict(lon=l, txt=dms(l), rx=rx)
    m = ephem.Moon(); m.compute(ephem.Date(t))
    return dict(planets=d, illum=m.phase, elong=(d['Moon']['lon'] - d['Sun']['lon']) % 360, mansion=int(d['Moon']['lon'] // MANS) + 1)

if __name__ == '__main__':
    day = dt.date.fromisoformat(sys.argv[1])
    s = snapshot(day)
    print(f"== {day} {day.strftime('%A')} · 9 AM ET snapshot · illum {s['illum']:.0f}% · elong {s['elong']:.1f} · mansion {s['mansion']}")
    print('   ' + ' · '.join(f"{PG[n]} {v['txt']}{' Rx' if v['rx'] else ''}" for n, v in s['planets'].items()))
    evs = day_events(day)
    for e in evs:
        print(f"   {hm(e['t']):>9}  {e['text']}{'  ' + e.get('glyph','') if e.get('glyph') else ''}{'  @ ' + e['pos'] if e.get('pos') else ''}")
    if '--json' in sys.argv:
        json.dump(dict(day=str(day), snapshot=s, events=[{**e, 't': et(e['t']).isoformat()} for e in evs]),
                  open(sys.argv[sys.argv.index('--json') + 1], 'w'), ensure_ascii=False, indent=1, default=str)
