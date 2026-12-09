"""Card data for the second expansion "Test Case" / "Testfall" (formerly "Hotfix 2") — two role cards, an award and 24 main-deck cards, German + English.

Used by make_booster2.py (print & play + rules), simulate.py (--hotfix2) and export_web_data.py (browser game).
The roles are shuffled into the role cards (base game, and Change Request if used). Like the expansion roles, each counts
as an existing employee type (Management = Sales, Training = Consultant), so the main deck stays untouched.
The 24 main-deck cards (employee on top, feature or module at the bottom) are shuffled into the main deck; the
employee types keep the base game's proportions (Standard Dev, Project Dev, Consultant, Sales, Support, Project Manager).
Balance: docs/design_notes.md, sections "Rolle Geschäftsführung", "Rolle Training" and "Hotfix 2: neue Hauptdeck-Karten" (Hotfix 2 = Testfall).
"""

NAME = "test-case"
VERSION = "0.4"          # T0.4 (for base game v0.11, Change Request E0.5, Hotfix H0.1)
TITLE = ("Ship It! — Test Case", "Raus damit! — Testfall")
PREFIX = "T"  # version prefix (T0.3) and card IDs (TR1, TA1, TM01 …)

# (EN, DE, counts as (employee type), sim/engine key, ability EN, ability DE, flavor EN, flavor DE)
ROLES = [
    ("Management", "Geschäftsführung", "Sales", "CEO",
     "Setup: draw 2 more awards and add 1 of them face up to this year's awards; put the other back. "
     "Game end: +1★ for each award you win (also when tied).",
     "Aufbau: Ziehe 2 weitere Auszeichnungen und lege 1 davon offen zu den Auszeichnungen dieses Jahres, die andere zurück. "
     "Spielende: +1★ für jede Auszeichnung, die du gewinnst (auch bei Gleichstand).",
     "Management sets the KPIs. And happens to meet them.",
     "Die Geschäftsführung legt die Kennzahlen fest. Und erfüllt sie zufällig selbst."),
    ("Training", "Training", "Consultant", "Training",
     "[Free] Once per quarter you may promote without spending an action. "
     "+1★ when you promote an employee with hire cost 0 or 1.",
     "[Free] Einmal pro Quartal darfst du befördern, ohne dafür eine Aktion auszugeben. "
     "+1★, wenn du einen Mitarbeiter mit Einstellungskosten 0 oder 1 beförderst.",
     "Juniors become seniors. By the third mandatory training at the latest.",
     "Aus Junioren werden Senioren. Spätestens nach der dritten Pflichtschulung."),
]

# (EN name, DE name, EN condition, DE condition)
AWARDS = [
    ("Year-End Closer", "Jahresendspurt",
     "Most ★ on your active contracts taken in Q4.",
     "Die meisten ★ auf deinen aktiven Verträgen, die du in Q4 abgeschlossen hast."),
]

CARD_COUNT = len(ROLES) + len(AWARDS)

