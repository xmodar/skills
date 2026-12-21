# Screen authoring reference

The engine assembles `deck/screens/*.html` (in file-name order) into `#screens` of a fixed 1920×1080 stage. The top bar (orb + short title, part journey, host logos) is 104 px tall; a screen with `data-step` also shows a sub-step rail and starts at 190 px. Keep content above y ≈ 984 px (the footer zone holds the source line, slide number and progress bar).

Starter screens live in `ENGINE/starter/screens/` (Arabic) and `ENGINE/starter/skeleton-en/` (English skeleton). Build the starter to see every pattern:

```bash
uv run -q --no-project python "$ENGINE/deck.py" build "$ENGINE/starter" --out "<scratch>/gallery.html"
```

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

## Layout patterns (starter file → what it shows)

| Starter | Pattern | Key classes |
|---|---|---|
| `00-cover.html` | cover with title, subtitle, pills, orb canvas, key hint | `.cover .c-text .c-kick .c-sub .c-meta .pill #heroCanvas .c-hint` |
| `01-hook.html` | big statement / opening question | `.statement .big .small em` |
| `10-numbers.html` | three big numbers with sources | `.stats .stat .num .lbl small` (`--cols`) |
| `11-cards.html` | three or four cards with icon and fact | `.head .kicker .title .cards.c3 .card.glass .c-ico .fact` (`t1 t2 t5` tints) |
| `12-chart.html` | column chart and takeaway | `.chart .col[style=--h] .val .bar .chart-labels .takeaway` (`hot`, `good`) |
| `20-map.html` | use-case map, clickable | `.map-grid .map-card[data-jump] .m-ico .m-num` (`hl`) |
| `21-chat.html` | split: points + chat assistant demo | `.split .col-text .points .human .col-demo .app …` |
| `22-dashboard.html` | split: dashboard with KPIs, bars, insights | `.win .win-bar .dash .kpi .panel .bars .bar-row .insight` |
| `23-doc.html` | document with suggested edits and comments | `.doc ins del mark .comment` |
| `24-vault.html` | linked-notes vault with graph | `.vault .v-tree .v-note .wikilink .v-side .v-graph` |
| `25-ask.html` | room question with reveal | `.ask .ask-q .q-tag .opts.o3.choice .opt .o-out .o-verdict` |
| `30-council.html` | expert council with stances, agree/split | `.council .persona .moderator .agree` |
| `31-brief.html` | mail: morning brief and AI draft reply | `.mail .m-list .m-item .m-read .m-draft` |
| `32-tools.html` | workshop: narrator + tool picker | `.narrator canvas.orb .n-bubble .tool-grid .tool.ready/.locked` |
| `33-guide.html` | workshop: step card + app simulator with hotspots | `.guide.steps-first .step-card .prompt .g-sim .spot .illus-tag` |
| `34-usecases.html` | workshop: use-case cards with level and time | `.uc-grid .uc[data-level] .uc-art .lvl .uc-go` |
| `40-cautions.html` | four cautions | `.cards.c4` |
| `50-questions.html` | three questions to take away | `.qlist .q-n .q-t small` |
| `90-sources.html` | sources appendix + links for the run sheet | `.sources`, `template.links` |
| `99-close.html` | closing line that answers the opening question | `.statement` |

More app pieces (no starter screen yet; see `ENGINE/core/sims.css`): `.browser .url .page`, `.phone .scr .notch .notif`, `.sched .box .run`, `.files .row`, `.menu .mi`, `.checklist`, `.qpick .q.sel`, `.thinking`, `.artifact`, `.cite`.

## SDAIA keynote kit (`ENGINE/core/keynote.css`, gallery `ENGINE/starter-sdaia`)

With `"chrome": "keynote"` in `deck.json` the journey bar, mark and top-bar logos disappear. Each screen starts at the top (`padding-top:150px`); the chapter tag (`01 | part label`) sits at the top end and comes from the screen's part (`data-nochap` hides it, as on chapter dividers and the close); the `prepared_for` text shows as a pill at the bottom centre and the deck logos at the bottom start (`"footer_logo": false` hides them). Keep content above y ≈ 970 px. Arabic works: every rule uses logical properties.

