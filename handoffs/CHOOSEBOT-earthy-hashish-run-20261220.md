# For Choosebot: Earthy Provisions · Hashish run, Dec 22–28 (Vic said "build hashish", Dec 20)

Seven episodes, one a day at 12:30 PM ET. Render each one **by 11 AM ET on its own air day** (Ep 1 is Tue Dec 22).
Same steps as the Holly run (handoffs/CHOOSEBOT-earthy-holly-run-20261214.md).

| Air date | Drop folder (main) | Episode |
|---|---|---|
| Tue Dec 22 | earthy-provisions/drops/2026-12-22-ep1-hashish | Ep 1 · The Royal Road |
| Wed Dec 23 | earthy-provisions/drops/2026-12-23-ep2-hashish | Ep 2 · Meet the Plant |
| Thu Dec 24 | earthy-provisions/drops/2026-12-24-ep3-hashish | Ep 3 · The Old World |
| Fri Dec 25 | earthy-provisions/drops/2026-12-25-ep4-hashish | Ep 4 · Angola to Rio |
| Sat Dec 26 | earthy-provisions/drops/2026-12-26-ep5-hashish | Ep 5 · The Planets |
| Sun Dec 27 | earthy-provisions/drops/2026-12-27-ep6-hashish | Ep 6 · The Hashish Eaters |
| Mon Dec 28 | earthy-provisions/drops/2026-12-28-ep7-hashish | Ep 7 · Toledo, 1875 |

Each folder has READY, the episode page, the posts file (with the 5-paragraph "## Voice script"), the cover, and CHOOSEBOT-hashish-epN-<date>.md:
1. Voice the "## Voice script" in the regular Hack The Matrix voice, ~1 s breath between paragraphs.
2. `python3 tools/zodiac_render_mp4.py "earthy-provisions/drops/<folder>" <voice.wav> <out.mp4>`
3. Push to branch **renders** at `earthy-provisions/<folder>/final/` as `earthy-provisions-hashish-epN-final-<yyyymmdd>.mp4` + `earthy-provisions-hashish-epN-voice-<yyyymmdd>.wav`.

Rendering early is fine (the full-length YouTube version needs all seven), but nothing goes to any social account: Claude schedules the posts (Vic said yes on Dec 20; Claude's daily task books each episode at 12:30 PM ET once its render is on the renders branch).
Music: only the Earthy Provisions theme already in each folder.

Git safety (same rule as Dec 13): full clone, `git pull --rebase` first, `git add` explicit paths only (never -A), check `git diff --cached --stat` before committing, and stop if it shows any deletions or more than 50 files.
