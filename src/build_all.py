"""Build everything in the right order: card table, print & play and rules (base game, Change Request, Hotfix, Testfall;
DE + EN), BIS tracker draft, browser-game data.

python src/build_all.py            -> everything

Not included (run by hand when needed): make_art.py (new raster art), icons.py (new icons), card_backs.py,
make_covers.py, gen_*.py (SVG placeholders), make_prompts.py / make_icon_prompts.py, make_video.py, simulate.py.
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = [
    ["build_cards.py"],
    ["make_pnp.py", "--lang", "en"],
    ["make_pnp.py", "--lang", "de"],
    ["make_rules_pdf.py", "--lang", "en"],
    ["make_rules_pdf.py", "--lang", "de"],
    ["make_expansion.py"],
    ["make_booster.py"],
    ["make_booster2.py"],
    ["make_tracker.py", "--lang", "en"],
    ["make_tracker.py", "--lang", "de"],
    ["export_web_data.py"],     # last: copies the rules HTML into web/rules/
]

if __name__ == "__main__":
    for step in STEPS:
        print(f"== {' '.join(step)}", flush=True)
        r = subprocess.run([sys.executable, "-X", "utf8", str(HERE / step[0]), *step[1:]])
        if r.returncode:
            sys.exit(f"{step[0]} failed with exit code {r.returncode}")
    print("done")
