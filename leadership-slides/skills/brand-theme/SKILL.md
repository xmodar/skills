---
name: brand-theme
description: Apply a host organisation's branding and choose or customise the visual theme of a leadership HTML deck - official logos (and co-branding order), colours mapped to theme tokens, licensed fonts, the animated orb colours, background style, light or dark scheme - with contrast checks and side-by-side theme previews. Use when the user asks to brand the deck for an entity, use their logo or colours, change the look, try another theme, make it lighter, more minimal or more elegant, or show theme options.
---

# Branding and themes

`ENGINE = <this skill's base directory>/../../engine`. Themes are token files in `ENGINE/themes/`; a deck picks one in `deck/deck.json` (`"theme": "midnight"`) and overrides tokens with its `brand` block. List them:

```bash
uv run -q --no-project python "$ENGINE/deck.py" themes
```

| Theme | Character |
|---|---|
| `midnight` | deep navy, amber/mint/sky accents; calm and high-contrast on projectors (default) |
| `royal` | saturated royal indigo with soft diagonal light beams; energetic, suits hands-on guides |
| `ivory` | light, minimal, elegant: warm paper, charcoal type, gold and teal |
| `emerald` | deep green with gold; formal and governmental |
| `graphite` | near-black, almost monochrome, one electric-blue accent |

## 1. Collect brand assets

- **Logos**: ask the user for the host's official files first (SVG preferred, else a PNG with a transparent background at ≥ 600 px wide). If they point to the official website, you may save the logo file from the host's own site into `deck/brand/` for this deck; never take logos from third-party sites, and never alter a logo's colours or proportions. A dark-background deck needs the light (reversed) logo version; ask for it if the site shows only the dark one.
- **Co-branding**: the host's logo is primary. Add the presenter's organisation only if the host agrees, and confirm the order. Do not reuse logos or brand looks from other projects or reference decks.
- **Colours**: from the brand guide if there is one; otherwise extract from the SVG logo or the site's CSS:

```bash
uv run -q --no-project python "$ENGINE/deck.py" palette "<project>/deck/brand/logo.svg"
```

  It lists colours by frequency with their contrast on white and black. Pick one primary, one accent and, if present, a positive/secondary colour. Do not invent brand colours.
- **Fonts**: use the brand font only if it is licensed for embedding and covers the deck's script (Arabic needs full Arabic glyphs); provide it as `@font-face` with local files in `deck/brand/fonts.css`. Otherwise keep the engine's embedded IBM Plex Sans Arabic + Markazi Text (both SIL OFL).

## 2. Apply in deck.json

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

## 3. Check and show

```bash
uv run -q --no-project python "$ENGINE/deck.py" contrast "<project>/deck"
uv run -q --no-project python "$ENGINE/deck.py" build "<project>/deck"
uv run -q --no-project --with playwright python "$ENGINE/deck.py" preview-themes "<project>/deck" --out "<scratch>/themes" --themes midnight,ivory,emerald --ids cover,<a demo id>,<a cards id>
```

`contrast` reports WCAG ratios for body text, headings, labels, buttons, pills and app-window text; fix every `LOW` line (darken or lighten the brand colour slightly, or change which token it maps to) rather than accepting it. `preview-themes` builds the deck once per theme (with the brand overrides) and writes a sheet of the chosen screens per theme; send it to the user to choose. Then build the chosen theme, run `qa` on a few screens (logos sized well in the top bar and cover, no clashes with accent colours), and snapshot.
