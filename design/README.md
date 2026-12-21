# Design

A Claude Code plugin that bundles the design pack (حزمة التصميم): 26 skills that make Claude design posts, decks and video in a consistent, tested way. Ask in plain language; the rules in `CLAUDE-rules.md` tell Claude which skill to load.

## Skills

| Group | Skill | Use it for |
|---|---|---|
| Method | `design-before-after` | Turn an ordinary design into a professional one by arrangement alone (one hero, clear split, one alignment line, size hierarchy, grouping). |
| | `humanizer` | Clean AI phrasing out of Arabic or English text. |
| | `media-review` | Draft and review news items, X posts and ad designs. |
| | `impeccable` | Design, critique, audit and polish a frontend. |
| | `design-taste-frontend` | Ready visual taste and asset library for pages and UIs. |
| | `web-design-guidelines` | Check UI code against web interface guidelines. |
| | `unslop`, `unslop-anything` | Remove AI "slop" from prose, and template look from UIs. |
| Decks | `sdaia-deck-style` | Content and visual rules for executive Arabic decks. |
| | `sdaia-pro-deck` | PowerPoint on the SDAIA unified template, with icons and photos (no signature). |
| | `cinematic-progress-deck` | Cinematic HTML deck for progress updates. |
| | `cinematic-strategy-deck` | Cinematic HTML deck for strategies and benchmarks. |
| | `exec-presentations` | Deck storyline and meeting script. |
| | `sdaia-event-photos` | Library of real photos from SDAIA events. |
| Motion and video | `motion-graphics-styles` | Pick one of nine motion styles and write its production prompt; load first for any video. |
| | `motion-director` | Production pipeline from idea to frame-by-frame review. |
| | `motion-ui` | Purposeful motion inside lessons and HTML decks. |
| | `hyperframes`, `hyperframes-cli` | HTML rendered to video. |
| | `bang-motion` | Browser motion graphics and explainers. |
| | `stageshow` | Faux product UI, still or animated with a cursor. |
| Extra tools | `archify` | Interactive architecture and workflow diagrams. |
| | `visualize` | Interactive, voice-guided 3D visual explainers. |
| | `reanimate` | Clone a section or animation from a site or recording. |
| | `algorithmic-art` | Generative art with p5.js. |
| | `web-artifacts-builder` | Multi-component HTML artifacts (React, Tailwind). |

## Routing rules

`CLAUDE-rules.md` is the pack's rules block (Arabic). A plugin cannot edit `CLAUDE.md`, so to have Claude pick skills on its own, copy that block into `~/.claude/CLAUDE.md` (or a project's `CLAUDE.md`). Its "continuous learning" lines point at `~/.claude/skills/...`; with the plugin, those files live under this plugin's `skills/` folder instead.

## Requirements

| Tool | Needed for |
|---|---|
| Python 3 with `python-pptx` and `Pillow` | PowerPoint decks (`sdaia-pro-deck`). Install the Markazi Text fonts from `skills/sdaia-pro-deck/assets/fonts` by hand. |
| Node.js 22+ and Chrome | Web and video tools and review screenshots (`impeccable`, `stageshow`, `archify`, `hyperframes`). `visualize` needs Node 24+ and `npm install` in its folder on first use. |
| ffmpeg, Bun | Optional: MP4 export, and `reanimate` (run its `scripts/setup.sh` on first use). |

Set up the optional tools the first time a skill needs them. The pack was tested on macOS.
