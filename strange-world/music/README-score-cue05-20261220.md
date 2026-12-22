# A Strange World · score cue 05 (cue 04 with sparse percussion) · 20261220

Made by Claude in the "Hack The Matrix thread 2" chat on Sun Dec 20, 2026 (about 2:41 AM ET).

**Why it exists.** Vic on cue 04, 2:37 AM ET: "It's ok. Let's make the percussion inputs more sparse like season 1 ep 1 intro to unsolved mysteries."

**Status: APPROVED by Vic for A Strange World.** Dec 20, 2026, 2:44 AM ET: "I like it. Let's continue with the project." This is the show's score cue. Asked about the general music pool, he chose "Strange World only".

**File:** `strange-world-score-cue05-20261220.mp3` (320 kbps, 48 kHz stereo, 120 s, -16 LUFS, peak -4.7 dBFS). The WAV master went to Vic in chat; the script rebuilds it exactly.

## What changed against cue 04

Only the drums. The music (hit at 0.0 s, bass and hook from 2.8 s, arpeggio, choir, stabs, breakdown, ending) is the same.

| | Cue 04 | Cue 05 |
|---|---|---|
| Beat | Steady kit groove: kick, snare on beats 2 and 4, hi-hats throughout | No steady beat, no hi-hat |
| Drum hits per bar | About 11 in part A, 21 in part B | About 2 in part A, 3 in part B |
| What plays | Full kit and fills | A "thud" on the downbeat (kick and the lowest tom together), one big gated snare, two low toms answering the end of each melody phrase |
| Ring of each hit | Cut off after about 0.3 s | Cut off after about 0.4 s, with more gated reverb and a little more hall |
| Timpani, bass drum, gong, cymbal swells | At 0.0, 45.2, 67.8, 90.4 s | Same |

**About the reference.** Claude cannot listen to the Unsolved Mysteries intro. It worked from written descriptions of that theme
(a drum figure at the start, a repeating keyboard pattern with bass hits, and heavy "thuds" breaking in now and then) and from Vic's word "sparse".
Nothing of that theme is copied: the melody, chords and drum pattern here are our own.

## Where the drums fall

- **0.0 s:** crash, timpani, bass drum, gong and synth stab, then three slow toms (1.4, 2.1, 2.5 s). The kick and low tom written for this first hit are silent in the approved render (a timing nudge puts them a hair before 0.0 s and they are dropped; the script explains it). Vic approved it this way, so it stays.
- **2.8 to 33.9 s (part A):** a thud on the first beat of every second bar (2.8, 8.5, 14.1, 19.8 s), then of every bar from 25.4 s. In the bars between: one snare (6.4, 12.0, 17.6, 23.3 s) and two toms at the end of the bar.
- **33.9 to 45.2 s (breakdown):** one thud at 33.9 s, soft kicks at 39.5 and 42.4 s, four slow toms from 43.8 s.
- **45.2 to 90.4 s (part B):** a thud on every downbeat (every 2.8 s). Snare on beat 4 of the first bar of each pair and beat 2 of the second; two or three toms at the end of the second bar.
- **90.4 s:** final hit with timpani, bass drum, gong and crash. One distant timpani at 101.6 s.

Section times are cue 04's: 0.0 / 2.8 / 14.1 / 33.9 / 45.2 / 67.8 / 90.4 / 120 s.

## Checked, and not checked

- 120.000 s, 48 kHz stereo, -16.0 LUFS, peak -4.7 dBFS, no clipping, no offset, silent at the end. Key reads as A minor.
- In the finished mix: thuds and toms stand about +14 to +17 dB above the music just before them, the snare +7 to +9 dB, timpani +11 to +15 dB.
- Spectrogram: `strange-world-score-cue05-spectrogram-20261220.jpg` (the widely spaced vertical lines are the drum hits).
- Vic listened to it and approved it (see Status).

## Rebuild or change it

```bash
cd tools/strange-world-music
./master_cue05_20261220.sh        # renders, sets -16 LUFS, writes WAV + MP3 into final/, runs every check
```

Same sample pack and tools as cue 04. In `strange_world_score_cue05_20261220.py` the whole drum part is the short block
"drum patterns: a few heavy hits" (sixteenth-note steps 0-15 per bar): delete or add lines there to make it sparser or busier.
Gate lengths are in `kick()`, `snare()` and `tom()`; the gated reverb length is in `nonlin()`.
