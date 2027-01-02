# Handoff · Compose and sell music licenses (TikTok, Meta, stock libraries, TV/film) · Jan 2, 2027

For a new Claude chat. Vic (Jan 2, 2027): "create a plan and a handoff file to compose and sell tunes for major
platforms. We want to churn and burn. The goal is to make sales. They can be licensed to TikTok meta or even tv
shows and movies. Go."

Read the repo's CLAUDE.md first (VicHecho/ChooseYourDestiny-, clone to /home/claude/chooseyourdestiny-). Everything
below was checked on Jan 2, 2027; platform rules change, so re-check a platform's own page before submitting to it.
Not legal advice: for anything contract-heavy, Vic decides.

---

## 1. The two gates (read before making anything)

Every sale channel below asks two questions. Answer them per track, in writing, before it goes anywhere.

**Gate 1: Do we own every sound in it, exclusively?**
- TikTok, Meta (Facebook/Instagram) and YouTube Content ID only take music the uploader owns outright or holds an
  *exclusive* license to. Non-exclusive samples (Splice, royalty-free packs, CC0/public domain) are refused or
  removed. DistroKid still distributes tracks with royalty-free samples to Spotify/Apple, but not to Content ID.
- Vic's Tera Mangala packs are **non-exclusive** ("You can use these tracks as Production Music on all your personal
  and commercial projects"), and Tera Mangala also licenses the same material through TunePocket. So any tune built
  from them can **never** go to TikTok, Meta or Content ID, and may or may not be resold as stock music; the pack
  page doesn't say. Their full license document is sent by email on request (draft email in section 9).
- The Strange World cues 03–05 use CC0 drum recordings: same problem. Cues 01 and 02 and the Capricorn theme are pure
  code synthesis (no outside recordings): they pass gate 1.

**Gate 2: Is it human-authored enough to own and to sell where AI is banned?**
- Our tunes are composed by Claude writing code. Pond5, Shutterstock and Music Vine refuse AI-generated music;
  PremiumBeat and Shutterstock want 100% ownership of composition and master. US copyright needs human authorship.
- Spotify flags mass uploads, duplicates and "artificially short" tracks as spam (75M+ tracks removed) and now takes
  AI disclosures in credits. Churn-and-burn on streaming services gets the catalog buried or removed.
- So: answer honestly wherever a platform asks about AI. Build real human authorship into Lane A (section 2) and
  keep a creation log per track (what Vic chose, played, sang, changed). Don't submit AI-composed tracks to
  libraries that ban AI.

## 2. Two lanes

| | **Lane A · Owned originals** | **Lane B · Tera Mangala builds** |
|---|---|---|
| Made from | Code synthesis only (tools/strange-world-music style, tools/zodiac-gen/cap_theme) **plus** Vic's own recorded parts (hums, vocals, keys, percussion, phone recordings) | Vic's two Tera Mangala packs via `tools/tm-compose/tm_compose_20270102.py` |
| Rights | Vic owns 100% (with an AI-assistance disclosure where asked) | Non-exclusive; resale terms unknown until Tera Mangala answers |
| Can go to | Own store, Bandcamp, DistroKid-type distribution incl. TikTok, Meta, Content ID, open stock/sync marketplaces that accept AI-assisted work | Vic's own videos and channels now. Own store / Bandcamp / streaming only after Tera Mangala's written OK. **Never** TikTok, Meta or Content ID |
| Pace | 5–10 tracks a week | as needed for CYD content |

## 3. Sales channels (status Jan 2, 2027)

