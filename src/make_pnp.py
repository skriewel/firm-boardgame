"""Print-and-play sheets for 'Ship It! / Raus damit!' from build_cards.py data.

python src/make_pnp.py            -> pnp_v<VERSION>.html/.pdf     (EN text, bilingual titles)
python src/make_pnp.py --lang de  -> pnp_v<VERSION>_de.html/.pdf  (all German)
A4, 3x3 cards of 63x88 mm.
"""
import html
import random
import re
import sys
import subprocess
from pathlib import Path

import build_cards as B
import card_backs as CB
import icons as IC
import i18n_de as D

from paths import ART, ART_PRINT, fix_assets, out_path  # noqa: F401 (out_path used by other scripts)
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
E = html.escape
LANG = "en"  # "de" = all-German cards


def L(en, de):
    """Inline label in the current language."""
    return de if LANG == "de" else en


def tr(text):
    """Card text from build_cards.py in the current language (fails loudly on a missing translation)."""
    if LANG != "de" or not text:
        return text
    return D.TEXT[text]


def role_label(role):
    return D.ROLE_LABEL[role] if LANG == "de" else role


def art(en):
    """Raster illustration art_print/<slug>.jpg (make_art.py) as <img>, else inline SVG from art/<slug>.svg, or ''
    if there is no art yet (slug of the English card name). paths.fix_assets() turns the src into a path relative to the output file in print/<part>/."""
    slug = re.sub(r"[^a-z0-9]+", "-", en.lower()).strip("-")
    if (ART_PRINT / f"{slug}.jpg").exists():
        return f'<img src="art_print/{slug}.jpg" alt="">'
    f = ART / f"{slug}.svg"
    return f.read_text(encoding="utf-8") if f.exists() else ""


def print_pdf(html_path, pdf_path):
    """HTML -> PDF via headless Edge. Prints to a temp file first: Edge silently skips a PDF that is open in a viewer."""
    tmp = pdf_path.with_name(pdf_path.stem + ".tmp.pdf")
    subprocess.run([EDGE, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={tmp}",
                    html_path.resolve().as_uri()], check=True, capture_output=True, timeout=180)
    import time
    last = -1
    for _ in range(240):  # Edge may hand off to a running instance and return before the PDF is written
        size = tmp.stat().st_size if tmp.exists() else -1
        if size > 0 and size == last:
            break
        last = size
        time.sleep(0.5)
    try:
        tmp.replace(pdf_path)
    except PermissionError:
        raise SystemExit(f"{pdf_path.name} is open in another program; close it and run again (new version: {tmp.name})")


def suffix():
    return "_de" if LANG == "de" else ""

ROLE_COLOR = {
    "Standard Dev": "#2f6fb5", "Project Dev": "#c0562b", "Consultant": "#2c8a5a",
    "Sales": "#b5892f", "Support": "#7b4fa8", "Project Manager": "#5b6470",
}
TYPE_COLOR = {
    "Small municipal utility": "#3a8f6b", "Regional supplier": "#2f6fb5", "National grid operator": "#26324a",
    "Fibre startup": "#d06a2b", "Wastewater association": "#3c8aa6", "Telecom giant": "#8a3a7a",
}
KEYWORD_TEXT = {
    "Can't you just quickly…?": "Can't you just quickly…? Take +1 🔧 (no payout).",
    "Like the old system": "Like the old system: must take ≥1 🔧.",
    "Committee": "Committee: enters sideways, takeable next quarter.",
    "Funding deadline": "Funding deadline: discarded at the Retro of its quarter.",
    "Public tender": "Public tender: also discard cards = number of players.",
    "National": "National: each 🔧 costs double at migration.",
    "Pays in shares": "Pays in shares.",
    "Wants everything.": "Wants everything.",
}


