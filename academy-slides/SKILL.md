---
name: academy-slides
description: Build SDAIA Academy-style Arabic (RTL) HTML presentations: dark navy animated deck, Markazi Text font, 3D academy logo, single self-contained file. Use when asked for an Academy deck, عرض تقديمي, or slides like the professional-badges deck.
---

# Academy slides

Builds one self-contained HTML presentation in the house style of the SDAIA Academy deck
"التدريب التأهيلي للشارات المهنية": Arabic, right-to-left, a fixed 1600×900 stage scaled to
any screen, dark navy glass look, staggered entrance animations, nav dots, keyboard / wheel /
swipe navigation, fullscreen, and the 3D academy logo that sits large on the opening slide
and docks top-left on every other slide.

## Files in this skill

- `assets/template.html` — the engine, the full CSS design system and one example of every
  slide type. Always start by copying it; never write the deck from scratch.
- `assets/fonts.css` — Markazi Text 400/500/600/700 as base64 woff2 (≈280 KB; do not open it).
- `assets/logo.svg` — the SDAIA Academy logo (white wordmark for dark backgrounds).
- `scripts/build.py` — inlines fonts + logo into the deck and warns about leftovers.

If only this SKILL.md is installed (no assets folder), rebuild the template from the rules
below and load Markazi Text from Google Fonts instead of inlining it.

## Workflow

