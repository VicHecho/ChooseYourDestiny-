---
name: cover-image-system
description: Give every piece of content a branded cover before it is scheduled. It uses one template per series, a consistent layout, readable-at-thumbnail rules, dated file names and backups, plus passing the cover as the video thumbnail. Use whenever content is being prepared for posting or a series needs a cover template.
---

# Cover image system

Covers are the storefront of a feed: on a profile grid, in YouTube search and in TikTok's cover row. This skill makes "every post has a cover" a rule, not an afterthought.

## The rule
Nothing gets scheduled without a cover:
- **Videos:** the cover is passed as the thumbnail (Reels, TikTok, Shorts, Facebook Reels, YouTube).
- **Carousels:** slide 1 is the cover.
- **Threads:** doesn't accept custom thumbnails, so skip it there only.

## 1. One template per series
Build a script per series (Pillow, or HTML plus a screenshot) that takes:
`art.png  "SERIES LABEL"  "EP N"  "TITLE"  "subtitle"  out.jpg`
and always produces:
- **Size:** 1080×1920 for vertical. Keep everything important in the centre 1080×1350, so it survives the 4:5 grid crop and the 1:1 profile crop. Make 1280×720 for long-form.
- **Hierarchy:** the series mark small at the top, the episode number, a big title (2–4 words), and an optional subtitle.
- **Art:** one strong subject with a clean background, high contrast against the text.
- **Thumbnail test:** downscale to 180 px wide. The title must still read and the subject must still be recognisable.
- **Brand constants:** the same fonts, colours and mark position every time. Vary only the art and the title.

## 2. Per-format guides
| Content | Cover source |
|---|---|
| Episodes | series template + episode art |
| Promos | a title card from the promo itself |
| Shorts built from slides | slide 1 at 9×16 |
| Long-form | 16:9 template, larger title, 1–3 words max |
| Carousels | slide 1, designed as a cover, not a content slide |

## 3. Naming and storage
- Use a numeric date in every name: `<series>-ep4-cover-20261209.jpg`.
- Save next to the episode's files and back up to a second place (a Git repo, cloud storage). Covers are reused for long-form, playlists and the website.
- JPEG at quality 90+. PNG only where transparency is needed; some platforms, including TikTok photo mode, reject PNG.

## 4. Attach on schedule
- Upload the cover to a public, version-pinned URL and pass it as the thumbnail field (in Metricool, `videoThumbnailUrl`).
- After scheduling, read the post back and confirm the cover is attached on each network.

## 5. Check
Put the last 9 covers side by side in a 3×3 grid, the way they'll show on the profile. Check that they look like one family, that no two neighbours look the same, and that every title reads.
