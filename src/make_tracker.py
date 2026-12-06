"""DRAFT print-and-play aids for tracking the shared product BIS (no rule changes).

python src/make_tracker.py            -> pnp_bis-tracker_entwurf_en.html/.pdf
python src/make_tracker.py --lang de  -> pnp_bis-tracker_entwurf_de.html/.pdf

Draft A (pages 1-2): A4 BIS board in the middle of the table. Sector fields, tech tracks with a "duplicate zone",
place for quarter + event card, release checklist; markers: 1★ duplicate plates, release marker, development-order
numbers, action and free chips per role, reminder chips.
Draft B (page 3): minimal version as a playing card. 1 circle per sector, 2 per tech, BIS core pre-filled;
players put a token in their role colour on a free circle when a card is released. No free circle = duplicate.
"""
import sys

import make_pnp as P

E = P.E
SECT = [("⚡", "Electricity", "Strom"), ("🔥", "Gas", "Gas"), ("💧", "Water", "Wasser"),
        ("♨", "District heating", "Fernwärme"), ("📡", "Telecom", "Telko")]
TECH = [("🗺", "GIS / map", "GIS / Karte"), ("📊", "Business app", "Fachanwendung"),
        ("🔌", "Interfaces", "Schnittstellen"), ("📱", "Field / mobile", "Außendienst")]
CORE = "⚡💧🗺📊"

# token colours: base roles = their card colour; expansion roles count as a base type, so they get their own shade
ROLES = [("SE", "Standard Dev", "Standardentwicklung", P.ROLE_COLOR["Standard Dev"]),
         ("PE", "Project Dev", "Projektentwicklung", P.ROLE_COLOR["Project Dev"]),
         ("BE", "Consulting", "Beratung", P.ROLE_COLOR["Consultant"]),
         ("VT", "Sales", "Vertrieb", P.ROLE_COLOR["Sales"]),
         ("SU", "Support", "Support", P.ROLE_COLOR["Support"]),
         ("PL", "Project Mgmt", "Projektleitung", P.ROLE_COLOR["Project Manager"]),
         ("QS", "QA / Testing", "QS / Test", "#d0559a"),
         ("TP", "Tech. Project Lead", "Techn. Projektleitung", "#7a2e12"),
         ("VW", "Administration", "Verwaltung", "#1d1d1d"),
         ("PM", "Product Mgmt", "Produktmanagement", "#1aa0b8")]
TECH_SLOTS = 6   # track length on the board; contracts never ask for more than 2 of one tech


def L(en, de):
    return de if P.LANG == "de" else en


def name(en, de):
    return de if P.LANG == "de" else en


# ---------------------------------------------------------------- draft A: board
def board_page():
    core = L("Core", "Kern")
    sect = "".join(
        f'<div class="sf"><div class="sic">{P.chips(ic)}</div><div class="sn">{E(name(en, de))}</div>'
        f'<div class="slot{" core" if ic in CORE else ""}">{core if ic in CORE else ""}</div></div>'
        for ic, en, de in SECT)
    rows = []
    for ic, en, de in TECH:
        cells = []
        for k in range(1, TECH_SLOTS + 1):
            cls = "slot core" if (k == 1 and ic in CORE) else "slot dup" if k > 2 else "slot"
            cells.append(f'<div class="{cls}">{core if "core" in cls else k}</div>')
        rows.append(f'<div class="tr"><div class="tic">{P.chips(ic)}</div><div class="tn">{E(name(en, de))}</div>'
                    f'<div class="cells">{"".join(cells[:2])}<div class="dupzone">{"".join(cells[2:])}</div></div></div>')
    steps = L(
        ["Turn the pending cards upright <b>in the order of their number chips</b> (1, 2, 3 …); take the chips back.",
         "Per card: one cube on the next free field of each of its symbols.",
         "<b>Module:</b> sector field already taken → duplicate. <b>Feature</b> (2★+): every symbol lands in the grey zone → duplicate. Put a <b>1★ plate</b> on the card.",
         "<b>Release marker</b> onto the last card released.",
         "🧬 in the release? → data-model upgrade, migration costs double."],
        ["Ausstehende Karten <b>in der Reihenfolge ihrer Nummernchips</b> (1, 2, 3 …) aufrecht drehen, Chips zurück.",
         "Je Karte: auf jedes ihrer Symbole einen Würfel aufs nächste freie Feld.",
         "<b>Modul:</b> Spartenfeld schon belegt → doppelt. <b>Feature</b> (ab 2★): alle Symbole landen im grauen Bereich → doppelt. <b>1★-Plättchen</b> auf die Karte.",
         "<b>Release-Marker</b> auf die zuletzt veröffentlichte Karte.",
         "🧬 im Release? → Datenmodell-Upgrade, Migration kostet doppelt."])
    tips = L(
        "<b>Selling:</b> a symbol counts as often as the track shows. <b>Consultants</b> may only cover symbols with at least one field filled. "
        "<b>When developing</b> take the next number chip and put it on the sideways card. "
        "<b>Events</b> such as Dead Zone or New Regulation lie next to the track they change until the retro.",
        "<b>Verkaufen:</b> Ein Symbol zählt so oft, wie die Leiste zeigt. <b>Berater</b> decken nur Symbole ab, deren Leiste mindestens ein Feld hat. "
        "<b>Beim Entwickeln</b> nimmst du den nächsten Nummernchip und legst ihn auf die quer liegende Karte. "
        "<b>Ereignisse</b> wie Funkloch oder Neue Verordnung legt ihr bis zur Retro neben die Leiste, die sie verändern.")
    return f"""<section class="page board">
<div class="bh"><h1>{L("BIS — product status", "BIS — Produktstand")}</h1>
<div class="bsub">{L("Draft A · shared board for the middle of the table · cubes or beads as markers",
                     "Entwurf A · gemeinsamer Bogen für die Tischmitte · Würfel oder Perlen als Marker")}</div></div>
<h2>{L("Sectors (modules)", "Sparten (Module)")}</h2><div class="sects">{sect}</div>
<h2>{L("Tech (features)", "Technik (Features)")} <span class="dz">{L("grey = duplicate zone", "grau = doppelt-Bereich")}</span></h2>
<div class="techs">{"".join(rows)}</div>
<div class="lower">
 <div class="qslots"><div class="cslot">{L("Quarter card", "Quartalskarte")}</div><div class="cslot">{L("Event of this quarter", "Ereignis dieses Quartals")}<small>{L("reminder chips go here", "Erinnerungs-Chips hierauf")}</small></div></div>
 <div class="rel"><h3>{L("Review · step 1: Service Release", "Review · Schritt 1: Service Release")}</h3>
 <ol>{"".join(f"<li>{s}</li>" for s in steps)}</ol><p class="tips">{tips}</p></div>
</div></section>"""


