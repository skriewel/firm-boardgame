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
