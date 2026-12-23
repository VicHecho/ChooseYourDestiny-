# A Strange World · trailer v1 · shot list timed to the score · 20261220

Made by Claude in the "Hack The Matrix thread 2" chat on Sun Dec 20, 2026 (about 2:53 AM ET), after Vic approved score cue 05 and chose "Trailer" as the next step.

**Status (Wed Dec 23, 2026, about 5:40 AM ET): trailer v1 is built from the real renders.** 35 of the 36 rendered cuts are real; shot 10 ("Face to face", 0:50.8–0:56.5) is still the storyboard stand-in because vork refused one of its frames (see "Trailer v1" below). Music only: Vic skipped his live voice for now, and the narrator voice audition (`../voice-audition-20261223/`) is waiting on his pick. Length 2:00 (Vic, Dec 20). Storyboard approved by Vic (Dec 20, 3:29 AM ET).

## Trailer v1 (Dec 23, 2026)

- **File:** `strange-world-trailer-v1-20261223.mp4` on the **renders** branch (1920x1080, 24 fps, 2:00, 22.5 MB, about -16 LUFS). Sent to Vic in chat.
- **Built with:** `python3 make_storyboard_20261220.py REPO score-cue05.wav OUT.mp4 --renders RENDERS --final` (no labels, captions or timecode), from the 35 renders staged from the Mac mini. About 2.5 minutes in the cloud workspace.
- **The render:** Vic started `render_trailer_mac_20261220.sh auto` about 1:00 AM ET on Dec 23. The light check put the Man (29.6 of 30) and the Narrator (54.1 of 62) on target (gains: Man x2.16, Narrator x2.5), so their close-ups are brighter than on Dec 20. It finished about 4:48 AM ET.
- **Shot 10 failed:** vork stopped at frame 106 of 136 with "world fog optical depth cannot be certified over this ray distance ... frame refused", and a refused frame throws away the whole shot. Fix: `render_shot10_fix_20261223.sh` renders the shot in pieces around a refused frame (and tries a refused single frame with three other seeds; if all are refused, that one frame is left out and filled with the frame before it). Vic runs, on the Mac mini (about 25 minutes):
  `cd ~/cyd && git pull && bash strange-world/trailer-20261220/render_shot10_fix_20261223.sh`
  Then Claude stages `renders/shot10/`, joins it with `python3 join_shot10_pieces_20261223.py renders/shot10 135 10.mp4` and rebuilds the trailer (about 3 minutes).
- **Note for later `auto` runs:** the main script will try shot 10 again whole (and lose about 18 minutes if it is refused again). Run the fix script instead for shot 10.
- **Still stand-ins in v1:** shot 10 (until the fix), the guitar (shot 13, a drawing), the Informant's porch (a warm empty space), the Narrator's study (a green empty space); standing figures do not move.

## Storyboard video (v1)

- **File:** `strange-world/trailer-20261220/strange-world-trailer-v1-storyboard-20261220.mp4` on the **renders** branch (1080p, 2:00, 27 MB). It was also sent to Vic in chat.
- **Frames from it:** `storyboard-v1-frames-20261220.jpg` in this folder (22 moments on one sheet).
- **What it is:** every shot below in its place, cut on the drum hits of the score. The four characters are the real models, walking and running from their real clips, drawn with a quick flat renderer (`sw_char_20261220.py`). The sets are drawn stand-ins, except shots 2, 3 (two details) and 7, which use the low-res preview of the real Crossroads set. The case-file cards are the real ones. The three title cards are a first design. The draft narration shows as captions at the top.
- **What it is not:** a final render. It is for judging order, framing and timing before the Mac mini renders the real shots with vork.
- **Choices made without Vic** (he answered only the length): the Narrator is on screen (shots 9 and 15), and the brand card says "Coming soon". Both are one-line changes.
- **Rebuild:** `python3 make_storyboard_20261220.py REPO_DIR strange-world-score-cue05-20261220.wav OUT.mp4` (about 4 minutes; needs opencv, pygltflib, ffmpeg and `/tmp/zrender` built from `strange-world/characters/zrender_20261212.c`). Each shot is one `cut(...)` line near the end of that file.

