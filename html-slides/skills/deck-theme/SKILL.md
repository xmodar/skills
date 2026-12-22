---
name: deck-theme
description: Apply a host organisation's branding and choose or customise the visual theme of a session deck (session-deck engine) - official logos (and co-branding order), colours mapped to theme tokens, licensed fonts, the animated orb colours, background style, light or dark scheme - with contrast checks and side-by-side theme previews. Use when the user asks to brand the deck for an entity, use their logo or colours, change the look, try another theme, make it lighter, more minimal or more elegant, or show theme options.
---

# Branding and themes

`ENGINE = <this skill's base directory>/../../engine`. Themes are token files in `ENGINE/themes/`; a deck picks one in `deck/deck.json` (`"theme": "midnight"`) and overrides tokens with its `brand` block. List them:

```bash
uv run -q --no-project python "$ENGINE/deck.py" themes
```

Themes and their character: [references/themes.md](references/themes.md).

## 0. SDAIA house brand (default)

Session decks are SDAIA decks unless the user says otherwise. `deck.py new --brand sdaia --style keynote|guide` copies the reversed SDAIA logo from `ENGINE/brand/sdaia/` into `deck/brand/` and sets theme, chrome and mode (palette and styles in `brand.json`). Logo files, the palette and logo rules are in `sdaia-branding`; use the palette through theme tokens only. Both SDAIA themes are dark; for a light deck use `sdaia-branding`'s positive logo, never a recoloured reversed one. The decorative `canvas.mosaic` art is an original triangle pattern, not the logo symbol, and must stay visibly different from it.

Co-branding: SDAIA first; add the host's logo after it only if the host agrees, and confirm the order (`brand.logos` order is display order). For a deck that is not SDAIA-branded, the host's logo is primary. Never carry over another organisation's branding from a reference deck (its logo, typeface, signature colour or "prepared by" line).

## 1. Collect brand assets

- **Logos**: ask the user for the host's official files first (SVG preferred, else a PNG with a transparent background at ≥ 600 px wide). If they point to the official website, you may save the logo file from the host's own site into `deck/brand/` for this deck; never take logos from third-party sites, and never alter a logo's colours or proportions. A dark-background deck needs the light (reversed) logo version; ask for it if the site shows only the dark one.
- **Colours**: from the brand guide if there is one; otherwise extract from the SVG logo or the site's CSS:

```bash
uv run -q --no-project python "$ENGINE/deck.py" palette "<project>/deck/brand/logo.svg"
```

  It lists colours by frequency with their contrast on white and black. Pick one primary, one accent and, if present, a positive/secondary colour. Do not invent brand colours.
- **Fonts**: use the brand font only if it is licensed for embedding and covers the deck's script (Arabic needs full Arabic glyphs); provide it as `@font-face` with local files in `deck/brand/fonts.css`. Otherwise keep the engine's embedded IBM Plex Sans Arabic + Markazi Text (both SIL OFL).

## 2. Apply in deck.json

Set `"theme"` and a `brand` block (logos, colours, orb, fonts); for a fully custom look copy a theme to `deck/theme.css`. Keys, token mapping and an example: [references/brand-block.md](references/brand-block.md).

## 3. Check and show

```bash
uv run -q --no-project python "$ENGINE/deck.py" contrast "<project>/deck"
uv run -q --no-project python "$ENGINE/deck.py" build "<project>/deck"
uv run -q --no-project --with playwright python "$ENGINE/deck.py" preview-themes "<project>/deck" --out "<scratch>/themes" --themes midnight,ivory,emerald --ids cover,<a demo id>,<a cards id>
```

`contrast` reports WCAG ratios for body text, headings, labels, buttons, pills and app-window text; fix every `LOW` line (darken or lighten the brand colour slightly, or change which token it maps to) rather than accepting it. `preview-themes` builds the deck once per theme (with the brand overrides) and writes a sheet of the chosen screens per theme; send it to the user to choose. Then build the chosen theme, run `qa` on a few screens (logos sized well in the top bar and cover, no clashes with accent colours), and snapshot.
