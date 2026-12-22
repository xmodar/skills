# -*- coding: utf-8 -*-
"""html-slides session-deck engine CLI.

Plain commands (no browser):
  uv run -q --no-project python deck.py new <project> [--title T] [--lang ar|en] [--theme NAME] [--mode talk|workshop] [--brand sdaia --style keynote|guide]
  uv run -q --no-project python deck.py build <deck-dir> [--theme NAME] [--out FILE]
  uv run -q --no-project python deck.py ls <deck-dir>
  uv run -q --no-project python deck.py text <deck-dir> [--out FILE.md]
  uv run -q --no-project python deck.py snapshot <project> [--label L] [--note TEXT] [--theme NAME]
  uv run -q --no-project python deck.py themes
  uv run -q --no-project python deck.py palette <file.svg|.css|.html>
  uv run -q --no-project python deck.py contrast <deck-dir> [--theme NAME]

Browser commands (Playwright, uses the installed Chrome or Edge):
  uv run -q --no-project --with playwright python deck.py qa <html> [id ...] [--out DIR] [--all-beats] [--noshot]
  uv run -q --no-project --with playwright python deck.py modes <html> [--out DIR] [--pdf-show F] [--pdf-sheet F]
  uv run -q --no-project --with playwright python deck.py shots <html> [id ...] --out DIR
  uv run -q --no-project --with playwright python deck.py compare <a.html> <b.html> [id ...] --out DIR
  uv run -q --no-project --with playwright python deck.py preview-themes <deck-dir> --out DIR [--themes a,b] [--ids cover,x]

A project folder holds brief/ (research and plans), deck/ (the source of truth:
deck.json, screens/*.html, deck.css, deck.js, brand/), build/ (current output)
and versions/vNN-label/ (frozen builds with their source).
"""
import argparse
import base64
import datetime
import html as htmlmod
import io
import json
import mimetypes
import os
import pathlib
import re
import shutil
import sys

if hasattr(sys.stdout, "buffer"):
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

ENGINE = os.path.dirname(os.path.abspath(__file__))
CORE = os.path.join(ENGINE, "core")
THEMES = os.path.join(ENGINE, "themes")
STARTER = os.path.join(ENGINE, "starter")
RTL_LANGS = {"ar", "fa", "ur", "he"}
BRANDS = os.path.join(ENGINE, "brand")
STARTER_SDAIA = os.path.join(ENGINE, "starter-sdaia")
BAD_FS = re.compile(r'[<>:"/\\|?*\x00-\x1f]')


