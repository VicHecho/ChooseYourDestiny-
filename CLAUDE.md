# Choose Your Destiny — project notes

## Hack The Matrix: RETIRED after Dec 31, 2026 (Vic, 2026-12-28)
- Days 28–31 of December 2026 post as normal, then Hack The Matrix ends "for now". Build, render, schedule or promote no Hack The Matrix content for Jan 1, 2027 or later. The January Holo Chrome rework is cancelled.
- The site's Hack The Matrix pages (hub, day wallpapers, codes, Daily Transmission articles) stay up as an archive. The interactive Dayplanner page stays live as the subscription (see below). Already-posted videos stay up.
- The book product is to be rebranded to Daily Numerology; details pending from Vic. Don't change it until he confirms.
- The Metaphysical Dayplanner monthly subscription stays The Metaphysical Dayplanner (Vic, 2026-12-29). It is not rebranded.
- The access rules below are kept for the record only.

## Daily Numerology (from Jan 1, 2027; Vic approved Day 1 on 2026-12-29)
- Replaces Hack The Matrix: the book's daily codes worked out through numerology, Holo Chrome look, 1 Short (8:00 AM ET) + 1 Full Day video (8:30 PM ET) a day. Built and scheduled by the "Daily Numerology build & schedule" scheduled task the afternoon before.
- Process, wording rules and tools: daily-numerology/README-daily-numerology-20261229.md. Never call the codes "from the book"; exercise line is always "Hold the codes in your mind's eye, say them out loud or project them nearby".
- Voice: Kokoro af_heart via daily-numerology/tools/dn_tts_20261229.py (says "project" as the verb).
- Music (Vic, 2027-01-01): Shorts get the Hack The Matrix-era TikTok tracks from music-pool/, the Full Day gets our own music, rotating daily from Jan 2 (daily-numerology/music-rotation-20270101.json). The render tools add it automatically (tools/dn_add_bgm_20270101.py). Covers: the 9x16 card and the 16:9 title frame the tools make.
- The subscription ($3.33/month: $3.36 list price minus the plan's 1% off; it can only be bought as a subscription) stays The Metaphysical Dayplanner interactive experience (/pages/dayplanner), restyled in Holo Chrome and published 2026-12-29. Its Hack The Matrix wording was replaced with Daily Numerology wording (Vic approved, published 2026-12-29); panel 04 links to the CYD YouTube channel. See shopify/dayplanner-holo-20261229/README-dayplanner-holo-20261229.md.

## Hack The Matrix course access rules (historical)
- Price: $33 for the 30/31-day course (length follows the month).
- Program days always follow the calendar: Day N = the Nth of the month. Daily classes and emails follow the same dates.
- A purchase grants Day 1 through the last day of the month.
- Mid-month joiners (e.g. buy on the 15th): the purchase covers Day 1–31 of the FOLLOWING month. Until then they can view past content and join the current ongoing class right away.
- Discord: https://discord.gg/dgXjGTa7Q
- Code sequences for all 31 days: shopify/book/codes-31.json. Book text: shopify/book/.

## Cover images (standing rule, Vic 2026-12-09)
- Every piece of content gets a cover image before it is scheduled: show episodes, promos, Shorts, Reels, TikToks and carousels.
- Video posts: pass the cover to Metricool as videoThumbnailUrl (IG Reels, TikTok, YouTube, FB Reels). Carousels: slide 1 is the cover.
- Covers: Earthy Provisions → tools/earthy-gen/cover_template_20261206.py · Daily Numerology → its 9x16 card / 16:9 title frame · The Zodiac → episode cover · THE SKY Short → slide 1 (9x16) · promos and subliminals → title card.
- Save each cover in the drop folder with a numeric date, e.g. earthy-provisions-ep4-cover-20261209.jpg, and back it up to GitHub.

## Background music pool (Vic 2026-12-20)
- Music Vic has approved for use under any video is listed, with where each file lives, in music-pool/README-approved-music-20261220.md.
- In it: The Zodiac themes, the Earthy Provisions theme and, added 2026-12-20, A Strange World score cues 01 and 02 (strange-world/music/).
- Show-specific music rules still apply. A track joins the pool only when Vic says so.

## Claude toolkit README (Vic 2026-12-21)
- toolkit/README-claude-toolkit-20261221.md lists every GitHub project, plugin, skill, connector, scheduled task and outside service we use with Claude, with its status.
- When a chat adopts, tries, evaluates, changes or drops one of these, update that file in the same chat (change "Last updated"), push it, and replace the backup copy in Shopify Files (same file name, README-claude-toolkit-20261221.md).
- No passwords, keys, tokens, wallet details or personal info in it: the repo is public and the Shopify copy has a public link.

## The Zodiac · Capricorn catch-up (Vic, 2026-12-29)
- Ep 2–8 never rendered or posted, so the Capricorn run restarts at Ep 1 and posts two episodes a day (6:00 PM and 7:00 PM ET) from Dec 29 until it catches up on Jan 4 (Ep 13 + 14). Normal one-a-day from Jan 5.
- Schedule and paths: the-zodiac/CATCHUP-capricorn-20261229.md. Choosebot renders: handoffs/CHOOSEBOT-zodiac-capricorn-catchup-20261229.md.

## Promos after every show (Vic, 2026-12-29)
- One shared lineup, the same every day on every show and platform "for a while": Sardonyx $24.99 (spinning stone), The Metaphysical Dayplanner $3.33 a month, the interactive Zodiac page. CHOOSE30 is retired for now.
- Details, spoken lines and where each show gets them: promos/PROMO-LINEUP-20261229.md.

## The Zodiac · Capricorn changes (Vic, 2027-01-01)
- Voice: Vic wants the regular Hack The Matrix voice (Choosebot), not the Kokoro bf_emma stand-in, at the Sagittarius pace (about 130 words a minute).
- Music: A Strange World score cue 01, extended (`the-zodiac/music/the-zodiac-cap-bed-sw-cue01-20270101.m4a`), in every Capricorn folder from 2026-12-28.
- The Sunday "Legend" strand is now **Influential Capricorns**: short lists of famous Capricorns, led by who was born on or near the air date (Ep 13, 20, 27). Real people are shown as name cards over the generic pixel bust, never as likenesses or photos. Check living people's facts before each list airs.

## Interactive pages follow every series (Vic, 2027-01-02)
- Updating the show's interactive page is part of completing every new series:
  - **Earthy Provisions**, each new plant or stone run → **PROVISIONS.EXE** (/pages/provisions): the run's file in Herbs or Stones, its episodes, cultures, places, specimen art and shop link, plus its wallpapers on that page and in the Earthy Provisions wallpaper pack. Build a new dated `earthy-provisions/site/provisions-exe-site-YYYYMMDD.html` (model: `tools/earthy-gen/provisions_add_sardonyx_20270102.py`), push it, upload its images to Shopify Files, then point the page's "Source commit" and "Source file" at it.
  - **The Zodiac**, each new sign → the **interactive Zodiac page** (/pages/zodiac and the sign's own page, /pages/zodiac-<sign>): the sign's page with its episode write-ups, its card on the hub, and the hub's "now airing" line.
- When: add the series as soon as its scripts are done (each episode unlocks on its air day, at the show's air time), then check it against the final scripts after the last episode airs.
- Publishing the theme still needs Vic's yes each time: commit, show him a preview, publish only after he says yes.
