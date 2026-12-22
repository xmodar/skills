# Design Kit

A Claude Code plugin with design skills for posts, pages, UIs, diagrams and PowerPoint, plus copy cleanup. Ask in plain language; the rules in `CLAUDE-rules.md` tell Claude which skill to load. Slides in HTML are in the `html-slides` plugin, deck planning in `plan-slides`, motion and video in `motion-video`.

## Skills

| Group | Skill | Use it for |
|---|---|---|
| Method | `design-before-after` | Turn an ordinary design into a professional one by arrangement alone. |
| Web and UI | `impeccable` | Design, critique, audit and polish a frontend. |
| | `design-taste-frontend` | Visual taste and asset library for pages and UIs. |
| | `web-design-guidelines` | Check UI code against web interface guidelines. |
| | `web-artifacts-builder` | Multi-component HTML artifacts (React, Tailwind). |
| | `unslop-anything` | Remove the template look from UIs. |
| Writing | `humanizer` | Clean AI phrasing out of Arabic or English text. |
| | `unslop` | Remove AI "slop" from prose. |
| | `media-review` | Draft and review news items, X posts and ad designs. |
| Visuals | `archify` | Interactive architecture and workflow diagrams. |
| | `visualize` | Interactive, voice-guided 3D visual explainers. |
| | `algorithmic-art` | Generative art with p5.js. |
| PowerPoint | `sdaia-pro-deck` | Decks on the SDAIA unified template, with icons and photos. |

## Routing rules

`CLAUDE-rules.md` is the rules block (Arabic) for this plugin, `html-slides`, `plan-slides` and `motion-video`. A plugin cannot edit `CLAUDE.md`, so to have Claude pick skills on its own, copy that block into `~/.claude/CLAUDE.md` (or a project's `CLAUDE.md`).

## Requirements

| Tool | Needed for |
|---|---|
| Python 3 with `python-pptx` and `Pillow` | `sdaia-pro-deck`. Install the Markazi Text fonts from `skills/sdaia-pro-deck/assets/fonts` by hand. |
| Node.js 22+ and Chrome | `impeccable`, `archify` and review screenshots. `visualize` needs Node 24+ and `npm install` in its folder on first use. |

```bash
claude --plugin-dir path/to/skills/design-kit
```
