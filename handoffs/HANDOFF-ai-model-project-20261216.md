# HANDOFF · New project: a hyper-realistic, persistent AI model · 20261216

Paste this file (or its GitHub link) into a new Claude chat and say: "Pick up from this handoff."
Vic = the owner of Choose Your Destiny (chooseyourdestiny.us). Time zone America/New_York.

**The project:** one recurring AI character (an "AI model") who looks like a real photographed person and stays the same face, body and voice across every image, video and platform. Choose Your Destiny content is built around that character.

**What this file is:** a record of what we have already built and proven, so the new chat starts from our real capabilities instead of from scratch. Everything under "Proven" was done and checked in the past few weeks; the files are in the repo. Anything under "New for this project" has not been tested yet.

---

## 0. Ground rules (carry these over)
- **Repo:** GitHub VicHecho/ChooseYourDestiny- (**public**). Clone to /home/claude/chooseyourdestiny-.
  - Branches: main, htm-daily, renders.
  - Before pushing: `git pull --rebase`, add explicit paths only (never `-A`), and check `git diff --cached --stat` for deletions.
  - Read CLAUDE.md first.
- Every file name gets a numeric date, e.g. `name-20261216.ext`. Everything worth keeping is backed up to GitHub too.
- Every post gets a cover image (CLAUDE.md rule).
- Nothing public posts without Vic's yes. No links in Facebook captions; links go in the first comment. No spillover: a day's content never posts on a later day.
- **Music:** only our own show themes (The Zodiac, Earthy Provisions). No Choosebot playlist music, no stock packs.
- **fal.ai:**
  - Use fal for images, not Canva.
  - Ask Vic before spending fal credits. The last known balance was $2.16 (Dec 11); check before planning.
  - The FAL_KEY lives only where Vic set it up. Never ask for it, print it, or put it in a file, commit or chat.
- Vic approves images before any 3D or video step.
- **Privacy:** Vic's personal photos and videos stay off the public repo.
- **Working style:** Vic prefers the browser, is more comfortable in a terminal than in dashboards, and wants steps spelled out one at a time.

## 1. Guardrails for a realistic AI person (decide these first)
- **Who it is:** the character must be either an invented adult (clearly 21+) or Vic himself, made from his own references with his consent. It must not resemble a celebrity, influencer or any other real person, and must never be presented as someone real.
- **AI disclosure on every post.** Metricool has the switches:
  - Instagram: `instagramData.isAiGenerated`
  - YouTube: `youtubeData.isAiGeneratedContent`
  - TikTok: `tiktokData.isAigc` (video only)
  - Threads: `threadsData.isAiGenerated`
  - Pinterest: `pinterestData.isAiGenerated` / `isAiGeneratedPerson`
  - Also put a short "AI character" line in each bio.
- **No fake proof:** the character never gives "real customer" reviews, testimonials or endorsements.
- **Content:** keep it brand-safe (no sexual content). Readings and teachings stay honest, matching the site's divination rules.
- **Promos:** promos still use stylized placeholders. The realistic character is its own series, not a stand-in inside the existing promos, unless Vic decides otherwise.

## 2. Proven capabilities (with the files)

### A. Persistent character pipeline (Strange World, Dec 11–12)
Folder: `strange-world/characters/`. See README-characters-20261211.md and MODELS-20261212.md.

- **Character bible:** `characters-20261211.json`. Each character has a name, role, look, traits, voice, aura, props and a `style_lock`. Every prompt is built from this file, which is what keeps a character consistent.
- **The recipe:**
  1. A front A-pose on #808080 grey with `fal-ai/nano-banana-2`, using a fixed seed per character. Stop for Vic's approval.
  2. A back view from the approved front with `fal-ai/flux-pro/kontext`, same seed. Stop for approval.
  3. A 3D model: front + back go into `fal-ai/trellis/multi` and come out as a textured GLB of 10–21k triangles.
  4. Auto-rig with Meshy on fal (Mixamo skeleton, walk and run clips).
- **Real cost:** about $0.08 for a front, $0.04 for a back, $0.02 for the 3D model and $0.20 for the rig, per character at fal list prices.
- **Results:** four characters fully modelled, rigged and pose-tested, including the narrator (SW-H01, "Matrix guy").
  - The narrator was built from Vic's own reference photos and videos, with two hair options for him to choose from.
  - The narrator proves we can lock a likeness from real reference material.
- **QA tools we wrote:**
  - `check_glb_20261212.py`: triangle count, texture, fused arms and legs
  - `extend_legs_20261212.py`: fixes shins that stop at a coat hem
  - `fill_seethrough_20261212.py`
  - `pose_test_20261212.py`
  - `zview_preview_20261212.py` and `zrender_20261212.c`: fast depth-correct previews
- **Character cards:** `make_character_cards_20261211.py` makes case-file style ID cards at 1080x1350. There's also Vic's RPG-style persona ID template.
- **Job runner:** `fal_character_jobs_20261211.py` takes stages front, back, model, props and portrait, with `--dry-run` and `--push`. Every result is downloaded right away and logged in `<ID>-urls-<date>.txt`.
- **Who runs fal:** Choosebot on the VPS runs the fal jobs, because Claude's workspace can't reach fal. Claude can also drive fal in Chrome on the Mac mini.

### B. Video production
- **Frame-exact renderer:**
  - The scene is an HTML page with `window.setT(t)`. Playwright steps through it frame by frame, and scene cuts follow the narration using ffmpeg silence detection.
  - Tools: `tools/zodiac_render_mp4.py` and `tools/htm_render_mp4.py`.
  - Each scene is encoded on its own, joined with `-c copy`, then the music is laid under with `-c:v copy`.
