"""Generates the employee illustrations that are not hand-drawn (art/<slug>.svg, 260x100).

python src/gen_employees.py
Shared helpers keep figures consistent; hand-drawn files (junior-developer.svg etc.) are not touched.
"""
from pathlib import Path

HERE = Path(__file__).parent
OUT = Path(__file__).resolve().parent.parent / "assets" / "art"  # SVG output
INK = "#1d1d1d"
SKIN = {"a": "#f1c8a5", "b": "#e0ac85", "c": "#c68a5e", "d": "#8d5a3b", "e": "#f6d7bd"}
HAIR = {"brown": "#5a3b26", "black": "#2b2b2b", "blond": "#d9a94a", "red": "#a8452a", "grey": "#c8c8c8", "dark": "#2b1d14"}


def svg(bg, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 100" preserveAspectRatio="xMidYMid slice">'
            f'<rect width="260" height="100" fill="{bg}"/>{body}</svg>\n')


def torso(x, hy, color, w=22):
    t = hy + 14
    return (f'<path d="M{x - w - 3} 100 L{x - w} {t + 12} Q{x} {t - 2} {x + w} {t + 12} L{x + w + 3} 100Z" '
            f'fill="{color}" stroke="{INK}" stroke-width="2"/>')


def head(x, y, skin="a", hair="brown", style="short", mood="smile", look=0, glasses=False, beard=None):
    s, h = SKIN[skin], HAIR[hair]
    out = []
    if style == "long":
        out.append(f'<path d="M{x - 14} {y} Q{x - 16} {y - 17} {x} {y - 16} Q{x + 16} {y - 17} {x + 14} {y} L{x + 15} {y + 17} L{x - 15} {y + 17}Z" fill="{h}"/>')
    if style == "curly":
        out.append(f'<circle cx="{x}" cy="{y - 4}" r="17" fill="{h}"/>')
    if style == "ponytail":
        out.append(f'<ellipse cx="{x + 15}" cy="{y + 3}" rx="5" ry="9" fill="{h}"/>')
    if style == "bun":
        out.append(f'<circle cx="{x}" cy="{y - 15}" r="5.5" fill="{h}" stroke="{INK}" stroke-width="1.2"/>')
    out.append(f'<circle cx="{x}" cy="{y}" r="12" fill="{s}" stroke="{INK}" stroke-width="2"/>')
    if style in ("short", "long", "bun", "ponytail"):
        out.append(f'<path d="M{x - 12} {y - 1} Q{x - 12} {y - 14} {x} {y - 13} Q{x + 12} {y - 14} {x + 12} {y - 1} Q{x + 4} {y - 9} {x - 12} {y - 1}Z" fill="{h}"/>')
    if style == "spiky":
        out.append(f'<path d="M{x - 12} {y - 2} L{x - 10} {y - 15} L{x - 5} {y - 10} L{x - 1} {y - 17} L{x + 3} {y - 10} L{x + 8} {y - 16} L{x + 10} {y - 8} L{x + 13} {y - 3} Q{x} {y - 10} {x - 12} {y - 2}Z" fill="{h}"/>')
    if style == "bald":
        out.append(f'<path d="M{x - 12} {y + 2} q-1 -7 2 -10 M{x + 12} {y + 2} q1 -7 -2 -10" stroke="{h}" stroke-width="4" fill="none" stroke-linecap="round"/>')
    ex = x + look
    out.append(f'<circle cx="{ex - 4}" cy="{y + 1}" r="1.5" fill="{INK}"/><circle cx="{ex + 4}" cy="{y + 1}" r="1.5" fill="{INK}"/>')
    if glasses:
        out.append(f'<g stroke="{INK}" stroke-width="1.4" fill="#fff" fill-opacity=".35"><circle cx="{ex - 4}" cy="{y + 1}" r="4"/>'
                   f'<circle cx="{ex + 4}" cy="{y + 1}" r="4"/></g>')
    if beard:
        out.append(f'<path d="M{x - 11} {y + 3} Q{x} {y + 22} {x + 11} {y + 3} Q{x + 6} {y + 10} {x} {y + 10} Q{x - 6} {y + 10} {x - 11} {y + 3}Z" fill="{HAIR[beard]}"/>')
    m = {"smile": f'<path d="M{ex - 4} {y + 6} Q{ex} {y + 9} {ex + 4} {y + 6}" stroke="{INK}" stroke-width="1.4" fill="none" stroke-linecap="round"/>',
         "grin": f'<path d="M{ex - 5} {y + 5} Q{ex} {y + 12} {ex + 5} {y + 5}Z" fill="#fff" stroke="{INK}" stroke-width="1.3"/>',
         "flat": f'<line x1="{ex - 3}" y1="{y + 7}" x2="{ex + 3}" y2="{y + 7}" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>',
         "worried": f'<path d="M{ex - 4} {y + 8} Q{ex} {y + 5} {ex + 4} {y + 8}" stroke="{INK}" stroke-width="1.4" fill="none" stroke-linecap="round"/>',
         "open": f'<ellipse cx="{ex}" cy="{y + 7}" rx="2.5" ry="3" fill="{INK}"/>'}[mood]
    out.append(m)
    return "".join(out)


def arm(x1, y1, x2, y2, color, skin="a", bend=(0, -6)):
    mx, my = (x1 + x2) / 2 + bend[0], (y1 + y2) / 2 + bend[1]
    return (f'<path d="M{x1} {y1} Q{mx} {my} {x2} {y2}" stroke="{color}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<circle cx="{x2}" cy="{y2}" r="3.6" fill="{SKIN[skin]}" stroke="{INK}" stroke-width="1.3"/>')


