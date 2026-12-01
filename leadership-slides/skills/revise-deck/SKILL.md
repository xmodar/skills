---
name: revise-deck
description: Make fast, targeted edits to an existing leadership HTML deck built with this plugin, keep numbered versions, and show alternatives side by side - edit only the affected screen files, rebuild, re-check only what changed, snapshot versions, build theme or content variants, and produce comparison sheets. Use for any change request on a built deck ("change slide 7", "replace the hook", "make version 4", "show me two options for the opening", "compare with the previous version", "rename the sections", "remove the hover buttons", "the background is not appealing").
---

# Revise a deck efficiently

`ENGINE = <this skill's base directory>/../../engine`. The source of truth is `<project>/deck/`; built files in `build/` and `versions/` are outputs. Never edit a built HTML file or anything inside `versions/`.

## The edit loop (keep it small)

1. **Locate**: `uv run -q --no-project python "$ENGINE/deck.py" ls "<project>/deck"` lists file, id, part, minutes, beats and title for every screen; slide number n in the show is the n-th non-appendix row. Grep the screens for the text the user quotes.
2. **Edit** only the files involved (`deck/screens/NN-id.html`, `deck/deck.json`, `deck/deck.css`, `deck/deck.js`). Read the file before editing; keep ids stable (links, hub, presenter window and the URL position depend on them). To insert a screen, use a free number between neighbours (`21-…` → `21a-…` also sorts correctly).
3. **Build**: `deck.py build "<project>/deck"`.
4. **Check only what changed**: `deck.py qa "<html>" <id> <id> --out "<scratch>/qa" --all-beats`; read those screenshots. Run the full `qa` and `modes` only at milestones (before delivery, after structural or CSS changes).
5. **Report** briefly: what changed, on which screens, and what was checked.

Batch the user's list of changes into one pass; do not rebuild after each line.

## Versions

- Before a large change ("big overhaul", new structure, new theme), snapshot the current state: `deck.py snapshot "<project>" --label "<what this version is>" --note "<summary of changes>"`. It copies `deck/` to `versions/vNN-label/source/`, builds the HTML there and writes `VERSION.md`.
- Snapshot again when delivering. Version numbers only grow; a "version 4" the user names maps to the next snapshot label (`--label v4-…`).
- To restore an older version, copy its `source/` back over `deck/` (after snapshotting the current one).
- Keep the PDFs per version: run `deck.py modes` on the snapshot's HTML.

## Showing options

- **Content alternatives** for one screen: write each option as its own screen file with `data-off` and ids like `hook-a`, `hook-b`; build; show them with `deck.py shots "<html>" hook-a hook-b --out "<scratch>/opts"` and send the contact sheet. Keep the chosen one on the path (remove `data-off`), delete the rest.
- **Whole-deck alternatives**: snapshot each (`--label option-a`, `--label option-b`) and compare:

```bash
uv run -q --no-project --with playwright python "$ENGINE/deck.py" compare "<versions/vA/x.html>" "<versions/vB/x.html>" --out "<scratch>/cmp"
```

  `compare` pairs screens by id (A left, B right), lists screens only in one version, and writes `compare-NN.png` sheets.
- **Theme alternatives**: see `brand-theme` (`deck.py preview-themes`).

Send images with the file-sending tool rather than describing them, and let the user pick.

## Common requests and where they live

| Request | Change |
|---|---|
| section names in the top bar | `deck.json` `parts[].label` (and kickers on screens) |
| title in the top bar / cover | `deck.json` `short_title` / cover screen `h1` |
| reveal order, number of clicks | `data-b` values on the screen |
| what the presenter says | `<template class="notes">` |
| timing | `data-min` per screen; `deck.json` `minutes` for the slot |
| background, colours, fonts | theme or brand block (`brand-theme`) |
| UI words (presenter window, help) | `deck.json` `strings` |
| keyboard direction | follows `lang`/`dir` in `deck.json` automatically |
| a demo's behaviour | the screen's beats, or `DEMO.<id>` in `deck.js` |

## Feedback becomes a rule

When the user rejects something that would apply to future decks (a word, a style, an interaction), add it to the project's `brief/00-request.md` under "Preferences" and follow it in later edits; suggest adding it to the house rules if it is general.