def markers_page():
    def tok(cls, text, style=""):
        return f'<div class="mk {cls}" style="{style}">{text}</div>'
    dup = "".join(tok("dupm", f'1★<small>{L("duplicate", "doppelt")}</small>') for _ in range(16))
    rel = "".join(tok("relm", L("Last<br>release", "Letztes<br>Release")) for _ in range(2))
    nums = "".join(tok("num", str(n)) for n in range(1, 13))
    rem = "".join(tok("rem", f'!<small>{L("reminder", "Erinnerung")}</small>') for _ in range(6))
    roles = []
    for short, en, de, col in ROLES:
        chips = "".join(tok("act", L("Action", "Aktion"), f"--c:{col}") for _ in range(4))
        chips += "".join(tok("free", L("Free", "Frei"), f"--c:{col}") for _ in range(2))
        roles.append(f'<div class="rrow"><div class="rl" style="color:{col}">{short}<small>{E(name(en, de))}</small></div>{chips}</div>')
    return f"""<section class="page markers"><h1>{L("Draft A · markers to cut out", "Entwurf A · Marker zum Ausschneiden")}</h1>
<h2>{L("Duplicate plates (on the card instead of turning it 180°) · release marker · development order",
       "Doppelt-Plättchen (auf die Karte statt 180° drehen) · Release-Marker · Entwicklungsreihenfolge")}</h2>
<div class="mgrid">{dup}{rel}{nums}</div>
<h2>{L("Action chips per role: put one aside per action, take all back in the retro. Escalation (4+ 🎫): set one aside in the review already.",
       "Aktionschips je Rolle: pro Aktion einen ablegen, in der Retro alle zurück. Eskalation (4+ 🎫): schon im Review einen beiseitelegen.")}
<br>{L("Free chips: free ticket closing (everyone), Project Management, After-Hours Hotfixer (2×), Hackathon. Turn over when used.",
       "Frei-Chips: freies Ticketschließen (alle), Projektleitung, Feierabend-Hotfixer (2×), Hackathon. Nach Gebrauch umdrehen.")}</h2>
<div class="roles">{"".join(roles)}</div>
<h2>{L("Reminder chips: e.g. on “Update during the customer demo” (first seller takes 🎫), on a Funding Deadline customer when revealed, on the Q2 card for “Early Bird”.",
       "Erinnerungs-Chips: z. B. auf „Update während der Kundendemo“ (wer zuerst verkauft, nimmt 🎫), auf Förderfrist-Kunden beim Aufdecken, auf die Q2-Karte für „Früher Vogel“.")}</h2>
<div class="mgrid">{rem}</div></section>"""