def person(x, hy, color, arms=(), **kw):
    """arms: list of (x2, y2) hand positions; shoulders sit left/right of the torso."""
    parts = [torso(x, hy, color)]
    for i, (hx, hy2) in enumerate(arms):
        sx = x - 16 if hx < x else x + 16
        parts.append(arm(sx, hy + 30, hx, hy2, color, kw.get("skin", "a")))
    return "".join(parts[:1]) + head(x, hy, **kw) + "".join(parts[1:])


def desk(y=76, color="#c9a27a"):
    return f'<rect x="0" y="{y}" width="260" height="{100 - y}" fill="{color}"/><rect x="0" y="{y}" width="260" height="3" fill="#b08a62"/>'


def monitor(x, y, w=60, h=40, lines=True):
    out = [f'<rect x="{x + w / 2 - 6}" y="{y + h - 2}" width="12" height="{78 - y - h}" fill="{INK}"/>',
           f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="#26324a" stroke="{INK}" stroke-width="2"/>',
           f'<rect x="{x + 4}" y="{y + 4}" width="{w - 8}" height="{h - 8}" fill="#1b2230"/>']
    if lines:
        cols = ["#7fc8a9", "#8ab4f8", "#f2c14e", "#e57373"]
        for i in range((h - 12) // 6):
            out.append(f'<rect x="{x + 7 + (i % 3) * 5}" y="{y + 7 + i * 6}" width="{(w - 24) * (0.4 + 0.15 * ((i * 7) % 4))}" height="3" fill="{cols[i % 4]}"/>')
    return "".join(out)


def ticket(x, y, rot=0, w=16, h=9):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#f2c14e" stroke="{INK}" stroke-width="1" '
            f'transform="rotate({rot} {x + w / 2} {y + h / 2})"/>')


def star(x, y, r=5, fill="#f2c14e"):
    return (f'<path d="M{x} {y - r} l{r * .3} {r * .65} {r * .7} {r * .1} -{r * .5} {r * .5} {r * .12} {r * .7} '
            f'-{r * .62} -{r * .33} -{r * .62} {r * .33} {r * .12} -{r * .7} -{r * .5} -{r * .5} {r * .7} -{r * .1}z" fill="{fill}"/>')


def text(x, y, t, size=6, fill=INK, weight=700, mono=False, anchor="start"):
    fam = "Consolas, monospace" if mono else "Segoe UI, Arial"
    return (f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}">{t}</text>')


BLUE, ORANGE, GREEN, GOLD, PURPLE, GREY = "#2f6fb5", "#c0562b", "#2c8a5a", "#b5892f", "#7b4fa8", "#5b6470"
S = {}

# ------------------------------------------------------------ Standard Dev
S["senior-developer"] = svg("#e3edf8", desk() + monitor(112, 18, 64, 44) + monitor(180, 22, 56, 40)
    + f'<rect x="118" y="70" width="56" height="6" rx="1" fill="#555" stroke="{INK}" stroke-width="1.2"/>'
    + f'<path d="M232 66 q-4 -10 6 -10 q8 0 4 10z" fill="#f2c14e" stroke="{INK}" stroke-width="1.2"/><circle cx="240" cy="58" r="4" fill="#f2c14e" stroke="{INK}" stroke-width="1.2"/>'
    + f'<path d="M243 58 l5 1 -5 2z" fill="#e07a2b"/><circle cx="241" cy="57" r=".9" fill="{INK}"/>'
    + person(72, 42, BLUE, arms=[(120, 72)], skin="b", hair="grey", style="short", mood="flat", look=2, glasses=True, beard="grey")
    + f'<path d="M58 54 Q72 64 86 54" stroke="#333" stroke-width="3" fill="none"/><rect x="54" y="50" width="6" height="8" rx="2" fill="#333"/><rect x="84" y="50" width="6" height="8" rx="2" fill="#333"/>'
    + f'<rect x="18" y="62" width="16" height="14" rx="2" fill="#fff" stroke="{INK}" stroke-width="1.5"/><path d="M34 66 q6 0 6 4 q0 4 -6 4" fill="none" stroke="{INK}" stroke-width="1.5"/>'
    + f'<path d="M24 60 q-2 -4 0 -7 M29 60 q-2 -4 0 -7" stroke="#99a6b3" fill="none" stroke-width="1.3"/>')

S["data-model-architect"] = svg("#1f4e86",
    "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="100" stroke="#2d5d96" stroke-width="1"/>' for x in range(0, 261, 13))
    + "".join(f'<line x1="0" y1="{y}" x2="260" y2="{y}" stroke="#2d5d96" stroke-width="1"/>' for y in range(0, 101, 13))
    + f'<g fill="none" stroke="#fff" stroke-width="1.5"><rect x="120" y="12" width="36" height="22"/><rect x="200" y="12" width="40" height="22"/>'
      f'<rect x="160" y="58" width="40" height="22"/><line x1="120" y1="19" x2="156" y2="19"/><line x1="200" y1="19" x2="240" y2="19"/>'
      f'<line x1="160" y1="65" x2="200" y2="65"/><path d="M156 23 H200 M138 34 V69 H160 M220 34 V58"/></g>'
    + f'<g fill="#fff"><circle cx="200" cy="23" r="2"/><circle cx="160" cy="69" r="2"/><circle cx="220" cy="58" r="2"/></g>'
    + text(123, 18, "NETZ", 5, "#fff", mono=True) + text(203, 18, "BETRIEBSMITTEL", 4, "#fff", mono=True) + text(163, 64, "VERSION", 5, "#fff", mono=True)
    + star(244, 74, 7) + text(226, 92, "🧬", 9)
    + person(64, 42, "#e8e1d3", arms=[(104, 50), (30, 66)], skin="a", hair="black", style="bun", mood="smile", look=2, glasses=True)
    + f'<line x1="104" y1="50" x2="136" y2="28" stroke="#f2c14e" stroke-width="3"/>'
    + f'<rect x="14" y="58" width="26" height="8" rx="4" fill="#e8e1d3" stroke="{INK}" stroke-width="1.3" transform="rotate(-20 27 62)"/>')

