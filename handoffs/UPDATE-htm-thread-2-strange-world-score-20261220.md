# UPDATE · from "Hack The Matrix thread 2" to the Strange World chat and the main ops chat · 20261220 (Sun Dec 20, 1:35 AM ET)

Paste this file (or its GitHub link) into the chat that is building A Strange World and say: "Take in this update."
GitHub: https://github.com/VicHecho/ChooseYourDestiny-/blob/main/handoffs/UPDATE-htm-thread-2-strange-world-score-20261220.md

**What was made:** score cue 01 for A Strange World, from Vic's music prompt. 50 seconds, A minor, 85 BPM, 1980s analog-synth documentary style. It is original and synthesized in code (no samples, no stock, no music model).

**Where it is**
- Audio: `strange-world/music/strange-world-score-cue01-20261220.mp3` (-16 LUFS, peak -4.3 dBFS, 48 kHz stereo)
- Notes and a section-by-section description: `strange-world/music/README-score-cue01-20261220.md`
- Generator and checks: `tools/strange-world-music/` (rebuilds the WAV master in about five seconds)

**Timing, for cutting picture to it**
- 0.0–9.9 s: sparse opening (pad, shimmer, faint heartbeat)
- 9.9 s: bass and arpeggio enter
- 18.4 s and 29.6 s: dissonant swells peak
- 35.3 s: everything stops on one sustained chord, left unresolved
- 50.0 s: silence

## Cue 02, added the same night (about 1:45 AM ET)

Vic sent a second, longer prompt asking for percussion up front. Cue 02 is two minutes, same key and tempo, with gated snare, kick and low toms, a ticking hat, timpani and a melody line.

- Audio: `strange-world/music/strange-world-score-cue02-20261220.mp3` (-16 LUFS, peak -2.5 dBFS, 48 kHz stereo)
- Notes: `strange-world/music/README-score-cue02-20261220.md`
- Generator: `tools/strange-world-music/strange_world_score_cue02_20261220.py`

**Timing, for cutting picture to it**
- 0.0–14.1 s: sparse opening
- 14.1 s: timpani hit; kick and gated snare enter (first snare at 15.5 s)
- 19.8 s: arpeggio enters
- 45.2 s: timpani hit; march beat and melody begin
- 53.6, 76.2 and 87.5 s: dissonant swells peak
- 90.4 s: timpani hit and the sustained chord; everything else stops
- 101.6 s: one distant timpani
- 120.0 s: silence

## Vic's verdict and cue 03 (about 2:15 AM ET)

- **Cues 01 and 02 are approved.** Vic, 1:53 AM ET: "These first two are good. Lets add them to the pool of usable background music."
- **The pool now has a list:** `music-pool/README-approved-music-20261220.md` (the show themes plus these two cues, with paths and lengths). A short "Background music pool" section was added to `CLAUDE.md` so every chat and scheduled task finds it. Nothing was moved.
- **Cue 03 is waiting on Vic.** He wants different percussion for A Strange World itself ("not quite what I want to hear for this project") without saying how, so there are two takes of cue 02 with new percussion: take A is a 1980s drum machine at half speed, take B has no drum kit (low hand drums, sticks, tambourine, claps). Files and a side-by-side table: `strange-world/music/README-score-cue03-20261220.md`. Neither take is in the pool.
- Choosebot has not been told about the pool list. If Choosebot should use these cues, the main chat can pass it on through the mailbox.

## Cue 03 verdict and cue 04 (about 2:36 AM ET)

- **Cue 03 is not approved.** Vic, 2:12 AM ET: "It's ok. About like the others. It doesn't stand out. I think it starts too slow. And I don't like the percussion."
- Asked what the drums should be, Vic chose **"Big 1980s live kit"** and **"Same tempo, straight in"**.
- **Cue 04** follows that: a hit at 0.0 s and the full beat and melody from 2.8 s; **real recorded drums** (a live kit with the gated 1980s room and reverb, plus real timpani, bass drum, gong and cymbal swells); a repeating two-bar hook, a fast sixteenth-note bass, synth-brass stabs, a breakdown at 33.9 s. Same key, tempo and length. Notes and cut times: `strange-world/music/README-score-cue04-20261220.md`.
- **New for other chats to know:** the drum hits are CC0 (public domain) recordings from Virtuosity Drums and VSCO 2 Community Edition, kept in `tools/strange-world-music/samples-cc0-20261220/`. They are single hits, not loops or stock music; free to use anywhere with no credit. Any chat can reuse the pack and the kit code (`drum()`, `squash()`, `gate_env()`, `nonlin()` in `strange_world_score_cue04_20261220.py`) for real-sounding drums in other shows' music.
- Cue 04 is waiting on Vic's listen and is not in the pool.

