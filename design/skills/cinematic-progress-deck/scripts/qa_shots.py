#!/usr/bin/env python3
"""
Screenshot every scene of a deck for visual QA.

Usage: python qa_shots.py <deck.html> [outdir] [--sizes 1600x900,1190x690,900x700] [--wait 3000]

Opens each scene by hash (#1..#N, fresh page each time so the director replays),
saves <outdir>/s<N>_<W>.png, reports JS errors and whether the stage is centered
(left gap == right gap). Look at the PNGs before delivering the deck.
"""
import sys, os
from playwright.sync_api import sync_playwright
deck = os.path.abspath(sys.argv[1]); out = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else "qa"
sizes = "1600x900,1190x690"; wait = 3000
for i, a in enumerate(sys.argv):
    if a == "--sizes": sizes = sys.argv[i + 1]
    if a == "--wait": wait = int(sys.argv[i + 1])
os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); errs = []
    pg = b.new_page(); pg.goto("file://" + deck); pg.wait_for_timeout(800)
    n = pg.evaluate("document.querySelectorAll('.scene').length"); pg.close()
    for wh in sizes.split(","):
        w, h = map(int, wh.split("x"))
        for k in range(1, n + 1):
            pg = b.new_page(viewport={"width": w, "height": h}); pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.goto(f"file://{deck}#{k}"); pg.wait_for_timeout(wait)
            r = pg.evaluate("(()=>{const r=document.getElementById('stage').getBoundingClientRect();return [r.left, innerWidth-r.right]})()")
            if abs(r[0] - r[1]) > 2: print(f"scene {k} @{w}: stage NOT centered {r}")
            pg.screenshot(path=f"{out}/s{k}_{w}.png"); pg.close()
    print("scenes:", n, "errors:", errs or "none")
