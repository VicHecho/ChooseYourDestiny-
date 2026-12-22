# MALLWORLD: Amenti · voice mix and 8-hour build notes (2026-12-20)

Release: Wed Dec 23, 2026, 8:28 PM ET (Full Moon in Cancer). Loop: 33 bumps + 33 of Vic's videos, 330 s, 1920x1080, 30 fps.

## Voice
- Vic's memo: audio/mallworld-amenti-voice-vic-raw-20261220.m4a (3:44, 16 kHz AAC, recorded Dec 20, about 90 words a minute).
- 11 sections with 2–3 s pauses between them; each placed where its bumps play, 1 s into its slot (2 s for the first).
  Nothing sped up, slowed or reversed. Cleanup: high-pass 90 Hz, light compression.

| Section | Loop slot | Voice |
|---|---|---|
| Arrival | 0:00–0:20 | 0:02–0:13 |
| The crossing | 0:20–1:00 | 0:21–0:42 |
| The doors | 1:00–1:20 | 1:01–1:18 |
| You are here | 1:20–1:50 | 1:21–1:48 |
| The telepath wing | 1:50–2:30 | 1:51–2:10 |
| The library | 2:30–2:50 | 2:31–2:39 |
| The cineplex | 2:50–3:50 | 2:51–3:21 |
| The arena | 3:50–4:10 | 3:51–4:01 |
| The festival | 4:10–4:40 | 4:11–4:34 |
| The Hall | 4:40–5:10 | 4:41–5:00 |
| Home | 5:10–5:30 | 5:11–5:21 |

## Levels and checks (final loop audio)
- Bed: circular 330 s 963 Hz + 4 Hz theta binaural (mall_world_bed_20261219.py, 330), fixed gain to −22 LUFS.
- Voice 37 dB under the bed: about −59 LUFS of speech under −22 LUFS. History (Dec 20): −31 LUFS (9 dB under) was too
  loud ("subliminals are when my audio is reduced to just below normal human perception"); 31 dB under (as A New Door)
  was "good", then Vic asked for 50% of that volume: −6 dB more. Mix −22.0 LUFS, peak −10 dBFS.
- The bed has little energy from about 1.3 to 4 kHz, so the voice is not fully masked there: in a silent room on
  headphones a sharp listener may catch a faint whisper. At 37 dB under this is much less likely than before.
- Left carrier 160.5 Hz, right 164.5 Hz (real binaural); 963 Hz present at −6 dB re the strongest component.
- Seam: no voice in the last 8 s; the bed is continuous across the seam (no fade needed).
- Builder: tools/sub-gen/mallworld_amenti_voice_mix_20261220.py.

## Files (branch renders)
- subliminals/mallworld-amenti-loop-video-20261220.mp4 (video only, 330.000 s, 9,900 frames, CRF 25)
- subliminals/mallworld-amenti-loop-audio-20261220.flac (330.000 s, 48 kHz stereo)

## 8-hour build: loop picture and sound SEPARATELY
Repeating a finished MP4 with `-stream_loop … -c copy` leaves a ~27 ms dropout in the sound at every seam
(the AAC padding gets copied each time). Measured on this loop: the sound falls to near silence at 5:30, 11:00, …
Build it like this instead (picture copied, sound looped sample-exact and encoded once):

    ffmpeg -stream_loop 87 -i mallworld-amenti-loop-video-20261220.mp4 \
           -stream_loop 87 -i mallworld-amenti-loop-audio-20261220.flac \
           -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart \
           sub11-mallworld-amenti-8hr-20261223.mp4

88 plays × 330 s = 8 h 4 min. Tested with 3 plays: no dropouts at the seams, picture and sound both exactly 990.000 s.
