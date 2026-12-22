# Rules for every HTML deck

## On-screen content

- **Headline points only.** A screen carries its title and the essential points; the speaker explains. If half the text can go without losing the idea, cut it. Speaker notes only when the style has them (session decks) or the user asks.
- **Result first.** The title states the finding, number or decision ("Three programmes close before October"), then the evidence. Short noun phrases are fine for section and structural screens.
- **Nothing invented.** No number, name, label, tag or "derived" total that the source does not contain. A missing value is written `[__]` and listed in the hand-off. Official names of programmes, frameworks, badges and entities exactly as issued.
- **One idea per screen; no filler screens** (generic slogans, decorative closers). Vary layouts: at most two identical layouts in a row unless they are consecutive steps of one sequence.
- **Every graphic explains its number.** A ring that completes for "all", ten figures with half lit for "half"; never bars of decorative heights.
- **Plain executive wording.** No promotional phrases ("a qualitative leap", "an inspiring journey").

## Arabic and RTL

- Formal Modern Standard Arabic, no diacritics, Arabic punctuation («،» and «؛»), Western digits (`141 ساعة`, `80%`), Arabic month names (`23 نوفمبر 2026`).
- Codes, Latin terms and number-symbol mixes (`AE-301`, `≥85%`, `4,000+`, `2033–35`) flip in RTL: wrap them in `<span class="ltr">` (the strategy engine does this automatically for numbers).
- Reading order runs right to left: staggers start at the right, timelines grow leftwards, the left arrow moves forward. Mirror directional icons; never mirror logos, numbers or charts with a numeric axis.

## Visual and motion

- Stay inside the chosen style: its stage size, fonts, palette and chrome. Extend with new components in the same visual language; never mix two styles in one deck.
- Text never below 15 px on a 1600 stage (16 px on 1920); anything the room must read ≥ 20 px. Shorten text before shrinking fonts.
- Minimal backgrounds: soft gradients and at most one subtle pattern. Line icons that express the meaning; never sparkle or star-burst icons (they read as crosses on projectors).
- Logos only from official files (SVG preferred), never cropped from screenshots or recoloured by hand; if none is available use a meaningful line icon. Never carry over another organisation's logo, typeface or signature colour from a reference deck: take its structure and ideas, not its brand.
- Real photos only where they belong to the screen's subject; illustrations are labelled as illustrations. Staged demos and sample data carry a badge («مثال توضيحي · بيانات افتراضية» / "Illustrative example · sample data").
- Motion is calm and purposeful: staggered rise-and-fade (60–100 ms apart, ease-out `cubic-bezier(.16,1,.3,1)`), count-up numbers (0.8–1.5 s), shared elements moving between scenes. No bouncing or spinning on every transition. Respect `prefers-reduced-motion` and print mode.
- Keys: next and back by arrows (following reading direction), Space, Enter, wheel and swipe; F full screen; `#n` in the URL opens scene n. Slide position always visible; no hover-only navigation.
