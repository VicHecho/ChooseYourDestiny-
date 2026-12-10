---
name: handwriting-glyph-font-kit
description: Turn hand-drawn letters into a consistent glyph set and an installable font. It scans and cuts letters, normalises size and baseline (fixing oversized or off-weight letters), builds a word-setter for titles and exports to TTF. Use for hand-lettered brands, title cards, drippy or brush lettering, or "make a font from my handwriting".
---

# Handwriting → glyph font kit

A hand-lettered look is a brand asset, but drawn letters drift in size, weight and baseline. This skill turns a sheet of hand-drawn letters into:
1. a clean PNG glyph set with metrics, for setting titles in images and video
2. optionally, an installable TTF or OTF font

## 1. Draw and scan
- Draw A–Z, a–z (optional), 0–9 and `. , ! ? ' - &` on plain paper with a dark marker, or on a tablet on a white canvas.
- Use guide lines: a baseline, cap height, and the x-height if lowercase. Draw letters about 3–5 cm tall.
- Scan at 600 dpi, or take a flat, evenly lit photo, then deskew it.

## 2. Cut the letters
```python
# threshold, find connected components, group by row, crop with padding
from PIL import Image; import numpy as np; from scipy import ndimage
im = np.array(Image.open('sheet.png').convert('L')) < 128
lab, n = ndimage.label(ndimage.binary_dilation(im, iterations=6))  # dilate so dots and drips join their letter
boxes = ndimage.find_objects(lab)
```
- Sort the boxes into reading order. Map each to its character from the known sheet layout.
- Save each as a transparent PNG (`a.png`, `B.png`, `excl.png`), with the ink colour set to pure white or black and anti-aliased edges kept.

## 3. Normalise
Measure every glyph: ink height, width, stroke weight (from the distance transform) and baseline (the lowest ink row, ignoring drips and descenders). Then:
- Scale each letter so its cap height matches the median. A letter that came out oversized gets scaled down, keeping the original as `x-v1-oversized-<date>.png`.
- Align baselines. Drips and descenders may hang below.
- Flag weight outliers (more than ±20% from the median stroke): redraw them, or thicken or thin them with a dilate or erode of 1–2 px.
- Write `glyphs.json`: per glyph, its width, ink height, baseline offset, advance width (ink width plus side bearings) and any manual kerning pairs (AV, To, LT…).
- Make a before/after contrast sheet of any fixed letters.

## 4. Set words
A setter function takes text, size and colour, places glyphs using the advances, kerning and baseline offsets from `glyphs.json`, adds a small random ±2° rotation or ±3% scale jitter if you want a hand-made feel, and returns a transparent PNG. Use it for titles, bumps and thumbnails.

Always render a test pangram and the brand's real titles, and look at them at full size and at thumbnail size.

## 5. Export a font (optional)
- Trace each glyph to vectors: `potrace` (bitmap → SVG), with smoothing.
- Build the font with FontForge's Python API: import the SVGs into their code points, set the ascent and descent from the cap height, set advances from `glyphs.json`, add kerning, then generate the TTF.
- Test it in a text editor at 12–200 pt. Check overlapping contours and the direction of holes (e.g. O and A).
- Licence: the creator owns their handwriting font. Ship it with a short licence text.

## Deliverables
`glyphs/` (PNGs plus `glyphs.json`), `setter.py`, the test sheets, and optionally `<Brand>Hand-Regular.ttf`. All files are dated, with originals kept as `-v1`.
