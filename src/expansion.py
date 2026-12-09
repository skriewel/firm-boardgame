"""Expansion 'Raus damit! — Change Request' (Neue Kolleg:innen, neue Kunden; draft E0.4, for base rules v0.10): card data (balance-tested with simulate.py --exp).

Design rule: no new rules, only more variety. New roles count as an existing employee type,
so the main deck (and its role ratio) stays untouched. Everything a card does is printed on it.

Tuples carry EN and DE text side by side, so the PnP / rules generators can use either language.
"""

# ---------------------------------------------------------------- roles
# (EN, DE, counts as (employee type), sim key, ability EN, ability DE, flavor EN, flavor DE)
EXP_ROLES = [
    ("QA / Testing", "QS / Test", "Support", "QA",
     "[Action] Exhaust your role card: test a pending card or a contract with 🔧 of another player. They take 1 🎫, you gain 1★ (\"Bug found\").",
     "[Action] Erschöpfe deine Rollenkarte: Teste eine ausstehende Karte oder einen Vertrag mit 🔧 einer anderen Person. Sie nimmt 1 🎫, du nimmst dir 1★ („Bug gefunden“).",
     "Works on my machine is not a test result.", "„Läuft bei mir“ ist kein Testergebnis."),
    ("Technical Project Lead", "Technische Projektleitung", "Project Dev", "TPL",
     "When selling, each Project Dev you use covers 1 additional tech icon without an extra 🔧. At migration, your 🔧 cost at most 4 in total (2 players: 6).",
     "Beim Verkauf deckt jeder Projektentwickler, den du einsetzt, 1 zusätzliches Technik-Symbol ab, ohne zusätzliches 🔧. Bei der Migration kosten dich deine 🔧 insgesamt höchstens 4 (zu zweit: 6).",
     "Let me quickly sort that out with the customer.", "Das kläre ich kurz mit dem Kunden."),
    ("Administration", "Verwaltung", "Project Manager", "Admin",
     "Hiring and upgrading cost you 1 less (min. 0). Hand limit 9 instead of 7. Game end: 1★ per 2 cards in hand (instead of per 3).",
     "Einstellen und Befördern kosten dich 1 weniger (min. 0). Handlimit 9 statt 7. Spielende: 1★ je 2 Handkarten (statt je 3).",
     "Please book your hours by Friday.", "Bitte Stunden bis Freitag buchen."),
    ("Product Management", "Produktmanagement", "Standard Dev", "ProdMgmt",
     "When you ship a card with an icon that a contract in the market requires more often than the product provides it: +1★ (\"Roadmap delivered\").",
     "Wenn du eine Karte mit einem Symbol entwickelst, von dem ein Vertrag im Markt mehr verlangt, als das Produkt hat: +1★ („Roadmap erfüllt“).",
     "It's on the roadmap. Since 2019.", "Steht auf der Roadmap. Seit 2019."),
]

# ---------------------------------------------------------------- customers
# Same layout as build_cards.CUSTOMERS:
# (EN, DE, type, sectors, tech, license fee, project payout per 🔧, maintenance, stars, keywords)
EXP_CUSTOMER_TYPES = {"Engineering firm": "Ingenieurbüro", "IT service provider": "IT-Dienstleister"}
EXP_CUSTOMERS = [
    ("Engineering Firm Oak & Partners", "Ingenieurbüro Eiche & Partner", "Engineering firm", "", "🗺📱", 1, 2, 1, 3,
     "Tree assessment"),
    ("Surveyors Plumb & Sons", "Vermessung Lot & Söhne", "Engineering firm", "📡", "🗺🔌📱", 2, 2, 1, 5, ""),
    ("Planning Office Criss & Cross", "Planungsbüro Kreuz & Quer", "Engineering firm", "", "🗺📊", 1, 2, 1, 2, ""),
    ("Municipal IT Service Provider", "Kommunaler IT-Dienstleister", "IT service provider", "⚡💧", "📊🔌🔌", 3, 2, 3, 5,
     "Partner"),
    ("Systems House Grid & Works", "Systemhaus Netz & Werk", "IT service provider", "⚡📡", "🗺🔌🔌", 2, 2, 3, 5, "Partner"),
    ("Municipal Utility Posemuckel", "Stadtwerke Posemuckel", "Small municipal utility", "⚡💧", "🗺📊📱", 2, 2, 1, 4,
     "Pilot customer"),
    ("Municipal Utility Dingenskirchen", "Stadtwerke Dingenskirchen", "Small municipal utility", "🔥♨", "🗺📊📱", 0, 4, 1, 5,
     "Customer since 1998"),
    ("Grid Company Centre (freshly spun off)", "Netzgesellschaft Mitte (frisch ausgegründet)", "Regional supplier", "⚡🔥", "🗺📊🔌",
     3, 3, 1, 5, "Like the old system"),
    ("Heat Transition Cooperative", "Wärmewende eG", "Regional supplier", "♨", "🗺📊", 1, 3, 1, 4, "Funding deadline"),
    ("Municipal Data Centre South", "Kommunales Rechenzentrum Süd", "IT service provider", "💧♨", "🔌🔌📱", 2, 2, 3, 5, "Partner"),
]
EXP_KEYWORDS = {  # card text, EN / DE
    "Tree assessment": ("Tree assessment: identifies hazard trees near power lines (see event 'Autumn Storm').",
                        "Baumbewertung: findet Gefahrenbäume an Leitungen (siehe Ereignis „Herbststurm“)."),
    "Partner": ("Partner: runs BIS for its own customers. At every Service Release, take 1 🎫.",
                "Partnerbetrieb: betreut BIS bei eigenen Kunden. Bei jedem Service Release nimmst du 1 🎫."),
    "Pilot customer": ("Pilot customer: when selling, pending cards count as released.",
                       "Pilotkunde: Beim Verkauf zählen ausstehende Karten als veröffentlicht."),
    "Customer since 1998": ("Customer since 1998: no license fee, but projects pay double.",
                            "Bestandskunde seit 1998: keine Lizenzgebühr, aber Projekte zahlen doppelt."),
}

