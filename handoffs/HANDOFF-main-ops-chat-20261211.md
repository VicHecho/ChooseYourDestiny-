# HANDOFF · Choose Your Destiny main ops chat · 20261211 (Fri Dec 11, 8:30 PM ET)

Paste this file (or its GitHub link) into a new Claude chat and say: "Pick up from this handoff."
Vic = the owner (Patrick Jones, goes by Vic). Time zone America/New_York.

## 0. Ground rules (read first)
- Repo: GitHub VicHecho/ChooseYourDestiny- (public). Clone to /home/claude/chooseyourdestiny-. Branches: main, htm-daily (daily/<date>/READY), renders (Choosebot renders). Always `git pull -q --rebase` before push. Read CLAUDE.md in the repo and follow it.
- Commit attribution lines: whatever the new session's system gives you.
- Every file name gets a numeric date (e.g. name-20261211.ext). Redundant backups: everything worth keeping goes to GitHub too.
- Every post needs a cover image (CLAUDE.md "Cover images" rule).
- Don't post Brain Slug News, THE SKY, Earthy Provisions scripts or anything public without Vic's yes.
- No links in Facebook captions; links go in firstCommentText.
- NO SPILLOVER: a day's content never posts on a later day.
- Music Vic has approved for anything: our own show themes (The Zodiac themes, Earthy Provisions theme). Not Choosebot playlist music, not stock packs.
- Vic prefers working in the browser, is more comfortable in a terminal than dashboards, uses fal.ai (not Canva) for images.

