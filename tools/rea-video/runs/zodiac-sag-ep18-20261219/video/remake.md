---
videomd: 1
part: remake
tokens: 5849
---

## Remake plan

### Step by step

This is a motion-graphics explainer. Do the steps in this order; the detail for each is in the matching subsection below.

1. **Write the content**: write yours in the same 5 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (logo / brand mark, UI screenshot, product photo) needs the original files, listed under “What to prepare”
3. **Voice**: the original is TTS voice-over; record it yourself or use TTS; 14 lines with their pace in the script table under “Sound”
4. **Motion graphics**: have the agent make an editable first version and change the text and pictures on top of it rather than starting from scratch; the first version is only a start, where it differs from the original is under “Code build”
5. **Subtitles and styled text**: import `packaging/subtitles.srt` and replace the words; timing and style under “Packaging layer”
6. **Music**: find a track at the same tempo and mood (source: to confirm, about 157 BPM, F major)
7. **Sound effects**: 1; place similar ones from a library at the times under “Sound”
8. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

**code render / screen capture 8 shots → 1 code project**

### Code composition

Have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code as one project, optionally on an HTML video framework such as HyperFrames or Remotion: cuts, transitions and each shot's key frames from "Rhythm and key frames", layout, colours and elements from the scenes below. Text and UI are 100% controllable, changing copy is a data change.

- Part 1: shots #1–#8 (0.0–58.3s)

Remake assets (all in the report folder; hand them over together with the data below to whoever writes the code, or to an LLM):
- `shots/shot_XXX_first.jpg` / `_last.jpg`: first / last frame of each shot at full size, for layout, type size and margins
- `shots/shot_XXX_strip.jpg`: key frames about every 0.5 s, to follow the animation
- `shots/shot_XXX_elements.jpg` and `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`: full-size crop of every element once settled, numbered as in the motion timeline; redraw shapes from them, cut out icons, logos and illustrations that cannot be redrawn
- `packaging/overlays.ass`, `packaging/timeline.json`: timing, position and colour of the text

How to build the pictures (by the measured picture type):
- glow on dark: Dark ground + gradient-filled text / lines, glow from two stacked CSS drop-shadows or an SVG feGaussianBlur, brightness breathing per frame
- particles / point cloud: Three.js particle system (points sampled on the target shape, morph between shapes, bloom), rendered frame by frame with @remotion/three

Particle shots: what shape the particles form in each shot and how it moves decides whether the remake works; chapter cards, labels and counters go in an HTML layer on top. Build shot by shot from the table below, not one shared background.

