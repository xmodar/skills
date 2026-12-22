# Progress deck: look and template traps

## Look

- **Background**: deep navy (`#081230` → `#0b1840`) with slow blurred glows and a faint grid.
- **Cards**: entity cards white; number tiles glass (`rgba(255,255,255,.055)`, border `rgba(255,255,255,.12)`).
- **Stage colours**: 1 green `#2fa77d`, 2 gold `#e0a23a`, 3 indigo `#5b6be0`, 4 sky `#1f9fc0`; what is happening today is highlighted in gold. Bars: done = solid, in progress = diagonal stripes, not started = grey.
- **Type**: IBM Plex Sans Arabic; titles 44–46, body 19, labels 13–15.
- **Icons**: white line icons in a green-to-navy gradient square.
- **Motion**: calm staggered rise, the same elements travelling between scenes, counters, a pulse on lamps in progress. The logo moves on the cover only and is still everywhere else.
- **Wording**: short declarative titles ("معلومات عن البرنامج", "خطة العمل"), no "story" or "journey" slogans; when a total says enough, show the total alone. No speaker notes unless asked.
- **Credit line**: the template ends with `<div id="by-sig">by Abo Fahad</div>` (small, faint, bottom right). Keep it, keep it uncovered, and remove that line if the user asks.

## Template-specific traps

| Symptom | Fix |
|---|---|
| Navigation flips scenes while a viewer is open | the template pauses keys, wheel and swipe while `#fsov`/`#rdov` are open; Esc closes; keep that when adding viewers |
| Font Awesome icons show as boxes in embedded pages | embed FA with `assets.py fa-css` (the published page cannot load cdnjs) |
| Small image looks soft when enlarged | `image --upscale` (FSRCNN, fast); EDSR is too slow for large images |
| Grey wordmark unreadable on navy | `logo-dark` recolours `#7b868c` → `#e6ecf5` (`--from`/`--to` for other greys) |
