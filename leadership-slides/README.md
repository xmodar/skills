# Leadership Slides

A Claude Code plugin for preparing sessions for senior leaders: research the host organisation and its audience, propose session concepts, and build a single, offline, interactive HTML deck — a presenter-led talk with staged demos, or a hands-on workshop with app simulators — then edit, version, theme and brand it.

Example: *"Prepare a 40-minute session on AI for the leadership of a ministry"* → audience dossier with dated sources → three or four proposals → approved outline → branded deck with presenter window, PDF backup and printed run sheet.

## Skills

| Skill | Use it for |
|---|---|
| `new-session` | The end-to-end workflow and the project's file contract; start here. Includes the house rules for senior audiences. |
| `audience-research` | Mandate, structure, programmes, recent activity, AI maturity, pains, interests and protocol, as a sourced dossier and glossary. |
| `session-proposals` | Distinct concepts with a recommendation, then the screen-by-screen outline and style plan (stops for the user's choice). |
| `build-deck` | Writing screens with the engine, building, layout checks, PDF backup and run sheet. |
| `app-simulators` | Guided workshop steps and illustrated app windows: narrator, tool picker, step cards with copyable prompts, hotspots. |
| `review-deck` | Fact-check, language audit (native Arabic or English), protocol, timing and accessibility review. |
| `revise-deck` | Fast targeted edits, numbered versions, alternatives and side-by-side comparisons. |
| `brand-theme` | Host logos, colours and fonts mapped onto themes, contrast checks, theme previews. |

## The engine

`engine/deck.py` assembles a deck folder (`deck.json`, `screens/*.html`, optional `deck.css`, `deck.js`, `brand/`) into one self-contained HTML file: fixed 1920×1080 stage scaled to any screen, step-by-step reveals, a part journey with sub-steps, always-visible slide numbers, session map (H), presenter window with notes and a pace timer (P), sources (S), black screen (B), print mode for a one-page-per-screen PDF, and an A4 run sheet. Arabic decks are right-to-left, with the left arrow moving forward.

```bash
ENGINE=leadership-slides/engine
uv run -q --no-project python $ENGINE/deck.py new my-session --title "..." --lang ar --theme midnight
uv run -q --no-project python $ENGINE/deck.py build my-session/deck
uv run -q --no-project --with playwright python $ENGINE/deck.py qa "my-session/build/<title>.html" --all-beats
uv run -q --no-project --with playwright python $ENGINE/deck.py modes "my-session/build/<title>.html"
```

Other commands: `ls`, `text` (screen text and notes for review), `snapshot` (versions), `compare` (two versions side by side), `shots` (contact sheet), `preview-themes`, `themes`, `palette` (colours in a logo or stylesheet), `contrast`.

Themes: `midnight`, `royal`, `ivory`, `emerald`, `graphite`. Build `engine/starter` to see every layout and simulator pattern.

Requirements: [uv](https://docs.astral.sh/uv/) (Python is fetched automatically) and, for the checks and PDFs, an installed Chrome or Edge (used through Playwright).

## Using the plugin

Load it for one session from a local checkout:

```bash
claude --plugin-dir path/to/skills/leadership-slides
```

Fonts: IBM Plex Sans Arabic and Markazi Text are embedded under the SIL Open Font License (see `engine/fonts/OFL.txt`). The plugin ships no organisation's logo; each deck brings its host's branding.