S["working-student"] = svg("#eaf1e3", desk()
    + f'<rect x="118" y="44" width="66" height="34" rx="3" fill="#bfc6cc" stroke="{INK}" stroke-width="2" transform="skewX(-8)"/>'
    + f'<circle cx="130" cy="54" r="5" fill="#e57373"/><rect x="146" y="50" width="14" height="8" rx="2" fill="#8ab4f8"/><circle cx="160" cy="66" r="5" fill="#f2c14e"/>'
    + f'<rect x="126" y="62" width="10" height="10" fill="#7fc8a9" transform="rotate(15 131 67)"/>{star(150, 70, 4, "#c9a0e8")}'
    + f'<rect x="200" y="46" width="12" height="30" rx="2" fill="#2c8a5a" stroke="{INK}" stroke-width="1.5"/><rect x="200" y="54" width="12" height="8" fill="#f2c14e"/>'
    + f'<rect x="216" y="50" width="12" height="26" rx="2" fill="#c0392b" stroke="{INK}" stroke-width="1.5"/><rect x="216" y="58" width="12" height="6" fill="#fff"/>'
    + f'<rect x="232" y="10" width="22" height="24" fill="#fff" stroke="{INK}" stroke-width="1.5"/><rect x="232" y="10" width="22" height="6" fill="#c0392b"/>'
    + text(243, 29, "-3", 10, anchor="middle")
    + f'<path d="M48 54 Q46 40 60 40 L72 40 Q84 40 82 56 L80 78 L50 78Z" fill="#7fc8a9" stroke="{INK}" stroke-width="2"/>'
    + person(70, 42, "#f2c14e", arms=[(124, 64)], skin="d", hair="black", style="curly", mood="grin", look=2)
    + f'<path d="M52 34 L70 26 L88 34 L70 42Z" fill="{INK}"/><line x1="86" y1="34" x2="88" y2="46" stroke="#f2c14e" stroke-width="1.5"/>')

S["app-developer"] = svg("#eef0fa",
    f'<rect x="150" y="6" width="50" height="90" rx="8" fill="#26324a" stroke="{INK}" stroke-width="2"/>'
    + f'<rect x="155" y="14" width="40" height="72" rx="2" fill="#dbeefa"/>'
    + f'<path d="M155 40 Q170 30 195 48 M155 62 Q175 52 195 70 M170 14 V86" stroke="#fff" stroke-width="3" fill="none"/>'
    + f'<path d="M175 36 q-7 0 -7 7 q0 6 7 13 q7 -7 7 -13 q0 -7 -7 -7z" fill="#c0392b" stroke="{INK}" stroke-width="1.2"/><circle cx="175" cy="43" r="2.5" fill="#fff"/>'
    + f'<rect x="158" y="74" width="34" height="9" rx="4" fill="{BLUE}"/>' + text(175, 80.5, "OK", 5.5, "#fff", anchor="middle")
    + f'<rect x="212" y="40" width="38" height="52" rx="5" fill="#26324a" stroke="{INK}" stroke-width="2"/><rect x="216" y="45" width="30" height="42" fill="#7fc8a9"/>'
    + f'<rect x="219" y="50" width="24" height="5" fill="#fff"/><rect x="219" y="59" width="24" height="5" fill="#fff"/><rect x="219" y="68" width="16" height="5" fill="#fff"/>'
    + person(84, 40, BLUE, arms=[(150, 50), (148, 72)], skin="d", hair="black", style="ponytail", mood="smile", look=3)
    + "".join(f'<path d="M{x} {y} l1.5 3 3 1 -3 1 -1.5 3 -1.5 -3 -3 -1 3 -1z" fill="#f2c14e"/>' for x, y in ((138, 12), (206, 24), (126, 30))))

# ------------------------------------------------------------ Project Dev
S["project-developer"] = svg("#fbe9df",
    f'<path d="M0 82 H260 V100 H0Z" fill="#c9a27a"/>'
    + f'<g transform="translate(150 50)"><circle r="28" cx="30" cy="16" fill="#a8702e" stroke="{INK}" stroke-width="2"/><circle r="10" cx="30" cy="16" fill="#7a4e1c" stroke="{INK}" stroke-width="1.5"/></g>'
    + f'<rect x="150" y="34" width="60" height="5" fill="#bfc6cc" stroke="{INK}" stroke-width="1.5"/><path d="M156 34 L166 14 L206 14 L198 34Z" fill="#26324a" stroke="{INK}" stroke-width="1.5"/>'
    + f'<rect x="170" y="18" width="26" height="3" fill="#7fc8a9"/><rect x="172" y="24" width="18" height="3" fill="#f2c14e"/>'
    + f'<path d="M226 82 L234 52 L242 82Z" fill="#e07a2b" stroke="{INK}" stroke-width="1.5"/><rect x="230" y="62" width="8" height="5" fill="#fff"/><rect x="222" y="80" width="24" height="4" fill="#e07a2b" stroke="{INK}" stroke-width="1.2"/>'
    + person(90, 40, ORANGE, arms=[(152, 36)], skin="a", hair="red", style="short", mood="smile", look=3, beard="red")
    + f'<path d="M76 34 Q76 22 90 22 Q104 22 104 34Z" fill="#f2c14e" stroke="{INK}" stroke-width="1.8"/><rect x="72" y="32" width="36" height="4" rx="2" fill="#f2c14e" stroke="{INK}" stroke-width="1.5"/>'
    + f'<g transform="translate(18 40)"><path d="M0 40 V8 L16 0 L32 8 V40Z" fill="#fff" stroke="{INK}" stroke-width="1.5"/>{text(16, 26, "🔧", 12, anchor="middle")}</g>')

