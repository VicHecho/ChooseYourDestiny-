---
name: roblox-update-release-checklist
description: Ship every Roblox game update properly. Test, publish from Studio without clobbering Team Create, put the version in the experience name, refresh the icon and thumbnails, verify the share preview, and make a promo. Use whenever a Roblox update is ready.
---

# Roblox update release checklist

An update isn't finished when you hit Publish. Players find your game through its name, icon, thumbnails and the preview card shown when someone shares the link. This checklist ships all of it, every time.

## 1. Build and test
- Bump the version in the game's config (e.g. `Config.Version = "0.5.1"`).
- Run your tests: any static checks, course or level tests, and simulated play scenarios. Fix failures before publishing.
- Build a dated place file (e.g. `out/MyGame_20261209a.rbxlx`) and keep a dated backup of the source.

## 2. Studio
- **Before opening anything,** close old or extra Studio windows for *this* game.
  - Never close, save over or dismiss another project's windows or recovery files.
  - If another project is open and busy, stop and ask.
- **Open the local place file and play-test it.** Look at what changed on screen, not just the logs.
- **If the live place uses Team Create, don't publish a local file over it.** Use the script-swap method:
  1. Bundle the changed script folders in the local file and copy them.
  2. Open the live place and paste them into ServerStorage.
  3. Swap them into place, play-test, then File → Publish.
  4. Clipboard order matters: copy the bundle, paste it into the live place, and only then put the swap command on the clipboard.
- **After publishing,** close the extra Studio windows again.

## 3. Creator Hub
- **Name:** put the version in brackets next to the experience name, e.g. `MY GAME [BETA] [v0.5.1]`. The start place shares the name.
- **Promotional text:** one short line about the update (under about 25 characters).
- **Icon:** upload a fresh 512×512 icon for the update and save it.
- **Thumbnails:** upload the new promo image on both tabs (Home Page and Experience Detail Page), set it active, and move it first on the detail page.
  - Browser automation tip: click Upload, press Escape to dismiss the picker, then set the hidden file input directly.
- **Share preview:** open the public game page (`roblox.com/games/<placeId>`) logged out, and confirm it shows the new name, first thumbnail and icon. That's what shared links display.

## 4. Promo and records
- Make a promo image for the update with stylized placeholders: no real people, no trademarked characters. Put a numeric date in the file name.
- Add the update to the project's changelog.

## Report
Say what you saw on screen versus what was only tested in simulation, the published place version, and anything still in moderation (new icons and thumbnails often show as pending at first; check again in 10–30 minutes).
