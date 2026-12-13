---
name: pixel-zodiac-series
description: Run a daily zodiac video series in a Game Boy Advance pixel-art style, with one sign per season. It covers a season calendar, episode topics (myth, ruler, decans, stones, tarot), sprite-style scenes, captions, covers and wallpapers. Use for any zodiac, horoscope or astrology education series.
---

# Pixel zodiac series

This is a daily astrology education series with a strong visual identity: every episode looks like a scene from a 2000s handheld RPG. Each sign gets a run of episodes during its season.

## 1. Season calendar
- Run from the Sun's ingress into the sign to its next ingress, about 30 days. Get the exact dates from an ephemeris (e.g. `ephem`), never from memory.
- Plan one episode per day, drawing on a topic bank so seasons feel consistent:
  - **Myth:** the sign's constellation myth, with named classical sources (Ovid, Hyginus, Eratosthenes).
  - **The ruler:** the traditional and modern rulers.
  - **The decans:** the three 10° faces with their Chaldean rulers and the tarot minors of the Golden Dawn attribution.
  - **Stones, herbs and colours:** framed as tradition.
  - **Body:** zodiacal melothesia (e.g. Sagittarius governs the hips and thighs), framed historically.
  - **The sign's planets:** ingresses, stations and aspects happening this season, computed fresh.
  - **Famous lore:** fixed stars, mansions, the sign in art.
- Write `season.json` with the date, topic, a hook and the sources for each episode.

## 2. Look
- A 240×160 base canvas scaled ×4.5 to 1080×720, placed on a 1080×1920 frame with a UI border, which reads like a GBA screen.
- One palette per sign (16–32 colours) and one pixel font (e.g. Press Start 2P or Pixelify Sans, both under the SIL Open Font License).
- Recurring elements:
  - an RPG dialogue box for the narration
  - a sprite "guide" character (original, never a franchise character)
  - the sign's glyph as a pixel icon
  - scene backdrops: temple, sky, library and so on
- Animation: tile scrolling, sprite bobbing, typewriter text and screen-shake for reveals. Keep it at 30 fps.

## 3. Episode build
- Voice script of at most 140 words, in the format: hook → 3 facts → a takeaway or ritual framed as tradition → next-episode tease.
- An HTML or canvas scene with `window.setT(t)`, rendered frame-exactly with Playwright (JPEG screenshots, quality 92). Cuts snap to the voice pauses.
- Captions burned in the dialogue box.
- Music: chiptune that you own or that's licensed, ducked under the voice.

## 4. Extras per season
- **Cover template:** the sign glyph, "EP N" and the topic, in the sign's palette.
- **Wallpapers:** phone 1170×2532 and desktop 2560×1440, in the sign's palette. These are good shop items or free lead magnets.
- **Season trailer:** a 30 s cut of the best moments, posted 2 days before the ingress.

## 5. Accuracy
- Positions, dates and times always come from an ephemeris run for that day, in the audience's stated time zone.
- Myths and attributions are named with their source; where traditions differ (e.g. modern versus traditional rulers), say so.
- Interpretation is framed as tradition, never as a guarantee.
