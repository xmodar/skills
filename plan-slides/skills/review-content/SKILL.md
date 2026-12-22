---
name: review-content
description: Review a deck's content before delivery, in any format - fact-check every claim against dated primary sources, audit the language (native professional Arabic or English, glossary and register, no translated-sounding text), check protocol for senior audiences, story and timing - and apply the fixes to the source. Use before sending a deck to the host, when the user asks for a "fresh look", "language review", "fact check", "make it professional Arabic, not translated", "is it ready for the minister?", or after large edits (راجع العرض، تدقيق لغوي، تحقق من الأرقام).
---

# Review a deck's content

Review as someone who has not seen the deck. Read `../plan-session/references/house-rules.md`.

## 1. Get the text

Work from a text export labelled by screen, with notes and sources:

- session decks: `deck.py text "<project>/deck" --out "<project>/brief/deck-text.md"` and `deck.py ls` (see `html-slides:session-deck`);
- other HTML decks: `html-slides` `tools/extract_text.py` on the built file (strategy decks: `deck_text.js` on `b.js`);
- PowerPoint: read it with a PowerPoint skill.

Report every finding as *screen + exact current text + proposed text + reason*, so fixes apply precisely.

## 2. Review streams

Run in parallel for large decks (subagents when the user allows it): give each the text, the glossary and the house rules; ask for findings only; verify each finding yourself or with a second, adversarial reviewer before applying it.

1. **Facts**: every number, date, programme or document name, quotation and "first/largest" claim matches a primary source read in full, with its date; press paraphrases of official documents are flagged. Verdict: confirmed / wrong (with the correct text) / unverifiable (drop or soften).
2. **Language**: native register, no calques or rare words, one term per concept across screens and notes, glossary terms, number-noun agreement and spelling, respectful address.
3. **Protocol**: nobody put on the spot; nothing attributed to officials; hypotheticals labelled; demos badged; no excluded outlets or topics; no vendor rankings; the data-classification message matches the demos.
4. **Story and timing**: does the close answer the opening question; is each screen needed; is the hook specific to this audience; planned minutes against the slot; where to cut.
5. **Layout and accessibility**: run the builder's checks (`html-slides:html-deck`, or `deck.py qa`, `modes` and `contrast` for session decks) and read the screenshots at projector scale.

## 3. Write and apply

Write `brief/40-review.md`: the verdict in three lines, then findings by stream with severity (must / should / optional) and status (applied / rejected with reason / needs the user). Apply must and should fixes to the source (never the built file), rebuild, re-check the changed screens, and snapshot. Bring to the user only what needs them: facts you could not verify, terms where you chose the plain word over the glossary, protocol calls, and anything the host must confirm.
