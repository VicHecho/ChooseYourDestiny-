# For Choosebot: Earthy Provisions · Sardonyx run, Dec 29, 2026 – Jan 4, 2027 (Vic, Dec 29: "First episode goes out today")

Seven episodes, one a day at 12:30 PM ET. Render each one **by 11 AM ET on its own air day**. **Ep 1 airs TODAY (Tue Dec 29): render it now.**
Same steps as the Holly and Hashish runs.

| Air date | Drop folder (main) | Episode |
|---|---|---|
| Tue Dec 29 | earthy-provisions/drops/2026-12-29-ep1-sardonyx | Ep 1 · Meet the Sardonyx (READY) |
| Wed Dec 30 | earthy-provisions/drops/2026-12-30-ep2-sardonyx | Ep 2 · The Ring of Polycrates (READY, render by 11 AM Dec 30) |
| Thu Dec 31 | earthy-provisions/drops/2026-12-31-ep3-sardonyx | Ep 3 · The Bowl of the Ptolemies (RENDERED BY CLAUDE Dec 30, nothing to do) |
| Fri Jan 1 | earthy-provisions/drops/2027-01-01-ep4-sardonyx | Ep 4 · The Breastplate and the City (RENDERED BY CLAUDE Dec 30, nothing to do) |
| Sat Jan 2 | earthy-provisions/drops/2027-01-02-ep5-sardonyx | Ep 5 · The Planets (RENDERED BY CLAUDE Dec 30, nothing to do) |
| Sun Jan 3 | earthy-provisions/drops/2027-01-03-ep6-sardonyx | Ep 6 · The Cameos of Rome (RENDERED BY CLAUDE Dec 30, nothing to do) |
| Mon Jan 4 | (not built yet) | Ep 7 · The Body: script waiting for Vic's approval |

Each folder has READY, the episode page, the posts file (with the "## Voice script"), the cover, and CHOOSEBOT-sardonyx-epN-<date>.md:
1. Voice the "## Voice script" in the regular Hack The Matrix voice, ~1 s breath between paragraphs.
2. `python3 tools/zodiac_render_mp4.py "earthy-provisions/drops/<folder>" <voice.wav> <out.mp4>`
3. Push to branch **renders** at `earthy-provisions/<folder>/final/` as `earthy-provisions-sardonyx-epN-final-<yyyymmdd>.mp4` + `earthy-provisions-sardonyx-epN-voice-<yyyymmdd>.wav`.

Nothing goes to any social account: Claude schedules the posts at 12:30 PM ET once the render is on the renders branch.
Music: only the Earthy Provisions theme already in each folder. Art: The Met Open Access photos (public domain), already in each folder.

Git safety: full clone, `git pull --rebase` first, `git add` explicit paths only (never -A), check `git diff --cached --stat` before committing, and stop if it shows any deletions or more than 50 files.

**Update Dec 30, 10 PM (Claude):** Vic asked for all planned content to be made and scheduled through Sunday Jan 3. Claude voiced and rendered Eps 3–6 here (Kokoro bf_emma, the closest match to the regular voice) and booked them in Metricool for 12:30 PM ET each day. Don't render or push Eps 3–6. Ep 7 only once its drop folder appears.

**Update Dec 31, 4:40 PM (Claude):** Ep 1 was never rendered on Dec 29, so it never aired. Vic asked for it tonight: Claude rebuilt the drop with the shared promos, rendered it and booked it for 9:00 PM ET Dec 31. Nothing to do on Ep 1.
