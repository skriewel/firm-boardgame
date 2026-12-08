"""Card data for the second mini expansion "Hotfix 2" — two role cards and an award, German + English.

Used by make_booster2.py (print & play + rules), simulate.py (--hotfix2) and export_web_data.py (browser game).
The roles are shuffled into the role cards (base game, and Change Request if used). Like the expansion roles, each counts
as an existing employee type (Management = Sales, Training = Consultant), so the main deck stays untouched.
Balance: docs/design_notes.md, sections "Rolle Geschäftsführung" and "Rolle Training".
"""

NAME = "hotfix-2"
VERSION = "0.2"          # H2-0.2 (for base game v0.11, Change Request E0.5, Hotfix H0.1)
TITLE = ("Ship It! — Hotfix 2", "Raus damit! — Hotfix 2")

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

# ---------------------------------------------------------------- main deck (draft H0.3, test only)
# 12 extra main-deck cards, one employee per new role (counts as its employee type). Copies per type are proportional
# to the base deck (Standard Dev 15, Project Dev 13, Consultant 10, Sales 11, Support 11, Project Manager 6 of 66):
# 3/2/2/2/2/1 -> 78 cards keep the role ratio within ±0.5 percentage points. Same layout as build_cards.EMPLOYEES.
EMPLOYEES = [
    ("Product Owner", "Product-Ownerin", "Standard Dev", 2, ["🗺", "📊", "📱"],
     "When she ships a card that delivers the roadmap (a market contract needs one of its icons more often than BIS has it): +1 card."),
    ("Tech Lead", "Technischer Projektleiter", "Project Dev", 3, ["🗺🔌", "🔌📱"],
     "If he places a 🔧 when selling: +1 card project payout."),
    ("Experienced Trainer", "Erfahrener Trainer", "Consultant", 2, ["📊", "📱"],
     "Billable hours with him: draw 3 cards instead of 2 (training day at the customer's)."),
    ("Authorized Signatory", "Prokurist", "Sales", 3, ["", ""],
     "When selling: +1 card. Game end: +2★ if you win at least 1 award (also when tied)."),
    ("Test Manager", "Testmanagerin", "Support", 1, ["", ""],
     "You take no 🎫 from data-model upgrades (she tested the migration scripts)."),
    ("HR Officer", "Personalreferentin", "Project Manager", 2, [""],
     "Hiring and upgrading cost you 1 less (min. 0)."),
]
# Bottoms scaled from the base deck (9 modules, 46 one-icon and 11 two-icon features; 🔌19 📊17 📱17 🗺15;
# avg ship cost 1.38, avg ★1.80, 8 🧬): 1 module, 9 one-icon, 2 two-icon; 🔌4 📊3 📱3 🗺3; cost 1.33, ★1.83, 1 🧬.
# (type, EN, DE, icons, ship cost, stars, data-model flag, flavor EN, flavor DE)
BOTTOMS = [
    ("Module", "Gas Module (H2-ready)", "Fachmodul Gas (H2-ready)", "🔥", 2, 3, False,
     "Hydrogen is coming. Says slide 3.", "Wasserstoff kommt. Laut Folie 3."),
    ("Feature", "Multi-Tenancy", "Mandantenfähigkeit", "🔌", 2, 3, True,
     "Now supports up to 1 tenant.", "Jetzt mit bis zu 1 Mandanten."),
    ("Feature", "Meter Solution", "Zählerlösung", "📊📱", 2, 2, False,
     "Meter reading by photo. Of the wrong meter.", "Zählerablesung per Foto. Vom falschen Zähler."),
    ("Feature", "Digital Twin", "Digitaler Zwilling", "🔌🗺", 2, 2, False,
     "Twin of what, exactly?", "Zwilling von was eigentlich?"),
    ("Feature", "License Server", "Lizenzserver", "🔌", 2, 2, False,
     "Licence expired. The licence server's.", "Lizenz abgelaufen. Die vom Lizenzserver."),
    ("Feature", "Print Template Designer", "Druckvorlagen-Designer", "🗺", 1, 2, False,
     "Logo bigger, please.", "Logo bitte größer."),
    ("Feature", "KPI Cockpit", "Kennzahlen-Cockpit", "📊", 1, 2, False,
     "All green. Configured that way.", "Alles grün. So eingestellt."),
    ("Feature", "Interface Monitoring", "Schnittstellen-Monitoring", "🔌", 1, 2, False,
     "400 alert emails a day. Filtered into a folder.", "400 Warnmails am Tag. Landen im Ordner „Später“."),
    ("Feature", "Sketch Tool", "Skizzenfunktion", "🗺", 1, 1, False,
     "", ""),
    ("Feature", "Time Tracking", "Zeiterfassung", "📊", 1, 1, False,
     "", ""),
    ("Feature", "Defect Capture", "Mängelerfassung", "📱", 1, 1, False,
     "", ""),
    ("Feature", "Training Mode", "Schulungsmodus", "📱", 0, 1, False,
     "Like production, minus the consequences.", "Wie Produktion, nur ohne Folgen."),
]
SEED = 7  # pairing of the extra tops and bottoms
