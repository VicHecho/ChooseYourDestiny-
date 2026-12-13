---
name: daily-astrology-carousel
description: Make a ready-to-post daily astrology carousel and a 9x16 Short from real ephemeris data. It covers planet positions, Moon phase, lunar mansion, decan, ingresses and stations with local times, and includes the captions. Use for any daily sky, horoscope-of-the-day or astro-weather post.
---

# Daily astrology carousel

This skill turns the day's real sky into a 5–7 slide carousel (1080×1350), matching 9×16 slides for TikTok photo mode and a YouTube Short, and the captions. Every date, degree and time comes from `scripts/sky.py`. Nothing is written from memory.

## Setup (once)
`pip install ephem pillow fonttools --break-system-packages`. A symbol font is needed for glyphs: DejaVu on Linux (`apt install fonts-dejavu-core`), Apple Symbols on macOS, Segoe UI Symbol on Windows.

## 1. Get the sky
```
python3 scripts/sky.py 2026-12-12 --tz America/New_York --json sky.json
```
This gives you, all tropical and geocentric:
- **Positions:** every planet's sign and degree, with retrograde flags.
- **Moon:** its phase and illumination, and its lunar mansion (1–28).
- **Day ruler and decan:** the day ruler, and the Sun's decan with its Chaldean ruler.
- **The day's events in local time:** lunations, sign ingresses and stations, timed to about a minute by bisection.

Use the poster's own time zone. If they post to a mixed audience, state the zone on the slide ("7:30 PM ET").

## 2. Pick the story
Rank the day's material and lead with the biggest item:
1. Lunation (New or Full Moon, quarters)
2. A station (retrograde or direct)
3. An outer-planet ingress
4. A Moon ingress
5. Mansion or decan colour

A normal day is 5 slides:
- Hook: the day's headline event
- The Moon: phase, sign and mansion
- The main event explained
- The timing: what to do or avoid, framed as tradition, not a prediction
- A call to action

Big days can run to 7.

Writing rules:
- Present tense, plain words, no more than 25 words of body text per slide.
- Frame interpretation as tradition ("traditionally a time to...", "astrologers read this as..."). Never promise outcomes, and never give medical, legal or financial advice.
- If you name a source tradition (Picatrix mansions, Chaldean decans, Hellenistic sect), name it correctly or leave it out.

## 3. Render
Write `content.json` (`title`, `date`, `slides` with `kicker`, `head`, `body`, and an optional `glyph` such as ☉ ☽ ☿ ♀ ♂ ♃ ♄ ♅ ♆ ♇ ♈–♓), then:
```
python3 scripts/carousel.py content.json out/ --brand "@yourhandle"
```
This writes `out/slide-01.jpg…` at 1080×1350 and `out/9x16/slide-01.jpg…` at 1080×1920. The slides are JPEGs because TikTok photo mode rejects PNG.

Look at every slide before posting. Check that no text overflows the panel and every glyph renders (no empty boxes).

## 4. The Short (optional)
Hold each 9×16 slide for 4.5 s, crossfade them, and add licensed music:
```
ffmpeg -framerate 1/4.5 -i out/9x16/slide-%02d.jpg -i music.m4a -vf "fps=30,format=yuv420p" -shortest -c:v libx264 -crf 20 -c:a aac short.mp4
```
Slide 1 is the cover (thumbnail).

## 5. Captions
- **Caption:** under 500 characters. Hook line, the key times with their zone, one line of tradition, the call to action, then 3–6 hashtags (#astrology #moonphase #[sign]season…).
- **Short or TikTok:** a title under 90 characters, e.g. "Jupiter Stations Retrograde Tonight · The Sky Dec 12".
- **Facebook:** no links in the caption; put any link in the first comment.

## Checks before posting
- **Re-run `sky.py` for the posting date.** Don't reuse yesterday's file.
- **Every time on a slide matches the events list,** in the stated zone.
- **Glyphs match their bodies:** ♃ Jupiter, ♄ Saturn.
- **File names carry the date,** e.g. `sky-20261212-slide-01.jpg`.
