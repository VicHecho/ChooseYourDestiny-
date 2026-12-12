# Strange World: character cards + fal pipeline (2026-12-11)

## What's here
- `characters-20261211.json`: the cast. One entry per character: name, role, era, look, traits, voice, aura (Layer 3), portrait scene, props. Every card and every fal prompt is built from this file.
- `fal_character_jobs_20261211.py`: Choosebot runs this on the VPS (fal can't be reached from Claude's workspace).
- `make_character_cards_20261211.py`: Claude renders the 1080x1350 character cards (case-file style). It uses the fal portrait when there is one, otherwise a stand-in silhouette marked ART PENDING.
- `cards/`: the rendered cards.

## Pilot cast (temporary tags until Vic's CH-01..33 list arrives)
| Tag | Name | Maps to |
|---|---|---|
| SW-P01 | The Man at the Crossroads | CH-?? |
| SW-P02 | The Seeker | CH-?? |
| SW-P03 | The Informant | CH-?? |

## How it maps to the 3-layer system
- Layer 1, base model: the `sheet` (front-facing, A-pose, gray background), then the 3D `.glb` made from it.
- Layer 2, poses and shots: `portrait` now; more poses later from the same sheet with the edit model.
- Layer 3, aura: the `aura` colour on each card (proposed, Vic approves).

## The flow
1. Choosebot: `looks` stage. 2 look options per character, 1 per prop. About $0.85.
2. Vic picks option 1 or 2 per character.
3. Choosebot: `build` stage with the picks: portrait, turnaround sheet, 3D model (Tripo H3.5, textured .glb). About $0.65 per character, $0.40 per prop.
4. Claude: re-renders the cards with the real art, loads the .glb models into the vork Crossroads scene, test-renders, and hands the Mac mini the render command.

## Models (fal)
- Images: `fal-ai/nano-banana-2` (2K, png)
- Same character in new shots: `fal-ai/nano-banana-2/edit` (sheet as reference)
- 3D: `tripo3d/h3.5/image-to-3d` (textured + PBR). Rigging (skeleton for walking) is a later step: Tripo's rig or Blender.

## Rules
- Dignified, realistic people. No caricature.
- Hyatt material retold in our own words, credited on every card.
- FAL_KEY lives only in Choosebot's environment. Never in a file, a commit or a chat.
