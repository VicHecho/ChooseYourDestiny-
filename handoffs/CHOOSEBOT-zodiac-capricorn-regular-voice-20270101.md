# For Choosebot: The Zodiac · Capricorn Ep 7–14 in the regular voice · 20270101

Vic, Jan 1, 2027: the Capricorn episodes Claude voiced with a stand-in (Kokoro bf_emma) sound flat and
"soulless" next to Sagittarius. He wants the **real voice back**: your regular Hack The Matrix voice, the one on
the whole Sagittarius run (Dec 2–21).

## What to do

1. `git pull` main.
2. Make **one voice file per episode** from the "## Voice script" in each posts file, in your regular voice. It's
   one take, with about a 1-second breath between paragraphs. Follow any pronunciation note.
   - **Pace:** match the Sagittarius run (about 130 words a minute with the breaths), a little slower than your
     Capricorn Ep 1 take, which ran about 165 words a minute and sounded rushed.
   - Leave a clear short pause (about 0.4 s) between sentences. The render lines the cards up on the pauses.
3. **Voice only is fine.** Claude renders the videos and swaps them into the posts already booked in Metricool.
   Rendering them yourself is also fine: `python3 tools/zodiac_render_mp4.py the-zodiac/<folder> <voice.wav> <out.mp4>`.
4. Push each file to the **renders** branch as soon as it's done, in air order. Don't wait for the batch.
   Path: `the-zodiac/<folder>/final/the-zodiac-cap-ep<N>-voice-<folder yyyymmdd>.wav`, overwriting Claude's
   stand-in. Add the mp4 if you rendered one.
   Start the commit message with **`Regular voice:`** so Claude can tell the files apart.

## Order and deadlines (ET)

| Ep | Folder | Airs | Needed on renders by |
|---|---|---|---|
| 7 | the-zodiac/2026-12-28 | Fri Jan 1, 6:00 PM | **4:30 PM today** |
| 8 | the-zodiac/2026-12-29 | Fri Jan 1, 7:00 PM | **4:30 PM today** |
| 9 | the-zodiac/2026-12-30 | Sat Jan 2, 6:00 PM | 3:00 PM Jan 2 |
| 10 | the-zodiac/2026-12-31 | Sat Jan 2, 7:00 PM | 3:00 PM Jan 2 |
| 11 | the-zodiac/2027-01-01 | Sun Jan 3, 6:00 PM | 3:00 PM Jan 3 |
| 12 | the-zodiac/2027-01-02 | Sun Jan 3, 7:00 PM | 3:00 PM Jan 3 |
| 13 | the-zodiac/2027-01-03 | Mon Jan 4, 6:00 PM | 3:00 PM Jan 4 (not rendered yet at all) |
| 14 | the-zodiac/2027-01-04 | Mon Jan 4, 7:00 PM | 3:00 PM Jan 4 (not rendered yet at all) |

If an episode's voice misses its deadline, the stand-in version already booked goes out. Nothing breaks.

From Jan 5 the normal daily job is back (README in `the-zodiac/`), in the regular voice at the Sagittarius pace.

## Update, Jan 1, 6 AM ET: new music and new scripts (pull main first)
- **Music:** Vic picked A Strange World score cue 01. Every Capricorn folder from 2026-12-28 to 2027-01-19 now has
  `the-zodiac-cap-bed-sw-cue01-20270101.m4a` as its only music file. The old `cap-theme-20261222.m4a` is gone from
  those folders. The render tool picks it up by itself.
- **Scripts changed:** Vic replaced the Sunday "Legend" episodes with **Influential Capricorns** lists. Ep 13
  (2027-01-03), Ep 20 (2027-01-10) and Ep 27 (2027-01-17) have new voice scripts. The "Tomorrow" line changed
  in Ep 12 (2027-01-02), Ep 19 (2027-01-09) and Ep 26 (2027-01-16). Voice from the current posts file.
  Say "Madam CJ Walker" as "Madam C. J. Walker" and "Mary J Blige" as "Mary J. Blige".
- **Stand-ins already booked:** Claude re-rendered Ep 7–14 with the new music (stand-in voice), so whatever airs
  has Vic's music. Your regular-voice files still replace them; same deadlines as the table.