# ---------------------------------------------------------------- draft B: minimal card
def mini_card():
    core = L("Core", "Kern")

    def row(ic, n, en, de):
        slots = "".join(f'<span class="ms{" core" if (k == 0 and ic in CORE) else ""}">{core if (k == 0 and ic in CORE) else ""}</span>'
                        for k in range(n))
        return f'<div class="mr" title="{E(name(en, de))}"><span class="mi">{P.chips(ic)}</span>{slots}</div>'
    left = "".join(row(ic, 1, en, de) for ic, en, de in SECT)
    right = "".join(row(ic, 2, en, de) for ic, en, de in TECH)
    rule = L("<b>Release:</b> token in your role colour on a free circle of each symbol of the card. "
             "No free circle for the module's sector, or for <b>all</b> of the feature's symbols → duplicate (1★).",
             "<b>Release:</b> Token in deiner Rollenfarbe auf einen freien Kreis je Symbol der Karte. "
             "Kein freier Kreis für die Sparte des Moduls bzw. für <b>alle</b> Symbole des Features → doppelt (1★).")
    return f"""<div class="card mini" style="--c:#1f3864">
<div class="chead">{L("SHARED PRODUCT · STATUS", "GEMEINSAMES PRODUKT · STAND")}</div>
<div class="mname">{L("BIS", "BIS")}</div>
<div class="mcols"><div>{left}</div><div>{right}</div></div>
<div class="mrule">{rule}</div><div class="id">{L("Draft B", "Entwurf B")}</div></div>"""


def mini_page():
    toks = []
    for short, en, de, col in ROLES:
        toks.append(f'<div class="trow"><span class="tl" style="color:{col}">{short}</span>'
                    + "".join(f'<span class="rt" style="background:{col}">{short}</span>' for _ in range(6)) + "</div>")
    note = L("Tokens 7 mm, circles 8.5 mm. The expansion roles get their own shade (their role cards use the colour of their base type).",
             "Tokens 7 mm, Kreise 8,5 mm. Die Erweiterungsrollen haben einen eigenen Farbton (ihre Rollenkarten tragen die Farbe ihres Grundtyps).")
    return f"""<section class="page minipage"><h1>{L("Draft B · minimal version as a card", "Entwurf B · Minimalversion als Spielkarte")}</h1>
<div class="cards">{mini_card()}{mini_card()}{mini_card()}</div>
<h2>{L("Role tokens (6 per role) — cut out", "Rollen-Tokens (je 6) — ausschneiden")}</h2>
<div class="tgrid">{"".join(toks)}</div><p class="small">{note}</p></section>"""