S["interface-specialist"] = svg("#f3ece4",
    f'<path d="M0 30 C40 10 60 70 100 50 S170 90 200 40 S240 20 260 60" stroke="#5b6470" stroke-width="3" fill="none"/>'
    + f'<path d="M0 70 C50 90 80 20 130 30 S200 90 260 30" stroke="{ORANGE}" stroke-width="3" fill="none"/>'
    + f'<path d="M0 50 C30 40 70 95 120 80 S220 10 260 85" stroke="{BLUE}" stroke-width="3" fill="none"/>'
    + person(80, 40, ORANGE, arms=[(130, 58), (36, 60)], skin="c", hair="black", style="long", mood="open", look=3, glasses=True)
    + f'<g stroke="{INK}" stroke-width="1.5"><rect x="130" y="50" width="16" height="16" rx="2" fill="#bfc6cc"/><rect x="146" y="53" width="12" height="10" fill="#f2c14e"/>'
      f'<rect x="158" y="51" width="14" height="14" rx="2" fill="#7fc8a9"/><rect x="172" y="54" width="10" height="8" fill="#e57373"/>'
      f'<rect x="182" y="52" width="14" height="12" rx="2" fill="#8ab4f8"/><path d="M196 55 h8 M196 61 h8"/>'
      f'<rect x="20" y="52" width="16" height="16" rx="2" fill="#bfc6cc"/><path d="M20 56 h-8 M20 64 h-8"/></g>'
    + f'<g stroke="{INK}" stroke-width="1.5" fill="#fff"><rect x="210" y="46" width="26" height="24" rx="4"/><circle cx="218" cy="56" r="2.5" fill="{INK}"/><rect x="226" y="54" width="5" height="8" fill="{INK}"/></g>'
    + text(223, 82, "?!", 10, "#c0392b", anchor="middle"))

S["gis-apprentice"] = svg("#e9f3e6",
    f'<rect x="108" y="10" width="140" height="80" fill="#f8f4e6" stroke="{INK}" stroke-width="2"/>'
    + f'<path d="M108 60 Q150 40 180 58 T248 40" stroke="#8ab4f8" stroke-width="6" fill="none"/>'
    + f'<path d="M130 10 V90 M108 30 H248 M196 10 L170 90" stroke="#d9c9a0" stroke-width="3"/>'
    + f'<path d="M120 80 L150 70 L176 74 L210 50 L236 56" stroke="{ORANGE}" stroke-width="2" fill="none" stroke-dasharray="4 2"/>'
    + "".join(f'<circle cx="{x}" cy="{y}" r="2.5" fill="{ORANGE}" stroke="{INK}"/>' for x, y in ((120, 80), (150, 70), (176, 74), (210, 50), (236, 56)))
    + f'<path d="M230 18 l4 10 l-4 -3 l-4 3z" fill="#c0392b"/>' + text(230, 38, "N", 7, anchor="middle")
    + person(64, 44, ORANGE, arms=[(118, 74), (104, 46)], skin="e", hair="blond", style="ponytail", mood="smile", look=3)
    + f'<g stroke="{INK}" stroke-width="1.3" fill="none"><circle cx="104" cy="40" r="7" fill="#fff" fill-opacity=".4"/><line x1="99" y1="45" x2="93" y2="52"/></g>'
    + f'<rect x="14" y="74" width="30" height="8" rx="2" fill="#7fc8a9" stroke="{INK}" stroke-width="1.2" transform="rotate(-8 29 78)"/>' + text(29, 80, "AZUBI", 5, anchor="middle"))

S["after-hours-hotfixer"] = svg("#1b2230",
    f'<circle cx="34" cy="22" r="11" fill="#f2e6b8"/><circle cx="40" cy="19" r="10" fill="#1b2230"/>'
    + "".join(f'<circle cx="{x}" cy="{y}" r="1" fill="#fff"/>' for x, y in ((70, 10), (120, 20), (200, 8), (240, 30), (14, 50)))
    + f'<circle cx="222" cy="40" r="17" fill="#fff" stroke="{INK}" stroke-width="2"/><line x1="222" y1="40" x2="222" y2="28" stroke="{INK}" stroke-width="2"/><line x1="222" y1="40" x2="231" y2="38" stroke="{INK}" stroke-width="2"/>'
    + text(222, 72, "23:47", 9, "#e57373", mono=True, anchor="middle")
    + f'<rect x="0" y="80" width="260" height="20" fill="#3a2d4a"/>'
    + f'<path d="M140 80 L150 58 L196 58 L190 80Z" fill="#26324a" stroke="{INK}" stroke-width="1.5"/><rect x="134" y="78" width="62" height="4" fill="#bfc6cc" stroke="{INK}"/>'
    + f'<path d="M150 80 L160 62 L186 62" stroke="#7fc8a9" stroke-width="0" fill="none"/><rect x="156" y="64" width="24" height="3" fill="#7fc8a9"/><rect x="158" y="70" width="16" height="3" fill="#e57373"/>'
    + f'<rect x="20" y="74" width="40" height="8" fill="#e0b070" stroke="{INK}" stroke-width="1.5"/><path d="M24 74 L32 66 L48 66 L56 74" fill="#e0b070" stroke="{INK}" stroke-width="1.5"/>'
    + person(100, 46, "#7fa8d8", arms=[(150, 76)], skin="a", hair="brown", style="spiky", mood="flat", look=3)
    + "".join(f'<circle cx="{x}" cy="{y}" r="2" fill="#fff" opacity=".7"/>' for x, y in ((90, 72), (110, 84), (96, 92)))
    )

