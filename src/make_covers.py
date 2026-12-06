"""Render the cover SVGs in cover/ to 1600x1600 PNGs via headless Edge (fonts and color emoji as on the cards).

python src/make_covers.py            -> every cover/*.svg -> cover/*.png
python src/make_covers.py cover/x.svg -> just that one

Since Dec 2026 the covers in cover/ are illustrated raster images (PNG, from the image generator); the earlier
SVG drafts are in archive/cover/. Only use this script for a new SVG cover.
"""
import subprocess
import sys
from pathlib import Path

import make_pnp as P

from paths import COVER, ROOT

HERE = ROOT


def render(svg):
    svg = Path(svg).resolve()
    page = svg.with_suffix(".render.html")
    page.write_text("<!doctype html><html><head><meta charset='utf-8'><style>html,body{margin:0;overflow:hidden}"
                    "svg{display:block;width:1600px;height:1600px}</style></head><body>"
                    + svg.read_text(encoding="utf-8") + "</body></html>", encoding="utf-8")
    png = svg.with_suffix(".png")
    before = png.stat().st_mtime if png.exists() else 0
    try:
        subprocess.run([P.EDGE, "--headless", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--window-size=1600,1600", f"--screenshot={png.resolve()}", page.resolve().as_uri()],
                       check=True, capture_output=True, timeout=120)
        import time
        for _ in range(240):  # Edge may hand off to a running instance and return before the screenshot exists
            if png.exists() and png.stat().st_mtime > before and png.stat().st_size > 0:
                time.sleep(0.5)
                break
            time.sleep(0.5)
    finally:
        page.unlink(missing_ok=True)
    print("wrote", png.relative_to(HERE))


if __name__ == "__main__":
    for f in (sys.argv[1:] or sorted(COVER.glob("*.svg"))):
        render(f)
