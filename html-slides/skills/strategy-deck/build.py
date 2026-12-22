#!/usr/bin/env python3
"""Assemble the strategy deck (shell.html + a.css + b.js + c.js) and its embedded assets into one HTML file.

  uv run -q --no-project python build.py <work folder> <assets.json> <out.html> [--force]

Refuses to overwrite an existing file that this skill did not build, so a user's file with
the same name is never replaced by accident. Use --force only after the user confirms.
"""
import json, os, sys

MARK = "<!-- built-by: html-slides strategy-deck -->"
OLD_MARKS = (MARK, "<!-- built-by: cinematic-strategy-deck -->")


def main():
    a = [x for x in sys.argv[1:] if x != "--force"]
    if len(a) != 3:
        sys.exit(__doc__)
    src, assets, out = a
    A = json.load(open(assets, encoding="utf8"))
    r = lambda f: open(os.path.join(src, f), encoding="utf8").read()
    h = r("shell.html")
    for k, v in [("/*FONTCSS*/", A["FONTCSS"]), ("/*CSS*/", r("a.css")), ("/*FLAGCSS*/", A["FLAGCSS"]),
                 ("/*LOGO*/", A["LOGO"]), ("/*LAND*/", A.get("LAND", "[]")),
                 ("/*JSB*/", r("b.js")), ("/*JSC*/", r("c.js"))]:
        h = h.replace(k, v)
    h = h.replace("<head>", "<head>\n" + MARK, 1)
    if os.path.exists(out) and "--force" not in sys.argv:
        head = open(out, encoding="utf8", errors="replace").read(600)
        if not any(m in head for m in OLD_MARKS):
            sys.exit(f"refused: {out} exists and was not built by this skill. Pick another name, or confirm with the user and pass --force.")
    open(out, "w", encoding="utf8").write(h)
    print(out, f"{len(h.encode()) / 1024:.0f} KB")


if __name__ == "__main__":
    main()
