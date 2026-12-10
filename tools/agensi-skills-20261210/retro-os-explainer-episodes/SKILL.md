---
name: retro-os-explainer-episodes
description: Make educational vertical episodes styled as a Windows 95-era desktop. A sectioned script becomes an animated episode with an image viewer, a properties panel, a map locator, a terminal subtitle bar, narration-timed scene cuts, a sources end card and a stop code. Use for any explainer series on plants, stones, history, places or objects.
---

# Retro-OS explainer episodes

This is a nostalgic, high-retention format: the episode "is" a 1990s desktop. Files open, panels fill and a locator map pins places while the narrator talks. It works for any topic where each episode has facts, places and sources.

## 1. Script format
Write one script per episode as bracketed sections with rough times:
```
[TITLE, 0:00]
One line hook.
[FIRE, 0:12]
Paragraph...
...
[CLOSE, 2:40]
Sign-off and next-episode line.
```
Rules:
- 5–9 sections. Each middle section is one idea, 40–70 words.
- Leave a full breath (about 1 s) between paragraphs when recording, because the renderer cuts scenes on those pauses.
- Frame facts carefully: "historically used for", "tradition holds", "is typically used in". Never give dosing or medical promises. Include safety notes where a real risk exists.
- Every factual claim must trace to a source you can list on the end card.
- Count the sections before building. The page needs exactly one panel per section.

## 2. Page layout (1080×1920)
One self-contained HTML page:
- **Top window:** the series name, episode number and title, and a specimen data strip (name, family, scientific name, other names).
- **Image viewer window:** the episode art (a public-domain botanical plate, a photo you own, or generated art). It opens with a fake "Opening file… 44%" progress dialog.
- **Properties panel:** 5 rows of key: value for the current section.
- **Command panel:** VIEW, MAP, CULTURES, LORE, SHOP and SOURCES buttons. The current section's button lights up.
- **Locator map:** a lat/long grid with pinned places for the section, switching between regional and continental views.
- **Terminal bar:** the narration subtitle, typed out like a console, with a tiny sources line under it.
- **Taskbar:** a Start button and a clock.
- **Ending:** a "Shut Down Windows" dialog, then a crash-style end card with a QR code to the site, the full sources and a stop code (a memorable all-caps phrase per episode).

Expose `window.setT(t)` and a `?video=1` mode that turns off autoplay, so a renderer can seek frame-exactly.

## 3. Data per section
Generate the page from data, not hand-edits:
```python
PAGES = [dict(cmd='MAP', ptitle='Fire', rows=[['Tinder','shredded bark'], ...], view='regional', pts=['site_a','site_b']), ...]
PLACES = {'site_a': [36.68, -110.53, 'LABEL'], ...}
VIEWS = {'regional': [lon0, lon1, lat0, lat1], 'continent': [...]}
```
A builder script reads the script file, asserts the section count, fills the page template and writes the posts file (captions, title, voice script) and the render note.

## 4. Render
- Record the voice from the script in one continuous take.
- Detect the pauses with `ffmpeg -af silencedetect=noise=-35dB:d=0.7`, and map each section start to the nearest pause.
- Seek the page frame by frame with Playwright (`setT`) and take JPEG screenshots at quality 92. Encode one MP4 per section, join them with `concat -c copy`, then add the voice and ducked music.
- Before the full render, screenshot 6 moments (title, 30%, 50%, 70%, shutdown, end card) and check that nothing overflows, the right panel shows for each section and the map pins are visible.

## 5. Ship
- Cover: the episode art plus "EP N" and the title, on the series cover template.
- Caption under 500 characters, with the sources in the first comment.
- Once the series run ends, compile it into long-form (see the shorts-to-longform-compiler skill).