| Channel | Lane | What it takes | How money comes | Notes |
|---|---|---|---|---|
| **chooseyourdestiny.us (Shopify) licenses and packs** | A (B after OK) | A "Music Licensing" collection: single-track licenses and packs as digital products (Shopify connector has create-digital-product) | Direct sale (minus card fees) | Fastest money; Vic's audience already wants solfeggio/meditation sound. Write our own license text (section 6) |
| **Bandcamp** (artist page) | A (B after OK) | Album pages, "commercial use license included" like Tera Mangala does | Direct sale (Bandcamp takes a cut) | Tera Mangala proves this model works in this exact niche ($11–$51 packs) |
| **DistroKid / TuneCore / CD Baby** → Spotify, Apple, **TikTok Sound Library, Meta**, YouTube Content ID | A only | Exclusive rights; enable TikTok/Meta/Content ID only for Lane A | Streams plus per-use UGC money (small). TikTok business accounts can only use the Commercial Music Library | Release as EPs on a steady schedule, tracks 2+ minutes, no near-duplicates (Spotify spam filter) |
| **TikTok SoundOn** | A only | Direct upload to TikTok | Per-use | Alternative to a distributor for TikTok only |
| **Pond5** | A, only if human-authored | Open marketplace, 50% royalty; bans AI-generated music | Per license | Alt cuts (60/30/15 s, loops) earn more |
| **AudioJungle (Envato)** | A | Review; rejects tracks "based entirely on royalty-free sample loops" | Per license | Check its AI rule on the day of submission |
| **Shutterstock / PremiumBeat** | A | Tiny curated contributor program, 100% ownership | Per license | Apply once a 30-track Lane A catalog exists |
| **Music Gateway, Audiosocket, Marmoset, Music Vine, Musicbed** (sync for TV/film/ads) | A | Curated; Musicbed accepts under 1% | Sync fee split (often 30–50% commission) | Artlist, Epidemic Sound and Soundstripe are **closed** to submissions; Songtradr's Marketplace for Artists **closed Sep 30, 2026** |
| **B2B direct licensing** (meditation apps, yoga/reiki studios, spas, hypnotherapists, guided-meditation YouTubers) | A (B after OK) | Outreach with the Gojiberry connector, a one-page offer and a sampler link | Flat fee per license or custom tracks | Fits Vic's existing lead-gen setup (areas: gojiberry-outreach) |

One Content ID owner per track: don't register the same track through a distributor's Content ID *and* sell it as
royalty-free stock, or our own buyers' videos get claimed.

## 4. The production line ("churn", inside the rules)

Per track, always deliver:
- Full version (2:00–3:30), 60 s, 30 s and 15 s cuts, a seamless loop, and for Lane A stems (pad, melody, pulse,
  texture): stock buyers pay more for alt cuts.
- 44.1 kHz/16-bit stereo WAV masters plus a 320 kbps MP3 preview; -14 to -16 LUFS for streaming, -1 dBTP peak.
- A metadata row in `music-catalog/catalog-<yyyymmdd>.csv`: id, title, lane, frequency/key, BPM, mood, genre tags,
  instruments, length of each cut, where it's listed, license status, AI-assistance note, creation-log link.
- A creation log `music-catalog/logs/<track-id>-<yyyymmdd>.md`: what Vic picked, recorded and changed, tool versions,
  and for Lane B which Tera Mangala files were used.
- File names carry a numeric date (Vic's rule). Masters go to the renders branch plus one more backup (Vic's
  redundancy rule). Never commit Tera Mangala source files to the public repo.