def rd(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def wr(path, text):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def load_cfg(deck_dir):
    p = os.path.join(deck_dir, "deck.json")
    if not os.path.exists(p):
        raise SystemExit("no deck.json in " + deck_dir)
    return json.loads(rd(p))


def safe_name(s):
    s = BAD_FS.sub("", s).strip().rstrip(".")
    return s or "deck"


def data_uri(path):
    mime = mimetypes.guess_type(path)[0] or "application/octet-stream"
    if path.lower().endswith(".svg"):
        mime = "image/svg+xml"
    with open(path, "rb") as f:
        return "data:%s;base64,%s" % (mime, base64.b64encode(f.read()).decode("ascii"))


# ---------------------------------------------------------------- colour helpers
HEX = re.compile(r"#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")


def hex_rgb(h):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def lum(h):
    def ch(c):
        c /= 255.0
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = hex_rgb(h)
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def contrast(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def ink_for(bg):
    """Readable text colour on a solid background."""
    return "#ffffff" if contrast(bg, "#ffffff") >= contrast(bg, "#141414") else "#141414"


def theme_tokens(css):
    toks = {}
    for m in re.finditer(r"(--[\w-]+)\s*:\s*([^;]+);", css):
        toks[m.group(1)] = m.group(2).strip()
    return toks


# friendly brand keys -> theme tokens
BRAND_MAP = {
    "primary": ["--a4", "--p-blue"],
    "accent": ["--a1"],
    "accent2": ["--a1b"],
    "positive": ["--a2", "--p-green"],
    "info": ["--a3"],
    "extra": ["--a5"],
    "background": ["--bg-0"],
    "surface": ["--surface"],
}


def brand_css(cfg):
    """Turn deck.json brand.colors / brand.orb into a :root override block."""
    b = cfg.get("brand") or {}
    cols = b.get("colors") or {}
    out = {}
    for k, v in cols.items():
        if k.startswith("--"):
            out[k] = v
        for tok in BRAND_MAP.get(k, []):
            out[tok] = v
    # text on solid accents follows the accent's lightness unless given
    for tok, ink in (("--a1", "--a1-ink"), ("--a2", "--a2-ink"), ("--a4", "--a4-ink")):
        if tok in out and ink not in out and HEX.fullmatch(out[tok].strip() or ""):
            out[ink] = ink_for(out[tok])
    if "--a1" in out and "--a1b" not in out:
        out["--a1b"] = out["--a1"]
    if b.get("orb"):
        out["--orb"] = ",".join(b["orb"])
    fonts = b.get("fonts") or {}
    if fonts.get("body"):
        out["--font-body"] = fonts["body"]
    if fonts.get("head"):
        out["--font-head"] = fonts["head"]
    if not out:
        return ""
    return ":root{" + "".join("%s:%s;" % kv for kv in out.items()) + "}"


def resolve_theme(deck_dir, cfg, override=None):
    name = override or cfg.get("theme") or "midnight"
    if name.endswith(".css"):
        p = name if os.path.isabs(name) else os.path.join(deck_dir, name)
    else:
        p = os.path.join(THEMES, name + ".css")
    if not os.path.exists(p):
        raise SystemExit("theme not found: %s (have: %s)" % (name, ", ".join(list_themes())))
    return name, rd(p)


def list_themes():
    return sorted(n[:-4] for n in os.listdir(THEMES) if n.endswith(".css"))


def contrast_report(theme_css, extra_css):
    toks = theme_tokens(theme_css)
    toks.update(theme_tokens(extra_css))
    pairs = [("--ink", "--bg-1", 4.5, "body text on stage"), ("--ink-2", "--bg-1", 4.5, "secondary text on stage"),
             ("--ink-3", "--bg-1", 3.0, "small labels on stage"), ("--head", "--bg-1", 4.5, "headings on stage"),
             ("--a1-ink", "--a1", 4.5, "text on accent buttons"), ("--a2-ink", "--a2", 4.5, "text on positive chips"),
             ("--a4-ink", "--a4", 4.5, "text on primary pills"), ("--pill-ink", "--pill-bg", 4.5, "current part pill"),
             ("--p-ink", "--paper", 7.0, "text inside app windows"), ("--p-mute", "--paper", 4.5, "muted text in app windows"),
             ("--a1", "--bg-1", 3.0, "accent words on stage"), ("--a2", "--bg-1", 3.0, "kicker on stage")]
    rows = []
    for fg, bg, need, what in pairs:
        a, b = toks.get(fg, ""), toks.get(bg, "")
        if HEX.fullmatch(a) and HEX.fullmatch(b):
            c = contrast(a, b)
            rows.append((c >= need, "%-28s %-9s on %-9s %5.2f (need %.1f)" % (what, a, b, c, need)))
    return rows


# ---------------------------------------------------------------- screens
SCREEN_RE = re.compile(r'<section\s+class="screen[^"]*"[^>]*>', re.S)


def attr(tag, name):
    m = re.search(r'\b%s="([^"]*)"' % re.escape(name), tag)
    return m.group(1) if m else None


def screen_files(deck_dir):
    sd = os.path.join(deck_dir, "screens")
    return sorted(n for n in os.listdir(sd) if n.endswith(".html"))


def screen_info(deck_dir):
    out = []
    for n in screen_files(deck_dir):
        src = rd(os.path.join(deck_dir, "screens", n))
        m = SCREEN_RE.search(src)
        if not m:
            out.append({"file": n, "id": None})
            continue
        tag = m.group(0)
        beats = [int(x) for x in re.findall(r'data-(?:b|bo|reveal)="(\d+)"', src)]
        if attr(tag, "data-beats"):
            beats.append(int(attr(tag, "data-beats")))
        out.append({"file": n, "id": (attr(tag, "id") or "")[2:], "title": attr(tag, "data-title") or "",
                    "part": attr(tag, "data-part") or "open", "min": float(attr(tag, "data-min") or 0),
                    "beats": max(beats) if beats else 0, "off": "data-off" in tag,
                    "step": attr(tag, "data-step-label") or "", "notes": "template class=\"notes\"" in src})
    return out


def inline_assets(text, base_dir, problems, where):
    def sub_src(m):
        q, val = m.group(1), m.group(2)
        if re.match(r"(data:|https?:|//|#|mailto:|\{\{)", val):
            return m.group(0)
        p = os.path.join(base_dir, val)
        if os.path.exists(p):
            return 'src=%s%s%s' % (q, data_uri(p), q)
        problems.append("%s: missing file %s" % (where, val))
        return m.group(0)

    text = re.sub(r'src=(["\'])([^"\']+)\1', sub_src, text)

    def sub_url(m):
        val = m.group(2)
        if re.match(r"(data:|https?:|//|#)", val):
            return m.group(0)
        p = os.path.join(base_dir, val)
        if os.path.exists(p):
            return "url('%s')" % data_uri(p)
        problems.append("%s: missing file %s" % (where, val))
        return m.group(0)

    return re.sub(r'url\(\s*(["\']?)([^"\')]+)\1\s*\)', sub_url, text)


def build(deck_dir, theme=None, out=None, quiet=False):
    deck_dir = os.path.abspath(deck_dir)
    cfg = load_cfg(deck_dir)
    lang = cfg.get("lang", "ar")
    direction = cfg.get("dir") or ("rtl" if lang in RTL_LANGS else "ltr")
    theme_name, theme_css = resolve_theme(deck_dir, cfg, theme)
    i18n = json.loads(rd(os.path.join(CORE, "i18n.json")))
    strings = dict(i18n.get(lang) or i18n["en"])
    strings.update(cfg.get("strings") or {})
    problems, warnings = [], []

    # brand: logos, colours, fonts
    brand = cfg.get("brand") or {}
    logo_tags = []
    for lp in brand.get("logos") or []:
        p = os.path.join(deck_dir, lp)
        if os.path.exists(p):
            alt = os.path.splitext(os.path.basename(lp))[0]
            logo_tags.append('<img src="%s" alt="%s">' % (data_uri(p), htmlmod.escape(alt)))
        else:
            problems.append("brand logo not found: " + lp)
    logos = "".join(logo_tags)
    bcss = brand_css(cfg)
    font_css = rd(os.path.join(ENGINE, "fonts", "fonts.css"))
    fcss = (brand.get("fonts") or {}).get("css")
    fcss = fcss if isinstance(fcss, list) else ([fcss] if fcss else [])
    for fc in fcss:
        p = os.path.join(deck_dir, fc)
        if os.path.exists(p):
            font_css += "\n" + inline_assets(rd(p), os.path.dirname(p), problems, fc)
        else:
            problems.append("brand font css not found: " + fc)

    # screens
    names = screen_files(deck_dir)
    parts = []
    for n in names:
        src = rd(os.path.join(deck_dir, "screens", n))
        src = inline_assets(src, deck_dir, problems, "screens/" + n)
        parts.append("<!-- %s -->\n%s" % (n, src))
    screens = "\n".join(parts)

    deck_css = ""
    if os.path.exists(os.path.join(deck_dir, "deck.css")):
        deck_css = inline_assets(rd(os.path.join(deck_dir, "deck.css")), deck_dir, problems, "deck.css")
    deck_js = rd(os.path.join(deck_dir, "deck.js")) if os.path.exists(os.path.join(deck_dir, "deck.js")) else ""

    css = "\n".join([theme_css, bcss, rd(os.path.join(CORE, "base.css")), rd(os.path.join(CORE, "sims.css")),
                     rd(os.path.join(CORE, "keynote.css")), deck_css])
    js = rd(os.path.join(CORE, "app.js")).replace("/*{{DEMOS}}*/", deck_js)

    icons = rd(os.path.join(CORE, "icons.svg"))
    nxt, prv = ("i-arrow-l", "i-arrow-r") if direction == "rtl" else ("i-arrow-r", "i-arrow-l")
    extra = ""
    for alias, real in (("i-next", nxt), ("i-prev", prv)):
        m = re.search(r'<symbol id="%s"([^>]*)>(.*?)</symbol>' % real, icons, re.S)
        extra += '<symbol id="%s"%s>%s</symbol>' % (alias, m.group(1), m.group(2))
    icons = icons.replace("</defs>", extra + "\n  </defs>")

    title = cfg.get("title", "Untitled")
    tag = "ls-" + re.sub(r"[^a-z0-9]+", "-", (cfg.get("id") or os.path.basename(os.path.dirname(deck_dir)) or "deck").lower()).strip("-")
    deck_json = {"title": title, "lang": lang, "dir": direction, "parts": cfg.get("parts", []),
                 "minutes": cfg.get("minutes"), "tag": tag, "strings": strings, "orb": cfg.get("orb", True),
                 "mode": cfg.get("mode", "talk")}

    html = rd(os.path.join(CORE, "shell.html"))
    fills = [
        ("/*{{FONTS}}*/", font_css), ("/*{{CSS}}*/", css), ("<!--{{ICONS}}-->", icons),
        ("<!--{{SCREENS}}-->", screens), ("/*{{JS}}*/", js),
        ("/*{{DECK_JSON}}*/null", json.dumps(deck_json, ensure_ascii=False).replace("</", "<\\/")),
    ]
    for key, val in fills:
        if key not in html:
            raise SystemExit("placeholder missing in shell.html: " + key)
        html = html.replace(key, val)
    simple = {"LANG": lang, "DIR": direction, "THEME": theme_name, "DECKMODE": cfg.get("mode", "talk"),
              "TITLE": htmlmod.escape(title), "SHORT_TITLE": htmlmod.escape(cfg.get("short_title", title)),
              "LOGOS": logos, "NEXT_ARROW": "←" if direction == "rtl" else "→", "PREV_ARROW": "→" if direction == "rtl" else "←",
              "PRESENTER": htmlmod.escape(cfg.get("presenter", "")), "HOST": htmlmod.escape(cfg.get("host", "")),
              "DATE": htmlmod.escape(cfg.get("date", "")),
              "CHROME": re.sub(r"[^a-z]", "", (cfg.get("chrome") or "classic").lower()) or "classic",
              "PREPARED": htmlmod.escape(cfg.get("prepared_for", "")),
              "FOOT_LOGOS": logos if cfg.get("footer_logo", True) else ""}
    for k, v in simple.items():
        html = html.replace("{{%s}}" % k, v)
    html = re.sub(r"\{\{S:(\w+)\}\}", lambda m: htmlmod.escape(strings.get(m.group(1), m.group(1))), html)

    # ---- checks
    infos = screen_info(deck_dir)
    ids = [i["id"] for i in infos if i.get("id") is not None]
    for i in infos:
        if i.get("id") is None:
            problems.append("no <section class=\"screen\" id=\"s-…\"> in screens/" + i["file"])
        elif not i["title"]:
            warnings.append("screen %s has no data-title (hub, presenter and run sheet use it)" % i["id"])
        elif not i["notes"] and not i["off"]:
            warnings.append("screen %s has no presenter notes" % i["id"])
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        problems.append("duplicate screen ids: " + ", ".join(dup))
    part_ids = {p["id"] for p in cfg.get("parts", [])} | {"open", "extra"}
    for i in infos:
        if i.get("id") and i["part"] not in part_ids:
            problems.append("screen %s uses data-part=\"%s\" which is not in deck.json parts" % (i["id"], i["part"]))
    for pat in (r'(?:src|href)\s*=\s*["\'](?:https?:)?//', r'url\(\s*["\']?(?:https?:)?//', r'@import'):
        for m in re.finditer(pat, html):
            problems.append("external reference (the file must work offline) near: " + html[max(0, m.start() - 60):m.end() + 60].replace("\n", " "))
    for m in re.finditer(r"\{\{[A-Z_:a-z]+\}\}", html):
        problems.append("unfilled placeholder: " + m.group(0))
    known = set(re.findall(r'<symbol id="(i-[\w-]+)"', icons))
    for m in sorted(set(re.findall(r'href="#(i-[\w-]+)"', html))):
        if m not in known:
            problems.append("icon not defined: #" + m)
    if re.search(r"#i-spark|sparkle", screens + deck_js, re.I):
        warnings.append("a sparkle icon is referenced: sparkles read as crosses on projectors; use another icon")
    planned = sum(i["min"] for i in infos if i.get("id") and not i["off"])
    if cfg.get("minutes") and planned > cfg["minutes"]:
        warnings.append("planned screen minutes (%.1f) exceed the session length (%s min)" % (planned, cfg["minutes"]))
    for ok, line in contrast_report(theme_css, bcss):
        if not ok:
            warnings.append("low contrast: " + line.strip())

    if not out:
        out_name = safe_name(cfg.get("output") or title) + ".html"
        out = os.path.join(os.path.dirname(deck_dir), "build", out_name)
    wr(out, html)
    if not quiet:
        print("screens: %d  (%s)" % (len(ids), " ".join(ids)))
        print("theme  : %s%s" % (theme_name, "  + brand overrides" if bcss else ""))
        print("minutes: %.1f planned on the main path%s" % (planned, (" of %s" % cfg["minutes"]) if cfg.get("minutes") else ""))
        print("output : %s  (%.2f MB)" % (out, os.path.getsize(out) / 1e6))
        for w in warnings:
            print("  warn -", w)
    if problems:
        print("PROBLEMS:")
        for p in problems:
            print("  -", p)
        raise SystemExit(1)
    if not quiet:
        print("checks : ok (offline, unique ids, icons and parts resolve)")
    return out


# ---------------------------------------------------------------- text export
class _Text:
    TAG = re.compile(r"<[^>]+>")

    @classmethod
    def clean(cls, s):
        s = re.sub(r"<(script|style|svg)\b.*?</\1>", " ", s, flags=re.S)
        s = re.sub(r"<br\s*/?>|</(p|li|div|h\d|td|tr|span class=\"[^\"]*\")>", "\n", s)
        s = cls.TAG.sub(" ", s)
        s = htmlmod.unescape(s)
        lines = [re.sub(r"[ \t ]+", " ", ln).strip() for ln in s.split("\n")]
        return "\n".join(ln for ln in lines if ln)


def export_text(deck_dir, out=None):
    deck_dir = os.path.abspath(deck_dir)
    cfg = load_cfg(deck_dir)
    md = ["# %s — screen text and presenter notes" % cfg.get("title", ""), ""]
    for i in screen_info(deck_dir):
        src = rd(os.path.join(deck_dir, "screens", i["file"]))
        notes = re.search(r'<template class="notes">(.*?)</template>', src, re.S)
        links = re.search(r'<template class="links">(.*?)</template>', src, re.S)
        body = re.sub(r"<template\b.*?</template>", " ", src, flags=re.S)
        md.append("## %s · %s  (`%s`, part %s, %.1f min, %d beats%s)" % (
            i.get("id"), i.get("title", ""), i["file"], i.get("part"), i.get("min", 0), i.get("beats", 0), ", appendix" if i.get("off") else ""))
        md.append("")
        md.append("**On screen**")
        md.append("")
        md.append(_Text.clean(body))
        if notes:
            md.append("")
            md.append("**Presenter notes**")
            md.append("")
            for m in re.finditer(r'<p class="(\w+)">(.*?)</p>', notes.group(1), re.S):
                md.append("- [%s] %s" % (m.group(1), _Text.clean(m.group(2)).replace("\n", " ")))
        if links:
            md.append("")
            md.append("**Links**")
            md.append("")
            md.append(_Text.clean(links.group(1)))
        md.append("")
    text = "\n".join(md)
    if out:
        wr(out, text)
        print("wrote", out)
    else:
        print(text)


# ---------------------------------------------------------------- project scaffolding and versions
def cmd_new(a):
    proj = os.path.abspath(a.project)
    deck = os.path.join(proj, "deck")
    if os.path.exists(os.path.join(deck, "deck.json")):
        raise SystemExit("a deck already exists in " + deck)
    for d in ("brief", "deck/screens", "deck/brand", "build", "versions"):
        os.makedirs(os.path.join(proj, d), exist_ok=True)
    cfg = json.loads(rd(os.path.join(STARTER, "deck.json")))
    kit, style = None, None
    if a.brand:
        kp = os.path.join(BRANDS, a.brand, "brand.json")
        if not os.path.exists(kp):
            raise SystemExit("brand kit not found: %s (have: %s)" % (a.brand, ", ".join(sorted(os.listdir(BRANDS)))))
        kit = json.loads(rd(kp))
        style = a.style or ("guide" if a.mode == "workshop" else "keynote")
        st = kit["styles"][style]
        a.theme = a.theme or st["theme"]
        a.mode = a.mode or st.get("mode", "talk")
        cfg["chrome"] = st.get("chrome", "classic")
    a.theme = a.theme or "midnight"
    a.mode = a.mode or "talk"
    cfg.update({"title": a.title or cfg["title"], "lang": a.lang, "theme": a.theme, "mode": a.mode})
    if a.lang not in RTL_LANGS:
        cfg["parts"] = [{"id": "why", "label": "Why it matters"}, {"id": "uses", "label": "What it can do"},
                        {"id": "lead", "label": "For leaders"}, {"id": "care", "label": "Responsibility"}, {"id": "end", "label": "Close"}]
    cfg["brand"] = {"logos": [], "colors": {}}
    if kit:
        for f in kit["logos"].values():
            shutil.copy(os.path.join(BRANDS, a.brand, f), os.path.join(deck, "brand", f))
        cfg["brand"]["logos"] = ["brand/" + kit["logos"]["reversed"]]
        if style == "keynote":
            cfg["prepared_for"] = ""
            cfg["orb"] = True
    wr(os.path.join(deck, "deck.json"), json.dumps(cfg, ensure_ascii=False, indent=2) + "\n")
    skel = os.path.join(STARTER, "screens") if a.lang == "ar" else os.path.join(STARTER, "skeleton-en")
    if kit and style == "keynote":
        skel = os.path.join(STARTER_SDAIA, "skeleton-ar" if a.lang == "ar" else "skeleton-en")
    for n in ("00-cover.html", "90-sources.html", "99-close.html"):
        shutil.copy(os.path.join(skel, n), os.path.join(deck, "screens", n))
    wr(os.path.join(deck, "deck.css"), "/* deck-specific styles (staged demos). Use theme tokens: var(--a1), var(--p-ink)... */\n")
    wr(os.path.join(deck, "deck.js"), "/* deck-specific demo hooks, e.g.\nDEMO.myscreen = { enter: function (scr, forward) {}, beat: function (scr, b, prev, instant) {}, leave: function (scr) {}, final: function (scr) {} };\n*/\n")
    print("project:", proj)
    print("deck   :", deck, "(cover, sources and close screens copied; copy more patterns from %s)" % (os.path.join(STARTER_SDAIA, "screens") if (kit and style == "keynote") else os.path.join(STARTER, "screens")))


def cmd_snapshot(a):
    proj = os.path.abspath(a.project)
    deck = os.path.join(proj, "deck")
    vroot = os.path.join(proj, "versions")
    os.makedirs(vroot, exist_ok=True)
    nums = [int(m.group(1)) for n in os.listdir(vroot) for m in [re.match(r"v(\d+)", n)] if m]
    n = (max(nums) + 1) if nums else 1
    name = "v%02d" % n + ("-" + safe_name(a.label).replace(" ", "-") if a.label else "")
    dest = os.path.join(vroot, name)
    shutil.copytree(deck, os.path.join(dest, "source"))
    cfg = load_cfg(deck)
    out = os.path.join(dest, safe_name(cfg.get("output") or cfg.get("title", "deck")) + ".html")
    build(deck, theme=a.theme, out=out, quiet=True)
    wr(os.path.join(dest, "VERSION.md"), "# %s\n\n- date: %s\n- theme: %s\n- label: %s\n\n%s\n" % (
        name, datetime.datetime.now().strftime("%Y-%m-%d %H:%M"), a.theme or cfg.get("theme", "midnight"), a.label or "", a.note or ""))
    print("snapshot:", dest)
    print("html    :", out)


def cmd_palette(a):
    text = rd(a.file)
    counts = {}
    for m in HEX.finditer(text):
        h = "#" + m.group(1).lower()
        if len(h) == 4:
            h = "#" + "".join(c * 2 for c in h[1:])
        counts[h] = counts.get(h, 0) + 1
    for m in re.finditer(r"rgba?\((\d+)\s*,\s*(\d+)\s*,\s*(\d+)", text):
        h = "#%02x%02x%02x" % tuple(int(x) for x in m.groups())
        counts[h] = counts.get(h, 0) + 1
    rows = sorted(counts.items(), key=lambda kv: -kv[1])[:24]
    print("colour    uses  on-white  on-black  lightness")
    for h, c in rows:
        print("%s  %5d  %8.2f  %8.2f  %9.2f" % (h, c, contrast(h, "#ffffff"), contrast(h, "#000000"), lum(h)))


def cmd_contrast(a):
    deck = os.path.abspath(a.deck)
    cfg = load_cfg(deck)
    name, css = resolve_theme(deck, cfg, a.theme)
    print("theme:", name)
    for ok, line in contrast_report(css, brand_css(cfg)):
        print(("  ok   " if ok else "  LOW  ") + line)


def cmd_themes(a):
    for n in list_themes():
        first = rd(os.path.join(THEMES, n + ".css")).split("*/")[0].replace("/*", "").strip()
        print("%-10s %s" % (n, " ".join(first.split())))


def cmd_ls(a):
    rows = screen_info(a.deck)
    t = 0.0
    for i in rows:
        if i.get("id") is None:
            print("  ?? %s (no screen section)" % i["file"])
            continue
        if not i["off"]:
            t += i["min"]
        print("%-22s %-14s %-8s %4.1f min %2d beats  %s%s" % (i["file"], i["id"], i["part"], i["min"], i["beats"], i["title"], "  [appendix]" if i["off"] else ""))
    print("total planned: %.1f min" % t)


# ---------------------------------------------------------------- browser helpers
def launch(p):
    for ch in ("chrome", "msedge"):
        try:
            return p.chromium.launch(channel=ch, headless=True)
        except Exception:
            pass
    return p.chromium.launch(headless=True)


NO_MOTION = "*{transition-duration:0s!important;transition-delay:0s!important;animation-duration:0s!important;animation-delay:0s!important}"

CHECK = r"""
() => {
  const scr = document.querySelector('.screen.active');
  const st = document.getElementById('stage').getBoundingClientRect();
  const sc = st.width / 1920;
  const desc = e => (e.tagName.toLowerCase() + (e.className && typeof e.className === 'string' ? '.' + e.className.trim().split(' ').filter(Boolean).join('.') : '') + ' "' + (e.textContent || '').trim().slice(0, 40) + '"');
  const out = [];
  const limitBottom = st.top + (1080 - 96) * sc;
  scr.querySelectorAll('*').forEach(e => {
    const cs = getComputedStyle(e);
    if (cs.visibility === 'hidden' || cs.display === 'none') return;
    if (e.closest('[data-b]:not(.on),[data-bo]:not(.on),template,svg,.spot')) return;
    const r = e.getBoundingClientRect();
    if (!r.width || !r.height) return;
    const ov = cs.overflowY, ox = cs.overflowX;
    if ((ov === 'hidden' || ov === 'clip') && e.scrollHeight > e.clientHeight + 2) out.push('CLIP-Y ' + desc(e) + ' ' + e.scrollHeight + '>' + e.clientHeight);
    if ((ox === 'hidden' || ox === 'clip') && e.scrollWidth > e.clientWidth + 2) out.push('CLIP-X ' + desc(e) + ' ' + e.scrollWidth + '>' + e.clientWidth);
    if (r.right > st.right + 1 || r.left < st.left - 1 || r.bottom > st.bottom + 1 || r.top < st.top - 1) out.push('OFF-STAGE ' + desc(e));
    else if (r.bottom > limitBottom + 1 && !e.closest('.src,.c-hint,.illus-foot,.sc-nav,.step-card') && e.children.length === 0 && e.tagName !== 'CANVAS') out.push('LOW ' + desc(e) + ' bottom=' + Math.round((r.bottom - st.top) / sc));
    const box = e.closest('.win-body,.card,.wcard,.opt,.map-card,.glass,.kpi,.panel,.persona,.uc,.tool,.step-card,.app-main');
    if (box && box !== e) {
      const b = box.getBoundingClientRect();
      if (r.bottom > b.bottom + 2 || r.left < b.left - 2 || r.right > b.right + 2) out.push('SPILL ' + desc(e) + ' out of ' + desc(box).slice(0, 44));
    }
  });
  return Array.from(new Set(out)).slice(0, 12);
}
"""


def open_show(p, html, w=1920, h=1080):
    from playwright.sync_api import Error  # noqa: F401
    b = launch(p)
    ctx = b.new_context(viewport={"width": w, "height": h})
    pg = ctx.new_page()
    errs, reqs = [], []
    pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("request", lambda r: reqs.append(r.url) if not r.url.startswith("data:") else None)
    pg.goto(pathlib.Path(os.path.abspath(html)).as_uri())
    pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(900)
    pg.add_style_tag(content=NO_MOTION)
    return b, ctx, pg, errs, reqs


def cmd_qa(a):
    from playwright.sync_api import sync_playwright
    out = a.out or os.path.join(os.path.dirname(os.path.abspath(a.html)), "qa")
    os.makedirs(out, exist_ok=True)
    with sync_playwright() as p:
        b, ctx, pg, errs, reqs = open_show(p, a.html)
        meta = pg.evaluate("window.__show.meta.map(m => ({id: m.id, beats: m.beats, off: m.off, title: m.title, min: m.min}))")
        total = sum(m["min"] for m in meta if not m["off"])
        clicks = sum(m["beats"] + 1 for m in meta if not m["off"]) - 1
        print("screens:", len(meta), "| planned minutes:", round(total, 1), "| clicks from cover to end:", clicks)
        bad = 0
        for n, m in enumerate(meta):
            if a.ids and m["id"] not in a.ids:
                continue
            shots = range(m["beats"] + 1) if a.all_beats else [m["beats"]]
            for k in range(m["beats"] + 1):
                pg.evaluate("([i,k]) => window.__show.jump(i,k)", [m["id"], k])
                pg.wait_for_timeout(120)
                issues = pg.evaluate(CHECK)
                if issues:
                    bad += 1
                    print("  [%s step %d]" % (m["id"], k))
                    for i in issues:
                        print("     ", i)
                if k in shots and not a.noshot:
                    pg.wait_for_timeout(1400)
                    pg.screenshot(path=os.path.join(out, "%02d-%s-b%d.png" % (n, m["id"], k)))
        print("issues on %d screen-steps" % bad)
        print("console errors:", errs[:8] if errs else "none")
        ext = [r for r in reqs if not r.startswith("file:")]
        print("network requests:", ext[:5] if ext else "none")
        print("screenshots:", out if not a.noshot else "skipped")
        b.close()
    if bad or errs or ext:
        raise SystemExit(1)


def default_pdf_names(html):
    src = rd(html)[:400]
    lang = (re.search(r'<html lang="(\w+)"', src) or [None, "en"])[1]
    base = os.path.splitext(os.path.abspath(html))[0]
    folder = os.path.dirname(base)
    if lang == "ar":
        return base + " - نسخة احتياطية.pdf", os.path.join(folder, "ورقة مقدّم الورشة.pdf")
    return base + " - backup.pdf", os.path.join(folder, "Presenter run sheet.pdf")


def cmd_modes(a):
    from playwright.sync_api import sync_playwright
    shots = a.out or os.path.join(os.path.dirname(os.path.abspath(a.html)), "qa-modes")
    os.makedirs(shots, exist_ok=True)
    d_show, d_sheet = default_pdf_names(a.html)
    pdf_show, pdf_sheet = a.pdf_show or d_show, a.pdf_sheet or d_sheet
    url = pathlib.Path(os.path.abspath(a.html)).as_uri()
    fails = []
    with sync_playwright() as p:
        b = launch(p)
        ctx = b.new_context(viewport={"width": 1920, "height": 1080})
        pg = ctx.new_page()
        errs = []
        pg.on("console", lambda m: errs.append("show: " + m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: errs.append("show: " + str(e)))
        pg.goto(url)
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(1200)
        nk = pg.evaluate("window.__show.nextKey")

        def shot(page, name):
            page.wait_for_timeout(600)
            page.screenshot(path=os.path.join(shots, name))

        pg.keyboard.press("h")
        shot(pg, "hub.png")
        items = pg.evaluate("document.querySelectorAll('#hubGrid .hub-item').length")
        pg.keyboard.press("Escape")
        print("hub items:", items, "| closes on Esc:", pg.evaluate("document.getElementById('hub').hidden"))
        pg.keyboard.press("?")
        shot(pg, "help.png")
        pg.keyboard.press("Escape")

        with ctx.expect_page() as pop:
            pg.keyboard.press("p")
        pr = pop.value
        pr.on("pageerror", lambda e: errs.append("presenter: " + str(e)))
        pr.set_viewport_size({"width": 1280, "height": 800})
        pr.wait_for_timeout(1500)
        t1 = pr.evaluate("document.getElementById('prTitle').textContent")
        for _ in range(4):
            pg.keyboard.press(nk)
            pg.wait_for_timeout(250)
        pr.wait_for_timeout(900)
        t2 = pr.evaluate("document.getElementById('prTitle').textContent")
        print("presenter title:", t1, "-> after 4 x next:", t2)
        if t1 == t2 == "":
            fails.append("presenter window shows no title")
        pr.screenshot(path=os.path.join(shots, "presenter.png"))
        before = pg.evaluate("location.hash")
        pr.click("#prNextBtn")
        pg.wait_for_timeout(600)
        after = pg.evaluate("location.hash")
        print("presenter drives the show:", before, "->", after)
        if before == after:
            fails.append("presenter Next did not move the show")
        pr.close()

        pg.evaluate("window.open = function () { return null; }")
        h0 = pg.evaluate("location.hash")
        pg.keyboard.press("p")
        pg.wait_for_timeout(400)
        pg.keyboard.press(nk)
        pg.wait_for_timeout(400)
        print("pop-up blocked, show still moves:", h0, "->", pg.evaluate("location.hash"))

        if pg.evaluate("!!window.__show.meta.find(m => m.id === 'sources')"):
            pg.keyboard.press("s")
            pg.wait_for_timeout(300)
            hs = pg.evaluate("location.hash")
            pg.keyboard.press("s")
            pg.wait_for_timeout(300)
            print("S ->", hs, "| S again ->", pg.evaluate("location.hash"))

        pg.keyboard.press("b")
        shown = not pg.evaluate("document.getElementById('blackout').hidden")
        pg.keyboard.press("b")
        print("blackout toggles:", shown and pg.evaluate("document.getElementById('blackout').hidden"))

        first = pg.evaluate("window.__show.path[0].id")
        pg.evaluate("i => window.__show.jump(i, 0)", first)
        seen, n = [], 0
        while n < 600:
            cur = pg.evaluate("location.hash")
            seen.append(cur)
            pg.keyboard.press(nk)
            pg.wait_for_timeout(50)
            if pg.evaluate("location.hash") == cur:
                break
            n += 1
        ids = []
        for hh in seen:
            i = hh.replace("#/", "").split("/")[0]
            if not ids or ids[-1] != i:
                ids.append(i)
        print("next-only pass: %d presses, %d screens: %s" % (n, len(ids), " > ".join(ids)))

        pp = ctx.new_page()
        pp.on("pageerror", lambda e: errs.append("print: " + str(e)))
        pp.goto(url + "?print=1")
        pp.evaluate("document.fonts.ready")
        pp.wait_for_timeout(2500)
        sizes = pp.evaluate("Array.from(document.querySelectorAll('.screen')).map(s => { const r = s.getBoundingClientRect(); return [s.id, Math.round(r.width), Math.round(r.height), s.scrollHeight]; })")
        odd = [s for s in sizes if s[1] != 1920 or s[2] != 1080 or s[3] > 1082]
        print("print pages:", len(sizes), "| wrong size or overflowing:", odd or "none")
        if odd:
            fails.append("print pages overflow: %s" % odd)
        pp.pdf(path=pdf_show, width="1920px", height="1080px", print_background=True, margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
        pp.close()

        ps = ctx.new_page()
        ps.on("pageerror", lambda e: errs.append("sheet: " + str(e)))
        ps.goto(url + "?sheet=1")
        ps.evaluate("document.fonts.ready")
        ps.wait_for_timeout(1200)
        print("run-sheet rows:", ps.evaluate("document.querySelectorAll('#sheet tbody tr').length"))
        ps.set_viewport_size({"width": 1100, "height": 1400})
        ps.screenshot(path=os.path.join(shots, "sheet-top.png"))
        ps.pdf(path=pdf_sheet, format="A4", print_background=True, margin={"top": "12mm", "bottom": "12mm", "left": "10mm", "right": "10mm"})
        ps.close()
        print("errors:", errs if errs else "none")
        b.close()
    for f in (pdf_show, pdf_sheet):
        print("pdf:", f, "%.2f MB" % (os.path.getsize(f) / 1e6))
    if fails or errs:
        for f in fails:
            print("FAIL -", f)
        raise SystemExit(1)


def _shoot_all(pg, outdir, prefix, ids=None):
    meta = pg.evaluate("window.__show.meta.map(m => ({id: m.id, beats: m.beats, title: m.title, off: m.off}))")
    files = []
    for n, m in enumerate(meta):
        if ids and m["id"] not in ids:
            continue
        pg.evaluate("([i,k]) => window.__show.jump(i,k)", [m["id"], m["beats"]])
        pg.wait_for_timeout(1300)
        f = os.path.join(outdir, "%s%02d-%s.png" % (prefix, n, m["id"]))
        pg.screenshot(path=f)
        files.append((m, f))
    return files


def _grid(p, cells, out_png, cols, title):
    """cells: list of (label, [png, ...]) -> one or more contact-sheet PNGs."""
    b = launch(p)
    pg = b.new_page(viewport={"width": 1920, "height": 1080})
    per = cols * 4
    made = []
    for k in range(0, len(cells), per):
        chunk = cells[k:k + per]
        figs = []
        for label, imgs in chunk:
            ims = "".join('<img src="%s">' % pathlib.Path(i).as_uri() for i in imgs)
            figs.append('<figure><div class="ims n%d">%s</div><figcaption>%s</figcaption></figure>' % (len(imgs), ims, htmlmod.escape(label)))
        page = ("<!doctype html><meta charset=utf-8><style>body{margin:0;padding:24px;background:#16181d;color:#eee;font:16px Segoe UI,Tahoma,sans-serif}"
                "h1{font-size:22px;margin:0 0 16px}.g{display:grid;grid-template-columns:repeat(%d,1fr);gap:18px}"
                "figure{margin:0}.ims{display:grid;gap:6px}.ims.n2{grid-template-columns:1fr 1fr}.ims img{width:100%%;display:block;border-radius:6px;border:1px solid #333}"
                "figcaption{margin-top:6px;color:#bbb}</style><h1>%s</h1><div class=g>%s</div>") % (cols, htmlmod.escape(title), "".join(figs))
        tmp = out_png.replace(".png", "-%02d.html" % (k // per + 1))
        wr(tmp, page)
        pg.goto(pathlib.Path(tmp).as_uri())
        pg.wait_for_timeout(500)
        f = out_png.replace(".png", "-%02d.png" % (k // per + 1))
        pg.screenshot(path=f, full_page=True)
        os.remove(tmp)
        made.append(f)
    b.close()
    return made


def cmd_shots(a):
    from playwright.sync_api import sync_playwright
    os.makedirs(a.out, exist_ok=True)
    with sync_playwright() as p:
        b, ctx, pg, errs, reqs = open_show(p, a.html)
        files = _shoot_all(pg, a.out, "", a.ids)
        b.close()
        cells = [("%s · %s" % (m["id"], m["title"]), [f]) for m, f in files]
        for f in _grid(p, cells, os.path.join(a.out, "contact.png"), 4, os.path.basename(a.html)):
            print("contact sheet:", f)
    print("screens shot:", len(files), "in", a.out)


def cmd_compare(a):
    from playwright.sync_api import sync_playwright
    os.makedirs(a.out, exist_ok=True)
    with sync_playwright() as p:
        b1, _, pa, _, _ = open_show(p, a.a)
        fa = _shoot_all(pa, a.out, "A-", a.ids)
        b1.close()
        b2, _, pb, _, _ = open_show(p, a.b)
        fb = _shoot_all(pb, a.out, "B-", a.ids)
        b2.close()
        mb = {m["id"]: f for m, f in fb}
        cells = []
        for m, f in fa:
            if m["id"] in mb:
                cells.append(("%s · %s   (A | B)" % (m["id"], m["title"]), [f, mb[m["id"]]]))
        only_a = [m["id"] for m, _ in fa if m["id"] not in mb]
        only_b = [m["id"] for m, _ in fb if m["id"] not in {x["id"] for x, _ in fa}]
        def lbl(f):
            f = os.path.abspath(f)
            return os.path.join(os.path.basename(os.path.dirname(f)), os.path.basename(f))
        title = "A = %s   |   B = %s" % (lbl(a.a), lbl(a.b))
        for f in _grid(p, cells, os.path.join(a.out, "compare.png"), 2, title):
            print("compare sheet:", f)
    print("only in A:", only_a or "none", "| only in B:", only_b or "none")


def cmd_preview_themes(a):
    from playwright.sync_api import sync_playwright
    os.makedirs(a.out, exist_ok=True)
    themes = a.themes.split(",") if a.themes else list_themes()
    ids = a.ids.split(",") if a.ids else None
    built = []
    for t in themes:
        f = os.path.join(a.out, "theme-%s.html" % t)
        build(a.deck, theme=t, out=f, quiet=True)
        built.append((t, f))
    with sync_playwright() as p:
        cells = []
        for t, f in built:
            b, _, pg, _, _ = open_show(p, f)
            shots = _shoot_all(pg, a.out, "t-%s-" % t, ids)
            b.close()
            cells.append(("theme: %s" % t, [s for _, s in shots][:4]))
        rows = []
        for label, imgs in cells:
            for k in range(0, len(imgs), 2):
                rows.append((label, imgs[k:k + 2]))
        for f in _grid(p, rows, os.path.join(a.out, "themes.png"), 2, "theme preview"):
            print("theme sheet:", f)
    for t, f in built:
        print("built:", t, f)


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("new"); s.add_argument("project"); s.add_argument("--title"); s.add_argument("--lang", default="ar")
    s.add_argument("--theme"); s.add_argument("--mode", choices=["talk", "workshop"])
    s.add_argument("--brand", help="brand kit in engine/brand/ (e.g. sdaia): copies its logos and picks its theme")
    s.add_argument("--style", choices=["keynote", "guide"], help="with --brand: keynote (cinematic talk) or guide (hands-on workshop)")
    s.set_defaults(fn=cmd_new)
    s = sp.add_parser("build"); s.add_argument("deck"); s.add_argument("--theme"); s.add_argument("--out")
    s.set_defaults(fn=lambda a: build(a.deck, a.theme, a.out))
    s = sp.add_parser("ls"); s.add_argument("deck"); s.set_defaults(fn=cmd_ls)
    s = sp.add_parser("text"); s.add_argument("deck"); s.add_argument("--out"); s.set_defaults(fn=lambda a: export_text(a.deck, a.out))
    s = sp.add_parser("snapshot"); s.add_argument("project"); s.add_argument("--label"); s.add_argument("--note"); s.add_argument("--theme"); s.set_defaults(fn=cmd_snapshot)
    s = sp.add_parser("themes"); s.set_defaults(fn=cmd_themes)
    s = sp.add_parser("palette"); s.add_argument("file"); s.set_defaults(fn=cmd_palette)
    s = sp.add_parser("contrast"); s.add_argument("deck"); s.add_argument("--theme"); s.set_defaults(fn=cmd_contrast)
    s = sp.add_parser("qa"); s.add_argument("html"); s.add_argument("--out"); s.add_argument("--all-beats", action="store_true")
    s.add_argument("--noshot", action="store_true"); s.add_argument("ids", nargs="*"); s.set_defaults(fn=cmd_qa)
    s = sp.add_parser("modes"); s.add_argument("html"); s.add_argument("--out"); s.add_argument("--pdf-show"); s.add_argument("--pdf-sheet"); s.set_defaults(fn=cmd_modes)
    s = sp.add_parser("shots"); s.add_argument("html"); s.add_argument("--out", required=True); s.add_argument("ids", nargs="*"); s.set_defaults(fn=cmd_shots)
    s = sp.add_parser("compare"); s.add_argument("a"); s.add_argument("b"); s.add_argument("--out", required=True); s.add_argument("ids", nargs="*"); s.set_defaults(fn=cmd_compare)
    s = sp.add_parser("preview-themes"); s.add_argument("deck"); s.add_argument("--out", required=True); s.add_argument("--themes"); s.add_argument("--ids")
    s.set_defaults(fn=cmd_preview_themes)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
