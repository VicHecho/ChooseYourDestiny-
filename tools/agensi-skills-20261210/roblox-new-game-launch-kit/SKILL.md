---
name: roblox-new-game-launch-kit
description: Launch a new Roblox experience properly the first time. It covers the pre-publish checklist, experience settings (genre, maturity questionnaire, devices, monetization), name, icon, thumbnails and video, description copy, a share-preview check, launch promo and first-week analytics. Pairs with roblox-update-release-checklist. Use when a Roblox game is about to go public.
---

# Roblox new game launch kit

A first publish decides whether the algorithm gives your game a chance. This kit makes sure the store page, settings and promo are ready the moment the experience goes public. For later updates, use the roblox-update-release-checklist skill.

## 1. Pre-publish checks (in Studio)
- Play-test solo, then with a local server of 2–4 players (Test → Clients and Servers). Check joins, leaves, data saving and the mobile UI (Device Emulator: phone and tablet).
- DataStores: test with "Enable Studio Access to API Services" on, and check that saving and loading survive a rejoin.
- Performance: watch the MicroProfiler and memory on the emulated phone. Aim for 60 fps on mid-range phones.
- Remove test commands, admin backdoors and free-model scripts you haven't read. Free models are the main source of malicious scripts.
- Version: set `Config.Version = "0.1.0"`, and keep a dated place-file backup.

## 2. Experience settings (Creator Hub)
- **Name:** short, searchable and unique. Put the version in brackets: `MY GAME [BETA] [v0.1.0]`.
- **Description:**
  - first 2 lines: what you do and why it's fun
  - then features, controls and update notes
  - avoid keyword stuffing, which breaks Roblox's rules
- **Genre and subgenre:** the closest real fit.
- **Maturity and compliance questionnaire:** answer it honestly. It sets the content label and who can see the game.
- **Devices:** enable phone, tablet, console and VR only where they've been tested.
- **Access:** public, with private servers optional. Use friends-only access first for a soft launch.
- **Monetization:** game passes and developer products with clear names and icons; never a pay-to-win wall in the first minutes.
- **Social links:** a Discord, YouTube or X group where it's allowed (age rules apply).

## 3. Store page art
- **Icon:** 512×512, one bold subject, readable at 50 px, no small text.
- **Thumbnails:** 1920×1080, 3–5 of them: action, the core loop, a social moment, the best area, a feature callout. The first one does most of the work.
- **Video thumbnail (optional):** 15–30 s of real gameplay.
- Upload on **both** surfaces (Home Page and Experience Detail Page), set them active, and put the best one first.
- Use original art only: no trademarked characters, logos or real people.

## 4. Publish and check the share preview
- File → Publish to Roblox.
- Open `roblox.com/games/<placeId>` logged out, and paste the link into a chat app to check the preview card. The name, icon and first thumbnail should all be the new ones.
- New images often sit in moderation as "pending" for a while. Check again later and re-upload if one is rejected.

## 5. Launch promo
- A 30–60 s vertical gameplay promo: hook in the first second, the core loop, the funniest or most intense moment, and "Play free on Roblox" with the game name.
- 3–5 posts across TikTok, Shorts and Reels in launch week, plus a Discord announcement.
- Roblox advertising and sponsored experiences if there's budget: start small and measure cost per play.

## 6. First week
- Watch Creator Hub analytics daily: day-1 retention, session length, the drop-off points in the funnel, and conversion on passes.
- Fix the biggest drop-off first, and ship it with the update checklist.
- Answer player feedback publicly. Pin update notes.
