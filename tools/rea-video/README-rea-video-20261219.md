# rea-video in our stack · first run and what it found · 20261219

Written by Claude in the "Hack The Matrix thread 2" chat on Sat Dec 19, 2026, for Vic and for any other chat that picks this up.

**In short**
- rea-video works in a Claude cloud chat with no extra setup beyond a five-minute install. It is free in its offline mode.
- On our own video it got the cut times and the voice timing right, and got the captions, shot count and music source wrong.
- Checking its numbers against the episode's source turned up a real problem in **our** renderer: scene cards on The Zodiac arrive late against the voice. A tested fix is in this folder as a patch. **It has not been applied.**

---

## 1. The finding that matters: Zodiac scene cards are late against the voice

**What happens.** `tools/zodiac_render_mp4.py` decides when each scene card appears by matching sentences of the voice script to pauses in the voice file. It works through the sentences one at a time. When one sentence takes a pause that belongs to a paragraph break, every later match shifts, and the next card comes in late.

**Two things trigger it.**
1. The title line. "Sagittarius, episode eighteen: Sound." is split at the colon, so "Sound." becomes a one-word sentence. With no pause before it, it takes the long pause that belongs to the next paragraph.
2. The bump. Its second sentence ("Jupiter is humming.") takes the pause between the bump and the promo, so the promo paragraph finds no pause and is placed by a guess.

**What a viewer sees, Episode 18 (Dec 19).**
- The voice starts "Listen under the music" at 36.81 s. The card appears at 38.07 s, 1.3 s later.
- "JUPITER IS HUMMING." starts typing at 41.4 s. The voice finished saying it at 39.35 s.
- The wallpaper card appears at 42.08 s, 0.7 s after the voice starts "Grab the free Sagittarius wallpapers", and its caption chip still reads "JUPITER IS HUMMING".
- Captions for the last sentence before the bump run up to 3 s behind the voice ("HERTZ" is on screen at 38.0 s; it was spoken by 34.84 s).

**How far each cut lands from where the renderer means it to be** (0.2 s before the voice starts the paragraph; positive = card late; the end card is on time in all seven):

| Episode | Date | Main card | Bump card | Promo card | Bump's 2nd sentence typed late by about |
|---|---|---|---|---|---|
| 12 | Dec 13 | 0.00 | 0.00 | +0.80 s | 2.2 s |
| 13 | Dec 14 | +1.44 s | 0.00 | +0.59 s | 1.9 s |
| 14 | Dec 15 | 0.00 | 0.00 | +0.81 s | 3.0 s |
| 15 | Dec 16 | +1.33 s | 0.00 | +1.12 s | 2.5 s |
| 16 | Dec 17 | +0.65 s | 0.00 | +0.35 s | 1.5 s |
| 17 | Dec 18 | 0.00 | 0.00 | +0.54 s | 1.9 s |
| 18 | Dec 19 | +0.29 s | +1.46 s | +0.92 s | 3.1 s |

So every one of the last seven episodes has the bump's second sentence and the promo card late, and three of them (13, 15, 18) have a card arriving more than a second after the voice starts it. The last column is approximate.

**How this was checked.**
- Episode 18: frame strips from the published MP4, the voice file's pauses, and rea-video's speech timing all agree. Re-running the renderer's own timing code on the voice file reproduces the published cut times (8.91, 38.07, 42.08, 45.50 s) to within one frame.
- Episode 15: scene detection on the published MP4 finds cuts at 9.1 s and 29.5 s, matching the predicted 9.09 s and 29.48 s.
- Episodes 12 to 17: where the voice starts each paragraph was identified from a transcript of the voice file (so it does not depend on either timing method), then taken from the pause that ends just before it.

**The fix (ready, not applied).** `zodiac_render_timing_fix_20261219.patch` changes one block of the renderer: it fixes the four paragraph breaks first (the longest pauses, in order, near where they should fall) and then places sentences only inside their own paragraph. If a voice file has no clear paragraph pauses it falls back to today's method.

| | Worst cut error across Episodes 12–18 | Cuts within 0.3 s of plan (of 28) |
|---|---|---|
| Today's renderer | 1.46 s | 17 |
| With the patch | 0.00 s | 28 |

- Tested: the renderer's real timing and caption code, before and after, on all seven voice files. Captions stay in order and the video length is unchanged.
- Not tested: a full render. That needs Chromium with Google Fonts, which this chat cannot reach.
- To apply, from the repo root: `git apply tools/rea-video/zodiac_render_timing_fix_20261219.patch`
- Published episodes are not affected by applying it; only future renders change.
- Check before applying: whether Choosebot runs this copy of the script or its own, and whether the Capricorn engine (from Dec 22) and The Apothecary use the same script.

**A check that can run before every render** (reads files only, changes nothing, exits with an error code when a cut is more than 0.3 s off):

```bash
python3 tools/rea-video/zodiac_timeline_check_20261219.py the-zodiac/<date>/<posts file>.md <voice file>.wav
```

---

## 2. What rea-video is

- GitHub: https://github.com/JuneYaooo/rea-video · Apache-2.0 · version 0.1.0 (commit 9512756, Dec 18, 2026).
- It takes a finished video file and writes a shot-by-shot breakdown: how each shot was made, cut times, speech with timings, music tempo, separated voice / music / effects tracks, and a plan for making something similar.
- Its own README says it is for learning structure and pacing, and not for re-posting other people's footage, music, characters or likenesses.