- **Music:** `strange-world/music/strange-world-score-cue05-20261220.mp3` (2:00, approved by Vic for this show only).
- **Length:** 2:00, the full cue. A 60-second version is marked at the end.
- **Shape:** 16:9 master, with a 9:16 version from the same shots (the Crossroads scene already has both cameras).
- **Built from what exists:** the Crossroads set and the four rigged characters (walk and run clips), plus their case-file cards.
- **Machine-readable copy** (every in and out time, and every drum hit to cut on): `trailer-timeline-20261220.json` in this folder.

## Rendering the real shots (set up about 3:39 AM ET; first long render stopped for a fix at 5:35 AM)

Vic approved the storyboard as it is (Dec 20, 3:29 AM ET: "Good. Good. On screen. Go."): no shot changes, "Coming soon" stays, the Narrator is on screen.

The real 3D shots are rendered with vork on the Mac mini. Claude cannot start that itself: vork cannot be installed in the cloud workspace, and Claude is not allowed to type into Terminal on the Mac. **Vic runs one command on the Mac mini:**

```bash
cd ~/cyd && git pull && bash strange-world/trailer-20261220/render_trailer_mac_20261220.sh auto
```

**Where it stands (Dec 20, 5:55 AM ET):**
- First test (4:07 AM): 19 of 36 cuts rendered; the 17 with a standing figure failed on a fault in the standing-pose files (fixed).
- Second run (5:07 AM, `auto`): all 36 stills rendered with no errors (`mac-test-2-stills-20261220.jpg`), and the long render started at 1280x720, 16 samples (about 11 s a frame).
- **Problem found in those stills: every person came out as a black cut-out.** The character files leave `metallicFactor` at the glTF default of 1.0, so the path tracer treats skin and cloth as bare metal. The close-ups were also tighter than the storyboard, and the Man and the Seeker had no light on their faces (the moon is behind them). Places without people look right.
- **Fixed (commit b49ed29):** the scene generator writes matte copies of the models (metallic 0, roughness 0.85); the four close-ups are head and shoulders as in the storyboard (the Man from low on his left, with the moon half hidden behind his hat); small face lights for the Man and the Seeker; more light on the Informant's and the Narrator's empty sets.
- **New: the face lights set themselves.** `auto` now renders the test stills, measures one face per light with `lightcheck_20261220.py` (plain Python, nothing to install) and adjusts the light (up to 3 rounds, never more than 4x or less than 1/4 of the plan), then renders every still again that changed, then the videos. Targets, in levels of 255: Informant 85, Seeker 62, Narrator 62, the Man 30 (only just visible under the brim).
- **The render keeps finished work:** `scenes/keys.txt` has a key per cut (scene file plus the model files it uses). A video is redone only when its key changes. Videos from the first long render are kept for the shots without people whose scene is unchanged (`legacy-scene-shas-5a0b878-20261220.json`).
- **Third run (5:39 AM ET):** the fix works. The people take light: faces, skin and clothes show, and the close-ups are head and shoulders as in the storyboard, with the moon half hidden behind the Man's hat (`mac-test-3-stills-20261220.jpg`, `mac-test-3-closeups-20261220.jpg`). The Informant (84 of 85) and the Seeker (68 of 62) came out on target. The light check worked out the right changes for the Man (18 of 30, light x2.16) and the Narrator (30 of 62, x2.5), but a comment had swallowed the line that saves them, so the film started without them. Fixed in commit b9caf51.
- **Vic's call (5:52 AM ET): "It can run for now."** The render started at 5:41 AM keeps going with the darker Man and Narrator; it should end around noon ET. A check-in is set for 12:15 PM ET to look at it and, if every shot is done, build the trailer from the renders.
- **Later, to brighten the Man and the Narrator** (redoes only 01d 08b 08c 09 13d 15c 15d, about 45 minutes with the test): once the render has finished, run `cd ~/cyd && git pull && bash strange-world/trailer-20261220/render_trailer_mac_20261220.sh auto`. While it is still running, use a new Terminal window and put `pkill -f render_trailer_mac_20261220.sh; pkill -f "vork render scenes/"; sleep 10;` in front.
- Wide night shots (10, 11, 12a, 14) stay near-silhouettes against the fog. That is darker than the storyboard but reads as night; a fill light for them is an option for v2.

