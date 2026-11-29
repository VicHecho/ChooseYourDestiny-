#!/usr/bin/env python3
"""
astro_trade_signals_20261107.py — planetary-hour + moon-phase market timing for Hermes/Discord.

Pure Python 3.8+, no packages needed. Uses the SAME rules and math as the
"Planetary Hours + Moon" strategy in Backtest Lab, so what Hermes posts is
exactly what you backtested. Keep the SETTINGS below in sync with the lab.

Usage
  python3 astro_trade_signals_20261107.py today        # morning briefing: every planetary hour in the session
  python3 astro_trade_signals_20261107.py now          # the current hour only; posts only when the hour changes
  python3 astro_trade_signals_20261107.py today --date 2026-11-09
  add --print to print instead of posting to Discord

Discord
  Set an environment variable with a webhook URL for your channel:
    DISCORD_WEBHOOK_URL=https://discord.com/api/webhooks/...
  (Discord: channel settings → Integrations → Webhooks → New Webhook → Copy URL.)

Suggested Hermes schedule (US/Eastern, weekdays)
  09:00  -> "today"
  every 5 minutes from 09:30 to 15:55 -> "now"

This is a timing signal to TEST. It is not financial advice, and it places no orders.
"""
import json, math, os, sys, urllib.request
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

# ------------------------- SETTINGS (match Backtest Lab) -------------------------
SETTINGS = {
    "symbol": "SPY",
    "tz": "America/New_York",
    "lat": 40.7069, "lon": -74.0113,              # exchange location (NYSE)
    "session": ("09:30", "16:00"),
    "timing": "hour",                             # "hour" = planetary hour ruler, "day" = day ruler
    "moon_mode": "ignore",                        # ignore | heat | full | moonOnly
    "actions": {"hd": "long", "hm": "long", "cd": "short", "cm": "skip"},
    "qualities": {"Saturn": "cd", "Jupiter": "hm", "Mars": "hd", "Sun": "hd",
                  "Venus": "cm", "Mercury": "cd", "Moon": "cm"},
}
# ---------------------------------------------------------------------------------

PLANETS = ["Saturn", "Jupiter", "Mars", "Sun", "Venus", "Mercury", "Moon"]          # Chaldean order
DAY_RULER = ["Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Sun"]       # Python weekday(): Mon=0
QNAME = {"hd": "hot & dry", "hm": "hot & moist", "cd": "cold & dry", "cm": "cold & moist"}
MOON_Q = [("New → First Quarter", "hm"), ("First Quarter → Full", "hd"),
          ("Full → Last Quarter", "cd"), ("Last Quarter → New", "cm")]
SYMBOL = {"Saturn": "♄", "Jupiter": "♃", "Mars": "♂", "Sun": "☉", "Venus": "♀", "Mercury": "☿", "Moon": "☽"}
ACT = {"long": "🟢 LONG bias", "short": "🔴 SHORT bias", "skip": "⚪ stay out"}

def sind(x): return math.sin(math.radians(x))
def cosd(x): return math.cos(math.radians(x))
def jd(dt): return dt.timestamp() / 86400 + 2440587.5
def from_jd(j): return datetime.fromtimestamp((j - 2440587.5) * 86400, tz=timezone.utc)

def sun_times(d, lat, lon):
    j0 = jd(datetime(d.year, d.month, d.day, 12, tzinfo=timezone.utc))
    n = round(j0 - 2451545.0 + 0.0008)
    js = n - lon / 360
    M = (357.5291 + 0.98560028 * js) % 360
    C = 1.9148 * sind(M) + 0.02 * sind(2 * M) + 0.0003 * sind(3 * M)
    L = (M + C + 180 + 102.9372) % 360
    jt = 2451545.0 + js + 0.0053 * sind(M) - 0.0069 * sind(2 * L)
    sdec = sind(L) * sind(23.4397); cdec = math.cos(math.asin(sdec))
    cw = (sind(-0.833) - sind(lat) * sdec) / (cosd(lat) * cdec)
    w = math.degrees(math.acos(max(-1, min(1, cw))))
    return from_jd(jt - w / 360), from_jd(jt + w / 360)

def moon_angle(dt):
    d = jd(dt) - 2451545.0
    g = (357.528 + 0.9856003 * d) % 360
    ls = (280.460 + 0.9856474 * d) + 1.915 * sind(g) + 0.020 * sind(2 * g)
    Lm, Mm = 218.316 + 13.176396 * d, 134.963 + 13.064993 * d
    D, F = 297.850 + 12.190749 * d, 93.272 + 13.229350 * d
    lm = (Lm + 6.289 * sind(Mm) + 1.274 * sind(2 * D - Mm) + 0.658 * sind(2 * D)
          + 0.214 * sind(2 * Mm) - 0.186 * sind(g) - 0.114 * sind(2 * F))
    return (lm - ls) % 360

