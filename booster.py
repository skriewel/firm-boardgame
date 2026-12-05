"""Card data for the mini expansion (booster pack) "Hotfix" — 14 extra cards, German + English.

Used by make_booster.py (print & play + rules), simulate.py (--booster) and export_web_data.py (browser game).
Every card only uses rules of the base game; target agreements and year mottos are the two optional modules
known from the expansion "Change Request" (the Hotfix rules repeat them, so Hotfix also works without it).
"""

NAME = "hotfix"
VERSION = "0.1"          # booster version H0.1 (for base game v0.11, Change Request E0.5)
TITLE = ("Ship It! — Hotfix", "Raus damit! — Hotfix")

# (EN name, DE name, EN condition, DE condition)
AWARDS = [
    ("Most Valuable Team", "Wertvollstes Team",
     "Highest team value: total printed hire cost of your employees (role card not counted).",
     "Höchster Teamwert: Summe der aufgedruckten Einstellungskosten deiner Mitarbeiter (ohne Rollenkarte)."),
    ("Fibre Pioneer", "Glasfaser-Pionier",
     "Most active contracts with 📡.",
     "Die meisten aktiven Verträge mit 📡."),
]

# (EN name, DE name, EN condition, DE condition, ★, key)
OBJECTIVES = [
    ("Valuable Team", "Wertvolles Team",
     "Team value at least 5 (total printed hire cost of your employees, role card not counted).",
     "Teamwert mindestens 5 (Summe der aufgedruckten Einstellungskosten deiner Mitarbeiter, ohne Rollenkarte).", 3, "teamval"),
    ("Fibre Offensive", "Glasfaser-Offensive",
     "At least 2 active contracts with 📡.",
     "Mindestens 2 aktive Verträge mit 📡.", 4, "fibre2"),
    ("Early Bird", "Früher Vogel",
     "At least 2 active contracts at the end of Q2. Reveal this card at the end of the Q2 Review if met.",
     "Mindestens 2 aktive Verträge am Ende von Q2. Erfüllt? Dann deckst du die Karte am Ende des Q2-Reviews auf.", 4, "early2"),
    ("Firefighting", "Feuerwehreinsatz",
     "You closed at least 2 🎫 during the game (tally sheet).",
     "Du hast im Spiel mindestens 2 🎫 geschlossen (Strichliste).", 4, "closed2"),
]

# (EN name, DE name, EN effect, DE effect)
EVENTS = [
    ("Budget Cut", "Budgetkürzung",
     'Each player with 6 or more cards in hand discards 2. ("Please save 10% by Friday.")',
     "Wer 6 oder mehr Handkarten hat, wirft 2 ab. („Bitte bis Freitag 10 % einsparen.“)"),
    ("Back from Parental Leave", "Zurück aus der Elternzeit",
     'This quarter, hiring costs 1 less (min. 0). ("What did I miss? Oh. Everything.")',
     "In diesem Quartal kostet Einstellen 1 weniger (min. 0). („Was hab ich verpasst? Ach so. Alles.“)"),
    ("Customer Advisory Board", "Kundenbeirat",
     "Each player with at least 1 active contract draws 1 card. (The customers want features. All of them. By Q3.)",
     "Wer mindestens 1 aktiven Vertrag hat, zieht 1 Karte. (Die Kunden wünschen sich Features. Alle. Bis Q3.)"),
    ("Feature Freeze", "Feature-Freeze",
     "This quarter, shipping costs +1. (Only bugfixes now. Officially.)",
     "In diesem Quartal kostet Entwickeln +1. (Ab jetzt nur noch Bugfixes. Offiziell.)"),
]

# (EN name, DE name, EN rule, DE rule, key)
MOTTOS = [
    ("Staffing Year", "Personaljahr", "Hiring costs 1 less (min. 0).", "Einstellen kostet 1 weniger (min. 0).", "hirecut"),
    ("Billing Year", "Abrechnungsjahr", "Booking billable hours draws 3 cards instead of 2.",
     "Abrechenbare Stunden bringen 3 Karten statt 2.", "billable3"),
    ("Customer Year", "Kundenjahr", "The market holds players + 3 contracts.", "Im Markt liegen Personenzahl + 3 Verträge.", "market3"),
    ("Year of Interfaces", "Jahr der Schnittstellen", "At game end, each active contract with 🔌 scores +1★.",
     "Bei Spielende bringt jeder aktive Vertrag mit 🔌 +1★.", "iface"),
]

OBJECTIVE_FLAVOR = ("Agreed in February. Nobody remembers in December.", "Im Februar vereinbart. Im Dezember erinnert sich keiner.")
CARD_COUNT = len(AWARDS) + len(OBJECTIVES) + len(EVENTS) + len(MOTTOS)
