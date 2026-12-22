# Talk and workshop layout patterns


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


## Text inside the app windows

Windows use the light "paper" tokens (`--paper`, `--card`, `--p-ink`, `--p-mute`, `--p-line`, `--p-soft`, `--p-blue`, `--p-green`, `--p-amber`, `--p-red`) on every theme. Chips: `.chip.ok/.warn/.bad/.info`. Badge for staged content: `.badge` (light) or `.badge.dark` (on the stage).
