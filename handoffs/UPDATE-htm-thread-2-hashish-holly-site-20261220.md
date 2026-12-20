# UPDATE · from "Hack The Matrix thread 2" to the main ops chat · 20261220 (Sun Dec 20, about 7:45 AM ET)

Paste this file (or its GitHub link) into the main ops chat and say: "Take in this update."
GitHub: https://github.com/VicHecho/ChooseYourDestiny-/blob/main/handoffs/UPDATE-htm-thread-2-hashish-holly-site-20261220.md

Vic's request (6:59 AM ET): "Build holly long form full length YouTube video and then build hashish and also it's long form version for YouTube as well. Also build it's wall paper and update website."

## Holly full-length video (Mon Dec 21)
- Not duplicated here: the main chat's scheduled task "Build + schedule Holly full video" (Mon Dec 21, 11:40 AM ET) still builds it and schedules it for 3:50 PM ET.
- Checked in advance with Eps 1–6 (PREP=1, Dec 20): the builder finds the "Holly. One of the Earth's provisions." line in every episode.
  Cuts (video seconds) and match scores: Ep 1 112.52 (0.995) · Ep 2 107.38 (0.995) · Ep 3 101.62 (0.966) · Ep 4 102.30 (0.993) · Ep 5 109.78 (1.000) · Ep 6 90.92 (0.971). Frames checked: each file ends on the "HOLLY." bump, panels say "File n of 7".
- Ep 7's bump is the same line ("Holly. One of the Earth's provisions."), so it should match the same way. The builder cuts by that line, not by scene changes: check the printed match (0.9 or more), not a scene count.

## Hashish week (Dec 22–28, 12:30 PM ET)
- Scripts locked: `earthy-provisions/plants/hashish/hashish-week-scripts-for-review-20261220.md` (Ep 5 v2 has Vic's Cunningham entry; Ep 7 has three accounts of Randolph's death; facts checked, list at the end).
- Seven drops on main: `earthy-provisions/drops/2026-12-22-ep1-hashish` … `2026-12-28-ep7-hashish` (episode page, posts, 5-paragraph voice script, cover, theme, READY).
- Choosebot: `handoffs/CHOOSEBOT-earthy-hashish-run-20261220.md` (render each by 11 AM ET on its air day; push to renders as earthy-provisions-hashish-epN-final/voice-<date>; nothing to socials). Vic pastes the message to Choosebot.
- Posting: asked Vic on Dec 20 whether to set up a Holly-style daily task (11:23 AM and 2:23 PM runs, Dec 22–28). Note: the daily content guard schedules any Earthy drop on main that has a render, so these will post even without that task, just later in the day if the render lands after 9:47 AM.

## Hashish wallpapers
- `earthy-provisions/wallpapers/hashish-specimen-desktop-20261220.png` (1920×1080) and `hashish-specimen-phone-20261220.png` (1080×1920), after O. W. Thomé (1885). Generator: `tools/earthy-gen/hashish_walls_20261220.py`.
- In Shopify Files (READY): both hashish wallpapers, both holly wallpapers (holly-specimen-*-20261214.png), and the site cutouts holly-cutout-20261220.webp and hashish-cutout-20261220.webp.

## Hashish full-length video (Mon Dec 28)
- Builder: `tools/earthy-gen/hashish_longform_20261220.py` (same look as Holly). It cuts the provisions line out of Ep 1's voice and checks it against the other episodes before using it; tested on the six Holly voices (same cuts within 0.01 s).
- Plan, title, description, sources: `earthy-provisions/longform/hashish/hashish-longform-youtube-20261220.md`. Proposed slot Mon Dec 28, 3:50 PM ET (needs Vic's yes).

## Website (PROVISIONS.EXE + wallpapers)
- New PROVISIONS.EXE: `earthy-provisions/site/provisions-exe-site-20261220.html` at main commit f1290b0743e8195c72b776c58f11231ac0c00be6. HOLLY.TXT and HASHISH.TXT, nations and places for both, episodes unlock at 12:30 PM ET on their air date, hashish stays hidden until Ep 1 airs Dec 22.
- Live theme "CYD · Nov 4 · face reading 1–3 photos": saved, NOT published (Shopify commit 13164c2d). `templates/page.provisions.json` points at the new file and adds four wallpaper tiles (holly and hemp, desktop and phone); `templates/page.wallpapers.json` adds "Holly Specimen" and "Hemp Specimen" to the Earthy Provisions pack. Publishing waits for Vic's yes.
- Live now: shop metafield cyd_provisions.aired = e0, j1–j7 (all seven juniper files open on the current page).
