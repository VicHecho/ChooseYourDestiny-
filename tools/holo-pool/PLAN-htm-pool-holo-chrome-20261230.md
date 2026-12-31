# Plan · Rework the Hack The Matrix image pool into Holo Chrome · 20261230

Vic, Dec 30: "we need a plan to take our current htm image pool and rework them to current holo chrome theme."
Status: **sample covers made, waiting for Vic's OK to use them** (Jan 1 and Jan 2 samples in this folder).

## Vic's answers (Dec 30, 9 PM)
1. Use: cover images for TikTok, YouTube and Instagram videos, plus Facebook and Discord posts.
2. Chrome icons straight on the colour background. No glass panel.
3. Colours change with the day of the week.
4. (Archive question explained: the old Hack The Matrix day wallpapers and covers stay as they are.)

## What changed in the approach
- There's no need to redraw all 130 icons up front. `holo_cover_20261230.py` draws the day's icon when that day is
  built. Daily Numerology Day N uses book Day N's icon set (`tools/htm-pipeline/days/decNN/stills`), and the icon
  is picked to match the day's exercise: Day 1, "the sole of your right foot", gets the foot; Day 2, "the little
  finger", gets the hand.
- Book Day 8 has no icon set, so it borrows one from the rest of the pool (the same pick every time).
- Three covers per day: vertical 1080x1920 (TikTok, Instagram, YouTube Shorts, Facebook Reels), wide 1920x1080
  (YouTube Full Day, Facebook video post), square 1080x1080 (Facebook and Discord posts). Each keeps the Daily
  Numerology header (date in chrome, today's number and word) so it still reads as the show.

## Original plan (kept for the record)

## What's in the pool
- **Glitch stills: 150 files, 130 unique icons.** Covers Nov Days 20–30 and Dec Days 1–31. Pixel art drawn by
  code: an 86 x 86 grid, green on black, 860 x 860. Lives in `tools/htm-pipeline/days/*/stills/gs_*.jpg`.
  This is the pool.
- **Shopify Files, Hack The Matrix archive:**
  - about 30 Glitch covers and 10 Full Day covers (`cyd-htm-dayNN-*-cover.jpg`)
  - the day wallpapers (`cyd-htm-day-DD.jpg`), the 31-codes image and the title image

  CLAUDE.md keeps the Hack The Matrix pages as an archive, so this plan leaves these as they are unless Vic says
  otherwise.

## Approach
Redraw each icon from its own pixel data, not with AI. It costs $0 (no fal credits), keeps every shape exactly,
and every icon comes out matching. The look matches the Dayplanner and Daily Numerology Holo Chrome:
- the weekday pastel aurora palette
- a frosted glass panel
- chrome-shaded pixels with a soft shadow
- the day's accent colour on the secondary (dim) pixels

Script: `tools/holo-pool/holo_still_20261230.py`. Sample: `tools/holo-pool/holo-pool-sample-20261230.jpg`
(compass, flower, lock, cloud).

## Steps
1. **Catalog.** One master per icon (130). Tag each with the exercise line it illustrated in the Hack The
   Matrix spec files, plus a theme (nature, body, cosmos, objects, symbols), in `holo-pool/catalog-*.csv`.
2. **Lock the look.** Vic approves or adjusts the sample: chrome strength, panel or no panel, palette rule.
3. **Batch render.** For each icon, one transparent chrome icon PNG to place on any card or video, plus
   ready-made square (1080), vertical (1080 x 1920) and horizontal (1920 x 1080) versions in the default palette.
   The builders compose other palettes on the fly, so we don't store 7 copies of everything.
4. **Check.** Contact sheets of 20 icons each. Icons whose details merge after line thickening (the flower,
   for example) get re-rendered without it.
5. **Store and back up.** All of it goes in the repo under `holo-pool/`, file names with numeric dates. Only the
   images used on the site go to Shopify Files.
6. **Use it.** Daily Numerology can pick the icon that matches the day's exercise (Short scenes, Full Day
   chapters). Other options: covers, the home page carousel, Pinterest, promos. Changing the approved Daily
   Numerology look needs Vic's OK first.

Cost: $0. Time: rendering takes minutes; the check passes take one session.

## Questions for Vic
1. What will the reworked pool be used for? (Daily Numerology videos, covers, site, Pinterest, merch)
2. Keep the glass panel, or just chrome icons on the aurora?
3. Palette: follow the weekday (like Daily Numerology), or give each icon its own fixed colours?
4. Leave the Hack The Matrix archive images (day wallpapers, old covers) as they are? (Recommended: yes.)
