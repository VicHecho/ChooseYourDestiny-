---
name: multi-platform-scheduler-rules
description: Schedule one piece of content to Instagram, Facebook, TikTok, YouTube, Threads and more without the usual rejections. It covers per-platform formats, caption and title limits, covers, first-comment links and a pre-flight check. Use before scheduling any cross-platform post, through Metricool, Buffer, Later or native schedulers.
---

# Multi-platform scheduler rules

One post becomes six platform posts, each with its own rules. Most failed or underperforming posts come from the same dozen traps. This skill is a pre-flight and build procedure that avoids them. It works with any scheduler (Metricool, Buffer, Later, Hootsuite) or with native scheduling.

## 1. Build the master post
For every piece of content, gather:
- **Media:** the video (9×16 for short-form, 16:9 for long-form) or the carousel slides.
- **A cover image, always.** Make it before scheduling. Video posts take it as a thumbnail. For carousels, slide 1 is the cover.
- **A caption under 500 characters,** made of a hook line, 1–3 lines of value, a call to action, then 3–6 hashtags.
- **A title under 90 characters,** for YouTube and TikTok.
- **Links** (site, sources) and the **post time** in the account's time zone.

Name every file with a numeric date, e.g. `ep5-cover-20261210.jpg`.

## 2. Per-platform rules
| Platform | Format | Must-haves | Traps |
|---|---|---|---|
| Instagram Reel | 9×16 MP4, H.264/AAC | cover thumbnail, caption ≤2,200 (keep under 500) | first 125 characters show before "more"; links in captions aren't clickable |
| Instagram carousel | 2–20 images, 4:5 (1080×1350) | slide 1 = cover | mixed aspect ratios get cropped to the first slide's ratio |
| Facebook Reel / post | same as IG | thumbnail | **no links in the caption** (they suppress reach): put links in the first comment |
| TikTok video | 9×16 | **a title is required** by most schedulers; thumbnail | captions over ~2,200 are rejected |
| TikTok photo mode | 9×16 **JPEG** slides | title, ≤35 images | **PNG is rejected**: convert with `convert in.png -quality 92 out.jpg` or Pillow |
| YouTube Short | 9×16, ≤3 min | title ≤100, description, thumbnail | a video over 3 min or in 16:9 becomes a regular video |
| YouTube video | 16:9 | title, description with chapters, custom thumbnail, category | chapters need 0:00 first, ≥3 entries, ≥10 s each |
| Threads | text + up to 10 media | ≤500 characters | no custom video thumbnails: don't send one |
| Pinterest | 2:3 pin (1000×1500) or video | title, description, destination link | the link goes in the pin's link field, not the text |
| LinkedIn | 1:1, 4:5 or 16:9 | caption | links in the post lower reach: use the first comment |
| X / Bluesky | ≤280 / 300 characters | | links count toward the limit |

## 3. Scheduling procedure
1. **Check what's already queued** for that day, so nothing doubles up or collides with a show slot.
2. **Pick the slot** from the account's own best-time data if the scheduler offers it. Otherwise use a steady daily time.
3. **Create one scheduled post per network** (or one multi-network post if the tool supports per-network fields), with these fields:
   - cover or thumbnail (`videoThumbnailUrl` in Metricool)
   - TikTok title
   - YouTube title, description and privacy
   - Facebook link moved to the first comment
4. **Media must be reachable at a public URL** at scheduling time. Pin the URL to an exact file version, such as a commit-pinned raw link or a CDN file. A file that changes or disappears after scheduling fails at publish time.
5. **Read the queue back** after scheduling, and confirm each network shows the right time, cover and text.

## 4. Pre-flight checklist
- [ ] Caption under 500 characters, hook in the first line
- [ ] No links in Facebook, Instagram or LinkedIn captions; links in the first comment
- [ ] TikTok has a title; TikTok photo slides are JPEG
- [ ] Every video has a cover (except Threads)
- [ ] Time zone correct, and no clash with other posts that day
- [ ] Hashtags: 3–6, relevant, none banned
- [ ] Medical, financial and legal content framed as information, with no promises
- [ ] Music licensed for the platform (or added in-app from the platform's library)

## 5. After posting
Check at 24 h for failed posts (schedulers often fail silently on token expiry), then at 7 and 30 days for reach and retention. Feed the winners back into hooks and post times.
