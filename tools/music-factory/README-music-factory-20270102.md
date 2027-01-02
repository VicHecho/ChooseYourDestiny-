# Music factory (Jan 2, 2027)

Makes the Lane A tracks for the music licensing project (`handoffs/HANDOFF-music-licensing-business-20270102.md`).
Every sound is synthesized in code, plus whatever Vic records himself. No samples, no Tera Mangala files, no TikTok clips.

## Recipes and audio stay out of this repo

This repo is public. A recipe plus the engine rebuilds the finished masters, so pushing either the recipes or the audio
here would give away what we're selling. Git ignores `recipes/*.json`. They belong in a private repo (Vic to create);
until then the copies are in the "Music licensing" chat of Jan 2, 2027. Only the engine, this README, the catalog and the
creation logs are pushed here.

## Commands (run from this folder)

| Command | Makes |
|---|---|
| `python3 music_factory_20270102.py sketch recipes/<track>.json --out DIR` | one-minute sketch for Vic to judge |
| `python3 music_factory_20270102.py guide recipes/<track>.json --out DIR` | backing track with a count-in, for Vic to hum or play over |
| `python3 music_factory_20270102.py deliver recipes/<track>.json --out DIR` | full (2:00 to 3:30), 60 s, 30 s, 15 s, seamless loop, stems, WAV and MP3 |
| `python3 music_factory_20270102.py check recipes/*.json` | melody notes that rub against their chord (one-beat passing notes are fine) |
| `python3 music_factory_20270102.py catalog recipes/*.json --out ../../music-catalog` | catalog row and creation log |
| `python3 qc_20270102.py <files.wav>` | loudness, peak, clipping, gaps, tuning, loop seam |

Masters are 44.1 kHz 16-bit stereo, -15 LUFS, true peak under -1 dBTP. The stems add back up to the full version.

## Adding Vic's part

Put the recording next to the project (not in the public repo until Vic says so) and add to the recipe:
`"vic": [{"phrase": "B", "file": "/path/hum.wav", "offset_s": 3.1}]`

- `phrase` is A, A2 or B: the part plays every time that phrase comes round. `offset_s` is where bar 1 starts in the recording.
- `"replaces_melody": true` mutes the synth tune so Vic's part carries it. `"match_tuning": false` turns off the retune.
- Solfeggio tunings sit between the keys of a normal keyboard. Vic plays in the ordinary key listed in the catalog
  (528 Hz = key of C) and the factory nudges the recording by the few cents that are left.

## The route rule: store or release, never both

The handoff's week 2 plan put the same ten tracks in the store and through DistroKid with TikTok, Meta and Content ID
on. That doesn't work: those systems want music that isn't licensed out non-exclusively, and our own buyers' videos
would get claimed. So every track gets one route in its recipe and in the catalog:

- **store**: sold as licenses on chooseyourdestiny.us and Bandcamp. May go to Spotify and Apple through DistroKid, with
  TikTok, Meta and Content ID switched **off**.
- **release**: DistroKid with TikTok, Meta and Content ID **on**. Never sold as a license.

Checked Jan 2, 2027. DistroKid takes AI-assisted music if we own all the rights, and bans mass-generated spam, so
releases go out as small EPs with AI credits filled in. Re-check its help page before the first upload.

## Recipe format

Notes are semitones above the tonic (the solfeggio frequency); `oct` shifts a part by octaves. Chords are one per bar,
phrases are four bars of `[beat, note, length]`. Sections and cuts are arranged in `form()`.