def ab(text):
    """Ability text with [Action]/[Free] tags styled."""
    t = E(tr(text))
    return (t.replace("[Action]", f"<b class=tag>{L('ACTION', 'AKTION')}</b>")
             .replace("[Free]", f"<b class=tag>{L('FREE', 'FREI')}</b>"))


# Standard actions of each employee type, printed above the card's own ability (one line per action, action name
# first): (name EN, name DE, text EN, text DE); {n} = 🎫 closed (build_cards.CLOSE). Also exported to web/data.js.
STD_LINES = {
    "Standard Dev": [("Ship", "Entwickeln", "modules; features with a matching tech icon.",
                      "Module; Features mit passender Technik."),
                     ("Standardize", "Standardisieren", "pay 1 card, −1 🔧 anywhere, +1★.",
                      "zahle 1 Karte, −1 🔧 irgendwo, +1★.")],
    "Project Dev": [("Sell", "Verkaufen", "covers 1 of its tech icons, +1 🔧 on the contract.",
                     "deckt 1 seiner Technik-Symbole ab, +1 🔧 auf den Vertrag."),
                    ("Book hours", "Stunden buchen", "draw 2 cards instead of 1.", "ziehe 2 Karten statt 1.")],
    "Consultant": [("Sell", "Verkaufen", "covers 1 of its tech icons BIS already has (no 🔧).",
                    "deckt 1 seiner Technik-Symbole ab, das BIS schon hat (kein 🔧)."),
                   ("Book hours", "Stunden buchen", "draw 2 cards instead of 1.", "ziehe 2 Karten statt 1.")],
    "Support": [("Close tickets", "Tickets schließen", "remove {n} 🎫.", "entferne {n} 🎫.")],
}


def std_hint(role, text="", close=1):
    """Standard actions of the employee type (employees and role cards), above the card's own text."""
    lines = STD_LINES.get(role)
    if not lines:
        return text
    rows = "".join(f'<span class="std"><b>{E(L(en, de))}:</b> {E(L(ten, tde)).format(n=close)}</span>'
                   for en, de, ten, tde in lines)
    return f'<span class="stdblock{" withab" if text else ""}">{rows}</span>{text}'


def names(en, de, base, sub=8.5, long=24, longer=34, cls=("name", "de")):
    """Title block in the edition's language only: no German subtitle on English cards (and vice versa)."""
    t = de if LANG == "de" else en
    return f'<div class="{cls[0]}" style="font-size:{fit(t, base, long, longer):.1f}pt">{E(t)}</div>'


SECTOR_ICONS, TECH_ICONS = "⚡🔥💧♨📡", "🗺📊🔌📱"


def chips(icons):
    """Sector icons as orange square plates, tech icons as blue round plates (playtest: tell them apart at a glance)."""
    out = []
    for ch in icons:
        if ch == "️":
            continue
        cls = "sec" if ch in SECTOR_ICONS else "tec" if ch in TECH_ICONS else None
        out.append(f'<span class="chip {cls}"><span class="gl">{ch}</span></span>' if cls else ch)
    return "".join(out)


def fit(name, base, long=24, longer=34):
    n = len(name)
    return base if n <= long else base * 0.85 if n <= longer else base * 0.72


# ---------------------------------------------------------------- card builders
def main_card(en, de, role, cost, skills, ability_html, btype, ben, bde, bic, ship, stars, dm, flavor_text, cid):
    """One main-deck card (employee on top, feature or module at the bottom). Also used by make_booster2.py."""
    col = ROLE_COLOR[role]
    return f"""
<div class="card main" style="--c:{col}">
  <div class="top">
    <div class="cost" title="Hire cost">{cost}</div>
    <div class="role">{E(role_label(role).upper())}</div>
    <div class="skills">{chips(skills) or '&nbsp;'}</div>
  </div>
  {names(en, de, 10.5)}
  {f'<div class="art pic">{art(en)}</div>' if art(en) else f'<div class="art">{L("art", "Bild")}</div>'}
  <div class="ability">{ability_html}</div>
  <div class="bottom {'module' if btype == 'Module' else ''}">
    <div class="brow"><span class="btype">{L(btype, 'Modul' if btype == 'Module' else 'Feature').upper()}</span><span class="bicons">{chips(bic)}{' 🧬' if dm else ''}</span>
      <span class="ship" title="Ship cost">⚙{ship}</span><span class="stars">★{stars}</span></div>
    {names(ben, bde, 8.5, 7, 26, 36, ("bname", "bde"))}
    {f'<div class="flavor">{E(flavor_text)}</div>' if flavor_text else ''}
  </div>
  <div class="id">{cid}</div>
</div>"""


