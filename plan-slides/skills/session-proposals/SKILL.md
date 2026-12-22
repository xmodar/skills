---
name: session-proposals
description: Turn an audience dossier into three or four distinct session concepts for senior leaders (talk, hands-on workshop, or hybrid), compare them, recommend one, and after the user picks, write the screen-by-screen outline and style plan that the build follows. Use after audience research and before building, or when the user asks "what could we present?", "give me options", "propose a workshop for the leaders", "plan the outline and presentation style (don't build yet)".
---

# Session proposals and outline

Input: `brief/00-request.md`, `brief/10-audience.md`, `brief/glossary.md`. Output: `brief/20-proposals.md`, then, after the user chooses, `brief/30-outline.md`. Read `../plan-session/references/house-rules.md` first.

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
- **Look**: suggested deck style and theme (the `html-slides` plugin's `html-deck` lists them) and branding notes.

Close with a comparison table (fit to audience, practicality, novelty, risk, preparation effort) and **one recommendation** with the reason. Present it to the user and **STOP**: building starts only after they pick or merge concepts.

## 2. Outline and style plan (`brief/30-outline.md`)

After the pick, write the plan the build will follow, using [references/outline.md](references/outline.md): header, parts, a screen table (id, title, minutes, beats, layout, demo, facts, notes), running example, interaction plan, timing, style plan, facts to verify, deliverables. The user must be able to approve it without reading any HTML. Show it and **STOP** for approval or edits; then hand off to the builder (`html-slides:session-deck`, or the style `html-slides:html-deck` picks) and, if wanted, `talk-script`.

## Formats in brief

- **Talk** (presenter-led; only the presenter has a machine): staged demos inside the file, beats that reveal step by step, presenter notes with what to say, do and cut. No live tools. 30 to 50 minutes typical.
- **Hands-on workshop** (participants have devices and an AI tool): a guided-workshop deck: narrator bubble, journey through Welcome → Your tool → Set-up → Use cases, step cards with copyable prompts beside app simulators. Built with `html-slides:app-simulators`. Plan for a second screen per participant, or a shared link they open on their laptop.
- **Hybrid**: a talk with one guided exercise; keep the exercise to one use case.
