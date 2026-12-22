#!/usr/bin/env python3
"""Screenshot every scene of a scene-based deck (academy, progress, strategy) for visual QA.

  uv run -q --no-project --with playwright python shots.py <deck.html> [outdir]
        [--sizes 1600x900,1190x690] [--wait 3000] [--scenes 1,4,7] [--print]

Opens each scene by hash (#1..#N) in a fresh page so the scene's entrance replays, saves
<outdir>/s<N>_<W>.png, and reports JavaScript errors, network requests (the deck must be
offline) and a stage that is not centred. --print adds ?print=1 (academy decks: static view).
Uses an installed Chrome or Edge if Playwright's own Chromium is missing.
Read the PNGs before delivering: the script cannot judge crowding, hierarchy or tone.
Session decks built with the engine have their own checker: deck.py qa.
"""
import argparse, os, pathlib
from playwright.sync_api import sync_playwright

p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument("deck"); p.add_argument("out", nargs="?", default="qa")
p.add_argument("--sizes", default="1600x900,1190x690"); p.add_argument("--wait", type=int, default=3000)
p.add_argument("--scenes", default=""); p.add_argument("--print", action="store_true")
a = p.parse_args()
url = pathlib.Path(a.deck).resolve().as_uri() + ("?print=1" if a.print else "")
os.makedirs(a.out, exist_ok=True)


def launch(pw):
    for kw in ({}, {"channel": "chrome"}, {"channel": "msedge"}):
        try:
            return pw.chromium.launch(**kw)
        except Exception as e:
            err = e
    raise SystemExit(f"no browser: {err}")


with sync_playwright() as pw:
    b = launch(pw); errs, net = [], set()
    pg = b.new_page(); pg.goto(url); pg.wait_for_timeout(800)
    n = pg.evaluate("document.querySelectorAll('.scene').length"); pg.close()
    picks = [int(s) for s in a.scenes.split(",") if s] or range(1, n + 1)
    for wh in a.sizes.split(","):
        w, h = map(int, wh.split("x"))
        for k in picks:
            pg = b.new_page(viewport={"width": w, "height": h})
            pg.on("pageerror", lambda e, k=k: errs.append(f"scene {k}: {e}"))
            pg.on("request", lambda r: net.add(r.url) if not r.url.startswith(("file:", "data:", "blob:", "about:")) else None)
            pg.goto(f"{url}#{k}"); pg.wait_for_timeout(a.wait)
            r = pg.evaluate("(()=>{const s=document.getElementById('stage');if(!s)return null;const r=s.getBoundingClientRect();return [r.left, innerWidth-r.right]})()")
            if r and abs(r[0] - r[1]) > 2:
                print(f"scene {k} @{w}: stage not centred {r}")
            pg.screenshot(path=f"{a.out}/s{k}_{w}.png"); pg.close()
    print("scenes:", n, "| js errors:", errs or "none", "| network:", sorted(net) or "none")