- **Voice:** Choosebot voices scripts with TTS (Vic's approved narrator voice) and renders them.
- **Shows built on this:**
  - **Hack The Matrix:** 4 Shorts a day plus a 16:9 full-day compilation.
  - **The Zodiac:** a daily pixel-art series.
  - **Earthy Provisions:** a daily Windows-95 style herb show, with page builders in `tools/earthy-gen/`.
  - **THE SKY:** daily astrology carousels plus a music Short, made with `tools/sky-gen/`.
  - **Long-form:** the juniper YouTube documentary.
  - **Promos:** 59 s promo kits.
  - **Sleep subliminals:** 8-hour sleep tracks (a skill).
- **3D scenes:** vork, a headless 3D renderer, on the M1 Mac mini. It ran the crossroads pilot scene (`strange-world/pilot-crossroads-20261211`). Blender is used for cleanup and weights.

### C. Images made in code
- **Covers:** `tools/earthy-gen/cover_template_20261206.py`, plus glitch covers and title cards.
- **Cutouts:** colour cutouts from real reference images. The Holly plates are the latest example (`holly_cutouts_20261214.py`).
- **Wallpapers:** desktop and phone wallpapers. Also carousels (1080x1350 and 9x16) and contact sheets for approval rounds.

### D. Publishing and automation
- **Metricool** (blogId 7826182) posts to Instagram, Facebook, Threads, TikTok (video and photo mode), YouTube (Shorts and long-form) and Pinterest.
  - Covers go in `videoThumbnailUrl`, and links go in the first comment.
  - Media comes from raw.githubusercontent.com, pinned to a commit SHA.
  - Proven at volume: 42 THE SKY posts scheduled in one pass on Dec 14, with the queue checked afterwards.
- **Scheduled tasks** (cloud) keep daily series going without anyone at the keyboard:
  - Daily content guard: 9:47 AM and 4:47 PM
  - Choose_bot social handoff
  - Holly daily scheduling
  - Pinterest weekly
- **Choosebot** (Vic's Hermes agent on the Hostinger VPS) renders, voices, and posts to Facebook and Discord. Claude hands it work through `handoffs/CHOOSEBOT-*.md` files in the repo and through the Shopify metafield mailbox `cyd_bot.outbox`.
- **Shopify** (chooseyourdestiny.us): pages, News blog articles, Files for media, products. Instagram and TikTok are verified business accounts with product tagging.

### E. Turning work into products
- 25 skills are listed on Agensi (creator "ChooseYourDestiny"), including the AI Documentary Series Pipeline and Book→Daily Video Series.
- A "Persistent AI Model Pipeline" skill is a natural product to make from this project once it's proven.

## 3. New for this project (not tested yet)
Our current pipeline makes realistic-but-stylized stills at 1K and game-ready 3D models. Hyper-realism adds these, each to be tested small and approved before scaling:

1. **Identity lock for a photoreal face.**
   - First, a reference pack of 10–20 approved images: front, 3/4 and profile views, a few expressions, a couple of lighting setups.
   - Then compare two routes:
     - (a) A reference-image edit model, like the `nano-banana-2/edit` portrait step we already use.
     - (b) Training a character LoRA on fal.
   - Check current fal model names and prices on the day; don't rely on these notes.
2. **Wardrobe and location changes** that keep the face. Use the bible's `style_lock` plus a fixed reference set.
3. **Motion:** image-to-video for short clips. The sleep-subliminal skill already names Kling and MiniMax on fal. For talking clips, add lip-sync to the character's own TTS voice.
4. **One fixed voice** for the character, chosen once and kept in the bible.
5. **QA before posting:** a side-by-side face-consistency check against the reference pack on every new image, and drop anything that drifts.
6. **A 3D double (optional):** the Strange World recipe already gives a rigged body for scenes in vork or Blender.

## 4. Suggested first session
1. Ask Vic the questions in section 5.
2. Write the character bible JSON (`content/ai-model/<name>-bible-<date>.json`) from his answers, using the Strange World bible structure.
3. Propose the first fal test with a cost estimate, and run it only after Vic's yes: 4 front portraits on one seed, then the best one made into 3/4 and profile views.
4. Make an approval contact sheet. After Vic picks, build the reference pack and the identity-lock test.
5. Draft the posting plan: platforms, cadence, AI-disclosure settings, cover style, and which show or series the character fronts.

## 5. Questions for Vic
- Is the character invented, or based on you (like the narrator)? If invented: name, age (adult), look and personality.
- What is the character for? Host of a series, a brand face for the shop, a daily "persona" account, or a narrator for readings?
- Which platforms, and its own accounts or the Choose Your Destiny accounts?
- Stills only at first, or video and voice from the start?
- What fal budget for the first test round?

## 6. Key files
- `strange-world/characters/`: README-characters-20261211.md, MODELS-20261212.md, characters-20261211.json, fal_character_jobs_20261211.py, the QA scripts and the cards
- `handoffs/CHOOSEBOT-strange-world-fal-looks-20261211.md` and `CHOOSEBOT-strange-world-rig-files-20261212.md`: how fal jobs are handed to Choosebot
- `tools/zodiac_render_mp4.py`, `tools/htm_render_mp4.py`: renderers
- `tools/earthy-gen/`, `tools/sky-gen/`, `tools/zodiac-gen/`: show builders and covers
- `the-sky/POSTING-the-sky-20261211.md`: the multi-platform posting recipe
- `handoffs/HANDOFF-main-ops-chat-20261211.md`: accounts, scheduled tasks and ops rules
