"""Daily sky data (tropical, geocentric) for the astrology carousels."""
import ephem, math, datetime as dt
from zoneinfo import ZoneInfo
ET=ZoneInfo('America/New_York')
SIGNS=['Aries','Taurus','Gemini','Cancer','Leo','Virgo','Libra','Scorpio','Sagittarius','Capricorn','Aquarius','Pisces']
GLY=['♈','♉','♊','♋','♌','♍','♎','♏','♐','♑','♒','♓']
CHALD=['Saturn','Jupiter','Mars','Sun','Venus','Mercury','Moon']
DECAN_START='Mars'  # 0° Aries decan = Mars, Chaldean order
DAYRULER=['Moon','Mars','Mercury','Jupiter','Venus','Saturn','Sun']  # Mon..Sun
PG={'Sun':'☉','Moon':'☽','Mercury':'☿','Venus':'♀','Mars':'♂','Jupiter':'♃','Saturn':'♄','Uranus':'♅','Neptune':'♆','Pluto':'♇'}
BODIES={'Sun':ephem.Sun,'Moon':ephem.Moon,'Mercury':ephem.Mercury,'Venus':ephem.Venus,'Mars':ephem.Mars,'Jupiter':ephem.Jupiter,'Saturn':ephem.Saturn,'Uranus':ephem.Uranus,'Neptune':ephem.Neptune,'Pluto':ephem.Pluto}
def lon(name,t):
    b=BODIES[name](); b.compute(ephem.Date(t),epoch=ephem.Date(t)); return math.degrees(ephem.Ecliptic(b,epoch=ephem.Date(t)).lon)%360
def utc(d): return d.astimezone(dt.timezone.utc).replace(tzinfo=None)
def fmt(l):
    s=int(l//30); d=l-30*s; return f"{int(d)}°{int(round((d%1)*60)):02d}′ {SIGNS[s]}", s
def decan(l):
    i=int(l//10); r=CHALD[(CHALD.index(DECAN_START)+i)%7]; return i%3+1, r
def mansion(l): return int(l//(360/28))+1
def phase(t):
    e=(lon('Moon',t)-lon('Sun',t))%360; m=ephem.Moon(); m.compute(ephem.Date(t)); return e, m.phase
def events(day):
    """Events during the ET calendar day: lunations, ingresses, stations, oppositions/conjunctions/squares among planets."""
    t0=utc(dt.datetime(day.year,day.month,day.day,tzinfo=ET)); out=[]
    steps=[t0+dt.timedelta(minutes=10*i) for i in range(145)]
    def et(t): return t.replace(tzinfo=dt.timezone.utc).astimezone(ET)
    # lunations
    for nm,f in [('New Moon',ephem.next_new_moon),('Full Moon',ephem.next_full_moon),('First Quarter',ephem.next_first_quarter_moon),('Last Quarter',ephem.next_last_quarter_moon)]:
        t=f(ephem.Date(t0)).datetime()
        if t< t0+dt.timedelta(days=1): out.append((et(t),nm,fmt(lon('Sun' if nm!='Full Moon' else 'Moon',t))[0]))
    for n in BODIES:
        if n=='Moon': continue
        a=[lon(n,t) for t in (steps[0],steps[-1])]
        if int(a[0]//30)!=int(a[1]//30): out.append((None,f'{n} enters {SIGNS[int(a[1]//30)]}',''))
        # station
        v0=(lon(n,t0+dt.timedelta(hours=1))-lon(n,t0))%360; v1=(lon(n,steps[-1])-lon(n,steps[-1]-dt.timedelta(hours=1)))%360
        if (v0>180)!=(v1>180): out.append((None,f"{n} stations {'retrograde' if v1>180 else 'direct'}",fmt(lon(n,steps[-1]))[0]))
    return out
def snapshot(when_et):
    t=utc(when_et); d={}
    for n in BODIES:
        l=lon(n,t); r=(lon(n,t+dt.timedelta(hours=1))-l)%360>180
        d[n]=dict(lon=l,txt=fmt(l)[0],sign=fmt(l)[1],rx=r)
    e,ill=phase(t)
    dw=when_et.weekday(); return dict(planets=d,elong=e,illum=ill,dayruler=DAYRULER[dw],weekday=when_et.strftime('%A'),
        sun_decan=decan(d['Sun']['lon']),moon_mansion=mansion(d['Moon']['lon']))
if __name__=='__main__':
    import sys
    day=dt.date.fromisoformat(sys.argv[1]) if len(sys.argv)>1 else dt.date.today()
    s=snapshot(dt.datetime(day.year,day.month,day.day,9,0,tzinfo=ET))
    for n,v in s['planets'].items(): print(n,v['txt'],'Rx' if v['rx'] else '')
    print('elong',round(s['elong'],1),'illum',round(s['illum'],1),s['weekday'],s['dayruler'],'decan',s['sun_decan'],'mansion',s['moon_mansion'])
    for e in events(day): print(e)
