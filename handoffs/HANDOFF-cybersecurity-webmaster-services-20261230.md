# HANDOFF · Cybersecurity + webmaster services for local businesses · 20261230

Paste this file (or its GitHub link) into a new Claude chat and say: "Pick up from this handoff."
Vic = the owner of Choose Your Destiny (chooseyourdestiny.us). Time zone America/New_York. Home base: Greenville, NC.

## The goal

> "We're going to be looking at providing cyber security and webmaster services to local businesses."

**What a good first answer looks like (suggested):**
1. Ask Vic the open questions in section 6 first (one short round). They change the offer a lot.
2. Research the local market: who already sells IT/security and web services to small businesses in
   Greenville and Raleigh, what they charge, and which kinds of local businesses have the strongest need
   (rules they must follow, money at risk, few staff).
3. Draft a service menu Vic and Claude can actually deliver (section 5 has starting ideas), with price
   ranges backed by sources, and what each service needs from the client.
4. List what has to be in place before selling security work: written authorization, insurance, legal
   checks, a private place to keep client findings.
5. Build a starter kit: client intake checklist, a scope-and-authorization letter **draft for a lawyer to
   review**, and a sample "public website and email health check" report built only from public
   information.
6. Pick 10 to 20 first prospects and a first outreach message. Nothing is sent without Vic's yes (section 4).

Deliver the plan as a doc and the prospect and pricing tables as a sheet. Link every fact to its source and
mark estimates as estimates.

---

## 1. Business snapshot

