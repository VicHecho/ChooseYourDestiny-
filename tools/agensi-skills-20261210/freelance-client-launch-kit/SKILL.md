---
name: freelance-client-launch-kit
description: Win and onboard a small-business web or marketing client. Produces a site audit, a price sheet, a design system, social and SEO boards, four short promos, an offline website preview, and then a free go-live. Use when a freelancer starts work for a new client.
---

# Freelance client launch kit

This is a repeatable kit for freelance webmasters and marketers pitching a small business: a spa, a bakery, a salon, a contractor. It takes the business's public pages and turns them into a full pitch package. Once the owner says yes, it takes the site live with no monthly fee.

## Pick the track first
- **Regulated** (health, wellness, legal, finance): this track adds a booking system, claim-safe wording, safety notes, and intake forms kept out of the website.
- **Everyday business** (food, retail, services): orders usually arrive by DM or a payment app. Swap the booking pieces for an order flow (see step 6). Use the business's own care notes, such as "Tell us about allergies" or "Order 48 h ahead".

## 0. Gather details
Ask the freelancer only for what isn't on public pages:
- **Business basics:** the business name, its site, and its booking link or how it takes orders and payment.
- **Service area and timing:** the service or pickup area and the lead times.
- **Contact:** contact details and hours.
- **People:** the owner's name and title, and which staff to name publicly.
- **Services:** any services that aren't listed publicly, with prices.
- **Status:** whether it's a regulated field, and whether the client has signed.

If they provide a filled-in handoff file, use that and don't ask.

## Ground rules (every step)
- **Public information only until the client signs.** Don't scan, log in to or test their systems. Access later comes from the owner adding the freelancer as their own user, never from sharing a password.
- **Nothing goes to the prospect without the freelancer's yes.**
- **Put a numeric date in every file name**, e.g. `audit-20261123.md`. Corrected copies get `-v2`.
- **Verify before claiming.**
  - Every price, time, ingredient, credential and staff role must appear on the client's public pages, or be shown as a `[BRACKETED PLACEHOLDER]`.
  - Re-check the live pages on the day the kit is finished.
  - If the owner supplies their own wording, keep it as given and flag it for them to confirm.
  - Never invent claims.
- **Regulated fields need claim-safe wording.**
  - Don't use "treat", "cure", "heal" or "detox". Use "relax", "recover" or "feel refreshed".
  - Each service gets a "Good to know" safety note marked as a draft for their professional sign-off.
  - Add a plain disclaimer that the business does not diagnose or treat conditions.
- **Intake and health forms stay in the client's compliant tool**, never in plain website forms.
- **Label previews "Concept preview, not live".** Previews have no live booking, payment or intake forms, and never sit on the client's domain.
- **Promos use stylized placeholders, not real people.**
- **Review sites:** don't quote one without checking its rules. Use `[RATING]` and a quote placeholder.

## Steps
1. **Audit.**
   - Read the site page by page, then the booking page, the Google Business Profile and the listings.
   - Log what's wrong: wrong titles, spam or hacked posts, wrong maps or addresses, duplicate booking links, health info in plain forms, risky claims and typos.
   - Deliver a document: "[Client] Website Audit & Scope [date]".
2. **Price sheet.**
   - One row per service, with these columns:
     - name and category
     - visit type and minutes
     - price
     - whether it's on the website, and whether it's bookable
     - mismatch notes
   - List owner-only services without a price.
   - Deliver a spreadsheet: "[Client] Master Service & Price List [date]".
3. **Design system.**
   - Take the campaign line from something the owner already says.
   - Define light and dark colour tokens; display, accent and body fonts; one signature shape; a colour per service family; and icons.
   - Components:
     - Button and Chip
     - ServiceCard and VisitToggle
     - TrustStrip and SafetyNote
     - BookingBar and GiftCard
     - Disclaimer, SectionHead and Cover
   - Voice rules, with an "Instead of → Write" table.
