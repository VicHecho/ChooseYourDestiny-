# The Zodiac · Capricorn background music options · 20270101

Vic, Jan 1, 2027: the Capricorn bed is "kind of annoying". He asked for remixes from our sound library and other
clips to choose from. **Vic picked option 5 (Jan 1, 5:35 AM ET: "I love option 5").** A Strange World cue 01 is now the Capricorn bed,
as an extended version: `the-zodiac/music/the-zodiac-cap-bed-sw-cue01-20270101.m4a` (built by
`tools/zodiac-gen/cap_bed_sw_cue01_20270101.py`). Options 2 and 3 (the new remixes) were not picked and are
not in the music pool.

## The samples (renders branch, `the-zodiac/music/capricorn-bgm-options-20270101/`)
Each is 29 s: the opening of Capricorn Ep 1 (Choosebot's regular voice), with the bed mixed the way the render
tool mixes it (ducked under the voice, -15 LUFS).

| # | File | Bed | What it is |
|---|---|---|---|
| 1 | the-zodiac-cap-bgm-option1-sagittarius-theme-20270101.mp4 | `the-zodiac/2026-12-19/sag-theme-remix-20261201.m4a` | The Sagittarius theme, already approved. Keeps one sound for the whole series |
| 2 | the-zodiac-cap-bgm-option2-capricorn-soft-remix-20270101.mp4 | `cap-theme-soft-20270101.m4a` (here) | New remix. Same Capricorn melody, 64 BPM. The nasal 16th-note square arp is now a soft 8th-note mallet; warmer chords and lead; light beat, no hat rolls |
| 3 | the-zodiac-cap-bgm-option3-capricorn-bells-remix-20270101.mp4 | `cap-theme-bells-20270101.m4a` (here) | New remix. No drums, slow mallet, long hall, plus Tera Mangala 174 Hz Beauty Bells and Starry Night Bell from our sound library |
| 4 | the-zodiac-cap-bgm-option4-capricorn-lofi-20270101.mp4 | `the-zodiac/music/capricorn-options-20261217/cap-theme-lofi-20261217.m4a` | The Dec 17 lofi option: swung hats, dusty top, vinyl crackle |
| 5 | the-zodiac-cap-bgm-option5-strange-world-cue01-20270101.mp4 | `strange-world/music/strange-world-score-cue01-20261220.mp3` | A Strange World score cue 01, already approved. Eerie 1980s analog synth, no drums. It belongs to another show |

## Rebuild
`python3 tools/zodiac-gen/cap_theme_remix_20270101.py <soft|bells> <outdir>` patches `cap_theme_20261222.py`,
the same way `cap_theme_variants_20261217.py` does.

The bells in option 3 are tuned up 18 cents so they sit on the theme's D. That means they are no longer at
174 Hz, so don't describe this bed as 174 Hz. Tera Mangala pack licence: the pack says "Royalty-free ·
Commercial use". The sound-library catalog asks for a check of the purchase page before monetized YouTube use.

## After Vic picks
Copy the chosen bed into each Capricorn folder that hasn't aired yet, as the folder's only `.m4a`, then
re-render and swap the booked posts. Tell Choosebot in its Capricorn handoff.