def main_cards():
    tops = [(en, de, role, cost, s, ability) for en, de, role, cost, skills, ability in B.EMPLOYEES for s in skills]
    bots = B.BOTTOMS[:]
    random.Random(B.SEED).shuffle(bots)  # identical pairing to the spreadsheet / simulator
    out = []
    for i, ((en, de, role, cost, skills, ability), b) in enumerate(zip(tops, bots), 1):
        btype, ben, bde, bic, ship, stars, dm, flavor = b
        out.append(main_card(en, de, role, cost, skills, std_hint(role, ab(ability), B.CLOSE.get(en, 1)),
                             btype, ben, bde, bic, ship, stars, dm, tr(flavor), f"M{i:02d}"))
    return out


def customer_cards():
    out = []
    for i, (en, de, typ, sect, tech, fee, payout, maint, stars, kw) in enumerate(B.CUSTOMERS, 1):
        kws = [k.strip() for k in kw.split(";") if k.strip()]
        kwt = D.KEYWORD_TEXT if LANG == "de" else KEYWORD_TEXT
        kw_html = "".join(f"<div>{E(kwt[k])}</div>" for k in kws)
        typ_l = D.CUSTOMER_TYPE[typ] if LANG == "de" else typ
        out.append(f"""
<div class="card cust" style="--c:{TYPE_COLOR[typ]}">
  <div class="chead">{L('CUSTOMER', 'KUNDE')} · {E(typ_l.upper())}</div>
  {names(en, de, 10.5)}
  {f'<div class="pic cpic">{art(en)}</div>' if art(en) else ''}
  <div class="req"><div class="sect">{chips(sect)}</div><div class="tech">{chips(tech)}</div></div>
  <div class="cfoot">
    <table class="stats">
      <tr><td>{L('License fee', 'Lizenzgebühr')}</td><td>{fee} {L('card' if fee == 1 else 'cards', 'Karte' if fee == 1 else 'Karten')}</td></tr>
      <tr><td>{L('Project payout', 'Projekterlös')}</td><td>{payout} / 🔧</td></tr>
      <tr><td>{L('Maintenance', 'Wartung')}</td><td>{maint} / {L('quarter', 'Quartal')}</td></tr>
    </table>
    <div class="frow"><div class="bigstar">★{stars}</div><div class="kw">{kw_html}</div></div>
  </div>
  <div class="id">C{i:02d}</div>
</div>""")
    return out


def simple(kind, color, title, de, body, foot="", cid=""):
    return f"""
<div class="card simple" style="--c:{color}">
  <div class="chead">{E(kind)}</div>
  {names(title, de, 11, 9)}
  <div class="body">{body}</div>
  {f'<div class="pic spic{" withfoot" if foot else ""}">{art(title)}</div>' if art(title) else ''}
  {f'<div class="flavor foot">{E(foot)}</div>' if foot else ''}
  <div class="id">{cid}</div>
</div>"""


