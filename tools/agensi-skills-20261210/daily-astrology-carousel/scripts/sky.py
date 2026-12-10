#!/usr/bin/env python3
"""Daily sky data (tropical zodiac, geocentric) for astrology posts.

Usage:
  python3 sky.py [YYYY-MM-DD] [--tz America/New_York] [--hour 9] [--json out.json]

Prints planet positions (sign, degree, retrograde), the Moon's phase and illumination,
the day ruler, the Sun's decan and ruler (Chaldean order), the Moon's lunar mansion (1-28),
and the day's events in local time: lunations, sign ingresses and stations.
Needs: pip install ephem
"""
import argparse, datetime as dt, json, math
from zoneinfo import ZoneInfo
import ephem

SIGNS = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 'Libra', 'Scorpio',
         'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']
GLYPH = dict(zip(SIGNS, '♈♉♊♋♌♍♎♏♐♑♒♓'))
CHALD = ['Saturn', 'Jupiter', 'Mars', 'Sun', 'Venus', 'Mercury', 'Moon']
DAYRULER = ['Moon', 'Mars', 'Mercury', 'Jupiter', 'Venus', 'Saturn', 'Sun']  # Mon..Sun
BODIES = {'Sun': ephem.Sun, 'Moon': ephem.Moon, 'Mercury': ephem.Mercury, 'Venus': ephem.Venus,
          'Mars': ephem.Mars, 'Jupiter': ephem.Jupiter, 'Saturn': ephem.Saturn,
          'Uranus': ephem.Uranus, 'Neptune': ephem.Neptune, 'Pluto': ephem.Pluto}


def lon(name, t):
    """Ecliptic longitude (degrees, of date) of a body at naive-UTC datetime t."""
    b = BODIES[name](); b.compute(ephem.Date(t), epoch=ephem.Date(t))
    return math.degrees(ephem.Ecliptic(b, epoch=ephem.Date(t)).lon) % 360


def fmt(l):
    s = int(l // 30); d = l - 30 * s
    return f"{int(d)}°{int((d % 1) * 60):02d}′ {SIGNS[s]}"


def decan(l):
    i = int(l // 10)
    return i % 3 + 1, CHALD[(CHALD.index('Mars') + i) % 7]  # 0° Aries decan is Mars


def mansion(l):
    return int(l // (360 / 28)) + 1


def snapshot(when):
    t = when.astimezone(dt.timezone.utc).replace(tzinfo=None)
    planets = {}
    for n in BODIES:
        l = lon(n, t)
        rx = (lon(n, t + dt.timedelta(hours=1)) - l) % 360 > 180
        planets[n] = dict(lon=round(l, 3), text=fmt(l), sign=SIGNS[int(l // 30)], retrograde=rx)
    elong = (planets['Moon']['lon'] - planets['Sun']['lon']) % 360
    m = ephem.Moon(); m.compute(ephem.Date(t))
    phase = ['New Moon', 'Waxing Crescent', 'First Quarter', 'Waxing Gibbous', 'Full Moon',
             'Waning Gibbous', 'Last Quarter', 'Waning Crescent'][int(((elong + 22.5) % 360) // 45)]
    dn, dr = decan(planets['Sun']['lon'])
    return dict(date=when.date().isoformat(), weekday=when.strftime('%A'), day_ruler=DAYRULER[when.weekday()],
                planets=planets, moon_phase=phase, moon_illumination=round(m.phase, 1),
                sun_decan=dict(number=dn, ruler=dr), moon_mansion=mansion(planets['Moon']['lon']))


def events(day, tz):
    """Lunations, ingresses and stations during the local calendar day, with local times."""
    start = dt.datetime(day.year, day.month, day.day, tzinfo=tz)
    t0 = start.astimezone(dt.timezone.utc).replace(tzinfo=None)
    t1 = t0 + dt.timedelta(days=1)
    local = lambda t: t.replace(tzinfo=dt.timezone.utc).astimezone(tz).strftime('%-I:%M %p')
    out = []
    for name, f in [('New Moon', ephem.next_new_moon), ('First Quarter', ephem.next_first_quarter_moon),
                    ('Full Moon', ephem.next_full_moon), ('Last Quarter', ephem.next_last_quarter_moon)]:
        t = f(ephem.Date(t0)).datetime()
        if t < t1:
            out.append(dict(time=local(t), event=name, where=fmt(lon('Moon', t))))

    def find(fn, a, b):  # bisect a boolean change between a and b (to ~1 minute)
        fa = fn(a)
        while (b - a).total_seconds() > 60:
            m = a + (b - a) / 2
            if fn(m) == fa: a = m
            else: b = m
        return b

    for n in BODIES:
        sign = lambda t, n=n: int(lon(n, t) // 30)
        if sign(t0) != sign(t1):
            t = find(sign, t0, t1)
            out.append(dict(time=local(t), event=f'{n} enters {SIGNS[sign(t1)]}', where=''))
        if n in ('Sun', 'Moon'):
            continue
        rx = lambda t, n=n: (lon(n, t + dt.timedelta(hours=1)) - lon(n, t)) % 360 > 180
        if rx(t0) != rx(t1):
            t = find(rx, t0, t1)
            out.append(dict(time=local(t), event=f"{n} stations {'retrograde' if rx(t1) else 'direct'}",
                            where=fmt(lon(n, t))))
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('date', nargs='?', default=dt.date.today().isoformat())
    ap.add_argument('--tz', default='America/New_York')
    ap.add_argument('--hour', type=int, default=9)
    ap.add_argument('--json')
    a = ap.parse_args()
    tz = ZoneInfo(a.tz); day = dt.date.fromisoformat(a.date)
    s = snapshot(dt.datetime(day.year, day.month, day.day, a.hour, tzinfo=tz))
    s['events'] = events(day, tz); s['timezone'] = a.tz
    for n, v in s['planets'].items():
        print(f"{n:8} {v['text']}{'  Rx' if v['retrograde'] else ''}")
    print(f"Moon: {s['moon_phase']} ({s['moon_illumination']}% lit), mansion {s['moon_mansion']}")
    print(f"{s['weekday']} (day of {s['day_ruler']}); Sun in decan {s['sun_decan']['number']} ({s['sun_decan']['ruler']})")
    for e in s['events']:
        print(f"{e['time']:>9}  {e['event']}  {e['where']}")
    if a.json:
        json.dump(s, open(a.json, 'w'), indent=2, ensure_ascii=False)
