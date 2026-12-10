---
name: persona-id-card
description: Make an RPG-style persona ID or character status card, with name, class, level, alignment, stat bars, skills and quote, for a person, brand, character or community member. It includes a renderer script. Use for profile cards, member badges, character sheets or "if you were a game character" content.
---

# Persona ID card

This makes a game-style status card that people want to share: their own stats, class and level. It works for brand mascots, community members, story characters, or as an interactive "make your card" content series.

## 1. Interview (or derive)
Collect or propose:
- **Name and title** (an epithet such as "Signal Hacker").
- **Class** (Seer, Builder, Bard, Ranger…).
- **Level:** age, years in the craft, or a playful number.
- **Alignment:** the classic 3×3 grid, or a custom axis that fits the brand.
- **Six stats from 0 to 100.** Default to INT, WIS, CHA, DEX, STR and LUCK, or rename them to fit the theme (FOCUS, FLOW, GRIT…).
  - For real people, ask before assigning low numbers, and keep it playful.
  - Base the stats on what the person said about themselves, not on appearance.
- **3–5 skills,** written as short phrases.
- **A quote,** under 8 words.
- **An ID code,** e.g. `PID-0001`, numbered sequentially for a community.

## 2. Portrait
Use stylized art: an illustration, an avatar or a generated character in a consistent style. Don't use a real photo unless it's the person's own photo and they asked for it. For brands, use the mascot.

## 3. Render
```
pip install pillow
python3 scripts/card.py persona.json card-nova-20261210.png --size 1080x1350
```
- Set `theme` (background RGB) and `accent` (RGB) to the brand colours.
- Use `--size 1080x1920` for Stories or TikTok, and `1080x1080` for a profile post.

## 4. Check
- Names and labels don't collide or overflow. Shorten long titles.
- Stat bars match the numbers.
- The card reads at thumbnail size.

## 5. Series ideas
- Post a "card of the day" for community members, with consent.
- Release a "make your card" template with the persona JSON as a form.
- Make level-up cards for milestones: same layout, new level and stats, with a "LEVEL UP" banner.
