# deck.json brand block and token mapping


```json
"theme": "midnight",
"brand": {
  "logos": ["brand/host-logo-light.svg", "brand/presenter-org.svg"],
  "colors": { "primary": "#0b6e4f", "accent": "#c9a227", "positive": "#2bb673", "info": "#5bc0eb" },
  "orb": ["#0b6e4f", "#c9a227", "#5bc0eb", "#ffffff"],
  "fonts": { "css": "brand/fonts.css", "body": "\"Brand Sans\", \"IBM Plex Sans Arabic\", sans-serif", "head": "\"Brand Serif\", \"Markazi Text\", serif" }
}
```

Friendly keys map to tokens: `primary` → `--a4` and `--p-blue`, `accent` → `--a1` (and `--a1b` unless `accent2` is given), `accent2` → `--a1b`, `positive` → `--a2` and `--p-green`, `info` → `--a3`, `extra` → `--a5`, `background` → `--bg-0`, `surface` → `--surface`. Any raw token also works (`"--head": "#ffffff"`). Text colour on solid accents is chosen automatically for contrast unless you set it. `"orb": false` at the top level of `deck.json` removes the sphere for brands that prefer a plain look.

For a fully custom look, copy the closest theme to `deck/theme.css`, edit its tokens (including `--bg-art` for the background and `--bg-print` for the PDF), and set `"theme": "theme.css"`. Keep backgrounds minimal: soft gradients, at most one subtle pattern.
