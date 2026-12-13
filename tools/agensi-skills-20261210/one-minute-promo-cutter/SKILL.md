---
name: one-minute-promo-cutter
description: Cut a 60-second vertical promo, with captions and posts, from a long video, a product or a launch. It uses a fixed beat structure (hook, three beats, logo sting, offers, end card), stylized placeholders instead of real people, and a cover. Use for any trailer, teaser or promo request.
---

# One-minute promo cutter

Every launch, update and long video deserves a promo. This is a fixed 59-second structure that works across Reels, TikTok and Shorts.

## Structure (1080×1920, 30 fps)
| Time | Beat | Content |
|---|---|---|
| 0:00 | Hook | the boldest line or moment; text on screen in the first second |
| 0:05 | Beat 1 | what it is |
| 0:13 | Beat 2 | the most striking moment or feature |
| 0:21 | Beat 3 | proof: a result, a quote, a number |
| 0:29 | Beat 4 | who it's for |
| 0:38 | Logo sting | 2–3 s brand mark |
| 0:41 | Offers | up to 4 cards: where, when, price or free, link |
| 0:54 | End card | the call to action and handle, held 5 s |

## From a long video
1. Find the moments: transcribe (Whisper) and pick lines that work out of context. Scan for the visual peaks too, e.g. `ffmpeg -vf "select=gt(scene\,0.3)"`.
2. Pull the clips with frame-accurate re-encoding (`-ss` before `-i`, then re-encode). Reframe 16:9 to 9:16 by cropping on the subject or using a blurred-background fill.
3. Lay them on the beat grid above, using the source audio for dialogue and ducking the music under it.

## From a product or launch (no footage)
- Build an HTML timeline with `window.seek(t)`: title cards, UI mockups, stylized placeholders (illustrated figures, silhouettes, abstract shapes). Never use real people's faces unless they've consented, and never use trademarked characters.
- Film it with Playwright as JPEG screenshots (quality 92), encode one MP4 per beat, and join them with `concat -c copy`.

## Every promo
- **Burned-in captions** for every spoken line, inside the safe area (avoid the bottom 20% and the right 15%, where the platform UI sits).
- **Silent version** if there's no voice: the text carries the story.
- **Check frames before the full render:** screenshot the hook, each beat and the offers at full size.
- **Cover:** a title card frame, saved as `<name>-promo-cover-<date>.jpg`.
- **Posts:**
  - a caption under 500 characters (hook, offer, call to action, 3–6 hashtags)
  - a title under 90 characters
  - the link in the first comment for Facebook
  - a 2–3 line voice script if the creator wants to voice it

## Deliver
`<name>-promo-<date>.mp4`, the cover, and `<name>-promo-posts-<date>.md`.
