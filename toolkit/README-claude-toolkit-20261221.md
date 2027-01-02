# Claude toolkit · Choose Your Destiny

Every GitHub project, plugin, skill, connector, scheduled task and outside service we use to give Claude
extra abilities for our projects: what each one does for us, where it runs and whether it's in use.

- **Started:** Mon Dec 21, 2026 · **Last updated:** Sat Jan 2, 2027, 2:45 PM ET (Claude, Music licensing chat: music factory and DistroKid added, section 5)
- **Copies:** GitHub `VicHecho/ChooseYourDestiny-` → `toolkit/README-claude-toolkit-20261221.md`, and Shopify Files → `README-claude-toolkit-20261221.md`
- **Keep it current:** see section 9 and the "Claude toolkit README" rule in `CLAUDE.md`.
- **No secrets here.** The repo is public and the Shopify copy has a public link: no passwords, API keys,
  tokens, wallet details or personal information in this file.

Status words: **In use** · **Trying** (tested, not routine yet) · **Evaluated** (looked at, not installed) ·
**On hold** · **Not connected** · **Expired**.

---

## 1. Where Claude works for us

| Place | What happens there |
|---|---|
| Claude chats (claude.ai, in the browser) | Main workspace: scripts, renders, posting, Shopify, scheduled tasks. Each chat has a cloud workspace with Python, Node and ffmpeg (no graphics card). |
| Mac mini (2020, M1) | Claude desktop app, Claude in Chrome (Vic's Chrome), the device bridge and computer use. Roblox Studio, vork 3D renders, project folders in Downloads. |
| Nobara Linux PC | Terminal work, e.g. Cloudflare deploys with wrangler. |
| Hostinger VPS | Choosebot (Vic's Hermes agent): renders, voices, posts Facebook and Discord, runs fal jobs and the trading bots. |
| Claude Duet (early beta, Nov 2026) | Reminders (weekly trading-bot check-ins, open decisions, approval deadlines) and, from Jan 1, 2027, a read-only 8:15 AM ET Metricool post check. Never posts or edits. Standing brief: handoffs/DUET-standing-brief-20270101.md. |

## 2. Claude connectors (apps connected to Claude)

| Connector | What we use it for | Status |
|---|---|---|
| Shopify (chooseyourdestiny.us) | Store, pages, News blog articles, Files for media and covers, products, theme edits. Its `cyd_bot` metafields are the mailbox between Choosebot and Claude. | In use |
| Metricool | Scheduling and analytics for Instagram, Facebook, Threads, TikTok, YouTube and Pinterest. | In use |
| Hostinger | The VPS that runs Choosebot. | In use |
| Claude in Chrome | Vic's Chrome on the Mac mini, for sites without a connector: Roblox Creator Hub, Agensi, Cloudflare and other dashboards. | In use |
| Built-in browser, device bridge, computer use | The Mac mini's apps and folders (Roblox Studio, project folders). | In use |
| Claude Code Remote | Scheduled tasks, and GitHub repo access for chats. | In use |
| Artifacts | Shareable pages, e.g. the Destiny Grid overview. | In use |
| Claude Docs | Review documents, e.g. the hashish scripts. | In use |
| Memory | Claude's memory of Vic's preferences and projects. | In use |
| Gojiberry | Finding B2B leads for webmaster services, walking-billboard ads and Agensi skills (nothing sent without Vic's OK). | In use (Dec 2026) |
| Canva | Connected, but images come from fal.ai instead. | Connected, not used |

## 3. Claude skills

**Our own skills** (saved in Vic's Claude account)

| Skill | What it does |
|---|---|
| `cyd-sleep-subliminal` | 8-hour sleep subliminals: bumps, solfeggio bed, voice just below hearing, title card. |
| `htm-daily-publish` | Publishes a Hack The Matrix day: Shopify Files, glitch covers, Facebook Reels, Daily Transmission article. Not needed after Dec 31, 2026 (Hack The Matrix retired). |
| `client-launch-kit` | New webmaster client: audit, price sheet, design system, promos, offline preview, go-live. |
| `roblox-update-release` | Release checklist for every Roblox game update. |
| `printful-embroidery-separator` | Printful-ready embroidery thread files (also free on Agensi). |

**Skill bundles and plugins we use**

- **Shopify skills** (come with the Shopify connector): Admin GraphQL, theme editing, admin pages.
- **Hostinger plugin skills**: VPS audit, deploy, security and troubleshooting.
- **Claude's built-in skills** used in our work: video-making, docs, xlsx, pptx, pdf, frontend-design,
  computer-use, chrome-browser, built-in-browser, deep-research, skill-creator.

**Skills we sell** (products, not tools): 25 skills on Agensi (creator "ChooseYourDestiny"), listings in
`tools/agensi-skills-20261210/`. A BuySkills account exists too (Stripe payouts).

## 4. GitHub projects we use

| Project | What it does for us | Where | Status |
|---|---|---|---|
| [VicHecho/ChooseYourDestiny-](https://github.com/VicHecho/ChooseYourDestiny-) | Our main repo (public). Branches: `main` (scripts, posts, handoffs), `htm-daily` (Hack The Matrix day drops), `renders` (big media). | GitHub | In use |
| Client-site repos (private, under vichecho) | One repo per client site, deployed free by Cloudflare Workers. | GitHub + Cloudflare | In use |
| [JuneYaooo/rea-video](https://github.com/JuneYaooo/rea-video) | Analyses a finished video (cuts, voice timing). Found The Zodiac's late scene cards on Dec 19. Free offline mode. | Claude chat · `tools/rea-video/` | Trying |
| [thewh1teagle/kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx) | Kokoro text-to-speech, run locally (Apache-2.0): the Brain Slug News host voice; since Dec 23, 2026 also the A Strange World narrator voice audition (6 voices for the trailer); since Dec 29, 2026 the Daily Numerology voice (af_heart, with a phoneme fix so "project" is said as the verb); since Dec 30, 2026 the stand-in narrator for The Zodiac and Earthy Provisions when Choosebot can't render (bf_emma, the closest match to the regular voice; writes exact sentence times so cards stay in sync). | `tools/bsn/`, `strange-world/voice-audition-20261223/`, `daily-numerology/tools/dn_tts_20261229.py`, `tools/zodiac_voice_20261230.py` | In use (Daily Numerology daily from Jan 1, 2027; Brain Slug News on hold; Strange World audition waiting on Vic's pick) |
| [voyager-so/vork](https://github.com/voyager-so/vork) | Headless 3D renderer: Strange World scenes and trailer. Dec 23, 2026: trailer v1 rendered (35 of 36 shots); shot 10 gets a piece-by-piece fix script. Version 0.9.0 also installed in the main chat's cloud workspace (no graphics card; setup not finished). | Mac mini · `tools/vork/`, `strange-world/trailer-20261220/` | In use |
| [sgossner/VSCO-2-CE](https://github.com/sgossner/VSCO-2-CE), [sfzinstruments/virtuosity_drums](https://github.com/sfzinstruments/virtuosity_drums) | Free (CC0) orchestra and drum recordings for our own scores, e.g. A Strange World cue 04. | `tools/strange-world-music/` | In use |
| [Jakeschincariol/day-trader-skill](https://github.com/Jakeschincariol/day-trader-skill) | Claude Code plugin with 11 day-trading skills (MIT), copied into our repo. Paper trading and research only. | VPS · `trading/day-trader-skill/` | In use (paper only) |
| [alpacahq/alpaca-mcp-server](https://github.com/alpacahq/alpaca-mcp-server) | Brokerage connector named by the day-trader broker skill. We don't connect a brokerage. | — | Not connected |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | HTML-to-MP4 video framework, named for the Strange World pipeline. Our own renderers do this job today. | — | Considered |
| MPFB (MakeHuman for Blender) | Open-source character creator, chosen in Nov 2026 for rebuilding Matrix Guy. | Mac mini (Blender) | Chosen, not routine |

**Open-source libraries our scripts use:** Pillow, NumPy, SciPy, OpenCV, Playwright (filming HTML scenes),
PyEphem (THE SKY), psd-tools (Vic's PSD files), soundfile, fontTools, cairocffi, trimesh, pygltflib,
fal_client (fal jobs), yfinance (trading research), kokoro-onnx; React, three.js and Babel (Hack The Matrix
renderer); discord.js and node-cron (`shopify/discord-bot/`). Command-line tools: ffmpeg, git, Blender.

## 5. Outside services in our pipeline

| Service | What we use it for | Notes |
|---|---|---|
| fal.ai | Images (nano-banana-2, flux-pro/kontext), 3D models (trellis/multi), rigging (Meshy on fal), image-to-video (Kling, MiniMax). Evaluated Dec 23, 2026: Meshy "rigging/multi-animation" on fal (697-clip motion library, $0.20 + $0.12 a clip, up to 10 clips, optional finger bones) for Strange World walks, runs, talking gestures and seated interviews; waiting on Vic's OK to spend. | Run by Choosebot on the VPS (Claude's workspace can't reach fal), or in Chrome on the Mac mini. Ask Vic before spending credits. |
| Choosebot (Hermes agent) | Renders and voices videos, posts Facebook and Discord, uploads to Shopify Files, writes the Shopify mailbox, runs fal jobs and trading bots. | Gets work through `handoffs/CHOOSEBOT-*.md` files. |
| Telegram | The paper-trading bot (@cyd_whale_paper_bot) on the VPS: whale paper-copies, daily `/trend` signal, (from PR #12, Dec 29) the `/momo` momentum paper desk on BTC/ETH/SOL, and (PR #13) `/real`, a log of trades placed by hand next to their paper twins. | The bot itself only paper trades |
| Market data for trading research | Free public data only, paper trading only. Yahoo Finance (stock and crypto prices for the `trading/stockdesk/` backtests), Coinbase public candles (the daily `/trend` signal), Helius (Solana RPC) and DexScreener (whale bot). Binance public data (data.binance.vision daily candles with taker-buy volume): tried Dec 27–29, 2026; downloads work from the VPS, but the order-flow (buy pressure) signal failed our luck check, so it isn't used in the bot. Kept for future crypto tests. Considered, not used yet: Deribit's public options trade history (free) and paid options data (ORATS, QuantConnect). | Run by Choosebot on the VPS (Claude's workspace can't reach these sites). |
| Cloudflare | Free hosting (Workers) and domains (Registrar) for client sites, deployed from GitHub. | See the client-launch-kit skill |
| Agensi, BuySkills | Marketplaces where we sell our skills. | Vic signs in himself |
| Printful | Merch production. | Via Shopify |
| Roblox Creator Hub, Roblox Studio | Publishing and building our Roblox games. | Mac mini |
| Base44 | The AURA DASH web version (contest entry, Dec 3). | |
| Mixamo | Free character animations (`assets/3d-mixamo/`). | |
| Music factory (our own tool) | Makes original tracks to license: one recipe per track renders the full version, 60/30/15 second cuts, a loop, stems, WAV and MP3. All synthesized (numpy, scipy, ffmpeg), no samples. Recipes and audio stay out of this public repo. | `tools/music-factory/`, catalog in `music-catalog/`. In use from Jan 2, 2027 |
| DistroKid | Distributor Vic chose Jan 2, 2027 for Spotify, Apple Music, TikTok and Meta. | Not signed up yet. Vic signs up, pays and enters tax details himself |
| Sound sources | Tera Mangala 365 Solfeggio samples (purchased), vetted Bandcamp vendors, our show themes and the music pool (`music-pool/README-approved-music-20261220.md`). | Music rules in `CLAUDE.md` |

## 6. Claude scheduled tasks (all times Eastern)

| Task | When | What it does |
|---|---|---|
| Choose_bot social handoff | 7, 9, 11 AM; 1, 3, 5, 7, 9, 10, 11 PM (at :12) | Schedules Choosebot's Hack The Matrix handoffs from the Shopify mailbox in Metricool. Tracks handled handoffs by month (fixed Dec 20). Stops itself from Jan 1, 2027 (Hack The Matrix retired); pause or delete then. |
| Daily content guard | 9:47 AM, 4:47 PM | Checks today's Hack The Matrix (through Dec 31, 2026 only), Daily Numerology (from Jan 2, 2027: builds the day if the daily task missed it), The Zodiac (skipped Dec 29 – Jan 4 during the Capricorn catch-up), Earthy Provisions and THE SKY; fills gaps; drafts THE SKY for approval. |
| Daily Numerology build & schedule | 3:43 PM, 9:43 PM | Builds tomorrow's Daily Numerology day in the cloud (notes from the book pages, Short + Full Day, voice, covers), pushes it and schedules the Short (8:00 AM) and Full Day (8:30 PM). Starts with Jan 2, 2027 (Jan 1 was booked by hand on Dec 29). |
| Earthy Provisions · Sardonyx daily scheduling | Dec 29 – Jan 4, 12:07 PM and 2:07 PM | Schedules each Sardonyx episode at 12:30 PM once Choosebot's render is on the renders branch. |
| The Zodiac · Capricorn catch-up scheduling | Dec 29 – Jan 4, 4:17, 5:17, 7:17 and 9:17 PM | Books two Capricorn episodes a day (6:00 PM and 7:00 PM ET) from Ep 1 until the series catches up on Jan 4 (the-zodiac/CATCHUP-capricorn-20261229.md), once Choosebot's renders are on the renders branch. |
| Earthy Provisions · Holly daily scheduling | Dec 15–21 | Schedules each Holly episode; ends Dec 21. |
| Earthy Provisions · Hashish daily scheduling | Dec 22–28, 12:07 PM and 2:07 PM | Schedules each hashish episode. |
| Pinterest weekly scheduling | Sundays 10:23 PM | Schedules the week's pins from Choosebot's images (Pinterest content on hold since Dec 7). From 2027: no Hack The Matrix pins or day wallpapers. |
| Destiny Grid refresh | Daily 8:39 PM | Updates the Destiny Grid overview page. |
| Daily wall check | Daily 7:43 PM | Moderates The Wall on the site and lists petitions. |
| Whalebot weekly scorecard | Sundays about 7 PM | Turns Choosebot's weekly trading report into a scorecard. |
| Trading bot weekly check reminder | Sundays 6:57 PM | Reminder to send /pnl and /astro to the paper bot. |
| Whale wallet keep/drop reminder | 1st of the month, 8:37 AM | Monthly keep/drop reminder. |
| Morning brief | Daily, morning | Vic's daily brief. |
| Heartbeat | Several times a day | Check-ins between 9 AM and 10 PM. |
| Aura Dash Thursday meme drop | Thursdays 3:37 PM | Drafts the week's AURA DASH meme pack. |
| TikTok daily promo pick (Nov 8–12) | — | Expired; can be deleted. |

## 7. Evaluated, not installed (Dec 21–24, 2026)

| Project | What it is | Verdict for us |
|---|---|---|
| [dreammis/social-auto-upload](https://github.com/dreammis/social-auto-upload) (MIT) | Posts to YouTube, TikTok, Instagram and Facebook Pages by driving Chrome with saved logins. | Free Metricool alternative in part, but against platform terms. Only test on a low-stakes account. No Threads or Pinterest; YouTube scheduling still in development. |
| [sarpstar/cinecode](https://github.com/sarpstar/cinecode) (MIT) | Films made with code: shorts, long YouTube documentaries, ads, music videos. | **Top pick** for the long-form documentaries. 3D scenes need a graphics card (Mac mini). |
| [kiselas/every-frame-is-code](https://github.com/kiselas/every-frame-is-code) (MIT) | Rules and building blocks for code-made motion graphics, with a pixel-art mode. | Usable in a Claude chat with no setup; fits The Zodiac's pixel look. |
| [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) (Apache-2.0) | Site and product promos from real page captures (Remotion). | **Top pick** for the interactive-experience promos from Jan 2027. Page captures need the Mac mini. |
| [mylxsw/cinematic-video-skill](https://github.com/mylxsw/cinematic-video-skill) (MIT) | Fact-checked history explainer films with a code-made score (Remotion). | Overlaps cinecode; skip. Related: [Moh4696/cinematic-skill](https://github.com/Moh4696/cinematic-skill). |
| [Leonxlnx/escapement](https://github.com/Leonxlnx/escapement) (MIT) | A 36-second film Claude made by driving Blender from Python. | Reference only: needs Windows, Blender and hours of graphics-card rendering. |
| [scrolltide/ai-studio-skill](https://github.com/scrolltide/ai-studio-skill) (skill MIT; its builds free for own and client sites, no resale) | Websites that animate as you scroll. | Good for client sites and landing pages; has a zip for Claude.ai. |
| [Aaryan1524/Visualize](https://github.com/Aaryan1524/Visualize) (MIT) | Interactive 3D cutaway and diagram lessons with narration. | Narrow; maybe a THE SKY "why planets look retrograde" explainer. |
| [fahniazz/claude-shorts-skills](https://github.com/fahniazz/claude-shorts-skills) (MIT) | 3D cartoon story Shorts, word-synced captions, Minecraft videos. | Cartoon skill fits the animated series after Brain Slug News (tested on an M1 Mac). |
| [anomalyco/blood](https://github.com/anomalyco/blood) (MIT), with [anomalyco/blood-web](https://github.com/anomalyco/blood-web) | New programming language from Anomaly, the OpenCode team (Dec 22, 2026): apps for Mac and Linux, plus WebAssembly for the web. blood-web builds web pages in Blood with no hand-written JavaScript. Early pre-alpha: no backward compatibility before 1.0, and its encryption (TLS) is unaudited ("do not use in production"). | **Passed on for now** (Vic, Jan 2, 2027). If we pick it up again: a pilot first, one self-contained interactive piece as a WebAssembly block on a Shopify page. The Shopify theme, checkout and logins, Roblox (Luau only) and anything touching payments stay as they are. Not installed yet: GitHub release downloads are blocked in the Claude cloud workspace (403); it installs on the Mac mini (macOS 15+, Apple Silicon) with one command. |
| [danielwh2/ply2d](https://github.com/danielwh2/ply2d) (MIT) | Spinning fake-3D pixel objects with no graphics card; sprite-stacking skill. | **Tried Dec 22, 2026:** a spinning pixel Capricorn sea-goat for The Zodiac (the-zodiac/capricorn-seagoat-test-20261222/), built in the cloud with its sprite-stacking helpers, no install needed. Waiting on Vic's verdict. Other uses: Earthy Provisions stones, spinning items on the site. |
| [kalil0321/reverse-api-engineer](https://github.com/kalil0321/reverse-api-engineer) (MIT) | Turns a website's own traffic into a typed API client. | Only for our own sites or with permission, never platforms' private APIs (account risk). Works with Hermes and local models. |
| [karpathy/autoresearch](https://github.com/karpathy/autoresearch) | An AI agent runs short AI-training experiments overnight on one NVIDIA GPU and keeps only the changes that improve one score. | Not for us as is (we don't train AI models or have that GPU). Borrow the pattern for trading backtests: one file to change, a fixed-length test, one score. |
| [algorithmicsuperintelligence/openevolve](https://github.com/algorithmicsuperintelligence/openevolve) (Apache-2.0) | Evolves code with an AI against a score we define (an open AlphaEvolve). Runs on the Claude Code CLI or any AI API. | Later, for trading-strategy search once our backtest is trustworthy (a trading fork exists: tarsyang/quantevolve). Watch API costs and overfitting. |
| [ReflexioAI/reflexio](https://github.com/ReflexioAI/reflexio) (Apache-2.0) | Turns an agent's conversations and corrections into lasting "playbooks"; benchmarked on a Hermes agent like Choosebot. Self-hosted is free apart from AI calls; a hosted version has a paid tier. | Only if Choosebot keeps repeating the same mistakes. Claude already keeps its lessons in CLAUDE.md, memory and skills. |
| [zadescoxp/calibrain-harness](https://github.com/zadescoxp/calibrain-harness) (MIT) | Forward-tests fast prediction models on crypto perpetuals with demo money only, and scores every prediction (calibration, edge after costs, walk-forward checks). | Can't use as is: it only places orders on Bybit's demo and testnet, and Bybit doesn't serve US residents. It also needs a key for an outside prediction model (Kairos or Jev; prices not listed). Borrow its scoring ideas for our paper bot's weekly report. |
| [esengine/estella](https://github.com/esengine/estella) (Apache-2.0; the editor is a free download, not open source) | A 2D and 3D game engine whose editor Claude can drive directly (181 tools: scenes, scripts, sprites, sound, 3D models, scripted playtests). One project ships to the web, desktop apps (Windows, macOS, Linux), native iOS and Android, and single-file playable ads. Still pre-1.0 (v0.136). | Best fit so far for the app-store goal: the psychic games app, or AURA DASH beyond Roblox. The editor runs on the Mac mini and Claude connects through Claude Code. Doesn't replace Roblox Studio. |
| [21ar/open-ui](https://github.com/21ar/open-ui) (no license file) | A reference library of 2,500+ screen recordings of how 500+ real apps and sites respond to taps, swipes and drags, each with a written design guide; plus 169 Swift code samples. Built for designers and AI agents. Very large to download (about 11 GB); its web gallery or a partial download is enough. | Useful reference when designing interactions for the site, the psychic games app, MyDestinySpace or game menus. Study the patterns only: the recordings are other companies' apps and there's no license, so never copy their assets or put clips in our promos. |
| [synfig/synfig](https://github.com/synfig/synfig) (GPL-3.0) | 2D vector animation with bones and tweening, no frame-by-frame drawing needed. Its scene files are text and it has a command-line renderer. | **Top pick** for 2D animation: Claude can write and render scenes in a chat or on Choosebot's VPS. Fits Rabbit The Voodoo and the Brain Slug News host. |
| [svgdotjs/svg.js](https://github.com/svgdotjs/svg.js) (MIT) | A small library for drawing and animating SVG vector graphics in a web page. | Easy win: drops straight into our HTML video renderer and the site's interactive pages. |
| [effekseer/Effekseer](https://github.com/effekseer/Effekseer) (MIT) | Particle-effect editor (fire, magic, auras, sparks) for games, with players for Unity, Unreal, Godot and the web. | Good for aura and magic overlays (Strange World's aura layer, promos) and web games. Desktop editor, so the Mac mini. Not for Roblox, which has its own particles. |
| [freemocap/freemocap](https://github.com/freemocap/freemocap) (AGPL-3.0) | Free motion capture from ordinary webcams, no suits or markers; results go to Blender. | Only if Vic wants his own movement on our 3D characters (Matrix Guy, Strange World). He chose not to use his own capture for the Matrix skits in Nov 2026. |
| [opentoonz/opentoonz](https://github.com/opentoonz/opentoonz) (BSD) | Professional 2D animation software, based on the Toonz version Studio Ghibli used. | For Vic drawing and animating by hand; big learning curve, and Claude can't drive it. |
| [pencil2d/pencil](https://github.com/pencil2d/pencil) (GPL-2.0) | The simplest hand-drawn, frame-by-frame animation app. | For Vic's own quick hand-drawn animation, like his doodles. Claude can't drive it. |
| [friction2d/friction](https://github.com/friction2d/friction) (GPL-3.0) | After Effects-style vector motion graphics app. | Skip: a desktop app Claude can't drive, and our code-made videos already cover this. |
| [NatronGitHub/Natron](https://github.com/NatronGitHub/Natron) (GPL-2.0) | Node-based video compositor like Nuke, with Python scripting and a command-line renderer. | Only if we ever need heavy compositing; ffmpeg and Python cover our needs now. |
| [theatre-js/theatre](https://github.com/theatre-js/theatre) (core Apache-2.0, editor AGPL-3.0) | Keyframe animation editor for web and three.js scenes. | Skip: the public repo hasn't changed since April 2024 (work moved to a private repo). |
| [AcademySoftwareFoundation/openvdb](https://github.com/AcademySoftwareFoundation/openvdb) (Apache-2.0) | The industry library for smoke, cloud and fire volumes. | Nothing to install: it's already built into Blender. |
| [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) (code MIT; style guides and prompts CC BY-NC 4.0, with written permission to use them for your own and client films) | A Claude Code plugin with 99 film styles made in code (canvas and WebGL pages rendered frame by frame, scores built from free sample libraries, text-to-speech narration), plus a way to make a style your own. Films you make are yours, commercial ones included, and need no credit. | **Strong fit, try it first.** It's how we already make videos, with 99 ready looks: documentary, film and tape, evidence boards, screens, pixel games, 3D miniature and more. Uses: new show looks, client promo kits, Brain Slug News, long-form docs. Limits: don't put its guides or prompts into skills we sell on Agensi (that needs their commercial licence), and don't reuse its demo films that show Clawd or other brands. Needs ffmpeg 7+ (the cloud workspace has 6.1; the pip package imageio-ffmpeg ships a newer one). Install per chat by cloning, or `claude plugin install lemo-opuscar@lemolab` in a Claude Code terminal. |
| [patch-gg/pixelfx](https://github.com/patch-gg/pixelfx) (MIT) | 244 pixel-art effects, each a small JavaScript file with no dependencies: fire, magic, lightning, weather, impacts, pickups, UI, transitions, critters. Exports sprite sheets for any engine, plus a Claude Code skill for making new ones. | **Strong fit.** The Zodiac (GBA pixel style: fire for Sagittarius and Aries, water for Cancer, auras and sigils), HTM Glitch pixel stills and CRT transitions, Roblox games (sprite sheets as flipbook textures and particles) and the AURA DASH web game. Free for commercial use. |
| [librosa/librosa](https://github.com/librosa/librosa) (ISC) | Python audio analysis: beats, tempo, onsets, pitch, chroma, spectra. | **Adopt when needed (pip install).** Cut videos on the beat of the music, check that a subliminal's solfeggio tone is really in the mix (a step in our sleep-subliminal skill), and log the tempo and key of tracks in the music pool. |
| [ManimCommunity/manim](https://github.com/ManimCommunity/manim) (MIT; the original is [3b1b/manim](https://github.com/3b1b/manim), MIT) | The Python animation engine behind 3Blue1Brown: precise geometry, graphs and equations, rendered to video. | **Good fit for diagrams.** The Zodiac's degrees, geometric shapes and Platonic solids; THE SKY's orbits, aspects and moon phases; sacred geometry in HTM; charts in long-form docs. Installs with pip in the cloud workspace (LaTeX optional). Our HTML and canvas pipeline already covers simpler diagrams. |
| [pmndrs/react-three-fiber](https://github.com/pmndrs/react-three-fiber) (MIT), with [pmndrs/drei](https://github.com/pmndrs/drei) (MIT) | Writes three.js 3D scenes as React components, with a large set of helpers (orbit controls, text, environment lighting, glass and chrome materials). | **Use for the next big 3D site experience.** We already build with React and three.js (the Hack The Matrix web app), so it slots in: the 3D items menu, MyDestinySpace, the zodiac area, the psychic games app, and the Holo Chrome glass look on the site. Plain three.js stays fine for small scenes. |
| [tsunehimatoi/psd2live](https://github.com/tsunehimatoi/psd2live) (editor GPL-3.0; the `p2l-runtime` player MIT) | A free, open Live2D-style 2D rigging and animation suite. It turns a layered PSD (or images and SVG) into a rig that moves: head turns, blinking, expressions, auto shadows, hair and cloth physics, and lip-sync from a WAV. It has a desktop editor (macOS 13+), a headless engine with a CLI and MCP for agents, a web player (WASM + WebGL), and exports to Cubism and VTube Studio, MP4, WebM, ProRes 4444 with transparency, PNG sequences and sprite sheets. | **Good fit for 2D characters that talk.** Uses: the Brain Slug News anchor and the animated series planned after it, a 2D talking version of the host for Shorts, a VTuber avatar for the 24/7 channel's live shows, and an animated mascot on the site from Vic's own art. Our voices (Kokoro or Vic's) drive the lip-sync. The headless Linux build bundles its own runtime, so it can run in the cloud workspace. The art needs to be split into layers first (eyes, mouth, hair, and so on); the MIT skill [shino369/live2d-from-image](https://github.com/shino369/live2d-from-image) shows how. GPL covers the editor's code only, not the characters or videos we make. |

## 8. Retired or replaced

- Adobe Creative Cloud: cancelled (after the 8th subliminal).
- galaxy.ai: earlier subliminal clips (Kling, MiniMax); new clips go through fal.ai.
- Choosebot playlist music and stock music packs: not allowed under our music rules.
- The old Hermes Telegram bot (Hermes_Nobara_Bot): deleted; replaced by @cyd_whale_paper_bot.

## 9. Keeping this file current

- When we adopt, try, evaluate, change or drop any GitHub project, plugin, skill, connector, scheduled task or
  outside service, update this file in the same chat and change "Last updated".
- Then replace the Shopify Files copy (same file name) so both copies match.
- New candidates go in section 7 with a one-line verdict; move a row to section 4 or 5 once it's in use.