# ------------------------------------------------------------ Consultant
def sliders(x, y, n=4, w=60, gap=11):
    out = []
    for i in range(n):
        yy = y + i * gap
        pos = x + w * ((i * 37 % 100) / 100)
        out.append(f'<line x1="{x}" y1="{yy}" x2="{x + w}" y2="{yy}" stroke="#9aa3ad" stroke-width="2.5" stroke-linecap="round"/>'
                   f'<circle cx="{pos}" cy="{yy}" r="3.6" fill="{GREEN}" stroke="{INK}" stroke-width="1.2"/>')
    return "".join(out)


def toggle(x, y, on=True):
    return (f'<rect x="{x}" y="{y}" width="16" height="8" rx="4" fill="{GREEN if on else "#bfc6cc"}" stroke="{INK}" stroke-width="1"/>'
            f'<circle cx="{x + (12 if on else 4)}" cy="{y + 4}" r="3" fill="#fff" stroke="{INK}" stroke-width="1"/>')


S["consultant"] = svg("#e6f2ec",
    f'<line x1="156" y1="80" x2="148" y2="100" stroke="#5a3b26" stroke-width="3"/><line x1="226" y1="80" x2="234" y2="100" stroke="#5a3b26" stroke-width="3"/>'
    + f'<rect x="140" y="8" width="100" height="74" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    + sliders(152, 22, 4, 56) + toggle(214, 18) + toggle(214, 29, False) + toggle(214, 40) + toggle(214, 51)
    + text(190, 74, "⚙", 10, GREEN, anchor="middle")
    + person(84, 40, GREEN, arms=[(142, 40)], skin="a", hair="brown", style="short", mood="grin", look=3)
    + f'<path d="M74 54 L84 66 L94 54" fill="#fff" stroke="{INK}" stroke-width="1.2"/>'
    + f'<rect x="20" y="64" width="34" height="26" rx="3" fill="#5a3b26" stroke="{INK}" stroke-width="1.5"/><path d="M30 64 v-5 h14 v5" fill="none" stroke="{INK}" stroke-width="1.5"/>')

