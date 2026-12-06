"""Print-and-play sheets and rules for the mini expansion (booster pack) "Hotfix", German + English, in the style of
the base game and "Change Request".

python src/make_booster.py  -> pnp_hotfix_H<VERSION>_<lang>.html/.pdf    for lang de and en (14 cards + tally sheet;
                            the English edition has German subtitles, like the base game's English PnP)
                         -> rules_hotfix_H<VERSION>_<lang>.html/.pdf  for lang de and en
                            (from booster_hotfix_H<VERSION>_<lang>.md, without the balance notes)
Card data: booster.py. Keep both languages in step.
"""
import html
from pathlib import Path

import booster as BO
import make_expansion as XE   # colors, CSS and card helpers of the expansion
import make_pnp as P
import make_rules_pdf as R

from paths import RULES, fix_assets, out_path
E = html.escape
V = BO.VERSION
NAME = BO.NAME


def cards():
    L = P.L
    small = L("Winner 3★ · ties 1★ each · a value of 0 never wins (except Ticket Hero).",
              "Sieg 3★ · Gleichstand je 1★ · ein Wert von 0 gewinnt nie (außer Ticketheld).")
    out = [P.simple(L("AWARD · EMPLOYEE OF THE YEAR", "AUSZEICHNUNG · MITARBEITER DES JAHRES"), XE.AWARD_COLOR, en, de,
                    f"<p>{E(L(c_en, c_de))}</p><p class=small>{small}</p>", "", f"HA{i}")
           for i, (en, de, c_en, c_de) in enumerate(BO.AWARDS, 1)]
    out += [P.simple(L("EVENT", "EREIGNIS"), XE.EVENT_COLOR, en, de, f"<p>{E(L(e_en, e_de))}</p>", "", f"HE{i}")
            for i, (en, de, e_en, e_de) in enumerate(BO.EVENTS, 1)]
    out += [P.simple(L("TARGET AGREEMENT · SECRET", "ZIELVEREINBARUNG · GEHEIM"), XE.OBJ_COLOR, en, de,
                     f"<p>{E(L(c_en, c_de))}</p><div class=objstars>+{st}★</div>"
                     f"<p class=small>{L('Reveal only at game end.', 'Erst bei Spielende aufdecken.') if key != 'early2' else L('Reveal at the end of Q2 if met.', 'Erfüllt? Am Ende von Q2 aufdecken.')}</p>",
                     L(f"“{BO.OBJECTIVE_FLAVOR[0]}”", BO.OBJECTIVE_FLAVOR[1]), f"HZ{i}")
            for i, (en, de, c_en, c_de, st, key) in enumerate(BO.OBJECTIVES, 1)]
    out += [P.simple(L("YEAR MOTTO", "JAHRESMOTTO"), XE.MOTTO_COLOR, en, de,
                     f"<p>{E(L(r_en, r_de))}</p><p class=small>{L('Applies for the whole game.', 'Gilt für die ganze Partie.')}</p>", "", f"HJ{i}")
            for i, (en, de, r_en, r_de, key) in enumerate(BO.MOTTOS, 1)]
    return out


def tally_page():
    L = P.L
    rows = "".join(f"<tr><th>{L('Player', 'Person')} {i}</th><td></td></tr>" for i in range(1, 6))
    return f"""<section class="page score"><h1>{E(L(BO.TITLE[0], BO.TITLE[1]))} — {L('Tally sheet: closed tickets', 'Strichliste: geschlossene Tickets')}</h1>
<p class=small style="text-align:center">{L('One tally mark for every 🎫 you close (for the target agreement “Firefighting”). Everyone keeps count, so nobody gives their goal away.',
'Ein Strich für jedes 🎫, das du schließt (für die Zielvereinbarung „Feuerwehreinsatz“). Alle zählen mit, damit niemand sein Ziel verrät.')}</p>
<table class="pad tally">{rows}</table><table class="pad tally">{rows}</table></section>"""


EXTRA_CSS = XE.EXTRA_CSS + """
.tally th { width: 40mm; } .tally td { height: 14mm; }
"""


