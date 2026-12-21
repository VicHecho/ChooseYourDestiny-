# HANDOFF · Find a market and a service where demand beats supply · 20261221

Paste this file (or its GitHub link) into a new Claude chat and say: "Pick up from this handoff."
Vic = the owner of Choose Your Destiny (chooseyourdestiny.us). Time zone America/New_York.

## The prompt

> "I want you to find a geographical market and a service that has more demand than supply."

**What a good answer looks like (suggested):** a shortlist of 3–5 market + service pairs, each backed by
sourced demand and supply evidence, scored against what we can actually deliver. Then one top pick with a
30-day test plan: first offer, price range, how to reach the first customers, costs, and what result would
prove it. Deliver it as a doc Vic can keep, with the scoring table as a sheet, and every number linked to its
source. Mark estimates as estimates.

---

## 1. Business snapshot

- **Brand:** Choose Your Destiny (chooseyourdestiny.us, a Shopify store). Vic runs it solo alongside a day
  job, so anything we pick has to run mostly on Claude and Choosebot, with Vic handling relationships,
  sign-ins and payments.
- **Home base:** Greenville, NC. Also works Raleigh, NC. One client is in the Atlanta area.
- **Where money has come from so far (Dec 2026):** only goods and services sold at live events, and
  bookings taken over the phone. The online store, social channels and skill listings haven't brought in
  money yet.
