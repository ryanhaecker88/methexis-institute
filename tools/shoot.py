"""Screenshot helper for the Pier Pressure build.
usage: python3 shoot.py URL OUT [--w W] [--h H] [--wait MS] [--full] [--el SELECTOR] [--alpha] [--scale N] [--eval JS]
"""
import sys, argparse
from playwright.sync_api import sync_playwright
ap = argparse.ArgumentParser()
ap.add_argument('url'); ap.add_argument('out')
ap.add_argument('--w', type=int, default=1440); ap.add_argument('--h', type=int, default=900)
ap.add_argument('--wait', type=int, default=900); ap.add_argument('--full', action='store_true')
ap.add_argument('--el'); ap.add_argument('--alpha', action='store_true'); ap.add_argument('--scale', type=float, default=1)
ap.add_argument('--eval', action='append', default=[]); ap.add_argument('--after', type=int, default=0)
ap.add_argument('--reduce', action='store_true'); ap.add_argument('--nojs', action='store_true')
a = ap.parse_args()
with sync_playwright() as p:
    b = p.chromium.launch(args=["--enable-unsafe-swiftshader", "--use-angle=swiftshader", "--ignore-gpu-blocklist"])
    ctx = b.new_context(viewport={"width": a.w, "height": a.h}, device_scale_factor=a.scale,
                        reduced_motion='reduce' if a.reduce else 'no-preference', java_script_enabled=not a.nojs)
    pg = ctx.new_page()
    msgs = []
    pg.on("console", lambda m: msgs.append(f"[{m.type}] {m.text}"))
    pg.on("pageerror", lambda e: msgs.append(f"[pageerror] {e}"))
    pg.on("requestfailed", lambda r: msgs.append(f"[requestfailed] {r.url} {r.failure}"))
    pg.goto(a.url)
    pg.wait_for_timeout(a.wait)
    for js in a.eval:
        pg.evaluate(js)
    if a.after: pg.wait_for_timeout(a.after)
    target = pg.locator(a.el) if a.el else pg
    target.screenshot(path=a.out, omit_background=a.alpha, **({"full_page": a.full} if not a.el else {}))
    for m in msgs: print(m)
    b.close()