Weekly rhythm (about 2–3 hours of Vic's time):
1. Mon: Claude drafts 8–12 sketches (one-minute demos like the Jan 2 four) across 3 moods.
2. Tue: Vic picks 5, records one human part for each Lane A pick (hum a motif, sing an "ooh", tap a rhythm, play a
   line on any keyboard app) and gives notes.
3. Wed–Thu: Claude builds finals, cuts, stems, metadata, logs; loudness and clipping checks; Vic listens to the finals.
4. Fri: upload to the week's channels (Vic presses the final submit button, or says yes per upload).

## 5. 30-day plan (Jan 4 – Feb 3, 2027)

- **Week 1:** Vic sends the Tera Mangala email (section 9). Set up a Bandcamp artist page and a DistroKid (or
  similar) account. Vic makes the accounts and enters his own payment/tax details; Claude never does. Pick an artist
  or label name for the catalog (question below). Build `tools/music-factory/` from tm_compose plus the synth cue
  tools: one recipe file per track, one command renders all cuts. First 10 Lane A tracks: a "Solfeggio Synth"
  series, one per frequency (174–963 Hz), pure synthesis plus Vic's hum.
- **Week 2:** Shopify "Music Licensing" collection live with the first 10 tracks (single $9.99, 5-pack $24.99,
  10-pack $39.99; compare Tera Mangala's $22 for 10 hours) plus a one-page license. First EP of 5 to the distributor
  with TikTok/Meta/Content ID on. Bandcamp album of the 10.
- **Week 3:** 10 more Lane A tracks (cinematic/tension set for sync: drones, risers, pulses, like the Strange World
  cues). Pond5 and AudioJungle accounts; submit the 10 most human-authored tracks where the AI rules allow.
  Gojiberry: 50 B2B leads (meditation apps, yoga studios, spas) and a first outreach draft for Vic's yes.
- **Week 4:** 10 more. Apply to Music Gateway and Audiosocket with the best 20. Second EP. Review: what sold, where,
  what got rejected and why; cut the dead channels.

Targets by day 30: 40 Lane A tracks, 160+ deliverable files, 4 storefronts live, 1 EP on DSPs/TikTok/Meta, first
direct sale. Use the CYD shows as free promotion: every show already carries our music, so add "Music from this
video:
chooseyourdestiny.us/collections/music" to descriptions, with Vic's yes.

## 6. License text for our own store (draft, Vic to approve)

"Non-exclusive, perpetual, worldwide license to use this track in your videos, podcasts, apps, games, guided
meditations, classes, ads and other productions. Not allowed: reselling or redistributing the track on its own or
in a music library or sample pack; registering it with Content ID or any fingerprinting service; claiming
authorship. Extended/broadcast (TV, film, national ads): contact us." Plus the AI-assistance note when it applies.

## 7. Guardrails (Vic's standing rules plus this project)

- No posting, uploading, submitting or outreach without Vic's yes. Never type passwords, payment or tax details;
  Vic creates accounts and fills those in himself.
- Be truthful about AI use on every form that asks. Don't claim "100% human-made".
- No sound-alikes of real songs or artists; no samples of anything we don't own (no TikTok clips, no game rips,
  no FrostWire torrents: the "Royalty Free Background Music Pack" there has no license trail).
- Lane B never goes to TikTok, Meta or Content ID. Tera Mangala files never go in the public repo.
- Numeric dates in file names; backups to GitHub/renders; update toolkit/README-claude-toolkit-20261221.md (and its
  Shopify copy) when a new service is adopted.

## 8. What already exists

- `tools/tm-compose/tm_compose_20270102.py` + README: composes a one-minute tune in one solfeggio frequency from
  the Tera Mangala packs (pad, drone, pentatonic melody from single bell/mallet hits, counter-line, heartbeat pulse,
  choir/Om texture, reverb, echo). Four demos sent to Vic Jan 2 (852 Inner Knowing, 528 Prism, 639 Signal,
  963 Crown), waiting on his pick.
- `tools/strange-world-music/`: pure-synthesis cue generators (cue 01, 02) plus CC0-sample cues (03–05).
- `tools/zodiac-gen/cap_theme_*.py`: pure-synthesis show themes.
- Tera Mangala packs on the Mac mini: `~/Downloads/TERA MANGALA MEDITATION MUSIC - ($22) Solfeggio Frequencies Vol. 4 ...`
  (ten 1-hour tracks, 69.3–963 Hz) and `~/Downloads/DITATION MUSIC - ($11) 365 Solfeggio Frequencies Samples ...`
  (365 four-minute samples, ~36 per frequency). Reach them with the device bridge (Downloads is a connected folder);
  stage only the files a track needs.
- Connectors in use: Shopify (store, files, digital products), Metricool (social), Gojiberry (B2B leads).
- Music pool rules: music-pool/README-approved-music-20261220.md. New tracks join the pool only when Vic says so.

## 9. Draft email to Tera Mangala (Vic sends it from his own email)

Subject: License question for Solfeggio Frequencies Vol. 4 and 365 Solfeggio Samples

"Hi, I bought your ($22) Solfeggio Frequencies Vol. 4 and ($11) 365 Solfeggio Frequencies Samples packs on Bandcamp.
Could you send me the full license agreement? I'd like to know three things: (1) can I sell or license new tracks I
compose that include your samples, on my own store, Bandcamp and stock music sites like Pond5 or AudioJungle;
(2) can those tracks be released on Spotify and Apple Music; (3) I understand they can't be registered with YouTube
Content ID, TikTok or Meta because the samples are non-exclusive. Is that right? Thank you. Patrick (Vic) Jones,
Choose Your Destiny."

## 10. Open questions for Vic

1. Artist/label name for the catalog (e.g. "Choose Your Destiny Sound", "CYD Frequencies", or something new)?
2. OK to add a "Music Licensing" collection to chooseyourdestiny.us, and the prices in section 5?
3. Which distributor: DistroKid, TuneCore, CD Baby or another? (Vic pays and signs up.)
4. What can Vic record for the human part each week: voice/hum, a keyboard or app, percussion, field sounds?
5. Which of the Jan 2 demos go forward (they're Lane B, so CYD-only until Tera Mangala answers)?

## 11. First tasks for the new chat

1. Read CLAUDE.md, this file, tools/tm-compose/README-tm-compose-20270102.md and the music-pool README.
2. Ask Vic the section 10 questions (one AskUserQuestion card).
3. Build tools/music-factory/ (recipe → full + 60/30/15 s cuts + loop + stems + WAV/MP3 + catalog row + log).
4. Make the first 10 Lane A sketches (pure synthesis, one per solfeggio frequency) and send them for picks.
5. Draft the Shopify collection and license page as **unpublished** products; publish only on Vic's yes.

## Sources checked Jan 2, 2027

- Tera Mangala license wording: https://teramangalameditationmusic.bandcamp.com/music ; TunePocket listings by Tera Mangala: https://www.tunepocket.com/royalty-free-music/solfeggio-frequency-963-hz-bolster-spirit/
- DistroKid on royalty-free samples and Content ID: https://support.distrokid.com/hc/en-us/articles/360013648733
- Exclusive rights for TikTok/Meta/Content ID: https://support.landr.com/hc/en-us/articles/4821752136599 , https://www.unchainedmusic.io/faq-g/what-are-the-qualifications-for-ugc-platforms-such-as-tiktok-meta-and-snap/ , https://support.dittomusic.com/en/articles/7041257-is-my-music-eligible-for-youtube-content-id
- AudioJungle loops rule: https://help.author.envato.com/hc/en-us/articles/360000555426
- Shutterstock music contributors: https://submit.shutterstock.com/help/en/articles/10594590
- Pond5 on AI: https://www.pond5.com/help/en/articles/10086182-does-pond5-allow-ai-generated-content-for-licensing
- Library AI rules and Content ID ownership: https://www.soundverse.ai/blog/article/distribute-royalty-free-tracks-music-libraries
- Closed sync libraries, Songtradr closure: https://orphiq.com/resources/best-sync-licensing-platforms
- Spotify spam/AI policy: https://www.musicbusinessworldwide.com/spotify-has-deleted-75m-spammy-tracks-as-it-unveils-new-ai-music-policies/
- TikTok Sound Library vs Commercial Music Library: https://dynamoi.com/learn/tiktok-music-promotion/tiktok-music-licensing
