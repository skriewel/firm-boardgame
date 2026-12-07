"""Placeholder illustration for the mini expansion "Hotfix 2" (booster2.py): the role Management.

python src/gen_booster2.py   -> art/<slug of the English card name>.svg (190x100, same style as gen_booster.py)
Replaced by a raster image as soon as art_print/management.jpg exists (prompt: docs/illustration_prompts.md).
"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
OUT = Path(__file__).resolve().parent.parent / "assets" / "art"  # SVG output
sys.path.insert(0, str(HERE))
from gen_employees import INK, person, star, text  # noqa: E402
from gen_scenes import GOLD, GREEN, RED, flat, slug, svg, trophy  # noqa: E402

S = {}

# Management: points at a KPI chart whose only rising bar carries its own trophy
S[slug("Management")] = svg("#f3e6c4", flat(84, "#e2d2a6")
    + f'<rect x="96" y="14" width="78" height="56" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
    + "".join(f'<rect x="{104 + i * 16}" y="{64 - h}" width="10" height="{h}" fill="{c}"/>' for i, (h, c) in enumerate(((14, RED), (18, GOLD), (42, GREEN), (12, RED))))
    + trophy(141, 14, .45)
    + text(135, 24, "KPI", 7, INK, 800, anchor="middle")
    + person(58, 36, GOLD, arms=[(96, 34)], skin="c", hair="grey", style="short", mood="grin", look=3)
    + star(18, 18, 6) + star(30, 30, 4))


if __name__ == "__main__":
    for name, content in S.items():
        (OUT / f"{name}.svg").write_text(content, encoding="utf-8")
    print(f"wrote {len(S)} SVGs")