def planetary_hours(d, S):
    """All planetary hours touching local date d: list of (start, end, ruler, day_ruler)."""
    lat, lon = S["lat"], S["lon"]
    rise_y, set_y = sun_times(d - timedelta(days=1), lat, lon)
    rise, sset = sun_times(d, lat, lon)
    rise_t, _ = sun_times(d + timedelta(days=1), lat, lon)
    out = []
    def block(a, b, first, dr):
        step = (b - a) / 12; i = PLANETS.index(first)
        for k in range(12):
            out.append((a + k * step, a + (k + 1) * step, PLANETS[(i + k) % 7], dr))
    yr = DAY_RULER[(d - timedelta(days=1)).weekday()]; tr = DAY_RULER[d.weekday()]
    block(set_y, rise, PLANETS[(PLANETS.index(yr) + 12) % 7], yr)
    block(rise, sset, tr, tr)
    block(sset, rise_t, PLANETS[(PLANETS.index(tr) + 12) % 7], tr)
    return out

def bias(ruler, day_ruler, when, S):
    mq = int(moon_angle(when) // 90) % 4
    moon_q = MOON_Q[mq][1]
    if S["moon_mode"] == "moonOnly":
        q = moon_q; who = "Moon phase"
    else:
        who = ruler if S["timing"] == "hour" else day_ruler
        q = S["qualities"][who]
    act = S["actions"][q]
    if S["moon_mode"] == "heat" and q[0] != moon_q[0]: act = "skip"
    if S["moon_mode"] == "full" and q != moon_q: act = "skip"
    return who, q, act, mq

def session_bounds(d, S):
    tz = ZoneInfo(S["tz"])
    a = datetime.combine(d, datetime.strptime(S["session"][0], "%H:%M").time(), tz)
    b = datetime.combine(d, datetime.strptime(S["session"][1], "%H:%M").time(), tz)
    return a, b

def moon_line(dt):
    ang = moon_angle(dt); mq = int(ang // 90) % 4
    illum = (1 - cosd(ang)) / 2
    return f"☽ {MOON_Q[mq][0]} · {QNAME[MOON_Q[mq][1]]} · {illum*100:.0f}% lit"

def briefing(d, S):
    tz = ZoneInfo(S["tz"]); a, b = session_bounds(d, S)
    if d.weekday() >= 5:
        return f"**{d:%a %b %d}** — market closed (weekend)."
    lines = [f"**Planetary timing · {S['symbol']} · {d:%a %b %d, %Y}**",
             f"Day ruler: {SYMBOL[DAY_RULER[d.weekday()]]} {DAY_RULER[d.weekday()]} · {moon_line(a)}",
             f"Rules: timing={S['timing']}, moon filter={S['moon_mode']}", ""]
    for s, e, r, dr in planetary_hours(d, S):
        if e <= a or s >= b: continue
        who, q, act, _ = bias(r, dr, max(s, a), S)
        lines.append(f"`{max(s,a).astimezone(tz):%H:%M}–{min(e,b).astimezone(tz):%H:%M}` "
                     f"{SYMBOL.get(r,'')} {r} hour · {who} {QNAME[q]} → {ACT[act]}")
    lines.append("\n_A timing hypothesis under test. Not advice; no orders placed._")
    return "\n".join(lines)

def current(now, S):
    tz = ZoneInfo(S["tz"]); d = now.astimezone(tz).date(); a, b = session_bounds(d, S)
    if d.weekday() >= 5 or not (a <= now < b): return None, None
    for s, e, r, dr in planetary_hours(d, S):
        if s <= now < e:
            who, q, act, _ = bias(r, dr, now, S)
            key = f"{d}|{s:%H%M}|{act}"
            msg = (f"⏱ **{s.astimezone(tz):%H:%M}–{e.astimezone(tz):%H:%M}** {SYMBOL[r]} {r} hour "
                   f"({who} {QNAME[q]}) → {ACT[act]} · {moon_line(now)}")
            return key, msg
    return None, None

def post(text, dry):
    url = os.environ.get("DISCORD_WEBHOOK_URL")
    if dry or not url:
        print(text);  return
    for chunk in [text[i:i+1900] for i in range(0, len(text), 1900)]:
        req = urllib.request.Request(url, data=json.dumps({"content": chunk}).encode(),
                                     headers={"Content-Type": "application/json", "User-Agent": "astro-signals"})
        urllib.request.urlopen(req, timeout=15).read()

def main(argv):
    S = SETTINGS
    if os.path.exists("astro_settings.json"):                 # optional override file
        S = {**S, **json.load(open("astro_settings.json"))}
    mode = argv[1] if len(argv) > 1 else "today"
    dry = "--print" in argv
    if "--date" in argv:
        d = date.fromisoformat(argv[argv.index("--date") + 1])
    else:
        d = datetime.now(ZoneInfo(S["tz"])).date()
    if mode == "today":
        post(briefing(d, S), dry)
    elif mode == "now":
        key, msg = current(datetime.now(timezone.utc), S)
        if not key: return
        state = ".astro_last_hour"
        last = open(state).read().strip() if os.path.exists(state) else ""
        if key != last:
            post(msg, dry)
            open(state, "w").write(key)
    else:
        print(__doc__)

if __name__ == "__main__":
    main(sys.argv)
