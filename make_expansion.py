"""Print-and-play sheets (German) and rules (German + English) for the expansion "Change Request", in the style of the base game.

python make_expansion.py  -> pnp_change-request_E<EXP>_de.html/.pdf    (cards from expansion.py + score pad)
                           -> rules_change-request_E<EXP>_<lang>.html/.pdf for lang de and en
                              (from expansion_change-request_E<EXP>_<lang>.md, without the balance notes,
                              with cover/cover_E<EXP>_<lang>.png as title page)
Keep the English rules (expansion_change-request_E<EXP>_en.md) in step with the German ones.
"""
import html
import re
from pathlib import Path

import expansion as X
import i18n_de as D
import make_pnp as P
import make_rules_pdf as R

EXP = "0.5"
NAME = "change-request"   # file-name part
HERE = Path(__file__).parent
E = html.escape
P.LANG = "de"

TYPE_COLOR = P.TYPE_COLOR | {"Engineering firm": "#6b7f2a", "IT service provider": "#3d4f8a"}
TYPE_DE = D.CUSTOMER_TYPE | X.EXP_CUSTOMER_TYPES
OBJ_COLOR, MOTTO_COLOR, EVENT_COLOR, AWARD_COLOR = "#1f7a8c", "#6a3d9a", "#a33b3b", "#b08a1e"


def tag(text):
    t = E(text)
    return t.replace("[Action]", f"<b class=tag>{P.L('ACTION', 'AKTION')}</b>").replace("[Free]", f"<b class=tag>{P.L('FREE', 'FREI')}</b>")


# ---------------------------------------------------------------- cards
def role_cards():
    out = []
    for i, (en, de, typ, key, ab_en, ab_de, fl_en, fl_de) in enumerate(X.EXP_ROLES, 1):
        counts = P.L(f"Counts as <b>{E(typ)}</b> with the skills 🗺📊🔌📱.", f"Zählt als <b>{E(D.ROLE_LABEL[typ])}</b> mit den Fähigkeiten 🗺📊🔌📱.")
        out.append(P.simple(P.L("ROLE · ", "ROLLE · ") + P.role_label(typ).upper(), P.ROLE_COLOR[typ], en, de,
                            f"<p>{counts}</p><p>{tag(P.L(ab_en, ab_de))}</p>", P.L(f"“{fl_en}”", f"„{fl_de}“"), f"XR{i}"))
    return out


def customer_cards():
    out = []
    for i, (en, de, typ, sect, tech, fee, payout, maint, stars, kw) in enumerate(X.EXP_CUSTOMERS, 1):
        kws = [k.strip() for k in kw.split(";") if k.strip()]
        isde = P.LANG == "de"
        kw_html = "".join(f"<div>{E(X.EXP_KEYWORDS[k][1 if isde else 0] if k in X.EXP_KEYWORDS else (D.KEYWORD_TEXT if isde else P.KEYWORD_TEXT)[k])}</div>" for k in kws)
        sect_html = P.chips(sect) or f'<span class="nosect">{P.L("no sector needed", "keine Sparte nötig")}</span>'
        out.append(f"""
<div class="card cust" style="--c:{TYPE_COLOR[typ]}">
  <div class="chead">{P.L("CUSTOMER", "KUNDE")} · {E((TYPE_DE[typ] if isde else typ).upper())}</div>
  {P.names(en, de, 10.5)}
  {f'<div class="pic cpic">{P.art(en)}</div>' if P.art(en) else ''}
  <div class="req"><div class="sect">{sect_html}</div><div class="tech">{P.chips(tech)}</div></div>
  <div class="cfoot">
    <table class="stats">
      <tr><td>{P.L("License fee", "Lizenzgebühr")}</td><td>{fee} {P.L('card' if fee == 1 else 'cards', 'Karte' if fee == 1 else 'Karten')}</td></tr>
      <tr><td>{P.L("Project payout", "Projekterlös")}</td><td>{payout} / 🔧</td></tr>
      <tr><td>{P.L("Maintenance", "Wartung")}</td><td>{maint} / {P.L("quarter", "Quartal")}</td></tr>
    </table>
    <div class="frow"><div class="bigstar">★{stars}</div><div class="kw">{kw_html}</div></div>
  </div>
  <div class="id">XC{i:02d}</div>
</div>""")
    return out