# ---------------------------------------------------------------- main deck (24 cards, IDs TM01–TM24)
# Employee tops: (EN, DE, type, hire cost, [skill set per copy], ability EN, ability DE). No flavor on employees.
# Abilities are matched by the English name in simulate.py and web/engine.js.
EMPLOYEES = [
    # Standard Dev (5)
    ("Product Owner", "Product-Ownerin", "Standard Dev", 2, ["📊"],
     "When she ships a card for the roadmap (a market contract needs one of the card's icons more often than BIS has it): +1 card.",
     "Entwickelt sie eine Karte für die Roadmap (ein Vertrag im Markt verlangt eines der Symbole der Karte öfter, als BIS es hat): +1 Karte."),
    ("Software Architect", "Software-Architektin", "Standard Dev", 3, ["🗺🔌"],
     "If she ships a 🧬 card, you take no 🎫 for migration scripts when it is released.",
     "Entwickelt sie eine 🧬-Karte, nimmst du bei deren Release kein 🎫 für Migrationsskripte."),
    ("Head of Development", "Entwicklungsleiter", "Standard Dev", 3, ["📊"],
     "May also ship features with an icon that another of your Standard Devs has.",
     "Darf auch Features mit einem Symbol entwickeln, das ein anderer deiner Standardentwickler beherrscht."),
    ("UX Designer", "UX-Designerin", "Standard Dev", 2, ["📱"],
     "When she ships a feature with 📱: +1 card.",
     "Entwickelt sie ein Feature mit 📱: +1 Karte."),
    ("DevOps Engineer", "DevOps-Engineer", "Standard Dev", 2, ["🔌"],
     "'Merge Conflict' and 'Update During the Customer Demo' don't affect you.",
     "„Merge-Konflikt“ und „Update während der Kundendemo“ betreffen dich nicht."),
    # Project Dev (4 copies, different skills)
    ("Tech Lead", "Technischer Projektleiter", "Project Dev", 3, ["🗺🔌", "🔌📱", "📊🔌", "🗺📱"],
     "When he places a 🔧 in a sale: +1 card.",
     "Legt er beim Verkauf ein 🔧: +1 Karte."),
    # Consultant (4)
    ("Experienced Trainer", "Erfahrener Trainer", "Consultant", 2, ["📱"],
     "Billable hours with him: draw 3 cards instead of 2.",
     "Abrechenbare Stunden mit ihm: ziehe 3 statt 2 Karten."),
    ("Webinar Host", "Webinar-Moderatorin", "Consultant", 2, ["📊"],
     "Billable hours with her: draw 3 cards instead of 2; every other player draws 1.",
     "Abrechenbare Stunden mit ihr: ziehe 3 statt 2 Karten; alle anderen ziehen 1."),
    ("Change Manager", "Change-Managerin", "Consultant", 2, ["🗺📊"],
     "When she covers an icon in a sale: also remove 1 🔧 from one of your contracts.",
     "Deckt sie beim Verkauf ein Symbol ab: Entferne außerdem 1 🔧 von einem deiner Verträge."),
    ("E-Learning Author", "E-Learning-Autor", "Consultant", 1, ["📱"],
     "[Free] Exhaust: draw 1 card. Can't book billable hours.",
     "[Free] Erschöpfen: ziehe 1 Karte. Kann keine abrechenbaren Stunden buchen."),
    # Sales (4)
    ("Authorized Signatory", "Prokurist", "Sales", 3, [""],
     "When selling: +1 card. Game end: +2★ if you win at least 1 award (ties count).",
     "Beim Verkaufen: +1 Karte. Spielende: +2★, wenn du mindestens 1 Auszeichnung gewinnst (auch bei Gleichstand)."),
    ("In-House Counsel", "Hausjuristin", "Sales", 2, [""],
     "'Public tender', 'Committee' and 'Partner' don't apply to you.",
     "„Ausschreibung“, „Gremium“ und „Partnerbetrieb“ gelten für dich nicht."),
    ("Bid Manager", "Bid-Managerin", "Sales", 3, [""],
     "When selling: +1 card; for a 'Public tender' contract +2 cards and +1★ instead.",
     "Beim Verkaufen: +1 Karte; bei einem Vertrag mit „Ausschreibung“ stattdessen +2 Karten und +1★."),
    ("Partner Manager", "Partnermanager", "Sales", 2, [""],
     "When selling: +1 card. Your 'Partner' contracts pay +1 maintenance.",
     "Beim Verkaufen: +1 Karte. Deine Verträge mit „Partnerbetrieb“ zahlen +1 Wartung."),
    # Support (4)
    ("Test Manager", "Testmanagerin", "Support", 1, [""],
     "You take no 🎫 from data-model upgrades.",
     "Du nimmst bei Datenmodell-Upgrades kein 🎫."),
    ("Data Protection Officer", "Datenschutzbeauftragte", "Support", 2, [""],
     "Once per game, when an event is revealed: it doesn't affect you this quarter. Then turn her 180°.",
     "Einmal pro Partie, wenn ein Ereignis aufgedeckt wird: Es betrifft dich in diesem Quartal nicht. Dreh sie danach um 180°."),
    ("Release Manager", "Release-Managerin", "Support", 1, [""],
     "At the Service Release: if at least one of your cards is released, remove 1 🎫.",
     "Beim Service Release: Ist mindestens eine deiner Karten dabei, entferne 1 🎫."),
    ("Test Automation Engineer", "Testautomatisierer", "Support", 1, [""],
     "When he closes tickets: +1★ if you shipped this quarter.",
     "Schließt er Tickets: +1★, wenn du in diesem Quartal entwickelt hast."),
    # Project Manager (3)
    ("HR Officer", "Personalreferentin", "Project Manager", 2, [""],
     "Hiring and upgrading cost you 1 less (min. 0).",
     "Einstellen und Befördern kosten dich 1 weniger (min. 0)."),
    ("Head of Finance", "Kaufmännischer Leiter", "Project Manager", 3, [""],
     "In Q4 you may also pay migration with cards.",
     "In Q4 darfst du die Migration auch mit Karten bezahlen."),
    ("Controller", "Controllerin", "Project Manager", 2, [""],
     "Game end: 1★ per 2 cards in hand (instead of per 3).",
     "Spielende: 1★ je 2 Handkarten (statt je 3)."),
]

