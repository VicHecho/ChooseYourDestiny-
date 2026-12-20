---
videomd: 1
name: the-zodiac-sag-ep18-final-20261219
description: 'A 58-second pixel-art explainer on the musical note assigned to Jupiter and Sagittarius, built entirely from code: one fact per beat, each added to the screen as it is spoken. Made with (inferred): code / template render 100%'
source:
  file: the-zodiac-sag-ep18-final-20261219.mp4
  sha256: b59c2cd960e18c6fa69260d1a51f1c22e47fe39906e01528ebf5e683410fb606
  duration: 58.3
  size: 1080x1920
  fps: 30.0
  aspect: '9:16'
shots: 8
tracks:
  transcript: video/transcript.vtt
lang: en
made_mix:
  code_render: 1.0
confidence: 0.926
readers:
- tools
- agent
open_questions: 2
generator:
  name: rea-video
  version: 0.1.0
---

# the-zodiac-sag-ep18-final-20261219.mp4

**Verdict** (inferred): code / template render 100%; real material used: UI screenshot (21.2s), product photo (3.4s), logo / brand mark (0.5s); audio: voice + music 156.6BPM (to confirm, leaning stock library music) + 1 sound effects; packaging: 12 subtitle lines
**What it says**: A 58-second pixel-art explainer on the musical note assigned to Jupiter and Sagittarius, built entirely from code: one fact per beat, each added to the screen as it is spoken.
**Narrative**: #01 set the scene → #02 grab attention → #03 add information → #04-06 deliver the conclusion → #07-08 call to action
**Made with** (inferred, by duration): code / template render 100%
**Remake**: code render / screen capture 8 shots → 1 code project
**Real material to collect**: 4 shots (43% of the duration), list in `video/remake.md`

## Next steps

- Remake: Capsule Cinema does the generation, assembly and checks. `rea-video remake <this dir>` hands over to it, does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- Code-rendered shots are best rebuilt in code by a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series), optionally on HyperFrames or Remotion, from the rhythm and key frames in `video/rhythm.md`; `rea-video code-remake <this dir>` only makes a quick draft for particles / data-visualisation pictures

## Open questions

- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separ…
- music source to confirm: most likely stock library music (52%); how to check is under “Sound”

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 823 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 724 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 212 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 621 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 553 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/packaging.md | 497 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 5861 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/transcript.vtt | 280 | Transcript: who says what, when · quoting speech, subtitles and voice-over
video/shots/*.md | 783 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 193047 | Full raw data · for programs; a model rarely needs it
shots/ | - | contact sheet, first and last frame of each shot · checking by eye
storyboard.jpg | - | storyboard of the whole video · the whole video at a glance
stems/ | - | voice, music and effects stems · listening, remaking the sound
sfx/ | - | a clip of each sound effect · finding matching effects
packaging/ | - | subtitle files, packaging timeline, sticker frames · remaking subtitles and packaging
frames/ | - | picture scenes: full-size frames, the drawn layer cut out and sampled, measurements · remaking rendered pictures
audio.png | - | waveform and beat chart · seeing the rhythm
```

## How to read

- One shot per line: `#<n> start-end (s) | key value | …`. A key ending in `~` is the tools' inference; keys without it are visible on screen or measured directly.
- `story` job in the story and the point · `seen` what is on screen · `act` acting (emotion, strength, face) · `camera` camera move · `overlay` overlays · `made~` how it was made (inferred) · `material~` where the material came from (inferred) · `remake` remake route · `flag` needs a second look
- Full detail for a shot is in `video/shots/<n>.md` (e.g. `video/shots/07.md`).
- What is “seen” can be checked against the frames; what is “inferred” is the tools' and image readers' judgement, with the basis in each shot file. When they disagree, trust the frames.