| Gallery screen | Pattern | Key classes |
|---|---|---|
| `00-cover.html` | logo, headline with gradient `em`, light subtitle, rule, session line, "prepared by", mosaic art | `.kn-cover .kn-logo .t h1 em .sub .kn-rule .what .by .art canvas.mosaic` |
| `01-agenda.html` | vertical AGENDA word + 3–5 cards: art, outline number, title, rule, time | `.kn-agenda .word .kn-ag-grid(--n) .kn-ag .art .n h3 .time` (`data-cur` highlights) |
| `10-ch1.html` | chapter divider: giant outline number, kicker, title, coloured subtitle, line, art | `.kn-chapter .t[data-n] .kn-k.line h2 .sub .kn-p .art` |
| `11-field.html` | nested rings (field map) with glowing nodes and a side text per step | `.kn-orbit.focus .ring(--r)[data-cur] .r-lbl .node(--a,--c)(.below) .core .kn-side [data-bo]` |
| `12-oneThing.html` | one big line + prompt pill | `.kn-big .l em .s .kn-prompt(.sm .fill)` |
| `13-tokens.html` | tokens with ids; bottom caption per step | `.kn-tokens(.ids .sm) .kn-tok b small(.hl) .kn-cap .c[data-bo]` |
| `14-nextword.html` | next-word probability bars | `.kn-bars[data-b] .h .wd(.top) .t(--v)(.top) i .v .kn-pick` |
| `15-case.html` | real case: chat window, typing dots, underlined claim, stamp, facts per step | `.kn-case .kn-chat .who .m.u/.m.b u .dots .kn-stamp(.ok) .kn-facts .kn-quote(.hot .policy)` |
| `16-tabs.html` | sub-topics as tabs advanced by steps | `.kn-tabs .kn-tab[data-cur] .kn-panes [data-bo] .kn-q(.small)(--n)` |
| `17-futures.html` | timeline (SVG 1000×560) with milestones, "today", future zone, scenario paths | `.kn-time svg .ax .fut .now .path(.grad) .dot .here .scn[data-cur] text(.y .today .ax-l) .kn-time-side dl` |
| `30-ideas.html` | three idea cards with icon | `.kn-q.small .ico-b h4 p` |
| `99-close.html` | logo, thank-you line, presenter | `.kn-close .kn-logo .l .s` |

Type helpers: `.kn-title` (screen title, top start), `.kn-k` (uppercase kicker; `.line`, `.hot`, `.soft`), `.kn-rule`, `.kn-h`, `.kn-p`, gradient emphasis with `em` inside titles. `.kn-cap` is the bottom caption: stack one `.c[data-bo="n"]` per step and put `data-keep` on the last one for print. Same for `.kn-side`, `.kn-facts`, `.kn-time-side`, `.kn-panes`.

**`data-cur="n"` or `"n-m"`** (any element, any style): gets class `cur` while the step is in range (`"4-"` = from 4 on). Use it for the active tab, the lit ring, the chosen scenario or the agenda card being introduced; it also counts towards the screen's steps.

**Mosaic art**: `<canvas class="mosaic" width="2×css" height="2×css" data-size="css px" data-seed="1..6" data-n="5..9">`: a slowly shimmering hexagon of triangles in the theme's `--orb` colours (SDAIA palette). Use it on covers, chapter dividers and agenda cards when the deck has no images; a real image (`<img src="img/…">` inside `.art`) replaces it. Wrap with `.glow-under` for a soft glow. It is drawn in print too.

## Text inside the app windows

Windows use the light "paper" tokens (`--paper`, `--card`, `--p-ink`, `--p-mute`, `--p-line`, `--p-soft`, `--p-blue`, `--p-green`, `--p-amber`, `--p-red`) on every theme. Chips: `.chip.ok/.warn/.bad/.info`. Badge for staged content: `.badge` (light) or `.badge.dark` (on the stage).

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
