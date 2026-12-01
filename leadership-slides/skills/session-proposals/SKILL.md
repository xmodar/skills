---
name: session-proposals
description: Turn an audience dossier into three or four distinct session concepts for senior leaders (talk, hands-on workshop, or hybrid), compare them, recommend one, and after the user picks, write the screen-by-screen outline and style plan that the build follows. Use after audience research and before building, or when the user asks "what could we present?", "give me options", "propose a workshop for the leaders", "plan the outline and presentation style (don't build yet)".
---

# Session proposals and outline

Input: `brief/00-request.md`, `brief/10-audience.md`, `brief/glossary.md`. Output: `brief/20-proposals.md`, then, after the user chooses, `brief/30-outline.md`. Read `../new-session/references/house-rules.md` first.

## 1. Proposals (`brief/20-proposals.md`)

Write three or four concepts that differ in *idea*, not just order. Good spreads: a story-led talk built on one running example; a "day in the leader's life" talk around leader-level uses; a hands-on workshop where each leader sets up an assistant and runs two or three use cases on their own device; a decision lab where the room weighs options for the host's real priorities.

For each concept:

- **Title** (in the deck's language) and a one-line promise ("what you will be able to do / decide after this").
- **Central question** asked at the start and answered by the closing line.
- **Format**: talk, workshop or hybrid; who has devices; tools needed; room setup.
- **Storyline**: 4 to 6 parts with minutes; what each part proves.
- **Signature moments**: the hook; 2 to 4 staged demos or simulators and what each shows; one room question at most for VIP rooms.
- **Why this audience**: the dossier evidence it rests on (cite sections).
- **What they leave with**: a decision, a set-up tool, a one-page summary, three questions.
- **Risks and Plan B**: live-demo failure, timing, sensitivities.
- **Look**: suggested theme (`deck.py themes` lists them) and branding notes.

Close with a comparison table (fit to audience, practicality, novelty, risk, preparation effort) and **one recommendation** with the reason. Present it to the user and **STOP**: building starts only after they pick or merge concepts.

## 2. Outline and style plan (`brief/30-outline.md`)

After the pick, write the plan the build will follow. The user must be able to approve it without reading any HTML.

1. **Header**: title, subtitle, duration, language, format, theme, presenter, host.
2. **Parts** (the top journey bar): 4 to 6 labels, short nouns (`deck.json` `parts`).
3. **Screen table**: one row per screen:

| # | id | part | title (as on screen) | minutes | beats | layout / component | demo or simulator | facts needed | notes for presenter |
|---|---|---|---|---|---|---|---|---|---|

   Layouts map to the engine's patterns (see `build-deck`): cover, statement, numbers, cards, chart, use-case map, split + app window (chat, dashboard, document, vault, mail, council, phone, browser, files, scheduler), room question, guided step (workshop), tool picker, use-case cards, checklist, cautions, three questions, sources (appendix), close.
4. **Running example**: if the talk follows one fictional scenario across demos, define it once (names clearly fictional, labelled «مثال توضيحي»).
5. **Interaction plan**: which beats reveal what; at most one or two room moments for senior rooms.
6. **Timing**: total planned minutes ≈ 85% of the slot; what to cut first.
7. **Style plan**: theme, background, accent use, iconography, how staged demos look, where host logos appear.
8. **Facts to verify**: every number or claim that will appear on screen, with its intended source.
9. **Deliverables**: HTML, backup PDF, run sheet; for workshops also the participant link or file and any handout.

Show the plan to the user and **STOP** for approval or edits. Then hand off to `brand-theme` (if branding is not settled) and `build-deck`.

## Formats in brief

- **Talk** (presenter-led; only the presenter has a machine): staged demos inside the file, beats that reveal step by step, presenter notes with what to say, do and cut. No live tools. 30 to 50 minutes typical.
- **Hands-on workshop** (participants have devices and an AI tool): a guided-workshop deck: narrator bubble, journey through Welcome → Your tool → Set-up → Use cases, step cards with copyable prompts beside app simulators. Use `app-simulators`. Plan for a second screen per participant, or a shared link they open on their laptop.
- **Hybrid**: a talk with one guided exercise; keep the exercise to one use case.
