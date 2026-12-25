"""Capture bounty screenshots from the built-in ?demo= staging modes.
Requires playwright + chromium:  python -m playwright install chromium
Usage: python capture-screenshots.py
The 4 shots are the bounty set, each selling one thing: the hero cover
(Sunspire approach at golden hour), night with all 40 lanterns lit,
rowing Miso across Lake Seral past the lighthouse, and the full map
with the quest route. JPG, each under the 256KiB cap. Also fails loudly
on console errors or any non-file:// request (game must be offline).
"""
import pathlib
import sys

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent
SHOTS = [
    ("hero", "01-hero-cover.jpg"),
    ("night", "02-forty-lanterns-night.jpg"),
    ("boat", "03-rowing-miso-lake.jpg"),
    ("map", "04-map-lantern-road.jpg"),
]

errors, external = [], []

with sync_playwright() as p:
    try:
        browser = p.chromium.launch()
    except Exception:
        # fall back to a full Chromium build if the headless shell is absent
        import glob, os
        cands = sorted(glob.glob(os.path.expanduser(
            "~/.cache/ms-playwright/chromium-*/chrome-linux64/chrome")))
        if not cands:
            raise
        browser = p.chromium.launch(executable_path=cands[-1])
    page = browser.new_page(viewport={"width": 1280, "height": 720})
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("request", lambda r: external.append(r.url)
            if not r.url.startswith("file://") else None)
    for demo, name in SHOTS:
        url = (ROOT / "game" / "index.html").as_uri() + f"?demo={demo}"
        page.goto(url)
        page.wait_for_timeout(1400)  # let particles / route animation settle
        out = ROOT / "screenshots" / name
        for quality in (88, 82, 76, 70, 62):
            page.screenshot(path=str(out), type="jpeg", quality=quality)
            if out.stat().st_size < 256 * 1024:
                break
        print("captured", name, out.stat().st_size // 1024, "KiB")
    browser.close()

if errors:
    print("CONSOLE ERRORS:", errors)
    sys.exit(1)
if external:
    print("EXTERNAL REQUESTS:", external)
    sys.exit(1)
print("zero console errors, zero external requests")
