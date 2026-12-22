# HTML Slides

A Claude Code plugin that builds presentations as **one self-contained, offline HTML file**, in Arabic (RTL) or English, then checks them by screenshots. Ask for "slides" or "a deck" in plain language; `html-deck` picks the style.

## Skills

| Skill | Use it for |
|---|---|
| `html-deck` | Entry point: picks the style; shared rules, QA and hand-off for every deck. |
| `session-deck` | Talks, keynotes and workshops for senior leaders (1920×1080 engine): reveals, presenter window, notes, PDF backup, run sheet. |
| `app-simulators` | Guided workshop steps and illustrated app windows with hotspots and copyable prompts. |
| `deck-theme` | Themes and host branding for session decks, with contrast checks and theme previews. |
| `academy-deck` | SDAIA Academy decks: journey, process stepper, RACI, roadmap, approvals. |
| `progress-deck` | Cinematic progress decks: entity dock with lamps, stage board, Gantt, readiness reveal. |
| `strategy-deck` | Cinematic strategy and benchmark decks: particle globe, flags, big numbers, decisions; translation and version compare. |
| `revise-deck` | Targeted edits, versions, alternatives and comparison sheets for any of the above. |
| `sdaia-branding` | SDAIA and Academy logos, palette, logo rules, and real SDAIA event photos. |

Planning (research, proposals, outline, script, content review) is in the companion plugin `plan-slides`.

## Layout

- `engine/`: the session-deck engine (`deck.py`, core CSS/JS, themes, starters, SDAIA brand kit).
- `tools/`: shared scripts: `shots.py` (scene screenshots), `assets.py` (embed logos, images, fonts, flags, pages), `extract_text.py`, `compare_text.py`.
- `skills/<name>/`: a short `SKILL.md`, plus `references/` read only when needed, and the style's template in `assets/`.

## Requirements

[uv](https://docs.astral.sh/uv/) (Python is fetched automatically); Chrome or Edge for the checks and PDFs (through Playwright); Node.js for `strategy-deck/deck_text.js`; npm and network only to add flags or Font Awesome.

```bash
claude --plugin-dir path/to/skills/html-slides
```

Fonts: IBM Plex Sans Arabic and Markazi Text are embedded under the SIL Open Font License (`engine/fonts/OFL.txt`). The plugin ships SDAIA's and SDAIA Academy's logos (the house brands); a host's logo is added per deck with the host's agreement.