- **What the store lists now (61 active products):**
  - mostly Printful apparel
  - three psychic games: Telephone Telepathy, Zener Cards, Vault Recall
  - stones (Shiva's Eye, Sardonyx)
  - spiritual advice sessions (2027 sessions)
  - The Metaphysical Dayplanner: Hack The Matrix, as a book and a monthly membership (the course is $33 a month)
  - free phone wallpapers
- **Client services so far (webmaster and marketing):**
  - TK H2O, a wellness spa: done free for a friend, for referrals.
  - The Treat Gallery by Kami, a dessert business: site live at ttgbykami.com, built and launched in about a day.
  - Paris Shalunetra: verbal yes for a redesign, not signed as of Dec 4.
- **Other income tries:**
  - 25 Claude skills listed on Agensi; the first one has been used.
  - Seven Roblox games, monetised with game passes and skins.
  - Daily social shows; the YouTube subliminals get about 100–200 views each.
  - A walking-billboard screen backpack: still an idea, the device isn't bought.
- **Outreach already started (Dec 2026):** the Gojiberry connector, finding B2B leads in Greenville and
  Raleigh for three offers: webmaster and marketing services for small local businesses, walking-billboard
  ads, and Agensi skills.

## 2. What we can deliver (proven, with examples)

| Capability | Proof | Notes |
|---|---|---|
| Small-business websites with $0/month hosting (Cloudflare + GitHub), local SEO, order flows without checkout | ttgbykami.com live Nov 26 | The `client-launch-kit` skill: audit, price sheet, design system, 4 promo videos, offline preview, go-live |
| Promo videos and social content at volume | Four daily series (Hack The Matrix, The Zodiac, Earthy Provisions, THE SKY) plus 59-second promo kits | Videos rendered from code; scheduled with Metricool to Instagram, Facebook, Threads, TikTok, YouTube and Pinterest |
| Long-form YouTube video | Juniper and Holly full-series documentaries | 16:9 with chapters |
| Images, 3D models and characters | fal.ai images; rigged 3D characters for about $0.34 each | Choosebot runs fal on the VPS; ask Vic before spending credits |
| Roblox game development and publishing | Seven games live | Mac mini runs Roblox Studio |
| Shopify store and theme work | chooseyourdestiny.us | Products, pages, blog, Files |
| Automation | 14 scheduled tasks; Choosebot (Vic's Hermes agent) on a Hostinger VPS | Posting, moderation, reports, reminders |
| Custom Claude skills | 25 skills on Agensi | Skills can be sold or used for clients |
| Research and reports | Web research, docs, sheets, dashboards | |
| Spiritual services | Readings (face, palm, eye) on the site, advice sessions, the Hack The Matrix course | Readings must be honest, with sources |
| Merch | Printful apparel, embroidery files (the embroidery separator skill) | |

The full list of tools, connectors and GitHub projects is in `toolkit/README-claude-toolkit-20261221.md`.

## 3. Constraints for any pick

- **No new subscriptions**, low startup cost, and a fast first dollar. Pay-per-use is fine with Vic's OK;
  ask before spending credits (fal, Gojiberry enrichment).
- **Time:** the work should be mostly doable by Claude and Choosebot. Vic's own hours are limited.
- **Local first:** Greenville and Raleigh, NC. The Atlanta area is reachable through one client. A remote or
  online service is fine if the evidence is better.
- **Honest selling:** no invented testimonials, results or numbers. Use placeholders until real ones exist.
- **Approval:** nothing goes to a prospect (messages, emails, connection requests) until Vic approves the
  exact text and the exact list of people.
- **Regulated fields** (health, legal, finance, licensed trades): flag the licences, insurance and permits
  needed in NC before recommending, and don't make medical claims. Claude isn't a lawyer or financial adviser.
- **No platform workarounds** that break terms of service (e.g. bots that post through saved logins).

## 4. How to measure "more demand than supply" (suggested method)

Score each market + service pair on demand, supply, fit and cost, and show the evidence.

- **Demand signals:**
  - search interest by area (Google Trends, "near me" searches)
  - job posts and gig requests (Indeed, Upwork, Craigslist gigs, Thumbtack requests)
  - local asks in community groups and Reddit
  - booking backlogs and wait times
  - rising prices
  - official shortage data: BLS occupational outlook and NC labour-market data
- **Supply signals:**
  - providers per 10,000 people: Google Maps listings, Census County Business Patterns, NC licensing-board counts
  - how many have weak or missing websites
  - review counts and ratings, response times
  - how saturated Fiverr and Thumbtack are
- **Fit:** how much of the work our capabilities in section 2 can do, time to first sale, startup cost,
  legal barriers, and whether it can grow into an automated or productised offer.
- **Ideas worth testing** (hypotheses, not findings):
  - Local small businesses with no or broken websites in Greenville and Raleigh. Our proven offer;
    check how many such businesses exist and what competitors charge.
  - Short-form video and social posting for local businesses. We already run this at volume for ourselves.
  - Event services in Greenville. Vic sees no central place to find local events. Our only paid channel so
    far is live events.
  - Online spiritual and astrology services, measured against national demand.

## 5. Tools the new chat can use

- **Web search and web fetch.** The cloud workspace's own shell can't reach most websites, so do lookups
  through those tools, not curl.
- **Gojiberry connector:** B2B lead lists for Greenville and Raleigh. Credits cost money; ask first.
- **Metricool:** our own audience and post analytics (brand blogId 7826182).
- **Shopify:** store sessions, orders and products (ShopifyQL for figures over a period).
- **Claude in Chrome on the Mac mini:** for sites that need a browser.
- **Docs and Sheets artifacts** for the deliverable.

## 6. Ground rules (carry these over)

- **Repo:** GitHub VicHecho/ChooseYourDestiny- (**public**). Clone to `/home/claude/chooseyourdestiny-`
  and read `CLAUDE.md` first. Before pushing: `git pull --rebase`, add explicit paths only, and check
  `git diff --cached --stat`.
- Every file name gets a numeric date, e.g. `market-shortlist-20261221.md`. Back up anything worth keeping
  to GitHub. No personal information or keys in the repo.
- If the chat adopts or tests a new tool, connector or GitHub project, update the toolkit README and its
  Shopify Files copy (rule in `CLAUDE.md`).
- **Working style:** Vic works in the browser, prefers plain language and short answers, and wants steps
  spelled out one at a time. He's more comfortable in a terminal than in web dashboards.

## 7. Suggested first session

1. Confirm the scope with Vic in one question: local only (Greenville and Raleigh), or open to online and
   national markets too.
2. Build a long list of 10–15 candidate pairs from section 4. Gather demand and supply evidence for each
   with web search.
3. Score them in a sheet, cut to 3–5, and write the doc with sources.
4. Recommend one pick with a 30-day test plan. Stop there for Vic's OK before any outreach, sign-ups or
   spending.