def event_award_cards():
    out = [P.simple("EREIGNIS", EVENT_COLOR, en, de, f"<p>{E(eff_de)}</p>", "", f"XE{i:02d}")
           for i, (en, de, eff_en, eff_de) in enumerate(X.EXP_EVENTS, 1)]
    small = "Sieg 3★ · Gleichstand je 1★ · ein Wert von 0 gewinnt nie (außer Ticketheld)."
    out += [P.simple("AUSZEICHNUNG · MITARBEITER DES JAHRES", AWARD_COLOR, en, de,
                     f"<p>{E(c_de)}</p><p class=small>{small}</p>", "", f"XA{i}")
            for i, (en, de, c_en, c_de) in enumerate(X.EXP_AWARDS, 1)]
    return out


def objective_motto_cards():
    out = [P.simple("ZIELVEREINBARUNG · GEHEIM", OBJ_COLOR, en, de,
                    f"<p>{E(c_de)}</p><div class=objstars>+{st}★</div><p class=small>Erst bei Spielende aufdecken.</p>",
                    X.OBJECTIVE_FLAVOR[1], f"XZ{i:02d}")
           for i, (en, de, c_en, c_de, st, key) in enumerate(X.OBJECTIVES, 1)]
    out += [P.simple("JAHRESMOTTO", MOTTO_COLOR, en, de,
                     f"<p>{E(r_de)}</p><p class=small>Gilt für die ganze Partie.</p>", "", f"XJ{i}")
            for i, (en, de, r_en, r_de, key) in enumerate(X.MOTTOS, 1)]
    return out


def score_page():
    rows = ["Person / Rolle", "Verträge (aktive ★)", "Presales noch quer (je −3)", "Repository (★; doppelte Module und Features 1★)",
            "★-Marker", "Auszeichnung 1", "Auszeichnung 2", "Auszeichnung 3", "Auszeichnung 4 (nur Neue Geschäftsführung)",
            "Hand: 1★ je 3 Karten (Verwaltung: je 2)", "Rollenbonus (Beratung)", "Zielvereinbarung", "🎫 (je −1; Zertifizierungsjahr je −2)",
            "SUMME"]
    table = "".join(f"<tr><th>{E(r)}</th>" + "<td></td>" * 5 + "</tr>" for r in rows)
    return f"""<section class="page score"><h1>Raus damit! — Jahresabschluss (mit Change Request)</h1>
<table class=pad>{table}</table><table class=pad>{table}</table>
<p class=small>Gleichstand: wenigste 🎫, dann meiste Handkarten. Variante Insolvenz: zusammen 12+ (zu zweit) / 20+ (zu dritt) / 25+ (zu viert) / 30+ (zu fünft) 🎫.</p></section>"""


EXTRA_CSS = """
.nosect { font-size: 7.5pt; color: #777; letter-spacing: 0; font-style: italic; }
.objstars { font-size: 20pt; font-weight: 800; color: #b08a1e; text-align: center; margin: 2mm 0; }
.score .pad th, .score .pad td { height: 7.4mm; }
.score .pad th { width: 66mm; }
.cover h3 { margin-top: 8mm; font-size: 11pt; }
"""


def build_pnp():
    rc, cc, ea, om = role_cards(), customer_cards(), event_award_cards(), objective_motto_cards()
    n = len(rc) + len(cc) + len(ea) + len(om)
    cover = f"""<section class="page cover"><h1>Raus damit! — Change Request</h1><h2>Die Erweiterung · Neue Kolleg:innen, neue Kunden · Print &amp; Play E{EXP} (Testprototyp)</h2>
<ul>
<li>{n} Karten: {len(rc)} Rollen, {len(cc)} Kunden, {len(X.EXP_EVENTS)} Ereignisse, {len(X.EXP_AWARDS)} Auszeichnungen</li>
<li>Optionale Module: {len(X.OBJECTIVES)} Zielvereinbarungen, {len(X.MOTTOS)} Jahresmottos</li>
<li>Wertungsblock mit den zusätzlichen Zeilen und einer Spalte für 5 Personen am Ende</li>
<li>10 zusätzliche Ticket-Marker für Partien zu fünft (unten auf dieser Seite)</li>
</ul>
<p>Auf A4 in <b>100 % / tatsächlicher Größe</b> drucken. Die Karten sind 63 × 88 mm, wie im Grundspiel. Die Karten-IDs beginnen mit
<b>X</b>, damit ihr die Erweiterung wieder aussortieren könnt.</p>
<p>Benötigt das Grundspiel (Regeln v0.11). Regeln der Erweiterung: <code>rules_{NAME}_E{EXP}_de.pdf</code>. Mit Change Request spielen bis zu <b>5 Personen</b>.</p>
<h3>Zusätzliche Ticket-Marker (für 5 Personen)</h3><div class="tokgrid">{'<div class="tok tk">🎫</div>' * 10}</div></section>"""
    body = [cover] + P.sheets(rc + ea + cc + om) + [score_page()]
    doc = (f"<!doctype html><html lang='de'><head><meta charset='utf-8'><title>Raus damit! Change Request PnP E{EXP}</title>"
           f"<style>{P.CSS}{EXTRA_CSS}</style></head><body>{''.join(body)}</body></html>")
    out_html, out_pdf = HERE / f"pnp_{NAME}_E{EXP}_de.html", HERE / f"pnp_{NAME}_E{EXP}_de.pdf"
    out_html.write_text(doc, encoding="utf-8")
    P.print_pdf(out_html, out_pdf)
    print(f"wrote {out_pdf.name} ({len(body)} pages)")