1. **Get the content first.** Ask for (or extract from the user's material) the title,
   subtitle, date, author, and the slide-by-slide content. Plan the deck as a list of
   `slide type → content` before writing any HTML. 10–20 slides is typical.
2. **Copy** `assets/template.html` to a working file, e.g. `deck-src.html`.
3. **Fill the head**: `{{TITLE}}` (appears in `<title>` and the opening `h1`), `{{SUBTITLE}}`,
   `{{DATE}}` (Arabic month, Western digits: `23 نوفمبر 2026`), `{{AUTHOR}}`.
4. **Write the slides**: delete the example `<section class="scene">` blocks you don't need,
   duplicate the ones you do, and replace the text. Keep the classes exactly.
5. **Edit the DATA block** at the top of the `<script>` for data-driven slides:
   `STEPS` (stepper names), `ROLES` + `RACI` (matrix), `MONTHS`/`TODAY`/`START`/`ROADMAP` (gantt).
   If a deck has no RACI or gantt slide, just delete that slide; the script skips it.
6. **Build**: `python scripts/build.py deck-src.html "<Deck name>.html"`. Fix every warning.
7. **Check visually**: render each slide with headless Chrome in print mode (no animation):
   `google-chrome --headless=new --no-sandbox --hide-scrollbars --window-size=1600,900 --virtual-time-budget=4000 --screenshot=s1.png "file:///abs/path/deck.html?print=1#1"`
   (`#n` = slide number). Look for text overflowing cards, overlapping the docked logo
   (top-left 330 px), or running below y≈780. Shorten text rather than shrinking fonts.
8. Deliver the single HTML file. It works offline; `?print=1` gives a static, chrome-free
   view for PDF export.

## Slide anatomy

```html
<section class="scene" data-name="اسم يظهر في نقاط التنقل">
  <div class="hd"><span class="kick" data-e>عنوان صغير</span><h2 data-e>عنوان الشريحة</h2></div>
  ... body ...
</section>
```

- `data-name` — label on the nav dot tooltip (short).
- `data-logo="hero"` — only on the opening slide.
- `data-e` — on every block that should rise-and-fade in; they stagger in document order
  (≈70 ms apart), so put it on cards/rows, not on every tiny span.
- Header `.hd` = green kicker with a dash (`.kick`: section, phase "المرحلة 1 من 6", or
  context like "الحوكمة") + 56 px white `h2`. Every content slide has one.
- Optional `.lead` paragraph under the header for a one-sentence intro.

## Slide types (all in the template)

| Type | Markup | Use for |
|---|---|---|
| Opening | `.open-d` date pill + `.open-t > h1 + p`, `data-logo="hero"` | Title slide |
| Journey | `.jflow[style=--n:N] > .jn > .ring(svg + i.num) + h4 (+p)` | 3–6 phase overview / agenda |
| Numbers | `.eff > .tile[style=--c:color]` with `b.num[data-count]`, `h4`, `p`; `.wide`, `.tg` tag, `.ld` loader | KPIs, stats (4×2 grid; override columns/rows inline for 3×2) |
| Lanes | `.lanes[.tracked][style=--n:N] > .scol[style=--c:color]` with `.sn`, `h3`, `p`, `.hr`; `.cur` + `.here` badge | Levels, tiers, options, separations |
| Process | `.stp[data-st=k]` stepper + `.proc[.r3] > .prow` (`.t` number+title, `p.m` text, `.o` executor) | One phase = 3–4 steps, each with "المنفذ" |
| Cards | `.cards > .comp` (`.ic` icon, `h4`, `p`); `.comp.goal` amber | Risks + mitigation, features, principles (3×2) |
| Matrix | `.gp > .rg#rg` + `.rleg`, data in `ROLES`/`RACI` | RACI / responsibility matrix |
| Roadmap | `.gp > .gg#gg` + `.gnote`, data in `ROADMAP` | Month-by-month gantt with "today"/"start" markers |
| Chip table | `.gp > .ctab[style=--n:N]` of `.gh` headers, `.ll` row labels, `.gc` cells holding `.chip[style=--c]` | Sequences, course plans, step-by-track grids |
| Asks | `.asks[style=--n:N] > .ask` (`.n` 01, `h4`, `.ck ✓`) | Closing "المطلوب" approvals; they light up in turn |

Pick the type from the content's shape: counts → Numbers; ordered phases → Journey, then one
Process slide per phase with the stepper; who-does-what → Matrix; time → Roadmap;
parallel options → Lanes; list of items each with a short explanation → Cards.

## Design system

- **Canvas**: 1600×900, content margins 96 px left/right; header at top 64; body starts at
  top ≈196–236 and must end by ≈780. Left 330 px of the header row is reserved for the
  docked logo. Everything is absolutely positioned inside the stage; never use vh/vw.
- **Colors** (CSS vars): bg `#081230`, ink `#eef3fb`, muted `#9fb0cf`, faint `#6f81a6`,
  glass `rgba(255,255,255,.055)` with line `rgba(255,255,255,.12)`.
  Accents: green `--g1 #34c38f` (primary, kickers, done), amber `--g2 #f0b34a` (current,
  highlight, in progress), indigo `--g3 #7f8cff`, cyan `--g4 #3cc6e6`, mint `--ok #5ff0b0`,
  navy `#1e2f6a`. Tile accents: `#9ff0cf #8fd8ff #b8c2ff #7fe3f5 #fff #f0b34a #34c38f`.
  Track colors on white panels: green `#2fa77d`, amber `#e0a23a`, indigo `#5b6be0`, cyan `#1f9fc0`.
- **Surfaces**: dark glass cards (tiles, lanes, asks) for overview content; white cards with
  ink `#0f1c3f` and gray text `#5d6b82` (process rows, risk cards, panels) for dense text.
  Radii 18–26 px; soft deep shadows. Icon badges use the brand gradient
  `linear-gradient(150deg,#34c38f,#1f7f8e 50%,#1e2f6a)`.
- **Type**: Markazi Text only, weights 400–700. Sizes: h1 84, h2 56, card titles 25–32,
  body 21–24, labels 15–20. Never below 15 px. Numbers use class `num` (tabular).
- **Background**: three slow drifting blurred orbs + faint 60 px grid masked to the center.
- **Icons**: `<svg data-icon="name"></svg>`; 24-grid line icons, stroke 2, round caps.
  Available: chip, chart, layers, user-add, user-x, clipboard, grad, pulse, shield, badge,
  robot, trend-down, lock, wrench, calendar. Add new ones to `ICONS` in the same style.
- **Motion**: scene crossfade .4 s; `[data-e]` rise 26 px with `cubic-bezier(.16,1,.3,1)`;
  counters ease-out over 1.4 s; asks light one by one. All of it respects
  `prefers-reduced-motion` and `?print=1`.
- **Chrome**: nav dots fixed at left, pager bottom-left (prev / "03 / 20" / next /
  fullscreen), 3 px green→amber progress bar at the top right. Keys: ← ↓ Space Enter =
  next, → ↑ = previous, Home/End, F = fullscreen; `#n` in the URL opens slide n.

## Writing style (Arabic)

- Formal Modern Standard Arabic, no diacritics, Western digits (`141 ساعة`, `80%`).
- Titles are short noun phrases ("رحلة المتدرب", "مصفوفة المسؤوليات"); no trailing periods
  in titles, cards or asks.
- Process text is concrete: who does what, when, with which system, and the consequence,
  in 2–3 sentences (≈ 35–55 words per row for 4 rows, up to ≈ 65 for 3 rows). Each row names
  its executor under "المنفذ".
- Card text: title + one line (≈ 10–18 words). Ask cards start with a verb noun
  ("اعتماد…", "تخصيص…", "التنسيق مع…").
- Codes and Latin terms (AE-301, SQL, Git) stay LTR inside Arabic text; wrap standalone
  codes in `<span class="ltr">` or `<b>` inside `.chip`.
- Use "و" lists with Arabic comma "،"; avoid English punctuation in Arabic sentences.

## Do / don't

- Do keep one idea per slide and the same header pattern on every content slide.
- Do vary slide types; do not use more than two identical layouts in a row unless they are
  consecutive phases of a Process sequence (where the stepper shows progress).
- Don't add external scripts, CDNs or images by URL: the output must be one offline file.
- Don't change the stage size, font, palette or chrome; extend with new components in the
  same visual language (glass on dark, white cards for dense text, brand gradient badges).
- Don't put text in the top-left 330×150 area (docked logo) or below y≈780 at the left
  (pager).
