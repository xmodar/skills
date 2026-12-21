---
name: app-simulators
description: Design and build illustrated app interfaces ("simulators") and guided steps for hands-on leadership workshops - a narrator bubble, a journey from welcome to tool set-up to use cases, step cards with copyable prompts, and mock app windows (chat assistant, projects, model picker, documents, dashboards, linked-notes vault, mail, phone, browser, scheduler, files, expert council) with clickable hotspots - so leaders can follow along on their own device. Also use for staged demos in presenter-led talks that need a realistic app screen. Use when a session is hands-on, when the user mentions simulators, app interface mock-ups, "show what they will see in the tool", step-by-step set-up guides, or copy-paste prompts for participants.
---

# App simulators and guided workshops

A simulator is an **illustration** of an app, drawn in HTML inside the deck, never a screenshot and never a live embed. It shows a leader where to click and what they should expect to see, while the real tool runs on their second screen or in another window. The engine's kit is in `ENGINE/core/sims.css` (`ENGINE = <this skill's base directory>/../../engine`); patterns are in `ENGINE/starter/screens/32-tools.html`, `33-guide.html`, `34-usecases.html`, and the app windows in `21`–`24`, `30`, `31`.

## Look

SDAIA workshops use `deck.py new … --brand sdaia --style guide`: theme `sdaia-guide` (royal blue, amber and teal beams, amber buttons, serif headings, glowing guide orb), the SDAIA logo at the top end, and the journey bar. This is the look of SDAIA's own RAIA hands-on guides; keep its structure (welcome with the orb and a typed greeting, a programme briefing, tool picker, set-up steps, use-case cards with level and time, then guided steps with an illustration on one side and the step card with a prompt on the other).

## Workshop journey

Use the deck's `parts` as the journey (4 to 5 parts), for example:

1. **Welcome**: narrator bubble greets the room, states what everyone will have by the end; how the two screens work.
2. **Your tool**: tool picker (`.tool-grid`); the host-approved or national tool first, marked ready; others shown as later or omitted. Never rank tools.
3. **Set-up**: 4 to 6 guided steps (sub-steps rail via `data-step`): take a first look, choose the model or mode, let the assistant interview you, save your profile or instructions, try a first task. End with a checklist screen ("ready").
4. **Use cases**: cards with level (1–3) and time (`.uc-grid`), each opening its own sequence of 4 to 6 guided steps. Typical leader cases: convene an expert council on a real question; prepare an official visit; a morning brief; a personal dashboard of the unit's KPIs; an institutional "second brain" of documents and decisions.
5. **Wrap-up**: what they set up, what to try this week, data rules.

## Anatomy of a guided step (`.guide`)

- **Step card** (`.step-card`): meta line (step x of y · about n min), title as an action ("Let the assistant interview you"), 2 to 4 numbered instructions (`.sc-list`), optional choice list (`.qpick`), a **prompt box** (`.prompt` with `.copy` button and `pre.pr-text`) and Back / Next buttons (`data-act`). The copy button works offline (clipboard with a fallback).
- **Illustration** (`.g-sim`): the illustration label (`<span class="illus-tag" data-tool="TOOL NAME"></span>` fills itself from the UI strings), an "explored n of m" counter (`<span class="explored" data-explored></span>`), the app window, and the disclaimer (`<span class="illus-foot"></span>`).
- **Hotspots** (`<button class="spot" style="--x:22%;--y:26%"><span class="tip"><b>LABEL</b>Explanation</span></button>`) placed over the parts of the window that matter; `--x` is measured from the inline start (the right edge in RTL). Add `flip` or `up` to move the tip. Three to five per screen.
- **Narrator** (`.narrator` with `canvas.orb` and `.n-bubble p[data-type]`): one or two sentences, speaking to the participant, telling them what to do now and why. Keep a single narrator voice across the deck; give it a neutral name or none.
- Use `.guide.steps-first` in RTL decks so the instructions come first in reading order.

## Building an app window

Compose from the kit rather than drawing from scratch:

```html
<div class="app">
  <div class="app-top"> menu icon · <span class="tabs"><span class="on">Chat</span><span>Projects</span></span> · window controls </div>
  <div class="app-row">
    <div class="app-side"> .brand · .nav-i (.on) · .sec · .me (avatar) </div>
    <div class="app-main"> .app-head (crumb + .tag "Example answers") · .chat-main ( .greet | .conv .msg.user/.msg.bot ) · .composer </div>
  </div>
  …spots…
</div>
```

Other bodies: `.dash` (KPIs, bars, sparkline, insights), `.doc` (suggestions, comments), `.vault` (tree, note with `[[links]]`, backlinks, graph), `.mail` (list, reading pane, AI draft), `.sched` (trigger, instructions, run history), `.files`, `.browser .url .page`, `.phone .scr .notif`, `.menu .mi` (model picker), `.council .persona` + `.agree`.

Reveal the conversation with beats so it plays as the presenter or participant advances: prompt typed into the composer (`.composer.focus .typed[data-type]`), then `.thinking`, then the answer (`data-type` on the answer text), then artefacts (`.artifact`) and citations (`.cite`).

## Accuracy and safety

- **Follow the real flow, not the real pixels.** Check the tool's current documentation for the steps (UIs change often); draw a generic window with the same structure and labels. No vendor logos, icons or trademarked look-alikes; name the tool in plain text only when the host requires that tool.
- **Every illustration says it is one** (illustration label + footer disclaimer), and example answers are tagged ("Example answers", «إجابات مثال»).
- **Prompts are tested.** Run every prompt you publish in the target tool (or ask the user to) before delivery; keep them short enough to fit the box, numbered, and in the participant's language. Prompts never ask participants to paste non-public data; add a reminder of the host's data rule on the first prompt screen.
- **Fictional people only** in example data (initials, generic roles); for expert councils based on real public figures, use only their published positions, tag each stance «موثّق» (documented) or «استنتاج» (inference), and say so in the notes.
- **Self-paced copy**: the same HTML works on each participant's laptop; in-card Next/Back buttons and the copy button make it usable without the presenter.

## Checks

Run `build` and `qa --all-beats` (see `build-deck`). Then click-test one guided step: hotspot opens its tip and updates the counter, the copy button changes to "copied", Next/Back in the card move the deck. Read the screenshots: the window must not look crowded at projector scale (body text ≥ 16 px inside windows, ≥ 20 px for anything the room must read).