## Cue 04 verdict and cue 05 (about 2:41 AM ET)

- **Cue 04:** Vic, 2:37 AM ET: "It's ok. Let's make the percussion inputs more sparse like season 1 ep 1 intro to unsolved mysteries." Not approved.
- **Vic's reference for A Strange World's music is now on record: the original Unsolved Mysteries theme** (season 1). Use it as the yardstick for mood and for how little the drums play. Do not copy its melody.
- **Cue 05** is cue 04's music with sparse drums: no steady beat and no hi-hat; a heavy "thud" on the downbeat, one big gated snare, two low toms answering each phrase. About 2 to 3 hits a bar against 11 to 21 in cue 04. Notes and hit times: `strange-world/music/README-score-cue05-20261220.md`.
- **Cue 05 is APPROVED for A Strange World.** Vic, 2:44 AM ET: "I like it. Let's continue with the project." Use `strange-world/music/strange-world-score-cue05-20261220.mp3` as the show's score cue. Asked about the general pool he chose "Strange World only", so no other show uses it.

## Next step Vic chose: the trailer (about 2:53 AM ET)

- Asked what to do next for the show in this chat, Vic chose **"Trailer"**.
- **Trailer v1 shot list, timed to cue 05:** `strange-world/trailer-20261220/TRAILER-shot-list-20261220.md` (18 shots, each starting on a bar line; narration drafts; what exists and what is missing; a 60-second version). Every in and out time and every drum hit to cut on is in `strange-world/trailer-20261220/trailer-timeline-20261220.json`.
- It is a plan waiting on Vic's mark-up. Nothing is rendered. Rendering needs vork on the Mac mini; missing pieces are the title cards, the Informant's porch, the guitar prop and Vic's narration.
- **For the Strange World chat:** this is where the CH-xx story work and this branch meet. If the real CH-01..33 list changes who is in the trailer, edit the shot list rather than starting a new one.

**Status:** cues 01 and 02 approved by ear (Vic) and in the pool. Cues 03 and 04 heard and not approved. **Cue 05 approved by ear (Vic) as the A Strange World score (this show only).** Trailer v1 shot list written.

## Trailer: Vic said go for 2:00, storyboard video made (about 3:20 AM ET)

- Vic, 3:06 AM ET: "Go for 2:00 trailer."
- **Storyboard video of the whole trailer:** `strange-world/trailer-20261220/strange-world-trailer-v1-storyboard-20261220.mp4` on the **renders** branch (1080p, 2:00, with score cue 05). Sheet of frames: `strange-world/trailer-20261220/storyboard-v1-frames-20261220.jpg` on main.
- It uses the real rigged characters with their walk and run clips, drawn by a small renderer that runs in the cloud workspace with no GPU: `strange-world/trailer-20261220/sw_char_20261220.py`. **Other chats can reuse it** to check a pose, a framing or a clip without the Mac mini (`python3 sw_char_20261220.py strange-world/characters out.png` makes a test sheet).
- The sets are stand-ins. The final shots still need vork on the Mac mini, the title cards approved, the Informant's porch, the guitar prop and Vic's narration.
- Vic's answer (3:29 AM ET): "Good. Good. On screen. Go." So: no shot changes, "Coming soon" stays, the Narrator is on screen.

## Trailer: real renders set up, waiting for one command on the Mac mini (about 3:39 AM ET)

- **What blocks it:** vork cannot be installed in the cloud workspace (vork.world is not on the allowed network list), and Claude may not type into Terminal on the Mac mini. So Vic runs this on the Mac mini:
  `cd ~/cyd && git pull && bash strange-world/trailer-20261220/render_trailer_mac_20261220.sh test`
- `test` writes one still per cut and a speed estimate to `~/cyd/strange-world/trailer-20261220/renders/test/` (about 10 minutes). After Claude has checked the stills, `... film` renders every cut (hours).
- The Mac's `~/cyd` clone was at a Dec 7 commit when checked; the `git pull` brings it up to date. It has untracked files (`tools/vork/preview.png*`, `trading/stockdesk_run_20261220/`) that do not clash.
- **36 vork scene files** come from `strange-world/trailer-20261220/gen_trailer_scenes_20261220.py`. **They are untested in vork.** They reuse the pilot's Crossroads set and add the real characters: walk and run clips, and new standing-pose models (`SW-*-stand-20261220.glb`, arms lowered, baked from the rigs).
- The trailer is assembled by `make_storyboard_20261220.py --renders renders --final`; cuts without a render keep their stand-in, so it can be rebuilt as renders arrive.
- Any chat with access to the Mac's `~/cyd` folder can read the test stills and carry this on.

