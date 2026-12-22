---
name: plan-session
description: Start-to-finish plan for a deck, talk, briefing, keynote or hands-on workshop aimed at senior leaders or an executive meeting - capture the request, research the host and audience, propose concepts, approve an outline, write the talk script, then hand off to the deck builder and review the result. Use whenever someone asks to prepare a session, slides or a workshop for a named organisation's leadership ("prepare slides for the Ministry of Hajj about AI", "a 40-minute session for the authority's executives"), pastes an invitation or request letter, or asks what to present before any slide is built. It sets up the project folder and routes each stage to the right skill.
---

# Plan a session

You are preparing for people whose time is scarce and whose rooms have protocol. The deck must be specific to *their* work, practical, short and safe to show a minister. This skill is the map. Read [references/house-rules.md](references/house-rules.md) before planning; it applies to every stage.

## Stages and their files

Everything lives in one project folder the user keeps (ask where; default to a new folder named after the session in their Documents). Each stage reads the previous stage's file and writes its own. Never skip a **STOP**.

| # | Stage | Skill | Writes |
|---|---|---|---|
| 0 | Capture the request | this skill | `brief/00-request.md` |
| 1 | Research host and audience | `audience-research` | `brief/10-audience.md`, `brief/glossary.md` |
| 2 | Propose concepts | `session-proposals` | `brief/20-proposals.md` → **STOP for the user's pick** |
| 3 | Outline and style plan | `session-proposals` | `brief/30-outline.md` → **STOP for approval** |
| 4 | Talk script (if wanted) | `talk-script` | `brief/35-script.md` |
| 5 | Build | `html-slides` plugin: `session-deck` (+ `app-simulators`, `deck-theme`), or another style via `html-deck`; PowerPoint via `design-kit:sdaia-pro-deck` | deck source and built files |
| 6 | Review | `review-content` | `brief/40-review.md`, fixes applied |
| 7 | Iterate | `html-slides:revise-deck` | new versions |

Scale it to the request: an internal status deck may need only stage 0, a short outline and the build; a ministerial session needs all of it.

## Stage 0: capture the request

Write `brief/00-request.md` with what is known and what is missing:

- **Host** and the unit that asked; **audience** (titles, seniority, expected attendance, the most senior person).
- **Topic** in the host's words; **purpose** (awareness, decision, adoption, hands-on skills).
- **Format**: presenter-led talk (only the presenter has a machine: staged demos), hands-on workshop (participants have devices and a tool: guided steps and app simulators), or hybrid. This changes everything.
- **Duration** (plan content for ≈ 85% of it), venue, date, **language** (Arabic RTL, English, bilingual), **presenter** name and organisation (ask; assume nothing).
- **Constraints**: approved or national tools, data classification, topics or outlets to avoid, co-branding, anything the host asked not to show.
- **Preferences**: rules the user gives along the way (add them as they come).

Ask only for what you cannot find or infer, in one batched message.

## Working style

- Research and planning before building: a deck built on a guess gets rebuilt. Building starts only after the outline is approved.
- Split large research into independent streams (subagents when the user allows it) and fact-check their findings adversarially; their reports are leads, not sources.
- Keep the deck source the single source of truth; never hand-edit a built file.
- Finish with the builder's checks and say plainly what was not tested (projector, the real display, a native-speaker read of foreign-language text).
