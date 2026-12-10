---
name: ai-documentary-series-pipeline
description: Build an episodic documentary series from a source collection (oral histories, archives, public-domain books) with an AI-assisted pipeline. It covers a source bible, an episode map, scripts with citations, consistent recurring characters and locations, a scene-by-scene shot list, narration, an edit and a fact check. Use for any history, folklore or archive-based series.
---

# AI documentary series pipeline

This turns a body of source material into a consistent, cited documentary series. The pipeline keeps three things stable across every episode: the facts (traced to sources), the look (the same characters and places every time) and the format (the same structure every episode).

## 0. Rights and respect
- Use public-domain sources, material you have rights to, or short fair quotations with attribution.
- For real people, especially informants in oral histories, use stylized or composite depictions, never fake "photos" presented as real. Label reconstructions as reconstructions.
- For living cultures and religious practice, describe it as the source records it, name the community it comes from, and don't present it as instructions.

## 1. Source bible
- Ingest the sources. OCR scans if needed, and keep page references.
- Build `bible.json`: people (as recorded), places, practices, recurring themes and key quotes (each with its source and page).
- Flag contradictions and gaps. These often make the best episodes.

## 2. Episode map
- Group the material into 6–12 episodes, one clear question per episode.
- Fix the format for every episode, for example:
  1. Cold open with a striking quote
  2. Title
  3. Context
  4. Three segments
  5. "What it means"
  6. Sources card
- Choose the length: 8–15 min long-form, or 60–90 s vertical cuts of each segment.

## 3. Scripts with citations
- Narration in plain language. Each factual sentence carries a source tag in the script, e.g. `[Hyatt v2 p.1203]`. The tags become the on-screen sources card and the description.
- Quoted testimony stays verbatim and short, attributed to the source, not invented.
- Have a second pass check every tag against the bible. Rewrite or cut any claim without a source.

## 4. Consistent visuals
- **Base models:** for each recurring character and location, make a reference sheet (front, three-quarter and profile; wardrobe; palette) once, and reuse it in every generation prompt (image-to-image or character reference).
- **Style lock:** one style prompt block and one palette, written in the bible and prefixed to every prompt.
- **Shot list:** for each script line, one shot with a type (wide, close, insert or archival), a prompt, the motion (pan, push or static) and a duration. Generate stills first, then animate only the shots that need motion.
- Name every asset `ep03-sc12-shot2-<date>.png`, so reshoots replace cleanly.

## 5. Narration and sound
- Record or synthesize the narration per segment. Keep a full breath between paragraphs for cut points.
- Use a licensed music bed and ambience per location, with the music ducked under speech, mastered to about −14 LUFS for YouTube.

## 6. Edit
- Assemble the shots against the narration, snapping cuts to the pauses (`silencedetect`).
- Burn in captions. Add lower-thirds for places and dates, and a sources card at the end.
- Render scene by scene and join with `concat -c copy`, so fixes only re-render one scene.

## 7. Fact check before release
- Every on-screen date, name and quote matches the bible and its page reference.
- The reconstruction labels are present.
- Description: summary, chapters, full sources and credits.
