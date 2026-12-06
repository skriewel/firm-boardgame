"""Generates customer, event and quarter illustrations (art/<slug>.svg, 190x100).

python src/gen_scenes.py
Hand-drawn files (municipal-utility-schilda.svg, excavator-finds-the-cable.svg, q4-year-end-rally.svg) are not touched.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
OUT = Path(__file__).resolve().parent.parent / "assets" / "art"  # SVG output
sys.path.insert(0, str(HERE))
from gen_employees import INK, SKIN, person, head, star, text, ticket  # noqa: E402

BLUE, ORANGE, GREEN, GOLD, PURPLE, GREY, RED = "#2f6fb5", "#c0562b", "#2c8a5a", "#b5892f", "#7b4fa8", "#5b6470", "#c0392b"
FIBRE = "#e07a2b"


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def svg(bg, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 190 100" preserveAspectRatio="xMidYMid slice">'
            f'<rect width="190" height="100" fill="{bg}"/>{body}</svg>\n')


# ------------------------------------------------------------------ building blocks
def hills(y=70, c1="#9cc98a", c2="#7fb36d"):
    return (f'<path d="M0 {y} Q50 {y - 14} 100 {y - 4} Q150 {y - 14} 190 {y - 6} V100 H0Z" fill="{c1}"/>'
            f'<path d="M0 {y + 14} Q90 {y + 6} 190 {y + 12} V100 H0Z" fill="{c2}"/>')


def flat(y=80, c="#9cc98a"):
    return f'<rect y="{y}" width="190" height="{100 - y}" fill="{c}"/>'


def sun(x, y, r=8):
    rays = "".join(f'<line x1="{x}" y1="{y}" x2="{x + (r + 6) * dx}" y2="{y + (r + 6) * dy}" stroke="#f2c14e" stroke-width="2"/>'
                   for dx, dy in ((1, 0), (-1, 0), (0, -1), (.7, -.7), (-.7, -.7), (.7, .7), (-.7, .7), (0, 1)))
    return rays + f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f2c14e"/>'


def cloud(x, y, s=1, c="#fff"):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse rx="14" ry="7" fill="{c}"/>'
            f'<ellipse cx="-9" cy="2" rx="9" ry="6" fill="{c}"/><ellipse cx="10" cy="2" rx="10" ry="6" fill="{c}"/></g>')


def house(x, y, w=16, h=14, roof=ORANGE, wall="#fff", win=True):
    out = (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{wall}" stroke="{INK}" stroke-width="1.2"/>'
           f'<path d="M{x - 2} {y - h + 1} L{x + w / 2} {y - h - w * .6} L{x + w + 2} {y - h + 1}Z" fill="{roof}" stroke="{INK}" stroke-width="1.2"/>')
    if win:
        out += f'<rect x="{x + 3}" y="{y - h + 3}" width="4" height="4" fill="#8ab4f8"/><rect x="{x + w - 7}" y="{y - h + 3}" width="4" height="4" fill="#8ab4f8"/>'
    return out


def church(x, y):
    return (f'<rect x="{x}" y="{y - 26}" width="12" height="26" fill="#f3efe6" stroke="{INK}" stroke-width="1.2"/>'
            f'<path d="M{x - 2} {y - 25} L{x + 6} {y - 42} L{x + 14} {y - 25}Z" fill="{GREY}" stroke="{INK}" stroke-width="1.2"/>'
            f'<path d="M{x + 6} {y - 48} V{y - 41} M{x + 3.5} {y - 45.5} H{x + 8.5}" stroke="{INK}" stroke-width="1"/>')


def pylon(x, y, h=40, c=GREY):
    t = y - h
    return (f'<g stroke="{c}" stroke-width="1.5" fill="none"><path d="M{x - 6} {y} L{x} {t} L{x + 6} {y} M{x - 4} {y - h * .35} H{x + 4} '
            f'M{x - 2} {y - h * .7} H{x + 2} M{x - 9} {t + 6} H{x + 9}"/></g>')


def wire(points, c=GREY, w=0.8):
    d = "M" + " Q".join(f"{(a[0] + b[0]) / 2} {max(a[1], b[1]) + 5} {b[0]} {b[1]}" if i else f"{a[0]} {a[1]}"
                        for i, (a, b) in enumerate(zip([points[0]] + points[:-1], points)))
    return f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="none"/>'


def watertower(x, y, h=28):
    return (f'<g stroke="{INK}" stroke-width="1.2"><line x1="{x - 5}" y1="{y}" x2="{x - 3}" y2="{y - h}"/><line x1="{x + 5}" y1="{y}" x2="{x + 3}" y2="{y - h}"/>'
            f'<rect x="{x - 9}" y="{y - h - 14}" width="18" height="15" rx="3" fill="#8ab4f8"/><path d="M{x - 9} {y - h - 13} Q{x} {y - h - 21} {x + 9} {y - h - 13}" fill="{GREY}"/></g>')


def gastank(x, y, r=10):
    return (f'<g stroke="{INK}" stroke-width="1.2"><line x1="{x - r * .6}" y1="{y}" x2="{x - r * .4}" y2="{y - r}"/><line x1="{x + r * .6}" y1="{y}" x2="{x + r * .4}" y2="{y - r}"/>'
            f'<circle cx="{x}" cy="{y - r - r * .7}" r="{r}" fill="#f2c14e"/></g>'
            f'<path d="M{x - r * .6} {y - r * 2} q{r * .3} -3 {r * .6} -2" stroke="#fff" stroke-width="1.5" fill="none"/>')


def heatplant(x, y, w=30, h=18):
    return (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="#d8d3c8" stroke="{INK}" stroke-width="1.2"/>'
            f'<rect x="{x + w - 9}" y="{y - h - 26}" width="7" height="26" fill="#a33b3b" stroke="{INK}" stroke-width="1.2"/>'
            f'<rect x="{x + w - 9}" y="{y - h - 18}" width="7" height="3" fill="#fff"/>'
            + cloud(x + w - 2, y - h - 32, .55, "#e8e8e8") + cloud(x + w + 8, y - h - 40, .45, "#eeeeee")
            + f'<rect x="{x + 4}" y="{y - 10}" width="6" height="10" fill="{GREY}"/>')


def heatpipe(x1, x2, y):
    return (f'<rect x="{x1}" y="{y}" width="{x2 - x1}" height="5" fill="#e07a2b" stroke="{INK}" stroke-width="1"/>'
            f'<rect x="{x1}" y="{y + 7}" width="{x2 - x1}" height="5" fill="#5b8bd0" stroke="{INK}" stroke-width="1"/>'
            + "".join(f'<line x1="{xx}" y1="{y + 12}" x2="{xx}" y2="{y + 20}" stroke="{INK}" stroke-width="1.2"/>' for xx in range(int(x1) + 6, int(x2), 18)))


def turbine(x, y, h=40):
    t = y - h
    return (f'<line x1="{x}" y1="{y}" x2="{x}" y2="{t}" stroke="#eee" stroke-width="2.5"/><line x1="{x}" y1="{y}" x2="{x}" y2="{t}" stroke="{INK}" stroke-width=".6"/>'
            f'<g transform="translate({x} {t})" fill="#fff" stroke="{INK}" stroke-width=".8">'
            f'<path d="M0 0 L-2 -18 L1 -18Z"/><path d="M0 0 L-2 -18 L1 -18Z" transform="rotate(120)"/><path d="M0 0 L-2 -18 L1 -18Z" transform="rotate(240)"/>'
            f'<circle r="2" fill="#ccc"/></g>')


def basin(x, y, w=40, water="#7aa7a0"):
    return (f'<ellipse cx="{x}" cy="{y}" rx="{w / 2}" ry="{w / 7}" fill="#bfc6cc" stroke="{INK}" stroke-width="1.2"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="{w / 2 - 3}" ry="{w / 7 - 2}" fill="{water}"/>'
            f'<line x1="{x - w / 2 + 4}" y1="{y}" x2="{x + w / 2 - 4}" y2="{y}" stroke="{GREY}" stroke-width="1.5"/>'
            f'<path d="M{x - w / 2} {y} V{y + 6} Q{x} {y + 6 + w / 7} {x + w / 2} {y + 6} V{y}" fill="#bfc6cc" stroke="{INK}" stroke-width="1.2"/>')


def radiotower(x, y, h=50, waves=True):
    t = y - h
    out = (f'<g stroke="{RED}" stroke-width="1.4" fill="none"><path d="M{x - 7} {y} L{x} {t} L{x + 7} {y}"/>'
           + "".join(f'<path d="M{x - 7 + 7 * k / 5} {y - h * k / 5} L{x + 7 - 7 * (k + 1) / 5} {y - h * (k + 1) / 5}"/>' for k in range(5))
           + f'</g><circle cx="{x}" cy="{t}" r="2" fill="{RED}"/>')
    if waves:
        out += "".join(f'<path d="M{x - r} {t - r * .4} Q{x - r * 1.2} {t + r * .3} {x - r} {t + r * .9} M{x + r} {t - r * .4} Q{x + r * 1.2} {t + r * .3} {x + r} {t + r * .9}" '
                       f'stroke="{RED}" stroke-width="1.2" fill="none" opacity="{1 - r / 30}"/>' for r in (6, 12, 18))
    return out


def office(x, y, w, h, c="#8fb0d6", win="#dfeaf6"):
    out = [f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="1.2"/>']
    for yy in range(int(y - h + 4), int(y - 4), 6):
        for xx in range(int(x + 3), int(x + w - 3), 6):
            out.append(f'<rect x="{xx}" y="{yy}" width="3" height="3" fill="{win}"/>')
    return "".join(out)


def pipe(x1, x2, y, c="#f2c14e", label="", lc=INK):
    return (f'<rect x="{x1}" y="{y}" width="{x2 - x1}" height="7" fill="{c}" stroke="{INK}" stroke-width="1.2"/>'
            + (text(x1 + 3, y + 5.5, label, 5, lc) if label else ""))


def duct(x1, x2, y, w=3):
    return f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{FIBRE}" stroke-width="{w}" stroke-linecap="round"/>'


def spool(x, y, r=12):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#a8702e" stroke="{INK}" stroke-width="1.5"/>'
            f'<circle cx="{x}" cy="{y}" r="{r * .75}" fill="{FIBRE}" stroke="{INK}" stroke-width="1"/>'
            f'<circle cx="{x}" cy="{y}" r="{r * .3}" fill="#7a4e1c" stroke="{INK}" stroke-width="1"/>')


def sign(x, y, label, w=None, fill="#f2c14e", fg=INK):
    w = w or len(label) * 4.2 + 8
    return (f'<line x1="{x + w / 2}" y1="{y + 10}" x2="{x + w / 2}" y2="{y + 22}" stroke="{GREY}" stroke-width="1.5"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="10" rx="1" fill="{fill}" stroke="{INK}" stroke-width="1.2"/>'
            + text(x + w / 2, y + 7.3, label, 6, fg, 800, anchor="middle"))


def mini(x, y, shirt=BLUE, skin="a", hair=None):
    out = (f'<path d="M{x - 4} {y + 15} L{x - 4} {y + 7} Q{x} {y + 3} {x + 4} {y + 7} L{x + 4} {y + 15}Z" fill="{shirt}" stroke="{INK}" stroke-width=".9"/>'
           f'<circle cx="{x}" cy="{y}" r="3.6" fill="{SKIN[skin]}" stroke="{INK}" stroke-width=".9"/>')
    if hair:
        out += f'<path d="M{x - 3.6} {y - .5} Q{x} {y - 6} {x + 3.6} {y - .5}Z" fill="{hair}"/>'
    return out


def meeting_table(x, y, w, n, colors=(BLUE, GREEN, ORANGE, PURPLE, GOLD, GREY), skins="acbdea"):
    out = [mini(x + 8 + i * (w - 16) / max(n - 1, 1), y - 14, colors[i % len(colors)], skins[i % len(skins)]) for i in range(n)]
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="6" rx="2" fill="#8a5a3a" stroke="{INK}" stroke-width="1.2"/>')
    out.append(f'<line x1="{x + 6}" y1="{y + 6}" x2="{x + 6}" y2="{y + 18}" stroke="{INK}" stroke-width="1.5"/><line x1="{x + w - 6}" y1="{y + 6}" x2="{x + w - 6}" y2="{y + 18}" stroke="{INK}" stroke-width="1.5"/>')
    return "".join(out)


def crow(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse rx="4" ry="2.6" fill="{INK}"/><circle cx="3.5" cy="-2" r="1.8" fill="{INK}"/>'
            f'<path d="M5 -2 l3 1 -3 .6z" fill="#e0b84a"/><path d="M-4 0 l-3 2" stroke="{INK}" stroke-width="1.2"/></g>')


def drop(x, y, s=1, c="#5b8bd0"):
    return f'<path d="M{x} {y - 8 * s} Q{x + 6 * s} {y} {x} {y + 3 * s} Q{x - 6 * s} {y} {x} {y - 8 * s}Z" fill="{c}" stroke="{INK}" stroke-width=".9"/>'


def flame(x, y, s=1):
    return (f'<path d="M{x} {y - 10 * s} Q{x + 7 * s} {y - 2 * s} {x + 4 * s} {y + 3 * s} Q{x} {y + 5 * s} {x - 4 * s} {y + 3 * s} Q{x - 7 * s} {y - 2 * s} {x} {y - 10 * s}Z" fill="#e07a2b" stroke="{INK}" stroke-width=".9"/>'
            f'<path d="M{x} {y - 4 * s} Q{x + 3 * s} {y} {x} {y + 3 * s} Q{x - 3 * s} {y} {x} {y - 4 * s}Z" fill="#f2c14e"/>')


def bolt(x, y, s=1):
    return f'<path d="M{x + 2 * s} {y - 9 * s} L{x - 4 * s} {y + 1 * s} L{x} {y + 1 * s} L{x - 2 * s} {y + 9 * s} L{x + 5 * s} {y - 2 * s} L{x + 1 * s} {y - 2 * s}Z" fill="#f2c14e" stroke="{INK}" stroke-width=".9"/>'


def bubble(x, y, w, h, content):
    return (f'<path d="M{x} {y} h{w} v{h} h-{w * .6} l-6 6 v-6 h-{w * .4 - 6}Z" fill="#fff" stroke="{INK}" stroke-width="1.2"/>' + content)


SKY, NIGHT = "#dbeefa", "#1f3864"
S = {}

# ================================================================== customers
S[slug("Municipal Utility Hintertupfingen")] = svg(SKY, sun(160, 18) + hills(68)
    + pylon(40, 72, 36) + wire([(31, 42), (120, 30), (190, 40)])
    + house(70, 76, 16, 12) + house(96, 74, 14, 11, "#a33b3b") + church(124, 76)
    + f'<g transform="translate(150 70)"><ellipse rx="9" ry="5" fill="#fff" stroke="{INK}" stroke-width="1"/><ellipse cx="-3" cy="-1" rx="3" ry="2" fill="{INK}"/>'
      f'<circle cx="9" cy="-3" r="3.5" fill="#fff" stroke="{INK}"/><path d="M-6 4 v5 M6 4 v5" stroke="{INK}" stroke-width="1.5"/></g>'
    + sign(6, 52, "Hintertupfingen"))

S[slug("Municipal Utility Kleinkleckersdorf")] = svg(SKY, cloud(40, 16) + hills(70)
    + watertower(150, 72) + pylon(18, 74, 34) + wire([(9, 46), (90, 34), (190, 44)])
    + house(52, 78, 15, 12) + house(76, 76, 15, 12, "#a33b3b") + house(100, 79, 15, 12)
    + f'<path d="M120 80 q4 -6 8 0 q-4 4 -8 0z" fill="#8ab4f8" stroke="{INK}" stroke-width=".8"/>'
    + sign(118, 48, "Kleinkleckersdorf"))

S[slug("Municipal Utility Wolkenkuckucksheim")] = svg("#c9e2f5", cloud(30, 20, .8) + cloud(160, 14, .7)
    + f'<g><ellipse cx="95" cy="70" rx="70" ry="16" fill="#fff"/><ellipse cx="60" cy="64" rx="30" ry="14" fill="#fff"/><ellipse cx="128" cy="64" rx="32" ry="15" fill="#fff"/></g>'
    + f'<rect x="80" y="30" width="30" height="30" fill="#e8d9f0" stroke="{INK}" stroke-width="1.2"/>'
    + "".join(f'<rect x="{x}" y="{y}" width="6" height="{h}" fill="#e8d9f0" stroke="{INK}" stroke-width="1.2"/><path d="M{x - 2} {y} L{x + 3} {y - 10} L{x + 8} {y}Z" fill="{PURPLE}" stroke="{INK}" stroke-width="1.2"/>'
              for x, y, h in ((72, 26, 34), (112, 26, 34), (92, 16, 14)))
    + f'<path d="M90 60 v-8 q5 -6 10 0 v8Z" fill="#6b3d1e"/>'
    + heatplant(126, 60, 20, 10) + pylon(52, 62, 24)
    + f'<g transform="translate(150 40)"><ellipse rx="6" ry="4" fill="#8a6a4a" stroke="{INK}"/><circle cx="5" cy="-3" r="3" fill="#8a6a4a" stroke="{INK}"/>'
      f'<path d="M8 -3 l3 1 -3 1z" fill="#f2c14e"/><path d="M-6 0 l-5 -2 1 4z" fill="#8a6a4a" stroke="{INK}" stroke-width=".8"/></g>')

S[slug("Municipal Utility Bad Irgendwo")] = svg(SKY, sun(24, 18) + hills(66)
    + gastank(160, 76, 10)
    + f'<rect x="50" y="62" width="60" height="16" rx="3" fill="#bfc6cc" stroke="{INK}" stroke-width="1.2"/><rect x="54" y="65" width="52" height="9" fill="#7fd0e0"/>'
    + "".join(f'<path d="M{x} 60 q-3 -5 0 -9 q3 -4 0 -8" stroke="#bbb" stroke-width="1.4" fill="none"/>' for x in (62, 78, 94))
    + mini(70, 58, "#e57373", "c") + mini(88, 58, "#8ab4f8", "a", "#c8c8c8")
    + house(120, 78, 18, 16, "#2c8a5a") + f'<path d="M126 78 v-6 q3 -4 6 0 v6Z" fill="#6b3d1e"/>'
    + sign(6, 44, "Bad Irgendwo"))

S[slug("Municipal Utility Oberunterdorf")] = svg(SKY,
    f'<path d="M0 90 L0 70 Q60 64 100 34 Q130 18 190 20 V100 H0Z" fill="#9cc98a"/>'
    + house(130, 26, 14, 10, "#a33b3b") + house(156, 24, 14, 10) + church(110, 40)
    + house(20, 76, 14, 10) + house(44, 74, 14, 10, "#a33b3b")
    + pylon(78, 60, 26) + watertower(176, 24, 16) + gastank(70, 80, 7) + heatplant(140, 86, 22, 10)
    + f'<g transform="translate(6 6)"><rect width="34" height="44" fill="#fff" stroke="{INK}" stroke-width="1.2"/>'
      + "".join(f'<rect x="4" y="{5 + i * 6}" width="3" height="3" fill="none" stroke="{INK}" stroke-width=".7"/><rect x="9" y="{5.5 + i * 6}" width="{20 - (i * 7) % 9}" height="2" fill="#bfc6cc"/>' for i in range(6))
      + f'<path d="M0 44 q4 6 8 0 q4 6 8 0 q4 6 8 0 q4 6 10 0" fill="#fff" stroke="{INK}" stroke-width="1.2"/></g>'
    + sign(82, 66, "Oberunterdorf"))

S[slug("Regional Electricity Supplier")] = svg(SKY, cloud(60, 16) + hills(72)
    + turbine(30, 70, 40) + turbine(56, 66, 34) + turbine(80, 70, 30)
    + pylon(120, 78, 44) + pylon(170, 74, 38) + wire([(111, 40), (161, 42), (190, 46)]) + wire([(129, 40), (179, 42)])
    + f'<rect x="132" y="74" width="26" height="10" fill="#d8d3c8" stroke="{INK}" stroke-width="1.2"/>' + bolt(145, 79, .5))

S[slug("Regional Gas Network")] = svg(SKY, hills(58)
    + pipe(0, 190, 76, "#f2c14e") + pipe(40, 150, 86, "#f2c14e")
    + f'<rect x="80" y="52" width="36" height="24" fill="#d8d3c8" stroke="{INK}" stroke-width="1.2"/>'
    + f'<circle cx="98" cy="62" r="7" fill="#fff" stroke="{INK}" stroke-width="1.2"/><line x1="98" y1="62" x2="102" y2="58" stroke="{RED}" stroke-width="1.5"/>'
    + flame(150, 56, 1.3) + gastank(30, 72, 9))

S[slug("District Heating Provider")] = svg(SKY, hills(70)
    + heatplant(14, 74, 40, 24) + heatpipe(56, 190, 56)
    + house(130, 92, 16, 12) + house(160, 92, 16, 12, "#a33b3b")
    + "".join(f'<path d="M{x} 50 q-2 -4 0 -7 q2 -3 0 -6" stroke="#e07a2b" stroke-width="1.2" fill="none"/>' for x in (80, 110, 140)))

S[slug("Regional Water Supplier")] = svg(SKY, sun(170, 16, 7) + hills(62)
    + f'<path d="M0 62 Q40 54 70 62 L70 72 Q40 66 0 74Z" fill="#5b8bd0"/>'
    + watertower(110, 74, 24) + pipe(70, 190, 82, "#5b8bd0") + drop(150, 62, 1.6) + house(160, 80, 16, 12))

S[slug("Regional Multi-Utility")] = svg(SKY, cloud(150, 16) + hills(72)
    + office(70, 80, 50, 44, "#e8e1d3", "#8ab4f8")
    + f'<rect x="88" y="66" width="14" height="14" fill="#6b3d1e"/>'
    + bolt(78, 22, 1.2) + flame(96, 22, 1.2) + drop(112, 24, 1.3)
    + pylon(26, 80, 40) + gastank(150, 84, 9) + pipe(120, 190, 88, "#f2c14e"))

S[slug("National Power Grid Operator")] = svg("#cfe3f3",
    f'<path d="M0 60 L30 30 L55 52 L90 18 L125 50 L150 30 L190 58 V100 H0Z" fill="#a8b8c8"/>'
    + f'<path d="M90 18 L98 26 L84 26Z M30 30 L36 36 L24 36Z" fill="#fff"/>'
    + hills(80)
    + pylon(20, 96, 54) + pylon(70, 86, 38) + pylon(110, 80, 26) + pylon(140, 76, 18) + pylon(160, 74, 12)
    + wire([(11, 48), (61, 54), (101, 58), (131, 62), (151, 64), (190, 66)]) + wire([(29, 48), (79, 54), (119, 58), (149, 62), (169, 64)]))

S[slug("National Gas Transmission Operator")] = svg("#e9eef2", flat(70, "#c7d2a8")
    + f'<path d="M0 82 L190 70" stroke="{INK}" stroke-width="10"/><path d="M0 82 L190 70" stroke="#f2c14e" stroke-width="8"/>'
    + f'<rect x="60" y="36" width="70" height="34" fill="#d8d3c8" stroke="{INK}" stroke-width="1.2"/>'
    + "".join(f'<rect x="{x}" y="22" width="8" height="14" fill="#bfc6cc" stroke="{INK}" stroke-width="1"/>' for x in (70, 86, 102))
    + "".join(f'<circle cx="{x}" cy="54" r="6" fill="#fff" stroke="{INK}" stroke-width="1.2"/><line x1="{x}" y1="54" x2="{x + 3}" y2="50" stroke="{RED}" stroke-width="1.3"/>' for x in (76, 95, 114))
    + flame(160, 40, 1.4) + gastank(28, 68, 10))

S[slug("National Water Group")] = svg(SKY,
    f'<path d="M0 30 L60 30 L60 90 L0 90Z" fill="#5b8bd0"/><path d="M0 34 q15 -3 30 0 t30 0" stroke="#8ab4f8" stroke-width="2" fill="none"/>'
    + f'<path d="M60 26 L80 26 L96 96 L60 96Z" fill="#bfc6cc" stroke="{INK}" stroke-width="1.5"/>'
    + f'<path d="M96 96 L190 96 V100 H0 V96Z" fill="#7fb36d"/>'
    + "".join(f'<path d="M{80 + i * 3} {44 + i * 14} q8 6 16 4" stroke="#8ab4f8" stroke-width="2.5" fill="none"/>' for i in range(3))
    + f'<path d="M96 86 Q140 80 190 88 V96 H96Z" fill="#5b8bd0"/>'
    + office(130, 80, 26, 40, "#8fb0d6") + office(160, 80, 22, 30, "#a8c0dc") + drop(143, 30, 1.5))

S[slug("Fibre Startup 'GlasFix'")] = svg("#f4efe6",
    f'<path d="M10 90 V30 L95 16 L180 30 V90Z" fill="#e0dbd0" stroke="{INK}" stroke-width="1.5"/>'
    + f'<rect x="30" y="40" width="130" height="50" fill="#5a5a5a" stroke="{INK}" stroke-width="1.2"/>'
    + "".join(f'<line x1="30" y1="{y}" x2="160" y2="{y}" stroke="#4a4a4a" stroke-width="1"/>' for y in range(46, 90, 8))
    + f'<rect x="30" y="40" width="130" height="18" fill="#5a5a5a"/>'
    + f'<ellipse cx="62" cy="84" rx="14" ry="8" fill="{RED}" stroke="{INK}" stroke-width="1.2"/>' + spool(130, 78, 12)
    + f'<rect x="80" y="74" width="30" height="3" fill="#bfc6cc" stroke="{INK}"/><path d="M84 74 L88 62 L108 62 L106 74Z" fill="#26324a" stroke="{INK}"/>'
    + mini(98, 64, "#7fc8a9", "b", "#5a3b26")
    + f'<rect x="58" y="22" width="74" height="14" rx="2" fill="{FIBRE}" stroke="{INK}" stroke-width="1.2"/>' + text(95, 32.5, "GlasFix", 9, "#fff", 800, anchor="middle")
    + f'<g transform="translate(150 54)"><rect width="20" height="12" fill="#fff" stroke="{INK}"/>' + text(10, 8.5, "€ 0", 6, GREEN, anchor="middle") + '</g>')

S[slug("County Fibre Rollout")] = svg(SKY, cloud(150, 14) + flat(54, "#9cc98a")
    + f'<path d="M0 70 L190 62 L190 74 L0 84Z" fill="#9aa3ad"/><path d="M0 77 L190 68" stroke="#fff" stroke-width="1" stroke-dasharray="6 5"/>'
    + f'<path d="M0 88 L190 78 L190 82 L0 92Z" fill="#6b4a2a"/>'
    + f'<path d="M0 90 L190 80" stroke="{FIBRE}" stroke-width="2.5"/>'
    + "".join(f'<path d="M{x} 86 l-3 -6 6 0z" fill="#e07a2b" stroke="{INK}" stroke-width=".8"/>' for x in (40, 90, 140))
    + f'<g transform="translate(110 38)"><rect width="26" height="10" rx="2" fill="#f2c14e" stroke="{INK}"/><rect x="4" y="-8" width="12" height="8" fill="#f2c14e" stroke="{INK}"/>'
      f'<circle cx="6" cy="12" r="3" fill="{INK}"/><circle cx="20" cy="12" r="3" fill="{INK}"/><path d="M26 4 L38 0 L44 14" stroke="#f2c14e" stroke-width="3" fill="none"/></g>'
    + f'<g transform="translate(40 40)"><ellipse rx="9" ry="5" fill="#fff" stroke="{INK}" stroke-width="1"/><ellipse cx="-3" cy="-1" rx="3" ry="2" fill="{INK}"/>'
      f'<circle cx="9" cy="-3" r="3.5" fill="#fff" stroke="{INK}"/><path d="M-6 4 v5 M6 4 v5" stroke="{INK}" stroke-width="1.5"/></g>'
    + sign(150, 32, "Landkreis", fill="#fff"))

S[slug("Fibre Cooperative")] = svg(SKY, sun(170, 16, 7) + flat(62, "#9cc98a")
    + f'<rect y="74" width="190" height="26" fill="#b98b5a"/><path d="M20 74 L24 92 L170 92 L174 74Z" fill="#6b4a2a"/>' + duct(24, 170, 88)
    + "".join(mini(x, 54, c, s, h) + f'<path d="M{x + 4} 60 L{x + 12} 78" stroke="#5a3b26" stroke-width="1.5"/><path d="M{x + 10} 76 l5 4 -2 2z" fill="#888"/>'
              for x, c, s, h in ((30, GREEN, "a", "#5a3b26"), (64, ORANGE, "c", "#2b2b2b"), (98, BLUE, "e", "#d9a94a"), (132, GOLD, "d", "#2b1d14")))
    + house(156, 62, 16, 12) + sign(4, 34, "Genossenschaft", fill="#fff"))

S[slug("Fibre Startup 'Lichtgeschwindigkeit'")] = svg("#15192a",
    "".join(f'<circle cx="{x}" cy="{y}" r=".9" fill="#fff"/>' for x, y in ((12, 10), (40, 30), (80, 8), (150, 20), (180, 40), (110, 36)))
    + f'<path d="M0 62 C50 40 100 84 190 56" stroke="{FIBRE}" stroke-width="5" fill="none"/>'
    + f'<path d="M0 62 C50 40 100 84 190 56" stroke="#ffe680" stroke-width="2" fill="none" stroke-dasharray="2 14"/>'
    + "".join(f'<line x1="{x - 30}" y1="{y}" x2="{x - 6}" y2="{y}" stroke="#ffe680" stroke-width="1.2" opacity=".7"/>' for x, y in ((140, 60), (150, 66), (130, 70)))
    + f'<circle cx="150" cy="64" r="5" fill="#fff8c0"/>'
    + f'<rect x="20" y="74" width="60" height="22" fill="#2a3048" stroke="#4a5070"/>' + text(50, 88, "Lichtgeschw.", 6.5, "#ffe680", 800, anchor="middle")
    + f'<g transform="translate(130 12) rotate(30)"><path d="M0 0 L10 -4 L20 0 L10 4Z" fill="#c9a0e8"/></g>')

S[slug("Wastewater Association Mittelland")] = svg(SKY, cloud(40, 14) + flat(64, "#9cc98a")
    + basin(40, 72, 46) + basin(100, 76, 46) + basin(156, 70, 40, "#8aa86a")
    + f'<rect x="120" y="40" width="26" height="18" fill="#d8d3c8" stroke="{INK}" stroke-width="1.2"/>' + sign(4, 36, "Mittelland", fill="#fff"))

S[slug("Wastewater Association Unterland")] = svg("#6b5a4a",
    f'<rect y="0" width="190" height="24" fill="#9cc98a"/><rect y="22" width="190" height="4" fill="#9aa3ad"/>'
    + f'<rect x="80" y="12" width="20" height="10" fill="#555"/><ellipse cx="90" cy="22" rx="12" ry="3" fill="#444" stroke="{INK}"/>'
    + f'<rect x="84" y="24" width="12" height="30" fill="#4a3a2a"/>'
    + f'<ellipse cx="95" cy="72" rx="96" ry="22" fill="#5b6470" stroke="{INK}" stroke-width="2"/><ellipse cx="95" cy="72" rx="88" ry="17" fill="#3a4048"/>'
    + f'<path d="M7 80 Q95 92 183 80 Q95 100 7 80Z" fill="#6f8a5a"/>'
    + f'<g transform="translate(110 78)"><ellipse rx="8" ry="5" fill="#f2c14e" stroke="{INK}"/><circle cx="6" cy="-6" r="4.5" fill="#f2c14e" stroke="{INK}"/>'
      f'<path d="M10 -6 l4 1 -4 1.5z" fill="#e07a2b"/><circle cx="7" cy="-7" r=".9" fill="{INK}"/></g>'
    + "".join(f'<line x1="{x}" y1="62" x2="{x + 12}" y2="62" stroke="#8a9aa8" stroke-width="1" opacity=".6"/>' for x in (30, 140)))

S[slug("Water & Wastewater Board")] = svg("#eef0f3",
    f'<rect x="54" y="6" width="82" height="34" fill="#fff" stroke="{INK}" stroke-width="1.2"/>' + drop(78, 24, 1.4) + basin(108, 24, 28)
    + meeting_table(20, 74, 150, 6)
    + f'<g transform="translate(90 66)"><rect width="10" height="8" fill="#fff" stroke="{INK}" stroke-width=".8"/><rect x="12" y="1" width="10" height="7" fill="#fff" stroke="{INK}" stroke-width=".8"/></g>'
    + text(160, 20, "TOP 17", 6, GREY))

S[slug("Telecom Giant")] = svg("#cfe3f3", cloud(30, 20, .8)
    + office(70, 96, 50, 80, "#7b4fa8", "#d9c6ef") + radiotower(95, 16, 0, False)
    + f'<line x1="95" y1="16" x2="95" y2="0" stroke="{INK}" stroke-width="1.5"/>'
    + "".join(f'<path d="M{95 - r} {4 - r * .3} Q95 {4 - r} {95 + r} {4 - r * .3}" stroke="{RED}" stroke-width="1.2" fill="none" transform="rotate(180 95 4)"/>' for r in (5, 10))
    + office(130, 96, 24, 40, "#a8c0dc") + office(24, 96, 30, 30, "#a8c0dc")
    + mini(160, 82, GREY, "a") + f'<rect x="166" y="86" width="12" height="9" fill="#fff" stroke="{INK}" stroke-width=".8"/>'
    + text(172, 92, "§", 6, INK, anchor="middle"))

S[slug("Telecom Group")] = svg("#dfe8f2",
    office(20, 96, 36, 70, "#8fb0d6") + office(60, 96, 44, 86, "#6f94c4") + office(108, 96, 30, 56, "#8fb0d6")
    + f'<g transform="translate(160 40)"><ellipse rx="14" ry="10" fill="#fff" stroke="{INK}" stroke-width="1.5" transform="rotate(-30)"/>'
      f'<line x1="0" y1="0" x2="10" y2="-10" stroke="{INK}" stroke-width="1.5"/><circle cx="10" cy="-10" r="2" fill="{RED}"/><line x1="0" y1="8" x2="0" y2="56" stroke="{INK}" stroke-width="2"/></g>'
    + "".join(f'<path d="M{170 + r} {30 - r} q{r * .5} {r * .5} 0 {r}" stroke="{RED}" stroke-width="1.2" fill="none"/>' for r in (6, 12)))

S[slug("County Consortium")] = svg("#eef0f3",
    "".join(f'<line x1="{x}" y1="10" x2="{x}" y2="52" stroke="{INK}" stroke-width="1.2"/><path d="M{x} 10 h16 v10 h-16z" fill="{c}" stroke="{INK}" stroke-width="1"/>'
            for x, c in ((20, "#f2c14e"), (60, "#5b8bd0"), (110, FIBRE), (150, GREEN)))
    + bolt(28, 15, .4) + drop(68, 16, .5, "#fff") + meeting_table(14, 76, 162, 7)
    + text(95, 40, "?", 18, GREY, anchor="middle"))

S[slug("Municipal Utility Krähwinkel")] = svg("#d8dde3", cloud(150, 16, 1, "#eef1f4") + hills(70, "#a8c098", "#8aa87a")
    + pylon(20, 76, 46) + pylon(170, 74, 42) + wire([(11, 36), (161, 38)], INK, 1) + wire([(29, 36), (179, 38)], INK, 1)
    + crow(50, 39, 1) + crow(66, 41, 1) + crow(82, 42, 1) + crow(110, 42, 1) + crow(130, 41, .9)
    + house(60, 82, 16, 12, "#8a6a4a") + house(96, 80, 16, 12) + house(128, 84, 14, 10, "#a33b3b")
    + drop(150, 66, .8) + sign(40, 56, "Krähwinkel"))

S[slug("Gas & Heat Cooperative")] = svg(SKY, hills(70)
    + gastank(30, 80, 11) + heatplant(130, 80, 34, 18)
    + house(66, 84, 30, 18, GREEN) + f'<rect x="76" y="72" width="10" height="12" fill="#6b3d1e"/>'
    + mini(108, 72, ORANGE, "c") + mini(118, 72, BLUE, "a", "#d9a94a")
    + pipe(0, 190, 90, "#f2c14e"))

S[slug("Regional Power & Fibre Supplier")] = svg(SKY, cloud(100, 14) + hills(72)
    + turbine(160, 72, 40) + pylon(30, 80, 46) + pylon(110, 76, 40)
    + wire([(21, 40), (101, 42), (190, 48)]) + wire([(39, 40), (119, 42), (190, 50)], FIBRE, 2)
    + f'<rect x="56" y="80" width="30" height="12" fill="#d8d3c8" stroke="{INK}" stroke-width="1.2"/>' + bolt(64, 86, .45)
    + f'<rect x="74" y="82" width="8" height="8" fill="{FIBRE}"/>')

S[slug("Wastewater Association Oberland")] = svg("#d4e6f4",
    f'<path d="M0 60 L40 20 L70 44 L110 10 L150 40 L190 22 V100 H0Z" fill="#a8b8c8"/><path d="M110 10 L118 18 L102 18Z M40 20 L46 26 L34 26Z" fill="#fff"/>'
    + hills(74) + basin(70, 80, 50) + basin(134, 84, 40, "#8aa86a")
    + f'<path d="M190 70 Q150 70 140 76" stroke="#5b8bd0" stroke-width="3" fill="none"/>' + sign(6, 52, "Oberland", fill="#fff"))

S[slug("Radio Tower Operator")] = svg("#cfe3f3", cloud(40, 20)
    + f'<path d="M0 90 Q95 40 190 90 V100 H0Z" fill="#9cc98a"/>'
    + radiotower(95, 66, 54)
    + f'<rect x="80" y="62" width="30" height="12" fill="#d8d3c8" stroke="{INK}" stroke-width="1.2"/>'
    + house(20, 96, 14, 10) + house(160, 96, 14, 10, "#a33b3b")
    + f'<g transform="translate(150 30)"><rect width="16" height="10" rx="2" fill="#fff" stroke="{INK}"/>'
      + "".join(f'<rect x="{2 + i * 3.5}" y="{8 - i * 2}" width="2.5" height="{i * 2 + 1}" fill="{GREEN}"/>' for i in range(4)) + '</g>')

S[slug("Big-City Utility")] = svg("#cfe3f3",
    office(0, 96, 26, 50) + office(28, 96, 20, 70, "#6f94c4") + office(50, 96, 30, 40) + office(130, 96, 24, 64, "#6f94c4") + office(156, 96, 34, 44)
    + heatplant(84, 96, 40, 24) + gastank(70, 96, 0) + watertower(142, 32, 10)
    + pylon(176, 52, 24) + bolt(40, 16, 1) + flame(64, 40, 1) + drop(150, 16, 1) + text(110, 16, "♨", 12, ORANGE, anchor="middle")
    + f'<rect x="0" y="94" width="190" height="6" fill="#9aa3ad"/>')

# ================================================================== events
S[slug("Meeting That Could Have Been an Email")] = svg("#eceef1",
    f'<rect x="56" y="6" width="78" height="40" fill="#fff" stroke="{INK}" stroke-width="1.5"/>' + text(95, 18, "AGENDA", 7, GREY, anchor="middle")
    + "".join(f'<rect x="64" y="{24 + i * 6}" width="{50 - i * 8}" height="3" fill="#bfc6cc"/>' for i in range(3))
    + f'<g transform="translate(150 12)"><circle r="10" fill="#fff" stroke="{INK}" stroke-width="1.5"/><path d="M0 0 V-7 M0 0 L5 3" stroke="{INK}" stroke-width="1.5"/></g>'
    + meeting_table(14, 76, 162, 6)
    + text(42, 52, "z", 8, GREY) + text(48, 46, "Z", 10, GREY) + text(130, 50, "z", 8, GREY)
    + f'<g transform="translate(14 14) rotate(-12)"><rect width="26" height="17" fill="#fff" stroke="{INK}" stroke-width="1.3"/><path d="M0 0 L13 10 L26 0" fill="none" stroke="{INK}" stroke-width="1.3"/></g>'
    + f'<g stroke="{RED}" stroke-width="1.2" fill="none"><circle cx="27" cy="22" r="14"/></g>')

S[slug("Wrong Coordinate System")] = svg("#5b8bd0",
    "".join(f'<path d="M0 {y} q15 -4 30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0" stroke="#8ab4f8" stroke-width="1.5" fill="none"/>' for y in (20, 46, 72, 94))
    + f'<path d="M110 0 Q130 20 140 50 Q150 80 190 100 V0Z" fill="#9cc98a" stroke="{INK}" stroke-width="1.2"/>'
    + house(150, 40, 14, 10) + house(168, 60, 12, 9, "#a33b3b")
    + f'<path d="M160 70 q-6 0 -6 6 q0 5 6 12 q6 -7 6 -12 q0 -6 -6 -6z" fill="none" stroke="{GREY}" stroke-width="1.2" stroke-dasharray="2 1.5"/>'
    + f'<g transform="translate(30 50)"><rect x="-4" y="0" width="8" height="14" rx="2" fill="{RED}" stroke="{INK}" stroke-width="1.2"/><rect x="-6" y="4" width="12" height="3" fill="{RED}" stroke="{INK}"/></g>'
    + f'<path d="M30 26 q-7 0 -7 7 q0 6 7 14 q7 -8 7 -14 q0 -7 -7 -7z" fill="{RED}" stroke="{INK}" stroke-width="1.2"/><circle cx="30" cy="33" r="2.5" fill="#fff"/>'
    + f'<path d="M150 80 Q95 96 46 40" stroke="#fff" stroke-width="1.5" fill="none" stroke-dasharray="4 3"/><path d="M46 40 l2 7 4 -5z" fill="#fff"/>'
    + text(96, 90, "200 km", 8, "#fff", 800, anchor="middle"))

S[slug("New Regulation")] = svg("#f3efe6",
    "".join(f'<rect x="{30 + i * 3}" y="{80 - i * 12}" width="70" height="12" fill="{c}" stroke="{INK}" stroke-width="1.2"/>'
            f'<rect x="{90 + i * 3}" y="{82 - i * 12}" width="6" height="8" fill="#fff" stroke="{INK}" stroke-width=".8"/>'
            for i, c in enumerate(("#2f6fb5", "#a33b3b", "#2c8a5a", "#5b6470", "#b5892f", "#7b4fa8")))
    + text(150, 64, "§", 56, "#1f3864", 800, anchor="middle")
    + f'<g transform="translate(150 80) rotate(-14)"><rect x="-26" y="-9" width="52" height="16" rx="2" fill="none" stroke="{RED}" stroke-width="2"/>'
    + text(0, 3, "NEU", 10, RED, 800, anchor="middle") + '</g>')

S[slug("Funding Deadline")] = svg("#eef3ea",
    f'<g transform="translate(50 50)"><path d="M-18 -34 H18 L4 0 L18 34 H-18 L-4 0Z" fill="#f2e6b8" stroke="{INK}" stroke-width="1.5"/>'
    f'<path d="M-13 -30 H13 L1 -4Z" fill="#d9a94a"/><path d="M-1 0 L1 0 L12 30 H-12Z" fill="#d9a94a"/><line x1="0" y1="-4" x2="0" y2="20" stroke="#d9a94a" stroke-width="1"/>'
    f'<rect x="-22" y="-38" width="44" height="5" fill="#5a3b26"/><rect x="-22" y="33" width="44" height="5" fill="#5a3b26"/></g>'
    + f'<g transform="translate(96 22)"><rect width="40" height="40" rx="2" fill="#fff" stroke="{INK}" stroke-width="1.5"/><rect width="40" height="10" rx="2" fill="{RED}"/>'
    + text(20, 32, "31", 16, INK, 800, anchor="middle") + '</g>'
    + f'<g transform="translate(160 64)"><path d="M-16 20 Q-20 0 -8 -6 L8 -6 Q20 0 16 20Z" fill="#c9a26a" stroke="{INK}" stroke-width="1.5"/>'
    f'<path d="M-8 -6 L-12 -14 L12 -14 L8 -6" fill="#c9a26a" stroke="{INK}" stroke-width="1.5"/>' + text(0, 12, "€", 14, "#5a3b26", 800, anchor="middle") + '</g>'
    + spool(150, 22, 10))

S[slug("Update During the Customer Demo")] = svg("#2a2e38",
    f'<rect x="50" y="6" width="120" height="54" fill="#eaf1fb" stroke="{INK}" stroke-width="1.5"/>'
    + f'<circle cx="110" cy="24" r="7" fill="none" stroke="#2f6fb5" stroke-width="2.5" stroke-dasharray="30 14"/>'
    + text(110, 42, "Updating… 3 %", 7, "#1f3864", anchor="middle")
    + f'<rect x="70" y="48" width="80" height="5" fill="#fff" stroke="{INK}" stroke-width=".8"/><rect x="70" y="48" width="3" height="5" fill="#2f6fb5"/>'
    + person(28, 40, "#26324a", arms=[(52, 30)], skin="a", hair="brown", style="short", mood="worried", look=2)
    + f'<path d="M40 26 q2 4 0 6 q-2 -2 0 -6z" fill="#8ab4f8"/>'
    + "".join(mini(x, 76, c, s) for x, c, s in ((84, GREY, "a"), (106, BLUE, "c"), (128, GREEN, "e"), (150, GREY, "b"), (172, PURPLE, "d"))))

S[slug("Merge Conflict")] = svg("#f3f3f6",
    f'<path d="M10 50 H180" stroke="{GREY}" stroke-width="3"/>'
    + f'<path d="M30 50 Q50 16 90 18 Q118 20 120 46" stroke="{BLUE}" stroke-width="3" fill="none"/>'
    + f'<path d="M50 50 Q70 86 100 82 Q118 80 120 54" stroke="{ORANGE}" stroke-width="3" fill="none"/>'
    + "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#fff" stroke="{c}" stroke-width="2"/>' for x, y, c in
              ((30, 50, GREY), (50, 50, GREY), (62, 22, BLUE), (92, 18, BLUE), (76, 80, ORANGE), (102, 82, ORANGE), (160, 50, GREY)))
    + f'<path d="M120 50 l5 -12 3 9 9 -5 -4 9 11 2 -10 4 7 8 -10 -3 -1 10 -5 -9 -6 7 1 -10 -10 -2 9 -4 -7 -7z" fill="#ffe14d" stroke="{RED}" stroke-width="1.2"/>'
    + text(124, 96, "&lt;&lt;&lt;&lt;&lt;&lt;&lt; HEAD", 6, RED, mono=True, anchor="middle"))

S[slug("Wiki Reorganization")] = svg("#ece4f6",
    f'<path d="M110 96 Q100 70 120 56 Q150 40 130 24 Q120 14 140 4" stroke="#cbb8e3" stroke-width="16" fill="none" stroke-linecap="round"/>'
    + "".join(f'<g transform="translate({x} {y}) rotate({r})"><rect width="16" height="20" fill="#fff" stroke="{INK}" stroke-width="1"/>'
              f'<rect x="3" y="4" width="10" height="2" fill="#bfc6cc"/><rect x="3" y="8" width="7" height="2" fill="#bfc6cc"/></g>'
              for x, y, r in ((100, 60, -20), (130, 40, 25), (116, 14, -35), (150, 66, 15), (160, 20, -10), (138, 4, 40)))
    + "".join(f'<g transform="translate({x} {y}) rotate({r})"><path d="M0 0 h7 l2 3 h11 v12 h-20z" fill="#f2c14e" stroke="{INK}" stroke-width="1"/></g>'
              for x, y, r in ((90, 30, 20), (160, 46, -25)))
    + person(44, 40, PURPLE, skin="c", hair="black", style="short", mood="open", look=3)
    + text(66, 24, "?", 14, PURPLE, 800) + text(18, 20, "?", 10, PURPLE, 800))

S[slug("Dead Zone")] = svg(SKY, cloud(150, 20) + f'<path d="M0 100 L0 80 Q60 50 110 70 Q150 86 190 78 V100Z" fill="#9cc98a"/>'
    + f'<g transform="translate(130 60)"><path d="M-10 0 L0 -40 L10 0" stroke="{GREY}" stroke-width="2" fill="none"/>'
    f'<circle cx="0" cy="-40" r="2" fill="{GREY}"/><path d="M-14 -46 L14 -18 M14 -46 L-14 -18" stroke="{RED}" stroke-width="3"/></g>'
    + person(56, 44, "#f2c14e", arms=[(76, 22)], skin="a", hair="brown", style="short", mood="worried", look=2)
    + f'<rect x="72" y="8" width="10" height="16" rx="2" fill="#26324a" stroke="{INK}" stroke-width="1.2"/>'
    + "".join(f'<rect x="{86 + i * 4}" y="{20 - i * 3}" width="3" height="{i * 3 + 2}" fill="none" stroke="{GREY}" stroke-width=".8"/>' for i in range(4))
    + f'<path d="M38 70 h36 M40 84 h32" stroke="#c0c0c0" stroke-width="3"/>')

S[slug("Ticket System Migration")] = svg("#eef0f3",
    f'<rect x="10" y="40" width="40" height="40" fill="#bfc6cc" stroke="{INK}" stroke-width="1.5"/>' + text(30, 64, "ALT", 9, GREY, 800, anchor="middle")
    + f'<rect x="140" y="40" width="40" height="40" fill="#8ab4f8" stroke="{INK}" stroke-width="1.5"/>' + text(160, 64, "NEU", 9, "#1f3864", 800, anchor="middle")
    + f'<rect x="50" y="56" width="90" height="6" fill="#5b6470" stroke="{INK}"/>'
    + "".join(f'<circle cx="{x}" cy="65" r="3" fill="#888" stroke="{INK}" stroke-width=".8"/>' for x in range(56, 140, 12))
    + ticket(58, 46, -5) + ticket(80, 46, 4) + ticket(118, 46, -3)
    + f'<ellipse cx="100" cy="90" rx="14" ry="4" fill="{INK}"/>' + ticket(94, 72, 40) + ticket(102, 80, -30)
    + text(100, 30, "?", 14, RED, 800, anchor="middle"))

S[slug("Headhunter Calls")] = svg("#2a2e38",
    f'<path d="M0 0 H190 V12 Q95 22 0 12Z" fill="#3a3f4a"/>'
    + f'<line x1="150" y1="0" x2="150" y2="10" stroke="#888"/><path d="M150 10 Q154 60 120 60" stroke="#ccc" stroke-width="1" fill="none"/>'
    + f'<path d="M120 60 q-6 0 -6 6 q0 6 6 6" stroke="#ccc" stroke-width="1.8" fill="none"/>'
    + f'<g transform="translate(120 52)"><circle r="7" fill="#f2c14e" stroke="{INK}"/>' + text(0, 3, "€", 9, INK, 800, anchor="middle") + '</g>'
    + person(60, 44, BLUE, arms=[(104, 56)], skin="b", hair="blond", style="short", mood="open", look=4)
    + f'<g transform="translate(164 70)"><rect x="-14" y="-6" width="28" height="18" rx="3" fill="{INK}" stroke="#555"/>'
    f'<rect x="-10" y="-14" width="20" height="9" rx="4" fill="{INK}" stroke="#555"/>'
    + "".join(f'<path d="M{-16 - r} -18 q-3 -4 0 -8" stroke="#f2c14e" stroke-width="1.3" fill="none"/>' for r in (0, 5)) + '</g>')

S[slug("Month-End Close")] = svg("#eef3ea",
    f'<rect x="100" y="8" width="80" height="84" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
    + "".join(f'<line x1="100" y1="{y}" x2="180" y2="{y}" stroke="#d5d9e0"/>' for y in range(20, 92, 9))
    + f'<line x1="140" y1="8" x2="140" y2="92" stroke="#d5d9e0"/>'
    + "".join(text(160, 18 + i * 9, h, 6, GREEN if h != "?" else RED, mono=True, anchor="middle") for i, h in enumerate(("8,0", "8,0", "?", "7,5", "8,0", "?", "9,5", "8,0", "?")))
    + "".join(text(120, 18 + i * 9, f"{22 + i}.", 6, GREY, mono=True, anchor="middle") for i in range(9))
    + person(52, 40, GREEN, arms=[(98, 50)], skin="d", hair="black", style="long", mood="flat", look=3)
    + f'<g transform="translate(18 18)"><circle r="12" fill="#fff" stroke="{INK}" stroke-width="1.5"/><rect x="-2" y="-16" width="4" height="4" fill="{INK}"/>'
    f'<path d="M0 0 V-8 M0 0 L6 4" stroke="{RED}" stroke-width="1.5"/></g>')

# ================================================================== quarters
S[slug("Q1 — Budget Approval")] = svg("#eef3ea",
    f'<rect x="20" y="14" width="80" height="78" fill="#fff" stroke="{INK}" stroke-width="1.5"/>' + text(60, 26, "BUDGET", 8, "#1f3864", 800, anchor="middle")
    + "".join(f'<rect x="28" y="{34 + i * 8}" width="{40 - (i * 9) % 20}" height="3" fill="#bfc6cc"/><rect x="78" y="{34 + i * 8}" width="14" height="3" fill="#bfc6cc"/>' for i in range(5))
    + f'<g transform="translate(66 74) rotate(-12)"><circle r="14" fill="none" stroke="{GREEN}" stroke-width="2.5"/><path d="M-7 0 l5 5 9 -10" stroke="{GREEN}" stroke-width="3" fill="none"/></g>'
    + f'<g transform="translate(140 20)"><rect x="-6" y="0" width="12" height="18" rx="3" fill="#8a5a3a" stroke="{INK}" stroke-width="1.2"/>'
    f'<rect x="-14" y="18" width="28" height="8" rx="2" fill="#5a3b26" stroke="{INK}" stroke-width="1.2"/></g>'
    + "".join(f'<rect x="{x}" y="{y}" width="26" height="6" rx="1" fill="#7fc8a9" stroke="{INK}" stroke-width="1"/>' for x, y in ((120, 86), (122, 80), (118, 74), (150, 86), (152, 80)))
    + star(170, 60, 6))

S[slug("Q2 — Trade Fair Season")] = svg("#e9edf2",
    f'<path d="M0 0 H190 V18 H0Z" fill="#cfd6df"/>' + "".join(f'<line x1="{x}" y1="0" x2="{x - 10}" y2="18" stroke="#b8c0ca"/>' for x in range(10, 200, 20))
    + "".join(f'<rect x="{x}" y="28" width="52" height="12" fill="{c}" stroke="{INK}" stroke-width="1.2"/>'
              f'<rect x="{x}" y="40" width="52" height="30" fill="#fff" stroke="{INK}" stroke-width="1.2"/>'
              f'<rect x="{x + 6}" y="58" width="40" height="12" fill="{c}" opacity=".35"/>'
              for x, c in ((6, BLUE), (68, ORANGE), (130, GREEN)))
    + text(32, 37, "BIS", 8, "#fff", 800, anchor="middle")
    + f'<rect y="84" width="190" height="16" fill="#9aa3ad"/>'
    + "".join(mini(x, 72, c, s, h) + f'<rect x="{x - 2}" y="{80}" width="4" height="5" fill="#fff" stroke="{INK}" stroke-width=".6"/>'
              for x, c, s, h in ((24, GOLD, "a", "#5a3b26"), (50, GREY, "c", None), (92, PURPLE, "e", "#d9a94a"), (118, BLUE, "d", "#2b1d14"), (160, GREEN, "b", None)))
    + "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="{c}" stroke="{INK}" stroke-width=".8"/>' for x, y, c in ((40, 50, RED), (100, 48, "#f2c14e"), (160, 50, "#8ab4f8"))))

S[slug("Q3 — Summer Holidays")] = svg("#bfe3f7", sun(160, 18, 10)
    + f'<path d="M0 60 q20 -4 40 0 t40 0 t40 0 t40 0 t40 0 V72 H0Z" fill="#5b8bd0"/><rect y="70" width="190" height="30" fill="#f2dfa8"/>'
    + f'<line x1="60" y1="28" x2="64" y2="88" stroke="#5a3b26" stroke-width="2"/>'
    + f'<path d="M28 34 Q60 6 94 30Z" fill="{RED}" stroke="{INK}" stroke-width="1.2"/><path d="M45 26 Q60 12 77 24" stroke="#fff" stroke-width="3" fill="none"/>'
    + f'<path d="M84 90 L94 70 L120 70 L112 90" fill="none" stroke="{INK}" stroke-width="1.5"/><path d="M92 74 L118 74 L110 88 L86 88Z" fill="{BLUE}" stroke="{INK}" stroke-width="1"/>'
    + head(104, 64, "c", "brown", "short", "smile") + f'<rect x="97" y="62" width="14" height="4" rx="2" fill="{INK}"/>'
    + f'<g transform="translate(140 66)"><rect width="34" height="22" rx="2" fill="#26324a" stroke="{INK}" stroke-width="1.2"/><rect x="3" y="3" width="28" height="16" fill="#fff"/>'
    f'<rect x="8" y="6" width="18" height="11" fill="#fff" stroke="{INK}" stroke-width=".9"/><path d="M8 6 L17 12 L26 6" fill="none" stroke="{INK}" stroke-width=".9"/>'
    + sun(28, 6, 3) + '</g>'
    + f'<g transform="translate(20 80)"><ellipse rx="10" ry="4" fill="#e57373"/><rect x="-2" y="-14" width="4" height="12" fill="#8a5a3a"/></g>')


# ================================================================== roles
def bisbox(x, y, w=40, h=30, c=BLUE):
    return (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="1.5"/>'
            f'<path d="M{x} {y - h} l8 -8 h{w} l-8 8Z" fill="#8ab4f8" stroke="{INK}" stroke-width="1.5"/>'
            f'<path d="M{x + w} {y - h} l8 -8 v{h} l-8 8Z" fill="#1f4e86" stroke="{INK}" stroke-width="1.5"/>'
            + text(x + w / 2, y - h / 2 + 4, "BIS", h * .35, "#fff", 800, anchor="middle"))


def trophy(x, y, s=1, c="#e0b84a"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-12 -30 H12 V-20 Q12 -6 0 -4 Q-12 -6 -12 -20Z" fill="{c}" stroke="{INK}" stroke-width="1.5"/>'
            f'<path d="M-12 -26 Q-20 -26 -18 -18 Q-16 -12 -9 -12 M12 -26 Q20 -26 18 -18 Q16 -12 9 -12" fill="none" stroke="{INK}" stroke-width="1.5"/>'
            f'<rect x="-3" y="-5" width="6" height="7" fill="{c}" stroke="{INK}" stroke-width="1.2"/>'
            f'<rect x="-10" y="2" width="20" height="6" rx="1" fill="#5a3b26" stroke="{INK}" stroke-width="1.2"/></g>')


def rays(x, y, c="#f6e7b0"):
    return "".join(f'<path d="M{x} {y} L{x + 120 * dx - 8 * dy} {y + 120 * dy + 8 * dx} L{x + 120 * dx + 8 * dy} {y + 120 * dy - 8 * dx}Z" fill="{c}"/>'
                   for dx, dy in ((1, 0), (-1, 0), (0, -1), (.7, -.7), (-.7, -.7), (.7, .7), (-.7, .7), (0, 1)))


S[slug("Standard Development")] = svg("#e3edf8", flat(84, "#c9d3e3")
    + bisbox(70, 84, 50, 40)
    + "".join(f'<line x1="{x}" y1="64" x2="{x}" y2="86" stroke="{GOLD}" stroke-width="2.5"/><circle cx="{x}" cy="63" r="3" fill="{GOLD}" stroke="{INK}"/>' for x in (54, 142))
    + f'<path d="M54 68 Q70 76 70 70 M130 70 Q136 76 142 68" stroke="{RED}" stroke-width="3" fill="none"/>'
    + mini(42, 60, BLUE, "a", "#5a3b26") + mini(152, 60, BLUE, "d", "#2b1d14")
    + f'<g transform="translate(150 24) rotate(18)"><path d="M0 0 L12 -6 L12 6Z" fill="{ORANGE}" stroke="{INK}"/><rect x="12" y="-3" width="14" height="6" fill="{ORANGE}" stroke="{INK}"/></g>'
    + f'<path d="M136 30 Q126 20 118 28" stroke="{GREY}" stroke-width="1.2" fill="none" stroke-dasharray="2 2"/><path d="M118 28 l1 -5 4 3z" fill="{GREY}"/>'
    + f'<circle cx="30" cy="22" r="10" fill="none" stroke="{RED}" stroke-width="2.5"/><line x1="23" y1="29" x2="37" y2="15" stroke="{RED}" stroke-width="2.5"/>'
    + text(30, 25.5, "🔧", 8, INK, anchor="middle"))

S[slug("Project Development")] = svg("#fbe9df", flat(84, "#e8cdb8")
    + bisbox(70, 84, 50, 40)
    + f'<g stroke="{INK}" stroke-width="1.3"><rect x="60" y="54" width="12" height="8" fill="#bfc6cc"/><rect x="118" y="40" width="20" height="6" fill="#7fc8a9"/>'
      f'<path d="M96 36 V20 M90 20 h12" fill="none"/><circle cx="96" cy="18" r="3" fill="{RED}"/><rect x="88" y="78" width="30" height="8" fill="#f2c14e"/>'
      f'<rect x="124" y="60" width="16" height="12" rx="2" fill="#c9a0e8"/></g>'
    + f'<g opacity=".9"><rect x="66" y="40" width="30" height="7" fill="#b9bec4" transform="rotate(-30 81 43)"/><rect x="100" y="64" width="26" height="7" fill="#b9bec4" transform="rotate(20 113 67)"/></g>'
    + mini(36, 62, ORANGE, "a", "#a8452a") + f'<path d="M40 68 L58 58" stroke="{GREY}" stroke-width="3"/><circle cx="59" cy="57" r="3.5" fill="none" stroke="{GREY}" stroke-width="2"/>'
    + mini(160, 62, ORANGE, "c", "#2b2b2b") + f'<path d="M156 68 L142 56" stroke="{GREY}" stroke-width="3"/>'
    + "".join(text(x, y, "🔧", 9, INK, anchor="middle") for x, y in ((24, 24), (168, 30), (150, 14))))

S[slug("Sales")] = svg("#fbf1dc", rays(95, 50)
    + f'<rect y="78" width="190" height="22" fill="#8a3a3a"/><rect y="76" width="190" height="4" fill="#6b2a2a"/>'
    + f'<rect x="120" y="14" width="60" height="36" fill="#fff" stroke="{INK}" stroke-width="1.5"/><path d="M126 42 L170 42" stroke="{INK}" stroke-width="1.5"/>'
    + text(140, 34, "Q3", 16, RED, 800, anchor="middle") + star(166, 24, 6)
    + person(60, 40, "#26324a", arms=[(118, 30), (24, 30)], skin="a", hair="brown", style="short", mood="grin", look=2)
    + f'<path d="M54 54 L60 60 L66 54" fill="#fff" stroke="{INK}" stroke-width="1"/><path d="M58 56 h4 l1 12 -3 4 -3 -4z" fill="{GOLD}" stroke="{INK}" stroke-width=".8"/>'
    + mini(150, 62, GOLD, "d", "#2b1d14") + mini(170, 62, GOLD, "e", "#d9a94a"))

S[slug("Consulting")] = svg("#e6f2ec",
    f'<g transform="translate(130 50)"><circle r="30" fill="#bfe0cc" stroke="{INK}" stroke-width="1.5"/>'
    + "".join(f'<rect x="-5" y="-38" width="10" height="12" fill="#bfe0cc" stroke="{INK}" stroke-width="1.5" transform="rotate({a})"/>' for a in range(0, 360, 45))
    + f'<circle r="30" fill="#bfe0cc"/><circle r="12" fill="#e6f2ec" stroke="{INK}" stroke-width="1.5"/></g>'
    + "".join(f'<line x1="112" y1="{y}" x2="148" y2="{y}" stroke="{GREY}" stroke-width="2.5" stroke-linecap="round"/><circle cx="{x}" cy="{y}" r="3.5" fill="{GREEN}" stroke="{INK}"/>'
              for x, y in ((120, 38), (140, 62)))
    + person(50, 40, GREEN, arms=[(96, 34)], skin="b", hair="grey", style="bun", mood="grin", look=3, glasses=True)
    + f'<path d="M42 54 L50 62 L58 54" fill="#fff" stroke="{INK}" stroke-width="1"/>' + star(100, 28, 5))

S[slug("Project Management")] = svg("#eceef1",
    f'<g transform="translate(100 10)"><rect width="70" height="70" rx="2" fill="#fff" stroke="{INK}" stroke-width="1.5"/><rect width="70" height="14" rx="2" fill="{RED}"/>'
    + "".join(f'<rect x="{6 + (i % 7) * 9}" y="{20 + (i // 7) * 9}" width="7" height="7" fill="#eef0f3"/>' for i in range(35))
    + f'<path d="M14 28 l7 -7 M14 21 l7 7" stroke="{RED}" stroke-width="2"/><circle cx="58.5" cy="59.5" r="6" fill="none" stroke="{GREEN}" stroke-width="2"/>'
      f'<path d="M22 30 Q40 70 52 58" stroke="{GREY}" stroke-width="1.5" fill="none" stroke-dasharray="3 2"/><path d="M52 58 l-6 -1 3 -4z" fill="{GREY}"/></g>'
    + person(52, 40, GREY, arms=[(98, 50)], skin="c", hair="black", style="short", mood="smile", look=3)
    + f'<g transform="translate(14 62)"><rect width="20" height="26" rx="2" fill="#a8702e" stroke="{INK}"/><rect x="3" y="4" width="14" height="20" fill="#fff"/></g>')

S[slug("Support")] = svg("#ece4f6",
    f'<g transform="translate(140 46)"><circle r="30" fill="#fff" stroke="{INK}" stroke-width="2"/><circle r="24" fill="{PURPLE}"/>'
    f'<path d="M-11 -9 A14 14 0 1 0 11 -9" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/><line x1="0" y1="-18" x2="0" y2="-2" stroke="#fff" stroke-width="4" stroke-linecap="round"/></g>'
    + person(56, 40, PURPLE, arms=[(110, 44)], skin="d", hair="black", style="curly", mood="smile", look=3)
    + f'<path d="M42 40 Q42 22 56 22 Q70 22 70 40" stroke="{INK}" stroke-width="2.5" fill="none"/><rect x="39" y="36" width="6" height="9" rx="2" fill="#333"/>'
    + f'<path d="M42 45 Q44 52 52 51" stroke="{INK}" stroke-width="1.6" fill="none"/>'
    + f'<path d="M168 22 a8 8 0 1 1 -4 -6" stroke="{GREEN}" stroke-width="2" fill="none"/><path d="M164 12 l1 5 -5 0z" fill="{GREEN}"/>')

# ================================================================== awards
S[slug("Feature King")] = svg("#fbf1dc", rays(95, 60)
    + "".join(f'<rect x="{70 + (i % 2) * 4}" y="{86 - i * 7}" width="50" height="7" fill="{c}" stroke="{INK}" stroke-width="1"/>'
              for i, c in enumerate(("#8ab4f8", "#7fc8a9", "#f2c14e", "#e57373", "#c9a0e8", "#8ab4f8", "#7fc8a9")))
    + f'<path d="M74 37 L74 20 L84 30 L95 14 L106 30 L116 20 L116 37Z" fill="#e0b84a" stroke="{INK}" stroke-width="1.5"/>'
    + "".join(f'<circle cx="{x}" cy="30" r="2.5" fill="{c}"/>' for x, c in ((84, RED), (95, BLUE), (106, GREEN))))

S[slug("Ticket Hero")] = svg("#ece4f6", rays(95, 50, "#e2d6f0")
    + f'<rect x="64" y="56" width="62" height="30" rx="3" fill="#fff" stroke="{INK}" stroke-width="1.5"/>' + text(95, 78, "0", 20, GREEN, 800, anchor="middle")
    + trophy(95, 40, 1)
    + "".join(ticket(x, y, r) for x, y, r in ((18, 70, -20), (30, 84, 15), (150, 76, 25), (164, 62, -10)))
    + f'<path d="M14 92 L44 60" stroke="#8a5a3a" stroke-width="3"/><path d="M40 56 l12 4 -8 10z" fill="#e0b84a" stroke="{INK}"/>')

S[slug("Customer Darling")] = svg("#fde8ec",
    f'<path d="M95 86 C40 50 60 10 95 34 C130 10 150 50 95 86Z" fill="#e57373" stroke="{INK}" stroke-width="2"/>'
    + house(30, 90, 16, 12) + house(150, 90, 16, 12, "#a33b3b") + office(16, 50, 16, 26) + office(160, 54, 16, 30, "#a8c0dc")
    + "".join(f'<path d="M{x} {y} c-3 -4 -8 0 0 6 c8 -6 3 -10 0 -6z" fill="#e57373"/>' for x, y in ((50, 30), (140, 24), (60, 70), (130, 66)))
    + star(95, 50, 9, "#fff"))

S[slug("Municipal Whisperer")] = svg("#e9f3e6", hills(74)
    + house(110, 82, 18, 14) + church(134, 82) + house(152, 84, 16, 12, "#a33b3b") + watertower(176, 80, 16)
    + person(50, 40, GREEN, arms=[(70, 46)], skin="a", hair="brown", style="long", mood="smile", look=4)
    + f'<path d="M66 40 Q72 46 66 52" stroke="{INK}" stroke-width="1.2" fill="none"/>'
    + "".join(f'<path d="M{78 + i * 7} {40 - i} q3 3 0 6" stroke="{GREY}" stroke-width="1.2" fill="none" opacity="{1 - i * .25}"/>' for i in range(3))
    + bubble(96, 12, 36, 18, text(114, 24, "psst…", 7, GREY, anchor="middle")))

S[slug("Interface Pope")] = svg("#f3ece4", rays(95, 40, "#efe0c8")
    + f'<path d="M78 34 Q95 -4 112 34Z" fill="#fff" stroke="{INK}" stroke-width="1.5"/><path d="M95 6 V34 M84 20 H106" stroke="{GOLD}" stroke-width="2.5"/>'
    + person(95, 46, "#f4f0e6", arms=[(130, 60)], skin="a", hair="grey", style="bald", mood="smile")
    + f'<line x1="130" y1="96" x2="134" y2="22" stroke="{GOLD}" stroke-width="3"/>'
    + f'<g transform="translate(134 16)"><rect x="-7" y="-6" width="14" height="12" rx="2" fill="#bfc6cc" stroke="{INK}"/><path d="M-3 -6 v-6 M3 -6 v-6" stroke="{INK}" stroke-width="2"/></g>'
    + f'<path d="M0 80 C30 60 50 96 80 86" stroke="{BLUE}" stroke-width="3" fill="none"/><path d="M190 84 C160 66 150 96 116 88" stroke="{ORANGE}" stroke-width="3" fill="none"/>')

S[slug("Customizing Artist")] = svg("#fbe9df",
    f'<line x1="70" y1="80" x2="62" y2="100" stroke="#5a3b26" stroke-width="3"/><line x1="140" y1="80" x2="148" y2="100" stroke="#5a3b26" stroke-width="3"/>'
    + f'<rect x="56" y="8" width="98" height="74" fill="#fff" stroke="{INK}" stroke-width="2"/>' + bisbox(80, 70, 40, 34, "#6f94c4")
    + "".join(f'<path d="M{x} {y} q6 -4 10 2 q4 6 10 0" stroke="{c}" stroke-width="3" fill="none"/>' for x, y, c in ((66, 20, RED), (120, 66, GREEN), (126, 22, "#f2c14e"), (64, 64, PURPLE)))
    + "".join(text(x, y, "🔧", 9, INK, anchor="middle") for x, y in ((90, 30), (130, 44), (72, 48)))
    + f'<ellipse cx="26" cy="74" rx="18" ry="11" fill="#d9b27c" stroke="{INK}" stroke-width="1.5"/>'
    + "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="{c}"/>' for x, y, c in ((18, 70, RED), (26, 66, BLUE), (34, 72, GREEN), (24, 78, "#f2c14e"))))

S[slug("Pure Standard")] = svg("#e3edf8", rays(95, 52, "#eef4fb")
    + bisbox(70, 90, 50, 40)
    + "".join(f'<path d="M{x} {y} l2 -6 2 6 6 2 -6 2 -2 6 -2 -6 -6 -2z" fill="#f2c14e"/>' for x, y in ((50, 30), (140, 22), (152, 60), (40, 66), (96, 12)))
    + f'<g transform="translate(150 80)"><circle r="14" fill="{GREEN}" stroke="{INK}" stroke-width="1.5"/><circle r="10" fill="none" stroke="#fff" stroke-width="1"/>'
    + text(0, 3, "100%", 7, "#fff", 800, anchor="middle") + '</g>')

S[slug("Full Coverage")] = svg("#e9f3e6",
    f'<path d="M30 20 L80 10 L130 18 L170 40 L160 80 L110 92 L50 86 L20 60Z" fill="#c9e6b8" stroke="{INK}" stroke-width="1.5"/>'
    + "".join(f'<path d="M{x} {y} q-7 0 -7 7 q0 6 7 13 q7 -7 7 -13 q0 -7 -7 -7z" fill="#fff" stroke="{INK}" stroke-width="1.2"/>' for x, y in ((50, 26), (100, 20), (144, 40), (70, 56), (124, 64)))
    + bolt(50, 33, .45) + flame(100, 29, .5) + drop(144, 48, .6) + text(70, 66, "♨", 8, ORANGE, anchor="middle")
    + f'<path d="M124 60 m-3 4 a4 4 0 0 1 6 0 M124 60 m-5 2 a7 7 0 0 1 10 0" stroke="{FIBRE}" stroke-width="1.3" fill="none"/>')

S[slug("Team Player")] = svg("#eef0f3", rays(95, 50, "#e2e5ea")
    + "".join(person(x, 46, c, arms=[(x + d, 26)], skin=s, hair=h, style=st, mood="grin", look=0)
              for x, c, s, h, st, d in ((30, BLUE, "a", "brown", "short", 18), (72, ORANGE, "d", "black", "curly", 12),
                                        (118, GREEN, "e", "blond", "long", -12), (160, PURPLE, "c", "dark", "ponytail", -18)))
    + "".join(f'<path d="M{x} 14 l1.5 -4 1.5 4 4 1.5 -4 1.5 -1.5 4 -1.5 -4 -4 -1.5z" fill="#f2c14e"/>' for x in (54, 95, 138)))


if __name__ == "__main__":
    for name, content in S.items():
        (OUT / f"{name}.svg").write_text(content, encoding="utf-8")
    print(f"wrote {len(S)} SVGs")
