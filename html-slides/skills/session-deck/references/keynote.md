# SDAIA keynote kit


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
