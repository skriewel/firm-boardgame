"""Illustrations for the mini expansion "Hotfix" (booster.py): awards, events, target agreements, year mottos.

python src/gen_booster.py   -> art/<slug of the English card name>.svg (190x100, same style as gen_expansion.py)
"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
OUT = Path(__file__).resolve().parent.parent / "assets" / "art"  # SVG output
sys.path.insert(0, str(HERE))
from gen_employees import INK, SKIN, person, star, text, ticket  # noqa: E402
from gen_scenes import (BLUE, FIBRE, GOLD, GREEN, GREY, ORANGE, PURPLE, RED, bisbox, bubble, cloud, flat,  # noqa: E402
                        hills, house, meeting_table, mini, office, radiotower, rays, slug, sun, svg, trophy)
from gen_expansion import calendar, card_sheet, clipboard, coin, laptop, plug, server, socket, sticky  # noqa: E402

S = {}


def euro_tag(x, y, label, c=GREEN):
    return (f'<path d="M{x} {y} h22 l6 7 -6 7 h-22z" fill="{c}" stroke="{INK}" stroke-width="1.1"/>'
            + text(x + 11, y + 10, label, 7, "#fff", 800, anchor="middle"))


def fibre_reel(x, y, r=14):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#d9a066" stroke="{INK}" stroke-width="1.3"/>'
            f'<circle cx="{x}" cy="{y}" r="{r * .65}" fill="none" stroke="{FIBRE}" stroke-width="{r * .5}" stroke-opacity=".85"/>'
            f'<circle cx="{x}" cy="{y}" r="{r * .25}" fill="#7a4e1c" stroke="{INK}"/>')


def snowflake(x, y, r=6, c="#7fb3e0"):
    return "".join(f'<line x1="{x}" y1="{y}" x2="{x + r * dx}" y2="{y + r * dy}" stroke="{c}" stroke-width="1.6" stroke-linecap="round"/>'
                   for dx, dy in ((1, 0), (-1, 0), (.5, .87), (-.5, .87), (.5, -.87), (-.5, -.87)))


def scissors(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-14 -6 L10 6 M-14 6 L10 -6" stroke="{GREY}" stroke-width="3" stroke-linecap="round"/>'
            f'<circle cx="-18" cy="-8" r="5" fill="none" stroke="{RED}" stroke-width="2.5"/><circle cx="-18" cy="8" r="5" fill="none" stroke="{RED}" stroke-width="2.5"/></g>')


def extinguisher(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-7" y="-26" width="14" height="30" rx="5" fill="{RED}" stroke="{INK}" stroke-width="1.3"/>'
            f'<rect x="-4" y="-31" width="8" height="6" fill="#333" stroke="{INK}"/><path d="M4 -29 Q16 -30 18 -22" stroke="{INK}" stroke-width="2.2" fill="none"/>'
            f'<rect x="-5" y="-16" width="10" height="7" fill="#fff"/></g>')


# ================================================================== awards
S[slug("Most Valuable Team")] = svg("#fbf1dc", rays(95, 52)
    + person(52, 44, BLUE, skin="a", hair="brown", style="short", mood="grin", look=1)
    + person(138, 44, ORANGE, skin="d", hair="black", style="curly", mood="smile", look=-1)
    + person(95, 38, PURPLE, arms=[(66, 60), (124, 60)], skin="c", hair="blond", style="long", mood="grin")
    + trophy(95, 30, .7) + euro_tag(150, 12, "3+3+4") + star(24, 18, 6) + star(170, 84, 5))

S[slug("Fibre Pioneer")] = svg("#e9f3e6", hills(70)
    + radiotower(150, 84, 48)
    + f'<path d="M0 82 C40 78 80 84 120 80 L150 78" stroke="{FIBRE}" stroke-width="3" fill="none" stroke-dasharray="6 3"/>'
    + fibre_reel(44, 70, 13)
    + person(84, 40, GREEN, arms=[(110, 30)], skin="b", hair="red", style="ponytail", mood="grin", look=3)
    + f'<path d="M110 30 V8" stroke="{INK}" stroke-width="1.6"/><path d="M110 8 h18 l-4 6 4 6 h-18z" fill="{ORANGE}" stroke="{INK}"/>'
    + trophy(24, 40, .55))

# ================================================================== events
S[slug("Budget Cut")] = svg("#f3ece4", flat(84, "#d9cbb5")
    + f'<rect x="28" y="22" width="80" height="52" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
    + "".join(f'<rect x="{36 + i * 14}" y="{70 - h}" width="9" height="{h}" fill="{c}"/>' for i, (h, c) in enumerate(((36, GREEN), (28, GREEN), (20, GOLD), (10, RED), (6, RED))))
    + text(68, 32, "−10 %", 9, RED, 800, anchor="middle")
    + scissors(140, 46, 1.4)
    + "".join(card_sheet(120 + i * 12, 64, 14, 18, "#fff", -20 + i * 15, 2) for i in range(3))
    + bubble(124, 8, 56, 16, text(152, 19, "bis Freitag!", 6.5, RED, 800, anchor="middle")))

S[slug("Back from Parental Leave")] = svg("#eef0f3", flat(84, "#d5d9e0")
    + f'<rect x="120" y="40" width="44" height="44" fill="#a8702e" stroke="{INK}" stroke-width="1.4"/><path d="M120 40 l6 -6 h44 l-6 6z" fill="#c08a4a" stroke="{INK}"/>'
    + "".join(sticky(x, y, c, r, 10) for x, y, c, r in ((118, 10, "#f6e27a", -8), (134, 6, "#f4a9b8", 6), (150, 12, "#a8d8f0", -4), (140, 22, "#c3e8a8", 9), (124, 24, "#f6e27a", 3)))
    + person(70, 36, GREEN, arms=[(104, 58)], skin="e", hair="brown", style="long", mood="smile", look=3)
    + f'<path d="M24 84 h22 v-10 h-22z" fill="{BLUE}" stroke="{INK}"/><circle cx="28" cy="86" r="3" fill="#333"/><circle cx="42" cy="86" r="3" fill="#333"/>'
    + bubble(8, 10, 46, 16, text(31, 21, "Was neu?", 6.5, INK, 800, anchor="middle")))

S[slug("Customer Advisory Board")] = svg("#eceef1",
    meeting_table(20, 84, 150, 6)
    + f'<rect x="56" y="8" width="78" height="40" fill="#fff" stroke="{INK}" stroke-width="1.4"/>'
    + text(95, 20, "WÜNSCHE", 7, GREY, 800, anchor="middle")
    + "".join(f'<rect x="64" y="{26 + i * 6}" width="{58 - i * 6}" height="3" fill="{c}"/>' for i, c in enumerate((BLUE, GREEN, ORANGE)))
    + "".join(card_sheet(x, 52, 12, 16, "#fff", r, 1) for x, r in ((22, -12), (160, 10)))
    + star(30, 12, 5) + star(160, 16, 5))

S[slug("Feature Freeze")] = svg("#dcecf7",
    laptop(70, 80, 50, "#cfe6f3", "FROZEN", "#2f6fb5")
    + f'<path d="M64 80 h62" stroke="#fff" stroke-width="3"/>'
    + "".join(f'<path d="M{x} 50 l3 10 -6 0z" fill="#e8f4fb" stroke="#9cc4e4"/>' for x in (74, 86, 98, 110))
    + snowflake(32, 28, 9) + snowflake(158, 24, 7) + snowflake(150, 70, 6) + snowflake(28, 72, 5)
    + f'<rect x="138" y="38" width="36" height="14" rx="2" fill="{RED}" stroke="{INK}"/>' + text(156, 48, "+1 ⚙", 7, "#fff", 800, anchor="middle"))

# ================================================================== target agreements
S[slug("Valuable Team")] = svg("#eef0f3", flat(88, "#d5d9e0")
    + person(62, 44, BLUE, skin="b", hair="dark", style="short", mood="smile", look=1)
    + person(128, 44, GREEN, skin="d", hair="black", style="curly", mood="grin", look=-1)
    + "".join(coin(x, y, 5) for x, y in ((90, 74), (100, 78), (95, 68), (86, 82), (104, 70)))
    + f'<rect x="8" y="12" width="38" height="13" rx="2" fill="#fff" stroke="{INK}"/>' + text(27, 21.5, "Wert 5+", 7, GREEN, 800, anchor="middle"))

S[slug("Fibre Offensive")] = svg("#e9f3e6", hills(72)
    + house(20, 86, 16, 12) + house(48, 88, 14, 11, RED) + house(150, 86, 16, 12, BLUE)
    + f'<path d="M30 86 Q70 64 95 70 T160 84" stroke="{FIBRE}" stroke-width="3" fill="none"/>'
    + f'<path d="M78 92 L84 70 H106 L112 92Z" fill="{ORANGE}" stroke="{INK}" stroke-width="1.2"/><rect x="86" y="60" width="18" height="12" fill="#f2c14e" stroke="{INK}"/>'
    + fibre_reel(124, 52, 12) + fibre_reel(150, 40, 9)
    + text(52, 30, "📡 📡", 12, INK, anchor="middle"))

S[slug("Early Bird")] = svg("#fdf3dc", sun(160, 22, 10) + hills(74)
    + calendar(18, 18, 46, 46, GREEN, circle=10)
    + f'<g transform="translate(104 56)"><ellipse rx="16" ry="12" fill="#f2c14e" stroke="{INK}" stroke-width="1.4"/>'
      f'<circle cx="12" cy="-10" r="8" fill="#f2c14e" stroke="{INK}" stroke-width="1.4"/><circle cx="14" cy="-12" r="1.6" fill="{INK}"/>'
      f'<path d="M19 -9 l8 2 -8 3z" fill="{ORANGE}" stroke="{INK}"/><path d="M-6 -2 q-10 -12 -2 -14 q4 6 8 8z" fill="#e0a93a" stroke="{INK}"/>'
      f'<path d="M-4 12 v8 M4 12 v8" stroke="{ORANGE}" stroke-width="2"/></g>'
    + f'<path d="M130 70 q8 -6 14 0 q6 6 12 0" stroke="#c0562b" stroke-width="3" fill="none"/>'
    + text(40, 82, "Q1–Q2", 8, GREEN, 800, anchor="middle"))

S[slug("Firefighting")] = svg("#fde8e0", flat(86, "#e8cdb8")
    + server(128, 86, 26, 50) + server(156, 86, 22, 42)
    + "".join(f'<path d="M{x} {y} q-6 -10 0 -18 q2 8 6 6 q2 -6 -2 -12 q12 8 6 22z" fill="#f28c38" stroke="{RED}" stroke-width="1"/>' for x, y in ((136, 34), (162, 42)))
    + person(60, 40, RED, arms=[(92, 56)], skin="a", hair="grey", style="short", mood="grin", look=3)
    + f'<path d="M48 34 Q60 22 72 34Z" fill="{RED}" stroke="{INK}" stroke-width="1.2"/>'
    + extinguisher(98, 70, .9)
    + f'<path d="M114 42 q8 -4 14 4" stroke="#dfe9f3" stroke-width="6" fill="none" stroke-linecap="round"/>'
    + ticket(14, 18, -10) + ticket(22, 28, 8) + text(30, 50, "|| ||", 9, INK, 800, anchor="middle"))

# ================================================================== year mottos
S[slug("Staffing Year")] = svg("#e9f3e6", flat(86, "#b7d6a3")
    + office(120, 86, 50, 56, "#7d93c4")
    + f'<rect x="126" y="20" width="38" height="12" fill="#fff" stroke="{INK}"/>' + text(145, 29, "WIR SUCHEN", 5.5, RED, 800, anchor="middle")
    + mini(30, 76, BLUE, "a", "#5a3b26") + mini(52, 76, GREEN, "d", "#2b2b2b") + mini(74, 76, ORANGE, "c", "#d9a13b") + mini(96, 76, PURPLE, "b", "#7a4e1c")
    + f'<rect x="20" y="12" width="44" height="16" rx="2" fill="{RED}" stroke="{INK}"/>' + text(42, 23, "−1 €", 9, "#fff", 800, anchor="middle"))

S[slug("Billing Year")] = svg("#eef0f3", flat(86, "#d5d9e0")
    + clipboard(24, 20, 40, 56, 4, (0, 1, 2, 3))
    + text(44, 16, "8,0 h", 7, INK, 800, anchor="middle")
    + "".join(card_sheet(96 + i * 20, 32 - i * 4, 18, 26, "#fff", -8 + i * 8, 2) for i in range(3))
    + f'<rect x="96" y="70" width="70" height="14" rx="2" fill="{GREEN}" stroke="{INK}"/>' + text(131, 80, "abrechenbar ×3", 7, "#fff", 800, anchor="middle"))

S[slug("Customer Year")] = svg("#dbeefa", hills(70)
    + "".join(card_sheet(14 + i * 34, 30 + (i % 2) * 6, 26, 34, "#fff", -6 + i * 3, 3) for i in range(5))
    + f'<circle cx="166" cy="20" r="12" fill="{GOLD}" stroke="{INK}"/>' + text(166, 24, "+1", 9, "#fff", 800, anchor="middle"))

S[slug("Year of Interfaces")] = svg("#f3ece4",
    bisbox(76, 64, 38, 28)
    + "".join(f'<path d="M95 64 C{95 + dx * .5} 80 {95 + dx} 70 {95 + dx} 88" stroke="{c}" stroke-width="2.2" fill="none"/>' + plug(95 + dx, 90, 90, "#bfc6cc")
              for dx, c in ((-70, BLUE), (-40, GREEN), (40, ORANGE), (70, PURPLE)))
    + socket(30, 24) + socket(160, 24) + star(60, 16, 6) + star(130, 14, 6) + text(95, 18, "🔌 +1★", 9, INK, 800, anchor="middle"))


if __name__ == "__main__":
    for name, content in S.items():
        (OUT / f"{name}.svg").write_text(content, encoding="utf-8")
    print(f"wrote {len(S)} SVGs")