| Shot | Time | Build | Picture | Camera | Colours | On-screen text |
|---|---|---|---|---|---|---|
| #1 | 0.0–0.5s | glow on dark | Half-second brand flash: the glowing blue-white CHOOSE YOUR DESTINY dripping wordmark with a sword and a flower, centred on black, then a short dissolve into the title card. | push in 8%/s, picture drifts up | ground #000002 ·  | — |
| #2 | 0.5–8.9s | particles / point cloud | Game-style character sheet on the repeating pixel-art pattern of small orange flames, yellow leaves, purple archer/centaur glyphs and the labels Sn50, G#, IX and 9 on a near-black navy ground, drifting slowly. a fixed pixel HUD bar at the top: THE ZODIAC / LV 9 · FIRE · MUTABLE on the left, SAGITTARIUS · 240°–270° on the right. Centre panel: SAGITTARIUS in blue, rows RULER Jupiter · Thu, PLANET TONE 183.58 Hz · F#, SIGN NOTE G#, FIRE / AIM / LUCK bar meters, ITEM oak · acorn, BODY hips · thighs. Below it a framed title EP 18 SOUND in large blue pixel type. A caption chip with an emoji pops in under the title, and an RPG dialog box at the bottom types the narration line letter by letter. | static | ground #0a061e · #2a1f3c #4d407b #675356 #b1adc4 · drawn #9c82e9 #625371 #f0e9f7 #efa25c | THE / ZODIAC / SAGITTARIUS / 240°-270° / FIRE / MUTABLE |
| #3 | 8.9–38.1s | particles / point cloud | Main explainer card. a fixed pixel HUD bar at the top: THE ZODIAC / LV 9 · FIRE · MUTABLE on the left, SAGITTARIUS · 240°–270° on the right. Top: a framed oscilloscope panel with a smooth purple sine-like wave that keeps morphing. Under it, yellow pixel text 183.58 HZ · F#, then white ✦ SIGN NOTE · G#, then orange SOLFEGGIO · 396 HZ appearing in step with the narration. A caption chip (emoji + 2–4 words, white on dark with a purple border) sits below, and the bottom dialog box (tab EP 18 · CODES) types each page of the script with a small SOURCES line. Background: the repeating pixel-art pattern of small orange flames, yellow leaves, purple archer/centaur glyphs and the labels Sn50, G#, IX and 9 on a near-black navy ground, drifting slowly, dimmed. | static | ground #09061d · #211943 #35222e #503e8a #584147 · drawn #4d3953 #997fe6 #f0ecf9 #e9a953 | Sn50 / THE ZODIAC / SAGITTARIUS · 240°-270° / LV / 9 / FIRE · MUTABLE |
| #4 | 38.1–38.6s | particles / point cloud | Start of the bump card: the repeating pixel-art pattern of small orange flames, yellow leaves, purple archer/centaur glyphs and the labels Sn50, G#, IX and 9 on a near-black navy ground, drifting slowly at full brightness, a fixed pixel HUD bar at the top: THE ZODIAC / LV 9 · FIRE · MUTABLE on the left, SAGITTARIUS · 240°–270° on the right, and one empty dark text box with a white-purple border across the middle. | static | ground #0a061e · #261a36 #815a49 #41356a #50312f · drawn #f2a75e #9b7eee #65536e #f4f1fc | LISTEN U / THE / ZODIAC / SAGITTARIUS / 240°–270° / LV |
| #5 | 38.6–41.6s | particles / point cloud | Bump card, continued: LISTEN UNDER THE MUSIC. types on in large yellow pixel capitals inside the bordered box over the patterned background, then JUPITER begins on the second line. | static | ground #09061f · #2d1e33 #654845 #3a2e66 #6851aa · drawn #9a80e9 #f5c566 #ad5f43 #f4f0fc | THE / ZODIAC / SAGITTARIUS / 240°–270° / LV / 9 |
| #6 | 41.6–42.1s | particles / point cloud | Bump card, end: the box now holds three lines, LISTEN UNDER THE MUSIC. JUPITER IS HUMMING., fully typed, held for about half a second before the cut. | static | ground #0a061e · #2e2451 #462e2f #81593e #5c4c8b · drawn #f0ab5d #9a81e7 #f4effa #674f3e | Sn / ONIWWNH / THE ZODIAC / SAGITTARIUS / 240°–270° / FIRE |
| #7 | 42.1–45.5s | particles / point cloud | Promo card. a fixed pixel HUD bar at the top: THE ZODIAC / LV 9 · FIRE · MUTABLE on the left, SAGITTARIUS · 240°–270° on the right. A dark framed panel: NEW · WALLPAPERS in small orange type, SAGITTARIUS in blue, a white rounded phone outline filled with the episode pattern, and PHONE + DESKTOP · CHOOSEYOURDESTINY.US along the bottom. A caption chip under the panel shows the spoken words. Background: the repeating pixel-art pattern of small orange flames, yellow leaves, purple archer/centaur glyphs and the labels Sn50, G#, IX and 9 on a near-black navy ground, drifting slowly. | static | ground #09061f · #302136 #6f4f4a #433674 #aaa6b9 · drawn #997df0 #f4f0fc #674d58 #e99f5d | 4 / THE / ZODIAC / SAGITTARIUS / 240°–270° / FIRE |
| #8 | 45.5–58.3s | particles / point cloud | End card. a fixed pixel HUD bar at the top: THE ZODIAC / LV 9 · FIRE · MUTABLE on the left, SAGITTARIUS · 240°–270° on the right. Centre panel: NOW · DECAN III · SATURN · DEC 12–21 in orange, SOURCES with COUSTO · THE COSMIC OCTAVE and CASE · B.O.T.A. COLOR-SOUND in white, CHOOSEYOURDESTINY.US in yellow, NEW EPISODE EVERY DAY and TOMORROW · LEGEND · BEETHOVEN. A caption chip below carries the closing lines. The last four seconds hold with music only. Background: the repeating pixel-art pattern of small orange flames, yellow leaves, purple archer/centaur glyphs and the labels Sn50, G#, IX and 9 on a near-black navy ground, drifting slowly. | static | ground #09061f · #312036 #463977 #6b4942 #a4a0b2 · drawn #efa45e #9c80ec #695364 #f1edf9 | THE / ZODIAC / SAGITTARIUS / 240°–270° / FIRE / MUTABLE |