AID_EN = """<ol class=aid>
<li><b>Standup:</b> quarter card, event.</li>
<li><b>Sprint:</b> 1 action each, in turn, until all have 3 (2p: 4).
 <br>Hire/upgrade · Ship · Sell · Book hours (1 / billable 2) · Close 🎫 · Standardize · Ability<br>Once per quarter: close 🎫 for free (no action)</li>
<li><b>Review:</b> Release + migration (1 card or 🎫 per 🔧; 🧬 doubles + 1 🎫 each) · Maintenance income · Escalation (4+ 🎫: −1 action) · Retro (ready, hand 7, refill market, fewest ★ starts)</li></ol>"""
AID_DE = """<ol class=aid>
<li><b>Standup:</b> Quartalskarte, Ereignis.</li>
<li><b>Sprint:</b> reihum je 1 Aktion, bis alle 3 hatten (zu zweit: 4).
 <br>Einstellen/Befördern · Entwickeln · Verkaufen · Stunden buchen (1 / abrechenbar 2) · 🎫 schließen · Standardisieren · Fähigkeit<br>1× pro Quartal: 🎫 frei schließen (ohne Aktion)</li>
<li><b>Review:</b> Release + Migration (1 Karte oder 🎫 je 🔧; 🧬 verdoppelt + je 1 🎫) · Wartung kassieren · Eskalation (4+ 🎫: −1 Aktion) · Retro (bereitmachen, Hand 7, Markt auffüllen, wenigste ★ beginnt)</li></ol>"""


def other_cards():
    out = []
    for i, (en, de, key, ability, flavor) in enumerate(B.ROLES, 1):
        counts = L(f"Counts as a <b>{E(key)}</b> employee with skills 🗺📊🔌📱.",
                   f"Zählt als <b>{E(role_label(key))}</b> mit den Fähigkeiten 🗺📊🔌📱.")
        quote = f"„{tr(flavor)}“" if LANG == "de" else f"“{flavor}”"
        out.append(simple(L("ROLE", "ROLLE") + " · " + role_label(key).upper(), ROLE_COLOR[key], en, de,
                          f"<p>{counts}</p><p>{std_hint(key, ab(ability))}</p>", quote, f"R{i}"))
    for i, (en, de, eff) in enumerate(B.EVENTS, 1):
        out.append(simple(L("EVENT", "EREIGNIS"), "#a33b3b", en, de, f"<p>{E(tr(eff))}</p>", "", f"E{i:02d}"))
    small = L("Winner 3★ · ties 1★ each · a value of 0 never wins (except Ticket Hero).",
              "Sieg 3★ · Gleichstand je 1★ · ein Wert von 0 gewinnt nie (außer Ticketheld).")
    for i, (en, de, cond) in enumerate(B.AWARDS, 1):
        out.append(simple(L("AWARD · EMPLOYEE OF THE YEAR", "AUSZEICHNUNG · MITARBEITER DES JAHRES"), "#b08a1e", en, de,
                          f"<p>{E(tr(cond))}</p><p class=small>{small}</p>", "", f"A{i}"))
    for i, (en, de, rule) in enumerate(B.QUARTERS, 1):
        out.append(simple(L("QUARTER", "QUARTAL"), "#2c3e50", en, de, f"<p>{E(tr(rule))}</p>", "", f"Q{i}"))
    en, de, ic, txt = B.CORE
    core_foot = D.CORE_FLAVOR if LANG == "de" else (txt.split("'")[1] if "'" in txt else "")
    core_txt = L("Part of BIS from the start. Belongs to nobody.", "Von Anfang an Teil von BIS. Gehört niemandem.")
    out.append(simple(L("SHARED PRODUCT", "GEMEINSAMES PRODUKT"), "#1f3864", en, de,
                      f"<div class=coreicons>{chips(ic)}</div><p>{core_txt}</p>", core_foot, "CORE"))
    for k in range(4):
        out.append(simple(L("PLAYER AID", "SPIELHILFE"), "#444", "Turn Overview", "Rundenübersicht",
                          L(AID_EN, AID_DE), "", f"AID{k + 1}"))
    return out


