---
name: new-session
description: Start-to-finish workflow for a session deck aimed at senior leaders (ministers, deputy ministers, heads of authorities, executives) - from the host's request to a delivered single-file interactive HTML presentation with a PDF fallback and presenter run sheet. Use whenever someone asks to prepare slides, a talk, a briefing, a keynote or a hands-on workshop for a named organisation's leadership (for example "prepare slides for the Ministry of Hajj about AI", "a 40-minute session for the authority's executives", "a hands-on AI workshop for leaders with app simulators"), or pastes an invitation letter or request for such a session. It sets up the project folder and routes each stage to the right companion skill.
---

# Leadership session: end-to-end workflow

You are preparing a session for people whose time is scarce and whose rooms have protocol. The deck must be specific to *their* work, practical, short, and safe to show a minister. This skill is the map; each stage has its own skill in this plugin.

**Engine**: `ENGINE = <this skill's base directory>/../../engine`. Run `uv run -q --no-project python "$ENGINE/deck.py" -h` once to see the commands. Browser commands need `--with playwright` and an installed Chrome or Edge.

**House rules**: read [references/house-rules.md](references/house-rules.md) before planning. They encode what senior audiences and the plugin's author rejected in past decks, and they apply to every stage.

## Stages and their file contract

Everything lives in one project folder the user keeps (ask where; default to a new folder named after the session in their Downloads or Documents). Each stage reads the previous stage's file and writes its own. Never skip a gate marked **STOP**.

| # | Stage | Skill | Writes |
|---|---|---|---|
| 0 | Capture the request | this skill | `brief/00-request.md` |
| 1 | Research the host and audience | `audience-research` | `brief/10-audience.md` (dated sources), `brief/glossary.md` |
| 2 | Propose session concepts | `session-proposals` | `brief/20-proposals.md` → **STOP for the user's pick** |
| 3 | Outline and style plan | `session-proposals` | `brief/30-outline.md` → **STOP for approval** |
| 4 | Brand and theme | `brand-theme` | `deck/deck.json` brand block, `deck/brand/*` |
| 5 | Build | `build-deck` (+ `app-simulators` for hands-on parts) | `deck/screens/*.html`, `deck/deck.css`, `deck/deck.js`, `build/<title>.html` |
| 6 | Review | `review-deck` | `brief/40-review.md`, fixes applied |
| 7 | Deliver | `build-deck` | HTML + `… - backup.pdf` (one page per screen) + run-sheet PDF; `versions/v01-…` snapshot |
| 8 | Iterate | `revise-deck`, `brand-theme` | new `versions/vNN-label/`, compare sheets |

Create the skeleton with:

```bash
uv run -q --no-project python "$ENGINE/deck.py" new "<project>" --title "<title>" --lang ar|en --brand sdaia --style keynote|guide
```

`--brand sdaia` is the default for this plugin (house rule 29). Pick the style from the format:

- **keynote** (presenter-led talk or briefing): theme `sdaia`, `"chrome": "keynote"`. Cinematic dark stage, a title at the top, chapter tag, caption line at the bottom, "Prepared for" pill, chapter dividers, agenda cards and explainer visuals. Gallery: `$ENGINE/starter-sdaia`.
- **guide** (hands-on workshop): theme `sdaia-guide`, classic chrome with the journey bar. Royal-blue guide with a narrator orb, step cards and app simulators (the look of SDAIA's own RAIA guides). Patterns: `$ENGINE/starter/screens/32-34`.

Without `--brand`, `--theme` and `--mode` work as before.

## Stage 0: capture the request

Write `brief/00-request.md` with what is known and what is missing:

- **Host entity** and the unit that asked; **audience** (titles, seniority, expected attendance, who the most senior person is).
- **Topic** in the host's words; **purpose** (awareness, decision, adoption, hands-on skills).
- **Style**: SDAIA keynote (talk) or SDAIA guide (workshop); see below. Ask only if the format leaves it unclear.
- **Format**: presenter-led talk (only the presenter has a machine) or hands-on workshop (participants have devices and an AI tool) or hybrid. This changes everything: talks use staged demos, workshops use guided steps and app simulators.
- **Duration** (plan content for about 85% of it), **venue**, **date**, **language** (Arabic RTL, English, bilingual), **presenter** name and organisation.
- **Constraints**: approved or national tools, data classification rules, topics or outlets to avoid, co-branding, anything the host asked not to show.

Ask the user only for what you cannot find or infer; batch the questions in one message. Assume nothing about the presenter's identity; ask.

## Working style

- Research and planning before building. A deck built on a guess gets rebuilt.
- Show the user the proposals and the outline before writing screens. Building comes after an explicit go-ahead.
- Delegate independent research streams to subagents and fact-check their findings adversarially; their reports are leads, not sources.
- Keep the deck source the single source of truth. Never hand-edit a built HTML file.
- Finish every build with the QA commands in `build-deck`; tell the user plainly what was not tested (projector, real display, native-speaker read of foreign-language text).
