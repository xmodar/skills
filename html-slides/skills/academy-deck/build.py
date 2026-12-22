#!/usr/bin/env python3
"""Inline the Academy fonts and logo into a deck so it is one self-contained HTML file.

Usage: python build.py <deck-source.html> <output.html> [--logo path/to/logo.svg]

The source deck (copied from assets/template.html) keeps two markers:
  /*@FONTS@*/  inside <style>   -> replaced with assets/fonts.css (Markazi Text, base64 woff2)
  @LOGO@       in the script    -> replaced with a data: URI of ../sdaia-branding/logos/academy-reversed.svg (or --logo)
It also warns about leftover {{PLACEHOLDERS}} and unknown data-icon names.
"""
import base64, pathlib, re, sys

here = pathlib.Path(__file__).resolve().parent / "assets"
logos = pathlib.Path(__file__).resolve().parent.parent / "sdaia-branding" / "logos"
args = sys.argv[1:]
logo = logos / "academy-reversed.svg"
if "--logo" in args:
    i = args.index("--logo"); logo = pathlib.Path(args[i + 1]); del args[i:i + 2]
if len(args) != 2:
    sys.exit(__doc__)
src, out = map(pathlib.Path, args)
html = src.read_text(encoding="utf-8")

if "/*@FONTS@*/" not in html or "@LOGO@" not in html:
    sys.exit("error: markers /*@FONTS@*/ and @LOGO@ must both be present (start from assets/template.html)")

fonts = (here / "fonts.css").read_text(encoding="utf-8")
mime = "image/svg+xml" if logo.suffix.lower() == ".svg" else "image/png"
uri = f"data:{mime};base64," + base64.b64encode(logo.read_bytes()).decode()
html = html.replace("/*@FONTS@*/", fonts, 1).replace("@LOGO@", uri, 1)

bare = re.sub(r"<!--.*?-->|/\*.*?\*/", "", html, flags=re.S)  # ignore comments in checks
left = sorted(set(re.findall(r"\{\{[A-Z_]+\}\}", bare)))
if left:
    print("warning: unfilled placeholders:", ", ".join(left))
known = set(re.findall(r"^\s*'?([\w-]+)'?:'<", html, re.M))
for name in sorted(set(re.findall(r'data-icon="([\w-]+)"', bare)) - known):
    print("warning: unknown icon:", name)
n = len(re.findall(r'<section class="scene', bare))
out.write_text(html, encoding="utf-8")
print(f"built {out} ({n} slides, {out.stat().st_size // 1024} KB)")
