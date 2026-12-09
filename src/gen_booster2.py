"""Placeholder illustrations for the mini expansion "Testfall" / "Test Case" (booster2.py): roles Management and Training, award Year-End Closer.

python src/gen_booster2.py   -> art/<slug of the English card name>.svg (190x100, same style as gen_booster.py)
Replaced by a raster image as soon as art_print/<slug>.jpg exists (prompt: docs/illustration_prompts.md).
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


# Training: a trainer at a flip chart with a staircase of bars; a junior climbs the stairs, a star waits at the top
S[slug("Training")] = svg("#d3ecdf", flat(84, "#b9dcc8")
    + f'<rect x="18" y="16" width="56" height="50" fill="#fff" stroke="{INK}" stroke-width="1.5"/><path d="M30 84 L40 66 M62 84 L52 66" stroke="{INK}" stroke-width="1.5"/>'
    + "".join(f'<rect x="{24 + i * 12}" y="{58 - h}" width="9" height="{h}" fill="{c}"/>' for i, (h, c) in enumerate(((8, "#4a90d9"), (16, GOLD), (26, RED), (36, GREEN))))
    + f'<path d="M104 84 H120 V72 H136 V60 H152 V48 H176 V84 Z" fill="#fff" stroke="{INK}" stroke-width="1.2"/>'
    + person(92, 40, "#2c8a5a", arms=[(70, 34)], skin="b", hair="brown", style="bun", mood="grin", look=-3)
    + star(164, 38, 6) + star(178, 26, 4))

# Year-End Closer: a salesperson sprints through a finish line made of a December calendar sheet, contract in hand
S[slug("Year-End Closer")] = svg("#f3ece4", flat(84, "#e2d2a6")
    + f'<rect x="118" y="10" width="40" height="46" fill="#fff" stroke="{INK}" stroke-width="1.5"/><rect x="118" y="10" width="40" height="12" fill="{RED}" stroke="{INK}" stroke-width="1.5"/>'
    + text(138, 44, "31", 16, INK, 800, anchor="middle")
    + f'<path d="M110 84 V30 M166 84 V30" stroke="{INK}" stroke-width="1.6"/><path d="M110 60 H166" stroke="{RED}" stroke-width="2" stroke-dasharray="4 3"/>'
    + person(82, 38, GOLD, arms=[(112, 40), (58, 56)], skin="e", hair="black", style="short", mood="grin", look=3)
    + trophy(30, 40, .5) + star(176, 14, 6) + star(20, 18, 5))


if __name__ == "__main__":
    for name, content in S.items():
        (OUT / f"{name}.svg").write_text(content, encoding="utf-8")
    print(f"wrote {len(S)} SVGs")
