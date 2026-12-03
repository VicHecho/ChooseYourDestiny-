# The Zodiac drop

The Zodiac is the daily sign series (formerly "Sign Season"): one new episode every day. Works like the HTM daily drop. One folder per release date: `the-zodiac/YYYY-MM-DD/`
- `*.html` — the episode (pixel engine; video mode is driven by `setT`). From Ep 2 on, everything episode-specific sits in the `window.EPV` block at the top of the script (titles, text, art, bump, end card, which promo cards)
- `*-posts-*.md` — caption + the voice script (one continuous narration, 5 paragraphs: title, main, bump, promos — one sentence per promo card — end)
- `*.m4a` — the music bed for that episode
- `cyd-wordmark-glow-*.png` — the logo splash the episode opens on
- images the page loads (`wall-phone.png`, `htm-cover.jpg`)
- `*-preview-*.txt` — ready-to-paste preview text for Vic's personal TikTok
- covers live in `the-zodiac/covers/` (one per episode, built on the sign's wallpaper)
- `READY` — written last; only pick up a folder once this file exists

## Choose_bot steps
Render each episode at **6:00 AM ET on its air day** (the folder date), push it to `renders` and send Vic the MP4 **plus the full text of that day's `*-preview-*.txt`** (paste it as a message so he can copy it straight into his personal TikTok, and push the .txt to `renders` next to the MP4), **and attach that day's cover image** `the-zodiac/covers/the-zodiac-sag-epNN-cover-YYYYMMDD.jpg` (two-digit episode number) so he can set it as the TikTok cover. Vic has until 3:30 PM to reject it; if he does not, Claude schedules it for 6:00 PM that day on Instagram, TikTok, YouTube and Threads. If Vic rejects it, fix and re-render as he asks.

1. Read the **Voice script** in the posts .md and make **one** voice file with the regular Hack The Matrix voice and settings (same as the HTM day videos). Read it as one take. Leave a full breath (about 1 second) between paragraphs and follow any pronunciation note in the script.
2. Render: `python3 tools/zodiac_render_mp4.py the-zodiac/YYYY-MM-DD <voice file> <out.mp4>`
   - Opens on the glow logo splash (2.4 s), then the episode.
   - Scene cuts and the emoji captions follow the pauses in the voice. Video length = voice + about 6 s.
   - Music is ducked under the voice; final loudness is about -15 LUFS.
   - Needs the colour emoji font: `sudo apt install fonts-noto-color-emoji` (one time).
3. Check the JSON it prints: no scene should be shorter than about 2 s. If one is, the paragraph pauses were too short: regenerate the voice with longer pauses.
4. Final cut: push the MP4 and the voice file to the **`renders`** branch (not main), in `the-zodiac/YYYY-MM-DD/final/`, named `the-zodiac-<sign>-ep<N>-final-YYYYMMDD.mp4` and `…-voice-YYYYMMDD.wav`. Also send Vic the MP4 on Discord.
5. Don't post anything yourself: Claude schedules it in Metricool.