## 3. How to run it in a Claude cloud chat

The workspace is per chat, so each chat installs it once. Python 3.13, ffmpeg and Chrome were already there in this one.

```bash
git clone --depth 1 https://github.com/JuneYaooo/rea-video /home/claude/ext/rea-video
python3 -m venv /home/claude/venvs/rea
/home/claude/venvs/rea/bin/python -m pip install -e "/home/claude/ext/rea-video[ocr,asr]"
export REA_VIDEO_HOME=/home/claude/rea-work/home REA_VIDEO_MODELS=/home/claude/rea-work/models REA_VIDEO_LANG=en
R=/home/claude/venvs/rea/bin/rea-video
$R prefs lang en
```

- `scripts/install_skill.sh` was **not** run, so nothing was linked into the agent's skills folders. The plain install above is enough.
- Before running it, the installer was read and the code was searched for network calls. The only ones found are model downloads and the optional vision-model API.

Breaking a video down (the agent looks at the pictures itself, so no paid vision model is needed):

```bash
$R survey VIDEO.mp4 -o out/NAME      # prints pictures to look at and an answer file; fill it in, run again until "done"
$R decompose VIDEO.mp4 -o out/NAME --lang en
$R summary out/NAME/breakdown.json
$R review out/NAME                   # per-shot questions; fill in review_answers.json from the shot pictures
$R apply-review out/NAME --by claude --lang en
python3 tools/rea-video/single_file_report_20261219.py out/NAME report-NAME-YYYYMMDD.html   # one file with pictures inside
```

Other useful commands: `$R asr FILE` (speech with timings, about 3 s for a 45 s voice file), `$R stems FILE -o DIR` (voice / music / effects tracks), `$R tiles VIDEO --start A --end B --every 0.1 -o strip.jpg` (frame strips for a close look at a cut).

**Time and size, measured on the 58 s episode with 2 CPU cores**
- Survey: about 10 s for the first round; three rounds in all.
- Decompose: 11.5 minutes the first time, which includes about 470 MB of model downloads. A second run was not timed.
- Output folder: 67 MB (mostly audio tracks and frames). Only the small text files and one single-file report were kept in the repo.
- One model download failed (face detection, host not allowed here). Nothing we needed depended on it.

## 4. How it did on our own video (The Zodiac, Sagittarius Ep 18)

| What it reported | Truth | Verdict |
|---|---|---|
| 100% code render | Built from an HTML page, frame by frame | Right |
| Cuts at 0.5, 8.93, 38.1, 42.1, 45.5 s | Renderer's cuts 8.91, 38.07, 42.08, 45.50 s after a 0.6 s logo flash | Right, within one frame |
| Speech lines with start and end times | Voice file pauses | Right, within 0.03 s at the paragraph starts |
| Background colour #0a071c | #0A071C in the page's CSS | Right |
| 8 shots | 6 scenes | Wrong: split the bump card in three where its text box grows |
| 12 subtitle lines | About 46 caption chips plus the dialog box text | Wrong: could not read our pixel font and listed the background pattern's labels (Sn50, IX, G#) |
| "UI screenshot" material | The stat card is drawn in code | Wrong |
| Music "leaning stock library", 157 BPM, F major | Our own Sagittarius theme; tempo and key not on record in the repo | Source wrong; tempo and key unchecked |
| 1 sound effect at 35.4 s | We add none | Most likely the music, heard while the voice is silent |
| Names in the transcript | "Hans coup's toe" is Hans Cousto; "so Fggio" is solfeggio | Wrong spelling, good timing |

Also measured here with ffmpeg: integrated loudness of the episode is -15.0 LUFS, which is the renderer's target.

In the report, "What makes it work" and the shot descriptions were written by Claude during the review step. The tool supplies the measurements.

## 5. What to use it for

- **Timing checks on our own videos.** Its speech timing plus cut times is what exposed the late cards. The small checker in this folder now does that check without rea-video.
- **Studying someone else's video** when Vic supplies the file: cut rhythm, how long the hook runs, when text appears, music tempo, and separated tracks. This chat cannot download from TikTok or YouTube.
- **Not for** reading our pixel-font captions, telling where music came from, or judging real versus AI footage without a second look. Its real-versus-AI call is a lean, not a fact.

## 6. Files in this folder

| File | What it is |
|---|---|
| `README-rea-video-20261219.md` | This note |
| `zodiac_timeline_check_20261219.py` | Pre-render timing check for a Zodiac episode |
| `zodiac_render_timing_fix_20261219.patch` | Proposed fix for `tools/zodiac_render_mp4.py`, not applied |
| `timing_fix_test_20261219.py` | The before-and-after test used for the table in section 1 |
| `single_file_report_20261219.py` | Turns a rea-video report folder into one HTML file |
| `runs/zodiac-sag-ep18-20261219/the-zodiac-sag-ep18-rea-video-report-20261219.html` | The full report on Episode 18, with Claude's notes at the top |
| `runs/zodiac-sag-ep18-20261219/VIDEO.md` and `video/` | The same breakdown as short text files for an agent to read |
| `runs/zodiac-sag-ep18-20261219/review_answers.json` | Claude's per-shot review answers |

Left out of the repo to save space: the storyboard, frame strips, audio tracks and `breakdown.json` that `VIDEO.md` points to. They can be regenerated with the commands in section 3.
