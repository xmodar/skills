# Screen authoring reference

The engine assembles `deck/screens/*.html` (in file-name order) into `#screens` of a fixed 1920×1080 stage. The top bar (orb + short title, part journey, host logos) is 104 px tall; a screen with `data-step` also shows a sub-step rail and starts at 190 px. Keep content above y ≈ 984 px (the footer zone holds the source line, slide number and progress bar).

Starter screens live in `ENGINE/starter/screens/` (Arabic) and `ENGINE/starter/skeleton-en/` (English skeleton). Build the starter to see every pattern:

```bash
uv run -q --no-project python "$ENGINE/deck.py" build "$ENGINE/starter" --out "<scratch>/gallery.html"
```

Patterns: talk and workshop layouts in [layouts.md](layouts.md); SDAIA keynote components in [keynote.md](keynote.md). Read only the one your deck uses.

## Screen element

```html
<section class="screen [full] [nobar]" id="s-ID" data-part="PART" data-title="Title for map, presenter, run sheet"
         data-min="2" [data-step="1" data-step-label="Short label"] [data-beats="N"] [data-off] [data-nohub]>
  …content…
  <template class="notes"><p class="say">…</p><p class="do">…</p><p class="cut">…</p></template>
</section>
```

- `data-part`: one of the `parts` ids in `deck.json`, or `open` (before the first part) or `extra` (appendix).
- `full`: edge-to-edge (cover). `nobar`: hides the top bar on that screen.
- `data-off`: appendix screen, off the Next path (reach it by key or `data-jump`); `Esc` returns.
- `data-nohub`: hidden from the session map.
- `data-beats`: force a number of steps when the beats are driven by `deck.js`.

## Beats and effects

| Attribute | Effect |
|---|---|
| `data-b="n"` | hidden until step n, then stays (add class `fade` for no slide-up, `pop` for scale-in) |
| `data-bo="n"` | visible only at step n (`data-keep` keeps it in print) |
| `data-until="n"` | with `data-b`: disappears at step n |
| `data-type="60"` | typewriter, word by word (ms per word), `data-delay` before start |
| `data-count="72"` | counter; `data-from`, `data-dur`, `data-dec`, `data-pre`, `data-suf`, `data-sep`, `data-fmt="clock"` |
| `.choice[data-reveal="n"]` | room question: options open on click, or all at step n; mark the good answer `.opt.best` |
| `data-jump="id"` (`data-beat`) | clickable: jump to a screen |
| `data-act="next|prev"` | clickable: same as the keys (used inside step cards) |

The screen element also gets `at-1 … at-N` classes as steps advance, for CSS-only choreography (`.screen.at-2 .x{…}`).

## Placeholders

In screens: `{{TITLE}}`, `{{PRESENTER}}`, `{{HOST}}`, `{{DATE}}`, `{{LOGOS}}` (from `deck.json`). Images with relative `src` are inlined at build.

## Icons

`<svg class="ico"><use href="#i-NAME"/></svg>`. Names: news tv mic event radar shield megaphone scale sun people plane podium alert lock layers chip db model app cap check x arrow-l arrow-r next prev clock user globe lang search doc play link eye trend idea flag chat hand map inbox tag question copy send plus folder mail phone chart settings bell graph attach menu target bolt refresh edit home video image quote calendar monitor download building route. `next`/`prev` point the right way for the deck's direction. Add new ones to `ENGINE/core/icons.svg` only if none fits; never add sparkles.

## Theme tokens (for deck.css)

Keynote extras: `--kn-grad` (gradient for emphasis, rules and progress), `--kn-glow` (glow colour). Stage: `--bg-0 --bg-1 --bg-2 --ink --ink-2 --ink-3 --head --glass --glass-2 --line --surface --scrim --shadow`. Accents: `--a1 --a1b` (call-to-action gradient) `--a1-ink`, `--a2` (positive) `--a2-ink`, `--a3` (info), `--a4` (primary) `--a4-ink`, `--a5`, `--bad`. Fonts: `--font-body --font-head`. Motion: `--ease`. Use `color-mix(in srgb, var(--a1) 20%, transparent)` for tints.

## Demo hooks (deck.js)

`deck.js` is inserted inside the engine's closure, so it can use `DEMO`, `$`, `$$`, `el`, `use`, `fmt`, `S` (UI strings) and `CFG` (deck config):

```js
DEMO.spread = {
  enter: function (scr, forward) { /* screen became active */ },
  beat: function (scr, b, prev, instant) { /* step changed; instant = jumped or went back */ },
  leave: function (scr) { /* stop timers */ },
  final: function (scr) { /* print mode: draw the end state */ }
};
```

Prefer pure HTML + beats; use hooks only for things CSS cannot do (canvas, SVG drawn from data, timers).
