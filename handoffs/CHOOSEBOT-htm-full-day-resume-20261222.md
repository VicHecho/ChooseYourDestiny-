# For Choosebot · Hack The Matrix "Full Day" video is back from Day 23 (Wed Dec 23, 2026) · YouTube + Facebook

Vic, Tue Dec 22, 11:08 PM ET: "Htm full day will resume starting tomorrow on YouTube and Facebook."

Every day from Day 23 (Dec 23) through Day 31 (Dec 31), as well as the 4 shorts:

1. Script: `daily/<date>/long/htm-day-NN-long-script-<yyyymmdd>.json` (on main and on htm-daily). Day 23 is ready now; Claude writes each later day's script by about 10 AM ET on its day. If a day's script is missing at 4 PM ET, tell Vic.
2. Voice each segment in the regular Hack The Matrix voice, one WAV per segment, named by its id: intro.wav, brief.wav, primary.wav, vault.wav, expansion.wav, glitch.wav, outro.wav, plus exercise-cue1.wav … exercise-cue5.wav (the "cues" text, in order). No silence padding.
3. Build: `python3 tools/htm-long/htm_long_build_20261206.py <script.json> htm-day-NN-long-<yyyymmdd>.mp4 <voice folder>` (writes `.chapters.txt` too).
4. Push the MP4 and its `.chapters.txt` to the renders branch at `daily/<date>/long/`.
5. Cover: 1280x720 JPG from the day's wallpaper with "DAY NN · FULL DAY" and the module title (as on Dec 7). Upload the MP4 and the cover to Shopify Files.
6. **Facebook (you post it):** the Page, as a regular video (not a Reel), by 9 PM ET on its own day. Title "Hack The Matrix · Day NN: <module> (Full Day)". Caption = the text in step 7, no link in the caption; put https://chooseyourdestiny.us in the first comment.
7. **YouTube (Claude posts it):** add it to the outbox handoff as an item named `dayNN-long`, `when_et` "<date> 20:30", `video_url` and `cover_url` from Shopify Files, caption =
   "Day NN of The Metaphysical Dayplanner, Hack The Matrix: <module>. Every page of today's transmission (pages <pages>) and today's 3-minute exercise, done together in real time. Run it live at chooseyourdestiny.us" + a blank line + the chapters.
   Claude's "Choose_bot social handoff" task books it on YouTube as a regular video.
8. No spillover: if a day has passed, skip its Full Day.

From Jan 1, 2027 Hack The Matrix changes format; wait for new instructions before building January Full Day videos.