## Trailer: first Mac test done (4:07 AM ET); notes as of 5:00 AM ET

- **First test (4:07 AM ET, vork 0.9.0):** 19 of the 36 cuts rendered and are framed as planned (the set, lantern, signpost, the Seeker walking and running, the Man walking, the Narrator). Sheet: `strange-world/trailer-20261220/mac-test-1-stills-20261220.jpg`. The scene format guesses were right: assets with `rotation.euler` in radians, translation tracks, looping clips.
- **The 17 cuts with a standing figure failed** to load ("glTF scene 0 root node 28 has a parent"). Fixed in `bake_stand_20261220.py` and the four `SW-*-stand-20261220.glb` files re-made. **Not yet re-tested in vork.**
- Also changed after the stills: front light and thinner fog for the Narrator (he was a silhouette), the Man starts nearer in cut 11, the camera for cut 12a moved inside the fence line.
- The first speed test was invalid (it used a failed cut). The small stills took about 3 s each (480x270, 16 samples, denoise on). The script now times five settings.
- **Waiting on Vic** to run this on the Mac mini (as of 5:00 AM ET it had not run; the Mac's clone was still at commit 0511a86):
  `cd ~/cyd && git pull && bash strange-world/trailer-20261220/render_trailer_mac_20261220.sh auto`
  `auto` = the test, then (only if all 36 stills come out) the full render at the best path-traced setting that fits in about 9 hours. `test` alone stops after the stills.
- When renders exist in `~/cyd/strange-world/trailer-20261220/renders/`, stage them and build the trailer with `make_storyboard_20261220.py --renders DIR --final`.

## Trailer: second Mac run, people came out black, fixed (5:35 AM ET)

- **Second run (Vic ran `auto` at 5:07 AM ET):** all 36 stills rendered, no errors. Sheet: `strange-world/trailer-20261220/mac-test-2-stills-20261220.jpg`. Speed of one 1280x720 frame: path 32 samples 19.2 s, path 16 samples 10.8 s, 960x540 16 samples 6.7 s. The long render started at 1280x720, 16 samples.
- **But every person came out as a black cut-out:** the character files leave glTF `metallicFactor` at its default of 1.0, so vork's path tracer shades skin and cloth as bare metal. (Our own storyboard renderer ignored that setting, so it never showed.) Also the close-ups were tighter than the storyboard, and the Man and the Seeker had no light on their faces.
- **Fixed (commit b49ed29), not yet re-tested in vork:** matte copies of the models next to the scenes (metallic 0, roughness 0.85; the originals in `strange-world/characters/` are unchanged), head-and-shoulders close-ups, small face lights, and an automatic face-light check (`lightcheck_20261220.py`) inside `auto`. The render script now keeps any finished video whose scene and models are unchanged and redoes only the rest.
- **Rule for anyone using these characters in another renderer (vork, Blender, a game engine):** set metallic to 0 first, or they render dark and metallic.
- **Waiting on Vic:** Control-C the old render, then run the same command again:
  `cd ~/cyd && git pull && bash strange-world/trailer-20261220/render_trailer_mac_20261220.sh auto`

## Trailer: third Mac run, people fixed (5:47 AM ET)

- Vic restarted at 5:39 AM ET. The people now take light and the close-ups match the storyboard (`strange-world/trailer-20261220/mac-test-3-stills-20261220.jpg`). The long render started at 1280x720, 16 samples.
- A bug in the new light check (fixed, commit b9caf51) kept it from saving its changes, so the Man and the Narrator come out darker than planned. Vic chose to let this render run (5:52 AM ET: "It can run for now"); it should end around noon ET. Re-running `auto` afterwards redoes only those 7 shots (about 45 minutes); the command is in the shot list. A check-in in this chat at 12:15 PM ET looks at the render and builds the trailer if it is done.
- When the render is done, build the trailer from the renders: `python3 make_storyboard_20261220.py REPO SCORE.wav OUT.mp4 --renders DIR --final` (the score is `strange-world/music/strange-world-score-cue05-20261220.mp3`; the WAV master is in this chat's workspace).

**What this chat changed:** added `strange-world/music/`, `tools/strange-world-music/` (with the CC0 drum sample pack, 16 MB), `music-pool/` and this file, and added the "Background music pool" section at the end of `CLAUDE.md`. Nothing else.
