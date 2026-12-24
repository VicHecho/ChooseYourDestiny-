# The interview room · 2026-12-23

One room for every informant, from Vic's direction: a dim wood-panel wall, a brown, red and orange sofa, a table with a lamp. The whole room is [DESIGN]. Hyatt met people in the 1930s. The furniture nods to the interviews on 1980s mystery television.

**Test it on the Mac:** `bash render_interview_mac_20261223.sh` (3 stills and two small moving tests)

| Scene | When to use it |
|---|---|
| `interview-silhouette` | The book doesn't describe the person. The room lights skip them, so they are a true black shape with a thin edge of lamplight |
| `interview-visible` | The book does describe them. They sit back, then lean in toward the lamp |
| `interview-room` | The whole room |
| `interview-silhouette-tall` | The silhouette for 9:16 |

**The figure is a stand-in.** It is SW-P03, the River Woman, sitting in for both looks. She is a character made for the show and **not Julia**. Give Julia her own shape before the silhouette is used with Julia's words.

**Her face:** the 3D model came back from Trellis with a soft, blank face that only worked at a distance. `characters/sharpen_face_20261224.py` paints the approved front picture (`characters/SW-P03/SW-P03-front-20261212.png`) back onto the model, lined up by matching points in `characters/SW-P03/SW-P03-face-marks-20261223.json`, and smooths the shading. It costs nothing and works on any character with a front picture. Each one needs its own list of points. The eyes, mouth and glasses are painted on, so they do not move or blink.

```
python3 ../characters/sharpen_face_20261224.py RIGGED.glb FRONT.png MARKS.json SHARP.glb --check face.png
python3 seat_character_20261223.py SHARP.glb elder-lean.glb --act lean
```

**How she sits:** `seat_character_20261223.py` writes a seated performance onto any of our rigged characters: breathing, small head and hand movement, and a slow lean. It costs nothing. The rigs have no finger bones, so keep hands small in the frame. Up close, small gaps show in her apron, so frame her from the waist up.

**Rebuild the room:** `python3 gen_interview_20261223.py scene` (needs numpy, scipy and Pillow; the Mac does not). `setkit_20261223.py` holds the tools shared with the cabin.
