"""Central paths of the repository, so the scripts in src/ can be run from anywhere.

Layout: rules/ (Markdown sources) · src/ (all scripts) · assets/ (art, icons, covers, backs) ·
print/<part>/ (generated rules and print & play HTML + PDF) · web/ (browser game) · docs/ · video/ · build/ (ignored).
"""
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
RULES = ROOT / "rules"
DOCS = ROOT / "docs"
WEB = ROOT / "web"
SIMS = ROOT / "simulations"
VIDEO = ROOT / "video"
BUILD = ROOT / "build"          # ignored: intermediate files (video_build/, hoerproben/)
ARCHIVE = ROOT / "archive"

ASSETS = ROOT / "assets"
ART = ASSETS / "art"              # SVG placeholders (gen_*.py)
ART_PRINT = ASSETS / "art_print"  # raster illustrations for print (make_art.py), committed master
ART_RASTER = ASSETS / "art_raster"  # originals from the image generator (ignored)
ICONS = ASSETS / "icons"
ICONS_SRC = ASSETS / "icons_src"
COVER = ASSETS / "cover"
BACKS = ASSETS / "backs"

PRINT = ROOT / "print"
PRINT_PARTS = {"base": PRINT / "base", "change-request": PRINT / "change-request",
               "hotfix": PRINT / "hotfix", "test-case": PRINT / "test-case", "drafts": PRINT / "drafts"}


def out_path(name):
    """Output file in print/<part>/, chosen by its name (pnp_v…/rules_v… = base game, …change-request…, …hotfix…, …test-case…,
    everything else = drafts)."""
    if "change-request" in name:
        part = "change-request"
    elif "test-case" in name:
        part = "test-case"
    elif "hotfix" in name:
        part = "hotfix"
    elif re.match(r"(pnp|rules)_v\d", name):
        part = "base"
    else:
        part = "drafts"
    d = PRINT_PARTS[part]
    d.mkdir(parents=True, exist_ok=True)
    return d / name


ASSET_DIRS = ("art_print", "art", "icons", "cover", "backs")


def fix_assets(html, out_file):
    """Generated HTML refers to assets as src="icons/…", "art_print/…", "cover/…"; rewrite those to paths relative to
    the output file (e.g. ../../assets/icons/…), so the HTML and the PDF printed from it find their images."""
    rel = Path(os.path.relpath(ASSETS, Path(out_file).parent)).as_posix()
    return re.sub(r'(src=["\'])(' + "|".join(ASSET_DIRS) + r')/', lambda m: f"{m.group(1)}{rel}/{m.group(2)}/", html)


def strip_assets(html):
    """Inverse of fix_assets: back to src="icons/…" etc. (used when copying the rules into web/rules/)."""
    return re.sub(r'(src=["\'])(?:\.\./)*assets/', r"\1", html)