- **`auto`** (overnight): test stills and light check (about 5 minutes), then every cut as video, 1280x720 and 16 samples unless changed (up to about 7 hours). Safe to stop and start again.
- **`test`**: only the stills and the light check. Results land in `~/cyd/strange-world/trailer-20261220/renders/test/`. Claude has read access to `~/cyd` and looks at them there.
- **`film`**: only the videos. **`speed`**: times one frame at five settings.
- **Then** Claude (or any chat) builds the trailer from the renders: `python3 make_storyboard_20261220.py REPO SCORE.wav OUT.mp4 --renders renders --final`. Any cut without a render keeps its stand-in.

Measured on the Mac mini (one 1280x720 frame of cut 11): path 32 samples 19.2 s, path 16 samples 10.8 s, path 960x540 16 samples 6.7 s, final 19.2 s, previs 1.6 s (grey clay, no fog: not usable for the film).

| File in this folder | What it does |
|---|---|
| `gen_trailer_scenes_20261220.py` | Writes the 36 vork scene files into `scenes/` (the Crossroads pilot set, the real characters, a camera per cut) |
| `render_trailer_mac_20261220.sh` | Runs vork on the Mac mini: `auto`, `test`, `film` or `speed` |
| `lightcheck_20261220.py` | Measures the faces in the test stills and sets the four face lights (`renders/gains.json`) |
| `legacy-scene-shas-5a0b878-20261220.json` | Which people-free scenes the first long render used, so those videos are kept |
| `make_storyboard_20261220.py` | Builds the trailer video; uses real renders where they exist |
| `bake_stand_20261220.py` | Made the standing-pose models (`strange-world/characters/SW-*/SW-*-stand-20261220.glb`): arms lowered, no skeleton needed |
| `sw_char_20261220.py` | The quick character renderer used for the storyboard |

Still stand-ins after the render: the guitar (shot 13, no model), the Informant's porch (she is in a warm empty space), the Narrator's study (a green empty space), and standing figures do not move (no idle animation yet).

## The shots

Every shot starts on a bar line of the score, so the cuts land on the heavy drum hits.

| # | Seconds | Name | On screen | Needs |
|---|---|---|---|---|
| 1 | 0.0–2.8 | Cold open | Black. On the hit: text card "CHOOSE YOUR DESTINY PRESENTS". Three flash frames on the three toms: lantern flame, signpost, hat brim. | title card (to make); 3 stills from the Crossroads set |
| 2 | 2.8–8.5 | The place | Wide: the moonlit crossroads, camera creeping down the road through ground mist. The lantern flickers on the snare. | Crossroads set, cam_wide move (exists as the pilot shot) |
| 3 | 8.5–14.1 | Details | Lantern on the fence post, close. Cut to the leaning signpost on the snare. Dead oak and fence on the two toms. | Crossroads set, 4 new camera angles |
| 4 | 14.1–19.8 | The Seeker | He walks down the road toward the crossing, seen from behind, guitar in hand, lantern at his side. On the snare: front view, medium. | SW-P02 walk clip in the Crossroads set; guitar prop (not built yet) |
| 5 | 19.8–25.4 | The Informant | The elder who tells the story. Slow push in on the snare. | SW-P03. Her porch set does not exist yet: use her case-file card, or the model lit warm against black |
| 6 | 25.4–33.9 | Case files | Three case-file cards land on the three thuds: The Seeker, The Informant, The Man at the Crossroads. Snare and toms, then cut to black. | cards SW-P02, SW-P03, SW-P01 (exist, 1080x1350) |
| 7 | 33.9–43.8 | The figure appears | Quiet. The empty crossroads, slow push toward the crossing. A man in a long coat and wide hat fades in where the roads meet. The lantern dips on the two soft kicks. | Crossroads set + SW-P01 standing (replaces the stand-in figure) |
| 8 | 43.8–45.2 | Four toms | Four jump cuts, each closer on the figure: full, waist, hat brim, black. | same set-up as shot 7, 3 framings |
| 9 | 45.2–50.8 | The Narrator | Vic's Matrix guy walks out of the dark toward camera, long coat, green rim light. | SW-H01 walk clip, dark study or black void, green light |
| 10 | 50.8–56.5 | Face to face | Wide profile two-shot: the Seeker stands facing the Man at the crossing, mist between them. | SW-P02 + SW-P01 in the Crossroads set |
| 11 | 56.5–62.1 | The Man | Low angle. He walks slowly toward camera; the hat brim hides his face. | SW-P01 walk clip (slowed), Crossroads set |
| 12 | 62.1–67.8 | Running | The Seeker runs down the road. The Informant's face cuts in on the two snare hits. Three toms: three quick road shots. | SW-P02 run clip; SW-P03 as in shot 5 |
| 13 | 67.8–79.1 | Montage | The hook starts again. One shot per thud: the guitar, the lantern flaring, the Seeker's face, the hat brim tilting up. | guitar prop (not built yet); Crossroads set; SW-P02, SW-P01 close |
| 14 | 79.1–88.9 | The bargain | Slow push on the two figures at the crossing. The Narrator's last line. | as shot 10, slow camera move |
| 15 | 88.9–90.3 | Four faces | Four flash cuts on the four toms: Seeker, Informant, the Man, the Narrator. | 4 close framings (models or cards) |
| 16 | 90.3–101.7 | Title | On the final hit and gong: "A STRANGE WORLD". | title card (to make) |
| 17 | 101.7–112.0 | Brand and date | On the distant timpani: "CHOOSE YOUR DESTINY" and the release line. The pulse returns. | title card (to make); release line from Vic |
| 18 | 112.0–120.0 | Out | The lantern goes out. Black. | Crossroads set, lantern energy to zero |

