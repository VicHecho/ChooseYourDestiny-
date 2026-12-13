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

## The recipe (proven on Dvija's Belladonna, adopted Dec 11)
1. **front**: one A-pose front view per character on #808080 grey, empty-handed, gaps between arms/torso and legs. STOP for Vic.
2. **back**: made from the approved front with flux Kontext, same seed, "seen from directly behind". Never a side view. STOP for Vic.
3. **model**: approved front + back into Trellis multi-image, one textured GLB, 2048 texture, aiming under 20k triangles. Reject if arms or legs are fused; then redo the front with wider gaps.
4. **props**: one flat sheet per character, then one small GLB per prop (under 5k triangles) after approval.
5. **portrait** (optional): an in-world shot for the character card.

Rough cost per character: front ~$0.08, back ~$0.04, model ~$0.02-0.05 (fal list prices, can change). Nothing runs without Vic's yes.

## How it maps to the 3-layer system
- Layer 1, base model: front + back views, then the GLB.
- Layer 2, poses and shots: portrait now, more poses later from the approved front.
- Layer 3, aura: the aura colour on each card (proposed, Vic approves).

## Models (fal)
- Front: `fal-ai/nano-banana-2` (1K, fixed seed per character)
- Back: `fal-ai/flux-pro/kontext` (same seed)
- 3D: `fal-ai/trellis/multi` (texture_size 2048, mesh_simplify 0.98)
- Portrait: `fal-ai/nano-banana-2/edit`
- Every result is downloaded right away and listed in `<ID>/<ID>-urls-<date>.txt` as name|url.

## Rules
- Dignified, realistic people. No caricature.
- Hyatt material retold in our own words, credited on every card.
- FAL_KEY lives only where Vic set it up. Never in a file, a commit or a chat.