def tokens_page():
    toks = ["🎫"] * 30 + ["🔧"] * 20 + ["★1"] * 25 + ["★3"] * 10
    kind = {"🎫": "tk", "🔧": "wr", "★1": "s1", "★3": "s3"}
    cells = "".join(f'<div class="tok {kind[t]}">{t}</div>' for t in toks)
    head = L("Tokens — cut out (or use coins/beads)", "Marker — ausschneiden (oder Münzen/Perlen nehmen)")
    return f'<section class="page tokens"><h2>{head}</h2><div class="tokgrid">{cells}</div></section>'


def score_page():
    rows = L(["Player / Role", "Contracts (active ★)", "Presales still sideways (−3 each)", "Repository (★; duplicate modules and features 1★)",
              "★ tokens", "Award 1", "Award 2", "Award 3", "Hand: 1★ per 3 cards", "Role bonus (Consulting)", "🎫 (−1 each)", "TOTAL"],
             ["Person / Rolle", "Verträge (aktive ★)", "Presales noch quer (je −3)", "Repository (★; doppelte Module und Features 1★)",
              "★-Marker", "Auszeichnung 1", "Auszeichnung 2", "Auszeichnung 3", "Hand: 1★ je 3 Karten", "Rollenbonus (Beratung)",
              "🎫 (je −1)", "SUMME"])
    title = L("Ship It! — Year-end close", "Raus damit! — Jahresabschluss")
    foot = L("Tie-breakers: fewest 🎫, then most cards in hand. Insolvency variant: 2p 16+ / 3p 22+ / 4p 30+ 🎫 combined.",
             "Gleichstand: wenigste 🎫, dann meiste Handkarten. Variante Insolvenz: zusammen 16+ (zu zweit) / 22+ (zu dritt) / 30+ (zu viert) 🎫.")
    table = "".join(f"<tr><th>{E(r)}</th>" + "<td></td>" * 4 + "</tr>" for r in rows)
    return f"""<section class="page score"><h1>{title}</h1>
<table class=pad>{table}</table><table class=pad>{table}</table>
<p class=small>{foot}</p></section>"""


CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
body { margin: 0; font-family: 'Segoe UI', Arial, sans-serif; color: #1d1d1d; }
.page { width: 210mm; height: 297mm; page-break-after: always; position: relative; overflow: hidden; }
.sheet { display: grid; grid-template-columns: repeat(3, 63mm); grid-template-rows: repeat(3, 88mm);
         width: 189mm; margin: 16.5mm auto 0; }
.card { width: 63mm; height: 88mm; border: 0.2mm dashed #999; position: relative; overflow: hidden;
        padding: 2.6mm 3mm; background: #fff; }
.card::before { content: ""; position: absolute; inset: 1.2mm; border: 0.6mm solid var(--c); border-radius: 2.5mm; pointer-events: none; }
.id { position: absolute; right: 3mm; bottom: 1.7mm; font-size: 5pt; color: #999; }
.name { font-weight: 700; line-height: 1.1; margin-top: 0.6mm; }
.de { font-style: italic; color: #555; line-height: 1.1; font-size: 8.5pt; }
.tag { background: #1d1d1d; color: #fff; font-size: 5.5pt; padding: 0 0.8mm; border-radius: 0.6mm; }
/* main */
.main .top { display: flex; align-items: center; gap: 1.5mm; }
.main .cost { width: 7mm; height: 7mm; border-radius: 50%; background: var(--c); color: #fff; font-weight: 700;
              display: flex; align-items: center; justify-content: center; font-size: 11pt; flex: none; }
.main .role { font-size: 6.5pt; font-weight: 700; color: var(--c); letter-spacing: .3px; flex: 1; }
.main .skills { font-size: 11pt; white-space: nowrap; }
.main .art { height: 13mm; margin: 1mm 0; border-radius: 1.5mm; background: repeating-linear-gradient(45deg,#f1f1f1,#f1f1f1 2mm,#e8e8e8 2mm,#e8e8e8 4mm);
             color: #bbb; font-size: 6pt; display: flex; align-items: center; justify-content: center; }
.main .art.pic { height: 22mm; background: none; padding: 0; }
.pic svg { width: 100%; height: 100%; display: block; border-radius: 1.5mm; }
.pic img { width: 100%; height: 100%; display: block; border-radius: 1.5mm; object-fit: cover; object-position: 50% 30%; }
/* customer: art grows into the free space; payouts, keywords and ★ sit in a tinted footer on the bottom edge */
.card.cust { display: flex; flex-direction: column; }
.cpic { flex: 1 1 0; min-height: 10mm; margin-top: 1.2mm; }
.cfoot { margin: auto -1.8mm -1.4mm; padding: 1mm 2mm 1.2mm; background: #f3f5f8; border-top: 0.5mm dashed #888;
         border-radius: 0 0 2mm 2mm; }
.frow { display: flex; align-items: flex-end; gap: 2mm; margin-top: 0.8mm; }
.cfoot .kw { margin: 0; flex: 1; padding-bottom: 1.6mm; }
.spic.withfoot { bottom: 12.5mm; height: 24mm; }
.spic { position: absolute; left: 3.2mm; right: 3.2mm; bottom: 9mm; height: 30mm; }
.main .ability { font-size: 7pt; line-height: 1.2; min-height: 8mm; }
.main .bottom { position: absolute; left: 1.2mm; right: 1.2mm; bottom: 1.2mm; height: 30mm; background: #f3f5f8;
                border-top: 0.5mm dashed #888; padding: 1.5mm 2mm 0; border-radius: 0 0 2mm 2mm; }
.main .bottom.module { background: #eaf4ec; }
.brow { display: flex; align-items: center; gap: 1.5mm; }
.btype { font-size: 6pt; font-weight: 700; color: #666; flex: 1; }
.bicons { font-size: 12pt; }
/* sector vs tech plates (v0.10 playtest feedback) */
.chip { display: inline-flex; align-items: center; justify-content: center; width: 1.32em; height: 1.32em;
        margin: 0 0.06em; line-height: 1; vertical-align: middle; }
/* the emoji glyph is scaled down inside its plate: wide glyphs (🗺, 📡) stuck out of the circle and sat off-centre */
.chip .gl { font-size: 0.74em; line-height: 1; display: block; text-align: center; letter-spacing: 0; }  /* the rows' letter-spacing added space after the glyph and pushed it left */
.chip.sec .gl { font-size: 0.86em; }  /* square plates have room for a bigger glyph */
.chip.sec { background: #fde3bf; border: 0.35mm solid #c47a1c; border-radius: 0.22em; }
.chip.tec { background: #e2edfb; border: 0.35mm solid #4f7fbf; border-radius: 50%; }
.cust .sect .chip, .coreicons .chip { margin: 0 0.12em; }
.ship { font-size: 8pt; font-weight: 700; background: #fff; border: 0.3mm solid #888; border-radius: 1mm; padding: 0 1mm; }
.stars { font-size: 10pt; font-weight: 700; color: #b08a1e; }
.bname { font-weight: 700; line-height: 1.1; margin-top: 0.8mm; }
.bde { font-style: italic; font-size: 7pt; color: #555; }
.flavor { font-size: 6.3pt; font-style: italic; color: #666; margin-top: 0.8mm; line-height: 1.15; }
/* customer */
.chead { font-size: 6pt; font-weight: 700; color: #fff; background: var(--c); margin: -0.4mm -0.6mm 0; padding: 0.8mm 1.5mm; border-radius: 1.5mm; }
.cust .req { margin: 1.2mm 0 1.2mm; text-align: center; }
.cust .sect { font-size: 14pt; letter-spacing: 1mm; margin-bottom: 0.8mm; }  /* same plate height as the tech circles */
.cust .tech { font-size: 14pt; letter-spacing: 0.6mm; }
.stats { width: 100%; font-size: 7.5pt; border-collapse: collapse; }
.stats td { padding: 0.4mm 0; border-bottom: 0.2mm solid #ddd; }
.stats td:last-child { text-align: right; font-weight: 700; }
.kw { font-size: 6.5pt; margin-top: 1.5mm; line-height: 1.25; color: #333; }
.bigstar { font-size: 18pt; font-weight: 800; color: #b08a1e; line-height: 1; flex: none; }
.std { display: block; font-size: 6pt; line-height: 1.15; color: #333; padding-left: 2mm; text-indent: -2mm; }
.std b { color: var(--c); }
.stdblock { display: block; }
.stdblock.withab { border-bottom: 0.2mm solid #ccc; padding-bottom: 0.5mm; margin-bottom: 0.6mm; }
/* simple */
.simple .body { font-size: 8pt; line-height: 1.3; margin-top: 2mm; }
.simple .body p { margin: 0 0 1.5mm; }
.simple .foot { position: absolute; left: 3.5mm; right: 3.5mm; bottom: 4mm; }
.small { font-size: 6.5pt; color: #555; }
.coreicons { font-size: 22pt; text-align: center; margin: 3mm 0; letter-spacing: 1.5mm; }
.aid { font-size: 6.6pt; padding-left: 4mm; margin: 0; line-height: 1.3; }
.aid li { margin-bottom: 1.2mm; }
/* tokens / score */
.tokens h2, .score h1 { font-size: 12pt; text-align: center; margin: 10mm 0 4mm; }
.tokgrid { display: grid; grid-template-columns: repeat(10, 17mm); gap: 1.5mm; justify-content: center; }
.tok { width: 17mm; height: 17mm; border-radius: 50%; border: 0.4mm dashed #888; display: flex; align-items: center;
       justify-content: center; font-size: 15pt; font-weight: 800; }
.tok.tk { background: #fff3c4; } .tok.wr { background: #dbe8f7; font-size: 20pt; }
.tok.s1 { background: #fbf1d3; color: #8a6a10; } .tok.s3 { background: #f2d98c; color: #6b5009; }
.pad { width: 180mm; margin: 0 auto 6mm; border-collapse: collapse; font-size: 9pt; }
.pad th, .pad td { border: 0.3mm solid #555; height: 8.5mm; padding: 0 2mm; }
.pad th { text-align: left; width: 72mm; background: #f1f1f1; }
.score p { text-align: center; }
.cover { padding: 25mm 22mm; }
.cover h1 { font-size: 26pt; margin: 0; } .cover h2 { font-weight: 400; margin-top: 2mm; }
.cover li { margin-bottom: 2mm; }
"""


def sheets(cards):
    pages = []
    for i in range(0, len(cards), 9):
        pages.append('<section class="page"><div class="sheet">' + "".join(cards[i:i + 9]) + "</div></section>")
    return pages


def main():
    mc, cc, oc = main_cards(), customer_cards(), other_cards()
    pages = f"2–{1 + -(-len(mc) // 9)}"
    if LANG == "de":
        cover = f"""<section class="page cover"><h1>Raus damit!</h1><h2>Print &amp; Play — v{B.VERSION} (Testprototyp)</h2>
<ul>
<li>{len(mc)} Hauptkarten (oben Mitarbeiter / unten Feature oder Modul) — Seiten {pages}</li>
<li>{len(cc)} Kundenkarten</li>
<li>{len(oc)} weitere Karten: 6 Rollen, {len(B.EVENTS)} Ereignisse, {len(B.AWARDS)} Auszeichnungen, 4 Quartale, 1 BIS-Kern, 4 Spielhilfen</li>
<li>Markerbogen und Wertungsblock am Ende</li>
</ul>
<p>Auf A4 in <b>100 % / tatsächlicher Größe</b> drucken. Die Karten sind 63 × 88 mm (Standardgröße): an den gestrichelten Linien
ausschneiden und zur Stabilität mit einer alten Karte in eine Hülle stecken. Die Karten-IDs (unten rechts) entsprechen <code>cards_v{B.VERSION}.xlsx</code>.</p>
<p>Hauptkarten: oben <b>Einstellungskosten</b> (Kreis), Rolle, Fähigkeiten. Unterer Streifen: <b>⚙ Entwicklungskosten</b>, ★ Punkte, 🧬 Datenmodelländerung.</p>
<p>Regeln: <code>rules_v{B.VERSION}_de.pdf</code>.</p></section>"""
    else:
        cover = f"""<section class="page cover"><h1>Ship It!</h1><h2>Print &amp; play — v{B.VERSION} (playtest prototype)</h2>
<ul>
<li>{len(mc)} main cards (employee top / feature or module bottom) — pages {pages}</li>
<li>{len(cc)} customer cards</li>
<li>{len(oc)} other cards: 6 roles, {len(B.EVENTS)} events, {len(B.AWARDS)} awards, 4 quarters, 1 BIS Core, 4 player aids</li>
<li>Token sheet and score pad at the end</li>
</ul>
<p>Print at <b>100 % / actual size</b> on A4. Cards are 63 × 88 mm (standard card size): cut along the dashed lines
and sleeve them in front of an old card for stiffness. Card IDs (bottom right) match <code>cards_v{B.VERSION}.xlsx</code>.</p>
<p>Main deck icons: top = <b>hire cost</b> (circle), role, skills. Bottom strip = <b>⚙ ship cost</b>, ★ points, 🧬 data-model change.</p>
<p>Rules: <code>rules_v{B.VERSION}.md</code>.</p></section>"""
    title = f"{L('Ship It!', 'Raus damit!')} PnP v{B.VERSION}"
    body = [cover] + sheets(mc) + sheets(cc) + sheets(oc) + [tokens_page(), score_page()]
    write_doc(title, body, f"pnp_v{B.VERSION}{suffix()}")
    # duplex version: every card sheet is followed by its (mirrored) back sheet
    dcover = cover.replace("</section>", L(DUPLEX_EN, DUPLEX_DE) + "</section>", 1)
    dbody = ([dcover] + CB.duplex_pages(mc, ["main"] * len(mc)) + CB.duplex_pages(cc, ["cust"] * len(cc))
             + CB.duplex_pages(oc, ["special"] * len(oc)) + [tokens_page(), score_page()])
    write_doc(title, dbody, f"pnp_v{B.VERSION}{suffix()}_duplex")


DUPLEX_EN = """<p><b>Duplex version:</b> every card sheet is followed by its backs. Print double-sided, <b>flip on the long edge</b>.
Backs: blue rocket = main deck, green skyline = customers, red star = roles, events, awards, quarters, BIS Core and player aids.</p>"""
DUPLEX_DE = """<p><b>Duplex-Version:</b> Auf jeden Kartenbogen folgt seine Rückseite. Beidseitig drucken, <b>an der langen Kante wenden</b>.
Rückseiten: blaue Rakete = Hauptstapel, grüne Silhouette = Kunden, roter Stern = Rollen, Ereignisse, Auszeichnungen, Quartale, BIS-Kern und Spielhilfen.</p>"""


def write_doc(title, body, stem, extra_css=""):
    doc = f"<!doctype html><html><head><meta charset='utf-8'><title>{title}</title><style>{CSS}{CB.CSS}{extra_css}</style></head><body>{''.join(body)}</body></html>"
    out_html, out_pdf = out_path(f"{stem}.html"), out_path(f"{stem}.pdf")
    out_html.write_text(fix_assets(IC.apply(doc), out_html), encoding="utf-8")
    print_pdf(out_html, out_pdf)
    print(f"wrote {out_html.name} and {out_pdf.name} ({len(body)} pages)")


if __name__ == "__main__":
    if "--lang" in sys.argv:
        LANG = sys.argv[sys.argv.index("--lang") + 1]
    main()
