# For Choosebot: Hack The Matrix Day 7 long horizontal YouTube video (2026-12-07)
1. Voice each segment of htm-day-07-long-script-20261207.json in the regular Hack The Matrix voice, one WAV per segment, named by its id:
   intro.wav, brief.wav, primary.wav, vault.wav, expansion.wav, glitch.wav, outro.wav,
   plus exercise-cue1.wav … exercise-cue5.wav (the "cues" text, in order). No silence padding.
2. Build (needs espeak-ng only if a WAV is missing):
   python3 tools/htm-long/htm_long_build_20261206.py daily/2026-12-07/long/htm-day-07-long-script-20261207.json htm-day-07-long-20261207.mp4 <voice folder>
3. Push the MP4 and its .chapters.txt to the renders branch at daily/2026-12-07/long/.
   Upload the MP4 to Shopify Files and add it to the outbox as an item named "day-07-long", when_et 20:30, caption =
   "Day 7 of The Metaphysical Dayplanner, Hack The Matrix: Cloud Compute & Universal Alignment. Every page of today's transmission (pages 41–43) and today's 3-minute exercise, done together in real time. Run it live at chooseyourdestiny.us" + a blank line + the chapters.
   Cover: 1280x720 jpg from the Day 7 wallpaper with "DAY 7 · FULL DAY" and the module title.
Do this every day from now on with that day's script in daily/<date>/long/.