## How it follows the music

| Score | Seconds | Trailer |
|---|---|---|
| Hit, three slow toms | 0.0–2.8 | Presents card, three flash frames |
| Part A: hook, sparse thuds | 2.8–33.9 | The place, then the people, then their case files |
| Breakdown: almost no drums | 33.9–45.2 | The figure appears at the crossroads |
| Part B: a thud on every downbeat | 45.2–90.4 | The host, the meeting, the chase, the bargain. One cut per thud at the fastest |
| Final hit, gong, held chord | 90.4–120.0 | Title, brand and date, the lantern goes out |

## Narration (drafts for Vic to rewrite in his own words)

These are placeholders so the timing can be judged. They say nothing specific about the accounts; Vic knows the source and should replace them.

| Over shot | Seconds | Draft line |
|---|---|---|
| 2–3 | 3.5–13 | "There are places where two roads meet, and people have always said the same thing about them." |
| 4–5 | 15–24 | "In the 1930s, people across the South told what they had seen there. Someone wrote it down." |
| 7 | 35–43 | "What would you ask for, if someone was waiting?" |
| 14 | 80–88 | "These are the stories they told. Decide for yourself." |

Leave 45 to 80 s without narration: that is where the music is fullest.

## What exists and what is missing

| Item | State |
|---|---|
| Score | Done (cue 05) |
| Crossroads set | Exists with stand-ins: the oak is procedural, the ground is flat colour, the figure is a primitive silhouette |
| Four characters, rigged, walk and run | Exist (`strange-world/characters/`, Meshy rigs, Mixamo skeleton). No finger bones, so no hand close-ups |
| Case-file cards | Exist for the Seeker, the Informant and the Man. None for the Narrator yet |
| Title cards (presents, title, brand and date) | To make. Claude can make these in the cloud workspace |
| The Informant's porch | Not built. Shots 5 and 12 use her card or the model against black until it is |
| Guitar prop | Described in the cast file, not modelled. Shots 4 and 13 need it or a substitute |
| Narration | Vic to write and record |
| Rendering | vork on the Mac mini (it is not installed in this cloud workspace) |

## 60-second version

Shots 1, 2, 4, 6, 7 and 8, then straight to the title (16) and the brand card (17).
It needs a 60-second edit of the score: 0.0 to 45.2 s as it is, then the final hit and chord. Claude can render that edit from the score script on request.

## Questions for Vic

1. ~~2:00 or 60 seconds for the first trailer?~~ **2:00** (Vic, Dec 20).
2. The release line on the brand card (a date, "coming soon", or nothing)? The storyboard uses "Coming soon".
3. Should the Narrator appear in the trailer (shots 9 and 15), or stay a voice only? The storyboard shows him.
4. After watching the storyboard: which shots to change, drop or reorder (give the time shown in the top right corner)?
