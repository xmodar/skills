# Plan Slides

A Claude Code plugin for everything that happens before and around building a deck for senior leaders or an executive meeting: the request, the research, the concepts, the outline, the script and the content review. It is format-neutral; build with the `html-slides` plugin or any PowerPoint skill.

Example: *"Prepare a 40-minute session on AI for the leadership of a ministry"* → request brief → audience dossier with dated sources → three or four proposals → approved outline → script → deck (html-slides) → content review.

## Skills

| Skill | Use it for |
|---|---|
| `plan-session` | The end-to-end map and the project's file contract; start here. Holds the house rules for senior audiences. |
| `audience-research` | Mandate, structure, programmes, recent activity, AI maturity, pains, interests and protocol, as a sourced dossier and glossary. |
| `session-proposals` | Distinct concepts with a recommendation, then the screen-by-screen outline and style plan (stops for the user's choice). |
| `talk-script` | Slide-by-slide script or talking points: narration, transitions, examples, likely questions, what to cut. |
| `review-content` | Fact-check, language audit (native Arabic or English), protocol, story and timing; fixes applied to the source. |

```bash
claude --plugin-dir path/to/skills/plan-slides
```
