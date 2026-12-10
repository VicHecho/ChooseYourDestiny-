---
name: gameplay-clip-farm
description: Turn long gameplay recordings into a steady stream of vertical highlight clips. It covers moment detection (audio peaks, scene changes, kill-feed and chat spikes), 9x16 reframing, captions, titles, covers and a posting queue. Use for any gaming clip channel, streamer highlights or automated Shorts pipeline.
---

# Gameplay clip farm

This turns hours of footage into 20–60 s vertical clips on a schedule, with as little manual review as possible.

## 0. Check the game's video policy
Most publishers allow gameplay videos and monetisation within limits; some don't for certain titles, cutscenes or soundtracks. Read the publisher's video or content policy for the game, avoid long story cutscenes, and mute or replace licensed in-game music if the policy requires it. Only clip footage you recorded, or footage you have the creator's permission to use.

## 1. Ingest
- Put recordings in `raw/<game>/<date>/`.
- Normalise: `ffmpeg -i in.mkv -c:v libx264 -crf 18 -c:a aac -r 30 norm.mp4`.
- Pull the extra signals where available: chat logs (stream exports), the game's event logs, or a kill feed via OCR.

## 2. Find the moments
Score every second, then take the peaks:
- **Audio energy:** `ffmpeg -af astats=metadata=1:reset=30,ametadata=print` gives loudness spikes from explosions, reactions and shouting.
- **Scene changes:** `select='gt(scene,0.35)'` density shows the action.
- **Chat velocity:** messages per 10 s, if streamed.
- **Keywords:** transcribe the voice with Whisper and look for "no way", "clip that", laughter and the like.

Merge the signals and take the top N windows. Pad each one 3–5 s before the peak and 2–4 s after. Dedupe overlaps.

## 3. Cut and reframe
- Cut each window with frame accuracy, re-encoding.
- Reframe 16:9 → 9:16 with one of these layouts:
  - **Gameplay focus:** crop the centre (or the tracked action) to fill 1080×1920.
  - **Split:** gameplay at the top (1080×1215), with the facecam or a blurred fill at the bottom.
  - **Blur fill:** the full frame centred over a blurred copy.
- Burn in captions from the transcript, inside the safe zones. Add a 1-line hook title in the first 2 s.
- Loudness normalise to about −14 LUFS, and keep the peaks unclipped.

## 4. Review queue
A human (or a quick agent pass) approves each clip. Reject anything with:
- spoilers posted too early
- slurs or harassment in voice or chat
- personal information on screen
- copyrighted music
- clips that make no sense out of context

## 5. Package and schedule
- **Title:** under 70 characters, with the hook first ("1v4 clutch with 2 HP").
- **Cover:** the peak frame plus a 2–3 word title.
- **Caption:** under 500 characters with the game, the moment, a call to action, and 3–5 hashtags (game name, #gaming, the clip type).
- **Queue:** 1–3 clips a day per platform, spaced at least 3 h apart. Use the scheduler's best times, and don't post the same clip to the same platform twice.
- **Files:** name them `<game>-<date>-clip07.mp4` and keep an index CSV (source file, timestamps, score, posted where and when).

## 6. Learn
Weekly: pull views and retention per clip type, then adjust the scoring weights and the hook styles toward what holds viewers.