def build_pnp(lang):
    P.LANG = lang
    cs = cards()
    if lang == "de":
        cover = f"""<section class="page cover"><h1>Raus damit! — Hotfix</h1><h2>Die Mini-Erweiterung · 14 Karten für zwischendurch · Print &amp; Play H{V} (Testprototyp)</h2>
<ul><li>{len(BO.AWARDS)} Auszeichnungen, {len(BO.EVENTS)} Ereignisse, {len(BO.OBJECTIVES)} Zielvereinbarungen, {len(BO.MOTTOS)} Jahresmottos</li>
<li>Strichliste für geschlossene Tickets (für „Feuerwehreinsatz“)</li></ul>
<p>Auf A4 in <b>100 % / tatsächlicher Größe</b> drucken. Die Karten sind 63 × 88 mm, wie im Grundspiel. Die Karten-IDs beginnen mit
<b>H</b>, damit ihr das Paket wieder aussortieren könnt.</p>
<p>Benötigt das Grundspiel (Regeln v0.11), „Change Request“ ist optional. Regeln: <code>rules_{NAME}_H{V}_de.pdf</code>.</p></section>"""
        title = f"Raus damit! Hotfix PnP H{V}"
    else:
        cover = f"""<section class="page cover"><h1>Ship It! / Raus damit! — Hotfix</h1><h2>The mini expansion · 14 cards for in between · Print &amp; Play H{V} (playtest prototype)</h2>
<ul><li>{len(BO.AWARDS)} awards, {len(BO.EVENTS)} events, {len(BO.OBJECTIVES)} target agreements, {len(BO.MOTTOS)} year mottos</li>
<li>Tally sheet for closed tickets (for "Firefighting")</li></ul>
<p>Print on A4 at <b>100% / actual size</b>. Cards are 63 × 88 mm, as in the base game. Card IDs start with
<b>H</b>, so you can sort the pack out again.</p>
<p>Requires the base game (rules v0.11); "Change Request" is optional. Rules: <code>rules_{NAME}_H{V}_en.pdf</code>.</p></section>"""
        title = f"Ship It! Hotfix PnP H{V}"
    body = [cover] + P.sheets(cs) + [tally_page()]
    doc = (f"<!doctype html><html lang='{lang}'><head><meta charset='utf-8'><title>{title}</title>"
           f"<style>{P.CSS}{EXTRA_CSS}</style></head><body>{''.join(body)}</body></html>")
    out_html, out_pdf = out_path(f"pnp_{NAME}_H{V}_{lang}.html"), out_path(f"pnp_{NAME}_H{V}_{lang}.pdf")
    out_html.write_text(fix_assets(doc, out_html), encoding="utf-8")
    P.print_pdf(out_html, out_pdf)
    P.LANG = "de"
    print(f"wrote {out_pdf.name} ({len(body)} pages)")


RULES_TEXT = {
    "de": dict(awards="2. Neue Auszeichnungen", events="3. Neue Ereignisse", objectives="4. Neue Zielvereinbarungen",
               title="Raus damit! — Hotfix", sub=f"Die Mini-Erweiterung · 14 Karten · Regeln H{V} · Testprototyp · für Grundspiel v0.11",
               doc=f"Raus damit! Hotfix Regeln H{V}"),
    "en": dict(awards="2. New awards", events="3. New events", objectives="4. New target agreements",
               title="Ship It! — Hotfix", sub=f"The mini expansion · 14 cards · Rules H{V} · playtest prototype · for base game v0.11",
               doc=f"Ship It! Hotfix rules H{V}"),
}


def build_rules(lang):
    T = RULES_TEXT[lang]
    P.LANG = lang
    md = (RULES / f"booster_{NAME}_H{V}_{lang}.md").read_text(encoding="utf-8")
    md = md.split("\n## 8. Balance")[0].rstrip().rstrip("-").rstrip()   # design notes are not for players
    md = "\n".join(ln for ln in md.split("\n") if not ln.startswith("*For the base game") and not ln.startswith("*Für das Grundspiel"))
    body = R.md_to_html(md)
    cs = cards()
    na, ne, no = len(BO.AWARDS), len(BO.EVENTS), len(BO.OBJECTIVES)

    def after_table(body, heading, block):
        i = body.index(heading)
        j = body.index("</table>", i) + len("</table>")
        return body[:j] + block + body[j:]

    body = after_table(body, T["awards"], f'<div class="demo row3"><div class="demo-cards">{"".join(cs[:na])}</div></div>')
    body = after_table(body, T["events"], f'<div class="demo row3 row4"><div class="demo-cards">{"".join(cs[na:na + ne])}</div></div>')
    body = after_table(body, T["objectives"], f'<div class="demo row3 row4"><div class="demo-cards">{"".join(cs[na + ne:na + ne + no])}</div></div>')
    body = R.keep_together(R.tags(body, lang == "de"))
    css = R.CSS + EXTRA_CSS + """
.row3 .demo-cards { zoom: 0.86; gap: 2.5mm; }
.row3 { justify-content: center; margin: 2mm 0 5mm; }
.row4 .demo-cards { zoom: 0.66; }
"""
    cover = R.cover_page(f"cover/cover_H{V}_{lang}.png", f"""<div class="cover"><h1>{T["title"]}</h1>
<div class="sub">{T["sub"]}</div></div>""")
    doc = (f"<!doctype html><html lang='{lang}'><head><meta charset='utf-8'><title>{T['doc']}</title>"
           f"<style>{css}</style></head><body>{cover}{body}{R.license_note(lang == "de")}</body></html>")
    out_html, out_pdf = out_path(f"rules_{NAME}_H{V}_{lang}.html"), out_path(f"rules_{NAME}_H{V}_{lang}.pdf")
    out_html.write_text(fix_assets(doc, out_html), encoding="utf-8")
    P.print_pdf(out_html, out_pdf)
    P.LANG = "de"
    print("wrote", out_pdf.name)


if __name__ == "__main__":
    for lang in ("de", "en"):
        build_pnp(lang)
        build_rules(lang)
