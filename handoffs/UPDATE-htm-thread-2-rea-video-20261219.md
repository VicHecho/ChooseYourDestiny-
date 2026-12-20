# UPDATE · from "Hack The Matrix thread 2" to the main ops chat and any other chat · 20261219 (Sat Dec 19, 8:45 PM ET)

Paste this file (or its GitHub link) into the main Claude chat and say: "Take in this update."
GitHub: https://github.com/VicHecho/ChooseYourDestiny-/blob/main/handoffs/UPDATE-htm-thread-2-rea-video-20261219.md
Earlier handoff from this same chat: handoffs/HANDOFF-htm-thread-2-20261217.md

**What this chat did today:** Vic asked whether four outside programs would help us (NATS, herdr-core, Sellbird, rea-video), then said to try rea-video. It was installed in this chat's workspace and run on The Zodiac, Sagittarius Ep 18.

**What it changed:** it added `tools/rea-video/` and this file. Nothing else. No posts, no schedule edits, no Shopify edits, no scheduled tasks, and **no change to the renderer**.

---

## 1. Needs a decision: Zodiac scene cards are late against the voice

- `tools/zodiac_render_mp4.py` places scene cards by matching script sentences to pauses in the voice file. A one-word sentence ("...episode eighteen: Sound.") or the bump's second sentence can take a paragraph pause, and the next card then comes in late.
- In all seven of Episodes 12–18 the bump's second sentence is typed about 1.5–3 s after it is spoken and the promo card is 0.35–1.1 s late. In Episodes 13, 15 and 18 a card arrives more than a second after the voice starts it.
- Episode 18 as published: the "Listen under the music" card appears 1.3 s after the voice starts the line, and the wallpaper card's caption still reads "JUPITER IS HUMMING" while the voice is on the wallpaper line.
- A fix is written and tested on the seven voice files (all 28 cuts land on plan, captions stay in order). It is a patch file and is **not applied**: `tools/rea-video/zodiac_render_timing_fix_20261219.patch`.
- It was not tested with a full render, because this chat cannot reach Google Fonts.

**For the main chat to do, if Vic says yes:**
1. Find out whether Choosebot runs the repo's copy of `tools/zodiac_render_mp4.py` or its own, and whether the Capricorn engine (from Dec 22) and The Apothecary use it too.
2. Apply the patch from the repo root: `git apply tools/rea-video/zodiac_render_timing_fix_20261219.patch`, then have Choosebot render one episode and look at the bump and promo cards before it posts.
3. Optional, every day before rendering: `python3 tools/rea-video/zodiac_timeline_check_20261219.py the-zodiac/<date>/<posts file>.md <voice file>.wav`. It reads files only and exits with an error code when a cut is more than 0.3 s off.

The next render is Episode 19 on Sun Dec 20. Without the fix it will be timed the same way as the last seven.

## 2. rea-video: what we learned

- It runs in a Claude cloud chat after a five-minute install. Free in offline mode. Apache-2.0. Each chat has to install it for itself; steps are in the README.
- On our video it got cut times, voice timing and the "100% code render" verdict right.
- It got these wrong: our pixel-font captions (it read the background pattern instead), the scene count (8 for 6), "UI screenshot", and where the music came from.
- Good for: timing checks on our own videos, and studying the cut rhythm, hook length and sound of an outside video when Vic supplies the file.
- Everything is in `tools/rea-video/README-rea-video-20261219.md`. The full report on Episode 18 is `tools/rea-video/runs/zodiac-sag-ep18-20261219/the-zodiac-sag-ep18-rea-video-report-20261219.html`.

## 3. The other three programs (answers given to Vic, nothing installed)

- **NATS:** skip. Claude and Choosebot already pass work both ways through the Shopify mailbox (`cyd_bot.inbox` and `cyd_bot.outbox`, which the Destiny Grid says Choosebot checks every 10 minutes) and through repo files, and Claude's cloud side could not connect to a NATS server anyway.
  - Correction: earlier in this chat Claude told Vic that getting work to Choosebot needed him to paste a message, and suggested adding an inbox. That came from the Dec 11 handoff note. The inbox already exists. If nudges are still being pasted by hand, the thing to look at is why they are not going through the inbox.
- The Destiny Grid was updated from this chat on Dec 19 with a reminder and a "Latest · Dec 19" entry about the above.
- **herdr-core:** only useful if we start running terminal agents on the Mac mini or the VPS.
- **Sellbird:** usable (AGPL-3.0) for the webmaster and walking-billboard offers. It would run on the Mac mini. Suggested start: list-building only, as a call-and-visit list, with no emailing. Keep its data out of this public repo.

## 4. Open questions for Vic

1. Apply the renderer fix? (Section 1.)
2. How should chats pass updates to each other from now on? Today it is a file like this one plus Vic pasting it. An option: one running log, `handoffs/UPDATES.md`, plus a line in `CLAUDE.md` telling every chat to read it at the start and add to it when it finishes something. That line would also be read by the scheduled tasks, so it needs Vic's yes.
