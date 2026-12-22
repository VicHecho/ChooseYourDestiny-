# A Strange World · score cue 01 · 20261220

**Approved by Vic on Dec 20, 2026 (1:53 AM ET) and added to the background music pool** (`music-pool/README-approved-music-20261220.md`). He listened to it; the "nobody has listened" note below is from before that.

Made by Claude in the "Hack The Matrix thread 2" chat on Sun Dec 20, 2026, from Vic's music prompt.

**What it is:** an original 50-second score cue, synthesized entirely in code. No samples, no stock music and no music model, so it is ours to use anywhere.

**File:** `strange-world-score-cue01-20261220.mp3` (320 kbps, 48 kHz stereo, 50 s, -16 LUFS, peak -4.3 dBFS).
The WAV master was sent to Vic in chat and can be rebuilt exactly with the script (below).

## The brief and how the cue follows it

| Brief | In the cue |
|---|---|
| 1980s analog synth documentary score: eerie, tense, slightly melancholic, not horror | Detuned saw pads with chorus, pulse-wave arpeggio with tape echo, long dark hall reverb |
| Minor key, about 85 BPM, steady | A minor, 85 BPM, eighth-note pulse throughout the build |
| 0–10 s: low warm pad, distant shimmer, faint heartbeat | 0–9.9 s: A and E pad over a low A, high bell pings and an airy bed, a soft "lub-dub" on each beat from 1.4 s |
| 10–35 s: pulsing bass and slow arpeggio; rising pad; occasional dissonant swell | 9.9–35.3 s, nine bars: A minor, F, D minor, E, E7 flat 9. The arpeggio starts in quarter notes and moves to eighths. Rising pad from 21 s. Swells peak at 18.4 s and 29.6 s |
| 35–50 s: sustained haunting chord, reverb tail, unresolved | 35.3 s: A minor with a major 7th and 9th (A, C, E, G sharp, B), held and left unresolved. The heartbeat returns and fades. Silent by 50 s |
| Subtle percussive ticks, choir-like high pad | Soft hat ticks on the eighths and a clock-like click on beats 2 and 4. Choir pad enters at 21 s and holds E, G sharp, B through the last chord |
| Reverb-heavy, slightly lo-fi, 1980s broadcast quality | Reverb almost as loud as the dry sound, tape wow and flutter of a few cents, gentle saturation, highs rolled off above 10.5 kHz, faint hiss |

## What was checked, and what was not

- **Measured:** length 50.000 s; level rises through the build and falls away after the chord; pulse at 170 per minute, which is eighth notes at 85 BPM; pitch content matches A minor and the final chord; no clipping, clicks or offset.
- **Looked at:** `strange-world-score-cue01-spectrogram-20261220.jpg` shows the three sections, the heartbeat, the bass moving A, F, D, E, and the two swells.
- **Not done:** nobody has listened to it yet. Claude cannot hear audio. Vic's ears decide.

## Rebuild or change it

```bash
python3 tools/strange-world-music/strange_world_score_20261220.py out.wav          # add --stems for one file per layer
python3 tools/strange-world-music/check_cue_20261220.py out.wav                    # levels, tempo, key
python3 tools/strange-world-music/spectrogram_20261220.py out.wav out.png 9.882 35.294
ffmpeg -i out.wav -af volume=-1.3dB strange-world-score-cue01-YYYYMMDD.wav         # sets -16 LUFS
```

Needs Python with numpy and scipy (the picture also needs Pillow). It renders in about five seconds.

Easy changes inside the script: `BPM`, the chord and arpeggio tables (`PADS`, `ROOT`, `ARP`), each layer's `gain=` value, the reverb amount (`0.80 * wet`) and the lo-fi finish near the end.
