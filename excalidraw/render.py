#!/usr/bin/env python3
"""Render Excalidraw scene JSON files to SVG + PNG using bundled @excalidraw/excalidraw exportToSvg in headless Chrome.
usage: render.py scene1.excalidraw [scene2.excalidraw ...] --out DIR"""
import sys, json, pathlib, asyncio
from playwright.sync_api import sync_playwright
args = sys.argv[1:]
out = pathlib.Path(args[args.index("--out")+1]); args = [a for i,a in enumerate(args) if a!="--out" and (i==0 or args[i-1]!="--out")]
out.mkdir(parents=True, exist_ok=True)
here = pathlib.Path(__file__).parent
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    pg = b.new_page(device_scale_factor=2)
    pg.goto((here/"src"/"index.html").as_uri())
    pg.wait_for_function("window.__ready===true", timeout=60000)
    for f in args:
        scene = json.loads(pathlib.Path(f).read_text())
        svg = pg.evaluate("s=>window.renderScene(s)", scene)
        name = pathlib.Path(f).stem
        (out/f"{name}.svg").write_text(svg)
        pg2 = b.new_page(device_scale_factor=2)
        pg2.set_content(f"<html><body style='margin:0;background:#fff'>{svg}</body></html>")
        el = pg2.query_selector("svg"); el.screenshot(path=str(out/f"{name}.png")); pg2.close()
        print("rendered", name)
    b.close()
