#!/usr/bin/env python3
"""Fill the progress deck's __NAME__ placeholders with prepared assets.

  uv run -q --no-project python build.py <deck.html> <out.html> NAME=file [NAME=file ...]

Each file is a one-line result of tools/assets.py (data URI, base64 or JSON). Warns about
unknown or unfilled placeholders and about files over 15 MB (some hosts cap a page at 16 MB).
"""
import os, re, sys

if len(sys.argv) < 3:
    sys.exit(__doc__)
tpl, out, *pairs = sys.argv[1:]
s = open(tpl, encoding="utf8").read()
for p in pairs:
    k, path = p.split("=", 1)
    if f"__{k}__" not in s:
        print("warning: placeholder not found:", k)
    s = s.replace(f"__{k}__", open(path, encoding="utf8").read().strip())
left = sorted(set(re.findall(r"__([A-Z]{2,})__", s)))
if left:
    print("warning: unfilled placeholders:", left)
open(out, "w", encoding="utf8").write(s)
mb = os.path.getsize(out) / 1e6
print(f"ok {out} {mb:.2f} MB" + ("  <-- over 15 MB: gzip the embeds or drop media" if mb > 15 else ""))
