# Choosebot: MALLWORLD: Amenti · 8-hour sleep subliminal · release Wed Dec 23, 2026, 8:28 PM ET

> **CHANGED Wed Dec 23, 12:15 AM ET: Choosebot does nothing for Amenti.** Choosebot has no YouTube access, and YouTube only takes this from a browser upload (Metricool caps YouTube files at 500 MB). Vic builds the 8-hour file on his own computer with one command (upload-size loop: renders f1bf734, `subliminals/mallworld-amenti-loop-video-lite-20261223.mp4`; audio: renders 7fec12c FLAC; build tested in the cloud: 8:04:00, 1.97 GB, no gaps at the seams) and uploads it in YouTube Studio, scheduled public for 8:28 PM ET. The loop files had dropped off the renders tip on Dec 22 (restored, renders e156947); they were always at commit 7fec12c.

STATUS: APPROVED by Vic, 7:42 AM Dec 20, 2026 ("Go for all approved"): title card, title and description. Build and upload now, scheduled PUBLIC for Wed Dec 23, 2026, 8:28 PM ET.

Loop (330 s, 1920x1080, 30 fps, −22 LUFS, voice 37 dB under the bed, seamless bed with no fade; every bump carries the neon angel on top, the Choose Your Destiny glow logo at the bottom, and Vic's outline sword left and lily right of the words, layout approved by Vic 7:34 AM Dec 20), on branch `renders`
at commit 7fec12c415aae9a5d18e107ae7e51d8040c6d100:
- subliminals/mallworld-amenti-loop-video-20261220.mp4 (video only)
- subliminals/mallworld-amenti-loop-audio-20261220.flac (sound only)
Title card / thumbnail (main): subliminals/mall-world-cancer-fullmoon-20261223/mallworld-amenti-title-card-20261220.jpg

## 1. Build the 8-hour file: picture and sound looped SEPARATELY
Do NOT loop a finished MP4 with `-c copy`: that leaves a short dropout in the sound every 5:30 (tested Dec 20).

    ffmpeg -stream_loop 87 -i mallworld-amenti-loop-video-20261220.mp4 \
           -stream_loop 87 -i mallworld-amenti-loop-audio-20261220.flac \
           -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart \
           sub11-mallworld-amenti-8hr-20261223.mp4

88 plays × 330 s = 29,040 s (8 h 4 min), about 7.5 GB. Check: picture and sound durations both about 29,040 s.
Spot-check the sound at 5:30 and 11:00: it should run straight through, no gap.

## 2. Upload to YouTube (long-form, 16:9)
- Upload as soon as the file is built, scheduled PUBLIC for **Wed Dec 23, 2026, 8:28 PM ET**.
- Title: **MALLWORLD: Amenti · Supermoon in Cancer Sleep Subliminal · 963 Hz + Theta Binaural · 8 Hours**
- Thumbnail: mallworld-amenti-title-card-20261220.jpg
- Made for kids: No. Category: People & Blogs. Not AI-altered realistic content.
- Description:

MALLWORLD: Amenti: an 8-hour sleep subliminal for the Full Moon in Cancer (Wed Dec 23, 2026, 8:28 PM ET), the closest full moon since January 2018, two days after the winter solstice.

In Egyptian tradition, Amenti is the West: the land beyond the sunset where souls go. Tonight its doors stay open after hours. Leave your body light and easy, follow your guide through the mall, meet everyone you love again, open your psychic senses, download what you need and remember it when you wake, then come back to your body rested and whole.

The Moon stands at 2° Cancer and the Sun at 2° Capricorn: the two gates of the soul in Porphyry's On the Cave of the Nymphs and in Macrobius.

🎧 Sound: a steady 963 Hz solfeggio tone (traditionally tied to the crown and to connecting with spirit) under a melodic bed of bells, pads and music box, with a 4 Hz theta binaural beat (160.5 Hz left, 164.5 Hz right). The binaural beat needs headphones; the rest works on speakers.
🗣 The affirmations are spoken in my own voice, mixed just below normal hearing. No speed-up, no reversing.
🌙 Listening: low volume, through the night. Don't listen while driving.

MALLWORLD is a series: more doors open soon.

Daily shows, readings and The Metaphysical Dayplanner → chooseyourdestiny.us

#sleepsubliminal #supermoon #fullmoon #963hz #binauralbeats #subliminal #astralprojection

## 3. Report back
Post the YouTube link (or the error text) in Vic's Claude chat. Don't post anywhere else.
