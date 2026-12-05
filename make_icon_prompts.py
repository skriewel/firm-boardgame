"""Writes icon_prompts.md: image-generator prompts for the game's symbols (sectors, tech, tokens, cost/income markers),
so the emoji glyphs on cards, PnP and in the browser game can later be replaced by drawn icons.

python make_icon_prompts.py

Design rule: every icon differs from the others in its group by silhouette AND colour, so it stays recognisable at
4-5 mm and for colour-blind players. Sector icons sit on the square orange plate, tech icons on the round blue plate
(the plates are drawn by the card code, the image is only the glyph).
"""
from pathlib import Path

HERE = Path(__file__).parent

STYLE = ("Single flat vector game icon, centred, filling about 80% of a square canvas. Bold simple silhouette, "
         "thick dark navy outline (#1f2a3a) of even width, flat colour fills with at most one lighter highlight shape, "
         "no gradients, no texture, no drop shadow, no background shape or circle behind the icon. "
         "Must stay instantly recognisable when printed 4 mm wide. Plain pure white background (#ffffff). "
         "Absolutely no text, no letters, no numbers, no logos, no watermark. Square format 1:1.")

# (group, file, emoji, name DE, name EN, meaning DE, motif EN)
ICONS = [
    ("Sparten (eckiges oranges Schild)", "sector-electricity", "⚡", "Strom", "Electricity", "Sparte Strom",
     "A single chunky zig-zag lightning bolt, pointing down to the lower left, bright yellow (#f5c400)."),
    ("Sparten (eckiges oranges Schild)", "sector-gas", "🔥", "Gas", "Gas", "Sparte Gas",
     "A single gas-burner flame shaped like a tall teardrop with two side tongues, vivid blue (#2b7de0) outer flame "
     "with a small light-cyan inner flame."),
    ("Sparten (eckiges oranges Schild)", "sector-water", "💧", "Wasser / Abwasser", "Water / wastewater",
     "Sparte Wasser/Abwasser",
     "A single plump water drop, turquoise (#19a7b5), with one small white highlight crescent and three short "
     "wavy water lines underneath."),
    ("Sparten (eckiges oranges Schild)", "sector-heat", "♨", "Fernwärme", "District heating", "Sparte Fernwärme",
     "A compact heating radiator seen from the front (four vertical ribs), deep red (#c62f3d), with three wavy "
     "heat lines rising above it."),
    ("Sparten (eckiges oranges Schild)", "sector-telecom", "📡", "Telekommunikation / Glasfaser",
     "Telecom / fibre", "Sparte Telko/Glasfaser",
     "A slim radio mast (a narrow lattice triangle) with two curved signal arcs on each side, plum purple (#8a3a7a)."),
    ("Technik (runder blauer Kreis)", "tech-gis", "🗺", "GIS / Karte", "GIS / map", "Technik GIS",
     "A folded paper map with three panels in fresh green (#3c9a4f) and a bold red map pin (#e03c31) stuck "
     "in the middle panel."),
    ("Technik (runder blauer Kreis)", "tech-business-app", "📊", "Fachanwendung", "Business application",
     "Technik Fachanwendung",
     "A small application window (rounded rectangle with a top bar of three dots) showing three rising bars, "
     "window frame violet (#6a4fc4), bars white."),
    ("Technik (runder blauer Kreis)", "tech-interfaces", "🔌", "Schnittstellen", "Interfaces",
     "Technik Schnittstellen",
     "Two plug connectors facing each other and almost touching, the left one with two prongs, the right one a "
     "socket, both orange (#e8772a), a short cable leaving each to the side."),
    ("Technik (runder blauer Kreis)", "tech-mobile", "📱", "Außendienst / Mobil", "Field service / mobile",
     "Technik Außendienst/Mobil",
     "An upright smartphone, body dark navy (#26324a), screen bright cyan (#3fc7e8) showing one simple white "
     "location pin."),
    ("Marker und Werte", "ticket", "🎫", "Ticket", "Ticket", "Support-Ticket (Minuspunkt am Ende)",
     "A single admission-style ticket stub tilted slightly, warm amber yellow (#f2a81d), with a notch on each "
     "short side and a dashed perforation line near one end; one small red alarm dot (#d9363e) in a corner."),
    ("Marker und Werte", "victory-point", "★", "Siegpunkt", "Victory point", "Siegpunkt",
     "A plump five-pointed star with softly rounded tips, rich gold (#e0a810), one lighter gold facet highlight."),
    ("Marker und Werte", "customizing", "🔧", "Customizing", "Customizing", "Customizing-Marker auf Verträgen",
     "A single open-end wrench lying diagonally from lower left to upper right, steel blue-grey (#7f8fa3) "
     "with a lighter highlight stripe."),
    ("Marker und Werte", "data-model-change", "🧬", "Datenmodelländerung", "Data-model change",
     "Datenmodelländerung (verdoppelt die Migration)",
     "A database cylinder (three stacked discs) in magenta (#b0307a) with a bold white circular two-arrow "
     "refresh symbol on its front."),
    ("Marker und Werte", "ship-cost", "⚙", "Entwicklungskosten", "Ship cost", "Kosten zum Entwickeln",
     "A single cog wheel with eight square teeth and a round hole, charcoal grey (#4b5563)."),
    ("Marker und Werte", "license-fee", "💰", "Lizenzgebühr", "License fee", "Karten beim Verkauf",
     "A tied money sack with a round belly, leaf green (#2e9a5a), the cord at the top in darker green, "
     "one gold coin leaning against it."),
    ("Marker und Werte", "maintenance", "🔁", "Wartung", "Maintenance", "Karten bei jedem Review",
     "Two curved arrows chasing each other in a closed circle, teal (#12857a)."),
    ("Marker und Werte", "hand", "✋", "Handkarten", "Hand cards", "Handkarten (= Geld)",
     "A fan of three playing cards held upright and slightly spread, card backs navy (#1f3864) with a thin white "
     "border, no hand visible."),
    ("Marker und Werte", "award", "🏆", "Auszeichnung", "Award", "Auszeichnung",
     "A classic two-handled trophy cup on a short square base, bronze-orange (#c27a2c) with a lighter highlight."),
]

