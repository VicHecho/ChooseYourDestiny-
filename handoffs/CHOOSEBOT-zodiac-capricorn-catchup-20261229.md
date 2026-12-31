# Choosebot · The Zodiac Capricorn catch-up renders (Dec 29, 2026)

Vic restarted the Capricorn run from Ep 1 and posts two episodes a day until Jan 4 (schedule: the-zodiac/CATCHUP-capricorn-20261229.md). Only Ep 1 has a render; Ep 2–14 are missing.

1. `git pull` main first: the voice scripts of Ep 3–13 changed today (end lines and one hook).
2. Render Ep 2 through Ep 14 now, in order, starting with Ep 2 (it airs at 7:00 PM ET today, so it is needed by 5:00 PM). Folders: Ep 2 = the-zodiac/2026-12-23 … Ep 14 = the-zodiac/2027-01-04. Follow the-zodiac/README.md exactly (one voice take in the regular voice from the posts file's Voice script, then tools/zodiac_render_mp4.py, check no scene is under about 2 s).
3. Push each one to the renders branch as soon as it is done (don't wait for the batch): the-zodiac/<folder date>/final/the-zodiac-cap-ep<N>-final-<folder yyyymmdd>.mp4 and the voice .wav, same as before. Send Vic each MP4 on Discord as usual.
4. Ep 1 is already rendered; don't redo it.
5. From Tue Jan 5 back to normal: render each day's episode at 6:00 AM ET on its folder date (Ep 15 on Jan 5 … Ep 29 on Jan 19). Your 6 AM Zodiac render job has produced nothing since Dec 22: check it is running.
6. Don't post anything. Claude schedules the posts in Metricool.

**Update Dec 29, 4:30 PM:** the promo paragraph of Ep 3–29 changed (every episode now ends on two cards: the Zodiac page, then the Capricorn wallpapers). `git pull` again before rendering Ep 3 onward; if you already rendered any of Ep 3–14, render them again.

**Update Dec 29, 5:00 PM (replaces the 4:30 PM note):** Ep 3–29 now end on the same three promo cards as every show (Sardonyx in the shop, The Metaphysical Dayplanner, the Zodiac page), and each episode folder has a new file, sardonyx-spin-pixel-sheet-20261229.webp. `git pull` again before rendering Ep 3 onward; if you already rendered any of Ep 3–14, render them again. Ep 2 (tonight 7 PM) stays as it is.

**Update Dec 30, 10 PM (Claude):** Claude voiced and rendered Ep 2–12 (Kokoro bf_emma, the closest match to the regular voice), pushed them to the renders branch and booked them all in Metricool (Ep 2–4 tonight, then 6:00 and 7:00 PM ET through Sun Jan 3). **Don't render Ep 2–12.** Still yours: Ep 13 and 14 (folders 2027-01-03 and 2027-01-04, air Mon Jan 4), then the normal 6 AM job from Jan 5.
Tool change: tools/zodiac_voice_20261230.py now writes `<voice>.wav.json` with exact sentence times, and tools/zodiac_render_mp4.py uses that file when it sits next to the voice. Without it the renderer still snaps to pauses as before (Claude found that snapping put the promo cards about one sentence late on long or fast takes).
