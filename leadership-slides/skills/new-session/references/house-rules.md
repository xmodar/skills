# House rules for leadership decks

These rules come from several rounds of feedback on decks built for ministers and senior leaders. Apply them unless the user says otherwise for a specific deck.

## The room

1. **Practical, not theoretical.** Leaders should see what the technology does *for their own work*, not a lecture about it. Open with a demonstration or a striking question, not a definition.
2. **Fewer screens, fewer interactions.** Depth on four use cases beats a tour of twelve. One central question at the start, one closing line that answers it.
3. **Relevant to *this* audience.** Use the host's real mandate, units, programmes and public data. Generic "AI in government" slides fail.
4. **Use cases are titled by theme, not by department.** "Deepfakes", "Smart archive", "Live translation", not "Department X". Which unit each theme speaks to goes in the presenter notes and run sheet only.
5. **Concrete beats abstract.** A specific, dated, real (non-sensitive) example is better than "AI can help with misinformation".
6. **Hooks must earn attention.** If the opening could be shown to any audience, it is not a hook. Tie it to something the audience owns or fears.
7. **Timing is realistic.** Planned screen minutes ≈ 85% of the slot; mark what to cut when running late (`<p class="cut">` in notes).

## Protocol for senior audiences

8. Never put an individual on the spot: room questions are answered by show of hands or not at all; no named callouts; no grading of leaders' own initiatives in public.
9. Attribute nothing to the most senior attendee or other officials. No real officials' names or photos on screens.
10. Hypothetical cases about named entities are labelled as hypothetical; staged demos carry «مثال توضيحي / بيانات افتراضية» (or "Illustrative example / sample data").
11. Leave room for the senior attendee's words; never cut them off in the plan.
12. National or host-approved tools first; never rank vendors. Avoid third-party logos and brand look-alikes; name tools as plain text only when the host requires a specific tool.
13. Exclude politically, religiously or security-sensitive material. Ask the host for outlets, events or examples to avoid, and record them in `brief/00-request.md`.

## Facts and data

14. Every figure on a screen has a verified, dated source in the sources appendix. A report produced by another model is a lead to verify, never a source.
15. Prefer primary sources (the publisher's own page or PDF). When a claim appears only in press summaries, say so or drop it.
16. If a site refuses automated access, do not work around it (no spoofed headers, no proxies). Ask the user to open it and share the text.
17. Respect data classification: only public data goes into public generative AI tools. Demos must not imply otherwise; ask the host for its data policy and cite it on the responsibility screen.
18. Commercial studies are labelled as such (who paid, sample size, limits) and balanced with independent evidence.

## Language (Arabic decks)

19. Write native, professional Arabic in the register of Saudi government correspondence; never translated-sounding text. Fix a glossary (`brief/glossary.md`) before writing.
20. Use established terms: ICAIRE's «معجم الذكاء الاصطناعي والبيانات» (https://icaire.org/ar/glossary) for technical terms, but keep the everyday word on screen when the glossary headword is rare, and tell the user which terms were kept plain.
21. Avoid calques and odd words: the presenter is «مقدّم الورشة» (never «ميسّر»/«تيسير»); avoid uncommon vocabulary.
22. Check term collisions with the audience's titles: for example, a bare «الوكيل» for "AI agent" is confusing in a room of «وكلاء الوزارة»; prefer «الوكيل الذكي» or «المساعد».
23. Address the room respectfully and collectively; no singular "you" lines aimed at the most senior attendee; no imperatives to the room on screen.
24. Check number-noun agreement, hamzas and punctuation; numbers in Western digits unless the host prefers otherwise.

## Visual and interaction defaults

25. Minimal, elegant backgrounds; no busy patterns.
26. No on-hover navigation buttons; slide numbers always visible.
27. Arrow keys follow reading direction: in RTL decks the left arrow goes forward, the right arrow back.
28. Never use sparkle or star-burst icons (they read as crosses on projectors).
29. SDAIA is the house brand: decks carry the SDAIA kit (`--brand sdaia`: SDAIA logo, palette and the `sdaia` or `sdaia-guide` theme) unless the user asks for another look. Add the host's logo only with the host's agreement and in the agreed order. Never reuse another organisation's logo or brand look, including those of reference decks the user shares (for example a consultancy's logo, typeface or signature colour); take their structure and ideas, not their brand.
30. Every live element has a Plan B: staged demos inside the file, a one-page-per-screen PDF, and a printed run sheet with notes, timings and source links.

## Delivery

31. One self-contained offline HTML file (fonts, images and logos inlined; no network requests).
32. Keys: H session map, P presenter window (notes, timer, next screen), S sources, F full screen, B black screen.
33. Snapshot every delivered version (`versions/vNN-label/`); never edit an archived version.
