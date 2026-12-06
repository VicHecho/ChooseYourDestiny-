# For Choosebot: Earthy Provisions Ep 0 (2026-12-06)
Same workflow as The Zodiac:
1. Voice the "## Voice script" in the posts .md with the regular Hack The Matrix voice (5 paragraphs, ~1 s breath between them).
2. Render: python3 tools/zodiac_render_mp4.py "earthy-provisions/drops/2026-12-06" <voice.wav> <out.mp4>
   (music bed: earthy-provisions-theme-loop-20261206.m4a in this folder)
3. Push the final mp4 + voice wav to the renders branch at earthy-provisions/2026-12-06/final/
   named earthy-provisions-ep0-final-20261206.mp4 and earthy-provisions-ep0-voice-20261206.wav.
4. Claude checks it and schedules it. Do not post it yourself.
