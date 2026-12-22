# Simulator kit: guided step anatomy and app windows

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
