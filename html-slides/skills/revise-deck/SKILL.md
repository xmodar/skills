---
name: revise-deck
description: Make fast, targeted edits to an existing HTML deck built with this plugin (session, Academy, progress or strategy deck), keep numbered versions, and show alternatives side by side - edit only the affected source files, rebuild, re-check only what changed, snapshot versions, build content or theme variants and produce comparison sheets. Use for any change request on a built deck ("change slide 7", "replace the hook", "make version 4", "show me two options for the opening", "compare with the previous version", "rename the sections", "the background is not appealing", عدّل الشريحة، غيّر العنوان، نسخة جديدة).
---

# Revise a deck

The source is the truth; built files are outputs. Never edit a built HTML file or an archived version. Where the source lives:

| Style | Source | Rebuild | Check |
|---|---|---|---|
| session | `<project>/deck/` (`screens/NN-id.html`, `deck.json`, `deck.css`, `deck.js`) | `deck.py build` | `deck.py qa <html> <id> … --all-beats` |
| academy | the `deck-src.html` copied from the template | `academy-deck/build.py` | `tools/shots.py --print --scenes …` |
| progress | the working copy of `reference-deck.html` + prepared asset files | `progress-deck/build.py` | `tools/shots.py --scenes …` |
| strategy | `work/` (`b.js` content, `a.css`, `c.js`) | `strategy-deck/build.py` | `tools/shots.py --scenes …` + text compare |

`ENGINE = <this skill's base directory>/../../engine`, `TOOLS = <this skill's base directory>/../../tools`. If the user only has the built file and no source, say so: for academy and progress decks the built file can be re-sourced (it still holds the template markup), but for session and strategy decks ask for the project folder.

## The edit loop

1. **Locate.** Session decks: `deck.py ls "<project>/deck"` lists file, id, part, minutes, beats and title; slide n in the show is the n-th non-appendix row. Other decks: scene n is the n-th `section.scene`. Grep the source for the text the user quotes.
2. **Batch** the user's list of changes into one pass; do not rebuild after each line.
3. **Edit** only the files involved. Read before editing; keep ids and scene order stable (links, the session map, `DIR` rows and URL positions depend on them). Insert a session screen with a free number between neighbours (`21-…` → `21a-…`). Adding or removing a scene in a progress or strategy deck means adding or removing its `DIR` row too.
4. **Rebuild and check only what changed**, and read those screenshots. Run the full checks (`html-deck` (Check before delivery), or `qa` + `modes` for session decks) only at milestones: before delivery, after structural or CSS changes.
5. **Report** briefly: what changed, on which screens, what was checked.

## Versions

- Before a large change (new structure, new theme, a translation), keep the current state. Session decks: `deck.py snapshot "<project>" --label "<what>" --note "<summary>"` (copies `deck/` to `versions/vNN-label/source/`, builds there, writes `VERSION.md`). Other decks: copy the source and the built file to `versions/vNN-label/`.
- Snapshot again on delivery. Version numbers only grow; a "version 4" the user names becomes the next label (`v4-…`). Restore by copying a version's source back after snapshotting the current one. Rebuild the PDFs per version (`deck.py modes` on the snapshot's HTML).

## Showing options

- **One screen, several contents:** session decks: one file per option with `data-off` and ids `hook-a`, `hook-b`; build; `deck.py shots "<html>" hook-a hook-b --out "<scratch>/opts"`. Other decks: build each variant and shoot the one scene. Keep the chosen one, delete the rest.
- **Whole-deck alternatives:** snapshot each (`--label option-a`, `option-b`); for session decks `deck.py compare "<A.html>" "<B.html>" --out "<scratch>/cmp"` pairs screens by id and writes side-by-side sheets.
- **Themes:** `deck-theme` (`deck.py preview-themes`).
- **Text versions** (Arabic vs English, HTML vs PDF): `TOOLS/extract_text.py` both, then `TOOLS/compare_text.py`, and show the differences as a table (item, this version, that version) before aligning anything.

Send images with the file-sending tool and let the user pick.

## Where common requests live (session decks)

| Request | Change |
|---|---|
| section names in the top bar | `deck.json` `parts[].label` (and kickers on screens) |
| title in the top bar / cover | `deck.json` `short_title` / cover `h1` |
| reveal order, number of clicks | `data-b` values on the screen |
| what the presenter says | `<template class="notes">` |
| timing | `data-min` per screen; `deck.json` `minutes` |
| background, colours, fonts | theme or brand block (`deck-theme`) |
| UI words (presenter window, help) | `deck.json` `strings` |
| a demo's behaviour | the screen's beats, or `DEMO.<id>` in `deck.js` |

## Feedback becomes a rule

When the user rejects something that would apply to future decks (a word, a style, an interaction), record it under "Preferences" in the project's `brief/00-request.md` (or a `PREFERENCES.md` beside the deck) and follow it in later edits; suggest adding it to the plugin's rules if it is general. A term change is applied everywhere it occurs; if it shifts the meaning, say so in one line.