# ---------------------------------------------------------------- rules
RULES_TEXT = {
    "de": dict(base_line="\n*Für das Grundspiel ab Regeln v0.11. Mit Erweiterung 2–5 Personen.*\n",
               roles="2. Neue Rollen", customers="3. Neue Kunden", newpage="<h2>6. Optionales Modul",
               demo=("Ingenieurbüro Eiche & Partner", "Kommunaler IT-Dienstleister", "Stadtwerke Posemuckel"),
               title="Raus damit! — Change Request",
               sub="Die Erweiterung · Neue Kolleg:innen, neue Kunden · Regeln E{exp} · Testprototyp · für Grundspiel v0.11",
               doc="Raus damit! Change Request Regeln E{exp}"),
    "en": dict(base_line="\n*For the base game from rules v0.11. With the expansion 2–5 players.*\n",
               roles="2. New roles", customers="3. New customers", newpage="<h2>6. Optional module",
               demo=("Engineering Firm Oak & Partners", "Municipal IT Service Provider", "Municipal Utility Posemuckel"),
               title="Ship It! — Change Request",
               sub="The expansion · New colleagues, new customers · Rules E{exp} · playtest prototype · for base game v0.11",
               doc="Ship It! Change Request rules E{exp}"),
}


def build_rules(lang):
    T = RULES_TEXT[lang]
    P.LANG = lang
    md = (HERE / f"expansion_{NAME}_E{EXP}_{lang}.md").read_text(encoding="utf-8")
    md = md.split("\n## 9. Balance")[0].rstrip().rstrip("-").rstrip()          # design notes are not for players
    md = re.sub(r"\n\*(?:Für das Grundspiel ab Regeln|For the base game from rules) v0\.\d+\..*?\*\n", T["base_line"], md)
    body = R.md_to_html(md)

    def after_table(body, heading, html_block):
        i = body.index(heading)
        j = body.index("</table>", i) + len("</table>")
        return body[:j] + html_block + body[j:]

    roles = "".join(role_cards())
    ccards = customer_cards()
    col = 0 if lang == "en" else 1
    pick = [ccards[[c[col] for c in X.EXP_CUSTOMERS].index(n)] for n in T["demo"]]
    body = after_table(body, T["roles"], f'<div class="demo row3 row4"><div class="demo-cards">{roles}</div></div>')
    body = after_table(body, T["customers"], f'<div class="demo row3"><div class="demo-cards">{"".join(pick)}</div></div>')
    body = R.keep_together(R.tags(body, lang == "de"))
    body = body.replace(T["newpage"], T["newpage"].replace("<h2>", '<h2 class="newpage">'), 1)

    css = R.CSS + EXTRA_CSS + """
.row3 .demo-cards { zoom: 0.86; gap: 2.5mm; }
.row3 { justify-content: center; margin: 2mm 0 5mm; }
.row4 .demo-cards { zoom: 0.66; }
"""
    cover = R.cover_page(f"cover/cover_E{EXP}_{lang}.png", f"""<div class="cover"><h1>{T["title"]}</h1>
<div class="sub">{T["sub"].format(exp=EXP)}</div></div>""")
    doc = (f"<!doctype html><html lang='{lang}'><head><meta charset='utf-8'><title>{T['doc'].format(exp=EXP)}</title>"
           f"<style>{css}</style></head><body>{cover}{body}</body></html>")
    out_html, out_pdf = HERE / f"rules_{NAME}_E{EXP}_{lang}.html", HERE / f"rules_{NAME}_E{EXP}_{lang}.pdf"
    out_html.write_text(doc, encoding="utf-8")
    P.print_pdf(out_html, out_pdf)
    P.LANG = "de"
    print("wrote", out_pdf.name)


if __name__ == "__main__":
    build_pnp()
    build_rules("de")
    build_rules("en")
