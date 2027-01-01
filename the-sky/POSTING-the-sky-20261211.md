# THE SKY · how each day posts (with music) · updated 20261211

Vic's choice (Dec 11, 2026): keep the swipe carousel AND post the music Short as a Reel the same day.
Posting still waits for Vic's approval of the day's sheet and captions.

| Platform | Post | Music |
|---|---|---|
| Instagram | Carousel (slides 01–06, 1080x1350) | none possible by API (IG only takes music on Reels) |
| Instagram | **Reel** = the-sky-<date>-short.mp4, ~1 h after the carousel | the Short's own music bed |
| TikTok | Photo mode (9x16 JPEGs) | `tiktokData.autoAddMusic: true` (TikTok adds a recommended track) |
| Facebook | Photo post (slides), link in first comment | none possible by API |
| Facebook | **Reel** = the Short, same time as the IG Reel, link in first comment | the Short's music bed |
| Threads | Carousel post | Threads has no music; no extra video (keeps the daily count down) |
| YouTube | Short (already had music) | the Short's music bed |

- Reel cover (videoThumbnailUrl) = slide 1 at 9x16 (9x16/<first>.jpg).
- Reel caption = the Instagram/Facebook carousel caption with "Swipe for today's sky" changed to "Today's sky in 30 seconds".
- Media URLs: raw.githubusercontent.com/VicHecho/ChooseYourDestiny-/<commit SHA>/the-sky/<date>/...
- Daily post count: +1 IG Reel, +1 FB Reel. TikTok stays at one post.
- MUSIC SOURCE (Vic, Dec 11): only our own show music, which is always approved. Use that date's The Zodiac theme (the-zodiac/<date>/*.m4a: sag-theme-remix-20261201.m4a in Sagittarius season, cap-theme-20261222.m4a from Dec 22, and from Jan 1, 2027 the Strange World cue 01 bed, started at 9.88 s). If that date has none, use the Earthy Provisions theme (earthy-provisions/drops/*/earthy-provisions-theme-loop-20261206.m4a). Lay it under the Short with ffmpeg (trim to length, 0.6 s fade in, 2 s fade out, loudnorm I=-16). No Choosebot playlist music, no stock packs.