## 1. Accounts and tools
- Metricool: blogId 7826182, tz America/New_York. getScheduledPosts includes published posts. tiktokData.title required; covers go in videoThumbnailUrl. Media from raw.githubusercontent.com pinned to a commit SHA works.
- Shopify (chooseyourdestiny.us) via Shopify connector. Main menu id gid://shopify/Menu/207303311535. News blog gid://shopify/Blog/89042452655.
- Agensi seller account "ChooseYourDestiny" (Vic signs in himself in Chrome on the Mac mini; Stripe payouts connected). Creator profile: https://www.agensi.io/creators/chooseyourdestiny
  - WRONG account to avoid: "ChooseYourDestiny HackTheMatrix2026" (Claude accidentally turned on Creator Mode there; Vic hasn't asked to turn it off).
- Mac mini (Claude in Chrome + device bridge, connected folder ~/Downloads/persona_ID_template). Choosebot = Vic's Hermes bot on the Hostinger VPS (renders videos, posts Facebook/Discord, reads files from the GitHub repo). Claude can't message Choosebot directly: write a file in the repo and give Vic a one-paragraph message to paste to Choosebot.
- Roblox creator account (Chrome on the Mac mini is signed in to create.roblox.com).

## 2. Done this session (Dec 10-11)
### Agensi skill drop (25 skills)
- 24 paid skills submitted Dec 11 at the tiered prices; 23 live, Big File Phone Delivery still in review.
  - $29 Freelance Client Launch Kit · $19 AI Documentary Series Pipeline, Book→Daily Video Series, Daily Astrology Carousel, Shorts→Long-Form Compiler · $12 Sleep Subliminal Producer, Retro-OS Explainer, Gameplay Clip Farm, Multi-Platform Scheduler Rules, Vertical News Show, Pixel Zodiac Series, Handwriting Glyph Font Kit · $9 Wallpaper Pack, Persona ID Card, Printful Merch Mockup, Event Flyer→Events Page, Honest Divination Readings, Roblox New Game Launch Kit, One-Minute Promo Cutter, Daily Content Guard, Cover Image System, Pinterest Daily Lookbook · $5 Big File Phone Delivery, Roblox Update Release Checklist.
- Printful Embroidery Separator stays FREE (Agensi warned making it paid would cut off its existing user; Vic hasn't said to change it).
- Every paid listing has a glitch-pool logo (512) + cover (1280x720): tools/agensi-skills-20261210/images/ (script make_images_20261211.py, out/). Edit IDs for each skill can be pulled from the dashboard (React state scan) or the edit URLs /dashboard/submit/<id>.
- Zips: tools/agensi-skills-20261210/ (also on the Mac mini at ~/Downloads/persona_ID_template/agensi-drop-20261211/). Listings: agensi-listings-20261210.md.
- Not done: bundles (none exist on Agensi; Growth tools can make them), Discord announcement (text in promos/skills-drop/skills-drop-promo-posts-20261210.md), some auto-generated titles could be tidied ("Retro Os Explainer Episodes", "Persona Id Card", "Multi Platform Scheduler Rules", "One Minute Promo Cutter", "Shorts to Longform Compiler").

### Website Goods section (Shopify)
- Main menu now has **Goods** → T's and Merch (/collections/all), Agent Skills (/pages/skills, page 167894286511), Games (/pages/games, page 167926005935). Both pages published.
- Skills page: separator links to /skills/printful-embroidery-separator-logo-to-stitch-ready-files and shows Free; Cover Image System, Pinterest Daily Lookbook, Big File Phone Delivery, Roblox Update Release Checklist show "Coming soon on Agensi" (link to profile). Bundles table removed. Source: shopify/goods-skills-page-20261211.html.
- Games page: AURA DASH (place 118991853454427), Dvija (120359504352577), 25 Nights Till Christmas (86219287751424), HOLLOWDAYS (100687530530975), Animal Arcade (100100117189969), icons saved to Shopify Files, "Play on Roblox" buttons. Source: shopify/goods-games-page-20261211.html. Blurbs are vague on purpose; Vic may want to edit.

### Skills drop promo
- promos/skills-drop/skills-drop-promo-v3-20261211.mp4 (59 s; bundles card replaced with "ONE IS FREE", separator shown as FREE; original trap bed). Posted/scheduled Dec 11 9:15 PM to IG+TikTok, FB Reel (link in first comment), YouTube Short, Threads.

### THE SKY (daily astrology carousel)
- Music decision (Vic): keep the swipe carousel AND post the Short as a Reel. Recipe: the-sky/POSTING-the-sky-20261211.md.
  - IG carousel + FB photo post + Threads carousel + TikTok photo mode (tiktokData.autoAddMusic true) at the carousel time; IG Reel + FB Reel + YouTube Short ~1 h later; News blog article; Discord via Choosebot.
  - Short music = that date's The Zodiac theme (the-zodiac/<date>/*.m4a: Sagittarius remix now, Capricorn theme from Dec 22), else Earthy Provisions theme; trim, 0.6 s fade in, 2 s fade out, loudnorm I=-16.
- Dec 12 approved and scheduled: 9:30 AM carousel posts + blog article (gid://shopify/Article/599713251503, publishes 9:30 AM); 10:30 AM IG Reel, FB Reel, YT Short. Discord file: promos/discord/discord-feed-the-sky-20261212.md (Vic to paste the Choosebot message).
- Caveat: slide 6 image says "+ all 7 juniper files on YouTube"; true only if Vic approves the juniper long-form Dec 12 (~3 PM).
- Dec 10 and 11 were never posted (no spillover; skip them).

### Brain Slug News (on hold for Vic's review)
- Renderer tools/bsn/bsn_episode_20261210.py; intro cue brain-slug-news/audio/bsn-intro-cue-20261210.html (+ .wav), crowd chant tools/bsn/bsn_crowd_chant_20261210.py; demo v3 bsn-ep00-demo-v3-20261211.mp4 sent to Vic.
- Waiting on Vic: review demo v3 + intro, pick voice (Michael / Onyx / George), first real story, 12 s vs 6 s intro. Core format: silhouette "who's that slug" → reveal → host reads news → relevant clip above. No viral/third-party clips.

## 3. Scheduled tasks running (don't duplicate)
- Daily content guard (9:47 AM + 4:47 PM ET): HTM, The Zodiac, Earthy Provisions, THE SKY drafts. Updated Dec 11 with THE SKY music rules.
- Choose_bot social handoff (several times a day): schedules Choosebot's HTM handoffs from the Shopify cyd_bot.outbox metafield.
- Dec 12 9:48 AM one-shot: swap "Coming soon" buttons on /pages/skills for live Agensi links (it fires in the old chat's session; if it doesn't reach you, do it by hand: Cover Image System, Pinterest Daily Lookbook, Roblox Update Release Checklist are already live; Big File Phone Delivery when approved).
- Dec 12 1:30 PM one-shot: juniper long-form final build (tools/earthy-gen/juniper_longform_20261209.py, eps 1-7), send to Vic for approval, then schedule ~3 PM.
- Also: Pinterest weekly (Sun), Aura Dash Thursday meme drop, whalebot scorecards, morning brief, heartbeat.

## 4. Tomorrow (Sat Dec 12)
- 9:30 / 10:30 AM: THE SKY (scheduled).
- 12:30 PM: Earthy Provisions Ep 7 (render on renders branch; guard schedules it).
- 6:00 PM: The Zodiac Ep 11 "Jupiter's Square" (needs Choosebot render; guard schedules it).
- HTM Day 12 (READY on htm-daily; Choosebot renders + hands off).
- ~1:30 PM juniper long-form build → Vic approval → ~3 PM YouTube.
- Draft THE SKY Dec 13 (guard does it at 9:47 AM) → Vic approval.

## 5. Open items / waiting on Vic
- TikTok showed 0–1 views on all Dec 10 posts: Vic to check the TikTok app for warnings/restrictions.
- Choosebot posts raw markdown labels ("**4 · Glitch**") in HTM Facebook captions; needs fixing on Choosebot's side.
- Performance report for Dec 10–11 once Metricool analytics sync; YouTube analytics (YTVP/YTVV) returned empty, needs a look.
- Rabbit the Voodoo (2D) needs Vic's series bible; Strange World 3D pipeline (Blender + vork on the Mac mini).
- Back burner: long-form documentaries (Blavatsky, P.B. Randolph, Sibyls), astrology dating app, Destiny Grid update.
