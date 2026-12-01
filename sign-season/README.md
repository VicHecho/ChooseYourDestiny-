# Sign Season drop

Works like the HTM daily drop. One folder per release date: `sign-season/YYYY-MM-DD/`
- `*.html` — the episode (pixel engine; video mode is driven by `setT`)
- `*-posts-*.md` — caption + the voice script (one continuous narration, 5 paragraphs)
- `*.m4a` — the music bed for that episode
- images the page loads (`wall-phone.png`, `htm-cover.jpg`)
- `READY` — written last; only pick up a folder once this file exists

## Choose_bot steps
1. Read the **Voice script** in the posts .md and make **one** voice file with the regular Hack The Matrix voice and settings (same as the HTM day videos). Read it as one take. Leave a full breath (about 1 second) between paragraphs and follow any pronunciation note in the script.
2. Render: `python3 tools/sign_render_mp4.py sign-season/YYYY-MM-DD <voice file> <out.mp4>`
   - Scene cuts follow the pauses in the voice. Video length = voice + 3.8 s.
   - Music is ducked under the voice; final loudness is about -15 LUFS.
3. Check the JSON it prints: no scene should be shorter than about 2 s. If one is, the paragraph pauses were too short: regenerate the voice with longer pauses.
4. Send Vic the MP4 and the voice file for approval. Don't post anything until he approves (same rule as HTM).

MP4s and voice files are not stored in git (too large); they stay on the server.
