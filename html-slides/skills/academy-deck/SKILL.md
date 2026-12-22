---
name: academy-deck
description: Build SDAIA Academy-style Arabic (RTL) HTML presentations - dark navy glass deck on a 1600x900 stage, Markazi Text, the 3D Academy logo, journey, numbers, lanes, process steps with a stepper, cards, RACI matrix, month-by-month roadmap, chip tables and closing approvals - as one self-contained file. Use when asked for an Academy deck, a programme or training plan deck, a proposal with phases, RACI and roadmap, عرض الأكاديمية، عرض تقديمي بأسلوب الأكاديمية, or slides like the professional-badges deck.
---

# Academy deck

Builds one self-contained HTML presentation in the house style of the SDAIA Academy deck
"التدريب التأهيلي للشارات المهنية": Arabic, right-to-left, a fixed 1600×900 stage scaled to
any screen, dark navy glass look, staggered entrance animations, nav dots, keyboard / wheel /
swipe navigation, fullscreen, and the 3D academy logo that sits large on the opening slide
and docks top-left on every other slide.

Follow the shared rules in `html-deck` (content, Arabic, visuals, QA, hand-off). This skill adds the Academy look.

## Files in this skill

- `assets/template.html` — the engine, the full CSS design system and one example of every
  slide type. Always start by copying it; never write the deck from scratch.
- `assets/fonts.css` — Markazi Text 400/500/600/700 as base64 woff2 (≈280 KB; do not open it).
- The Academy logo comes from `sdaia-branding` (`logos/academy-reversed.svg`); the build inlines it.
- `build.py` — inlines fonts + logo into the deck and warns about leftovers and unknown icons.

If only this SKILL.md is installed (no assets folder), rebuild the template from the rules
below and load Markazi Text from Google Fonts instead of inlining it.

## Workflow

1. **Get the content first.** Ask for (or extract from the user's material) the title,
   subtitle, date, author, and the slide-by-slide content. Plan the deck as a list of
   `slide type → content` before writing any HTML. 10–20 slides is typical.
2. **Copy** `assets/template.html` to a working file, e.g. `deck-src.html`.
3. **Fill the head**: `{{TITLE}}` (appears in `<title>` and the opening `h1`), `{{SUBTITLE}}`,
   `{{DATE}}` (Arabic month, Western digits: `23 نوفمبر 2026`), `{{AUTHOR}}`.
4. **Write the slides** (read [references/components.md](references/components.md) for the markup of every slide type and the design system, and [references/writing.md](references/writing.md) for the Arabic style): delete the example `<section class="scene">` blocks you don't need,
   duplicate the ones you do, and replace the text. Keep the classes exactly.
5. **Edit the DATA block** at the top of the `<script>` for data-driven slides:
   `STEPS` (stepper names), `ROLES` + `RACI` (matrix), `MONTHS`/`TODAY`/`START`/`ROADMAP` (gantt).
   If a deck has no RACI or gantt slide, just delete that slide; the script skips it.
6. **Build**: `uv run -q --no-project python "<this skill's base directory>/build.py" deck-src.html "<Deck name>.html"`
   (`--logo other.svg` for another logo). Fix every warning.
7. **Check visually** in print mode (no animation):
   `uv run -q --no-project --with playwright python "<this skill's base directory>/../../tools/shots.py" "<Deck name>.html" "<scratch>/qa" --print --sizes 1600x900`.
   Look for text overflowing cards, overlapping the docked logo (top-left 330 px), or running
   below y≈780. Shorten text rather than shrinking fonts.
8. Deliver the single HTML file. It works offline; `?print=1` gives a static, chrome-free
   view for PDF export.

## Choosing slide types

Counts → Numbers; ordered phases → Journey, then one Process slide per phase with the stepper; who-does-what → Matrix (RACI); time → Roadmap (gantt); parallel options → Lanes; items each with a short explanation → Cards; closing approvals → Asks.

## Academy specifics

- The same header pattern on every content slide; consecutive Process slides may repeat the
  layout because the stepper shows progress.
- Extend with new components in the Academy language: glass on dark for overview content,
  white cards for dense text, brand-gradient icon badges.
- Keep text out of the top-left 330×150 area (docked logo) and below y≈780 at the left (pager).
