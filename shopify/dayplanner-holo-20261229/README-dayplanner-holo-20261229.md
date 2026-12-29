# The Metaphysical Dayplanner · Holo Chrome restyle (Dec 29, 2026)

Vic: "That subscription can remain The Metaphysical Dayplanner interactive experience. Update the aesthetic to holo chrome."

Theme: live theme "CYD · Nov 4 · face reading 1–3 photos" (gid://shopify/OnlineStoreTheme/167927021743), page /pages/dayplanner.

What changed in the theme
- snippets/cyd-dp-css.liquid: full rewrite (copy here: cyd-dp-css-20261229.liquid). Pastel aurora per planetary weekday on the page body, glass panels, chrome display type (Boldonse), Outfit text, ink pill buttons, chrome ghost buttons. Loads Boldonse + Outfit from Google Fonts (the theme already uses Google Fonts in other sections).
- sections/cyd-dayplanner.liquid: #cyd-dp gets data-orb="holo" and data-dow (weekday from Liquid), the title is wrapped in span.chrome, the flat fallback die is white (edits: cyd-dayplanner-edits-20261229.sed).
- snippets/cyd-dp-js.liquid: the loop canvas reads the day colours from CSS, Outfit text, and picking a day in the strip switches the palette to that day's planet (edits: cyd-dp-js-edits-20261229.sed).
- assets/cyd-orb-3d.js: a pearl/iridescent chrome orb with a dark window, only when the orb sits inside data-orb="holo". The home carousel slide and the Earthy Provisions page keep the old blue orb (edits: cyd-orb-3d-edits-20261229.sed).
- sections/cyd-dp-ebook.liquid: the free ebook box restyled to match (lines 20 onward: cyd-dp-ebook-tail-20261229.liquid). Same form, tags and wording.

- On this page only, the site-wide Wired scanline overlay is switched off (body:has(#cyd-dp)::after).
- Saved to the live theme as commit 09de6131 ("Restyle The Metaphysical Dayplanner page in Holo Chrome") and published Dec 29, 2026 with Vic's OK.

Not changed (waiting on Vic): the Hack The Matrix wording on the page and in the ebook box, the /blogs/hack-the-matrix links, the "free until January 1" period. Price check: the page's $3.33 is right (the $3.36 list price minus the subscription plan's 1% off).

Palettes: same as daily-numerology/tools/dn_short_build_20261228.py (Sun..Sat).

## Wording update (Vic approved, Dec 29, 2026, ~12:00 PM ET; published as theme commit 17f0c853)
- Hack The Matrix wording replaced: top line, day-strip label ("dayplanner · Month Year"), vault line ("Then hold the codes in your mind’s eye, say them out loud or project them nearby."), panel 04 is now "today’s numerology" with a "watch today’s Daily Numerology" button to the CYD YouTube channel (https://www.youtube.com/channel/UCqZCChEl5RupHnHEFtI1KyQ), and the "what members get" list.
- The page no longer pulls Hack The Matrix blog posts, wallpapers or the book briefs for days 21–23 (snippets/cyd-dp-js.liquid: t=null,p=null). Day titles come from the module names in the CODES list.
- Ebook box: "Get the free ebook"; only the Discord button stays after signup.
- CSS: panel 04 goes one column when there is no wallpaper image.
- Edit scripts: *-wording-edits-20261229.sed. The CSS copy here includes the one-column fix.
