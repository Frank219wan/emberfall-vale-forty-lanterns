"""Capture bounty screenshots from the built-in ?demo= staging modes.
Requires playwright + chromium:  python -m playwright install chromium
Usage: python capture-screenshots.py
The 4 shots are the bounty set: hero cover, rowing Miso across the lake
with a duck escort, the cozy campfire with the villagers, and the
signature lantern-lit moment.
"""
import pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent
SHOTS = [
    ("start", "01-hero-cover.png"),
    ("boat", "02-rowing-miso-lake.png"),
    ("cozy", "03-cozy-campfire-miso.png"),
    ("lantern", "04-lantern-lit.png"),
]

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
    for demo, name in SHOTS:
        url = (ROOT / "game" / "index.html").as_uri() + f"?demo={demo}"
        page.goto(url)
        page.wait_for_timeout(1400)  # let particles / route animation settle
        page.screenshot(path=str(ROOT / "screenshots" / name))
        print("captured", name)
    browser.close()
