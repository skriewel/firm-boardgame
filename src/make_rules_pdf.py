"""Player-facing rules PDF from rules_v<VERSION>.md (design history lives in design_notes.md, not in the rules).

python src/make_rules_pdf.py            -> rules_v<VERSION>.pdf     (from rules_v<VERSION>.md)
python src/make_rules_pdf.py --lang de  -> rules_v<VERSION>_de.pdf  (from rules_v<VERSION>_de.md, German sample cards)

md_to_html(), tags(), cover_page() and CSS are reused by make_expansion.py.
Title page image: cover/cover_v<VERSION>_<lang>.png (render with make_covers.py).
"""
import re
import sys
from pathlib import Path

import markdown

import build_cards as B
import make_pnp as P

from paths import COVER, RULES, fix_assets, out_path


def md_to_html(md):
    """Rules Markdown (first line = title, dropped) -> HTML body, with the fixes Python-Markdown needs."""
    title, md = md.split("\n", 1)                                  # title rendered by the cover block
    # Python-Markdown needs 4-space indents for nested lists; the source uses 2/3/5.
    md = re.sub(r"^( +)(?=\S)", lambda m: " " * {2: 4, 3: 4, 5: 8, 6: 8}.get(len(m.group(1)), len(m.group(1))), md, flags=re.M)
    # Action names ("**A. Hire / Einstellen**") become small headings.
    md = re.sub(r"^\*\*([A-G]\. [^*]+)\*\*$", r"##### \1", md, flags=re.M)
    # Python-Markdown also needs a blank line before a list that follows a text line.
    LIST = re.compile(r"^\s*(?:[-*]|\d+\.) ")
    fixed, in_code = [], False
    for ln in md.split("\n"):
        if ln.startswith("```"):
            in_code = not in_code
        prev = fixed[-1] if fixed else ""
        if not in_code and LIST.match(ln) and prev.strip() and not LIST.match(prev) and not prev.startswith("#"):
            fixed.append("")
        fixed.append(ln)
    return markdown.markdown("\n".join(fixed), extensions=["tables", "sane_lists", "fenced_code"])


def tags(body, de):
    """[Free]/[Action] markers -> styled tags."""
    return (body.replace("[Free]", f"<b class=tag>{'FREI' if de else 'FREE'}</b>")
                .replace("[Action]", f"<b class=tag>{'AKTION' if de else 'ACTION'}</b>")
                .replace("[Aktion]", "<b class=tag>AKTION</b>").replace("[Frei]", "<b class=tag>FREI</b>"))


def cover_page(img, title_html):
    """Title page: square cover image (path relative to this folder) + title block, then a page break."""
    if not (COVER.parent / img).exists():
        return title_html
    return f'<div class="coverpage"><img src="{img}" alt="">{title_html}</div>'


def keep_together(body):
    """Keep "heading + one intro line + table" together, so a heading never sits alone at a page end."""
    return re.sub(r"(<h[23][^>]*>[^<]*</h[23]>\s*<p>[^<]*</p>\s*<table>.*?</table>)",
                  r'<div class="keep">\1</div>', body, flags=re.S)


