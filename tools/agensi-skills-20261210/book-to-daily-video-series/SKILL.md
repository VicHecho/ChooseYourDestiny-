---
name: book-to-daily-video-series
description: Turn a book or course into a day-by-day short-video series. A fixed daily format (e.g. Briefing, Vault, Expansion, Glitch), consistent hooks, voice scripts, captions, covers and a verify step keep every day on brand and on schedule. Use when adapting a book, course or long document into daily Shorts, Reels or TikToks.
---

# Book → daily video series

This turns a long text the creator owns (a book, course, workbook or guide) into a calendar of daily short videos. Each day has the same set of slots, so viewers learn the rhythm and the creator can batch-produce.

The creator must own the text or have rights to adapt it. Never adapt someone else's book.

## 1. Map the book to days
- Read the whole text first. List its chapters, key ideas, exercises and memorable lines.
- Choose the series length (30 days fits a month), and map Day N to the Nth calendar day if the series is month-based. Viewers can join on any day.
- Write a `days.json` with one entry per day: theme, source pages, key idea, an exercise, and one quotable line (under 15 words) from the creator's own text.
- Balance it: no two heavy days in a row, an exercise at least every other day, and the strongest material on Day 1 and in the last week.

## 2. Fix the daily format
Pick 2–4 slots, each with a fixed job and a fixed visual identity. An example 4-slot day:

| Slot | Job | Length | Look |
|---|---|---|---|
| Briefing | the day's idea, from the book | 45–60 s | clean title cards |
| Vault | a page or excerpt shown on screen, plus context | 30–45 s | the book page itself |
| Expansion | the exercise or practice | 45–75 s | step cards, a timer |
| Glitch | a surprising angle or myth-buster | 20–30 s | a distorted, high-energy style |

Hooks are the same structure every day, e.g. "Day 9. [Bold claim]." Consistency is the brand.

## 3. Write each day
For each slot:
- **Voice script:** at most 140 words, short sentences, and a full breath between paragraphs so scene cuts can snap to the pauses. Plain present-tense language. Quote the book only in short lines.
- **On-screen text:** at most 8 words per card.
- **Caption:** under 500 characters: hook, one line of value, the call to action ("Day 9 of 30, start anytime"), and 3–6 hashtags.
- **Cover:** the same template every day, with the day number large and the slot name and a date-stamped file name (`day09-briefing-cover-20261209.jpg`).

## 4. Build the visuals
- One HTML scene file per slot, exposing `window.setT(t)` so a renderer can seek frame-exactly.
- Render with Playwright screenshots (JPEG, quality 92) to one MP4 per scene. Join the scenes with `ffmpeg -f concat -c copy`, then add the voice and music with `-c:v copy`.
- Snap scene cuts to the voice pauses: `ffmpeg -af silencedetect=noise=-35dB:d=0.5`.
- Before rendering in full, screenshot the busiest moment of each scene at full size and look at it.

## 5. Verify every day before it ships
A day isn't "ready" until all of these pass. Run them as a script and write a `READY` file only on a pass:
- [ ] Every slot has a script (≤140 words), a caption (≤500 characters), a cover and its scene files
- [ ] The day number and date are correct everywhere: cards, captions, covers and file names
- [ ] No content repeated from the previous day (compare against the previous day's folder)
- [ ] The hook follows the series pattern
- [ ] Links and the call to action are current

## 6. Never miss a day
- Build days at least 2 ahead.
- Run a daily guard check twice a day: is tomorrow's content built, rendered and scheduled? If not, flag it loudly.
- If a day is missed, don't double-post the next day. Skip it and keep the calendar honest (Day N = the Nth).

## Deliverables per day
A folder `daily/<date>/` with scene files, scripts, `posts.md` (captions, titles, voice scripts), covers and `READY`.
