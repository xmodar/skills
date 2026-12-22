---
name: talk-script
description: Write the spoken side of a presentation - a slide-by-slide meeting script or talking points with natural narration that adds meaning instead of reading the slide, transitions, an example from the audience's sector, likely questions with answers, timing and what to cut - for an existing deck (HTML or PowerPoint) or an approved outline, in Arabic or English. Use whenever the user asks for a meeting script, talking points, speaker notes, presenter notes, what to say on each slide, or rehearsal help (سكربت الاجتماع، نقاط الحديث، ملاحظات المتحدث، ماذا أقول في كل شريحة).
---

# Talk script

## Before writing

Read the actual deck or the approved outline (`brief/30-outline.md`), plus `brief/00-request.md` and the glossary if they exist. Know the audience, the purpose and the decision expected from the meeting. Use the deck's real slide titles and numbering. If part of a slide cannot be read (an image, a cropped page), say where your reading stops; never invent the rest. Follow the language rules in `../plan-session/references/house-rules.md`.

## Per slide

- **Say**: natural spoken lines that add meaning (why it matters, what it means for this audience), not a reading of the screen; 30–90 seconds of speech for most slides.
- **Example**: one concrete example from the audience's own sector where it helps.
- **Transition**: one line that bridges to the next slide.
- **Do**: clicks, pauses, demo steps (for decks with reveals).
- **Cut**: what to drop if running late.
- **Questions** (where likely): the question and a short answer grounded in the deck's sources.

Open with the central question or the result, and close with the line that answers it. Total spoken time ≈ 85% of the slot.

## Output

`brief/35-script.md` (or the format the user asks for). "The script here as text" means the full script in the reply. For a session deck, the same lines go into each screen's `<template class="notes">` as `say`, `do` and `cut` (`html-slides:session-deck`); for PowerPoint, into the slide notes only when the user wants notes in the file.