# Replacement role card (T0.4): with Testfall, this card replaces the base game's Project Development role card
# (base game v0.12: 2 🔧 + 1 🎫 per covered sector; here 3 🔧 and no 🎫). Same tuple as ROLES; key "Project Dev".
REPLACEMENT_ROLES = [
    ("Project Development", "Projektentwicklung", "Project Dev", "Project Dev",
     "Replaces the base game's Project Development. Your Project Devs may also cover a missing sector: 3 🔧 per sector. "
     "In data-model upgrades, your 🔧 count only once.",
     "Ersetzt die Projektentwicklung des Grundspiels. Deine Projektentwickler dürfen auch eine fehlende Sparte abdecken: "
     "je Sparte 3 🔧. Bei Datenmodell-Upgrades zählen deine 🔧 nur einfach.",
     "Just a small script… or three.", "Nur ein kleines Skript … oder drei."),
]
SECTOR_TOOLS = (3, 0)  # replacement role: 🔧 and 🎫 per covered sector (base game v0.12: 2 and 1)

# Bottom strips: (type, EN, DE, icons, ship cost, stars, data-model flag, flavor EN, flavor DE).
# Distribution close to the base game (66 bottoms: 9 modules, 46 one-icon and 11 two-icon features, 🔌19 📊17 📱17 🗺15,
# Ø ship cost 1.38, Ø ★1.80, 8× 🧬, 4× 0/0): here 3 modules, 17 + 4 features, 🔌7 📊6 📱6 🗺6, Ø 1.33 / ★1.79, 3× 🧬, 1× 0/0.
M, F = "Module", "Feature"
BOTTOMS = [
    (M, "Gas Module (H2-ready)", "Fachmodul Gas (H2-ready)", "🔥", 2, 3, False, "Hydrogen is coming. Says slide 3.", "Wasserstoff kommt. Laut Folie 3."),
    (M, "Cold Local Heating", "Kalte Nahwärme", "♨", 2, 3, False, "", ""),
    (M, "Fibre Module (FTTH)", "Fachmodul Glasfaser (FTTH)", "📡", 2, 3, False,
     "Fibre to the home. The home isn't connected yet.", "Fibre to the Home. Das Home ist noch nicht angeschlossen."),
    (F, "Digital Twin", "Digitaler Zwilling", "🔌🗺", 2, 2, False, "Twin of what, exactly?", "Zwilling von was eigentlich?"),
    (F, "Network Calculation", "Netzberechnung", "🗺📊", 2, 2, False, "", ""),
    (F, "Meter Solution", "Zählerlösung", "📊📱", 2, 2, False, "Meter reading by photo. Of the wrong meter.", "Zählerablesung per Foto. Vom falschen Zähler."),
    (F, "Mobile Measurement", "Mobiles Aufmaß", "📱🗺", 2, 2, False,
     "Accurate to the centimetre. Give or take a metre.", "Auf den Zentimeter genau. Plus/minus ein Meter."),
    (F, "Tree Register", "Baumkataster", "🗺", 1, 2, True,
     "Now with 3 trees. The rest are still in the shapefile.", "Jetzt mit 3 Bäumen. Der Rest ist noch im Shapefile."),
    (F, "Aerial Imagery", "Luftbild-Hintergrund", "🗺", 1, 1, False,
     "From 2009. The new housing estate is still a field.", "Stand 2009. Das Neubaugebiet ist noch ein Acker."),
    (F, "Sketch Tool", "Skizzenfunktion", "🗺", 1, 1, False, "Stick figures, now georeferenced.", "Strichmännchen jetzt georeferenziert."),
    (F, "Fixed Asset Accounting", "Anlagenbuchhaltung", "📊", 1, 3, True,
     "The hydrant is fully depreciated. It's still standing.", "Der Hydrant ist abgeschrieben. Er steht noch."),
    (F, "PDF Export", "PDF-Export", "📊", 0, 0, False, "Gets printed and scanned back in.", "Wird ausgedruckt und wieder eingescannt."),
    (F, "Time Tracking", "Zeiterfassung", "📊", 1, 1, False,
     "Hours to the minute, please. Rounded to half days.", "Stunden bitte minutengenau. Gerundet auf halbe Tage."),
    (F, "Audit Log", "Audit-Log", "📊", 1, 1, False, "", ""),
    (F, "Defect Capture", "Mängelerfassung", "📱", 1, 1, False, "First defect recorded: the app.", "Erster erfasster Mangel: die App."),
    (F, "Hydrant Inspection", "Hydrantenprüfung", "📱", 1, 2, False, "Hydrant found. Under the car park.", "Hydrant gefunden. Unter dem Parkplatz."),
    (F, "Voice Notes", "Sprachnotizen", "📱", 0, 1, False, "Mostly wind noise.", "Hauptsächlich Windgeräusche."),
    (F, "On-Call App", "Bereitschafts-App", "📱", 1, 2, False, "Rings reliably. At night.", "Klingelt zuverlässig. Nachts."),
    (F, "Multi-Tenancy", "Mandantenfähigkeit", "🔌", 2, 3, True, "Now supports up to 1 tenant.", "Jetzt mit bis zu 1 Mandanten."),
    (F, "License Server", "Lizenzserver", "🔌", 2, 2, False, "Licence expired. The licence server's.", "Lizenz abgelaufen. Die vom Lizenzserver."),
    (F, "Interface Monitoring", "Schnittstellen-Monitoring", "🔌", 1, 2, False,
     "400 alert emails a day. Filtered into 'Later'.", "400 Warnmails am Tag. Landen im Ordner „Später“."),
    (F, "Smart Meter Gateway", "Smart-Meter-Gateway", "🔌", 2, 2, False, "Very secure. Mostly against data.", "Sehr sicher. Vor allem vor Daten."),
    (F, "Permission Management", "Rechteverwaltung", "🔌", 1, 1, False,
     "Everyone has admin rights. Temporarily.", "Alle haben Admin-Rechte. Vorübergehend."),
    (F, "API Gateway", "API-Gateway", "🔌", 1, 1, False, "One gate for every interface. Mostly closed.", "Ein Tor für alle Schnittstellen. Meistens zu."),
]
SEED = 2  # pairing of employee tops and bottom strips; change to reshuffle


def main_cards():
    """The 24 main-deck cards as dicts (same pairing for print, simulator and browser game)."""
    import random
    tops = [(en, de, role, cost, s, ab, ab_de) for en, de, role, cost, skills, ab, ab_de in EMPLOYEES for s in skills]
    bots = BOTTOMS[:]
    random.Random(SEED).shuffle(bots)
    assert len(tops) == len(bots) == 24
    return [dict(id=f"TM{i:02d}", name=t[0], nameDe=t[1], role=t[2], cost=t[3], skills=t[4], ability=t[5], abilityDe=t[6],
                 btype=b[0], bname=b[1], bnameDe=b[2], bicons=b[3], ship=b[4], stars=b[5], dm=b[6], flavor=b[7], flavorDe=b[8])
            for i, (t, b) in enumerate(zip(tops, bots), 1)]


CARD_COUNT = len(ROLES) + len(REPLACEMENT_ROLES) + len(AWARDS) + 24
