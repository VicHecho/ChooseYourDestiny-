---
name: shorts-to-longform-compiler
description: Turn a run of vertical Shorts, Reels or TikToks into one 16:9 long-form YouTube video. Each episode plays centred on a blurred background with info and chapter panels, between title cards, intro and outro. It writes the YouTube chapter list and a thumbnail too. Use to repurpose an episode series into long-form.
---

# Shorts → long-form compiler

Long-form YouTube rewards watch time, and a finished run of 9×16 episodes is a long video waiting to happen. `scripts/compile.py` builds it in one pass.

What you get:
- **The video:** 1920×1080 at 30 fps, loudness-normalised to −14 LUFS for YouTube.
- **Each episode** plays centred, over a blurred, darkened copy of itself, so there are no black bars. A "Now playing" panel sits on the left and a chapter list on the right, with the current part highlighted. The chapter list scrolls for long series.
- **Cards:** a 6 s intro card, a 3 s title card before every part, and an 8 s outro card, with an optional music bed and cover art.
- **`out-chapters.txt`:** ready to paste into the description.
- **`out-thumb.jpg`:** 1280×720.

## Setup
`ffmpeg` and `pip install pillow`. It uses DejaVu fonts on Linux, Arial on macOS or Windows, or `font` and `font_bold` paths set in the plan.

## 1. Gather
- Put the final rendered episodes in one folder, in airing order.
- Add any licensed theme music and a transparent cover-art PNG if you want them on the cards.
- Check the episodes share a frame rate. The script re-times everything to 30 fps, but mixed sources are worth knowing about.

## 2. Decide the cut points
Most series repeat a sign-off, call to action or end screen in every episode. Seven of the same "follow for more" in a row kills retention. Set `end` per episode:
- `null`: play the whole episode.
- A number: cut at that second.
- `"autoN"`: cut just after the Nth-from-last pause in the narration (detected with `silencedetect`). For example, if every episode ends with a wallpaper plug and a close, `"auto2"` cuts after the content line before them.

Check one auto cut by ear before running the whole series.

## 3. Write `plan.json` and run
```json
{"series": "UTAH JUNIPER", "subtitle": "All 7 files", "footer": "yoursite.com",
 "outro": ["That's the series.", "New episodes daily."],
 "music": "theme.m4a", "art": "cutout.png", "accent": [0, 128, 128],
 "episodes": [{"file": "ep1.mp4", "title": "Meet the Tree", "end": "auto2"}]}
```
```
python3 scripts/compile.py plan.json series-longform-20261212.mp4
```
Each step writes its own file and the final join is renamed into place, so a stopped run never leaves a half-file under the final name.

## 4. Check before upload
- Pull frames at the intro, mid-episode 1, a title card and the outro:
  `ffmpeg -ss 12 -i out.mp4 -frames:v 1 f.jpg`
- Check that panel text fits, the right chapter is highlighted, and nothing repeats at the cut points.
- Listen to two transitions: no pops, and music never under speech.
- YouTube only shows chapters when the list starts at 0:00, has at least 3 entries, and every chapter is at least 10 s. The generated list meets this unless an episode is shorter than 10 s.

## 5. Listing
- **Title:** the series name, a hook, and "Full Series".
- **Description:** two lines of summary, the chapters, then the sources and links.
- **Thumbnail:** use `-thumb.jpg` or a custom one. Upload it as a regular 16:9 video, not as a Short.
- **When to post:** after the final episode has aired, so the Shorts feed the long-form.
