---
name: html-deck
description: Entry point for any HTML slide deck or presentation (عرض تقديمي، شرائح، عرض HTML، عرض سينمائي، عرض كأنه موقع). Picks the right deck style in this plugin (Academy, leadership session talk or workshop, cinematic progress, cinematic strategy) and holds the rules every HTML deck follows - on-screen content, Arabic RTL text, visuals, motion, keys, single offline file, and the visual QA pass before delivery. Use whenever the user asks for slides, a deck or a presentation without naming a file format, asks which deck style fits, builds a free-form HTML deck, or asks to check a deck before sending it. For PowerPoint use design-kit:sdaia-pro-deck (SDAIA template) or a PowerPoint skill.
---

# HTML decks

Every deck in this plugin is **one self-contained HTML file** on a fixed stage scaled to any screen, built from a template or engine (never from scratch), checked by screenshots, and delivered with a short note of what was assumed and what was not tested.

`TOOLS = <this skill's base directory>/../../tools` holds the shared scripts: `shots.py` (screenshot every scene), `assets.py` (embed logos, images, fonts, flags, pages), `extract_text.py` and `compare_text.py` (read a source deck, prove nothing was added or dropped). Run them with `uv run -q --no-project [--with playwright|pillow] python …`.

## 1. Pick the style

| The deck is… | Skill | Look |
|---|---|---|
| a talk, briefing or hands-on workshop for senior leaders of a named organisation, with presenter notes, a presenter window, a PDF backup and run sheet | `session-deck` (+ `app-simulators` for workshops, `deck-theme` for branding) | 1920×1080; SDAIA keynote (cinematic dark) or SDAIA guide (royal blue, narrator orb); five more themes |
| an SDAIA Academy deck: a programme, proposal or plan with phases, processes, RACI, roadmap, approvals | `academy-deck` | 1600×900 dark navy glass, Markazi Text, 3D Academy logo |
| progress of several entities (departments, programmes, teams) through stages | `progress-deck` | 1600×900 cinematic navy, entity dock with lamps, stage board, Gantt |
| a strategy, benchmark or executive briefing: big numbers, countries and flags, rankings, decisions; or an existing deck (HTML, PDF, English) to make cinematic or translate | `strategy-deck` | 1600×900 cinematic navy, particle globe, five transitions |
| none of these | this skill: borrow the closest template's engine and follow the rules below | |

Ask only if the content leaves the style unclear. Changes to an existing deck go to `revise-deck`. If the deck still needs research, a storyline, proposals or a talk script, do that first with the `plan-slides` plugin (`plan-session` is its entry point); a deck built on a guess gets rebuilt.

## 2. Rules

Read [references/rules.md](references/rules.md) before writing a deck. In short: headline points only, result-first titles; nothing invented (missing values `[__]`, official names as issued); every graphic explains its number; formal Arabic, Western digits, `<span class="ltr">` around codes and symbols; RTL reading order; one style per deck; text ≥ 15 px; no sparkle icons; official logos only (`sdaia-branding`), never another organisation's branding; badge staged demos; calm motion that respects reduced motion and print; keys follow reading direction.

## 3. Build rules

- Start from the style's template or engine; keep the deck **source** as the single source of truth and never hand-edit a built file.
- One offline file: fonts, images, logos and embedded pages inlined (`TOOLS/assets.py`); no CDN, no hot-linked image, no external script. Keep it under 15 MB (some hosts cap pages at 16 MB): gzip large embedded pages (`assets.py embed-html --gzip`) and resize images to ≤ 1920 px.
- Work in a scratch or project folder; never write over a file of the user's (check the name first) or over the source deck.

## 4. Check before delivery

Session decks use the engine's own checks (`deck.py qa` and `modes`, see `session-deck`). Every other deck:

```bash
uv run -q --no-project --with playwright python "$TOOLS/shots.py" deck.html "<scratch>/qa" --sizes 1600x900,1190x690
```

Read every PNG. Look for: text clipped or spilling out of cards, elements colliding with fixed chrome (docked logo, dock bar, pager), a stage that is not centred, wrong data (lamps, bars, a Gantt "today" column), and Arabic headings with cut descenders. The script also reports JavaScript errors and network requests; both must be empty. After an edit, re-shoot only the scenes that changed (`--scenes 3,7`).

Known layout and browser traps, with fixes: [references/traps.md](references/traps.md).

## 5. Hand-off

Deliver the HTML file (send it with the file-sending tool) and a short note: what it contains or what changed; every assumption and visual judgement that carries meaning (computed bar lengths, highlighted cells, a chosen flag or icon); missing values `[__]`; and what was **not** tested (Safari, Windows, touch, reduced motion, the real projector).