# ---------------------------------------------------------------- events
# (EN, DE, effect EN, effect DE)
EXP_EVENTS = [
    ("Municipal Heat Planning", "Kommunale Wärmeplanung",
     "♨ contracts taken this quarter: project payout +2.",
     "In diesem Quartal genommene ♨-Verträge: Projekterlös +2."),
    ("Skills Shortage", "Fachkräftemangel",
     "This quarter, hiring and upgrading cost +1.",
     "In diesem Quartal kosten Einstellen und Befördern +1."),
    ("Release Postponed", "Release verschoben",
     "No Service Release this quarter: pending cards stay pending, no migration.",
     "In diesem Quartal gibt es kein Service Release: Ausstehende Karten bleiben quer, keine Migration."),
    ("Penetration Test", "Pentest",
     "Each player with a 🔌 contract takes 1 🎫, unless 'Single Sign-On' is released.",
     "Wer einen 🔌-Vertrag hat, nimmt 1 🎫, außer „Single Sign-On“ ist veröffentlicht."),
    ("License Audit", "Lizenzaudit",
     "The player(s) with the most contracts discard 2 cards.",
     "Wer die meisten Verträge hat, wirft 2 Karten ab."),
    ("Christmas Party", "Weihnachtsfeier",
     "Each player removes 1 🎫. (Scheduling took until March.)",
     "Alle entfernen 1 🎫. (Die Terminfindung hat bis März gedauert.)"),
    ("Autumn Storm", "Herbststurm",
     "The tree is on the overhead line. Each player with a ⚡ or 📡 contract takes 1 🎫 — unless they have a Tree assessment contract: then they gain 1★ instead (\"Told you so\").",
     "Der Baum liegt auf der Freileitung. Wer einen ⚡- oder 📡-Vertrag hat, nimmt 1 🎫 — außer er hat einen Vertrag mit Baumbewertung: dann stattdessen 1★ („Hab ich doch gesagt“)."),
    ("New Org Chart", "Neues Organigramm",
     "Mandatory workshop: each player discards 1 card. Nothing else changes.",
     "Pflicht-Workshop: Alle werfen 1 Karte ab. Sonst ändert sich nichts."),
    ("Intern Deletes the Test Database", "Praktikant löscht die Testdatenbank",
     "The most recently released card becomes pending again (turn it sideways).",
     "Die zuletzt veröffentlichte Karte ist wieder ausstehend (quer drehen)."),
    ("Hackathon", "Hackathon",
     "This quarter, everyone may ship one card for free (ship cost 0).",
     "In diesem Quartal darf jede Person einmal kostenlos entwickeln (Entwicklungskosten 0)."),
    ("User Conference", "Anwendertreffen",
     "Reveal 2 extra contracts into the market this quarter. (The buffet was great. The roadmap slides less so.)",
     "Deckt in diesem Quartal 2 zusätzliche Verträge im Markt auf. (Das Buffet war super. Die Roadmap-Folien eher nicht.)"),
]

