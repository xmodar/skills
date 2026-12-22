---
name: strategy-deck
description: Turn strategy, benchmark or executive-briefing content (a basic HTML deck, a PDF or raw content) into a cinematic single-file Arabic (RTL) HTML presentation for leadership - dark navy 1600x900 stage, a particle field that re-forms each scene (world globe with arcs from a home country), five transitions, real embedded flags, count-up hero numbers, benchmark tables, ranking boards, illustrated personas and decision cards, offline. Also translates an English deck or PDF into Arabic by meaning onto this design, and compares two deck versions word by word. Use whenever the user wants a strategy deck made cinematic or redesigned, country comparisons with flags and standout numbers, or says عرض استراتيجي سينمائي، حوّل العرض لسينمائي، مقارنة مرجعية، أعلام وأرقام بارزة، ترجم العرض، قارن النسختين, even if they only attach a file and say طوّره. For progress decks with lamps and a Gantt use progress-deck.
---

# Cinematic strategy deck

Turns a strategic argument (benchmarks, categories, targets, decisions) into one offline HTML file on a 1600×900 stage. Follow the shared rules in `html-deck`. `SKILL = <this skill's base directory>`, `TOOLS = $SKILL/../../tools`.

The template in `assets/template/` is a complete demo («جاهزية الخدمات الرقمية: مقارنة مرجعية»). Its numbers, rankings, targets and personas are fictional: none of it may reach the user's deck.

## Rule one: the content belongs to the source

The design is yours; the information is not.

- **Add nothing**: no number, title, label or tag the source lacks, even "derived" ones (a total, a badge on a card, column headings). What looks like a harmless improvement reads to the owner as a change to their content.
- **Drop nothing**: if a scene is too full, split it.
- **Yours to decide**: the form, the order inside a scene, turning a label repeated in every row into a column heading, a graphic that expresses a number's meaning.
- **Name every visual judgement that carries meaning** at hand-off: computed bar lengths, highlighted cells, a flag chosen for an entity without one, a fixed symbol direction.
- **Hidden template text is content too**: `<title>` and the classification line `#cls` in `shell.html`, scene names (shown on the nav dots), kickers, cover chips, the author line, the globe's countries `CT` in `c.js`, and the logo. Each comes from the source or goes (`hd('', …)` drops a kicker). The template's "sample data" line goes with the rest of its text. The bundled logo is SDAIA's: keep it only if SDAIA owns the deck or the source names it.
- **If there are several versions** (Arabic and English, HTML and PDF), compare them **before** building and ask or infer which one is authoritative; they sometimes differ in a number or in the main conclusion. Show differences as a table (item, this version, that version).

## Workflow

1. **Read the whole source.**
   ```bash
   uv run -q --no-project python -I "$TOOLS/extract_text.py" source.html source.txt
   uv run -q --no-project --with pypdf python "$TOOLS/extract_text.py" source.pdf source.txt
   ```
   Large files are mostly embedded images; the script prints the real text scene by scene. Read all of it; never build from memory or from the headings.
2. **List the scenes**: one per page or idea of the source, in its order, each mapped to a component in [references/components.md](references/components.md) (which also holds the look and template traps). Keep the source's titles.
3. **Copy `assets/template/` to a scratch `work/` folder** (not the user's folder) and read `references/anatomy.md`. All content is in `b.js` (data arrays, one template per scene, then `DIR`: one row per scene with transition, particle shape and category-card mode); styles in `a.css`; the engine `c.js` rarely changes. The template is an example, not a fixed layout (5 categories, 7 countries, 4 decisions): replace every word and number. When counts differ:
   - **No categories**: `T=[]`, every `DIR` row `sec:'hidden'` without `lamps`, and replace the `cols` particle shape with `field` or `wave`.
   - **Other card or column counts**: set `grid-template-columns:repeat(n,1fr)` on the container (add a class such as `.tg2.three`).
   - **Other countries**: edit `CT` in `c.js` (the first is the origin of the arcs) and add their flags.
   - **Absolutely positioned elements** (`.sb` boards, fixed-width rows, stacked cards): when the row count changes, compute positions from the stage measurements in the anatomy (content x 72–1528, header y 58–170, content y 184–790, dock y 826). This is what breaks scenes most often.
4. **Build.** `assets/assets.json` holds the inlined font, the SDAIA logo for dark backgrounds, the world land points and the flags `sa sg gb kr us cn ae fr au`. For other flags or another logo, copy it to `work/` and update the copy:
   ```bash
   A="uv run -q --no-project --with pillow python $TOOLS/assets.py"   # pillow is only needed by image and logo-png
   $A flags work/assets.json de jp          # needs npm and network
   $A logo-png logo.png work/assets.json    # black text -> light, colours kept (SDAIA: ../sdaia-branding/logos/sdaia-positive.png)
   uv run -q --no-project python "$SKILL/build.py" work/ work/assets.json deck_cinematic_ar.html
   ```
   The build refuses to overwrite a file it did not build. Pass `--force` only after the user confirms, and never write over the source.
5. **Prove the text.** Compare the deck's text with the source and report the result honestly; never say "identical" without it:
   ```bash
   node "$SKILL/deck_text.js" work/b.js deck.txt
   uv run -q --no-project python "$TOOLS/compare_text.py" source.txt deck.txt
   ```
   Compare against `deck.txt`, not `b.js` (code numbers add noise). Expected, not additions: card numbering (01, 02), `~` for «نحو», abbreviations (3rd → 3, 20m → 20 مليون). If the user asks "did you change anything?", answer with this output and list each formal difference and judgement one by one.
6. **Check in a browser** (mandatory): every scene at 1600×900, plus one shot in the middle of each transition type (QA in `html-deck` (Check before delivery)). Passing the code checks and the text compare does not prove the layout: country names can overlap and cards can cover a table. If no browser is available, say plainly that the layout was not checked.
7. **Deliver** the HTML with a short Arabic note: what changed, the assumptions and judgements, and what was not checked (Safari, Windows, touch, reduced motion).

## Translating

For an English deck or PDF, translate meaning onto this design with [references/translation-glossary.md](references/translation-glossary.md).
