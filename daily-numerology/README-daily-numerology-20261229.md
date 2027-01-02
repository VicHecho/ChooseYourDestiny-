# Daily Numerology · how each day is made (from Jan 1, 2027)

Vic, Dec 28–29, 2026: Daily Numerology replaces Hack The Matrix. It uses the book's daily codes (shopify/book/codes-31.json), worked out through numerology, in the Holo Chrome look. **1 Short + 1 Full Day video a day.** Day 1 was approved on Dec 29.

## What goes out each day
| Post | Time (ET) | Where |
|---|---|---|
| Short, 59 s, 9x16 | 8:00 AM | Instagram Reel + TikTok (one post), Threads, Facebook Reel, YouTube Short |
| Full Day, ~5–6 min, 16:9 | 8:30 PM | YouTube (regular video, chapters in the description), Facebook (video post) |

No spillover: a day that missed its own date is dropped.

## Look and sound (approved)
- Holo Chrome: pastel aurora, chrome numbers, glass panels; colours follow the day's planet (Sun–Sat). Wired-style number field, grid and flower of life in the background; affirmation pop-ins.
- Voice: Kokoro af_heart (dn_tts_20261229.py). It fixes "project" so it is said as the verb (pro-JECT).
- Music (Vic, Jan 1, 2027: "The full day video gets our music. Shorts videos get Htm music pool"): from Jan 2 every Short gets one of the Hack The Matrix-era TikTok tracks in music-pool/ and every Full Day one of our own tracks, the next one in each list every day (daily-numerology/music-rotation-20270101.json). dn_render_day and dn_rerender_day add it at the end with tools/dn_add_bgm_20270101.py: music about 12 dB under the voice, dipping a little more while the voice speaks, 0.6 s fade in, 2 s fade out. Day 1 (Jan 1) aired without music. To change a track or the level, edit the rotation file; only tracks from music-pool/README-approved-music-20261220.md.
- The Short ends with the spinning pixel sea-goat ad for The Zodiac.

## Wording rules (Vic)
- Never say the codes are "from the book" (impersonal). They are number codes from a concentration technique made popular in Russia a few decades ago; the Full Day says so once, in those words (Vic, Jan 1, 2027).
- Never "The book calls day N …". Say "Day N is <module>" (Vic, Jan 1, 2027: "Day 1 is foundation is good enough"). dn_day_build rewrites it if a notes file slips.
- The exercise line is always: "Hold the codes in your mind's eye, say them out loud or project them nearby."
- Plain words only: no Hack The Matrix jargon ("Operator", "hack", "simulation", "transmission", "matrix", "protocol").
- The book itself can be quoted (THE BOOK · DAY N · MODULE) and its pages walked through in the Full Day.

## How a day is built (Claude)
1. Read the day's book pages: `python3 tools/htm-pipeline/pages.py <6N-1> <6N+1>` (Day N's pages; N = day of the month).
2. Write the day's notes JSON (schema at the top of tools `dn_day_build_20261229.py`; follow the latest `daily-numerology/<date>/dn-dayNN-notes-*.json`):
   hook (≤ 9 words) and hook_voice (numbers spoken as words), read_line (one plain sentence tying the day number to the two code numbers), book_line (≤ 16 words quoted from the day's pages), module, anchor (the day's focus point from the method, e.g. "the little finger of your right hand"), sign (2–3 words, `<br>` between lines), brief / primary / expansion (page label, title, 2–4 lines, voice ≤ 90 words each, in plain words from the day's pages), recap_last.
3. `python3 daily-numerology/tools/dn_render_day_20261229.py <repo> <date> <notes.json>` (about 20 minutes): scripts, posts (with Full Day chapters), both covers into `daily-numerology/<date>/`; both videos into `/tmp/dn-<date>/final/`.
4. Look at a few frames of each video (ffmpeg -ss … -frames:v 1).
5. Commit `daily-numerology/<date>/` to main; push the videos with `bash daily-numerology/tools/dn_push_renders_20261229.sh <repo> daily-numerology/<date>/final <short.mp4> <fullday.mp4>` (prints the renders commit SHA).
6. Schedule the six posts in Metricool (brand 7826182, America/New_York) with raw.githubusercontent.com URLs pinned to the commit SHAs, exactly like Day 1 (see the Day 1 posts file and the "Daily Numerology build & schedule" scheduled task).

## Setup in a fresh workspace
- `pip install kokoro-onnx soundfile --break-system-packages`
- Models into /home/claude/kokoro-models: `curl -L -o kokoro-v1.0.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx` and the same for `voices-v1.0.bin`.
- Playwright (python) with /usr/bin/google-chrome, ffmpeg, fonts in /mnt/skills/examples/canvas-design/canvas-fonts/.

## Files
- tools: dn_numbers (the numbers), dn_day_build (scripts + posts from notes), dn_short_build + dn_film (Short), dn_long_build (Full Day), dn_tts (voice), dn_render_day (all of it), dn_push_renders (renders branch).
- Day 1: daily-numerology/2027-01-01/ (approved sample). Sample work: daily-numerology/sample-20261228/.
