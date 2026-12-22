# A Strange World · score cue 03 (cue 02 with new percussion, two takes) · 20261220

Made by Claude in the "Hack The Matrix thread 2" chat on Sun Dec 20, 2026 (about 2:15 AM ET).
Vic approved cues 01 and 02 for the music pool, then asked for a new version: "switch up the percussion it's not quite
what I want to hear for this project." He did not say what to change, so there are two takes that go in different directions.

**Status: not approved.** Vic, 2:12 AM ET: "It's ok. About like the others. It doesn't stand out. I think it starts too slow. And I don't like the percussion." Cue 04 answers that (`README-score-cue04-20261220.md`). Neither take is in the music pool.

The pads, bass, arpeggio, melody, key (A minor), tempo (85 BPM), length (120 s) and section times (14.1 / 45.2 / 90.4 s)
are the same as cue 02. Only the percussion changed. Original and synthesized in code: no samples, no stock, no music model.

| | Take A · drum machine | Take B · hand drums |
|---|---|---|
| File | `strange-world-score-cue03-take-a-drum-machine-20261220.mp3` | `strange-world-score-cue03-take-b-hand-drums-20261220.mp3` |
| Idea | A 1980s rhythm box playing a slow groove at half speed | No drum kit at all: a pulse, a clock and far-off hits |
| Low end | Electronic kick on beat 1 (more kicks join later) | Low skin drum playing a heartbeat ("lub-dub"), which doubles from 25 s |
| Main hit | One clap-and-snare hit on beat 3 of each bar, in a room that cuts off sharply | A few people clapping on beat 4, far back in the room (from 33 s); on 2 and 4 for the last eight bars |
| Ticking | Rim click on beats 2 and 4 that echoes; closed hat from 19.8 s, open hat now and then | Two sticks, "tick, tock", tuned to A and E; tambourine on beats 2 and 4 from 26 s |
| Full section (45–90 s) | Same slow groove, hats in sixteenths, swooping electronic tom fills at 56, 67 and 78 s | Low drums roll in a 3 + 3 + 2 pattern, a far-off boom every four bars, low-drum fills |
| Into the last chord | Toms fall and the clap-snare speeds up | Low drums speed up, two claps |
| Timpani | At 14.1, 45.2, 67.8 and 90.4 s, one distant hit at 101.6 s | Same |

What is gone from cue 02 in both takes: the march beat (kick on every beat, snare on 2 and 4, off-beat toms),
the snare rolls and drags, the shaker, and the timpani inside the phrases.

## Checked, and not checked

- Both: 120.000 s, 48 kHz stereo, -16.0 LUFS (A peaks at -3.0 dBFS, B at -4.0), no clipping, no offset, silent at the end.
- Key still reads as A minor; pulse at 170 per minute (eighth notes at 85 BPM).
- Each drum was measured in the finished mix against the music just before it. In the full section: kick +12 dB, clap-snare +8 dB,
  rim +7 dB, hats +22 dB, toms +9 dB (take A); low drums +11 dB, claps +8 dB, sticks +8 dB, tambourine +29 dB, booms +13 dB (take B).
  The clap-snare in take A is deliberately less dominant than cue 02's snare (about +12 dB there).
- Spectrograms of both takes are in this folder.
- **Not done:** nobody has listened yet. Claude cannot hear audio.

## Rebuild or change it

```bash
cd tools/strange-world-music
./master_cue03_20261220.sh a      # or b: renders, sets -16 LUFS, writes WAV + MP3 into final/, runs every check
python3 strange_world_score_cue03_20261220.py out.wav --kit a --stems     # one file per layer
```

Easy changes in `strange_world_score_cue03_20261220.py`: the `G_...` line at the top of each kit (one level per drum),
`PG` (all percussion at once), and the two `for b in range(...)` loops per kit (the patterns, written as sixteenth-note steps 0-15).
The WAV masters were not committed (23 MB each); the script rebuilds them exactly.
