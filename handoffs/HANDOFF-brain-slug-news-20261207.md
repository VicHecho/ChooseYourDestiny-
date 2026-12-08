# Handoff: Brain Slug News (automated news show)
Date: Dec 7, 2026 · From: Vic (Choose Your Destiny) · For: a new Claude chat

## Start here
1. Attach my GitHub repo **vichecho/ChooseYourDestiny-** (it now redirects to VicHecho/ChooseYourDestiny-) and clone it. Everything below is in it.
2. My account skills load automatically in every chat. Use them when they fit: **video-making** (load it before making any video), **cyd-sleep-subliminal** (for audio-mixing habits), **htm-daily-publish** (for how I publish), **anthropic-skills:xlsx/docs** and so on.
3. Posting goes through **Metricool** (brand 7826182: IG, FB, TikTok, YouTube, Threads, Pinterest). Choosebot (my bot on my Hostinger VPS) renders and posts long jobs.

## The show
- **Brain Slug News**: short news episodes, about 1–3 minutes, **vertical 9:16**.
- **Host:** my cartoon anchor with a brain slug on his head, at a news desk. The host is a simple graphic with an **animated mouth**, reading the story in text-to-voice over news theme music.
- **Each episode:** a Pokémon-style "who's that?" **silhouette opening** (the black slug silhouette over the burst, then the reveal) → a **funny viral video hook** → a **viral news clip playing above the host's head** while the host reads the story.
- **Goal:** automate it. Each new episode should only need **new story text (TTS) and a new viral clip/hook**, so I can be "turning and burning" these.

## Files (in the repo)
`brand/brain-slug-news/`
- `brainslugopening.psd`: the 1125×2436 phone-size opening artboard (layers: burst background + `brainslugnewlogo` slug silhouette)
- `brainslugnewslogo.psd`: the 321×318 slug silhouette logo
- `opening-burst-bg.jpg`: the 2048×2048 red/yellow/blue burst background on its own
- `host-desk-cutout.png`: the 828×1792 anchor at his desk with a **transparent background** (for compositing the clip above his head / any backdrop)
- `host-newsroom.png`: the 828×1792 same anchor in the newsroom scene
- `bsntalking.psd`: the 828×1792 **talking rig**: layers `talking1` and `mouth2` (the two mouth frames), `green` (a hidden green-screen layer), the 'Brainslug News' title text and the slug logo
- `bsn-talking.gif`: the existing talking loop made from those mouth frames (use it as the reference for mouth timing)
- `bsn-logo-wordmark.png`: the gold "BRAINSLUG NEWS" wordmark with the slug icon (transparent)

Related tools you can reuse or copy from: `tools/sub-gen/` (PIL frame rendering, ffmpeg muxing, loudness checks), `tools/htm-long/` (segment → frames → concat → audio mix builder), `tools/zodiac_render_mp4.py`, and `tools/sky-gen/` (carousel renderer).

## What I want from this chat
1. **Build the template pipeline**, one command per episode:
   `story text (or script) + viral clip/hook file(s) → finished 9:16 MP4`
   - opening: silhouette → reveal of the slug logo/host with a sound sting (original audio only)
   - hook clip, then the host desk shot with the news clip in a frame above his head
   - **mouth animation** driven by the TTS audio (swap my two mouth frames from `bsntalking.psd` on speech, like `bsn-talking.gif`)
   - news theme music bed (original, or a track I provide), voice on top, loudness about -14 LUFS for social
   - captions/subtitles burned in, readable on phones
   - end card with chooseyourdestiny.us
2. Pick a **TTS voice** for the anchor, and show me 2–3 options before locking it.
3. Make **one demo episode** from a story and clip I provide (or a placeholder) for approval.
4. Write a **Choosebot handoff** so Choosebot can render and post episodes on a schedule.
5. Turn the workflow into a **skill** once it's approved.

## Ground rules
- No publishing without my approval of a dry run.
- Viral clips and news footage: only clips I supply or that are licensed for reuse. Credit sources in the caption. No reproducing copyrighted article text; write the story summary in your own words.
- The opening is a parody of the "Who's that Pokémon?" format, using **my own** slug silhouette and art: no Pokémon names, logos, characters, music or sound effects.
- No links in Facebook captions (put the link in the first comment).
- Put a numeric date in every file name you create (e.g. `bsn-ep01-20261208.mp4`).
- Back up everything to the GitHub repo as well as the workspace.
- Use fal.ai (not Canva) for any image or video generation.
- No passwords, tokens or keys in chat, commits or logs.
