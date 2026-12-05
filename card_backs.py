"""Card backs for 'Ship It! / Raus damit!' — language-neutral (no text): a white symbol on a coloured ground with a frame.

Three backs: main deck (hand cards), customers, special cards (roles, events, awards, quarters, BIS Core, player aids;
expansion: objectives and mottos too). Used by make_pnp.py / make_expansion.py for the duplex print-and-play files.
`python card_backs.py` writes backs/back_<kind>.svg and a PNG preview of all three.
"""
from pathlib import Path

HERE = Path(__file__).parent

# kind -> (ground colour, darker shade for the medallion and cut-outs)
COLORS = {
    "main": ("#1f3864", "#152847"),     # hand cards: navy
    "cust": ("#2c7a52", "#1e5a3b"),     # customers: green
    "special": ("#8a2f3c", "#64202b"),  # roles, events, awards, quarters …: wine red
}


def _rocket(dark):
    # "Ship it!": a rocket taking off
    return f"""
  <path d="M0,-128 C48,-92 58,-24 52,46 L-52,46 C-58,-24 -48,-92 0,-128 Z" fill="#fff"/>
  <path d="M-50,0 L-92,52 L-92,88 L-50,62 Z M50,0 L92,52 L92,88 L50,62 Z" fill="#fff"/>
  <circle cx="0" cy="-40" r="24" fill="{dark}" stroke="#fff" stroke-width="8"/>
  <rect x="-32" y="50" width="64" height="16" rx="5" fill="#fff"/>
  <path d="M-24,74 Q0,150 24,74 Q0,100 -24,74 Z" fill="#fff" opacity=".85"/>"""


def _city(dark):
    # customers: utilities and towns — a small skyline with a chimney
    win = "".join(f'<rect x="{x}" y="{y}" width="12" height="14" rx="2" fill="{dark}"/>'
                  for x, ys in ((-97, (-2, 28, 58)), (-73, (-2, 28, 58)),
                                (-27, (-60, -30, 0, 30, 60)), (1, (-60, -30, 0, 30, 60)),
                                (55, (-18, 12, 42)), (81, (-18, 12, 42)))
                  for y in ys)
    return f"""
  <rect x="-112" y="-24" width="62" height="114" rx="4" fill="#fff"/>
  <rect x="-42" y="-84" width="70" height="174" rx="4" fill="#fff"/>
  <rect x="40" y="-42" width="70" height="132" rx="4" fill="#fff"/>
  <rect x="80" y="-84" width="16" height="46" rx="3" fill="#fff"/>
  <circle cx="98" cy="-106" r="11" fill="#fff" opacity=".7"/><circle cx="114" cy="-128" r="8" fill="#fff" opacity=".5"/>
  <rect x="-128" y="92" width="256" height="10" rx="5" fill="#fff"/>
  {win}"""


def _star(dark):
    import math
    pts = []
    for i in range(10):
        r = 118 if i % 2 == 0 else 50
        a = math.pi / 5 * i - math.pi / 2
        pts.append(f"{r * math.cos(a):.1f},{r * math.sin(a) + 8:.1f}")
    return f'\n  <polygon points="{" ".join(pts)}" fill="#fff" stroke="#fff" stroke-width="10" stroke-linejoin="round"/>'


ICONS = {"main": _rocket, "cust": _city, "special": _star}


def svg(kind):
    """One card back, 63 x 88 mm (viewBox in 1/10 mm). The ground fills the whole card, so a small duplex offset only
    shows more of the same colour; the frame sits 4 mm inside the edge."""
    c, dark = COLORS[kind]
    # fine diagonal stripes as plain lines (PDF viewers render SVG <pattern> fills inconsistently)
    stripes = "".join(f'<line x1="{x}" y1="0" x2="{x + 880}" y2="880"/>' for x in range(-880, 630, 37))
    corners = "".join(f'<rect x="{x - 13}" y="{y - 13}" width="26" height="26" fill="#fff" transform="rotate(45 {x} {y})"/>'
                      for x, y in ((40, 40), (590, 40), (40, 840), (590, 840)))
    mids = "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{c}" stroke="#fff" stroke-width="5"/>'
                   for x, y in ((315, 40), (315, 840), (40, 440), (590, 440)))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 630 880" preserveAspectRatio="none">
<defs><clipPath id="clip-back"><rect width="630" height="880"/></clipPath></defs>
<rect width="630" height="880" fill="{c}"/>
<g clip-path="url(#clip-back)" stroke="#fff" stroke-opacity=".06" stroke-width="13">{stripes}</g>
<rect x="40" y="40" width="550" height="800" rx="6" fill="none" stroke="#fff" stroke-width="7"/>
<rect x="60" y="60" width="510" height="760" rx="20" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="3"/>
{corners}{mids}
<circle cx="315" cy="440" r="178" fill="{dark}" stroke="#fff" stroke-width="8"/>
<circle cx="315" cy="440" r="154" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="3"/>
<g transform="translate(315 440)">{ICONS[kind](dark)}
</g>
</svg>"""


def card(kind):
    """HTML for one back in the PnP grid (same 63 x 88 mm cell as the fronts)."""
    return f'<div class="card back">{svg(kind)}</div>'


EMPTY = '<div class="card back empty"></div>'

CSS = """
.card.back { padding: 0; border: none; }
.card.back::before { display: none; }
.card.back svg { width: 100%; height: 100%; display: block; }
.card.back.empty { background: none; }
"""


def duplex_pages(cards, kinds):
    """Fronts and backs interleaved for double-sided printing (flip on the long edge): after every sheet of 9 fronts
    comes the matching sheet of backs, each row mirrored left-right."""
    pages = []
    for i in range(0, len(cards), 9):
        front, kind = cards[i:i + 9], kinds[i:i + 9]
        pages.append('<section class="page"><div class="sheet">' + "".join(front) + "</div></section>")
        backs = []
        for r in range(3):
            for col in range(3):
                k = r * 3 + (2 - col)
                backs.append(card(kind[k]) if k < len(kind) else EMPTY)
        pages.append('<section class="page"><div class="sheet">' + "".join(backs) + "</div></section>")
    return pages


if __name__ == "__main__":
    out = HERE / "backs"
    out.mkdir(exist_ok=True)
    for k in COLORS:
        (out / f"back_{k}.svg").write_text(svg(k), encoding="utf-8")
        print("wrote", f"backs/back_{k}.svg")
