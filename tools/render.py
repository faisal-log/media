#!/usr/bin/env python3
"""Render an HTML card to PNG (1200x675 default). Usage: render.py in.html out.png [width height]"""
import sys, pathlib
from playwright.sync_api import sync_playwright
src, out = sys.argv[1], sys.argv[2]
w = int(sys.argv[3]) if len(sys.argv) > 3 else 1200
h = int(sys.argv[4]) if len(sys.argv) > 4 else 675
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
    pg.goto(pathlib.Path(src).resolve().as_uri())
    pg.wait_for_timeout(300)
    pg.screenshot(path=out)
    b.close()