INTRO = f"""# Icons — Prompts für den Bildgenerator

Erzeugt von `make_icon_prompts.py`. {len(ICONS)} Symbole, die bisher als Emoji auf Karten, im PnP und im Browser-Spiel stehen.

## Gestaltungsregeln

- **Unterscheidbar:** Innerhalb jeder Gruppe hat jedes Symbol eine **eigene Form und eine eigene Farbe**, auch für farbenblinde Spieler und bei 4–5 mm Druckgröße erkennbar.
- **Gas ist blau, Fernwärme rot:** Damit Flamme und Heizkörper nicht verwechselt werden. Siegpunkt (gold) und Auszeichnung (bronze) unterscheiden sich in Farbe und Form.
- **Nur das Symbol:** Schild bzw. Kreis (Sparte = eckig/orange, Technik = rund/blau) zeichnet der Kartencode wie bisher; das Bild enthält nur das Symbol auf weißem Grund.
- **Datenmodelländerung** wird zur Datenbank mit Kreispfeil statt DNA-Helix — klarer, was gemeint ist.

## So gehst du vor

1. Den Codeblock eines Symbols komplett in den Generator geben (Stil ist schon enthalten), Format **1:1**, z. B. 1024 × 1024 px.
2. Alle Symbole möglichst **in einer Sitzung** erzeugen, damit Strichstärke und Stil einheitlich bleiben. Gut ist auch, das erste gelungene Symbol als Stil-Referenz mitzugeben.
3. Ergebnis als PNG unter dem angegebenen Dateinamen in `icons_raster/` speichern. Weißen Hintergrund entfernen, Zuschneiden und Einbau übernimmt Claude.

Beim Auswählen prüfen: auf Daumennagelgröße verkleinert noch erkennbar? Kein Text, keine Zahl? Umriss überall gleich dick?

## Stil-Block (in jedem Prompt enthalten)

```
{STYLE}
```
"""


def main():
    out = [INTRO]
    group = None
    for g, slug, emo, de, en, meaning, motif in ICONS:
        if g != group:
            out += ["", f"## {g}", ""]
            group = g
        out += [f"### {emo} {de} / {en}", "", f"Datei: `{slug}.png` · Bedeutung: {meaning}", "",
                "```", f"{motif} {STYLE}", "```", ""]
    (HERE / "icon_prompts.md").write_text("\n".join(out), encoding="utf-8")
    print(f"wrote icon_prompts.md ({len(ICONS)} icons)")


if __name__ == "__main__":
    main()
