# Known traps in HTML decks

| Symptom | Cause | Fix |
|---|---|---|
| Gap on one side, clipping on the other (Safari, RTL) | stage centred with grid/place-items | `position:absolute;left:50%;top:50%;transform:translate(-50%,-50%) scale(k)`; viewport `direction:ltr`, stage `direction:rtl` |
| An element drifts after its entrance | the entrance animation writes `transform` over a CSS transform | never put `transform` on `[data-e]` elements; centre with `left:0;right:0;margin:auto` |
| Edit does not show; screenshot shows an empty scene | changing only `#n` does not reload | fresh page per scene (`shots.py` does this) or add `?v=N` |
| `file://` will not open in the built-in browser | browser restriction | serve a copy from a scratch folder with a local server; stop it afterwards |
| Numbers render tiny | a selector like `.x span{}` hits the counter's span | use child selectors (`.x>span`) |
| Gradient text vanishes | `background-clip:text` on words that animate | give `em` in split titles a solid colour |
| Embedded page is blank | `history.replaceState` throws inside `srcdoc` | inject a guard for `pushState`/`replaceState` into the page head |
