# A Strange World · score cue 05c (cue 05b sparse, with other instruments) · 20261224

**Why:** Vic, Dec 24, about cue 05b with the sparse drums: "2 is much better. I still want to hear a different instrument for the drums and also the synth. If it doesn't work we can fall back on this one."

**Status: version 2 is the theme.** Vic picked it on Jan 2, 2027, watching it against preview v3 (file C): "C sounds the best." Cue 05b sparse is the earlier fallback, unchanged.

| File | Drums | Lead synth |
|---|---|---|
| `strange-world-theme-05c-1-field-drums-glass-synth-20261224.mp3` | `field`: a real big skin drum, tenor drums and a marching snare | `glass`: struck like a small bell, then it holds |
| `strange-world-theme-05c-2-drum-machine-whistle-synth-20261224.mp3` | `machine`: a 1980s electronic drum machine, made in code | `whistle`: almost a pure tone, with slow slides and a tremble |

The other two pairings (3: machine + glass, 4: field + whistle) are made and checked too.

**What didn't change:** every note, every hit, the speed, the length and the other 12 layers. The 12 layers match cue 05b sample for sample. The lead is as loud as before, and each drum is within 1.4 dB.

**Rebuild:** `python3 tools/strange-world-music/strange_world_score_cue05c_20261224.py OUT.wav --lead glass --drums field --vsco DIR`, then set to -16 LUFS. With no options it rebuilds the fallback exactly. `field` needs the free VSCO 2 Community Edition recordings (CC0, github.com/sgossner/VSCO-2-CE).
