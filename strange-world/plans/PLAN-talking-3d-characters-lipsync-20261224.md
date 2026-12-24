# Plan · Talking 3D characters (mouths and lip-sync) · 20261224

Vic (Dec 24, 2026): "Let's plan it out and save the execution until the final version."
Nothing below is built or run yet, and nothing has been spent.
**Rule (Vic, Dec 24, 2026): try the free options first.** Paid options (Meshy clips, fal lip-sync) are used only for what the free ones can't do, and only with Vic's OK. Use it when the final version of A Strange World (or any of our 3D shows) starts.
Owner: whichever chat runs the final version. The story side lives in the "hoodoo doc" chat (see `handoffs/HANDOFF-hoodoo-doc-strange-world-trailer-v2-20261223.md`).

## 1. Where we start

| Piece | Today | What it means for mouths |
|---|---|---|
| Models | fal Trellis from a front and a back image: one surface, with the face painted on | No lips, teeth or mouth inside; nothing can open yet |
| Rig | Meshy auto-rig on fal, Mixamo skeleton, 28 bones (fingers optional via `include_fingers`) | No jaw or face bones |
| Renderer | vork on the Mac mini | **Ready:** meshes take `morph_weights` (blend shapes), bones take keyframe tracks, and scenes can carry audio |
| Voices | Kokoro audition (6 voices, waiting on Vic's pick), Choosebot's voice, Vic's own recordings | The final lines and their timing drive everything below |
| Body motion | Meshy's 697-clip library (talking with hands, Stand and Chat, seated interview answers) | The body can "talk"; the face can't yet |

## 2. Which shots need a mouth at all

Decide this per shot, early, so effort goes only where the face is seen talking.

| Shot | Mouth needed? |
|---|---|
| Voice-over over scenes, the archive, the crossroads | No |
| Interview, informant in **silhouette** | No (sound only; a slight head and shoulder motion is enough) |
| Profile, from behind, wide or walking shots | No, or only a rough jaw |
| Host speaking **to camera**, medium or close | **Yes** |
| Interview, informant **leaning forward, lit** | **Yes** |
| Reenactment dialogue in close-up | **Yes** |

## 3. Three ways to do it

| | A. Lip-sync after rendering | B. A real mouth in the model | C. 2D characters |
|---|---|---|---|
| How | Render the shot as usual, then a fal lip-sync model redraws the mouth to the voice | Add a jaw bone, lip split, mouth inside and mouth-shape blend shapes to each speaking model, driven from the audio | PSD2Live rigs layered 2D art with lip-sync built in |
| Cost | fal credits per clip: Kling LipSync about $0.014 per 5 s (2–10 s clips), LatentSync $0.20 a clip up to 40 s, VEED v2 $0.07 a second, Sync 2.0 $3 a minute (prices seen Dec 24, 2026) | Free after a one-time build per character | Free (open source) |
| Quality risk | Trained on real faces; on our stylised 3D faces it may look great or odd | Puppet or claymation feel unless shaped well; painted lips can stretch | Different look (2D) |
| Control | Low: the model decides | Full: every mouth shape and timing is ours | Full |
| Best for | Hero close-ups, a fallback for a shot B doesn't sell | Every speaking line, re-renders at no cost | Brain Slug News, a 2D host for Shorts, VTuber live shows |

**Plan: B is the default, A is the per-shot fallback, C stays for 2D shows.**

## 4. The pipeline for the final version (B, with A as a fallback)

1. **Lock voice and lines first.** Final script, the chosen voice (Kokoro pick, Choosebot or Vic recording), one WAV per line, and a transcript per line.
2. **Mouth build, once per speaking character.** Done in code, for example Blender run headless on the GLB:
   - Add a **jaw bone** under the head bone. Weight the chin and lower lip to it, with a soft falloff into the cheeks.
   - **Split the lips** along the painted lip line, and add a dark **mouth inside**: back wall, optional simple teeth and tongue, unlit or very dim so it never glows.
   - Sculpt the **mouth-shape blend shapes**, using Rhubarb Lip Sync's standard set:
     - X: rest
     - A: closed, for M, B and P
     - B: slightly open, for most consonants
     - C: open
     - D: wide open
     - E: rounded
     - F: puckered, for OO and W
     - G: F/V
     - H: L
   - Add extras for life: blink, brow raise, small smile.
   - Export as GLB, keeping the Meshy skin.
3. **Timing from the audio:**
   - Run **Rhubarb Lip Sync** on each WAV, with its transcript, to get mouth shapes with times.
   - Convert them to vork `morph_weights` tracks, with short blends between shapes (about 2 frames) so the mouth doesn't snap.
   - Layer the **jaw** on top from the loudness of the voice (librosa), so loud syllables open wider.
   - Add **life:** blinks every 3–6 s at random, a brow raise and a small head nod on stressed words.
4. **Body (free sources first, see section 7):**
   - Talking gestures for the host: open hands, a raised hand, standing and chatting.
   - Seated answers and leaning forward for interview subjects.
   - A slow walk-in for the host.
   - Take these from Mixamo or the free motion-capture sets, tuned in code. Use Meshy's library only for gaps, for example if finger bones turn out to be needed.
5. **Render** on the Mac mini as now, close-ups first.
6. **Check every close-up at full size:**
   - Sync is within one frame (about 40 ms).
   - The mouth closes on M, B and P.
   - No tearing at the lip corners.
   - Nothing shows through the lips.
   - The inside of the mouth stays dark.
   - Silhouette shots show no mouth.
7. **Fallback per shot:** if a close-up still doesn't sell, run that clip and its WAV through fal lip-sync. Start with Kling LipSync (2–10 s clips, cheapest), or use LatentSync for longer clips. Vic approves each spend.

## 5. Tests to run when the final version starts (not now)

Free tests first:
1. **Mouth (B):** one 5–10 second close-up of the Narrator with a mouth built in code, timed with Rhubarb Lip Sync.
2. **Walk:** the Narrator's slow walk-in using a free walk (Mixamo or a motion-capture set), slowed in code with planted feet.

Only if a free result falls short, and with Vic's yes:
- The same close-up through Kling LipSync (under $0.05), compared side by side with B.
- Meshy clips for whatever motion the free sources lack.

## 6. Open decisions for Vic

1. Which characters speak on camera (host, which informants, any reenactment dialogue).
2. The voice for each (the narrator audition is waiting on a pick), or whether Vic records the host himself.
3. The look: stylised puppet or as realistic as we can get.
4. A spending cap for fal lip-sync fallbacks.

## 7. Walks, runs and other body motion (separate from mouths)

Vic (Dec 23): the host walks slowly, and we need other walk and run animations, because the stock cycle is easy to recognise.
Body motion is a clip played on the skeleton. It needs no face work, and every character shares the same Mixamo-style bone names, so one clip can play on any of them.

| Source | What it gives | Cost and terms |
|---|---|---|
| **Meshy's motion library** on fal (`rigging/multi-animation`) | 697 clips. Walks: thoughtful, slow and looking around, casual, confident, quick, sneaky, cautious crouch, scan with a sudden look back, stumbling, unsteady, elderly shaky, a woman's walk. Runs: several runs, fast runs, a lean-forward sprint, a sprint with a sudden stop. Also turns, talking gestures, sitting. | $0.20 a call plus $0.12 a clip, up to 10 clips a call; Vic approves |
| **Mixamo** (Adobe) | Hundreds of walks, runs and gestures on the same Mixamo skeleton, so they drop straight onto our rigs | Free with an Adobe sign-in (Vic signs in); usable royalty-free in our videos |
| **Free motion-capture sets** (for example CMU's motion-capture database, the 100STYLE walking-styles set) | Real recorded walks in many styles | Free; check each set's terms before using it. vork can retarget a clip from another skeleton with a bone map |
| **Changing a clip in code (vork)** | Slow a walk down without the feet sliding (foot plants and IK), add a hunch or a head-down posture on top, mix two walks | Free |

At the final version, free first: pick 2–3 walks and 1–2 runs per character from Mixamo and the motion-capture sets, and tune them in code, so nobody shares the stock cycle.
- **The host:** a slow, thoughtful walk, slowed a little more with planted feet.
- **Meshy:** only for gaps. Get all of a character's Meshy clips in one call (up to 10), so they share one rig.

## 8. Tools

Already checked (see `toolkit/README-claude-toolkit-20261221.md`):
- **vork:** blend shapes, bones, audio.
- **Meshy rigging/multi-animation** on fal: body clips, finger bones.
- **librosa:** loudness and beats.
- **PSD2Live:** the 2D route.
- **fal lip-sync models.**
- **Rhubarb Lip Sync** (DanielSWolf/rhubarb-lip-sync): a free, open-source command-line tool that makes timed mouth shapes from voice recordings. It also has a Blender add-on.

**To add:** the meshing, rigging and framing GitHub tools Vic has in mind for adding bones and layers to models. Evaluate each one, log it in the toolkit README, and fit it into step 2.
