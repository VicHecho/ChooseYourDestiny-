---
name: sleep-subliminal-producer
description: Produce an 8-hour sleep subliminal for YouTube. A short loop of text bumps, video clips, a solfeggio or binaural bed and a low voice track repeats seamlessly to 8 hours, with a title card and listing. Use for any sleep subliminal or long ambient-loop video.
---

# Sleep subliminal producer

Builds long-form sleep subliminals the way channels in this niche actually ship them. One loop of 3–10 minutes repeats, unchanged and without re-encoding, to fill 8 hours. The creator sets the theme and records the voice; this skill handles everything else.

## 1. Theme (the creator leads)
- The creator gives the title and the intention, and may refine them while the work is underway.
- The skill's part:
  - Suggest a solfeggio frequency that matches the intention, with a one-line note on where the correspondence comes from (e.g. 396 Hz for release, 528 Hz for transformation, 639 Hz for connection).
  - Summarise the current sky (moon phase, notable transits) if the creator times releases astrologically.
  - Draft 10–20 short affirmations as "bumps" for the creator to edit. Use the present tense, first person, and no more than 8 words each.

## 2. Visuals: bumps
- Alternate text bumps (affirmations) with short video clips, in the style of a late-night TV bumper.
- Hold each bump for 3–5 s, and vary the timing a little so it doesn't feel mechanical.
- Pick one look per video and keep it:
  - **Hand-lettered** (drippy white type on dark) for release and self-worth.
  - **Code** (green monospace on black) for focus and manifestation. It's the darkest look, so it's the best one for sleep.
  - **Neon** for abundance and confidence.
- Clips come from the creator's image or video generator. Never use trademarked characters or real people.
- Sleep safety:
  - Fade between shots, with no hard cuts from black to bright.
  - Dim any bright card to about 60%.
  - After one or two passes through the full story, consider a dark section for the remaining hours.

## 3. Audio
- **Bed.** Use licensed music the creator owns, with a solfeggio tone running throughout and melodic layers on top. Melodic beds hold listeners better than raw sine waves.
- **License check.** Confirm each track's license allows monetised YouTube use before publishing. If in doubt, ask the vendor.
- **Seamless loop.** The music must loop with no fade in or out:
  - Cut the loop on a bar boundary or a zero crossing.
  - Crossfade the last 2–4 s into the first 2–4 s inside the loop itself (`acrossfade` on a split of the same file), so the seam is inaudible when it repeats.
  - Listen to the seam three times before going further.
- **Binaural (optional).**
  - Put a slightly different carrier in each ear, e.g. 200 Hz left and 204 Hz right for a 4 Hz theta beat, or 2 Hz for delta.
  - Keep it 12–18 dB under the music.
  - Only call the video "binaural" if left and right really differ. Verify this with an FFT on each channel.
  - Add "headphones recommended" to the description.
- **Voice.** The creator speaks their affirmations in their own voice.
  - Mix it well below the bed (around −30 dB relative to the music), so some listeners catch it and most don't.
  - No speed-up and no reversing.
  - High-pass it at about 120 Hz so it doesn't muddy the bed.
- **Checks before export:**
  - Measure the dominant frequencies and confirm the solfeggio tone is present.
  - Integrated loudness should be calm, around −22 LUFS (`ffmpeg -af loudnorm=print_format=summary` or `ebur128`).
  - No clipping, and no volume jump at the seam.

## 4. Loop to 8 hours
- Render the single loop at the final settings (1080p, 30 fps, a modest bitrate; mostly-dark visuals don't need 16 Mbps).
- Make the video loop and the audio loop exactly the same length (match them to the frame) so they never drift.
- Repeat the loop without re-encoding:
  `ffmpeg -stream_loop N -i loop.mp4 -c copy -t 08:00:00 out-8h.mp4`
  where N is `ceil(28800 / loop_seconds) - 1`.
- Spot-check the file at 0:00, at a seam, at 4:00:00 and at 7:59:00.

## 5. Title card and listing
- **Title card:** a large title on the dark side of the image, a small "SLEEP SUBLIMINAL · 8 HR" label, and a series badge in the corner.
- **Title:** lead with a searchable phrase, e.g. "Let It Go Sleep Subliminal · Release What No Longer Serves You · 8 Hours". Profanity in a title can limit ads.
- **Description:** the intention, the frequency, binaural or not, listening notes (low volume, headphones optional or recommended), the affirmation list, and the creator's links.
- **Tags:** sleep subliminal, the theme, the frequency, "8 hours" and "black screen" (if it has a dark section).

## 6. Delivery and publishing
- Big files on phones: serve the MP4 with `Content-Disposition: attachment`, so iOS Safari downloads it instead of trying to play it. In-app browsers ignore this, so open the link in Safari.
- Keep a release text file with the title, description, tags and settings, so the upload can be done from any device.
- Publish on a steady schedule (every 1–2 weeks); consistency is the main growth lever.
- Review views and watch time at 7 and 30 days.
- Put a numeric date in every file name, e.g. `letgo-subliminal-20261201.mp4`.
