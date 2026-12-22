# A Strange World · score cue 04 (straight in, real drums, a hook) · 20261220

Made by Claude in the "Hack The Matrix thread 2" chat on Sun Dec 20, 2026 (about 2:36 AM ET).

**Why it exists.** Vic on cue 03: "It's ok. About like the others. It doesn't stand out. I think it starts too slow. And I don't like the percussion."
Asked what the drums should be, he picked **"Big 1980s live kit"** and **"Same tempo, straight in"**.

**Status: heard, not approved.** Vic, 2:37 AM ET: "It's ok. Let's make the percussion inputs more sparse like season 1 ep 1 intro to unsolved mysteries." Cue 05 does that (`README-score-cue05-20261220.md`). Not in the music pool.

**File:** `strange-world-score-cue04-20261220.mp3` (320 kbps, 48 kHz stereo, 120 s, -16 LUFS, peak -5.0 dBFS). The WAV master went to Vic in chat; the script rebuilds it exactly.

## What changed against cues 02 and 03

| Vic's note | What cue 04 does |
|---|---|
| Starts too slow | A big hit at 0.0 s, a drum fill at 1.4 s, the full beat and the melody at 2.8 s. The first five seconds are 10 dB louder than cue 02's. |
| Doesn't like the percussion | The drums are now **real recordings** of a live kit, not synthesized: kick, a rimshot snare on beats 2 and 4, hi-hats, four toms, crash. They are mixed the 1980s way: the room microphones are squashed and gated, and the snare and toms get a gated reverb, so each hit is huge for a third of a second and then stops dead. Timpani, bass drum, gong and the cymbal swells are real recordings too. |
| Doesn't stand out | A hook: one two-bar melody shape (climb the chord, hold the top note, flick, fall back) repeated over every chord. A fast sixteenth-note bass with octave jumps. Synth-brass stabs. A breakdown at 34 s so the return at 45 s lands harder. Slightly brighter overall. |

Same key (A minor), tempo (85 BPM), length, pads, arpeggio and unresolved ending as cue 02.

## Timing, for cutting picture

| Time | What happens |
|---|---|
| 0.0 s | Hit: kick, crash, timpani, bass drum, soft gong, synth-brass stab |
| 1.4 s | Drum fill: snare, then four toms falling |
| 2.8 s | Full beat, bass and the hook |
| 14.1 s | Arpeggio and choir pad join |
| 24.7 s | Tom fill |
| 32.5 s | Fill into the breakdown |
| 33.9 s | Breakdown: drums drop to kick and hi-hat, arpeggio alone, a rising pad |
| 43.8 s | Build: snare roll, toms, timpani roll (the cymbal swell starts at 41.9 s) |
| 45.2 s | Everything: timpani and bass drum hit, crash, the hook again with stabs |
| 55.8, 67.1, 78.4 s | Tom fills |
| 67.8 s | The hook starts over, doubled an octave lower; timpani |
| 88.9 s | Last build: snare and toms |
| 90.4 s | Final hit (timpani, bass drum, gong, crash) under one sustained, unresolved chord |
| 101.6 s | One distant timpani; the pulse returns alone and fades |
| 120.0 s | Silence |

## About the drum recordings

They come from two free libraries, both **CC0 (public domain)**: Virtuosity Drums (a real kit) and VSCO 2 Community Edition (orchestral percussion).
The cuts used are in `tools/strange-world-music/samples-cc0-20261220/` with a manifest. They are single drum hits, not loops or music:
every pattern and note is written in the script. This is the one difference from cues 01 to 03, which had no recordings in them at all.
Free to use anywhere, no credit needed.

## Checked, and not checked

- 120.000 s, 48 kHz stereo, -16.0 LUFS, peak -5.0 dBFS, no clipping, no offset, silent at the end. Pulse at 85 per minute. Key reads as A minor; last chord as before.
- The gated sound was measured: after each snare hit the kit stays within about 6 to 9 dB of the hit for 0.3 s, then falls to about 20 dB below it.
- In the finished mix each drum stands above the music just before it: kick about +16 dB, snare +7 to +10 dB, toms +10 to +12 dB, hi-hats +7 to +17 dB, timpani +10 dB.
- Before reverb, the drums sit 2 to 3 dB under all the other layers together, and the melody 5 to 6 dB under.
- Spectrogram: `strange-world-score-cue04-spectrogram-20261220.jpg`.
- **Not done:** nobody has listened yet. Claude cannot hear audio.

## Rebuild or change it

```bash
cd tools/strange-world-music
./master_cue04_20261220.sh                                   # renders, sets -16 LUFS, writes WAV + MP3 into final/, runs every check
python3 strange_world_score_cue04_20261220.py out.wav --stems # one file per layer (kit, kit-room, kit-gated-reverb, lead, bass ...)
```

Needs Python with numpy and scipy, and ffmpeg. Easy changes in `strange_world_score_cue04_20261220.py`:
`G` (balance inside the kit), `G_KIT`, `G_ROOM`, `G_NL` (kit level, room size, gated reverb), the gate times in `snare()` and `tom()`,
`kick_steps()` and the "drum patterns" block (sixteenth-note steps 0-15), `CELL` and `hook()` (the melody), `play_lead(...)` gains.
To rebuild the sample pack from the two source libraries: `prep_samples_20261220.py KIT_DIR VSCO_DIR OUT_DIR`.