# ---------------------------------------------------------------- awards
# (EN, DE, condition EN, condition DE)
EXP_AWARDS = [
    ("Release Hero", "Release-Held", "Most repository cards with ship cost 2+.", "Die meisten Repository-Karten mit Entwicklungskosten 2+."),
    ("Field Service Pro", "Außendienst-Profi", "Most 📱 required by your contracts.", "Die meisten 📱, die deine Verträge verlangen."),
    ("Key Account Hero", "Großkundenbetreuer", "Most contracts with ★6 or more.", "Die meisten Verträge mit ★6 oder mehr."),
    ("License Champion", "Lizenzkönig", "Highest total license fee of your contracts.", "Die höchste Summe an Lizenzgebühren deiner Verträge."),
    ("Customer Variety", "Kundenvielfalt", "Most different customer types.", "Verträge mit den meisten verschiedenen Kundentypen."),
    ("Maintenance Champion", "Wartungsweltmeister", "Highest total maintenance of your contracts.",
     "Die höchste Summe an Wartung deiner Verträge."),
    ("Lean Organisation", "Schlanke Organisation", "Fewest employees (you need at least 1 contract).",
     "Die wenigsten Mitarbeiter (du brauchst mindestens 1 Vertrag)."),
]

# ---------------------------------------------------------------- objectives (optional module)
# (EN, DE, condition EN, condition DE, stars, sim key)
OBJECTIVES = [
    ("Municipal Caretaker", "Stadtwerke-Kümmerer", "At least 2 small municipal utility contracts.",
     "Mindestens 2 Verträge mit kleinen Stadtwerken.", 3, "muni2"),
    ("Release Cadence", "Release-Takt", "At least 4 cards in your repository.",
     "Mindestens 4 Karten im Repository.", 3, "repo4"),
    ("Ticket Discipline", "Ticket-Disziplin", "At most 1 🎫.", "Höchstens 1 🎫.", 4, "tix1"),
    ("Sector Spread", "Spartenvielfalt", "Contracts in at least 4 different sectors.",
     "Verträge in mindestens 4 verschiedenen Sparten.", 4, "sect4"),
    ("Innovation Driver", "Innovationstreiber", "At least 2 🧬 cards in your repository.",
     "Mindestens 2 🧬-Karten im Repository.", 4, "dm2"),
    ("Full Team", "Volle Mannschaft", "At least 3 employees in your team.", "Mindestens 3 Mitarbeiter im Team.", 3, "team3"),
    ("Big Fish", "Dicker Fisch", "At least 1 contract with ★7 or more.", "Mindestens 1 Vertrag mit ★7 oder mehr.", 3, "big1"),
    ("Interface Champion", "Schnittstellen-Champion", "Your contracts require at least 4 🔌.",
     "Deine Verträge verlangen mindestens 4 🔌.", 4, "if4"),
    ("Field Force", "Außendienst-Offensive", "Your contracts require at least 3 📱.",
     "Deine Verträge verlangen mindestens 3 📱.", 4, "mob3"),
    ("Module Owner", "Fachmodul-Verantwortung", "At least 2 modules in your repository.",
     "Mindestens 2 Module im Repository.", 3, "mod2"),
    ("Broad Customer Base", "Breite Kundenbasis", "Contracts with at least 4 different customer types.",
     "Verträge mit mindestens 4 verschiedenen Kundentypen.", 4, "types4"),
    ("Project Business", "Projektgeschäft", "At least 3 🔧 on your contracts.", "Mindestens 3 🔧 auf deinen Verträgen.", 4, "tools3"),
    ("Recurring Revenue", "Wiederkehrende Umsätze", "Your contracts pay at least 6 maintenance in total.",
     "Deine Verträge zahlen zusammen mindestens 6 Wartung.", 3, "maint6"),
]
OBJECTIVE_FLAVOR = ("Agreed in February. Nobody remembers in December.", "Im Februar vereinbart. Im Dezember erinnert sich keiner.")

# ---------------------------------------------------------------- year mottos (optional module)
# (EN, DE, rule EN, rule DE, sim key)
MOTTOS = [
    ("Year of the Cloud", "Jahr der Cloud", "BIS Core also provides 🔌.", "Der BIS-Kern liefert zusätzlich 🔌.", "cloud"),
    ("New Management", "Neue Geschäftsführung", "Reveal 4 awards instead of 3.", "Deckt 4 Auszeichnungen statt 3 auf.", "awards4"),
    ("Austerity Year", "Sparjahr", "Hand limit 5 instead of 7.", "Handlimit 5 statt 7.", "hand5"),
    ("Growth Year", "Wachstumsjahr", "Everyone starts with 7 cards instead of 5.", "Alle starten mit 7 statt 5 Karten.", "start7"),
    ("Agile Transformation", "Agile Transformation", "In Q1, everyone has 1 extra action.", "In Q1 haben alle 1 Aktion mehr.", "q1action"),
    ("Certification Year", "Zertifizierungsjahr", "At game end, each 🎫 costs 2★ instead of 1★.", "Bei Spielende kostet jedes 🎫 2★ statt 1★.", "tix2"),
    ("Year of the Heat Transition", "Jahr der Wärmewende", "At game end, each ♨ contract scores +1★.",
     "Bei Spielende bringt jeder ♨-Vertrag +1★.", "heat"),
]
