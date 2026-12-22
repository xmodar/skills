# Motion and Video

A Claude Code plugin for motion graphics and video. Load `motion-graphics-styles` first for any video: it fixes the style before script, scenes, prompts or code. Routing rules for all design plugins are in `design-kit/CLAUDE-rules.md`.

## Skills

| Skill | Use it for |
|---|---|
| `motion-graphics-styles` | Pick one of nine motion styles and write its production prompt. |
| `motion-director` | Production pipeline from idea to frame-by-frame review. |
| `motion-ui` | Purposeful motion inside lessons and HTML decks. |
| `hyperframes`, `hyperframes-cli` | HTML rendered to video. |
| `bang-motion` | Browser motion graphics and explainers. |
| `stageshow` | Faux product UI, still or animated with a cursor. |
| `reanimate` | Clone a section or animation from a site or recording. |

## Requirements

Node.js 22+ and Chrome for rendering and review screenshots; ffmpeg for MP4 export; Bun for `reanimate` (run its `scripts/setup.sh` on first use).

```bash
claude --plugin-dir path/to/skills/motion-video
```
