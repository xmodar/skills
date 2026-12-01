---
name: review-deck
description: Review a leadership deck before delivery - fact-check every claim against dated primary sources, audit the language (native professional Arabic or English, glossary and register, no translated-sounding text), check protocol for senior audiences, timing, accessibility and layout - and apply the fixes. Use before sending a deck to the host, when the user asks for a "fresh look", "language review", "fact check", "make it professional Arabic not translated", "is it ready for the minister?", or after large edits.
---

# Review a deck

Review as someone who has not seen the deck before. Read `../new-session/references/house-rules.md`; `ENGINE = <this skill's base directory>/../../engine`.

## 1. Export the text

```bash
uv run -q --no-project python "$ENGINE/deck.py" text "<project>/deck" --out "<project>/brief/deck-text.md"
uv run -q --no-project python "$ENGINE/deck.py" ls "<project>/deck"
```

`deck-text.md` holds every screen's visible text, presenter notes and source links, labelled by screen id and file. Reviewers work from it and report each finding as *screen id + exact current text + proposed text + reason*, so fixes can be applied precisely.

## 2. Run the review streams (in parallel for large decks)

Give each subagent `deck-text.md`, the glossary and the house rules; ask for findings only (no edits); then verify each finding yourself or with a second, adversarial agent before applying it. Typical streams:

1. **Facts**: every number, date, name of a programme or document, quotation and "first/largest" claim. Each must match a primary source read in full, with publication date; press paraphrases of official documents are flagged. Output: confirmed / wrong (with the correct text) / unverifiable (drop or soften).
2. **Language**: native register, no calques, no rare words, consistent terminology (one term per concept across screens and notes), glossary terms, number-noun agreement and spelling, respectful address. For Arabic, prefer ICAIRE glossary terms, but the everyday word wins on screen when the headword is uncommon.
3. **Protocol and sensitivity**: nobody put on the spot; nothing attributed to officials; hypothetical cases labelled; staged demos badged; no excluded outlets or topics; no rankings of vendors; data-classification message consistent with demos (a demo must not show non-public data going into a public tool without saying it is the host's approved internal tool).
4. **Story and timing**: does the opening question get answered by the close; is each screen needed; is the hook specific to this audience; planned minutes vs slot; clicks per screen manageable; where to cut.
5. **Layout and accessibility**: run the checks below and read screenshots at projector scale; contrast; text size; crowding.

## 3. Mechanical checks

```bash
uv run -q --no-project python "$ENGINE/deck.py" build "<project>/deck"
uv run -q --no-project python "$ENGINE/deck.py" contrast "<project>/deck"
uv run -q --no-project --with playwright python "$ENGINE/deck.py" qa "<html>" --out "<scratch>/qa" --all-beats
uv run -q --no-project --with playwright python "$ENGINE/deck.py" modes "<html>" --out "<scratch>/modes"
```

## 4. Write and apply

Write `brief/40-review.md`: verdict in three lines, then findings grouped by stream with severity (must fix / should fix / optional) and status (applied / rejected with reason / needs the user). Apply the must-fix and should-fix items to the source screens (never the built file), rebuild, re-run `qa` on the changed screen ids, and snapshot.

Bring to the user only what needs them: facts you could not verify, terms where you chose the plain word over the glossary, protocol calls, and anything the host must confirm (policy numbers, names of programmes, data rules).
