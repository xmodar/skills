---
name: progress-deck
description: Build cinematic, website-style executive progress decks in Arabic (RTL) as one HTML file - dark navy 1600x900 stage, animated 3D logo on the cover, a persistent dock of entity cards (departments, programmes, teams) whose progress bars and lamps light up by stage, shared-element transitions, count-up stat tiles, a stage board, a swim-lane Gantt with today and readiness columns, live side-by-side design comparisons with full-screen viewers, an embedded site, and a final readiness reveal. Use whenever the user wants a progress or status deck, a rollout or portfolio update, a deck that "feels like a website", or animation, lamps or a Gantt inside the deck (عرض تقدم سينمائي، عرض تنفيذي HTML، عرض كأنه موقع، سيناريو العرض، لمبات، جانت في العرض).
---

# Cinematic progress deck

A website of full-screen scenes on a fixed 1600×900 stage. Navigation by arrows, wheel, swipe or side dots. The entities the deck is about stay present in a bottom dock all the time and light up according to the stage each has reached. High motion, executive content. Follow the shared rules in `html-deck`; this skill adds the look, the template and its scenario.

`SKILL = <this skill's base directory>`, `TOOLS = $SKILL/../../tools`.

## 1. Collect the facts first

Before any design, pin down: the **entities** (names and count exactly as the user uses them), the **stages** in order, **where each entity is today**, **today's date** (the Gantt is built on it), the **working days** that count, the **dates** (readiness, reviews after it) and the **numbers** for the stat tiles. Invent none of it. If something is ambiguous, build on the closest reading and state the assumption in one line at hand-off; never invent a status for an entity the user did not mention.

## 2. Build the scenario

Default sequence; drop what does not apply:

1. **Cover**: animated 3D logo, title, cover photo if any.
2. **Scope**: entity cards come out in a grid, with the progress-bar legend.
3. **Facts**: glass number tiles counting up.
4. **Structure**: the units or components.
5. **What is specific to each entity**: grows out of the structure.
6. **What was delivered**: a slowly moving tilted wall.
7. **Design comparison**: two live versions with full-screen viewers.
8. **New product**: an embedded site that opens full screen.
9. **Where each entity is**: the stage board; lamps light up.
10. **Work plan**: the Gantt.
11. **Readiness**: entities grow with their dates beneath and light up in turn.

After scene 2 the entities drop into the bottom dock and stay there; they rise again for the stage board and the close. Any new visual code (such as the progress bar) gets a legend the first time it appears.

## 3. Start from the reference deck

`assets/reference-deck.html` is a working demo with fictional content (a digital-transformation programme with eleven departments in four stages). Copy it to the work folder, read `references/anatomy.md` (where everything lives and how the scene director `DIR` works), then:

- **Data**: edit the data block (`SECTORS`, `STAGES`, `UNITS`, `DAYS`, `PLAN` …) and the scene text. Order `SECTORS` by readiness date: that order drives the dock and the close. Layout positions assume eleven entities; for another count adjust `LAYOUT` and the wall.
- **Scenes**: add or remove a scene together with its `DIR` row.
- **Icons**: for a new entity add a line icon to `assets/sector-icons.json` (viewBox 24, `stroke=currentColor`, width 1.7).

## 4. Prepare assets and build

```bash
A="uv run -q --no-project --with pillow python $TOOLS/assets.py"   # pillow is only needed by image and logo-png
$A logo-dark logo.svg logo_dark.txt                 # grey wordmark -> light, for the navy stage
$A image cover.png people.txt                       # cover photo (add --upscale for small sources, needs --with opencv-contrib-python-headless)
$A fa-css fa.txt                                    # only if embedded pages use Font Awesome
$A embed-html old.html old.txt                      # comparison pages
$A embed-html site.html site.txt --gzip             # a large site
uv run -q --no-project python "$SKILL/build.py" deck.html out/deck.html LOGOD=logo_dark.txt ICONS=icons.json PEOPLE=people.txt FA=fa.txt OLD=old.txt NEW=new.txt RDGZ=site.txt RDPREV=prev.txt
```

`assets/demo-logo.svg` is a neutral demo logo: replace it with the user's. Pass only the placeholders your scenes use; the build warns about leftovers. Remove the `<script type="text/plain">` block of a placeholder no scene uses.

## 5. Check and deliver

Run the QA in `html-deck` (Check before delivery) (sizes `1600x900,1190x690`). Also check that the Gantt "today" column sits on the right date and that lamps and bars match each entity's real status. Deliver `out/deck.html` with a short note: what changed, then the assumptions in one line. Every saved copy is static: send the new file after each edit.

## Look

Colours, type, icons, motion, wording, the credit line and template-specific traps: [references/look.md](references/look.md). Read it before changing any visual.
