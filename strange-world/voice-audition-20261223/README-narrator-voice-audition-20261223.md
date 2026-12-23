# A Strange World · narrator voice audition · 20261223

Vic (Dec 23, 1:47 AM ET): skip his live voice for now; run a voice audition like the one for the HTM daily videos.

- **What:** the trailer's four draft narration lines (from `../trailer-20261220/TRAILER-shot-list-20261220.md`), read by six text-to-speech voices, each over the opening of score cue 05.
- **Engine:** Kokoro TTS (kokoro-onnx, Apache-2.0), run in the cloud workspace. Free, no fal credits. Same engine as the Brain Slug News anchor audition.
- **Listen:** `sw-narrator-voice-audition-reel-20261223.mp3` (all six, each announced by number), or the single files.

| # | File | Voice |
|---|---|---|
| 1 | `sw-narrator-voice-1-am_michael-20261223.mp3` | Michael: warm, steady American |
| 2 | `sw-narrator-voice-2-am_fenrir-20261223.mp3` | Fenrir: rougher, grainier American |
| 3 | `sw-narrator-voice-3-am_onyx-20261223.mp3` | Onyx: deep, low American |
| 4 | `sw-narrator-voice-4-bm_george-20261223.mp3` | George: older British storyteller |
| 5 | `sw-narrator-voice-5-blend-onyx-fenrir-20261223.mp3` | Blend: Onyx 60 + Fenrir 40 |
| 6 | `sw-narrator-voice-6-blend-michael-onyx-20261223.mp3` | Blend: Michael 50 + Onyx 50 |

Same treatment on all six: speed 0.88–0.92, light room echo, voice at about -19 LUFS, music about 8 dB under it and ducked while he speaks, whole file about -17 LUFS.

The lines are still placeholders for Vic to rewrite. Once he picks a voice (and any rewrite), the picked voice reads the final lines and they go into the trailer at 3.5, 15, 35 and 80 s.

Rebuild: `python3 sw_voice_audition_20261223.py kokoro-v1.0.onnx voices-v1.0.bin strange-world/music/strange-world-score-cue05-20261220.mp3 OUT_DIR` (model files: https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0). About 1.5 minutes.

**Pick:** _waiting on Vic_