S["senior-consultant"] = svg("#e6f2ec",
    f'<rect x="120" y="6" width="132" height="86" rx="4" fill="#fff" stroke="{INK}" stroke-width="2"/><rect x="120" y="6" width="132" height="10" rx="4" fill="{GREEN}"/>'
    + "".join(toggle(130 + (i % 4) * 30, 24 + (i // 4) * 14, (i * 5) % 3 != 0) for i in range(12))
    + sliders(132, 70, 2, 108, 12)
    + person(66, 40, "#26324a", arms=[(122, 30)], skin="b", hair="grey", style="bun", mood="smile", look=3, glasses=True)
    + f'<path d="M58 54 L66 62 L74 54" fill="{GREEN}" stroke="{INK}" stroke-width="1.2"/>'
    + f'<path d="M100 14 Q106 4 116 10" stroke="{INK}" stroke-width="1.2" fill="none"/>' + star(110, 6, 4))

S["field-service-consultant"] = svg("#dfe8ef",
    f'<path d="M150 18 q0 -12 14 -12 q6 -6 16 0 q14 -2 14 10 q8 2 6 10 h-50 q-6 -2 0 -8z" fill="#bfc6cc" stroke="{INK}" stroke-width="1.3"/>'
    + "".join(f'<line x1="{x}" y1="{30 + (x % 7)}" x2="{x - 4}" y2="{40 + (x % 7)}" stroke="#5b8bd0" stroke-width="1.5"/>' for x in range(156, 200, 8))
    + f'<path d="M0 82 H260 V100 H0Z" fill="#8a9099"/>'
    + f'<g transform="translate(206 44)"><rect x="4" y="8" width="18" height="30" rx="3" fill="#c0392b" stroke="{INK}" stroke-width="1.5"/>'
      f'<rect x="0" y="16" width="26" height="6" rx="2" fill="#c0392b" stroke="{INK}" stroke-width="1.5"/><path d="M4 8 Q13 -2 22 8Z" fill="#c0392b" stroke="{INK}" stroke-width="1.5"/></g>'
    + f'<ellipse cx="150" cy="88" rx="22" ry="5" fill="#555" stroke="{INK}" stroke-width="1.5"/>'
    + person(96, 40, "#f2c14e", arms=[(130, 58)], skin="c", hair="dark", style="short", mood="smile", look=3)
    + f'<path d="M74 70 h44 M76 84 h40" stroke="#c0c0c0" stroke-width="3"/>'
    + f'<rect x="124" y="46" width="22" height="28" rx="3" fill="#26324a" stroke="{INK}" stroke-width="1.5" transform="rotate(12 135 60)"/>'
    + f'<rect x="128" y="50" width="14" height="20" fill="#7fc8a9" transform="rotate(12 135 60)"/>'
    + f'<path d="M80 30 Q96 18 112 30Z" fill="#f2c14e" stroke="{INK}" stroke-width="1.5"/>')

S["industry-expert"] = svg("#eef3ea",
    f'<rect x="130" y="64" width="130" height="10" fill="#f2c14e" stroke="{INK}" stroke-width="1.5"/>' + text(134, 72, "GAS", 6)
    + f'<rect x="130" y="80" width="130" height="10" fill="#5b8bd0" stroke="{INK}" stroke-width="1.5"/>' + text(134, 88, "H₂O", 6, "#fff")
    + f'<rect x="130" y="48" width="130" height="10" fill="#e07a2b" stroke="{INK}" stroke-width="1.5"/>' + text(134, 56, "♨", 7, "#fff")
    + f'<g stroke="#5b6470" stroke-width="2" fill="none"><path d="M190 44 L198 6 L206 44 M192 30 H204 M186 14 H210"/><path d="M186 14 Q220 24 260 12" stroke-width="1"/></g>'
    + f'<path d="M232 44 V20 M224 26 l8 -6 8 6" stroke="{INK}" stroke-width="2" fill="none"/><circle cx="232" cy="18" r="3" fill="#7fc8a9" stroke="{INK}"/>'
    + person(70, 40, GREEN, arms=[(128, 52), (40, 74)], skin="b", hair="dark", style="long", mood="smile", look=3)
    + f'<path d="M26 76 Q26 62 40 62 Q54 62 54 76Z" fill="#fff" stroke="{INK}" stroke-width="1.8"/><rect x="22" y="74" width="36" height="4" rx="2" fill="#fff" stroke="{INK}" stroke-width="1.3"/>'
    + "".join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{c}" stroke="{INK}"/>' for x, y, c in ((60, 70, "#f2c14e"), (66, 74, "#5b8bd0"), (72, 70, "#e07a2b"), (78, 74, "#c9a0e8"))))

# ------------------------------------------------------------ Sales
S["key-account-manager"] = svg("#fbf1dc",
    f'<rect x="0" y="74" width="260" height="26" fill="#8a5a3a"/><rect x="0" y="74" width="260" height="3" fill="#6b4428"/>'
    + f'<rect x="104" y="64" width="44" height="12" fill="#fff" stroke="{INK}" stroke-width="1.2" transform="rotate(-4 126 70)"/>'
    + f'<path d="M110 70 q6 -3 10 0 t10 0" stroke="#2f6fb5" stroke-width="1.2" fill="none"/>' + star(140, 68, 4)
    + person(64, 38, "#26324a", arms=[(126, 46)], skin="a", hair="red", style="long", mood="grin", look=3)
    + f'<path d="M58 52 L64 58 L70 52" fill="#fff" stroke="{INK}" stroke-width="1"/><path d="M62 55 h4 l1 12 -3 4 -3 -4z" fill="{GOLD}" stroke="{INK}" stroke-width=".8"/>'
    + person(192, 38, "#5b6470", arms=[(132, 46)], skin="c", hair="grey", style="short", mood="smile", look=-3, glasses=True)
    + f'<g fill="#f2c14e">{star(129, 32, 6)}{star(118, 26, 3)}{star(142, 24, 3)}</g>'
    + f'<g transform="translate(222 50)"><path d="M0 0 h12 l-2 14 h-8z" fill="#fff" fill-opacity=".6" stroke="{INK}" stroke-width="1.2"/><line x1="6" y1="14" x2="6" y2="24" stroke="{INK}" stroke-width="1.2"/><line x1="1" y1="24" x2="11" y2="24" stroke="{INK}" stroke-width="1.2"/></g>')

S["trade-fair-booth-hero"] = svg("#f4efe6",
    f'<rect x="0" y="84" width="260" height="16" fill="#9aa3ad"/>'
    + f'<rect x="150" y="6" width="104" height="22" fill="{BLUE}" stroke="{INK}" stroke-width="2"/>' + text(202, 22, "BIS", 13, "#fff", 800, anchor="middle")
    + f'<rect x="150" y="56" width="104" height="30" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    + "".join(f'<rect x="{158 + i * 8}" y="50" width="3" height="10" fill="{c}" transform="rotate({-10 + i * 5} {159 + i * 8} 55)"/>' for i, c in enumerate(["#c0392b", BLUE, GREEN, "#f2c14e", "#c0392b"]))
    + "".join(f'<circle cx="{204 + i * 9}" cy="52" r="4" fill="{c}" stroke="{INK}"/>' for i, c in enumerate(["#f2c14e", "#e57373", "#7fc8a9", "#8ab4f8", "#c9a0e8"]))
    + f'<rect x="120" y="14" width="22" height="70" fill="#fff" stroke="{INK}" stroke-width="1.5"/><rect x="120" y="14" width="22" height="12" fill="{GOLD}"/>{star(131, 46, 6)}<rect x="116" y="84" width="30" height="3" fill="{INK}"/>'
    + person(70, 40, GOLD, arms=[(112, 46), (30, 60)], skin="e", hair="blond", style="spiky", mood="grin", look=3)
    + f'<path d="M20 56 L40 56 L38 80 L22 80Z" fill="#fff" stroke="{INK}" stroke-width="1.5"/><path d="M24 56 q6 -8 12 0" fill="none" stroke="{INK}" stroke-width="1.3"/>'
    + text(30, 72, "★", 8, GOLD, anchor="middle") + f'<path d="M112 46 L114 32" stroke="{INK}" stroke-width="1.3"/>{star(114, 28, 5, "#e57373")}')

S["pre-sales-demo-magician"] = svg("#2a1830",
    f'<path d="M0 0 H40 Q30 50 40 100 H0Z M260 0 H220 Q230 50 220 100 H260Z" fill="#a33b3b"/>'
    + f'<path d="M0 0 H260 V10 Q130 20 0 10Z" fill="#8a2e2e"/>'
    + f'<path d="M140 82 L150 56 L210 56 L204 82Z" fill="#26324a" stroke="{INK}" stroke-width="1.5"/><rect x="132" y="80" width="80" height="5" fill="#bfc6cc" stroke="{INK}"/>'
    + f'<rect x="160" y="62" width="36" height="14" fill="#fff"/><path d="M164 72 l8 -6 6 4 10 -8" stroke="{GREEN}" stroke-width="2" fill="none"/>'
    + f'<ellipse cx="180" cy="40" rx="10" ry="12" fill="#fff" stroke="{INK}" stroke-width="1.5"/><ellipse cx="175" cy="24" rx="3" ry="9" fill="#fff" stroke="{INK}" stroke-width="1.5"/><ellipse cx="185" cy="24" rx="3" ry="9" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
    + f'<circle cx="177" cy="38" r="1.3" fill="{INK}"/><circle cx="183" cy="38" r="1.3" fill="{INK}"/><circle cx="180" cy="43" r="1.5" fill="#e57373"/>'
    + person(96, 42, INK, arms=[(150, 38), (60, 60)], skin="a", hair="brown", style="short", mood="grin", look=3)
    + f'<rect x="82" y="16" width="28" height="18" fill="{INK}"/><rect x="76" y="32" width="40" height="4" rx="2" fill="{INK}"/><rect x="82" y="28" width="28" height="4" fill="#c0392b"/>'
    + f'<line x1="150" y1="38" x2="166" y2="26" stroke="{INK}" stroke-width="3"/><line x1="163" y1="28" x2="166" y2="26" stroke="#fff" stroke-width="3"/>'
    + "".join(star(x, y, 4) for x, y in ((158, 18), (200, 20), (146, 50), (210, 46))))

# ------------------------------------------------------------ Support
S["support-agent"] = svg("#ece4f6", desk() + monitor(140, 24, 64, 46, lines=False)
    + "".join(f'<rect x="148" y="{31 + i * 9}" width="48" height="6" fill="{c}"/>' for i, c in enumerate(["#f2c14e", "#f2c14e", "#7fc8a9", "#f2c14e"]))
    + f'<rect x="214" y="8" width="38" height="22" rx="2" fill="{INK}"/>' + text(233, 24, "042", 12, "#e57373", mono=True, anchor="middle")
    + person(90, 42, PURPLE, arms=[(140, 74)], skin="b", hair="brown", style="long", mood="smile", look=3)
    + f'<path d="M76 42 Q76 26 90 26 Q104 26 104 42" stroke="{INK}" stroke-width="2.5" fill="none"/><rect x="73" y="38" width="6" height="9" rx="2" fill="#333"/>'
    + f'<path d="M76 47 Q78 54 86 53" stroke="{INK}" stroke-width="1.6" fill="none"/>'
    + f'<g transform="translate(22 52)"><rect width="26" height="26" rx="3" fill="#fff" stroke="{INK}" stroke-width="1.5"/><path d="M5 13 l6 6 11 -12" stroke="{GREEN}" stroke-width="3" fill="none"/></g>')

S["2nd-level-support"] = svg("#ece4f6",
    f'<path d="M120 10 H230 Q238 10 238 18 V90 H128 Q120 90 120 82Z" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    + "".join(f'<rect x="128" y="{18 + i * 7}" width="{50 + (i * 23) % 50}" height="3" fill="{"#e57373" if i == 6 else "#bfc6cc"}"/>' for i in range(10))
    + f'<circle cx="178" cy="62" r="17" fill="#fff" fill-opacity=".5" stroke="{INK}" stroke-width="3"/><line x1="166" y1="74" x2="148" y2="94" stroke="#5a3b26" stroke-width="6" stroke-linecap="round"/>'
    + f'<g transform="translate(178 62)"><ellipse rx="7" ry="5" fill="#2c8a5a" stroke="{INK}" stroke-width="1.2"/><circle cx="7" cy="0" r="3" fill="#2c8a5a" stroke="{INK}"/>'
      f'<path d="M-4 -4 l-3 -4 M0 -5 l0 -5 M4 -4 l3 -4 M-4 4 l-3 4 M0 5 l0 5 M4 4 l3 4" stroke="{INK}" stroke-width="1.2"/></g>'
    + person(70, 42, PURPLE, arms=[(152, 90)], skin="a", hair="red", style="curly", mood="flat", look=3, glasses=True)
    + f'<rect x="16" y="70" width="30" height="22" fill="#fff8e1" stroke="{INK}" stroke-width="1.3"/>' + text(31, 84, "2nd", 7, PURPLE, anchor="middle"))

S["the-person-who-still-has-the-confluence-password"] = svg("#ece4f6",
    "".join(f'<g transform="translate({x} {y}) rotate({r})"><rect width="22" height="28" fill="#fff" stroke="{INK}" stroke-width="1.2"/>'
            f'<rect x="4" y="5" width="14" height="2" fill="#bfc6cc"/><rect x="4" y="10" width="10" height="2" fill="#bfc6cc"/><rect x="4" y="15" width="12" height="2" fill="#bfc6cc"/></g>'
            for x, y, r in ((10, 10, -15), (36, 56, 10), (218, 6, 12), (232, 58, -8), (196, 40, 20)))
    + f'<rect x="132" y="22" width="56" height="62" rx="4" fill="#5b6470" stroke="{INK}" stroke-width="2"/><rect x="138" y="28" width="44" height="50" rx="2" fill="#727d8a" stroke="{INK}" stroke-width="1.2"/>'
    + f'<circle cx="160" cy="53" r="11" fill="#bfc6cc" stroke="{INK}" stroke-width="1.5"/><path d="M160 44 V62 M151 53 H169" stroke="{INK}" stroke-width="2"/>'
    + person(96, 38, PURPLE, arms=[(132, 56), (66, 66)], skin="d", hair="black", style="short", mood="smile", look=2)
    + f'<path d="M80 26 Q96 12 112 26" stroke="none" fill="none"/>'
    + f'<g transform="translate(140 6) rotate(-6)"><rect width="40" height="16" fill="#ffe680" stroke="{INK}" stroke-width="1"/>' + text(20, 11, "pw: ******", 5.5, INK, 700, True, "middle") + '</g>'
    + f'<g transform="translate(54 58) rotate(-30)"><circle r="5" fill="none" stroke="#d9a94a" stroke-width="2.5"/><path d="M5 0 h14 M15 0 v4 M19 0 v4" stroke="#d9a94a" stroke-width="2.5"/></g>')

# ------------------------------------------------------------ Project Manager
S["project-manager"] = svg("#eceef1",
    "".join(f'<g transform="translate({x} {y})">{inner}</g>' for x, y, inner in (
        (120, 14, f'<circle r="10" fill="#fff" stroke="{INK}" stroke-width="1.5"/><path d="M0 0 V-6 M0 0 L4 2" stroke="{INK}" stroke-width="1.5"/>'),
        (150, 30, ticket(-8, -5)),
        (64, 6, f'<circle r="8" fill="#f2c14e" stroke="{INK}" stroke-width="1.5"/>' + text(0, 3, "€", 9, INK, 800, anchor="middle")),
        (36, 30, f'<rect x="-8" y="-6" width="16" height="12" rx="2" fill="#e57373" stroke="{INK}" stroke-width="1.2"/>' + text(0, 2.5, "!", 8, "#fff", anchor="middle")),
        (98, 2, f'<circle r="6" fill="#8ab4f8" stroke="{INK}" stroke-width="1.2"/>')))
    + f'<path d="M40 38 Q50 6 92 6 Q130 8 148 36" stroke="#9aa3ad" stroke-width="1" fill="none" stroke-dasharray="2 3"/>'
    + person(94, 50, GREY, arms=[(58, 40), (130, 40)], skin="a", hair="brown", style="short", mood="worried", look=0)
    + f'<g transform="translate(176 30)"><rect width="52" height="64" rx="3" fill="#a8702e" stroke="{INK}" stroke-width="1.5"/><rect x="5" y="8" width="42" height="52" fill="#fff"/>'
      f'<rect x="18" y="2" width="16" height="8" rx="2" fill="#bfc6cc" stroke="{INK}"/>'
      + "".join(f'<rect x="10" y="{16 + i * 9}" width="5" height="5" fill="none" stroke="{INK}"/><rect x="18" y="{17 + i * 9}" width="{20 - i * 3}" height="3" fill="#bfc6cc"/>' for i in range(5))
      + f'<path d="M10 19 l2 2 4 -5" stroke="{GREEN}" stroke-width="1.5" fill="none"/></g>')

S["scrum-master"] = svg("#eceef1",
    f'<rect x="112" y="6" width="140" height="86" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    + f'<path d="M159 6 V92 M205 6 V92 M112 18 H252" stroke="{INK}" stroke-width="1.2"/>'
    + text(135, 15, "TODO", 6, anchor="middle") + text(182, 15, "DOING", 6, anchor="middle") + text(228, 15, "DONE", 6, anchor="middle")
    + "".join(f'<rect x="{x}" y="{y}" width="16" height="14" fill="{c}" transform="rotate({r} {x + 8} {y + 7})"/>'
              for x, y, c, r in ((118, 24, "#ffe680", -3), (138, 26, "#ffb3c7", 4), (120, 44, "#8ab4f8", 2), (140, 46, "#ffe680", -4),
                                 (122, 64, "#7fc8a9", 3), (140, 68, "#ffe680", -2), (166, 26, "#ffb3c7", 2), (184, 30, "#ffe680", -3),
                                 (174, 48, "#8ab4f8", 5), (220, 30, "#7fc8a9", -2)))
    + person(64, 42, GREY, arms=[(110, 34), (28, 64)], skin="c", hair="black", style="long", mood="smile", look=3)
    + f'<g transform="translate(16 58)"><path d="M0 0 H22 L12 14 L22 28 H0 L10 14Z" fill="#f2e6b8" stroke="{INK}" stroke-width="1.5"/>'
      f'<path d="M5 3 H17 L11 11Z M6 25 H16 L11 20Z" fill="#d9a94a"/><rect x="-2" y="-3" width="26" height="3" fill="#5a3b26"/><rect x="-2" y="28" width="26" height="3" fill="#5a3b26"/></g>'
    + text(84, 92, "15 min", 6, GREY))

if __name__ == "__main__":
    for slug, content in S.items():
        (OUT / f"{slug}.svg").write_text(content, encoding="utf-8")
    print(f"wrote {len(S)} SVGs")
