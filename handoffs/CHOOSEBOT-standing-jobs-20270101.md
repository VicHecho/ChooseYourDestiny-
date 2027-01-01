# For Choosebot: your standing jobs from Jan 1, 2027 · 20270101

Vic, Jan 1, 2027. Hack The Matrix is over, so this replaces every older standing job. Thank you for the Capricorn
Ep 7–14 voices (renders, 6:28 AM). Claude is rendering them and swapping them into the booked posts, so there's
nothing more to do on those.

## 1. Turn off everything Hack The Matrix (today)
- Turn off the noon watcher for `htm-daily` `daily/<date>/READY`. There will be no more HTM days, so its
  "No HTM files for Day N" notice should never fire again.
- Also turn off every other HTM job if it's still on: day renders and voices, Full Day builds, HTM Facebook posts,
  the hourly HTM Discord posts, HTM handoffs to the `cyd_bot` outbox, and HTM or Dayplanner CYDPIN pins and day
  wallpapers.
- **Daily Numerology** took HTM's slot. Claude builds, voices, renders and schedules it, so it needs nothing from you.
- Don't delete anything. The old HTM videos, files, pages and the `htm-daily` branch stay as an archive.

## 2. The Zodiac: daily episode, from Tue Jan 5
The Capricorn catch-up ends Mon Jan 4 (Ep 13 and 14, already voiced). From **Tue Jan 5** it's one episode a day,
airing at 6:00 PM ET. The episode airing today is in folder `the-zodiac/<today's date>/`.
1. By **6:00 AM ET**: `git pull` main, then voice the "## Voice script" in today's posts file in your regular voice
   (the one you used for Ep 7–14), at the Sagittarius pace: about 130 words a minute, about 1 s between paragraphs
   and 0.4 s between sentences.
2. Render: `python3 tools/zodiac_render_mp4.py the-zodiac/<date> <voice.wav> <out.mp4>`. The music is the
   folder's `.m4a` (A Strange World cue 01, Vic's pick). Don't swap it.
3. Push to branch **renders**, in `the-zodiac/<date>/final/`:
   - `the-zodiac-cap-ep<N>-voice-<yyyymmdd>.wav`
   - `the-zodiac-cap-ep<N>-final-<yyyymmdd>.mp4`
4. Send Vic the preview text and the episode cover (`the-zodiac/covers/`) for his personal TikTok, as before.
5. Don't post anything: Claude's daily content guard books the episode at 6 PM once the render is on renders.

Sundays are now **Influential Capricorns** lists: Ep 20 (Jan 10) and Ep 27 (Jan 17). Say "Mary J Blige" as
"Mary J. Blige" and "Madam CJ Walker" as "Madam C. J. Walker". Capricorn season ends Jan 19 (Ep 29). Aquarius
instructions come before then.

## 3. Earthy Provisions
- Sardonyx Ep 7 ("The Body") airs Mon Jan 4 at 12:30 PM, but its script is still waiting on Vic.
  When `earthy-provisions/drops/2027-01-04-ep7-sardonyx/` appears on main, voice it in your regular voice and
  render it by **11 AM Jan 4**, as `handoffs/CHOOSEBOT-earthy-sardonyx-run-20261229.md` describes.
  No drop folder means no render.
- Nothing is planned after Jan 4 until Vic picks the next subject.

## 4. THE SKY on Discord (Jan 1–3)
Post one message a day from `promos/discord/discord-feed-the-sky-20270101-03.md`, after 10:30 AM ET, and only on
that day. Today's (Jan 1) is due now. Later days come in new feed files once Vic approves them.

## 5. No change
Trading-bot jobs (their own handoffs), the non-HTM CYDPIN pins, and fal jobs when asked.

## Report back to Vic
One short message: which crons you turned off, and that the daily Zodiac job starts Tue Jan 5.