CSS = """
.board, .markers, .minipage { padding: 12mm 14mm; }
.board h1, .markers h1, .minipage h1 { font-size: 20pt; color: #1f3864; margin: 0; }
.bsub { font-size: 9pt; color: #666; margin: 0.5mm 0 3mm; }
.board h2 { font-size: 11pt; color: #1f3864; border-bottom: 0.4mm solid #c9d3e3; margin: 3mm 0 2.5mm; padding-bottom: 0.8mm; }
.dz { font-size: 8pt; font-weight: 400; color: #666; margin-left: 3mm; }
.slot { width: 11.5mm; height: 11.5mm; border-radius: 50%; border: 0.5mm solid #8a93a3; background: #fff; display: flex;
        align-items: center; justify-content: center; font-size: 7pt; color: #9aa3b3; flex: none; }
.slot.core { background: #1f3864; border-color: #1f3864; color: #fff; font-weight: 700; }
.slot.dup { background: repeating-linear-gradient(45deg, #e4e6ea, #e4e6ea 1.2mm, #f4f5f7 1.2mm, #f4f5f7 2.4mm); }
.sects { display: flex; gap: 3mm; }
.sf { flex: 1; border: 0.5mm solid #c47a1c; background: #fff7ec; border-radius: 3mm; padding: 1.5mm; display: flex;
      flex-direction: column; align-items: center; gap: 1mm; }
.sic { font-size: 20pt; } .sn { font-size: 8.5pt; font-weight: 700; color: #8a5414; }
.techs { display: flex; flex-direction: column; gap: 1.6mm; }
.tr { display: flex; align-items: center; gap: 2.5mm; border: 0.5mm solid #4f7fbf; background: #f2f7fe; border-radius: 3mm; padding: 1.2mm 2.5mm; }
.tic { font-size: 18pt; width: 11mm; } .tn { width: 30mm; font-size: 9pt; font-weight: 700; color: #2c4f80; }
.cells { display: flex; gap: 2mm; align-items: center; }
.dupzone { display: flex; gap: 2mm; padding: 1mm 2mm; margin-left: 2mm; border-left: 0.6mm dashed #8a93a3; }
.lower { display: flex; gap: 4mm; margin-top: 4mm; }
.qslots { display: flex; gap: 3mm; flex: none; }
.cslot { width: 63mm; height: 88mm; border: 0.5mm dashed #9aa3b3; border-radius: 3mm; display: flex; flex-direction: column;
         align-items: center; justify-content: center; color: #9aa3b3; font-size: 9pt; text-align: center; padding: 4mm; }
.cslot small { font-size: 7pt; margin-top: 2mm; }
.rel { flex: 1; font-size: 7.8pt; line-height: 1.3; }
.rel h3 { font-size: 10pt; color: #fff; background: #2f6fb5; display: table; padding: 0.4mm 2.5mm; border-radius: 1.5mm; margin: 0 0 2mm; }
.rel ol { padding-left: 4.5mm; margin: 0 0 2mm; } .rel li { margin-bottom: 1.2mm; }
.tips { background: #e8f1fb; border-radius: 3mm; padding: 2mm 3mm; font-size: 7.2pt; margin: 0; }
.markers h2, .minipage h2 { font-size: 8.5pt; font-weight: 400; color: #333; margin: 4mm 0 2mm; line-height: 1.35; }
.mgrid { display: flex; flex-wrap: wrap; gap: 1.5mm; }
.mk { width: 15mm; height: 15mm; border-radius: 50%; border: 0.3mm dashed #888; display: flex; flex-direction: column;
      align-items: center; justify-content: center; font-weight: 700; line-height: 1; text-align: center; }
.mk small { font-size: 5pt; font-weight: 400; margin-top: 0.5mm; }
.dupm { background: #fbf1d3; color: #8a6a10; font-size: 11pt; border-radius: 2mm; }
.relm { background: #2f6fb5; color: #fff; font-size: 5.5pt; width: 22mm; border-radius: 2mm; }
.num { background: #fff; border: 0.5mm solid #1f3864; color: #1f3864; font-size: 13pt; width: 11mm; height: 11mm; }
.rem { background: #ffe1e1; color: #a33b3b; font-size: 14pt; }
.roles { display: grid; grid-template-columns: 1fr 1fr; gap: 2mm 4mm; }
.rrow { display: flex; align-items: center; gap: 1.2mm; }
.rl { width: 18mm; font-weight: 800; font-size: 11pt; line-height: 1; } .rl small { display: block; font-size: 5pt; font-weight: 400; }
.act, .free { width: 10mm; height: 10mm; font-size: 5.5pt; color: #fff; background: var(--c); border: none; }
.free { background: #fff; color: var(--c); border: 0.6mm solid var(--c); border-radius: 2mm; }
.cards { display: flex; gap: 0; justify-content: center; margin-top: 4mm; }
.mini .mname { font-size: 13pt; font-weight: 800; color: #1f3864; margin: 0.6mm 0 0.8mm; }
.mcols { display: flex; gap: 2mm; justify-content: center; margin-top: 1mm; }
.mcols > div { display: flex; flex-direction: column; gap: 1.2mm; padding: 1mm 1.5mm; border-radius: 2mm; }
.mcols > div:first-child { background: #fff7ec; } .mcols > div:last-child { background: #f2f7fe; }
.mr { display: flex; align-items: center; gap: 1.2mm; height: 9mm; }
.mi { font-size: 13pt; flex: none; width: 7.5mm; } .mn { flex: 1; font-size: 5pt; font-weight: 700; color: #555; line-height: 1.05; min-width: 0; }
.ms { width: 8.5mm; height: 8.5mm; border-radius: 50%; border: 0.4mm solid #8a93a3; flex: none; display: flex; align-items: center;
      justify-content: center; font-size: 4.6pt; }
.ms.core { background: #1f3864; border-color: #1f3864; color: #fff; font-weight: 700; }
.mrule { font-size: 6pt; line-height: 1.25; margin-top: 1.4mm; color: #333; }
.tgrid { display: grid; grid-template-columns: 1fr 1fr; gap: 1.5mm 8mm; }
.trow { display: flex; align-items: center; gap: 1.2mm; }
.tl { width: 9mm; font-weight: 800; font-size: 10pt; }
.rt { width: 7mm; height: 7mm; border-radius: 50%; color: #fff; font-size: 4.5pt; font-weight: 700; display: flex;
      align-items: center; justify-content: center; outline: 0.2mm dashed #999; outline-offset: 0.6mm; }
"""


def main():
    pages = [board_page(), markers_page(), mini_page()]
    P.write_doc(L("Ship It! — BIS tracker (draft)", "Raus damit! — BIS-Tracker (Entwurf)"), pages,
                f"pnp_bis-tracker_entwurf_{P.LANG}", CSS)


if __name__ == "__main__":
    P.LANG = sys.argv[sys.argv.index("--lang") + 1] if "--lang" in sys.argv else "en"
    main()
