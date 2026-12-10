---
name: event-flyer-to-events-page
description: Turn a photo or screenshot of an event flyer into a clean, structured event listing on a website. It extracts the title, date, time, venue, price and links, then adds Event schema, an add-to-calendar button, a map link and auto-expiry. Use for community events pages, venue calendars, church or club bulletins and local-scene hubs.
---

# Event flyer → events page

People share events as flyers on Instagram, in group chats and on poster walls. This skill turns each flyer into a proper web listing that search engines and calendars understand, and keeps the page tidy as events pass.

## 1. Read the flyer
From the image, extract:
- **title** and **organiser**
- **start and end date and time.** Resolve "this Saturday" against the posting date and the local time zone, and confirm the weekday matches the date.
- **venue name and address** (city, state)
- **price or tickets** (free, a dollar amount, RSVP link)
- **links and handles:** URLs, QR codes (decode them), social handles
- **age limits and accessibility notes**
- **category:** music, market, workshop, faith, sports, family…

Rules:
- Mark any field you can't read clearly as `null` with a note. Never guess a date, time or price.
- If the weekday and date disagree, flag it for the organiser instead of picking one.
- Look up the venue address only from the venue's own site or a map listing, and note the source.

## 2. Moderate
Hold for review anything that is:
- a duplicate (same title, date and venue)
- missing a date or venue
- an adult event on a family-oriented hub
- a fundraiser without a named organiser
- spam or a scam (crypto, "guaranteed income")

Store only what's on the public flyer. Don't add personal phone numbers or emails unless they're printed for public contact.

## 3. Store it
Append to `events.json`:
```json
{"id": "2026-12-19-winter-market-greenway", "title": "...", "start": "2026-12-19T10:00:00-05:00", "end": "...",
 "venue": {"name": "...", "address": "..."}, "price": "Free", "tickets": "https://...", "category": "market",
 "image": "flyers/2026-12-19-winter-market.jpg", "source": "Instagram @handle, shared 2026-12-10", "status": "published"}
```
- Save the flyer image, resized to 1200 px wide and as a WebP, with a dated file name.
- Write alt text that summarises the flyer's text.

## 4. Render the listing
For each event:
- a card with the flyer thumbnail, the title, the date and time in plain words, the venue, the price and a tickets button
- **Add to calendar:** a generated `.ics` file, plus a Google Calendar link (`https://calendar.google.com/calendar/render?action=TEMPLATE&text=...&dates=...&location=...`)
- **Map link:** `https://maps.google.com/?q=<encoded address>`
- **`Event` JSON-LD** schema: name, startDate, endDate, eventStatus, eventAttendanceMode, location (Place and PostalAddress), image, offers (price, currency, url) and organizer. This is what gets events into Google's event results.

Group the page as this week, next week and later, with filters by category.

## 5. Keep it fresh
- A daily job moves past events (end time passed) to an archive, or hides them.
- Postponed or cancelled events: set `eventStatus` to `EventPostponed` or `EventCancelled`, and show a badge.
- Weekly: post a "This week" carousel of upcoming events to social, tagging the organisers.

## Intake options
Use an upload form on the site, a dedicated email inbox, or DMs. Whichever route, the same extraction and moderation applies before anything goes live.
