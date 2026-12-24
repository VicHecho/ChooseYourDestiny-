# A Strange World · score cue 06 (theme rework) · 20261224

**Why:** Vic on trailer v1, Dec 24: "we need to rework the theme. It's missing something." And: "we don't have enough content or substance to fill this two minute slot."

**What we think was missing:** people. Cue 05 is all synthesizers and drums. Nothing in it says the South, or testimony. This cue puts a human tune in the middle: hummed, simple, new and our own.

**Status: turned down by Vic, Dec 24 ("I don't like these two"), except the slide guitar, which went into cue 07.** Two takes, 54 seconds each, same tune:

| Take | What carries the tune |
|---|---|
| A "voices" | One person humming on a crackling old recording, then a room of voices. A slide guitar answers |
| B "slide guitar" | The slide guitar plays the tune. The voices are a low drone under it |

**Kept from cue 05:** 85 BPM, A minor, the heavy sparse thuds, the bass pulse, and the arpeggio, now quiet and underneath. **New:** foot stomps and hand claps instead of the steady snare.

**Form (bars of 2.82 s):** 0 the old recording · 1-4 the hit, the voice opens up · 5-6 the wall, one uneasy note, three thuds on the lightning · 7-11 the tune, wider · 12-13 the one voice again · 14-15 the climb · 16 the last hit, an open fifth.

**Checked by measurement, not by ear:** pitch of the voices and the guitar is within about 30 cents of the written notes (some notes are bent flat on purpose), -16 LUFS. Claude can't hear it. The voices are synthesized: nobody was recorded and no AI music model was used.

**Rebuild:** `python3 tools/strange-world-music/strange_world_score_cue06_20261224.py OUT.wav --take A` (or B), then set to -16 LUFS. About 30 seconds.
