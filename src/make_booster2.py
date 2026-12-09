"""Print-and-play sheet and rules for the second expansion "Test Case" / "Testfall" (formerly "Hotfix 2"), German + English, in the style of "Hotfix".

python src/make_booster2.py -> pnp_test-case_T<VERSION>_<lang>.html/.pdf    for lang de and en (role cards, award, main cards)
                            -> rules_test-case_T<VERSION>_<lang>.html/.pdf  for lang de and en
                               (from booster_test-case_T<VERSION>_<lang>.md, without the balance notes)
Card data: booster2.py. Keep both languages in step.
"""
import html

import booster2 as B2
import i18n_de as D
import make_booster as MB    # CSS of the first Hotfix (and through it, of "Change Request")
import make_expansion as XE  # tag()
import make_pnp as P
import make_rules_pdf as R

from paths import RULES, fix_assets, out_path
E = html.escape
V = B2.VERSION
NAME = B2.NAME


def cards():
    out = []
    for i, (en, de, typ, key, ab_en, ab_de, fl_en, fl_de) in enumerate(B2.ROLES + B2.REPLACEMENT_ROLES, 1):
        counts = P.L(f"Counts as <b>{E(typ)}</b> with the skills 🗺📊🔌📱.", f"Zählt als <b>{E(D.ROLE_LABEL[typ])}</b> mit den Fähigkeiten 🗺📊🔌📱.")
        out.append(P.simple(P.L("ROLE · ", "ROLLE · ") + P.role_label(typ).upper(), P.ROLE_COLOR[typ], en, de,
                            f"<p>{counts}</p><p>{P.std_hint(typ, XE.tag(P.L(ab_en, ab_de)))}</p>", P.L(f"“{fl_en}”", f"„{fl_de}“"), f"TR{i}"))
    small = P.L("Winner 3★ · ties 1★ each · a value of 0 never wins (except Ticket Hero).",
                "Sieg 3★ · Gleichstand je 1★ · ein Wert von 0 gewinnt nie (außer Ticketheld).")
    out += [P.simple(P.L("AWARD · EMPLOYEE OF THE YEAR", "AUSZEICHNUNG · MITARBEITER DES JAHRES"), XE.AWARD_COLOR, en, de,
                     f"<p>{E(P.L(c_en, c_de))}</p><p class=small>{small}</p>", "", f"TA{i}")
            for i, (en, de, c_en, c_de) in enumerate(B2.AWARDS, 1)]
    return out


def main_cards():
    """T0.3: the 24 main-deck cards, rendered like the base game's (make_pnp.main_card)."""
    return [P.main_card(c["name"], c["nameDe"], c["role"], c["cost"], c["skills"],
                        P.std_hint(c["role"], XE.tag(P.L(c["ability"], c["abilityDe"]))),
                        c["btype"], c["bname"], c["bnameDe"], c["bicons"], c["ship"], c["stars"], c["dm"],
                        P.L(c["flavor"], c["flavorDe"]), c["id"]) for c in B2.main_cards()]


