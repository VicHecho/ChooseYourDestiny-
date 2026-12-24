# Handoff → "hoodoo doc" chat · A Strange World trailer v2 · 20261223

From: Vic's main Claude chat (the one that built the Strange World trailer), Wed Dec 23, 2026.
To: the "hoodoo doc" chat that holds the story, the Hyatt source work, the CH-xx / LOC-xx lists and the strange-world-agent repo.
Vic will paste this in. Please answer with the **reply template** at the bottom so Vic can paste it back.

## Where the trailer stands

- **Show:** Choose Your Destiny: A Strange World, adapted from Hyatt, *Hoodoo – Conjuration – Witchcraft – Rootwork*, Vol. 1. Vic hosts. Unsolved Mysteries is the main influence (format and delivery, Vic's own content).
- **Trailer v1 (Dec 23):** 2:00, 1080p, music only. Machinima-style: every set and shot is built in code and rendered in 3D with **vork** on Vic's Mac mini. Vic's verdict: "passable".
- **Repo (public):** github.com/VicHecho/ChooseYourDestiny- → `strange-world/` (shot list: `trailer-20261220/TRAILER-shot-list-20261220.md`; the video is on the `renders` branch).
- **Cast built so far (main chat's own IDs; please map them to your CH-xx if they match):**
  - SW-P01 Man at the Crossroads (tall, long dark coat, wide-brim hat)
  - SW-P02 The Seeker (young man walking to the crossroads with a guitar)
  - SW-P03 The Informant (elderly Black woman, 70s, indigo head wrap, wire spectacles, calico dress, apron, shawl)
  - SW-H01 The Narrator (Vic's on-screen host, "the Matrix guy")
  - How they're made: a front image and a back image → 3D model (fal Trellis) → auto-rig on a Mixamo skeleton (Meshy on fal). Motion clips come from Meshy's 697-clip library.
- **Sets so far:** a moonlit crossroads in mist (code-built). The porch and the study are still stand-ins.
- **Narration:** draft lines only (placeholders for Vic). A text-to-speech narrator audition is waiting for Vic's pick.

## How to reach everything from the main chat

Chats don't share their transcripts. The bridge between them is the **public GitHub repo**, plus the connectors on Vic's account.

- **Repo:** https://github.com/VicHecho/ChooseYourDestiny- (no login needed to read it).
  - In a chat with code tools (Claude Code, or a claude.ai chat with a workspace): add the repo (owner `VicHecho`, repo `ChooseYourDestiny-`) or run `git clone https://github.com/VicHecho/ChooseYourDestiny-.git`.
  - In a plain chat: open files as `https://raw.githubusercontent.com/VicHecho/ChooseYourDestiny-/main/<path>`.
  - Code, docs and handoffs are on `main`. Rendered videos are on the `renders` branch.
- **Start with these files:**

| What | Path (on `main` unless noted) |
|---|---|
| This handoff | `handoffs/HANDOFF-hoodoo-doc-strange-world-trailer-v2-20261223.md` |
| Every tool, connector, skill, scheduled task and outside service we use, with its status | `toolkit/README-claude-toolkit-20261221.md` (backup copy: https://cdn.shopify.com/s/files/1/0664/8178/2959/files/README-claude-toolkit-20261221.md) |
| Trailer shot list, timings, render status, narration drafts | `strange-world/trailer-20261220/TRAILER-shot-list-20261220.md` |
| Trailer v1 video | `strange-world/trailer-20261220/strange-world-trailer-v1-20261223.mp4` on the **renders** branch |
| Cast file (look, traits, voice, portrait scene per character) | `strange-world/characters/characters-20261211.json` |
| How the 3D models and rigs were made, with fixes | `strange-world/characters/MODELS-20261212.md`, `strange-world/characters/README-characters-20261211.md` |
| Score cues (music written in code) and the approved music pool | `strange-world/music/`, `music-pool/README-approved-music-20261220.md` |
| Narrator voice audition (6 voices, waiting on Vic) | `strange-world/voice-audition-20261223/` |
| The pilot crossroads set | `strange-world/pilot-crossroads-20261211/` |
| Plan for talking 3D characters (mouths, lip-sync), for the final version | `strange-world/plans/PLAN-talking-3d-characters-lipsync-20261224.md` |
| Earlier capability handoffs (wider business view) | `handoffs/HANDOFF-market-demand-research-20261221.md`, `handoffs/HANDOFF-ai-model-project-20261216.md` |

- **Connectors are account-wide:** Shopify, Metricool, Hostinger, Claude Docs, artifacts, Claude Code Remote (scheduled tasks), Gojiberry and Canva. Turn them on in that chat's tools menu if they're off.
- **The Mac mini:**
  - The repo is cloned at `~/cyd`, and trailer renders land in `~/cyd/strange-world/trailer-20261220/renders/`.
  - A chat reaches the Mac only when it's linked to the Claude desktop app. To link one, Vic opens it in the desktop app on the Mac, uses + → Add folder and picks `~/cyd/strange-world`.
  - Without that link, Vic runs the one-line commands the chat gives him.
- **Choosebot** (Vic's Hermes agent on the Hostinger VPS) runs the fal jobs with its own key. It also renders voices, posts to Facebook and Discord, and swaps messages with Claude through the Shopify `cyd_bot` mailbox.

## What the main chat can do now (Dec 23, 2026)

Proven on Strange World:
- **3D characters from two images:**
  - front + back image → 3D model with fal Trellis (about $0.02)
  - automatic fixes for legs hidden inside coats and see-through gaps in clothes
  - auto-rig on a Mixamo skeleton with Meshy on fal ($0.20), with a walk and a run included
- **Motion library:** Meshy's 697-clip library through fal "rigging/multi-animation": $0.20 plus $0.12 per clip, up to 10 clips a call, optional finger bones. It includes:
  - slow, thoughtful and look-around walks
  - turns
  - talking with open hands, a raised hand, and Stand and Chat
  - seated interview answers, chair idles, sit-to-stand
  - elderly and limping walks, many runs and sprints
  - wall climbing and hanging
- **Sets built in code** and rendered in 3D with vork on the Mac mini's graphics card. Example: the moonlit crossroads with mist, fences, a signpost, a dead oak and a flickering lantern.
  - An automatic light check measures each face and fixes the lighting before the long render.
  - The overnight render script picks up where it left off after a stop.
  - It renders a shot in pieces when vork refuses a single frame.
  - About 11 seconds a frame at 1280x720.
- **Trailer builder:**
  - cuts timed to the score
  - title cards and case-file character cards
  - storyboard stand-ins for anything not rendered yet
  - real renders dropped in when they're done
  - builds the 2:00 trailer in about 2.5 minutes
- **Original score** written in code (cues 01–05). **Voices:** Kokoro text-to-speech auditions, Choosebot's voice, Vic's own recordings mixed under or over music.
- **Images:**
  - fal image models: portraits and in-world shots, edited to stay true to each character's reference front
  - pixel-art turntables
- **Video pipelines:** HTML/canvas scenes filmed frame by frame, ffmpeg, 8-hour subliminal builds.
- **Publishing:**
  - YouTube Studio in Vic's Chrome (scheduling, Premieres, thumbnails)
  - Metricool for Instagram, Facebook, Threads, TikTok, YouTube and Pinterest
  - the Shopify blog and Files
- **Planning and review:** Docs for scripts, Sheets, and shareable pages.

The full, current list is the toolkit README above.

**House rules:**
- Ask Vic before spending fal credits.
- The fal key never appears in chat or files.
- The repo is public, so no personal info goes in it.
- File names carry a numeric date.
- Work is backed up to GitHub.
- Nothing posts without Vic's yes.

## Vic's notes for v2 (Dec 23, 10:47 AM ET)

1. Include **the scene from the story with the lady on the wall looking creepy**.
2. **Narrator / host** walks slowly into a room, either a museum-type environment or the mist from the preview, then engages the camera and talks with his hands. The mannerisms are a nod to Robert Stack's hosting.
3. Showcase the **interview scene**:
   - dim-lit wood-panel wall
   - brown / red / orange sofa
   - a table with a lamp
   - The informant on the sofa is either **blacked out like a silhouette** or **leaning forward, fully visible**, depending on how much we know about their appearance.
4. The main chat will add more walk and run animations, so the characters don't all share the same stock cycle.

## What the main chat needs from you

1. **The lady on the wall:**
   - which account and page, with your [VERBATIM-VERIFIED] / [PENDING] status
   - her CH id and the LOC id for the scene
   - what exactly happens: is she clinging to or crawling on the wall, in a spider-walk or backbend (like the CH-01 profile shot), appearing in or on the wall like a picture or shadow, or something else?
   - where and when: the room, time of day, the light source, who sees her and from where
   - **her look**, detailed enough to write a front-view image prompt: age, build, hair, clothes, era, anything uncanny
   - any locked colours, aura rule or guardrail that applies to her (for example the two-witch colours, or "dead means no aura")
   - **existing art:** paths in strange-world-agent to any front, back or profile views of her (greenscreen views are ideal). The main chat can turn a front and back view into a rigged 3D model.
2. **Interview informants:** for each account the trailer could show, tell us whether we know the informant's appearance. Known means fully visible, leaning forward. Unknown means a silhouette. Add short look notes where they're known.
3. **Optional:** one or two lines of testimony that could appear on screen over the interview shot, with page and verification status.
4. **Conventions:** anything from choose-your-destiny-conventions the main chat must respect in these shots. For example: Hyatt is frame-only, no host narration over testimony, and the [HOST] tag.

Please don't generate images or spend fal credits for this. Vic approves spending in the main chat. Keep personal info out, because the repo is public.

## Reply template (paste back into the main chat)

```
## SCENE CARD · Lady on the wall
- Account / page:
- Source status: [VERBATIM-VERIFIED] / [PENDING]
- CH id / name:
- LOC id / setting:
- What happens (2–4 sentences):
- Her look (front-view prompt, one paragraph):
- Pose / motion on the wall:
- Light, time of day, mood:
- Who sees her, from where (camera POV):
- Colours / aura / guardrails:
- Existing art (paths in strange-world-agent):
- Testimony line for screen (optional; page; verified?):

## INTERVIEW INFORMANTS
| Account | CH id | Appearance known? (visible / silhouette) | Look notes |
|---|---|---|---|

## CONVENTIONS TO RESPECT
-
```
