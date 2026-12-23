# The Zodiac · Capricorn · spinning pixel sea-goat (test) · 20261222

Made by Claude on Tue Dec 22, 2026 when Vic asked to see the Capricorn idea from the GitHub rundown (ply2d, sprite stacking).
Status: **test for Vic to look at**. Not posted anywhere.

- What it is: a fake-3D pixel sea-goat (goat front, teal fish tail curling into a pool, front hoof on a snowy summit) that spins like a 3D model. Colours come from the Capricorn pixel wallpapers.
- How: sculpted in voxels with the VoxelVolume helpers from ply2d's sprite-stacking skill (MIT, github.com/danielwh2/ply2d), saved as a slice strip, then drawn slice by slice (rotate, squash 0.72, lift 1 px, outline once, scale 6x). Runs on the CPU in the cloud workspace: no graphics card, no Mac mini, no paid service.
- Video: `the-zodiac/capricorn-seagoat-test-20261222/capricorn-seagoat-turntable-20261222.mp4` on the **renders** branch (1080x1920, 16 s, two turns, Capricorn theme cap-theme-20261222.m4a).

| File | What it does |
|---|---|
| `build_seagoat_20261222.py` | Sculpts the sea-goat and writes the slice strip (`python3 build_seagoat_20261222.py <ply2d>/skills/sprite-stacking/scripts <out>`) |
| `render_seagoat_20261222.py` | Draws the stack at any angle; `sheet` mode makes an 8-angle check sheet |
| `film_seagoat_20261222.py` | Films the 8-second turn on the Capricorn wallpaper with the titles (1080x1920) |
| `capricorn-seagoat-slices-20261222.png` | The slice strip: 66 slices of 88x88, ground slice on the left |
| `capricorn-seagoat-still-20261222.jpg` | One frame of the video |

Uses if Vic likes it: the opening of each Capricorn episode, the Capricorn page of the zodiac site area (it can spin live in the page, or follow the mouse), a moving wallpaper, and later one figure per sign.
