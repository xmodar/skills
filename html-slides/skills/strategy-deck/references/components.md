# Strategy deck: components, look and template traps

## Components

| Component | CSS | Use for |
|---|---|---|
| globe cover | `.cv` + particle shape `globe` | opening; continents as dots, arcs from the origin to the benchmark countries |
| target cards with meaningful graphics | `.tg2` | 3–5 headline numbers, each with a graphic that explains it |
| ranking boards with flags | `.sb` | "where we stand today" between countries, with rank |
| coloured benchmark table | `.bt` | categories × countries, green / amber / —, count row at the bottom |
| category ladder | `.ldr` | today → target → best in the benchmark |
| comparison bar panels | `.ps` | the target among reference values per category |
| programme paths | `.pw` | today → three programmes → target, with a travelling light |
| illustrated personas | `.pz` + `AV()` | role examples: three connected steps and the target number |
| sequential decision cards | `.dc` | decisions requested; the last one gold |
| references | `.rf` | numbered list in three columns |
| so-what bar | `sw()` | the takeaway line at the bottom of a scene |

## Look

- **Background**: deep navy with slow glows, a faint grid and film grain.
- **Colour**: one colour per category (mint, sky, blue, periwinkle, violet); **gold is reserved for the deck's owner and its targets** so its row is caught at a glance.
- **Numbers**: Latin digits, dominant size, counting up; the number first, then its explanation.
- **Flags**: real embedded SVG, never emoji (emoji show as two letters on Windows); never draw a flag by hand, especially Saudi Arabia's.
- **Transitions**: five in rotation (`iris` `dolly` `blades` `scan` `tilt`), reversed when going back.
- **Personas**: a category ribbon, a drawn avatar (`AV()`: flat SVG illustrations, not photos; say so and offer real photos if the user sends them), a large name, three connected steps with icons appearing in turn, the target number large at the bottom.
- **The globe is a recognisable map**: continents must read; arcs start at the origin and grow one by one.
- **Clarity over density** in text cards: visible sequence (numbered, connected steps) and larger text.
- **Credit line**: `shell.html` carries `<div id="by-sig">by Abo Fahad</div>` (small, faint, bottom right). Keep it uncovered; remove it if the user asks.

## Template-specific traps

| Symptom | Fix |
|---|---|
| Long title wraps over the content | `hd(…,'l')` (37 px) or `'xl'` (32 px) |
| Category dock covers the navigation | the controls sit in a column on the left edge; keep them there |
| Numbers look reversed in a small screenshot but are fine | verify with `Range.getBoundingClientRect()`, not by eye |
| Screenshot shows an empty scene and a card in the corner | load the previous scene, press the arrow, wait 4 s, then shoot |