4. **Boards.**
   - **Website:** desktop home, menu with prices, phone home, and a service guide.
   - **Social kit:** an 8-slide carousel at 1080×1350, and a Facebook cover at 1640×720 with safe-area guides.
   - **SEO blueprint:** a search listing preview, the site structure, and a local SEO plan built from a search done that day, with the source named.
5. **Four promos.** 59 s each, 1080×1920, 30 fps, silent.
   - **Timing:**
     - hook at 0:00
     - body beats at 0:05, 0:13, 0:21 and 0:29
     - logo sting at 0:38
     - four offers at 0:41
     - end card at 0:54
   - **Angles:** "meet the business", "we come to you", "what's in it" and "gift cards".
   - **How to build them:**
     - Build one HTML timeline with `window.seek(t)` and film it with Playwright as JPEG frames at quality 92.
     - Encode one MP4 per scene and join the scenes with ffmpeg concat `-c copy`.
     - Check full-size frames at the busiest moments before the full render.
   - **Deliverables:** four MP4s, plus a posts file with captions under 500 characters (disclaimer and local hashtags), voice scripts, and a pre-posting checklist.
6. **Offline preview.**
   - One self-contained HTML file: fonts as base64; CSS, JS and SVG inline; no outside requests; `noindex`.
   - It must work without JavaScript. JavaScript then adds:
     - a price switch (or menu filters)
     - a running total
     - night mode
     - a placeholder booking or order dialog that says where the real order would go
   - Include a short welcome note to the owner, and an "About this preview" section.
   - Test at 1440, 1100, 820, 768, 390 and 360 px, in light and dark. Check for no console errors, no sideways scroll and correct totals.
7. **Final pass.**
   - Re-read the live site, and confirm every fact in every deliverable.
   - Scan for banned claim words.
   - Report what's in the kit, the open placeholders, and that nothing was sent.
8. **To-do lists.**
   - **The freelancer's:** review the boards, pick final versions, decide how the owner sees the preview.
   - **The owner's:** feedback, bracketed details, photos and logo, sign-offs, approval to fix the live site, and adding the freelancer as a user.

## 9. Go live for $0 a month (after the owner says yes)
- **Stack:**
  - A static site (template + settings file + `build.py`) in a private GitHub repo.
  - Hosted on **Cloudflare Workers static assets**: free, HTTPS, and it deploys automatically on every push.
  - The domain bought from Cloudflare Registrar, which sells at cost with no renewal jump.
  - Use a VPS only if the site needs a server, and a commerce platform only for real online checkout.
- **Steps:**
  1. Create an empty private repo.
  2. Push `src/`, `site/` and a `wrangler.jsonc` with `assets.directory` set to `./site`.
  3. Import the repo into Cloudflare, with the deploy command `npx wrangler deploy`.
  4. Buy the domain. The owner or the freelancer enters the registrant details and pays.
  5. Add the apex and www to the `wrangler.jsonc` routes with `custom_domain: true`, and push.
- **Ordering without checkout:** an order builder writes an order message and sends it by text, Instagram DM or a payment link. Include an allergy or notes field.
- **Local SEO:**
  - city and metro in the title and description
  - LocalBusiness and FAQ structured data
  - canonical tag, sitemap.xml, and a robots.txt Sitemap line
- **Client questionnaire:** a `noindex` page at `/questions`, with answers returned by text or DM through the share sheet.
- **Launch:** remove the preview labels, swap placeholders for real links, and drop `noindex` only once the owner approves. Then set up the Google Business Profile and post the promos as each one is approved.
- **Existing hosts:** don't move a client off a host they rely on (for example, WordPress with compliant intake). Fix the site where it is instead.

## Lessons learned
- **Say exactly what the data shows.** "Mobile adds $70 to most services", not an invented average.
- **List only the ingredients or components the client's pages name** for that exact service.
- **Check logo and ring centring on full-size frames.**
- **iPhone file previews may not run interactive HTML.** Share a hosted link instead.
- **Get payment and order details from the owner directly.** They change.
- **A Cloudflare project created in the dashboard is a Worker,** and it serves nothing without `wrangler.jsonc`.
- **Adding a custom domain turns off the workers.dev address.**
- **Confirm the owner's large-order threshold and lead times.**
