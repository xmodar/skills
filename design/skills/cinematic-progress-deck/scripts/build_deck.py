#!/usr/bin/env python3
"""
Inject prepared assets into a deck template.

Usage:
  python build_deck.py <template.html> <out.html> NAME=path [NAME=path ...]

Each NAME replaces the placeholder __NAME__ in the template with the file's
contents (already prepared by prepare_assets.py: data URIs, base64 blobs,
JSON). Prints the final size and warns above 15 MB (some hosts cap a
published page at 16 MB).

Example:
  python build_deck.py deck.html out/deck.html \
      LOGOD=logo_dark.txt ICONS=assets/sector-icons.json PEOPLE=people.txt \
      FA=fa_b64.txt OLD=old_page.txt NEW=new_page.txt RDGZ=site.gz.txt RDPREV=preview.txt
"""
import os, re, sys
tpl, out, *pairs = sys.argv[1:]
s = open(tpl, encoding="utf-8").read()
for p in pairs:
    k, path = p.split("=", 1)
    val = open(path, encoding="utf-8").read().strip()
    if f"__{k}__" not in s: print("warning: placeholder not found:", k)
    s = s.replace(f"__{k}__", val)
left = sorted(set(re.findall(r"__([A-Z]{2,})__", s)))
if left: print("warning: unfilled placeholders:", left)
open(out, "w", encoding="utf-8").write(s)
mb = os.path.getsize(out) / 1e6
print(f"ok {out} {mb:.2f} MB" + ("  <-- over 15 MB, compress embeds (--gzip) or drop media" if mb > 15 else ""))
