# A Strange World · score cue 02 (with percussion) · 20261220

**Approved by Vic on Dec 20, 2026 (1:53 AM ET) and added to the background music pool** (`music-pool/README-approved-music-20261220.md`). He listened to it; the "nobody has listened" note below is from before that.

Made by Claude in the "Hack The Matrix thread 2" chat on Sun Dec 20, 2026, from Vic's second, longer music prompt. Cue 01 (50 seconds, no drums) is in the same folder.

**What it is:** an original two-minute instrumental score cue, synthesized entirely in code. No samples, no stock music and no music model, so it is ours to use anywhere.

**File:** `strange-world-score-cue02-20261220.mp3` (320 kbps, 48 kHz stereo, 120 s, -16 LUFS, peak -2.5 dBFS).
The WAV master was sent to Vic in chat and can be rebuilt exactly with the script (below).

## The brief and how the cue follows it

| Brief | In the cue |
|---|---|
| 1980s analog synth documentary score; minor key, about 85 BPM | A minor, 85 BPM, same pads, bass, arpeggio and reverb as cue 01 |
| 0–15 s: sparse opening, low warm pad, distant shimmer, faint pulse | 0–14.1 s (bars 0–4): A and E pad over a low A, bell pings and an airy bed, a faint "lub-dub" from 2.8 s |
| 15–45 s: percussion enters (gated snare, low tom pulse); bass and slow arpeggio build | 14.1–45.2 s (bars 5–15): a timpani hit, then a kick "lub-dub" on beat 1 and a gated snare on beat 3 of every bar. Bass from 14.1 s, arpeggio from 19.8 s (quarter notes, then eighths), tom pickups from 25.4 s, tom fill and timpani roll into 45.2 s |
| 45–90 s: full arrangement, driving percussion, rising pad, occasional dissonant swells, melodic synth line | 45.2–90.4 s (bars 16–31): march beat (kick on every beat, snare on 2 and 4, toms on the off-beats, sixteenth-note hat), a 16-bar melody on a lead synth, choir pad, rising pad from 67.8 s, swells peaking at 53.6, 76.2 and 87.5 s |
| 90–120 s: sustained haunting chord with timpani accent, reverb tail, unresolved | 90.4 s: timpani on A under one held chord (A minor with a major 7th and 9th). The melody stops on G sharp, the leading note, and never resolves. One distant timpani on E at 101.6 s, the pulse returns alone and fades, silent by 120 s |
| Deep gated 1980s snare, slow and deliberate | Low-tuned snare with a 0.3 s burst of room sound that is cut off sharply. One hit a bar in the first half, two in the march |
| Low tom / kick pulse | Kick tuned to fall from about 140 to 52 Hz, floor toms on E, D, G and A |
| Metallic ticking hi-hat or shaker | Six clashing square waves filtered high for the tick, plus a soft shaker on the off-sixteenths |
| Timpani at section transitions | Hits at 14.1, 45.2 and 90.4 s, and at the start of each four-bar phrase in the march; rolls into 45.2 and 90.4 s |
| Percussion clearly audible, not buried | Before reverb, the percussion is as loud as all the other layers together in the march (-0.1 dB) and 1.5 dB under them in the first half |
| Instrumental only | No voices. The "choir" is a synth pad |

## What was checked, and what was not

- **Measured:** length 120.000 s; pulse at 85 per minute; pitch content matches A minor and the final chord; level steps up at 45 s, peaks at 85–90 s and falls away after the chord; no clipping or offset.
- **Percussion in the finished mix:** each snare hit rises about 22 dB above the music just before it in the first half and 12 dB in the march (1.5–6 kHz); kicks about 10–13 dB (40–160 Hz); hat ticks about 24 dB (6–10 kHz); the three section timpani 8–14 dB.
- **Looked at:** `strange-world-score-cue02-spectrogram-20261220.jpg` shows the four parts, the snare hits, the melody and the timpani.
- **Not done:** nobody has listened to it yet. Claude cannot hear audio. Vic's ears decide.

## Rebuild or change it

```bash
python3 tools/strange-world-music/strange_world_score_cue02_20261220.py out.wav            # add --stems for one file per layer
python3 tools/strange-world-music/check_cue_20261220.py out.wav 14.118 45.176 90.353      # levels, tempo, key
python3 tools/strange-world-music/spectrogram_20261220.py out.wav out.png 14.118 45.176 90.353
ffmpeg -i out.wav -af volume=-1.2dB strange-world-score-cue02-YYYYMMDD.wav                 # sets -16 LUFS
```

Needs Python with numpy and scipy (the picture also needs Pillow). It renders in about 20 seconds.

Easy changes inside the script: `PG` (one level for all percussion), each drum's `gain=`, the drum patterns in the two `for b in range(...)` loops, the melody table `MEL`, the chord tables `SEC2` and `SEC3`, and the reverb amount (`0.80 * wet`).
