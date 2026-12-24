# A Strange World · score cue 05b (cue 05, reworked slightly) · 20261224

**Why:** Vic, Dec 24, 4:21 AM ET, after turning down cues 06, 07 and 08: "Start with our current theme and rework it slightly. Tweak the drums and the intro is too long imo."

**Status: waiting for Vic.** Two files, same music, different drum pattern:

| File | Drums |
|---|---|
| `strange-world-theme-rework-1-steady-drums-20261224.mp3` | Kick on 1 and the big snare on 3 of every bar. Toms only at the ends of phrases |
| `strange-world-theme-rework-2-sparse-drums-20261224.mp3` | The cue 05 pattern, tightened |

**What changed from cue 05**
- **Intro:** gone. The first hit and the tune land together at 0:00 (was 2.8 s). The full band is in at 0:11 (was 0:45).
- **Length:** 0:58 (was 2:00). The breakdown is 5.6 s (was 11.3).
- **Drums:** every hit is shorter and tighter, and the kick is louder. The opening kick and low tom sound now. In cue 05 a rounding slip silenced them.

**What didn't change:** the tune, the sounds, the key (A minor) and the speed (85 BPM). Measured against cue 05, the tone matches within 1 dB in every range.

**Rebuild:** `python3 tools/strange-world-music/strange_world_score_cue05b_20261224.py OUT.wav --beat steady` (or sparse), then set to -16 LUFS.

**Lesson for next time:** when Vic says something is missing, change the thing he likes a little. Don't replace it.