CSS = P.CSS.replace("@page { size: A4; margin: 0; }", "") + """
@page { size: A4; margin: 16mm 17mm 18mm; }
body { font-size: 10.5pt; line-height: 1.5; color: #1d2433; }
/* on screen (HTML rules, browser game links): readable column with margins; print keeps the @page margins */
@media screen {
  html { background: #eef1f6; }
  body { max-width: 180mm; margin: 0 auto; padding: 12mm 14mm 20mm; background: #fff; box-sizing: border-box;
         min-height: 100vh; box-shadow: 0 0 6mm rgba(31, 56, 100, .12); }
  img { max-width: 100%; }
  table { max-width: 100%; }
}
@media screen and (max-width: 600px) {
  body { padding: 6mm 5mm 14mm; }
}
.cover { padding: 0; margin-bottom: 4mm; border-bottom: 1mm solid #1f3864; }
.cover h1 { font-size: 28pt; margin: 0; color: #1f3864; }
.cover .sub { font-size: 12pt; color: #555; margin: 1mm 0 3mm; }
h2 { font-size: 15pt; color: #1f3864; border-bottom: 0.4mm solid #c9d3e3; padding-bottom: 1mm; margin: 6mm 0 2.5mm; }
h2.newpage { page-break-before: always; margin-top: 0; }
h3 { font-size: 11.5pt; color: #2f6fb5; margin: 4mm 0 1.5mm; }
h4 { font-size: 11pt; margin: 4.5mm 0 1.2mm; color: #1f3864; }
h5 { font-size: 10.5pt; margin: 4.5mm 0 1.2mm; color: #fff; background: #2f6fb5; display: table; padding: 0.4mm 2.5mm; border-radius: 1.5mm; }
h2, h3, h4, h5 { break-after: avoid; page-break-after: avoid; }
p { margin: 0 0 2mm; }
ul, ol { margin: 0 0 2mm; padding-left: 6mm; }
li { margin-bottom: 0.8mm; }
.lic { margin-top: 8mm; padding-top: 2mm; border-top: 0.3mm solid #c9d3e3; font-size: 8pt; color: #667; line-height: 1.4; }
.lic a { color: inherit; }
table { border-collapse: collapse; width: 100%; margin: 1mm 0 3mm; page-break-inside: avoid; font-size: 9pt; }
th { background: #1f3864; color: #fff; text-align: left; padding: 1.2mm 2mm; }
td { border-bottom: 0.25mm solid #d5d9e0; padding: 1.2mm 2mm; vertical-align: top; }
tr:nth-child(even) td { background: #f6f8fb; }
hr { display: none; }
/* examples: "> **Beispiel:** ..." in the Markdown -> tinted box with rounded corners, italic */
blockquote { margin: 2.5mm 0 4mm; padding: 2.8mm 4.5mm; background: #e8f1fb; border: none; border-radius: 3mm;
  font-style: italic; color: #1f3350; page-break-inside: avoid; break-inside: avoid; }
blockquote p { margin: 0 0 1.6mm; } blockquote p:last-child { margin-bottom: 0; }
blockquote strong:first-child { color: #2f6fb5; }
blockquote em { font-style: normal; }
em { color: #444; }
.tag { background: #1d1d1d; color: #fff; font-size: 7pt; padding: 0 1mm; border-radius: 0.8mm; }
.demo { display: flex; gap: 5mm; align-items: center; margin: 2mm 0 4mm; page-break-inside: avoid; }
.demo-cards { display: flex; gap: 3mm; flex: none; }
.demo-cards .card { border: none; }
.demo-legend { font-size: 8.5pt; color: #333; }
.area { border: 0.3mm solid #c9d3e3; border-radius: 2mm; padding: 3mm; margin: 2mm 0 3mm; background: #fafbfd; page-break-inside: avoid; }
.area .row { display: flex; gap: 2mm; align-items: center; margin-bottom: 2mm; }
.area .lab { width: 24mm; font-weight: 700; font-size: 8.5pt; color: #1f3864; }
.area .c { border: 0.4mm solid #888; border-radius: 1.5mm; padding: 2mm 3mm; font-size: 8pt; background: #fff; min-width: 22mm; text-align: center; }
.area .role { border-color: #2f6fb5; color: #2f6fb5; font-weight: 700; }
.area .feat { background: #f3f5f8; }
.area .side { transform: rotate(-6deg); background: #eaf4ec; }
.area .cust { background: #eef6f1; border-color: #3a8f6b; }
.area .ghost { border-style: dashed; color: #888; }
.area .note { font-size: 8pt; color: #555; }
.backpage { page-break-before: always; }
.keep { break-inside: avoid; page-break-inside: avoid; }
.coverpage { page-break-after: always; }
.coverpage img { display: block; width: 176mm; height: 176mm; border-radius: 3mm; margin: 0 0 8mm; }
.coverpage .cover { border-bottom: none; }
"""


def license_note(de):
    """Short license line at the end of every rulebook (base game and expansions)."""
    repo = '<a href="https://github.com/skriewel/firm-boardgame">github.com/skriewel/firm-boardgame</a>'
    cc = '<a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a>'
    if de:
        return (f'<p class="lic">© 2026 skriewel · {repo} · Spielinhalte unter {cc}: spielen, ausdrucken, verändern und '
                f'weitergeben mit Namensnennung, nicht kommerziell, unter gleicher Lizenz. Illustrationen und Icons mit KI '
                f'(ChatGPT) erzeugt. FIRMA und BIS sind fiktiv.</p>')
    return (f'<p class="lic">© 2026 skriewel · {repo} · Game content licensed under {cc}: play, print, adapt and share '
            f'with attribution, non-commercially, under the same license. Illustrations and icons generated with AI '
            f'(ChatGPT). FIRMA and BIS are fictional.</p>')


