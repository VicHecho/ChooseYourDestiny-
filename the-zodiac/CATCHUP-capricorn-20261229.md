# The Zodiac · Capricorn catch-up (Vic, Dec 29, 2026)

Vic: "We will start from episode 1 and post two of the Capricorn content daily until we catch up."
Only Ep 1 was rendered (Dec 22); Ep 2–8 never went out. So from Dec 29 the series restarts at Ep 1 and posts two episodes a day until it is back on its own calendar on Jan 4.

| Air date (ET) | 6:00 PM | 7:00 PM |
|---|---|---|
| Tue Dec 29 | Ep 1 · The Sea-Goat (folder 2026-12-22, already rendered) | Ep 2 · The Sky (2026-12-23) |
| Wed Dec 30 | Ep 3 · Saturn's Metal: Lead (2026-12-24) | Ep 4 · Voices (2026-12-25) |
| Thu Dec 31 | Ep 5 · Earth and the Cube (2026-12-26) | Ep 6 · Legend, Johannes Kepler (2026-12-27) |
| Fri Jan 1 | Ep 7 · Pan and Typhon (2026-12-28) | Ep 8 · The Body (2026-12-29) |
| Sat Jan 2 | Ep 9 · The Tropic of Capricorn (2026-12-30) | Ep 10 · Ruby (2026-12-31) |
| Sun Jan 3 | Ep 11 · Decans and Tarot (2027-01-01) | Ep 12 · Saturn's Square (2027-01-02) |
| Mon Jan 4 | Ep 13 · Influential Capricorns, Part One (2027-01-03) | Ep 14 · Amalthea's Horn (2027-01-04) |

From Tue Jan 5 the series is back to normal: one episode a day at 6:00 PM ET, folder date = air date (Ep 15 on Jan 5 … Ep 29 "The Last Degree" on Jan 19).

Where things are
- Episode source: the-zodiac/<folder date>/ on main (posts file *-posts-*.md; the text post is the paragraph after the bold title line).
- Render: branch renders, the-zodiac/<folder date>/final/the-zodiac-cap-ep<N>-final-<folder yyyymmdd>.mp4 (Choosebot; see handoffs/CHOOSEBOT-zodiac-capricorn-catchup-20261229.md).
- Cover: the-zodiac/covers/the-zodiac-cap-ep<NN>-cover-<folder yyyymmdd>.jpg (two-digit NN, built on the Capricorn wallpaper).

Wording changed for the new air dates (Dec 29, 2026): the first episode of each pair says "Up next" instead of "Tomorrow"; decan lines and end cards follow the real sky on the new dates (second decan from Dec 31); Merry Christmas removed from Ep 4; Ep 6's hook no longer says "born on this day"; the New Year greetings moved to Ep 6 (Dec 31) and Ep 7 (Jan 1). Ep 1's existing video still says "Tomorrow: The sky" (Ep 2 follows an hour later).

Scheduling: the scheduled task "The Zodiac · Capricorn catch-up scheduling (Dec 29 – Jan 4)" books each day's pair. The Daily content guard leaves The Zodiac alone on those dates.

**Status Dec 30, 10 PM (Claude):** Ep 1 aired Dec 29. Ep 2–4 rendered by Claude and booked tonight (10:00, 10:40 and 11:20 PM ET). Ep 5–12 rendered and booked at 6:00/7:00 PM ET Dec 31 – Jan 3 as in the table. Ep 13–14 (Mon Jan 4) not rendered yet.

**Update Jan 1, 2027, 6 AM (Claude):** Vic asked for the regular voice back (Choosebot re-voices Ep 7–14:
`handoffs/CHOOSEBOT-zodiac-capricorn-regular-voice-20270101.md`), picked A Strange World cue 01 as the Capricorn
bed (in every folder from 2026-12-28), and replaced the Sunday Legend episodes with Influential Capricorns lists
(Ep 13 Jan 4, Ep 20 Jan 10, Ep 27 Jan 17). Ep 7–12 re-rendered with the new bed and swapped in Metricool;
Ep 13–14 stand-ins rendered and on renders for the booking task. Table titles for Ep 13: now "Influential Capricorns, Part One".

**Update Jan 1, 2027, 2:35 PM (Claude):** Choosebot's regular-voice wavs for Ep 7–14 arrived (renders 31da813).
All eight re-rendered with exact timings (tools/zodiac_sidecar_from_pauses_20270101.py builds the timing file from
the voice's pauses) and pushed over the stand-ins at the same paths. Ep 7–12 swapped in Metricool (24 posts, same
times). Ep 13–14 are the regular versions, so the Jan 4 booking uses them. The Ep 12 teaser and Ep 13 list timings
match the new Influential Capricorns scripts.
