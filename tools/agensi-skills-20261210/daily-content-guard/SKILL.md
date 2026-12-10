---
name: daily-content-guard
description: Set up a twice-daily scheduled check that compares what a content calendar says should post against what is actually built, rendered and scheduled, then fixes or flags every gap before it goes live. Use for anyone running daily shows, series or posting calendars who can't afford a missed day.
---

# Daily content guard

A missed day costs streaks, algorithm momentum and viewer trust. Usually it happens because one link in the chain (script → render → schedule) silently failed. This skill sets up a scheduled agent run that checks the whole chain twice a day.

## 1. Write the calendar as data
Create `calendar.json`: one entry per recurring series, plus one-off dates.
```json
{"timezone": "America/New_York",
 "series": [
   {"name": "Daily Sky", "days": "daily", "slot": "09:30", "networks": ["instagram","tiktok","youtube"],
    "built": "the-sky/{date}/READY", "rendered": "the-sky/{date}/short.mp4"},
   {"name": "Episode drop", "days": "mon-fri", "slot": "12:30", "networks": ["instagram","facebook","tiktok","youtube"],
    "built": "drops/{date}/READY", "rendered": "renders/{date}/final.mp4"}
 ],
 "never_skip": ["Daily Sky", "Episode drop"]}
```

## 2. The check (each run)
For **today and tomorrow**, for every series due:
1. **Built?** The `built` marker exists, meaning scripts, captions and the cover are done and verified.
2. **Rendered?** The final file exists, has a sane length (`ffprobe`), and isn't a truncated partial.
3. **Scheduled?** The scheduler (Metricool, Buffer, etc.) has a post in the slot on every listed network, with a cover attached.
4. **Clashes?** No two posts in the same network within 30 minutes unless intended; nothing duplicated.

## 3. Act on gaps
- **Built and rendered but not scheduled:** schedule it now, following the platform rules (cover, TikTok title, no links in Facebook captions, links in the first comment).
- **Built but not rendered:** trigger or request the render, with a deadline ("render by 11 AM for the 12:30 slot").
- **Not built:** alert the owner right away by push or email, saying what's missing and the deadline. Don't invent content to fill the slot.
- **Never skip a `never_skip` series** because of a "nothing new" heuristic. Recurring content is the point.
- **A day that truly can't be made:** say so. Don't double-post tomorrow, and keep numbering honest.

## 4. Schedule it
Create a recurring scheduled task (cron or your agent platform's scheduler) twice a day: once mid-morning, before the first slot, and once late afternoon, before tomorrow is due. Spread the minutes off the hour (e.g. 9:47 and 16:47) to avoid scheduler rush-hour delays.

## 5. Report format
One short message per run:
```
Guard 9:47 AM · Dec 10
✅ Daily Sky: scheduled 9:30, 3/3 networks
⚠️ Episode 5: rendered, scheduling now (12:30)
❌ Dec 11 Episode 6: not rendered, needed by 11 AM tomorrow
```
Only alert loudly on ❌. Keep a log file so patterns show (e.g. renders always late on Mondays).