**Picture scenes** (a new scene whenever what is drawn moves or changes shape as a whole inside a shot. `frames/` holds first / middle / last full-size frames per scene, `scene_XX_layer.png` the drawn layer of the middle frame (background and text removed, alpha by how strongly it stands out), `frames/points/scene_XX.json` samples of that layer, one `x y r g b a` per row with x, y in 0–1. Place particles, trace lines or redraw shapes from these instead of guessing from a description. `track` in `frames/scenes.json` follows the layer's centre and spread over time)

| Scene | Shot | Time | Ground | Background glow | Drawn colours | Pieces | Area (x0 y0 x1 y1) | Motion |
|---|---|---|---|---|---|---|---|---|
| scene_01 | #1 | 0.0–0.5s | #000000 | #8b97c9, centre (0.51, 0.49), radius 0.22 | #f8fafd #788ec9 #293c84 | 11 | 0.15 0.37 0.88 0.58 | — |
| scene_02 | #2 | 0.5–8.9s | #0a071c | #423647, centre (0.45, 0.47), radius 0.64 | #8874cc #eeebf5 #d7914b | 256 | 0.02 0.02 0.98 0.98 | near still |
| scene_03 | #3 | 8.9–38.1s | #0a071c | #342d4b, centre (0.45, 0.58), radius 0.47 | #483751 #957ce2 #edebf7 | 355 | 0.01 0.02 0.97 0.98 | near still |
| scene_04 | #4 | 38.1–38.6s | #0a071c | #39304c, centre (0.44, 0.28), radius 0.43 | #f0a54d #ae9aee #614758 | 350 | 0.01 0.01 0.97 0.96 | pans (+1.0%, -0.6%)/s, points wander |
| scene_05 | #5 | 38.6–41.6s | #0a071c | #3e302e, centre (0.47, 0.35), radius 0.46 | #b19eed #eea44d #62485b | 338 | 0.03 0.02 0.98 0.99 | pans (+2.0%, -1.1%)/s |
| scene_06 | #6 | 41.6–42.1s | #0a071c | #4d3d2f, centre (0.49, 0.36), radius 0.43 | #b6a4f0 #eea24d #604962 | 300 | 0.02 0.02 0.97 0.97 | pans (+0.9%, -0.5%)/s, points wander |
| scene_07 | #7 | 42.1–45.5s | #0a071c | #3b344a, centre (0.50, 0.42), radius 0.49 | #a27250 #9278e3 #f0edf8 | 377 | 0.01 0.02 0.95 0.99 | near still |
| scene_08 | #8 | 45.5–58.3s | #0a071c | #2f2845, centre (0.46, 0.37), radius 0.54 | #b8a8ec #eda34d #604759 | 379 | 0.03 0.02 0.96 0.98 | near still |

Per-shot motion timeline (measured: positions in % of frame width / height, colours sampled once the element settles; read together with the key-frame strip)

**Motion #1 0.0–0.5s · 1 events**

- Ground #000002; other main colours —
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- [crop L1](shots/shot_001_ly_01.jpg) [crop L2](shots/shot_001_ly_02.jpg) · Continuous layer: 10% of the frame moves through the whole shot (x 9%–91%, y 36%–64%), e.g. drifting gradients, particle flow, breathing glow
1. 0.07–0.20s · middle (x 9%–93%, y 35%–64%) · appears, instant · #3748a4 · [crop](shots/shot_001_el_01.jpg)

**Motion #2 0.5–8.9s (dissolve in) · 0 events**

- Ground #0a061e; other main colours #2a1f3c #4d407b #675356 #b1adc4; drawn layer #9c82e9 #625371 #f0e9f7 #efa25c
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- [crop L1](shots/shot_002_ly_01.jpg) [crop L2](shots/shot_002_ly_02.jpg) · Continuous layer: 16% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow

**Motion #3 8.9–38.1s · 1 events**

- Ground #09061d; other main colours #211943 #35222e #503e8a #584147; drawn layer #4d3953 #997fe6 #f0ecf9 #e9a953
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 4%–96%, y 2%–11% · #6b53b3 · text “THE ZODIAC / SAGITTARIUS · 240°-270° / LV” · [crop](shots/shot_003_st_01.jpg)
- S2. never moves: shape / text block · x 14%–25%, y 4%–6% · #9793a2 · text “THE ZODIAC / FIRE” · [crop](shots/shot_003_st_02.jpg)
- S3. never moves: shape / text block · x 51%–73%, y 4%–6% · #8b703f · text “SAGITTARIUS · 240°-270° / SAGITTARIUS· 240°-270°” · [crop](shots/shot_003_st_03.jpg)
- S4. never moves: shape / text block · x 76%–92%, y 4%–6% · #858190 · [crop](shots/shot_003_st_04.jpg)
- S5. never moves: shape / text block · x 7%–15%, y 6%–8% · #89443d · text “THE ZODIAC / LV” · [crop](shots/shot_003_st_05.jpg)
- S6. never moves: shape / text block · x 19%–27%, y 6%–8% · #9d99a8 · text “FIRE” · [crop](shots/shot_003_st_06.jpg)
- S7. never moves: shape / text block · x 31%–43%, y 6%–8% · #a5a1b1 · text “FIRE · MUTABLE / ·MUTABLE / FIRE·MUTABLE” · [crop](shots/shot_003_st_07.jpg)
- S8. never moves: shape / text block · x 4%–96%, y 80%–98% · #585464 · text “EP / 18 / CODES” · [crop](shots/shot_003_st_08.jpg)
- [crop L1](shots/shot_003_ly_01.jpg) [crop L2](shots/shot_003_ly_02.jpg) · Continuous layer: 15% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 27.00–28.73s · bottom (x 7%–87%, y 82%–95%) · changes, unfolds downward (draw-on / grow / wipe), ease-in-out · #4d495c · text “SOURCES / COUSTO, / THE COSMIC OCTAVE” · [crop](shots/shot_003_el_01.jpg)

**Motion #4 38.1–38.6s · 1 events**

- Ground #0a061e; other main colours #261a36 #815a49 #41356a #50312f; drawn layer #f2a75e #9b7eee #65536e #f4f1fc
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 2%–98%, y 1%–11% · #6b54b4 · text “THE / ZODIAC / SAGITTARIUS” · [crop](shots/shot_004_st_01.jpg)
- S2. never moves: shape / text block · x 8%–13%, y 4%–6% · #a19daf · text “THE / LV” · [crop](shots/shot_004_st_02.jpg)
- S3. never moves: shape / text block · x 14%–25%, y 4%–6% · #9793a3 · text “ZODIAC / FIRE” · [crop](shots/shot_004_st_03.jpg)
- S4. never moves: shape / text block · x 51%–73%, y 4%–6% · #8b6f3f · text “SAGITTARIUS” · [crop](shots/shot_004_st_04.jpg)
- S5. never moves: shape / text block · x 76%–92%, y 4%–6% · #858190 · text “240°–270°” · [crop](shots/shot_004_st_05.jpg)
- S6. never moves: shape / text block · x 7%–15%, y 6%–8% · #89443d · text “THE / LV” · [crop](shots/shot_004_st_06.jpg)
- S7. never moves: shape / text block · x 19%–27%, y 6%–8% · #9d99a8 · text “ZODIAC / FIRE” · [crop](shots/shot_004_st_07.jpg)
- S8. never moves: shape / text block · x 31%–43%, y 6%–8% · #a5a1b1 · text “MUTABLE” · [crop](shots/shot_004_st_08.jpg)
1. 38.30–38.43s · top (x 0%–100%, y 0%–10%) · changes, instant · #664b4e · text “THE / ZODIAC / SAGITTARIUS” · [crop](shots/shot_004_el_01.jpg)

**Motion #5 38.6–41.6s · 0 events**

- Ground #09061f; other main colours #2d1e33 #654845 #3a2e66 #6851aa; drawn layer #9a80e9 #f5c566 #ad5f43 #f4f0fc
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 2%–98%, y 1%–11% · #585466 · text “THE / ZODIAC / SAGITTARIUS” · [crop](shots/shot_005_st_01.jpg)
- S2. never moves: shape / text block · x 14%–25%, y 4%–6% · #9793a3 · text “ZODIAC / FIRE / THE ZODIAC” · [crop](shots/shot_005_st_02.jpg)
- S3. never moves: shape / text block · x 51%–73%, y 4%–6% · #8b6f3f · text “SAGITTARIUS” · [crop](shots/shot_005_st_03.jpg)
- S4. never moves: shape / text block · x 76%–92%, y 4%–6% · #858190 · text “240°–270°” · [crop](shots/shot_005_st_04.jpg)
- S5. never moves: shape / text block · x 7%–15%, y 6%–8% · #89443d · text “THE / LV / THE ZODIAC” · [crop](shots/shot_005_st_05.jpg)
- S6. never moves: shape / text block · x 19%–27%, y 6%–8% · #9d99a8 · text “ZODIAC / FIRE” · [crop](shots/shot_005_st_06.jpg)
- S7. never moves: shape / text block · x 31%–43%, y 6%–8% · #a5a1b1 · text “MUTABLE” · [crop](shots/shot_005_st_07.jpg)
- S8. never moves: shape / text block · x 4%–6%, y 50%–57% · #585466 · [crop](shots/shot_005_st_08.jpg)
- [crop L1](shots/shot_005_ly_01.jpg) [crop L2](shots/shot_005_ly_02.jpg) · Continuous layer: 34% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow

**Motion #6 41.6–42.1s · 0 events**

- Ground #0a061e; other main colours #2e2451 #462e2f #81593e #5c4c8b; drawn layer #f0ab5d #9a81e7 #f4effa #674f3e
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 2%–98%, y 1%–11% · #6b54b4 · text “THE ZODIAC / SAGITTARIUS / 240°–270°” · [crop](shots/shot_006_st_01.jpg)
- S2. never moves: shape / text block · x 14%–25%, y 4%–6% · #9793a3 · text “THE ZODIAC / FIRE” · [crop](shots/shot_006_st_02.jpg)
- S3. never moves: shape / text block · x 51%–73%, y 4%–6% · #8b6f3f · text “SAGITTARIUS” · [crop](shots/shot_006_st_03.jpg)
- S4. never moves: shape / text block · x 76%–92%, y 4%–6% · #858190 · text “240°–270°” · [crop](shots/shot_006_st_04.jpg)
- S5. never moves: shape / text block · x 19%–27%, y 6%–8% · #9d99a8 · text “FIRE” · [crop](shots/shot_006_st_05.jpg)
- S6. never moves: shape / text block · x 31%–43%, y 6%–8% · #a5a1b1 · text “MUTABLE” · [crop](shots/shot_006_st_06.jpg)
- S7. never moves: vertical line · x 4%–6%, y 48%–60% · #585466 · [crop](shots/shot_006_st_07.jpg)
- S8. never moves: vertical line · x 94%–96%, y 48%–60% · #585464 · [crop](shots/shot_006_st_08.jpg)

**Motion #7 42.1–45.5s · 2 events**

- Ground #09061f; other main colours #302136 #6f4f4a #433674 #aaa6b9; drawn layer #997df0 #f4f0fc #674d58 #e99f5d
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 2%–98%, y 1%–11% · #585466 · text “THE / ZODIAC / SAGITTARIUS” · [crop](shots/shot_007_st_01.jpg)
- S2. never moves: shape / text block · x 51%–73%, y 4%–6% · #8b6f3f · text “SAGITTARIUS” · [crop](shots/shot_007_st_02.jpg)
- S3. never moves: vertical line · x 4%–7%, y 26%–80% · #585464 · [crop](shots/shot_007_st_03.jpg)
- S4. never moves: vertical line · x 94%–96%, y 28%–80% · #585464 · [crop](shots/shot_007_st_04.jpg)
- S5. never moves: shape / text block · x 45%–67%, y 29%–31% · #a14e3e · text “WALLPAPERS” · [crop](shots/shot_007_st_05.jpg)
- S6. never moves: horizontal line · x 23%–77%, y 32%–35% · #987aeb · text “SAGITTARIUS” · [crop](shots/shot_007_st_06.jpg)
- S7. never moves: shape / text block · x 32%–68%, y 36%–76% · #e5ddfb · text “DESKTOP / CHOOSEYOURDESTINY.US” · [crop](shots/shot_007_st_07.jpg)
- S8. never moves: horizontal line · x 47%–89%, y 76%–78% · #9b8350 · text “CHOOSEYOURDESTINY.US” · [crop](shots/shot_007_st_08.jpg)
- [crop L1](shots/shot_007_ly_01.jpg) [crop L2](shots/shot_007_ly_02.jpg) · Continuous layer: 20% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 43.63–45.43s · top (x 0%–100%, y 10%–34%) · changes, ease-in · #301c2c · text “Sn50 / IX / NEW” · [crop](shots/shot_007_el_01.jpg)
2. 43.77–45.43s · bottom (x 0%–100%, y 76%–100%) · changes, moves leftward, ease-in-out · #1b061d · text “PHONE / DESKTOP / CHOOSEYOURDESTINY.US” · [crop](shots/shot_007_el_02.jpg)

**Motion #8 45.5–58.3s · 2 events**

- Ground #09061f; other main colours #312036 #463977 #6b4942 #a4a0b2; drawn layer #efa45e #9c80ec #695364 #f1edf9
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 4%–96%, y 2%–10% · #585466 · text “THE / ZODIAC / SAGITTARIUS” · [crop](shots/shot_008_st_01.jpg)
- S2. never moves: shape / text block · x 51%–73%, y 4%–6% · #8b703e · text “SAGITTARIUS” · [crop](shots/shot_008_st_02.jpg)
- S3. never moves: shape / text block · x 4%–96%, y 40%–68% · #f4f1fd · text “MON / DECAN / III” · [crop](shots/shot_008_st_03.jpg)
- S4. never moves: shape / text block · x 42%–58%, y 47%–49% · #ada9ba · text “SOURCES / · THE COSMIC OCTAVE / THE COSMIC OCTAVE” · [crop](shots/shot_008_st_04.jpg)
- S5. never moves: shape / text block · x 54%–78%, y 52%–54% · #b2aec0 · text “· THE COSMIC OCTAVE / B.O.T.A. COLOR-SOUND / THE COSMIC OCTAVE” · [crop](shots/shot_008_st_05.jpg)
- S6. never moves: horizontal line · x 28%–71%, y 56%–58% · #a6864f · text “CHOOSEYOURDESTINY.US” · [crop](shots/shot_008_st_06.jpg)
- S7. never moves: shape / text block · x 19%–37%, y 63%–65% · #b69654 · text “NEW / TOMORROW” · [crop](shots/shot_008_st_07.jpg)
- S8. never moves: shape / text block · x 61%–81%, y 63%–65% · #ad8f58 · text “DAY / BEETHOVEN” · [crop](shots/shot_008_st_08.jpg)
- [crop L1](shots/shot_008_ly_01.jpg) [crop L2](shots/shot_008_ly_02.jpg) · Continuous layer: 28% of the frame moves through the whole shot (x 0%–100%, y 0%–100%), e.g. drifting gradients, particle flow, breathing glow
1. 54.43–58.10s · top (x 0%–100%, y 0%–42%) · changes, moves leftward, ease-in-out · #230b1e · text “THE / ZODIAC / SAGITTARIUS” · [crop](shots/shot_008_el_01.jpg)
2. 54.43–58.17s · bottom (x 0%–100%, y 66%–100%) · changes, moves upward, ease-in-out · #0f061d · text “RE / IN / THE” · [crop](shots/shot_008_el_02.jpg)

### Real material in the picture (the original files are needed)

4 shots, 25.13s (43%) contain real material (screen recordings, screenshots, photos, embedded video); a model cannot stand in for them:

- **logo / brand mark** (part of the frame): shots #1, 0.5s in all
- **UI screenshot** (part of the frame x1% y21% w99% h79%): shots #2, 8.4s in all
- **product photo** (part of the frame): shots #7, 3.4s in all
- **UI screenshot** (part of the frame x0% y40% w100% h27%): shots #8, 12.8s in all