- **Brand:** Choose Your Destiny (chooseyourdestiny.us, a Shopify store). Vic runs it solo alongside a day
  job, so the work has to run mostly on Claude and Choosebot (Vic's Hermes agent on a Hostinger VPS).
  Vic handles relationships, sign-ins, payments and personal details.
- **Where money has come from so far (Dec 2026):** goods and services sold at live events, and bookings
  taken over the phone. The client web work hasn't brought in money yet.
- **Markets:** Greenville, NC first, then Raleigh, NC. One existing client is in the Atlanta area.
- **Related projects this ties into:**
  - Employee-less Business: market-demand research, handoff `handoffs/HANDOFF-market-demand-research-20261221.md`.
  - Gojiberry B2B outreach: webmaster services are already offer 1 there (section 4 has its rules).
  - Walking-billboard backpack ads in Greenville and Raleigh, still an idea
    (`handoffs/HANDOFF-walking-billboard-backpack-20261207.md`).

## 2. Webmaster work so far (proof)

| Client | What happened | Status |
|---|---|---|
| The Treat Gallery by Kami (dessert business, Atlanta area) | Site built and launched in about a day: ttgbykami.com, $0/month hosting, order flow without checkout (text, Instagram DM, PayPal), local SEO | Live since Nov 26, 2026; Vic wants it used as a success story |
| TK H2O (wellness spa, tkh2odrip.com) | Full client launch kit: audit, price sheet, design system, boards, 4 promo videos, offline preview | Free for a friend, in return for referrals. The site stays on WordPress at InMotion with HIPAA intake tools. Fix it in place; don't move it. |
| Paris Shalunetra | Client launch kit started for a redesign (`handoffs/paris-shalunetra-client-handoff-20261204.md`) | Verbal yes, nothing signed as of Dec 4 |

**How sites go live (the playbook):**
- Static site (template + settings file + build.py) in a private GitHub repo under Vic's account.
- Cloudflare Workers static assets: free, deploys on every push, HTTPS.
- Domain bought at Cloudflare Registrar, about $11 a year.
- A Hostinger VPS only for sites that need a server; Shopify only for real online checkout.
- Local SEO: city and metro in the title, LocalBusiness and FAQ structured data, sitemap.
- Client questionnaire at `<domain>/questions`.

**The `client-launch-kit` skill** runs the whole process: audit → price sheet → design system → site and
social boards → 4 promos → offline preview → go-live → follow-ups. A version of it is also listed for sale
on Agensi (`tools/agensi-skills-20261210/freelance-client-launch-kit/`).

## 3. Security-related practice we already follow

These came out of the client work, and they're a good base for a security offer:
- Before a client signs: public information only. No scanning, logging in or testing their systems.
- Access comes from the client adding Vic as **his own user**. Never ask for or accept a client's password.
- Health and wellness intake and consent forms stay in the client's HIPAA-compliant tool, never in plain
  website forms. No medical claims on regulated clients' sites.
- HTTPS everywhere through Cloudflare. Client code lives in private repos.
- Vic's own setup:
  - Shopify store
  - Hostinger VPS
  - Cloudflare account linked to GitHub
  - 2020 M1 Mac mini (Chrome there is signed in for dashboard work)
  - Linux PC running Nobara (terminal work)

**Not known yet (ask Vic, don't assume):** any security certifications, training or past IT jobs. Until Vic
confirms, the offer and outreach must not claim any.

## 4. Ground rules (carry these into every step)

- **No scanning or testing without written permission.** Never scan, probe, test, crawl hard or try to log
  in to a business's site, network, email or accounts without a signed authorization from someone allowed to
  give it. It must name the scope, the dates and the contacts. Before that, use public information only:
  - browsing the site normally
  - its SSL certificate as the browser shows it
  - public DNS records (MX, SPF, DMARC)
  - its Google Business Profile and public listings

  No port scanners, vulnerability scanners or password tests until there is permission in writing.
- **Client findings never go in the public repo.** `VicHecho/ChooseYourDestiny-` is public. Put client
  security notes, findings, reports and anything about a weakness in a **private** repo (Vic to create it,
  for example under his GitHub account), or in a doc shared only with Vic.
- **No passwords, keys, tokens or personal information** in chat, files, repos or outreach. Vic enters
  passwords and payment details himself.
- **Outreach rules (from the Gojiberry work):**
  - Nothing goes to a prospect (email, LinkedIn message, connection request, campaign) until Vic approves the
    exact text **and** the exact list.
  - Ask before anything that spends credits (enrichment, finding emails or phones, big lead pulls). Say what it
    is and roughly what it costs, then wait.
  - No claims about past work or results Vic hasn't confirmed. Use [PLACEHOLDERS] for numbers, testimonials
    and results.
  - Voice: friendly, local, no hype, no fear-selling.
- **Costs:** no new subscriptions or upgrades without Vic's yes. Image generation uses Vic's fal.ai (ask before
  spending), not Canva.
- **Working style:**
  - Vic is more at home in a terminal than in web dashboards. Give terminal steps where possible, and spell
    out dashboard clicks one at a time.
  - Every file name carries a numeric date (for example `security-menu-20261230.md`).
  - Keep backups on GitHub, in a private repo for anything about clients.

## 5. Starting ideas for the service menu (drafts to research, not decided)

| Idea | What it is | Notes to check |
|---|---|---|
| Website care plan | Updates, backups, uptime watch, SSL, security headers, monthly report | Fits WordPress sites like TK H2O. The Hostinger connector's `maintain-wordpress`, `audit-hosting` and `troubleshoot-website` skills cover sites on Hostinger web hosting only. |
| Email protection setup | SPF, DKIM and DMARC for the business domain, plus spoofing checks | Public DNS lookups are fine before signing. Changes need the client's DNS access, given as Vic's own user. |
| Account lock-down | Two-factor sign-in on email, banking, social and Google Business Profile; a password manager; removing ex-staff access | Much of this can be a guided session with the owner. |
| Google Business Profile and listings check | Make sure the owner controls the profile, the info is right, and there's no hijack risk | Ties in with the local SEO work |
| Public health check report | A free or low-cost report from public information only: SSL, headers, outdated software visible on the site, email DNS records, exposed info | Good door-opener. Must stay passive (section 4). |
| Backups and recovery | Off-site backups of the site and key files, with a tested restore | |
| Staff basics | Short phishing and scam awareness for small teams | |
| Rule-driven checklists | Help businesses meet the rules for their industry | Research and verify these before using them: the FTC Safeguards Rule for car dealers; HIPAA for health and wellness; PCI DSS for card payments; NC data-breach notice rules. |

## 6. Questions to ask Vic first

1. Any security certifications, training or IT work history we can mention?
2. Scope: website security and care only, or broader small-business IT security (email, accounts, devices,
   Wi-Fi, staff training)?
3. Sell it as one bundle with the webmaster work, or as separate offers?
4. Is there an LLC or other business entity, and do you have (or want) liability or cyber insurance for this
   work?
5. Price goals: monthly care plans, one-time setups, or both? Any target monthly income?
6. How many hours a week, and is on-site work OK (Greenville, Raleigh)?
7. Can TK H2O be the first real pilot for a security check, with the owner's written OK?
8. Should the Gojiberry campaign for offer 1 be updated to include security?

## 7. First prospect list to sort (Google Maps, Dec 30, 2026)

The Greenville-area businesses with the most Google reviews:

| # | Business | Reviews | Rating |
|---|---|---|---|
| 1 | Greenville Toyota | 7,274 | 4.8 |
| 2 | Walmart Supercenter, Greenville Blvd SW | 5,428 | 3.9 |
| 3 | Barbour-Hendrick Honda | 4,063 | 4.8 |
| 4 | Greenville Mall | 4,005 | 4.1 |
| 5 | Texas Roadhouse | 3,840 | 4.4 |
| 6 | ECU Health Medical Center | 3,768 | 4.4 |
| 7 | Sam Jones BBQ (Winterville address) | 3,057 | 4.4 |
| 8 | AMC Fire Tower 12 | 2,777 | 4.4 |
| 9 | LongHorn Steakhouse | 2,504 | 4.4 |
| 10 | Parker's Barbecue | 2,412 | 4.4 |
| 11 | RJ's Famous Chicken, BBQ & Ribs | 2,244 | 4.3 |
| 12 | East Carolina Chrysler Dodge Jeep Ram | 2,140 | 4.7 |
| 13 | Publix at Greenville Square | 1,993 | 4.6 |
| 14 | Sam's Club (Winterville address) | 1,605 | 4.4 |
| 15 | Jaggers | 1,501 | 4.8 |
| 16 | Logan's Roadhouse | 1,437 | 4.1 |
| 17 | Dave's Hot Chicken | 1,431 | 4.8 |
| 18 | Cook Out, S Memorial Dr | 1,386 | 4.1 |
| 19 | Harris Teeter, Evans St | 1,293 | 4.5 |
| 20 | The Seahorse Restaurant | 1,282 | 4.4 |

**How to read this list:**
- The counts come from about 75 of the busiest places across categories. It isn't a full census of the city.
- National chains, the hospital and the mall usually have corporate IT, so they're unlikely buyers.
- Likelier first prospects: locally owned restaurants and shops, car dealerships, wellness and medical
  practices, law and accounting offices, property managers.
- Confirm who owns each business and who makes decisions before any outreach.

## 8. Tools available in these sessions

- **GitHub:** repo `VicHecho/ChooseYourDestiny-` (public). Make a private repo for client security work.
- **Connectors:**
  - Shopify
  - Hostinger: web hosting and VPS skills such as `audit-hosting`, `secure-vps`, `troubleshoot-website`, `maintain-wordpress`
  - Metricool (social posting)
  - Gojiberry (B2B leads)
  - Claude in Chrome and the built-in browser
- **Skills:** `client-launch-kit`, plus document, sheet and slide artifact types for client deliverables.
- **Mac mini and Nobara PC:** for dashboard and terminal work when Vic makes them available.
- **Toolkit README:** `toolkit/README-claude-toolkit-20261221.md` lists every tool and service we use. If this
  project adopts a new one, add it there in the same chat.