def build_pnp(lang):
    P.LANG = lang
    cs = cards()
    if lang == "de":
        cover = f"""<section class="page cover"><h1>Raus damit! — Testfall</h1><h2>Die zweite Erweiterung · neue Rollen, Mitarbeiter und Features · Print &amp; Play T{V} (Testprototyp)</h2>
<ul><li>{len(B2.ROLES)} Rollenkarten: Geschäftsführung, Training</li>
<li>{len(B2.REPLACEMENT_ROLES)} Ersatzkarte: Projektentwicklung (ersetzt die Rollenkarte des Grundspiels)</li><li>{len(B2.AWARDS)} Auszeichnung: Jahresendspurt</li>
<li>{len(B2.main_cards())} Hauptkarten: neue Mitarbeiter (oben) mit neuen Features und Modulen (unten)</li></ul>
<p>Auf A4 in <b>100 % / tatsächlicher Größe</b> drucken. Die Karten sind 63 × 88 mm, wie im Grundspiel. Die Karten-IDs beginnen mit
<b>T</b>, damit ihr das Paket wieder aussortieren könnt.</p>
<p>Benötigt das Grundspiel (Regeln v0.12), „Change Request“ und „Hotfix“ sind optional. Regeln: <code>rules_{NAME}_T{V}_de.pdf</code>.</p></section>"""
        title = f"Raus damit! Testfall PnP T{V}"
    else:
        cover = f"""<section class="page cover"><h1>Ship It! — Test Case</h1><h2>The second expansion · new roles, employees and features · Print &amp; Play T{V} (playtest prototype)</h2>
<ul><li>{len(B2.ROLES)} role cards: Management, Training</li>
<li>{len(B2.REPLACEMENT_ROLES)} replacement card: Project Development (replaces the base game's role card)</li><li>{len(B2.AWARDS)} award: Year-End Closer</li>
<li>{len(B2.main_cards())} main cards: new employees (top) with new features and modules (bottom)</li></ul>
<p>Print on A4 at <b>100% / actual size</b>. Cards are 63 × 88 mm, as in the base game. Card IDs start with
<b>T</b>, so you can sort the pack out again.</p>
<p>Requires the base game (rules v0.12); "Change Request" and "Hotfix" are optional. Rules: <code>rules_{NAME}_T{V}_en.pdf</code>.</p></section>"""
        title = f"Ship It! Test Case PnP T{V}"
    body = [cover] + P.sheets(cs + main_cards())
    doc = (f"<!doctype html><html lang='{lang}'><head><meta charset='utf-8'><title>{title}</title>"
           f"<style>{P.CSS}{MB.EXTRA_CSS}</style></head><body>{''.join(body)}</body></html>")
    out_html, out_pdf = out_path(f"pnp_{NAME}_T{V}_{lang}.html"), out_path(f"pnp_{NAME}_T{V}_{lang}.pdf")
    out_html.write_text(fix_assets(P.IC.apply(doc), out_html), encoding="utf-8")
    P.print_pdf(out_html, out_pdf)
    P.LANG = "de"
    print(f"wrote {out_pdf.name} ({len(body)} pages)")


RULES_TEXT = {
    "de": dict(roles="2. Neue Rollen", awards="3. Neue Auszeichnung", title="Raus damit! — Testfall",
               sub=f"Die zweite Erweiterung · neue Rollen, Mitarbeiter und Features · Regeln T{V} · Testprototyp · für Grundspiel v0.12",
               doc=f"Raus damit! Testfall Regeln T{V}"),
    "en": dict(roles="2. New roles", awards="3. New award", title="Ship It! — Test Case",
               sub=f"The second expansion · new roles, employees and features · Rules T{V} · playtest prototype · for base game v0.12",
               doc=f"Ship It! Test Case rules T{V}"),
}


def build_rules(lang):
    T = RULES_TEXT[lang]
    P.LANG = lang
    md = (RULES / f"booster_{NAME}_T{V}_{lang}.md").read_text(encoding="utf-8")
    md = md.split("\n## 8. Balance")[0].rstrip().rstrip("-").rstrip()   # design notes are not for players
    md = "\n".join(ln for ln in md.split("\n") if not ln.startswith("*For the base game") and not ln.startswith("*Für das Grundspiel"))
    body = R.md_to_html(md)
    cs, nr = cards(), len(B2.ROLES) + len(B2.REPLACEMENT_ROLES)
    for heading, block in ((T["roles"], cs[:nr]), (T["awards"], cs[nr:])):
        i = body.index(heading)
        j = body.index("</table>", i) + len("</table>")
        body = body[:j] + f'<div class="demo row3"><div class="demo-cards">{"".join(block)}</div></div>' + body[j:]
    body = R.keep_together(R.tags(body, lang == "de"))
    css = R.CSS + MB.EXTRA_CSS + """
.row3 .demo-cards { zoom: 0.86; gap: 2.5mm; }
.row3 { justify-content: center; margin: 2mm 0 5mm; }
"""
    cover = R.cover_page(f"cover/cover_T{V}_{lang}.png", f"""<div class="cover"><h1>{T["title"]}</h1>
<div class="sub">{T["sub"]}</div></div>""")
    doc = (f"<!doctype html><html lang='{lang}'><head><meta charset='utf-8'><title>{T['doc']}</title>"
           f"<style>{css}</style></head><body>{cover}{body}{R.license_note(lang == "de")}</body></html>")
    out_html, out_pdf = out_path(f"rules_{NAME}_T{V}_{lang}.html"), out_path(f"rules_{NAME}_T{V}_{lang}.pdf")
    out_html.write_text(fix_assets(P.IC.apply(doc), out_html), encoding="utf-8")
    P.print_pdf(out_html, out_pdf)
    P.LANG = "de"
    print("wrote", out_pdf.name)


if __name__ == "__main__":
    for lang in ("de", "en"):
        build_pnp(lang)
        build_rules(lang)
