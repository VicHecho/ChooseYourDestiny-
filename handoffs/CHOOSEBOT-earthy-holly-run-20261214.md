# For Choosebot: Earthy Provisions · Holly run, Dec 15–21 (Vic approved the scripts Dec 14)

Seven episodes, one a day at 12:30 PM ET. Render each one **by 11 AM ET on its own air day** (Ep 1 is tomorrow morning, Tue Dec 15).

| Air date | Drop folder (main) | Episode |
|---|---|---|
| Tue Dec 15 | earthy-provisions/drops/2026-12-15-ep1-holly | Ep 1 · Meet the Holly |
| Wed Dec 16 | earthy-provisions/drops/2026-12-16-ep2-holly | Ep 2 · The Black Drink |
| Thu Dec 17 | earthy-provisions/drops/2026-12-17-ep3-holly | Ep 3 · Cahokia |
| Fri Dec 18 | earthy-provisions/drops/2026-12-18-ep4-holly | Ep 4 · Southeast Medicine |
| Sat Dec 19 | earthy-provisions/drops/2026-12-19-ep5-holly | Ep 5 · The Planets |
| Sun Dec 20 | earthy-provisions/drops/2026-12-20-ep6-holly | Ep 6 · Carolina Tea |
| Mon Dec 21 | earthy-provisions/drops/2026-12-21-ep7-holly | Ep 7 · The Body |

Each folder has READY, the episode page, the posts file (with the 5-paragraph "## Voice script"), the cover, and CHOOSEBOT-holly-epN-<date>.md with the exact steps:
1. Voice the "## Voice script" in the regular Hack The Matrix voice, ~1 s breath between paragraphs.
2. `python3 tools/zodiac_render_mp4.py "earthy-provisions/drops/<folder>" <voice.wav> <out.mp4>`
3. Push to branch **renders** at `earthy-provisions/<folder>/final/` as `earthy-provisions-holly-epN-final-<yyyymmdd>.mp4` + `earthy-provisions-holly-epN-voice-<yyyymmdd>.wav`.

Music: only the Earthy Provisions theme already in each folder. Do not post to any social account; Claude schedules it.

Git safety (same rule as Dec 13): full clone, `git pull --rebase` first, `git add` explicit paths only (never -A), check `git diff --cached --stat` before committing, and stop if it shows any deletions or more than 50 files.
