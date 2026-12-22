---
name: sdaia-branding
description: SDAIA and SDAIA Academy brand kit for slides and other visuals - official logo files (SDAIA reversed for dark backgrounds, SDAIA positive for light, Academy reversed), the SDAIA palette, logo and co-branding rules, and a library of real photos from SDAIA capacity-building events (ICAN, أذكى KSU, تحدي علّام, أذكى U, the olympiad, سماي, دايكو, the academies, certificates and badges launches). Use whenever a deck, page or design needs the SDAIA or Academy logo, SDAIA colours, or a real event photo (شعار سدايا، شعار الأكاديمية، هوية سدايا، ألوان سدايا، صور الفعاليات، صورة من ICAN).
---

# SDAIA branding

Files are relative to this skill's base directory. Embed them into a deck with the deck's own build or `../../tools/assets.py` (never hot-link).

## Logos

| File | Use on | Notes |
|---|---|---|
| `logos/sdaia-reversed.svg` | dark backgrounds | official, unchanged from SDAIA's RAIA guide; the session engine's `--brand sdaia` already uses it |
| `logos/sdaia-positive.png` | light backgrounds | dark wordmark on white; for a dark deck turn it light with `assets.py logo-png` |
| `logos/academy-reversed.svg` | dark backgrounds | SDAIA Academy, white wordmark; default logo of `academy-deck` |

Rules: never recolour, redraw, crop, stretch or animate a logo (beyond a deck's own logo entrance); never cut a logo from a screenshot; keep clear space around it. Ask the user for any logo not listed here (for example the Academy's positive version) rather than recolouring one. Co-branding: SDAIA first, the host's logo after it only with the host's agreement, in the agreed order.

## Palette (from the logo)

navy `#273470` · violet `#6258A6` · sky `#66CCFF` · teal `#33CC99` · lime `#99D633` · amber `#FDBD4D` · orange `#FF6633`. In engine decks use them through theme tokens. Decorative triangle mosaics in these colours must stay visibly different from the logo symbol.

## Event photos

Real photos in `photos/<event>/`. Read [references/photos.md](references/photos.md) (catalogue: file, content, best use, size) only when a screen needs a photo; `photos/catalog.jpg` is a contact sheet.

- Pick the photo of the screen's own subject (an ICAN photo for an ICAN slide). With no match, use a general ICAN crowd photo as a background and never attribute it to another event.
- Write the event's name exactly as its heading in the catalogue.
- Nothing is read from a photo: no numbers, no names of the people in it.
- Backgrounds get an overlay for legibility: white at 78–88% on light decks, navy at 55–70% on dark ones; keep faces away from the title.
- Crop to emphasise the crowd, never down to a single person; do not repeat a photo on consecutive screens; resize to ≤ 1920 px when embedding.
- The photos are for internal SDAIA decks. Before any external use or publication, refer to SDAIA's corporate communication team.