def build(lang):
    de = lang == "de"
    P.LANG = lang
    suf = "_de" if de else ""
    md = (RULES / f"rules_v{B.VERSION}{suf}.md").read_text(encoding="utf-8")
    body = md_to_html(md)

    # Replace the two ASCII diagrams with real card renders / a styled play area.
    sample_main = P.main_cards()[46]       # a card with a 🧬 feature on the bottom
    sample_cust = P.customer_cards()[11]
    if de:
        legend = """<b>Links:</b> Hauptkarte. Oben = Mitarbeiter (Einstellungskosten im Kreis, Rolle, Fähigkeiten, Sonderfähigkeit).
Unterer Streifen = Feature oder Modul (⚙ Entwicklungskosten, ★ Punkte, 🧬 Datenmodelländerung).<br>
<b>Rechts:</b> Kundenkarte. Benötigte Sparten (obere Reihe) und Technik-Symbole, Erlöse, Stichwörter, ★-Wert."""
        area = ("Team", "Rollenkarte", "Mitarbeiter", "… max. 5", "Repository", "Feature", "Modul (ausstehend)",
                "Kunden", "Vertrag", "Dein Repository ist <b>dein Teil des gemeinsamen Produkts BIS</b>. "
                "Ausstehende Karten liegen bis zum nächsten Service Release quer.")
    else:
        legend = """<b>Left:</b> main card. Top = employee (hire cost in the circle, role, skills, ability).
Bottom strip = feature or module (⚙ ship cost, ★ points, 🧬 data-model change).<br>
<b>Right:</b> customer card. Required sectors (top row) and tech icons, payouts, keywords, ★ value."""
        area = ("Team", "Role card", "Employee", "… max 5", "Repository", "Feature", "Module (pending)",
                "Customers", "Contract", "Your repository is <b>your part of the shared BIS product</b>. "
                "Pending cards lie sideways until the next Service Release.")
    card_demo = f"""<div class="demo"><div class="demo-cards">{sample_main}{sample_cust}</div>
<div class="demo-legend">{legend}</div></div>"""
    team, role, emp, mx, repo, feat, mod, cust, con, note = area
    play_area = f"""<div class="area">
<div class="row"><span class="lab">{team}</span><span class="c role">{role}</span><span class="c">{emp}</span><span class="c">{emp}</span><span class="c ghost">{mx}</span></div>
<div class="row"><span class="lab">{repo}</span><span class="c feat">{feat}</span><span class="c feat">{feat}</span><span class="c feat side">{mod}</span></div>
<div class="row"><span class="lab">{cust}</span><span class="c cust">{con} 🔧</span><span class="c cust">{con}</span></div>
<div class="note">{note}</div></div>"""
    pres = re.findall(r"<pre><code>.*?</code></pre>", body, flags=re.S)
    body = body.replace(pres[0], card_demo, 1).replace(pres[1], play_area, 1)
    body = keep_together(tags(body, de))
    # Sections that should start on a new page.
    for h in ("<h2>8. Rollen" if de else "<h2>8. Roles",):
        body = body.replace(h, h.replace("<h2>", '<h2 class="newpage">'), 1)

    if de:
        cover = f"""<div class="cover"><h1>Raus damit!</h1>
<div class="sub">Spielregeln · 2–4 Personen · 20–45 Min.</div></div>"""
        doc_title = "Raus damit! Spielregeln"
    else:
        cover = f"""<div class="cover"><h1>Ship It! / Raus damit!</h1>
<div class="sub">Rules · 2–4 players · 20–45 min</div></div>"""
        doc_title = "Ship It! Rules"
    cover = cover_page(f"cover/cover_v{B.VERSION}_{lang}.png", cover)
    doc = f"<!doctype html><html lang='{lang}'><head><meta charset='utf-8'><title>{doc_title}</title><style>{CSS}</style></head><body>{cover}{body}{license_note(de)}</body></html>"

    out_html = out_path(f"rules_v{B.VERSION}{suf}.html")
    out_pdf = out_path(f"rules_v{B.VERSION}{suf}.pdf")
    out_html.write_text(fix_assets(P.IC.apply(doc), out_html), encoding="utf-8")
    P.print_pdf(out_html, out_pdf)
    print("wrote", out_pdf.name)


if __name__ == "__main__":
    build(sys.argv[sys.argv.index("--lang") + 1] if "--lang" in sys.argv else "en")
