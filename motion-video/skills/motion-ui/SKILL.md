---
name: motion-ui
description: الحركة في المحتوى التعليمي — Designs and implements purposeful motion for SDAIA learning content and presentations — entrance and reveal animations, interaction feedback (correct/incorrect, drag, hover), step-by-step builds of diagrams and processes, count-up numbers, progress and transitions, Lottie animations embedded in HTML lessons, and motion timing for Remotion videos — always right-to-left, on SDAIA identity, accessible (prefers-reduced-motion) and light enough for the training platform. Use whenever the user asks for animation, motion, movement, transitions or a more "alive" feel in a lesson, deck, infographic or video (حركة، أنيميشن، موشن، انتقالات، تأثيرات، حرّك العناصر، خلّها تتحرك، لوتي، Lottie، موشن جرافيك), or when building or reviewing interactive HTML lessons and cinematic decks where motion quality matters, even if they don't say "motion".
---

# الحركة في المحتوى التعليمي

Motion in a lesson is a teaching tool, not decoration. Every animation must answer one question: what does it help the learner notice, understand or remember? If the answer is "it looks nice", cut it or make it subtle. Prefer Apple-style restraint and strong infographics over decorative effects.

## 1. When motion earns its place
| الغرض | مثال | النمط |
|---|---|---|
| توجيه الانتباه (Signaling) | إبراز مصطلح أو رقم أثناء ذكره | تظليل/نبض خفيف مرة واحدة |
| إظهار التسلسل | مراحل عملية، دورة حياة البيانات | بناء خطوة بخطوة بترتيب القراءة |
| إظهار العلاقة | سبب ← نتيجة، جزء من كل | خط/سهم يُرسم بين العنصرين |
| التغذية الراجعة | إجابة صحيحة أو خاطئة، سحب وإفلات | استجابة فورية قصيرة وواضحة |
| التقسيم (Segmenting) | محتوى كثيف | كشف تدريجي يتحكم فيه المتعلم |
| الحالة والتقدم | شريط تقدم الدرس، اكتمال وحدة | تعبئة سلسة |

Do NOT animate: body paragraphs letter by letter, looping decorations near reading text, more than one competing motion at a time, anything that delays the learner from content they already want.

Sync rule (temporal contiguity): when there is narration, the element animates at the moment it is spoken — not before, not as a block at slide start.

## 2. Timing and easing (defaults)
| النوع | المدة |
|---|---|
| استجابة فورية (hover, press, toggle) | 120–200ms |
| تغذية راجعة (صح/خطأ) | 250–400ms |
| دخول عنصر / كشف | 300–500ms |
| انتقال بين شاشات أو مشاهد | 400–700ms |
| تتابع العناصر (stagger) | 60–100ms بين كل عنصر |
| عدّ الأرقام (count-up) | 800–1500ms حسب حجم الرقم |

Easing: entrances use ease-out (`cubic-bezier(0.22, 1, 0.36, 1)`), exits use ease-in, movement between two states uses ease-in-out. Never linear except for progress that represents real time. Exits are faster than entrances (≈70%).

## 3. Right-to-left rules
- Reading and sequence flow from right to left: staggers start with the rightmost item; processes build right → left; timelines and Gantt bars grow right → left.
- Entrances slide in from the right (a small 16–24px offset, not across the screen).
- "Next" moves content toward the left; "back" moves it toward the right.
- Mirror directional icons (arrows, chevrons, progress). Do not mirror logos, numbers, clocks, media play icons or charts with a fixed numeric axis.
- Arabic text: animate the whole word or line, never individual letters (it breaks letter joining).

## 4. Identity
IBM Plex Sans Arabic for HTML work (Markazi only where a PowerPoint template requires it), SDAIA brand colors from the program's template, no colors or effects that aren't in the template. Motion should feel calm and precise. Use the program's color tokens for highlight states rather than inventing new ones.

## 5. Accessibility (mandatory)
- Wrap all non-essential motion in `@media (prefers-reduced-motion: reduce)` and fall back to instant or fade-only changes. See references/patterns.md.
- No flashing more than 3 times per second; no large parallax or zoom on content.
- Feedback must not rely on motion alone: pair it with color, icon and text (✓ إجابة صحيحة).
- Anything that auto-plays longer than 5 seconds needs a pause control.
- Focus moves to newly revealed content when it changes what the learner should read next.

## 6. Performance for the training platform
- Animate only `transform` and `opacity`. Avoid animating width, height, top/left, box-shadow and filters on large areas.
- Prefer CSS transitions and the Web Animations API; use IntersectionObserver to trigger on view. No heavy animation libraries unless the lesson template already includes one.
- Lessons must stay self-contained for upload: inline everything the platform can't fetch. If a library must be embedded, inline its minified file instead of linking a CDN unless the template already loads from that CDN.

## 7. Lottie
Use Lottie for illustrated motion (icons that draw themselves, a small explainer illustration, a success badge) — not for text or data.
- Keep files small (aim under ~150 KB per animation); prefer simple vector shapes and few layers.
- Recolor to SDAIA colors before use; flip horizontally if the animation has direction and must read RTL.
- Play once on view or on interaction; avoid infinite loops next to reading text.
- Provide a static fallback frame for reduced motion.
Embedding snippet: references/patterns.md.

## 8. Video and Remotion
For video versions of lessons apply the same timing at 30fps: entrance 9–15 frames, stagger 2–3 frames, hold each key idea at least 2–3 s after it fully appears, and sync builds to the voice-over line that mentions them. Use the Remotion skills for implementation if they are installed (optional).

## 9. Reviewing existing motion
When asked to review a lesson or deck, return a table: الشاشة · الحركة الحالية · المشكلة (غرض/توقيت/اتجاه/إتاحة/أداء) · الأثر على المتعلم · التعديل. Keep the original content and copy unchanged — do not add invented labels, text or stats during redesigns.

## Workflow
1. Read the lesson or deck and list the moments where motion serves one of the purposes in section 1.
2. Propose a short motion plan (screen · element · purpose · pattern · duration) for anything larger than a single component; skip it for small requests.
3. Implement with the patterns in references/patterns.md, adapted to the existing template's classes and tokens.
4. Check: RTL direction, reduced-motion fallback, nothing animates during reading that shouldn't, file still self-contained.
