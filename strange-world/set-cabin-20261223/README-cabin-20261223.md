# Milly's cabin (LOC-01) · 2026-12-23

A one-room plank cabin, Gaston County, North Carolina, 1892, on a stormy night. For trailer v2 and scene S1.

**Test it on the Mac:** `bash render_cabin_mac_20261223.sh` (4 stills and a small moving test)

**Second version, 2026-12-24.** After the Mac test the shot was too dark between strikes and she never moved. Now each strike finds her higher on the wall: she waits through the light and moves in the dark after it. `scene/` holds this version. The first one is in the git history.

**Rebuild the set:** `python3 gen_cabin_20261224.py scene` (needs numpy, scipy and Pillow; the Mac does not, the files are already in `scene/`)

| Camera | What it is for |
|---|---|
| `underbed` | The main one: the teller's mother's hiding place. She sees hems, boots and the wall. Milly's feet climb out of the top of the frame |
| `wide` | The whole room, matching the August picture |
| `wall` | Closer on the wall, for the head turn |
| `tall` | The under-bed view for 9:16 |

Each camera has an `-empty` scene and a `-standins` scene. **The people are stand-ins**, plain shapes to judge size, framing and light. The figure on the wall is replaced by the real CH-01 when her 3D model is ready.

**Light:** lightning comes through a side window the camera never sees, so it rakes across the wall where she climbs. Strikes at 1.3, 4.6 and 7.4 seconds, with two faint ones between. Between strikes there is one oil lamp and her red aura (`#e2533b`), placed between her and the wall so it only rims her outline.

**What is from the book:** the stormy night, the house, the bed, people in the room, and that she started to climb the wall. The one room, the planks, the lamp, the window and the furniture are design.

**Why it is one textured model:** every board is a separate piece with its own warp and gap, and the wood grain is made in the same script, so the set has no outside files and no licence to track.
