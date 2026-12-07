# Hack The Matrix · Day 6 · Long horizontal video · QC script
Remote Rendering & Null Zone Protocol · Book pages 34–36 · Codes 1954837 / 194321099
About 6:20 at 1920×1080. Original background music (synthesized, ours, no license needed).

## For Choose_bot: voice recording
Voice the lines below in the regular Hack The Matrix voice. Save **one WAV per section** with the exact file names, in one folder, with no silence padding (the builder adds the gaps). Then build:

```
python3 tools/htm-long/htm_long_build_20261206.py daily/2026-12-06/long/htm-day-06-long-script-20261206.json htm-day-06-long-20261206.mp4 <voice folder>
```
The builder times every scene, caption and chapter to your voice, adds the music, and writes `htm-day-06-long-20261206.mp4.chapters.txt` for the YouTube description. Push the MP4 to the renders branch at `daily/2026-12-06/long/`.

---

## 1 · Intro · `intro.wav`
**On screen:** HACK THE MATRIX / DAY 6 / REMOTE RENDERING & NULL ZONE PROTOCOL / Full day · book pages 34–36 · today's exercise included
**Voice:**
Next year starts right now. Welcome to day six of The Metaphysical Dayplanner, Hack The Matrix. This is the full day. Every page of today's transmission, and today's exercise, done together, in real time.

## 2 · Briefing · `brief.wav` (page 34)
**On screen:** PAGE 34 · MISSION BRIEF / ACTIVATE NONLOCAL REALITY COMPILATION
> Project your consciousness beyond local space-time.
> Use the perception of distance as a targeting system.
> You are becoming a non-local operator.

**Voice:**
Break the cycle today or the loop will repeat tomorrow. Operator, today you learn to project your consciousness beyond local space and time, and work the source code of reality at any coordinate. Today, distance becomes your targeting system. You are becoming a non-local operator.

## 3 · Primary hack · `primary.wav` (page 34)
**On screen:** PAGE 34 · PRIMARY HACK / REMOTE TARGETING PROTOCOL
1. ACQUIRE THE TARGET · pick the exact place
2. PERCEPTION FILTER · A: look at something far away · B: picture the place clearly
3. INJECT THE COMMAND STREAM · stream your event there

**Voice:**
The primary hack: the remote targeting protocol. Step one. Pick the exact place where you want something to happen. Step two. Engage your perception filter. Method A, the direct link: look at something far away and use it as an anchor for your focus. Method B, the internal simulation: picture the distant place clearly in your mind's eye. Step three. Hold that place in your awareness and stream your event to it. The further out you project, the more processing power The Universe gives it, and the more complete it comes through.

## 4 · Null zone · `null.wav` (page 35)
**On screen:** PAGE 35 · SECONDARY HACK / NULL ZONE PROTOCOL
> Something unwanted somewhere?
> Unfocus your awareness there.
> It thins out until it's gone.

**Voice:**
The secondary hack: the null zone protocol. This is your firewall. Something unwanted happening somewhere? Unfocus your awareness there. That creates a data vacuum, and whatever you don't want thins out until it's deleted from the simulation.

## 5 · Vault · `vault.wav` (page 35)
**On screen:** PAGE 35 · CODE SEQUENCE / TWO GATES · TWO CODES / PRIMARY 1954837 · SECONDARY 194321099
**Voice:**
You become what you repeatedly do. This is the vault. Two gates, two codes, to strip away whatever may be holding you back, self inflicted or otherwise. Primary: one, nine, five, four, eight, three, seven. Secondary: one, nine, four, three, two, one, zero, nine, nine. Settle into your soul's seat, the imagination, the throne of your internal world. Now we run it together.

## 6 · Today's exercise (3:00, real time)
**On screen:** TODAY'S EXERCISE · DO IT WITH ME, a countdown from 3:00, progress bar, breathing ring (8-second breath). Primary code lit for 0:00–2:00, secondary for 2:00–3:00.
**Voice cues** (one WAV each; the music carries the rest):

| File | Plays at | Line |
|---|---|---|
| `exercise-cue1.wav` | 0:00 | Begin. Pick your target. Look far away, or see the place clearly. Hold the primary code and stream your event there. |
| `exercise-cue2.wav` | 1:00 | One minute. Keep streaming. Say the code out loud, or in mind speak. |
| `exercise-cue3.wav` | 2:00 | Two minutes. Switch to the secondary code. Anything unwanted? Unfocus from it and let it fade. |
| `exercise-cue4.wav` | 2:45 | Fifteen seconds. Lock it in. |
| `exercise-cue5.wav` | 2:58 | Release. |

## 7 · Expansion · `expansion.wav` (page 36)
**On screen:** PAGE 36 · ADVANCED EXPANSION / THE ETERNAL FRAMEWORK
> Beneath every distorted picture: unity, harmony and grace.
> You have always been, you are, and you always will be.
> Nothing false can overwrite the Will of The Universe.

**Voice:**
The do'er alone learneth, my friend. Advanced expansion: the eternal framework. When the World looks upside down or compressed, remember this. Beneath every distorted picture lies the original framework of unity, harmony and grace. The blessing of The Source is in every state of the World, even the upturned and unclear. Know your eternal nature. You have always been, you are, and you always will be. Nothing false can overwrite the Will of The Universe.

## 8 · Glitch recap · `glitch.wav`
**On screen:** DAY 6 · RECAP
> Pick the place. Stream the event.
> Further out = more The Universe adds.
> Unfocus what you don't want.
> The framework holds.

**Voice:**
Quick recap. Pick the exact place and stream your event there. The further out you project, the more The Universe adds. Unfocus on what you don't want, and it fades. Upside down or compressed, the framework is still there. You are eternal.

## 9 · Outro · `outro.wav`
**On screen:** Choose Your Destiny wordmark / THE METAPHYSICAL DAYPLANNER · HACK THE MATRIX / Run it live: chooseyourdestiny.us / Monthly classes $33 · Free first reading: code CHOOSE30
**Voice:**
Run today's exercise any time in The Metaphysical Dayplanner, Hack The Matrix web app. Monthly classes to get the most out of your copy are thirty three dollars, and you can book me with code choose thirty for a free first reading. Vibrate high, my friends. Only at Choose Your Destiny dot U.S

---

## Music
- Original, made in code (`tools/htm-long/htm_music_20261206.py`): dark ambient synthwave in A minor, 72 BPM (Am–F–C–G), warm pad, sub bass, soft pluck arpeggio, light hats, under a low 111/222 Hz portal tone.
- **Talk sections:** full track, dipped under the voice automatically.
- **Exercise:** the beat and arpeggio fade out over 2 s; pad, the portal tone swelling on the same 8-second breath as the on-screen ring, and soft high shimmer notes. It comes back after "Release."
- Final mix: about −14 LUFS.

## YouTube post (draft)
**Title:** Hack The Matrix · Day 6: Remote Rendering & Null Zone Protocol (Full Day)
**Description:** Day 6 of The Metaphysical Dayplanner, Hack The Matrix: every page of today's transmission (pages 34–36) and today's 3-minute exercise, done together in real time. Run it live at chooseyourdestiny.us.
Chapters: from the `.chapters.txt` the builder writes (they move with the final voice timing).

## QC checklist
- [ ] Every line above matches the book's meaning for pages 34–36
- [ ] Codes read and shown correctly: 1954837 / 194321099
- [ ] Exercise timer runs the full 3:00; code switch at 2:00
- [ ] Music: beat drops out for the exercise and returns after
- [ ] Voice sits clearly above the music
- [ ] No "DEMO · SCRATCH VOICE" label on the final (it only appears when a WAV is missing)
