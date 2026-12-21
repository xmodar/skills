---
name: build-deck
description: Build a leadership session as one modern, interactive, offline HTML file with the plugin's engine - fixed 1920x1080 stage, step-by-step reveals, staged app demos, session map, presenter window with notes and timer, one-page-per-screen PDF fallback and printed run sheet - then run the layout, keyboard and print checks. Use once an outline is approved ("build it", "make the slides", "turn the outline into the HTML deck"), to add or rebuild screens, or to produce the PDF backup and run sheet. Works for Arabic (RTL) and English (LTR).
---

# Build the deck

Inputs: the approved `brief/30-outline.md`, `brief/glossary.md`, `brief/10-audience.md`. Output: `deck/` source, `build/<title>.html`, the backup PDF and run sheet, and a `versions/` snapshot.

`ENGINE = <this skill's base directory>/../../engine`. Read [references/authoring.md](references/authoring.md) before writing screens; it is the screen API and component catalogue. Look at the starter screens it points to and copy the closest pattern instead of inventing markup.

## 1. Set up

If `deck/` does not exist yet:

```bash
uv run -q --no-project python "$ENGINE/deck.py" new "<project>" --title "<title>" --lang ar --brand sdaia --style keynote|guide
```

`keynote` copies the SDAIA keynote cover, sources and close screens; build `$ENGINE/starter-sdaia` to see every keynote pattern (agenda, chapter divider, nested rings, tokens, next-word bars, case study with stamp, tabs, timeline with scenarios). `guide` uses the workshop patterns in `$ENGINE/starter/screens/`. For keynote decks also set `prepared_for` (for example "Prepared for the Ministry of …" / «أُعدّت لوزارة …») in `deck.json`.

Edit `deck/deck.json`: `title`, `short_title` (top bar), `chrome` (`keynote` or `classic`), `prepared_for` (keynote footer pill), `footer_logo` (false hides the small keynote footer logo), `presenter`, `host`, `minutes`, `parts` (ids and labels from the outline), `theme`, and the `brand` block (see `brand-theme`). Optional: `strings` to override any UI string, `orb: false` to drop the dotted sphere, `output` for the file name.

## 2. Write screens

One file per screen in `deck/screens/`, named `NN-id.html`; file-name order is presentation order (leave gaps: 10, 20, 21 … so screens can be inserted). For each outline row:

1. Copy the matching starter screen from `$ENGINE/starter/screens/` (talk patterns) and adapt it; for workshop screens also read `app-simulators`.
2. Set `id="s-<id>"`, `data-part`, `data-title` (shown in the session map, presenter window and run sheet), `data-min`, and `data-step` / `data-step-label` for sub-steps inside a part.
3. Reveal with beats: `data-b="n"` (appears at step n and stays), `data-bo="n"` (only at step n), `data-until="n"`; typewriter `data-type="ms-per-word"`; counters `data-count`.
4. Write `<template class="notes">` with `<p class="say">` (what to say), `<p class="do">` (what to do: clicks, pauses) and `<p class="cut">` (what to drop if late). Every screen on the main path needs notes.
5. Label every staged demo with a badge (`مثال توضيحي · بيانات افتراضية` / `Illustrative example · sample data`).
6. Facts: put the source under the screen (`<p class="src">`) and the full reference in `90-sources.html` (`<template class="links">` holds URLs for the run sheet only; no clickable external links inside the show).

Deck-specific styling goes in `deck/deck.css` (use theme tokens: `var(--a1)`, `var(--head)`, `var(--p-ink)`…, never hard-coded brand colours). Custom behaviour goes in `deck/deck.js` as `DEMO.<id> = {enter, beat, leave, final}`; `final` must draw the end state for print mode.

Images: put files under `deck/` (for example `deck/img/`) and reference them relatively (`src="img/map.png"`); the build inlines them. Never hot-link.

## 3. Build and check (every time)

```bash
uv run -q --no-project python "$ENGINE/deck.py" build "<project>/deck"
uv run -q --no-project --with playwright python "$ENGINE/deck.py" qa "<project>/build/<title>.html" --out "<scratch>/qa" --all-beats
```

`build` fails on: duplicate ids, parts missing from `deck.json`, missing images or logos, undefined icons, network references, unfilled placeholders. It warns on missing titles or notes, sparkle icons, low contrast, and planned minutes over the slot.

`qa` opens the file the way the presenter will (file://), steps through every screen and beat, and reports text that is clipped, spills out of its card, runs off the stage or sinks into the footer area; console errors; network requests. It saves screenshots. **Look at the screenshots** of every screen you changed (Read the PNGs) — the checker cannot judge hierarchy, crowding or tone. Fix and rebuild until `issues on 0 screen-steps`.

For a quick overview use a contact sheet:

```bash
uv run -q --no-project --with playwright python "$ENGINE/deck.py" shots "<html>" --out "<scratch>/shots"
```

## 4. Deliver

```bash
uv run -q --no-project --with playwright python "$ENGINE/deck.py" modes "<project>/build/<title>.html"
uv run -q --no-project python "$ENGINE/deck.py" snapshot "<project>" --label "<short label>"
```

`modes` tests the session map, help, presenter window (opens, follows, drives the show), pop-up blocking, sources key, blackout, a Next-only pass from cover to close, print pages (exact 1920×1080, no overflow), and writes two PDFs next to the HTML: the one-page-per-screen backup and the A4 run sheet (timings, clicks per screen, notes, source links).

Tell the user: where the HTML and PDFs are; total planned minutes against the slot; number of screens and clicks; what was checked; and what was not (projector, the real laptop and display, extended-desktop presenter mode, native-speaker review of non-Arabic text).

## Presenter keys (put them in the hand-off)

Next: ← (RTL) or → (LTR), Space, Enter, Page Down · Back: the opposite arrow, Page Up · H session map · P presenter window (needs pop-ups allowed; drag it to the laptop screen) · S sources · F full screen · B black screen · Home first screen · `?` key help. The URL keeps the position (`#/<id>/<beat>`), so a refresh resumes where it was.
