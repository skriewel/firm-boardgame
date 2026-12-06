"""Illustrations for the expansion cards (expansion.py): roles, customers, events, awards, objectives, mottos.

python src/gen_expansion.py   -> art/<slug of the English card name>.svg (190x100, same style as gen_scenes.py)
"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
OUT = Path(__file__).resolve().parent.parent / "assets" / "art"  # SVG output
sys.path.insert(0, str(HERE))
from gen_employees import INK, SKIN, person, star, text, ticket  # noqa: E402
from gen_scenes import (BLUE, FIBRE, GOLD, GREEN, GREY, ORANGE, PURPLE, RED, bisbox, bolt, bubble, church, cloud,  # noqa: E402
                        drop, flame, flat, gastank, heatpipe, heatplant, hills, house, meeting_table, mini, office,
                        pylon, radiotower, rays, sign, slug, sun, svg, trophy, watertower, wire)

SKY = "#dbeefa"
S = {}


# ------------------------------------------------------------------ extra building blocks
def magnifier(x, y, r=10, rot=40):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><rect x="{r - 1}" y="-2.5" width="{r * 1.3}" height="5" rx="2" fill="#5a3b26" stroke="{INK}"/>'
            f'<circle r="{r}" fill="#dff1ff" fill-opacity=".6" stroke="{INK}" stroke-width="2.2"/></g>')


def bug(x, y, s=1, c=RED):
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="1">'
            f'<path d="M-6 -3 l-4 -3 M-6 0 h-5 M-6 3 l-4 3 M6 -3 l4 -3 M6 0 h5 M6 3 l4 3 M-2 -7 l-3 -4 M2 -7 l3 -4" fill="none"/>'
            f'<ellipse rx="6.5" ry="7.5" fill="{c}"/><line x1="0" y1="-7.5" x2="0" y2="7.5"/>'
            f'<circle cy="-8" r="3" fill="{INK}"/><circle cx="-3" cy="-1" r="1.3" fill="{INK}"/><circle cx="3" cy="3" r="1.3" fill="{INK}"/></g>')


def card_sheet(x, y, w=26, h=34, c="#fff", rot=0, lines=3):
    out = f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{c}" stroke="{INK}" stroke-width="1.2"/>'
    out += "".join(f'<line x1="{x + 4}" y1="{y + 8 + i * 6}" x2="{x + w - 4}" y2="{y + 8 + i * 6}" stroke="#aab2bd" stroke-width="1.4"/>' for i in range(lines))
    return out + "</g>"


def laptop(x, y, w=36, screen="#1b2230", label="", lc="#7fc8a9"):
    h = w * .6
    return (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" rx="2" fill="#26324a" stroke="{INK}" stroke-width="1.3"/>'
            f'<rect x="{x + 3}" y="{y - h + 3}" width="{w - 6}" height="{h - 6}" fill="{screen}"/>'
            f'<path d="M{x - 5} {y} h{w + 10} l-3 4 h-{w + 4}z" fill="#bfc6cc" stroke="{INK}" stroke-width="1.2"/>'
            + (text(x + w / 2, y - h / 2 + 2, label, w / 7, lc, 700, mono=True, anchor="middle") if label else ""))


def phone(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-5" y="-9" width="10" height="18" rx="2" fill="#26324a" stroke="{INK}"/>'
            f'<rect x="-3.5" y="-6.5" width="7" height="12" fill="#8ab4f8"/></g>')


def clipboard(x, y, w=30, h=38, rows=4, ticks=()):
    out = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="#a8702e" stroke="{INK}" stroke-width="1.3"/>'
           f'<rect x="{x + 3}" y="{y + 5}" width="{w - 6}" height="{h - 8}" fill="#fff"/>'
           f'<rect x="{x + w / 2 - 6}" y="{y - 3}" width="12" height="6" rx="1.5" fill="#bfc6cc" stroke="{INK}"/>')
    for i in range(rows):
        yy = y + 11 + i * (h - 14) / rows
        out += f'<line x1="{x + 11}" y1="{yy}" x2="{x + w - 6}" y2="{yy}" stroke="#aab2bd" stroke-width="1.4"/>'
        out += f'<rect x="{x + 5}" y="{yy - 2.5}" width="4" height="4" fill="none" stroke="{INK}" stroke-width=".8"/>'
        if i in ticks:
            out += f'<path d="M{x + 5} {yy - 1} l2 2 4 -5" stroke="{GREEN}" stroke-width="1.4" fill="none"/>'
    return out


def tree(x, y, h=40, c="#5f9e4f", lean=0):
    return (f'<g transform="rotate({lean} {x} {y})"><path d="M{x - 3} {y} L{x - 2} {y - h * .55} L{x + 2} {y - h * .55} L{x + 3} {y}Z" fill="#7a4e1c" stroke="{INK}" stroke-width="1.1"/>'
            f'<circle cx="{x}" cy="{y - h * .7}" r="{h * .3}" fill="{c}" stroke="{INK}" stroke-width="1.1"/>'
            f'<circle cx="{x - h * .22}" cy="{y - h * .55}" r="{h * .2}" fill="{c}" stroke="{INK}" stroke-width="1.1"/>'
            f'<circle cx="{x + h * .22}" cy="{y - h * .58}" r="{h * .21}" fill="{c}" stroke="{INK}" stroke-width="1.1"/></g>')


def server(x, y, w=22, h=40, c="#3a4256"):
    out = f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" rx="1.5" fill="{c}" stroke="{INK}" stroke-width="1.3"/>'
    for i in range(int((h - 4) // 7)):
        yy = y - h + 3 + i * 7
        out += (f'<rect x="{x + 2.5}" y="{yy}" width="{w - 5}" height="5" fill="#545e75"/>'
                f'<circle cx="{x + w - 5}" cy="{yy + 2.5}" r="1" fill="{"#7fe07f" if i % 3 else "#f2c14e"}"/>')
    return out


def db(x, y, w=30, h=30, c="#8ab4f8"):
    ry = w / 6
    return (f'<path d="M{x} {y - h} V{y} A{w / 2} {ry} 0 0 0 {x + w} {y} V{y - h}" fill="{c}" stroke="{INK}" stroke-width="1.4"/>'
            + "".join(f'<path d="M{x} {y - h + k * h / 3} A{w / 2} {ry} 0 0 0 {x + w} {y - h + k * h / 3}" fill="none" stroke="{INK}" stroke-width="1"/>' for k in (1, 2))
            + f'<ellipse cx="{x + w / 2}" cy="{y - h}" rx="{w / 2}" ry="{ry}" fill="#cfe2fb" stroke="{INK}" stroke-width="1.4"/>')


def calendar(x, y, w=44, h=44, head=RED, cross=(), circle=None):
    cell = (w - 8) / 7
    out = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="#fff" stroke="{INK}" stroke-width="1.4"/>'
           f'<rect x="{x}" y="{y}" width="{w}" height="{h * .2}" rx="2" fill="{head}"/>')
    for i in range(28):
        cx, cy = x + 4 + (i % 7) * cell, y + h * .26 + (i // 7) * cell * 1.05
        out += f'<rect x="{cx}" y="{cy}" width="{cell - 1}" height="{cell - 1}" fill="#eef0f3"/>'
        if i in cross:
            out += f'<path d="M{cx} {cy} l{cell - 1} {cell - 1} M{cx + cell - 1} {cy} l-{cell - 1} {cell - 1}" stroke="{RED}" stroke-width="1"/>'
        if i == circle:
            out += f'<circle cx="{cx + cell / 2 - .5}" cy="{cy + cell / 2 - .5}" r="{cell * .8}" fill="none" stroke="{GREEN}" stroke-width="1.4"/>'
    return out


def rocket(x, y, s=1, rot=0, flame_on=True):
    out = f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
    if flame_on:
        out += '<path d="M-5 14 Q0 30 5 14Z" fill="#f2c14e"/><path d="M-3 14 Q0 22 3 14Z" fill="#e07a2b"/>'
    out += (f'<path d="M-7 4 L-13 14 L-6 12Z M7 4 L13 14 L6 12Z" fill="{RED}" stroke="{INK}" stroke-width="1"/>'
            f'<path d="M0 -22 Q10 -10 7 14 H-7 Q-10 -10 0 -22Z" fill="#f4f4f4" stroke="{INK}" stroke-width="1.3"/>'
            f'<circle cy="-4" r="3.5" fill="#8ab4f8" stroke="{INK}"/></g>')
    return out


def van(x, y, c="#fff", label="BIS"):
    return (f'<path d="M{x} {y - 4} V{y - 24} H{x + 34} L{x + 44} {y - 14} V{y - 4}Z" fill="{c}" stroke="{INK}" stroke-width="1.3"/>'
            f'<path d="M{x + 35} {y - 22} L{x + 42} {y - 14} H{x + 35}Z" fill="#8ab4f8" stroke="{INK}" stroke-width=".8"/>'
            f'<rect x="{x}" y="{y - 13}" width="34" height="3" fill="{BLUE}"/>' + text(x + 15, y - 15, label, 6, BLUE, 800, anchor="middle")
            + "".join(f'<circle cx="{x + cx}" cy="{y - 3}" r="4.5" fill="#333" stroke="{INK}"/><circle cx="{x + cx}" cy="{y - 3}" r="1.6" fill="#bbb"/>' for cx in (9, 35)))


def plug(x, y, rot=0, c="#bfc6cc"):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><rect x="-6" y="-5" width="12" height="10" rx="2" fill="{c}" stroke="{INK}"/>'
            f'<path d="M6 -2.5 h5 M6 2.5 h5" stroke="{INK}" stroke-width="1.8"/></g>')


def socket(x, y, r=7):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="1.3"/>'
            f'<circle cx="{x - r * .35}" cy="{y}" r="1.1" fill="{INK}"/><circle cx="{x + r * .35}" cy="{y}" r="1.1" fill="{INK}"/>')


def party_hat(x, y, c=PURPLE):
    return (f'<path d="M{x - 6} {y} L{x} {y - 15} L{x + 6} {y}Z" fill="{c}" stroke="{INK}" stroke-width="1"/>'
            f'<circle cx="{x}" cy="{y - 15}" r="2" fill="#f2c14e"/>')


def sticky(x, y, c="#f6e27a", rot=0, s=12):
    return (f'<g transform="rotate({rot} {x + s / 2} {y + s / 2})"><rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{c}" stroke="{INK}" stroke-width=".7"/>'
            f'<line x1="{x + 2}" y1="{y + s * .4}" x2="{x + s - 2}" y2="{y + s * .4}" stroke="#8a7a3a" stroke-width=".9"/>'
            f'<line x1="{x + 2}" y1="{y + s * .65}" x2="{x + s * .6}" y2="{y + s * .65}" stroke="#8a7a3a" stroke-width=".9"/></g>')


def seal(x, y, r=12, c=RED, label=""):
    pts = " ".join(f"{x + (r if i % 2 else r * .82) * __import__('math').cos(i * 3.14159 / 12)},"
                   f"{y + (r if i % 2 else r * .82) * __import__('math').sin(i * 3.14159 / 12)}" for i in range(24))
    return (f'<polygon points="{pts}" fill="{c}" stroke="{INK}" stroke-width="1"/><circle cx="{x}" cy="{y}" r="{r * .62}" fill="none" stroke="#fff" stroke-width="1"/>'
            + (text(x, y + r * .22, label, r * .5, "#fff", 800, anchor="middle") if label else ""))


def coin(x, y, r=5):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e0b84a" stroke="{INK}" stroke-width="1"/><circle cx="{x}" cy="{y}" r="{r * .6}" fill="none" stroke="#b08a1e" stroke-width=".8"/>'


def fish(x, y, s=1, c="#6fa8dc", flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})"><path d="M-20 0 Q0 -14 18 0 Q0 14 -20 0Z" fill="{c}" stroke="{INK}" stroke-width="1.3"/>'
            f'<path d="M-18 0 L-30 -9 L-28 0 L-30 9Z" fill="{c}" stroke="{INK}" stroke-width="1.3"/>'
            f'<circle cx="10" cy="-2" r="2" fill="{INK}"/><path d="M14 3 q2 1 4 -1" stroke="{INK}" fill="none"/>'
            f'<path d="M-4 -9 q4 -6 10 -4" stroke="{INK}" fill="none"/></g>')


def puzzle(x, y, s=12, c="#7fc8a9", rot=0):
    k = s / 12
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({k})"><path d="M-6 -6 H-2 a2.5 2.5 0 1 1 4 0 H6 V-2 a2.5 2.5 0 1 1 0 4 V6 H-6Z" '
            f'fill="{c}" stroke="{INK}" stroke-width="1"/></g>')


def tripod(x, y):
    return (f'<g stroke="{INK}" stroke-width="1.4"><line x1="{x}" y1="{y - 30}" x2="{x - 10}" y2="{y}"/><line x1="{x}" y1="{y - 30}" x2="{x + 10}" y2="{y}"/>'
            f'<line x1="{x}" y1="{y - 30}" x2="{x + 2}" y2="{y}"/></g>'
            f'<rect x="{x - 7}" y="{y - 40}" width="14" height="9" rx="1.5" fill="{GOLD}" stroke="{INK}" stroke-width="1.2"/>'
            f'<rect x="{x - 12}" y="{y - 38}" width="6" height="5" fill="#26324a" stroke="{INK}"/>')


def town_hall(x, y, w=40):
    return (f'<rect x="{x}" y="{y - 26}" width="{w}" height="26" fill="#f3efe6" stroke="{INK}" stroke-width="1.2"/>'
            f'<path d="M{x - 3} {y - 25} L{x + w / 2} {y - 38} L{x + w + 3} {y - 25}Z" fill="{GREY}" stroke="{INK}" stroke-width="1.2"/>'
            f'<circle cx="{x + w / 2}" cy="{y - 30}" r="3" fill="#fff" stroke="{INK}" stroke-width=".8"/>'
            + "".join(f'<rect x="{x + 4 + i * (w - 8) / 4}" y="{y - 21}" width="{(w - 8) / 4 - 3}" height="8" fill="#8ab4f8"/>' for i in range(4))
            + f'<rect x="{x + w / 2 - 4}" y="{y - 10}" width="8" height="10" fill="#8a5a3a"/>')


def leaf(x, y, rot, c="#d9822b"):
    return f'<path d="M{x} {y} q4 -5 8 0 q-4 5 -8 0z" fill="{c}" stroke="{INK}" stroke-width=".5" transform="rotate({rot} {x + 4} {y})"/>'


def wind(x, y, w=30):
    return f'<path d="M{x} {y} h{w} q8 0 6 -6 q-2 -4 -6 -1" stroke="#9fb3c8" stroke-width="2" fill="none" stroke-linecap="round"/>'


def plan_sheet(x, y, w, h, rot=0):
    return (f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#eaf2fb" stroke="{INK}" stroke-width="1.2"/>'
            f'<path d="M{x + 4} {y + h * .3} H{x + w - 4} M{x + w * .35} {y + 4} V{y + h - 4} M{x + 4} {y + h * .75} L{x + w - 4} {y + h * .45}" stroke="{BLUE}" stroke-width="1"/>'
            f'<rect x="{x + w * .55}" y="{y + h * .55}" width="{w * .25}" height="{h * .25}" fill="none" stroke="{BLUE}" stroke-width="1"/></g>')


def mini_hat(x, y, c="#f2c14e"):
    return f'<path d="M{x - 5} {y - 1} Q{x} {y - 9} {x + 5} {y - 1}Z" fill="{c}" stroke="{INK}" stroke-width=".8"/><rect x="{x - 6}" y="{y - 2}" width="12" height="2" fill="{c}" stroke="{INK}" stroke-width=".6"/>'


def wrench(x, y, rot=0, k=1):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({k})"><rect x="-2.2" y="-4" width="4.4" height="20" rx="1.5" fill="#9aa3ad" stroke="{INK}"/>'
            f'<path d="M-7 -10 a7 7 0 1 0 14 0 l-3 0 v4 h-8 v-4z" fill="#9aa3ad" stroke="{INK}"/></g>')


# ================================================================== roles
S[slug("QA / Testing")] = svg("#ece4f6",
    card_sheet(118, 30, 44, 56, "#fff", 8, 5)
    + bug(146, 62, 1.1) + magnifier(140, 54, 15, 40)
    + person(56, 40, PURPLE, arms=[(112, 66)], skin="c", hair="black", style="ponytail", mood="grin", look=3, glasses=True)
    + bubble(6, 8, 56, 16, text(34, 19, "Läuft bei mir?", 6, GREY, 700, anchor="middle"))
    + star(178, 18, 7))

S[slug("Technical Project Lead")] = svg("#fbe9df", flat(86, "#e8cdb8")
    + office(150, 86, 32, 56, "#a8c0dc")
    + person(80, 40, ORANGE, arms=[(64, 44), (112, 70)], skin="a", hair="brown", style="short", mood="smile", look=-2, beard="brown")
    + phone(64, 40, 1.1)
    + f'<g transform="translate(104 62)"><rect width="22" height="16" rx="2" fill="#5a3b26" stroke="{INK}" stroke-width="1.2"/>'
      f'<path d="M7 0 v-3 h8 v3" fill="none" stroke="{INK}" stroke-width="1.2"/></g>'
    + text(116, 74, "🔧", 7, INK, anchor="middle")
    + bubble(8, 8, 50, 18, text(33, 20, "kurz klären…", 6, GREY, 700, anchor="middle"))
    + f'<path d="M100 30 Q125 10 148 26" stroke="{GREY}" stroke-width="1.2" fill="none" stroke-dasharray="3 2"/><path d="M148 26 l-6 0 3 -5z" fill="{GREY}"/>')

S[slug("Administration")] = svg("#eceef1",
    "".join(f'<rect x="{126 + i * 11}" y="{36 - (i % 2) * 2}" width="10" height="50" fill="{c}" stroke="{INK}" stroke-width="1.1"/>'
            f'<rect x="{128 + i * 11}" y="{44 - (i % 2) * 2}" width="6" height="12" fill="#fff"/>'
            for i, c in enumerate(("#8ab4f8", "#e57373", "#7fc8a9", "#f2c14e", "#c9a0e8")))
    + f'<rect x="120" y="86" width="64" height="4" fill="#8a5a3a"/>'
    + person(52, 40, GREY, arms=[(96, 58)], skin="e", hair="grey", style="bun", mood="flat", look=3, glasses=True)
    + clipboard(86, 44, 28, 36, 4, (0, 1))
    + bubble(66, 6, 60, 16, text(96, 17, "bis Freitag!", 6.5, RED, 800, anchor="middle")))

# ================================================================== customers
S[slug("Engineering Firm Oak & Partners")] = svg(SKY, hills(72)
    + pylon(160, 80, 46) + wire([(151, 40), (190, 46)]) + wire([(100, 32), (151, 40)])
    + tree(124, 82, 58, "#6d8f3a", 8)
    + f'<path d="M150 34 l3 -5 M146 30 l5 3" stroke="{RED}" stroke-width="2"/>'
    + person(52, 44, "#6b7f2a", arms=[(82, 66)], skin="b", hair="red", style="long", mood="smile", look=3)
    + f'<path d="M40 34 Q52 22 64 34Z" fill="#f2c14e" stroke="{INK}" stroke-width="1.2"/><rect x="38" y="33" width="28" height="3" fill="#f2c14e" stroke="{INK}"/>'
    + f'<rect x="76" y="58" width="14" height="18" rx="2" fill="#26324a" stroke="{INK}"/><rect x="78" y="60" width="10" height="14" fill="#c9e6b8"/>'
    + f'<path d="M90 60 Q106 40 116 36" stroke="{RED}" stroke-width="1.2" fill="none" stroke-dasharray="2 2"/>')

S[slug("Surveyors Plumb & Sons")] = svg(SKY, hills(74, "#b7d6a3", "#9cc98a")
    + radiotower(168, 78, 56) + tripod(60, 86)
    + f'<line x1="118" y1="30" x2="118" y2="86" stroke="{INK}" stroke-width="3.5"/>'
    + "".join(f'<line x1="118" y1="{30 + i * 7}" x2="118" y2="{33.5 + i * 7}" stroke="{RED}" stroke-width="2.5"/>' for i in range(8))
    + mini(132, 62, "#6b7f2a", "a", "#5a3b26") + mini_hat(132, 58)
    + person(30, 48, "#6b7f2a", arms=[(50, 52)], skin="d", hair="black", style="short", mood="smile", look=3)
    + f'<path d="M66 46 L114 46" stroke="{RED}" stroke-width=".8" stroke-dasharray="2 2"/>'
    + f'<path d="M86 50 v10" stroke="{INK}" stroke-width=".8"/><path d="M83 60 L86 66 L89 60Z" fill="{GOLD}" stroke="{INK}" stroke-width=".8"/>')

S[slug("Planning Office Criss & Cross")] = svg("#eef2e4",
    f'<path d="M60 86 L52 100 M140 86 L148 100" stroke="#5a3b26" stroke-width="3"/>'
    + f'<path d="M40 86 L160 86 L150 30 L50 30Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'
    + "".join(f'<path d="M{a} {b} L{c} {d}" stroke="{col}" stroke-width="1.6"/>'
              for a, b, c, d, col in ((60, 40, 140, 78, BLUE), (140, 38, 58, 80, RED), (54, 58, 150, 52, "#6b7f2a"),
                                      (90, 34, 112, 84, ORANGE), (120, 34, 80, 84, PURPLE)))
    + "".join(f'<circle cx="{x}" cy="{y}" r="2.5" fill="#fff" stroke="{INK}"/>' for x, y in ((100, 59), (85, 55), (114, 57), (98, 46)))
    + f'<path d="M30 20 l12 12 M30 32 l12 -12" stroke="{GREY}" stroke-width="2.5"/>'
    + f'<g transform="translate(168 20) rotate(40)"><rect x="-2" y="-14" width="4" height="26" fill="#f2c14e" stroke="{INK}"/><path d="M-2 12 L0 17 L2 12Z" fill="{INK}"/></g>'
    + bubble(146, 56, 36, 16, text(164, 67, "???", 7, GREY, anchor="middle")))

S[slug("Municipal IT Service Provider")] = svg("#e4e8f4", flat(86, "#c9d3e3")
    + town_hall(18, 86, 46) + server(108, 86, 22, 54) + server(134, 86, 22, 54) + server(160, 86, 22, 46)
    + f'<path d="M64 70 Q84 60 108 66" stroke="{BLUE}" stroke-width="2" fill="none"/><path d="M64 78 Q86 92 108 78" stroke="{ORANGE}" stroke-width="2" fill="none"/>'
    + bolt(30, 20, .7) + drop(52, 20, .8)
    + f'<path d="M86 22 a10 10 0 0 1 16 0 M82 18 a16 16 0 0 1 24 0" stroke="{BLUE}" stroke-width="1.6" fill="none"/><circle cx="94" cy="26" r="2" fill="{BLUE}"/>')

S[slug("Systems House Grid & Works")] = svg("#e4e8f4", flat(86, "#c9d3e3")
    + office(70, 86, 50, 62, "#7d93c4") + pylon(20, 86, 50) + radiotower(170, 86, 50, False)
    + "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#fff" stroke="{BLUE}" stroke-width="1.6"/>' for x, y in ((40, 30), (150, 26), (95, 14), (140, 60), (45, 62)))
    + "".join(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{BLUE}" stroke-width="1.2" stroke-dasharray="3 2"/>'
              for a, b, c, d in ((44, 30, 91, 15), (99, 15, 146, 25), (40, 34, 45, 58), (146, 30, 140, 56), (49, 62, 70, 60), (120, 60, 136, 60)))
    + text(95, 82, "NETZ &amp; WERK", 5.5, "#fff", 800, anchor="middle"))

S[slug("Municipal Utility Posemuckel")] = svg(SKY, hills(72)
    + house(30, 82, 16, 12) + church(54, 80) + house(76, 84, 14, 11, "#a33b3b") + watertower(170, 82, 20)
    + pylon(140, 84, 36) + wire([(131, 54), (190, 50)])
    + f'<g transform="translate(70 22) rotate(-6)"><path d="M0 0 L-28 -6 L-28 10Z" fill="none"/>'
      f'<rect x="-64" y="-6" width="46" height="13" fill="#fff" stroke="{INK}" stroke-width="1"/>'
      + text(-41, 3, "PILOT", 7, RED, 800, anchor="middle")
      + f'<line x1="-18" y1="0" x2="0" y2="0" stroke="{INK}" stroke-width=".8"/>'
      f'<path d="M0 -3 H22 Q30 0 22 3 H0Z" fill="{RED}" stroke="{INK}" stroke-width="1"/><path d="M8 -3 L4 -12 H9 L14 -3Z M8 3 L4 12 H9 L14 3Z" fill="#c9d3e3" stroke="{INK}" stroke-width="1"/>'
      f'<path d="M0 -3 L-4 -8 H1 L4 -3Z" fill="#c9d3e3" stroke="{INK}" stroke-width=".8"/></g>'
    + cloud(150, 18, .8))

S[slug("Municipal Utility Dingenskirchen")] = svg("#fbeee4", hills(74, "#c9d8a2", "#b0c58a")
    + heatplant(120, 84, 40, 22) + heatpipe(20, 120, 88)
    + house(24, 82, 16, 12) + church(48, 80)
    + f'<g transform="translate(72 44)"><rect width="34" height="28" rx="3" fill="#d8d0b8" stroke="{INK}" stroke-width="1.3"/>'
      f'<rect x="4" y="4" width="26" height="18" rx="2" fill="#163016"/>'
      + text(17, 15, "BIS 1.0", 5.5, "#7fe07f", 700, mono=True, anchor="middle")
      + f'<rect x="10" y="28" width="14" height="5" fill="#bdb49b" stroke="{INK}"/></g>'
    + sign(6, 20, "seit 1998", 46, "#fff"))

# ================================================================== events
S[slug("Municipal Heat Planning")] = svg("#fbeee4",
    f'<rect x="10" y="10" width="110" height="80" fill="#f6f1e2" stroke="{INK}" stroke-width="1.4"/>'
    + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#e2d9c2" stroke="#a89a78" stroke-width=".7"/>' for x, y, w, h in
              ((18, 18, 20, 14), (44, 16, 26, 18), (78, 20, 30, 12), (20, 44, 30, 16), (60, 46, 18, 20), (86, 42, 26, 22), (24, 70, 24, 12), (64, 74, 40, 10)))
    + f'<path d="M14 38 H116 M56 12 V86 M14 66 H116" stroke="#e07a2b" stroke-width="3" opacity=".85"/>'
    + text(56, 40.5, "♨", 9, RED, anchor="middle") + text(104, 68.5, "♨", 9, RED, anchor="middle")
    + person(158, 44, "#a33b3b", arms=[(124, 40)], skin="a", hair="blond", style="long", mood="smile", look=-3)
    + f'<line x1="124" y1="40" x2="104" y2="36" stroke="{INK}" stroke-width="1.5"/>' + flame(176, 18, .8))

S[slug("Skills Shortage")] = svg("#f3ece4", flat(84, "#d9cbb5")
    + "".join(f'<g transform="translate({x} 84)"><rect x="-9" y="-20" width="18" height="4" fill="#5a3b26" stroke="{INK}"/>'
              f'<rect x="-8" y="-38" width="3" height="20" fill="#5a3b26"/><path d="M-8 -16 V0 M8 -16 V0" stroke="#5a3b26" stroke-width="2.5"/></g>' for x in (30, 66, 102))
    + f'<rect x="124" y="12" width="56" height="44" fill="#fff" stroke="{INK}" stroke-width="1.4"/><rect x="124" y="12" width="56" height="10" fill="{RED}"/>'
    + text(152, 20, "WIR SUCHEN", 6, "#fff", 800, anchor="middle")
    + mini(140, 30, "#ddd", "a") + text(140, 32, "?", 6, INK, anchor="middle")
    + mini(164, 30, "#ddd", "a") + text(164, 32, "?", 6, INK, anchor="middle")
    + f'<line x1="152" y1="56" x2="152" y2="84" stroke="{GREY}" stroke-width="2"/>'
    + f'<g transform="translate(70 76)"><circle r="7" fill="none" stroke="#a8702e" stroke-width="1.2"/><circle r="4.5" fill="none" stroke="#a8702e"/>'
      f'<path d="M-6 -3 Q0 4 6 -3 M-5 3 Q0 -4 5 4" stroke="#a8702e" fill="none"/></g>' + wind(30, 66, 18))

S[slug("Release Postponed")] = svg("#e3edf8", flat(86, "#c9d3e3")
    + f'<path d="M40 86 V40 M60 86 V40 M40 50 H60 M40 66 H60" stroke="{GREY}" stroke-width="2.5"/>'
    + rocket(80, 62, 1.15, 0, False)
    + f'<rect x="66" y="80" width="28" height="6" fill="{GREY}"/>'
    + calendar(126, 12, 50, 46, RED, (3, 4, 5, 6, 7, 8, 9), 26)
    + f'<path d="M134 32 Q150 52 165 50" stroke="{GREY}" stroke-width="1.4" fill="none" stroke-dasharray="3 2"/>'
    + f'<g transform="translate(146 76)"><path d="M-12 8 Q-14 0 -6 0 H6 Q10 0 10 8Z" fill="#c9a27a" stroke="{INK}"/>'
      f'<circle cx="0" cy="-2" r="7" fill="#e0b84a" stroke="{INK}"/><path d="M0 -2 a3 3 0 1 1 3 3" stroke="{INK}" fill="none"/>'
      f'<path d="M8 2 l4 -8 M10 2 l6 -6" stroke="{INK}"/></g>'
    + sign(8, 12, "verschoben", 54, "#f2c14e"))

S[slug("Penetration Test")] = svg("#e4e8f4",
    server(120, 88, 26, 62) + server(150, 88, 26, 62)
    + f'<g transform="translate(148 50)"><rect x="-12" y="-6" width="24" height="20" rx="3" fill="#e0b84a" stroke="{INK}" stroke-width="1.5"/>'
      f'<path d="M-7 -6 V-13 a7 7 0 0 1 14 0 V-6" fill="none" stroke="{INK}" stroke-width="2.5"/><circle cy="3" r="2.5" fill="{INK}"/></g>'
    + person(56, 40, "#3a3a3a", arms=[(116, 54)], skin="b", hair="dark", style="short", mood="grin", look=3)
    + f'<path d="M40 40 Q38 18 56 16 Q74 18 72 40 Q70 30 56 28 Q42 30 40 40Z" fill="#3a3a3a" stroke="{INK}" stroke-width="1.2"/>'
    + f'<path d="M116 54 L138 53" stroke="{GREY}" stroke-width="1.8"/>'
    + clipboard(8, 56, 24, 30, 3, (0,)) + text(20, 52, "beauftragt", 5, GREEN, 800, anchor="middle"))

S[slug("License Audit")] = svg("#fbf1dc",
    "".join(card_sheet(100 + (i % 3) * 3, 70 - i * 8, 50, 16, "#fff", (i % 2) * 3 - 1, 1) for i in range(6))
    + "".join(card_sheet(156 + (i % 2) * 2, 76 - i * 8, 26, 12, "#fff", 0, 1) for i in range(2))
    + person(46, 42, "#3a3a3a", arms=[(92, 44), (26, 70)], skin="a", hair="grey", style="bald", mood="flat", look=3, glasses=True)
    + magnifier(98, 40, 11, 40)
    + f'<path d="M38 56 L46 62 L54 56" fill="#fff" stroke="{INK}" stroke-width="1"/><path d="M45 58 h2 l1 12 -2 3 -2 -3z" fill="{RED}"/>'
    + text(170, 30, "§", 22, RED, 800, anchor="middle"))

S[slug("Christmas Party")] = svg("#1f3864",
    "".join(f'<circle cx="{x}" cy="{y}" r="1.2" fill="#fff"/>' for x, y in ((14, 12), (40, 30), (70, 8), (110, 20), (140, 10), (170, 30), (180, 8), (24, 50), (96, 42)))
    + f'<path d="M150 86 L130 86 L144 66 L134 66 L148 46 L140 46 L154 24 L168 46 L160 46 L174 66 L164 66 L178 86Z" fill="#2c8a5a" stroke="{INK}" stroke-width="1.2"/>'
    + f'<rect x="150" y="86" width="8" height="8" fill="#5a3b26"/>' + star(154, 22, 6)
    + "".join(f'<circle cx="{x}" cy="{y}" r="2.2" fill="{c}"/>' for x, y, c in ((146, 56, RED), (162, 62, "#f2c14e"), (142, 76, "#8ab4f8"), (166, 80, RED)))
    + f'<rect x="0" y="86" width="190" height="14" fill="#e8eef5"/>'
    + meeting_table(20, 74, 96, 4)
    + "".join(party_hat(28 + i * 26.7, 57, c) for i, c in enumerate((PURPLE, RED, GOLD, GREEN)))
    + f'<g transform="translate(56 6)"><rect width="46" height="34" rx="2" fill="#fff" stroke="{INK}" stroke-width="1.2"/>'
      + text(23, 10, "Termin?", 6, INK, 800, anchor="middle")
      + "".join(f'<rect x="{4 + i * 10}" y="15" width="8" height="6" fill="{"#e57373" if i != 3 else "#7fc8a9"}"/>' for i in range(4))
      + text(23, 30, "→ März", 6, RED, 800, anchor="middle") + '</g>')

S[slug("Autumn Storm")] = svg("#c9d3df", hills(74, "#a9b98a", "#8fa070")
    + pylon(30, 82, 50) + pylon(160, 82, 50)
    + f'<path d="M21 38 Q70 50 92 62 L102 66 Q130 54 151 38" stroke="{GREY}" stroke-width="1" fill="none"/>'
    + tree(70, 86, 64, "#c28a2b", 52)
    + "".join(bolt(x, y, .5) for x, y in ((96, 56), (108, 60)))
    + "".join(leaf(x, y, r, c) for x, y, r, c in ((120, 20, 30, "#d9822b"), (140, 30, -20, "#c0562b"), (100, 14, 60, "#e0b84a"), (170, 18, 10, "#d9822b"), (60, 20, -40, "#c0562b")))
    + wind(110, 26, 40) + wind(20, 14, 34) + cloud(150, 12, 1, "#9aa7b8"))

S[slug("New Org Chart")] = svg("#eceef1",
    "".join(f'<rect x="{x}" y="{y}" width="26" height="14" rx="2" fill="{c}" stroke="{INK}" stroke-width="1.2"/>'
            for x, y, c in ((82, 10, "#8ab4f8"), (36, 44, "#7fc8a9"), (82, 44, "#f2c14e"), (128, 44, "#e57373"), (36, 76, "#c9a0e8"), (128, 76, "#7fc8a9")))
    + f'<path d="M95 24 V34 M49 34 H141 M49 34 V44 M95 34 V44 M141 34 V44 M49 58 V76 M141 58 V76" stroke="{INK}" stroke-width="1.2" fill="none"/>'
    + f'<path d="M66 50 Q74 38 82 48" stroke="{RED}" stroke-width="1.6" fill="none"/><path d="M82 48 l-5 0 3 -4z" fill="{RED}"/>'
    + f'<path d="M126 52 Q118 64 108 56" stroke="{RED}" stroke-width="1.6" fill="none"/><path d="M108 56 l5 -1 -2 5z" fill="{RED}"/>'
    + f'<path d="M64 84 Q95 100 126 84" stroke="{RED}" stroke-width="1.6" fill="none"/><path d="M126 84 l-6 1 3 -5z" fill="{RED}"/>'
    + text(95, 76, "= alt", 7, GREY, 800, anchor="middle")
    + sticky(156, 8, "#f6e27a", 8, 22) + text(167, 22, "v12", 6, INK, 800, anchor="middle"))

S[slug("Intern Deletes the Test Database")] = svg("#fde8ec",
    db(126, 70, 40, 34, "#d6dde6") + f'<path d="M134 52 l24 -14 M134 38 l24 14" stroke="{RED}" stroke-width="3"/>'
    + "".join(f'<rect x="{x}" y="{y}" width="5" height="5" fill="#8ab4f8" stroke="{INK}" stroke-width=".6" transform="rotate({r} {x} {y})"/>'
              for x, y, r in ((170, 20, 20), (178, 40, -15), (120, 14, 40), (174, 66, 10)))
    + laptop(66, 86, 40, "#1b2230", "DROP", RED)
    + person(36, 42, "#7fc8a9", arms=[(70, 78)], skin="e", hair="blond", style="spiky", mood="open", look=3)
    + f'<path d="M24 26 l-4 -6 M36 22 v-7 M48 26 l4 -6" stroke="{INK}" stroke-width="1.4"/>'
    + f'<rect x="10" y="62" width="20" height="6" fill="#fff" stroke="{INK}" stroke-width=".8"/>' + text(20, 66.6, "PRAKTI", 3.8, INK, 800, anchor="middle"))

# ================================================================== awards
S[slug("Release Hero")] = svg("#fbf1dc", rays(95, 56)
    + rocket(62, 54, 1.6, 20)
    + "".join(f'<rect x="{112 + (i % 2) * 3}" y="{86 - i * 7}" width="40" height="7" fill="{c}" stroke="{INK}" stroke-width="1"/>'
              for i, c in enumerate(("#8ab4f8", "#7fc8a9", "#f2c14e", "#e57373", "#c9a0e8")))
    + text(134, 54, "⚙2+", 8, INK, 800, anchor="middle") + trophy(134, 40, .8)
    + cloud(30, 86, 1.1, "#eee") + cloud(56, 92, .9, "#f4f4f4"))

S[slug("Field Service Pro")] = svg(SKY, hills(70)
    + van(110, 90) + pylon(30, 80, 40) + gastank(176, 80, 9)
    + person(76, 42, ORANGE, arms=[(100, 54)], skin="d", hair="black", style="short", mood="grin", look=3)
    + f'<path d="M62 34 Q76 18 90 34Z" fill="#f2c14e" stroke="{INK}" stroke-width="1.2"/><rect x="60" y="32" width="32" height="3" fill="#f2c14e" stroke="{INK}"/>'
    + f'<rect x="96" y="44" width="16" height="22" rx="2" fill="#26324a" stroke="{INK}"/><rect x="98" y="46" width="12" height="17" fill="#c9e6b8"/>'
    + f'<path d="M101 52 l3 3 5 -6" stroke="{GREEN}" stroke-width="1.6" fill="none"/>' + trophy(160, 36, .55))

S[slug("Key Account Hero")] = svg("#fbf1dc", rays(95, 50)
    + office(126, 92, 46, 80, "#7d93c4")
    + f'<rect x="128" y="6" width="42" height="12" rx="2" fill="{GOLD}" stroke="{INK}"/>' + text(149, 15, "★6+", 8, "#fff", 800, anchor="middle")
    + person(52, 40, "#26324a", arms=[(100, 64)], skin="a", hair="dark", style="short", mood="grin", look=3)
    + f'<path d="M44 54 L52 62 L60 54" fill="#fff" stroke="{INK}" stroke-width="1"/><path d="M50 56 h4 l1 12 -3 4 -3 -4z" fill="{RED}" stroke="{INK}" stroke-width=".8"/>'
    + f'<path d="M100 64 L122 64" stroke="#3a3a3a" stroke-width="7" stroke-linecap="round"/><circle cx="110" cy="64" r="5" fill="{SKIN["c"]}" stroke="{INK}" stroke-width="1.2"/>'
    + star(30, 20, 6) + star(96, 18, 5))

S[slug("License Champion")] = svg("#fbf1dc", rays(95, 56)
    + "".join(f'<g transform="rotate({r} 95 {y})"><rect x="64" y="{y}" width="62" height="12" fill="#fff" stroke="{INK}" stroke-width="1.1"/>'
              f'<line x1="70" y1="{y + 6}" x2="104" y2="{y + 6}" stroke="#aab2bd" stroke-width="1.4"/><circle cx="116" cy="{y + 6}" r="3.5" fill="{RED}"/></g>'
              for y, r in ((80, 2), (68, -2), (56, 3), (44, -1)))
    + f'<path d="M76 41 L76 24 L86 34 L95 18 L104 34 L114 24 L114 41Z" fill="#e0b84a" stroke="{INK}" stroke-width="1.5"/>'
    + "".join(coin(x, y) for x, y in ((40, 84), (50, 86), (45, 76), (148, 84), (140, 78), (156, 74))))

S[slug("Customer Variety")] = svg(SKY, flat(84, "#9cc98a")
    + house(8, 84, 16, 12) + watertower(42, 84, 20) + office(58, 84, 20, 40, "#7d93c4") + heatplant(84, 84, 24, 16)
    + radiotower(128, 84, 46, False) + town_hall(140, 84, 36)
    + "".join(f'<path d="M{x} {y} q-6 0 -6 6 q0 5 6 11 q6 -6 6 -11 q0 -6 -6 -6z" fill="{c}" stroke="{INK}" stroke-width="1"/><circle cx="{x}" cy="{y + 6}" r="2" fill="#fff"/>'
              for x, y, c in ((16, 40, RED), (42, 14, BLUE), (68, 24, GREEN), (100, 16, ORANGE), (128, 14, PURPLE), (158, 22, GOLD))))

# ================================================================== objectives
S[slug("Municipal Caretaker")] = svg("#e9f3e6", hills(74)
    + house(96, 84, 18, 14) + church(122, 82) + house(146, 86, 16, 12, "#a33b3b") + watertower(176, 84, 18)
    + person(46, 42, GREEN, arms=[(80, 60)], skin="a", hair="brown", style="ponytail", mood="smile", look=3)
    + f'<g transform="translate(78 54) rotate(-10)"><path d="M0 0 h16 v12 h-16z" fill="{GREY}" stroke="{INK}"/><path d="M16 2 L28 -4" stroke="{GREY}" stroke-width="3"/></g>'
    + "".join(f'<line x1="{x}" y1="{y}" x2="{x + 2}" y2="{y + 6}" stroke="#5b8bd0" stroke-width="1.4"/>' for x, y in ((106, 46), (112, 50), (100, 52)))
    + "".join(f'<path d="M{x} {y} c-3 -4 -8 0 0 6 c8 -6 3 -10 0 -6z" fill="#e57373"/>' for x, y in ((130, 30), (160, 40))))

S[slug("Release Cadence")] = svg("#e3edf8",
    f'<path d="M36 90 L50 14 H62 L76 90Z" fill="#a8702e" stroke="{INK}" stroke-width="1.5"/>'
    + f'<line x1="56" y1="80" x2="44" y2="22" stroke="{INK}" stroke-width="2.5"/><rect x="42" y="36" width="8" height="6" fill="#e0b84a" stroke="{INK}"/>'
    + f'<path d="M30 20 q-6 6 0 12 M82 20 q6 6 0 12" stroke="{GREY}" stroke-width="1.4" fill="none"/>'
    + "".join(rocket(x, 54, .75, 0, i == 3) + f'<rect x="{x - 8}" y="70" width="16" height="4" fill="{GREY}"/>' for i, x in enumerate((100, 124, 148, 172)))
    + "".join(text(x, 84, l, 7, INK, 800, anchor="middle") for x, l in ((100, "Q1"), (124, "Q2"), (148, "Q3"), (172, "Q4"))))

S[slug("Ticket Discipline")] = svg("#ece4f6",
    f'<rect x="0" y="76" width="190" height="24" fill="#c9a27a"/><rect x="0" y="76" width="190" height="3" fill="#b08a62"/>'
    + f'<path d="M60 76 V56 H130 V76" fill="#fff" stroke="{INK}" stroke-width="1.5"/><path d="M60 56 L70 44 H120 L130 56" fill="#e6e0ef" stroke="{INK}" stroke-width="1.5"/>'
    + ticket(86, 60, -4, 18, 10) + text(95, 52, "1", 9, GREEN, 800, anchor="middle")
    + f'<g transform="translate(154 52)"><circle r="16" fill="#fff" stroke="{INK}" stroke-width="1.5"/><path d="M0 0 V-10 M0 0 L8 4" stroke="{INK}" stroke-width="2"/></g>'
    + f'<rect x="14" y="40" width="30" height="36" fill="#7fc8a9" stroke="{INK}" stroke-width="1.2"/><rect x="18" y="44" width="22" height="3" fill="#fff"/>'
    + f'<path d="M22 58 l5 5 9 -11" stroke="#fff" stroke-width="3" fill="none"/>')

S[slug("Sector Spread")] = svg("#e9f3e6",
    "".join(f'<path d="M95 52 L{95 + 38 * __import__("math").cos(a0)} {52 + 38 * __import__("math").sin(a0)} '
            f'A38 38 0 0 1 {95 + 38 * __import__("math").cos(a0 + 1.2566)} {52 + 38 * __import__("math").sin(a0 + 1.2566)}Z" fill="{c}" stroke="{INK}" stroke-width="1.3"/>'
            for a0, c in ((-1.5708, "#f6e7b0"), (-.3142, "#fbe0c4"), (.9425, "#d5e6f7"), (2.1991, "#f6d0c6"), (3.4558, "#fde3cf")))
    + bolt(108, 28, .8) + flame(130, 60, .8) + drop(96, 82, .9) + text(64, 66, "♨", 12, RED, anchor="middle")
    + f'<g transform="translate(78 32)"><path d="M-6 4 a8 8 0 0 1 12 0 M-9 1 a12 12 0 0 1 18 0" stroke="{FIBRE}" stroke-width="1.8" fill="none"/><circle cy="6" r="1.8" fill="{FIBRE}"/></g>'
    + f'<circle cx="95" cy="52" r="5" fill="#fff" stroke="{INK}"/>' + star(20, 20, 6) + star(170, 80, 6))

S[slug("Innovation Driver")] = svg("#f3ece4",
    "".join(f'<line x1="{60 + 10 * __import__("math").sin(i * .6)}" y1="{14 + i * 6}" x2="{60 - 10 * __import__("math").sin(i * .6)}" y2="{14 + i * 6}" stroke="#aab2bd" stroke-width="1.6"/>' for i in range(13))
    + f'<path d="' + "M60 14 " + " ".join(f'L{60 + 10 * __import__("math").sin(i * .3)} {14 + i * 3}' for i in range(1, 25)) + f'" stroke="{PURPLE}" stroke-width="3" fill="none"/>'
    + f'<path d="' + "M60 14 " + " ".join(f'L{60 - 10 * __import__("math").sin(i * .3)} {14 + i * 3}' for i in range(1, 25)) + f'" stroke="{GREEN}" stroke-width="3" fill="none"/>'
    + f'<g transform="translate(130 46)"><path d="M-14 0 a14 14 0 1 1 28 0 q0 8 -7 14 v6 h-14 v-6 q-7 -6 -7 -14z" fill="#f6e27a" stroke="{INK}" stroke-width="1.5"/>'
      f'<rect x="-7" y="20" width="14" height="7" fill="#bfc6cc" stroke="{INK}"/><path d="M-4 8 l4 -10 4 10" stroke="#b08a1e" stroke-width="1.4" fill="none"/></g>'
    + "".join(f'<line x1="{130 + 22 * dx}" y1="{40 + 22 * dy}" x2="{130 + 30 * dx}" y2="{40 + 30 * dy}" stroke="#e0b84a" stroke-width="2"/>'
              for dx, dy in ((1, 0), (-1, 0), (0, -1), (.7, -.7), (-.7, -.7))))

S[slug("Full Team")] = svg("#eef0f3", flat(88, "#d5d9e0")
    + person(46, 44, BLUE, skin="a", hair="brown", style="short", mood="grin", look=1)
    + person(144, 44, ORANGE, skin="d", hair="black", style="curly", mood="smile", look=-1)
    + person(95, 38, GREEN, arms=[(60, 64), (130, 64)], skin="e", hair="red", style="long", mood="grin")
    + f'<rect x="8" y="14" width="34" height="13" rx="2" fill="#fff" stroke="{INK}"/>' + text(25, 23.5, "3 / 3", 7, GREEN, 800, anchor="middle"))

S[slug("Big Fish")] = svg("#cfe6f3",
    f'<rect y="60" width="190" height="40" fill="#6fa8dc"/><path d="M0 60 q10 -4 20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0" fill="none" stroke="#fff" stroke-width="1.2"/>'
    + f'<path d="M10 62 H70 L64 74 H16Z" fill="#a8702e" stroke="{INK}" stroke-width="1.3"/>'
    + person(40, 30, "#c0562b", arms=[(64, 40)], skin="b", hair="grey", style="short", mood="grin", look=3, beard="grey")
    + f'<rect x="20" y="62" width="40" height="0" />'
    + f'<path d="M64 40 Q110 0 150 30" stroke="{INK}" stroke-width="1.6" fill="none"/><path d="M150 30 V58" stroke="{INK}" stroke-width=".8"/>'
    + fish(140, 76, 1.5, "#5b8bd0", True)
    + f'<circle cx="166" cy="78" r="9" fill="{GOLD}" stroke="{INK}"/>' + text(166, 81, "★7", 7, "#fff", 800, anchor="middle")
    + fish(30, 90, .5, "#9ac6e8"))

S[slug("Interface Champion")] = svg("#f3ece4",
    f'<rect x="80" y="30" width="44" height="40" rx="4" fill="#3a4256" stroke="{INK}" stroke-width="1.5"/>' + text(102, 54, "BIS", 11, "#fff", 800, anchor="middle")
    + "".join(socket(x, y, 4) for x, y in ((88, 36), (116, 36), (88, 64), (116, 64)))
    + "".join(f'<path d="M{a} {b} C{c} {d} {e} {f} {g} {h}" stroke="{col}" stroke-width="2.5" fill="none"/>' + plug(g, h, rot)
              for a, b, c, d, e, f, g, h, col, rot in ((10, 20, 40, 20, 60, 36, 76, 36, BLUE, 0), (10, 80, 40, 80, 60, 64, 76, 64, ORANGE, 0),
                                                      (180, 20, 150, 20, 140, 36, 128, 36, GREEN, 180), (180, 80, 150, 80, 140, 64, 128, 64, PURPLE, 180)))
    + f'<rect x="86" y="13" width="32" height="12" rx="2" fill="{GOLD}" stroke="{INK}"/>' + text(102, 22, "4× 🔌", 6.5, "#fff", 800, anchor="middle"))

S[slug("Field Force")] = svg(SKY, hills(66)
    + van(130, 92, "#fff") + van(76, 94, "#f4f4f4")
    + "".join(mini(x, 52, ORANGE, s, h) + mini_hat(x, 49) + f'<rect x="{x + 3}" y="{58}" width="5" height="7" fill="#26324a"/>'
              for x, s, h in ((20, "a", None), (40, "d", None), (60, "c", None)))
    + pylon(176, 64, 34) + text(40, 26, "📱📱📱", 10, INK, anchor="middle"))

S[slug("Module Owner")] = svg("#e3edf8", flat(88, "#c9d3e3")
    + bisbox(98, 88, 50, 40)
    + puzzle(124, 30, 18, "#7fc8a9", 10) + puzzle(160, 52, 18, "#f2c14e", -15)
    + person(46, 40, BLUE, arms=[(84, 50)], skin="c", hair="dark", style="bun", mood="smile", look=3)
    + puzzle(84, 46, 14, "#e57373")
    + f'<rect x="20" y="70" width="34" height="10" rx="2" fill="#fff" stroke="{INK}"/>' + text(37, 77, "Owner", 6, BLUE, 800, anchor="middle"))

S[slug("Broad Customer Base")] = svg("#e9f3e6", hills(68)
    + "".join(f'<path d="M95 86 L{x} {y}" stroke="{GREY}" stroke-width="1.2" stroke-dasharray="3 2"/>' for x, y in ((20, 40), (58, 22), (132, 22), (170, 40)))
    + f'<g transform="translate(20 40)"><circle r="13" fill="#fff" stroke="{INK}"/>' + house(-6, 6, 12, 9) + '</g>'
    + f'<g transform="translate(58 22)"><circle r="13" fill="#fff" stroke="{INK}"/>' + office(-6, 8, 12, 16) + '</g>'
    + f'<g transform="translate(132 22)"><circle r="13" fill="#fff" stroke="{INK}"/>' + radiotower(0, 9, 18, False) + '</g>'
    + f'<g transform="translate(170 40)"><circle r="13" fill="#fff" stroke="{INK}"/>' + drop(0, 2, 1) + '</g>'
    + bisbox(78, 96, 30, 22))

S[slug("Project Business")] = svg("#fbe9df", flat(84, "#e8cdb8")
    + f'<path d="M50 84 V54 H140 V84Z" fill="{RED}" stroke="{INK}" stroke-width="1.5"/><path d="M50 54 L58 44 H132 L140 54" fill="#a33b3b" stroke="{INK}" stroke-width="1.5"/>'
    + f'<path d="M82 44 V36 H108 V44" fill="none" stroke="{INK}" stroke-width="3"/><rect x="88" y="62" width="14" height="6" fill="#bfc6cc" stroke="{INK}"/>'
    + wrench(68, 38, -30) + wrench(95, 26, 0, 1.2) + wrench(122, 38, 30)
    + f'<g transform="translate(150 14) rotate(8)"><rect width="32" height="44" fill="#fff" stroke="{INK}" stroke-width="1.2"/>'
      + text(16, 10, "Rechnung", 5, INK, 800, anchor="middle")
      + "".join(f'<line x1="4" y1="{16 + i * 6}" x2="28" y2="{16 + i * 6}" stroke="#aab2bd" stroke-width="1.2"/>' for i in range(3))
      + text(16, 40, "€€€", 7, GREEN, 800, anchor="middle") + '</g>'
    + coin(24, 80, 6) + coin(30, 72, 6))

# ================================================================== year mottos
S[slug("Year of the Cloud")] = svg("#d5e6f7",
    cloud(95, 34, 3.2, "#fff")
    + bisbox(78, 46, 32, 22)
    + f'<path d="M95 52 C95 70 60 66 56 86" stroke="{BLUE}" stroke-width="2.5" fill="none"/>' + plug(54, 90, 90)
    + f'<path d="M110 52 C116 70 140 68 146 84" stroke="{ORANGE}" stroke-width="2.5" fill="none"/>' + plug(146, 88, 90)
    + mini(28, 76, BLUE, "a", "#5a3b26") + mini(170, 76, GREEN, "d", "#2b2b2b") + star(26, 18, 5) + star(168, 14, 4))

S[slug("New Management")] = svg("#eceef1",
    f'<rect x="24" y="12" width="30" height="36" fill="#d8c9a8" stroke="{INK}" stroke-width="1.5" transform="rotate(-14 39 30)"/>'
    + f'<g transform="rotate(-14 39 30)"><circle cx="39" cy="26" r="7" fill="{SKIN["a"]}" stroke="{INK}"/><path d="M30 44 Q39 32 48 44" fill="{GREY}"/></g>'
    + f'<rect x="130" y="12" width="30" height="36" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
    + f'<circle cx="145" cy="26" r="7" fill="{SKIN["c"]}" stroke="{INK}"/><path d="M136 44 Q145 32 154 44" fill="#26324a"/>'
    + star(145, 8, 5)
    + meeting_table(20, 80, 150, 6)
    + text(95, 62, "!", 12, RED, 800, anchor="middle"))

S[slug("Austerity Year")] = svg("#f3ece4", flat(86, "#d9cbb5")
    + f'<g transform="translate(70 62)"><ellipse rx="30" ry="22" fill="#f4a9b8" stroke="{INK}" stroke-width="1.5"/>'
      f'<ellipse cx="28" cy="-2" rx="7" ry="8" fill="#f4a9b8" stroke="{INK}" stroke-width="1.5"/><circle cx="26" cy="-3" r="1.2" fill="{INK}"/><circle cx="30" cy="-3" r="1.2" fill="{INK}"/>'
      f'<path d="M-8 -22 h16" stroke="{INK}" stroke-width="3"/><circle cx="14" cy="-8" r="1.8" fill="{INK}"/>'
      f'<path d="M-20 18 v8 M-6 20 v6 M8 20 v6 M20 18 v8" stroke="{INK}" stroke-width="4"/><path d="M-6 -16 l-14 -14 6 0z" fill="#f4a9b8" stroke="{INK}"/></g>'
    + coin(70, 34, 5)
    + f'<rect x="124" y="30" width="40" height="56" rx="2" fill="#5b6470" stroke="{INK}" stroke-width="1.5"/><rect x="130" y="36" width="28" height="14" fill="#26324a"/>'
    + text(144, 46, "☕ 0,50€", 5.5, "#f2c14e", 800, anchor="middle") + f'<rect x="136" y="64" width="16" height="16" fill="#3a4256"/>'
    + bubble(14, 10, 40, 16, text(34, 21, "Hand 5", 6.5, RED, 800, anchor="middle")))

S[slug("Growth Year")] = svg("#e9f3e6", flat(88, "#b7d6a3")
    + "".join(f'<rect x="{110 + i * 16}" y="{86 - h}" width="12" height="{h}" fill="{GREEN}" stroke="{INK}" stroke-width="1"/>' for i, h in enumerate((14, 24, 38, 56)))
    + f'<path d="M106 70 L130 56 L146 46 L168 22" stroke="{RED}" stroke-width="2.5" fill="none"/><path d="M168 22 l-8 2 5 5z" fill="{RED}"/>'
    + f'<path d="M30 88 L36 70 H64 L70 88Z" fill="#c0562b" stroke="{INK}" stroke-width="1.4"/>'
    + f'<path d="M50 70 V24" stroke="#4f8a3a" stroke-width="3"/>'
    + "".join(f'<path d="M50 {y} q{d * 16} -10 {d * 22} 2 q{-d * 12} 8 {-d * 22} -2z" fill="#6dbf5a" stroke="{INK}" stroke-width="1"/>' for y, d in ((60, 1), (50, -1), (40, 1), (30, -1)))
    + "".join(card_sheet(10 + i * 3, 12 + i * 2, 16, 22, "#fff", -10 + i * 6, 2) for i in range(3)))

S[slug("Agile Transformation")] = svg("#eef0f3",
    f'<rect x="8" y="8" width="104" height="66" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
    + f'<path d="M42 8 V74 M78 8 V74" stroke="#aab2bd" stroke-width="1"/>'
    + "".join(text(x, 16, t, 5, GREY, 800, anchor="middle") for x, t in ((25, "TODO"), (60, "DOING"), (95, "DONE")))
    + "".join(sticky(x, y, c, r) for x, y, c, r in ((14, 22, "#f6e27a", -4), (26, 38, "#f4a9b8", 5), (16, 54, "#a8d8f0", 2), (52, 24, "#f6e27a", 3),
                                                    (62, 44, "#c3e8a8", -6), (88, 22, "#f4a9b8", 4)))
    + meeting_table(124, 86, 60, 3) + text(154, 30, "Daily!", 8, PURPLE, 800, anchor="middle")
    + f'<g transform="translate(176 44)"><circle r="7" fill="#fff" stroke="{INK}"/><path d="M0 0 V-5 M0 0 L4 2" stroke="{INK}" stroke-width="1.4"/></g>')

S[slug("Certification Year")] = svg("#fbf1dc",
    "".join(f'<rect x="{18 + i * 2}" y="{86 - (i + 1) * 12}" width="44" height="12" fill="{c}" stroke="{INK}" stroke-width="1.1"/>'
            f'<rect x="{30 + i * 2}" y="{89 - (i + 1) * 12}" width="20" height="6" fill="#fff"/>' for i, c in enumerate(("#8ab4f8", "#7fc8a9", "#e57373", "#f2c14e", "#c9a0e8")))
    + f'<rect x="80" y="12" width="92" height="66" fill="#fff" stroke="{INK}" stroke-width="1.6"/><rect x="84" y="16" width="84" height="58" fill="none" stroke="{GOLD}" stroke-width="1.2"/>'
    + text(126, 30, "ZERTIFIKAT", 8, INK, 800, anchor="middle")
    + "".join(f'<line x1="94" y1="{y}" x2="158" y2="{y}" stroke="#aab2bd" stroke-width="1.4"/>' for y in (40, 47))
    + seal(150, 62, 11, RED, "ISO") + f'<path d="M146 72 l-4 12 5 -3 2 5 2 -12" fill="{RED}" stroke="{INK}" stroke-width=".7"/>'
    + ticket(20, 6, -12) + ticket(42, 10, 14) + text(46, 5, "×2", 6, RED, 800))


# ================================================================== additions (change request E0.1, round 2)
def heatpump(x, y, w=18, h=14):
    return (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" rx="1.5" fill="#eef0f3" stroke="{INK}" stroke-width="1.1"/>'
            f'<circle cx="{x + w * .4}" cy="{y - h / 2}" r="{h * .33}" fill="#d5d9e0" stroke="{INK}" stroke-width=".9"/>'
            f'<path d="M{x + w * .4 - 3} {y - h / 2} h6 M{x + w * .4} {y - h / 2 - 3} v6" stroke="{INK}" stroke-width=".9"/>')


def balloon(x, y, c):
    return (f'<path d="M{x} {y + 6} q-2 8 1 14" stroke="{GREY}" stroke-width=".7" fill="none"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="5" ry="6.5" fill="{c}" stroke="{INK}" stroke-width=".8"/>')


def hourglass(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-8" y="-13" width="16" height="3" fill="#8a5a3a" stroke="{INK}" stroke-width=".8"/>'
            f'<rect x="-8" y="10" width="16" height="3" fill="#8a5a3a" stroke="{INK}" stroke-width=".8"/>'
            f'<path d="M-6 -10 L6 -10 L1 0 L6 10 L-6 10 L-1 0Z" fill="#eaf2fb" stroke="{INK}" stroke-width="1"/>'
            f'<path d="M-3 -6 L3 -6 L0 -1Z M-5 9 Q0 3 5 9Z" fill="#e0b84a"/></g>')


def flagpost(x, y, c, t):
    return (f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y - 16}" stroke="{INK}" stroke-width="1.2"/>'
            f'<path d="M{x} {y - 16} h16 l-3 4 3 4 h-16z" fill="{c}" stroke="{INK}" stroke-width=".8"/>'
            + text(x + 7, y - 9.6, t, 4.5, INK, 800, anchor="middle"))


ROAD = "M78 100 C90 80 160 84 130 68 C108 56 150 52 160 40"
S[slug("Product Management")] = svg("#e3edf8", hills(70, "#b7d6a3", "#9cc98a")
    + f'<path d="{ROAD}" stroke="#bfc6cc" stroke-width="12" fill="none"/>'
    + f'<path d="{ROAD}" stroke="#fff" stroke-width="1.2" stroke-dasharray="4 4" fill="none"/>'
    + flagpost(150, 82, "#f2c14e", "2019") + flagpost(118, 64, "#f2c14e", "2020") + flagpost(162, 40, "#e57373", "2027")
    + person(46, 40, BLUE, arms=[(96, 34)], skin="b", hair="blond", style="short", mood="smile", look=3, glasses=True)
    + f'<line x1="96" y1="34" x2="114" y2="50" stroke="{INK}" stroke-width="1.5"/>'
    + sticky(6, 12, "#f6e27a", -6, 22) + text(17, 26, "2019", 6, RED, 800, anchor="middle"))

S[slug("Grid Company Centre (freshly spun off)")] = svg(SKY, flat(86, "#9cc98a")
    + office(14, 86, 40, 50, "#b8b4a8", "#e8e4d8") + office(112, 86, 46, 62, "#7d93c4")
    + f'<path d="M54 50 Q84 40 112 50" stroke="{INK}" stroke-width="1.5" fill="none" stroke-dasharray="3 2"/><path d="M112 50 l-6 -3 1 5z" fill="{INK}"/>'
    + f'<path d="M110 79 h50" stroke="{RED}" stroke-width="2.5"/><path d="M135 79 l-6 -5 v10z M135 79 l6 -5 v10z" fill="{RED}" stroke="{INK}" stroke-width=".6"/>'
    + balloon(104, 24, RED) + balloon(166, 20, BLUE) + balloon(178, 30, "#f2c14e")
    + bolt(24, 24, .7) + flame(42, 26, .7)
    + f'<g transform="translate(62 66)"><rect width="24" height="18" rx="2" fill="#d8d0b8" stroke="{INK}"/><rect x="3" y="3" width="18" height="11" fill="#163016"/>'
    + text(12, 10.8, "alt", 5, "#7fe07f", 700, mono=True, anchor="middle") + '</g>'
    + f'<path d="M86 75 C96 75 100 72 112 72" stroke="{GREY}" stroke-width="1.2" fill="none"/>'
    + sign(60, 10, "wie bisher!", 46, "#fff"))

S[slug("Heat Transition Cooperative")] = svg("#fbeee4", hills(72, "#c9d8a2", "#b0c58a")
    + house(14, 84, 18, 14) + house(46, 86, 16, 12, "#a33b3b") + house(76, 84, 18, 14)
    + heatpump(34, 86, 10, 8) + heatpump(96, 86, 10, 8)
    + heatpipe(10, 120, 88)
    + "".join(mini(x, 46, c, s) for x, c, s in ((32, GREEN, "a"), (50, ORANGE, "d"), (68, BLUE, "e")))
    + f'<rect x="20" y="20" width="62" height="13" rx="2" fill="#fff" stroke="{INK}"/>' + text(51, 29.5, "Wärmewende eG", 6.5, RED, 800, anchor="middle")
    + hourglass(150, 46, 1.6) + text(150, 82, "Frist!", 8, RED, 800, anchor="middle") + flame(122, 28, .9))

S[slug("Municipal Data Centre South")] = svg("#e4e8f4", flat(86, "#c9d3e3")
    + server(12, 86, 22, 60) + server(38, 86, 22, 60) + server(64, 86, 22, 52)
    + f'<path d="M86 50 H118 V70 H146" stroke="#e07a2b" stroke-width="4" fill="none"/>' + text(102, 45, "Abwärme", 6, ORANGE, 800, anchor="middle")
    + house(146, 84, 18, 14) + house(168, 86, 14, 12, "#a33b3b")
    + f'<path d="M86 80 H98" stroke="#5b8bd0" stroke-width="3"/>' + drop(104, 78, 1.1)
    + text(164, 44, "♨", 14, RED, anchor="middle")
    + f'<path d="M110 22 a10 10 0 0 1 16 0 M106 18 a16 16 0 0 1 24 0" stroke="{BLUE}" stroke-width="1.6" fill="none"/><circle cx="118" cy="26" r="2" fill="{BLUE}"/>')

S[slug("Hackathon")] = svg("#1f3864",
    "".join(f'<circle cx="{x}" cy="{y}" r="1" fill="#fff"/>' for x, y in ((150, 12), (176, 26), (120, 10), (182, 12), (20, 14), (60, 10)))
    + f'<circle cx="160" cy="20" r="8" fill="#f6e7b0"/><circle cx="164" cy="17" r="7" fill="#1f3864"/>'
    + f'<rect y="78" width="190" height="22" fill="#8a5a3a"/><rect y="78" width="190" height="3" fill="#6b452c"/>'
    + person(44, 44, PURPLE, skin="a", hair="brown", style="curly", mood="grin", look=3, glasses=True)
    + person(140, 44, GREEN, skin="d", hair="black", style="short", mood="open", look=-3)
    + laptop(62, 80, 30, "#1b2230", "{ }") + laptop(98, 80, 28, "#1b2230", "0/1")
    + f'<g transform="translate(152 70)"><rect width="32" height="8" fill="#e8d2a8" stroke="{INK}"/><path d="M0 0 l4 -5 h24 l4 5" fill="#f2c14e" stroke="{INK}"/>'
      f'<circle cx="10" cy="-2.5" r="1.6" fill="{RED}"/><circle cx="20" cy="-2" r="1.6" fill="{RED}"/></g>'
    + "".join(f'<rect x="{x}" y="66" width="6" height="12" rx="1.5" fill="{c}" stroke="{INK}" stroke-width=".8"/>' for x, c in ((8, "#7fe07f"), (18, "#8ab4f8")))
    + f'<g transform="translate(94 26)"><circle r="10" fill="#fff" stroke="{INK}"/><path d="M0 0 V-6 M0 0 L-4 -3" stroke="{INK}" stroke-width="1.6"/></g>'
    + text(94, 46, "03:00", 6, "#f6e7b0", 800, anchor="middle"))

S[slug("User Conference")] = svg("#eceef1",
    f'<rect x="70" y="12" width="76" height="44" fill="#fff" stroke="{INK}" stroke-width="1.5"/>' + text(108, 21, "Roadmap 2027+", 6, BLUE, 800, anchor="middle")
    + "".join(f'<rect x="{78 + i * 15}" y="{50 - h}" width="9" height="{h}" fill="#bfc6cc"/>' for i, h in enumerate((6, 12, 18, 24)))
    + "".join(mini(x, 66, c, s) + text(x + 6, 62, "z", 5, GREY, 800) for x, c, s in ((84, BLUE, "a"), (106, GREEN, "c"), (128, ORANGE, "e")))
    + f'<rect x="70" y="81" width="76" height="4" fill="#8a5a3a"/>'
    + f'<rect x="6" y="70" width="52" height="5" fill="#fff" stroke="{INK}"/><path d="M10 75 v12 M54 75 v12" stroke="{INK}" stroke-width="1.5"/>'
    + f'<ellipse cx="20" cy="67" rx="10" ry="3.5" fill="#e07a2b" stroke="{INK}" stroke-width=".8"/><ellipse cx="44" cy="67" rx="10" ry="3.5" fill="#7fc8a9" stroke="{INK}" stroke-width=".8"/>'
    + mini(18, 44, PURPLE, "d") + mini(38, 44, GOLD, "b")
    + text(32, 32, "♥ Buffet", 7, RED, 800, anchor="middle")
    + f'<rect x="154" y="56" width="28" height="28" fill="#8a5a3a" stroke="{INK}"/>' + mini(168, 42, "#26324a", "a", "#5a3b26"))

S[slug("Maintenance Champion")] = svg("#fbf1dc", rays(95, 50)
    + trophy(95, 76, 1.3)
    + f'<g transform="translate(150 66) rotate(-20)"><path d="M-10 0 h18 v14 h-18z" fill="#c0562b" stroke="{INK}"/><path d="M8 3 L22 -8" stroke="{INK}" stroke-width="2.5"/>'
      f'<path d="M-6 0 q4 -8 10 0" fill="none" stroke="{INK}" stroke-width="1.4"/></g>'
    + drop(176, 52, .6, "#3a3a3a")
    + coin(24, 82) + coin(34, 76) + coin(44, 82) + coin(34, 66)
    + "".join(f'<rect x="{12 + i * 14}" y="16" width="12" height="10" rx="1.5" fill="#fff" stroke="{INK}" stroke-width=".8"/>'
              + text(18 + i * 14, 23.3, f"Q{i + 1}", 4.5, INK, 800, anchor="middle") for i in range(4))
    + f'<path d="M14 32 h50" stroke="{GREEN}" stroke-width="1.6"/><path d="M64 32 l-5 -3 v6z" fill="{GREEN}"/>' + wrench(150, 26, 40))

S[slug("Lean Organisation")] = svg("#eef0f3", flat(84, "#d5d9e0")
    + "".join(f'<g transform="translate({x} 84)"><rect x="-9" y="-20" width="18" height="4" fill="#9aa3ad" stroke="{INK}"/>'
              f'<rect x="-8" y="-36" width="3" height="18" fill="#9aa3ad"/><path d="M-8 -16 V0 M8 -16 V0" stroke="#9aa3ad" stroke-width="2.5"/></g>' for x in (20, 46, 158, 182))
    + person(96, 42, BLUE, arms=[(128, 36)], skin="c", hair="black", style="ponytail", mood="grin", look=2)
    + trophy(132, 40, .7)
    + f'<path d="M24 30 q10 -16 20 0 q-10 10 -20 0z" fill="#fff" stroke="{INK}" stroke-width=".9"/><path d="M24 30 L46 26" stroke="{INK}" stroke-width=".8"/>'
    + text(168, 34, "1", 18, GREEN, 800, anchor="middle"))

S[slug("Year of the Heat Transition")] = svg("#fbeee4", sun(30, 24, 9) + hills(72, "#c9d8a2", "#b0c58a")
    + house(56, 84, 20, 16) + house(98, 86, 18, 14, "#a33b3b") + house(136, 84, 20, 16)
    + heatpump(78, 86, 12, 10) + heatpump(118, 86, 12, 10) + heatpump(158, 86, 12, 10)
    + heatpipe(40, 190, 88)
    + f'<g transform="translate(172 14)"><rect x="-3" y="0" width="6" height="34" rx="3" fill="#fff" stroke="{INK}"/><circle cy="38" r="6" fill="{RED}" stroke="{INK}"/>'
      f'<rect x="-1.5" y="12" width="3" height="24" fill="{RED}"/></g>'
    + text(100, 44, "♨", 24, RED, anchor="middle") + star(128, 26, 6))

M = __import__("math")
S[slug("Recurring Revenue")] = svg("#e9f3e6",
    f'<g transform="translate(95 50)"><circle r="28" fill="none" stroke="{GREEN}" stroke-width="5" stroke-dasharray="36 8"/>'
    + coin(0, 0, 13) + text(0, 4, "€", 11, "#8a6a12", 800, anchor="middle") + '</g>'
    + "".join(f'<path d="M{95 + 28 * M.cos(a)} {50 + 28 * M.sin(a)} l{-7 * M.sin(a) + 3 * M.cos(a)} {7 * M.cos(a) + 3 * M.sin(a)} '
              f'M{95 + 28 * M.cos(a)} {50 + 28 * M.sin(a)} l{-7 * M.sin(a) - 3 * M.cos(a)} {7 * M.cos(a) - 3 * M.sin(a)}" stroke="{GREEN}" stroke-width="2.5" stroke-linecap="round"/>'
              for a in (0.0, 1.57, 3.14, 4.71))
    + calendar(8, 22, 40, 40, GREEN) + calendar(142, 22, 40, 40, GREEN)
    + text(28, 76, "jedes", 6, GREEN, 800, anchor="middle") + text(28, 84, "Quartal", 6, GREEN, 800, anchor="middle")
    + coin(162, 74, 5) + coin(170, 80, 5))


if __name__ == "__main__":
    for name, content in S.items():
        (OUT / f"{name}.svg").write_text(content, encoding="utf-8")
    print(f"wrote {len(S)} SVGs")
