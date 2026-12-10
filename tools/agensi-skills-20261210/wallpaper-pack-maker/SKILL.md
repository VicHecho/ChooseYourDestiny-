---
name: wallpaper-pack-maker
description: Turn one artwork into a sellable wallpaper pack. It makes phone, tablet, desktop, 4K, ultrawide and watch sizes with focus-point cropping or a blurred-backdrop fit, plus a preview sheet, listing copy and pricing guidance. Use when making wallpapers to sell, give away as lead magnets or post as content.
---

# Wallpaper pack maker

Wallpapers are a classic low-effort digital product and a strong lead magnet. This skill turns one artwork, or a series, into a clean pack of every common size.

## 1. Art requirements
- Use art you own or generated yourself, at least 3000 px on the long side so 4K and tablet sizes stay sharp. The script warns below 1500 px.
- No trademarked characters, logos you don't own, or real people's likenesses.
- Leave calm space where the phone clock and dock sit: the top 25% and bottom 15% of the phone sizes. Keep the subject centred, or set a focus point.

## 2. Make the pack
```
pip install pillow
python3 scripts/pack.py art.png out/ --name aurora --date 20261210 --focus 0.5,0.45
python3 scripts/pack.py logo.png out/ --name logo-glow --date 20261210 --fit contain --bg 10,7,28
```
- **`cover`** (the default) crops to fill around the focus point. Use it for scenes and illustrations.
- **`contain`** places the whole art on a blurred, tinted copy of itself. Use it for logos, wordmarks and centred subjects.
- **Sizes:**
  - iPhone 1179×2556, iPhone Max 1290×2796
  - Android 1440×3120, iPad 2048×2732
  - desktop 1920×1080, 4K 3840×2160
  - ultrawide 3440×1440, watch 396×484
- It also writes `<name>-preview-<date>.jpg`, a sheet of all the sizes.

## 3. Check
- Open the preview sheet. The subject should survive every crop, with no cut-off heads or text.
- On the phone sizes, picture the clock over the top quarter. Is anything important hidden?
- Zoom the 4K file to 100%: no banding (add 1–2% noise to gradients if there is), and no upscale mush.

## 4. Package and sell
- **Pack:** zip the files with a README listing the sizes and the licence ("personal use, no resale").
- **Product images:**
  - the preview sheet
  - a phone mockup made with a mockup tool or your own photo (no stolen mockups)
  - a desktop mockup
- **Pricing:**
  - single designs free or at a low price
  - packs of 5–10 designs at a modest price
  - matching phone and desktop sets as one product
  - free designs as an email lead magnet
- **Listing:** what's included (sizes, count), a preview, how to set a wallpaper on iOS and Android, and the licence.
- **Content:** post a "which one are you?" carousel of the designs, with the pack linked.

## 5. Series
Make themed drops (zodiac signs, seasons, colourways of a logo) as consistent sets: same layout, new art or colour. Collections sell better than one-offs.
