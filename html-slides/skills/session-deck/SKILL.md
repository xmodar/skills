---
name: session-deck
description: Build a talk, briefing, keynote or hands-on workshop deck for senior leaders as one interactive offline HTML file with the plugin's engine - 1920x1080 stage, SDAIA keynote or SDAIA guide style, step-by-step reveals, staged app demos, session map, presenter window with notes and pace timer, sources key, one-page-per-screen PDF backup and A4 run sheet - then run the layout, keyboard and print checks. Use once an outline is approved ("build it", "make the slides", "turn the outline into the deck"), to add or rebuild screens, or to produce the PDF backup and run sheet. Arabic (RTL) and English (LTR).
---

# Session deck

`ENGINE = <this skill's base directory>/../../engine` (`deck.py -h` lists every command; browser commands need `--with playwright` and an installed Chrome or Edge). Follow the shared rules in `html-deck`. Read [references/authoring.md](references/authoring.md) (screen API, beats, icons, tokens, hooks) before writing screens, then the pattern catalogue for your style: [references/layouts.md](references/layouts.md) (talks, workshops) or [references/keynote.md](references/keynote.md) (SDAIA keynote). Copy the closest starter pattern instead of inventing markup.

Inputs, when the session was planned with `plan-slides`: `brief/30-outline.md` (screen table), `brief/glossary.md`, `brief/10-audience.md`. Without them, agree a short screen list with the user first. Output: `deck/` source, `build/<title>.html`, the backup PDF and run sheet, and a `versions/` snapshot.

## 1. Set up

```bash
uv run -q --no-project python "$ENGINE/deck.py" new "<project>" --title "<title>" --lang ar|en --brand sdaia --style keynote|guide
```

SDAIA is the house brand (`--brand sdaia`) unless the user asks for another look; branding and themes are in `deck-theme`. Pick the style from the format:

- **keynote** (presenter-led talk or briefing): theme `sdaia`, `"chrome": "keynote"`: cinematic dark stage, title at the top, chapter tag, caption line at the bottom, "Prepared for" pill, agenda cards, chapter dividers, explainer visuals. Gallery: build `$ENGINE/starter-sdaia`.
- **guide** (hands-on workshop): theme `sdaia-guide`, classic chrome with the journey bar: royal blue, narrator orb, step cards and app simulators (SDAIA's RAIA look). Patterns: `$ENGINE/starter/screens/32-34`; read `app-simulators`.

Without `--brand`, `--theme` and `--mode` choose any theme. Then edit `deck/deck.json`: `title`, `short_title` (top bar), `chrome`, `prepared_for` (keynote pill, e.g. «أُعدّت لوزارة …»), `footer_logo`, `presenter`, `host`, `minutes`, `parts` (ids and labels from the outline), `theme`, `brand`. Optional: `strings` (override UI text), `orb: false`, `output` (file name).

## 2. Write screens

One file per screen in `deck/screens/`, named `NN-id.html`; file-name order is presentation order (leave gaps: 10, 20, 21 …). For each outline row:

1. Copy the matching starter screen (`$ENGINE/starter/screens/` for talk and workshop patterns, `$ENGINE/starter-sdaia/screens/` for keynote patterns) and adapt it.
2. Set `id="s-<id>"`, `data-part`, `data-title` (session map, presenter window, run sheet), `data-min`, and `data-step` / `data-step-label` for sub-steps inside a part.
3. Reveal with beats: `data-b="n"` (from step n), `data-bo="n"` (only at step n), `data-until="n"`, `data-cur="n"`; typewriter `data-type`; counters `data-count`.
4. Notes on every main-path screen: `<template class="notes">` with `<p class="say">` (what to say), `<p class="do">` (clicks, pauses) and `<p class="cut">` (what to drop if late). If `plan-slides:talk-script` produced a script, its lines go here.
5. Badge every staged demo («مثال توضيحي · بيانات افتراضية» / "Illustrative example · sample data").
6. Facts: the source under the screen (`<p class="src">`) and the full reference in `90-sources.html` (`<template class="links">` holds URLs for the run sheet; no clickable external links inside the show).

Deck-specific styling goes in `deck/deck.css` using theme tokens (`var(--a1)`, `var(--head)`, `var(--p-ink)` …), never hard-coded brand colours. Custom behaviour goes in `deck/deck.js` as `DEMO.<id> = {enter, beat, leave, final}`; `final` draws the end state for print. Images live under `deck/` (e.g. `deck/img/`) with relative `src`; the build inlines them.

## 3. Build and check (every time)

```bash
uv run -q --no-project python "$ENGINE/deck.py" build "<project>/deck"
uv run -q --no-project --with playwright python "$ENGINE/deck.py" qa "<project>/build/<title>.html" --out "<scratch>/qa" --all-beats
```

`build` fails on duplicate ids, parts missing from `deck.json`, missing images or logos, undefined icons, network references and unfilled placeholders; it warns on missing titles or notes, sparkle icons, low contrast and planned minutes over the slot. `qa` steps through every screen and beat from `file://` and reports clipped text, spills out of cards or the stage, text sinking into the footer, console errors and network requests. **Read the screenshots** of every screen you changed; fix and rebuild until `issues on 0 screen-steps`. For an overview: `deck.py shots "<html>" --out "<scratch>/shots"` (contact sheet).

## 4. Deliver

```bash
uv run -q --no-project --with playwright python "$ENGINE/deck.py" modes "<project>/build/<title>.html"
uv run -q --no-project python "$ENGINE/deck.py" snapshot "<project>" --label "<short label>"
```

`modes` tests the session map, help, presenter window (opens, follows, drives the show), pop-up blocking, sources key, blackout, a Next-only pass from cover to close and print pages (exact 1920×1080, no overflow), and writes the one-page-per-screen backup PDF and the A4 run sheet (timings, clicks, notes, source links) next to the HTML.

Tell the user where the HTML and PDFs are; planned minutes against the slot; screens and clicks; what was checked and what was not (projector, the real laptop and display, extended-desktop presenter mode, native-speaker read of non-Arabic text). Add the presenter keys:

Next: ← in RTL or → in LTR, Space, Enter, Page Down · Back: the opposite arrow, Page Up · H session map · P presenter window (allow pop-ups; drag it to the laptop screen) · S sources · F full screen · B black screen · Home first screen · `?` help. The URL keeps the position (`#/<id>/<beat>`), so a refresh resumes where it was.
