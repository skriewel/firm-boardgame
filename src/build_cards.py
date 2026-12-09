"""Builds cards_v<VERSION>.xlsx for 'Ship It! / Raus damit!' — the card list is the source of truth here.

Run:  python build_cards.py
"""
import random
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

VERSION = "0.12"
from paths import DOCS

OUT = str(DOCS / f"cards_v{VERSION}.xlsx")
SEED = 42  # pairing of employee tops and feature bottoms; change to reshuffle

# ---------------------------------------------------------------- main deck: employee tops
# (EN, DE, role, hire cost, [skill sets per copy], ability)
EMPLOYEES = [
    # Standard Dev (15)
    ("Junior Developer", "Junior-Entwickler", "Standard Dev", 1, ["🗺", "📊", "🔌", "📱"], ""),
    ("Senior Developer", "Senior-Entwickler", "Standard Dev", 3, ["🗺📊", "🔌📱", "🗺🔌", "📊📱"], ""),
    ("Data Model Architect", "Datenmodell-Architektin", "Standard Dev", 3, ["🗺📊", "📊🔌"],
     "Shipping 🧬 cards costs 0."),
    ("The Colleague Who Understands the Old Data Model", "Der Kollege, der das alte Datenmodell versteht",
     "Standard Dev", 4, ["🗺📊🔌📱"], "Cannot be poached. You take no 🎫 from data-model upgrades."),
    ("Working Student", "Werkstudent", "Standard Dev", 0, ["📱", "🗺"], "Discard after use (semester ends)."),
    ("App Developer", "App-Entwicklerin", "Standard Dev", 2, ["📱", "📱"], "Ship 📱 cards for 1 less."),
    # Project Dev (13)
    ("Project Developer", "Projektentwickler", "Project Dev", 2, ["🗺", "📊", "🔌", "📱", "🔌"], ""),
    ("Interface Specialist", "Schnittstellenspezialistin", "Project Dev", 3, ["🔌", "🔌", "🔌"],
     "Covers up to 2 🔌 (1 🔧 each)."),
    ("Script Wizard", "Skriptzauberer", "Project Dev", 2, ["🗺📊🔌📱", "🗺📊🔌📱"],
     "Covers any tech icon, but take 1 🎫 (quick & dirty)."),
    ("GIS Apprentice", "Azubi Geoinformatik", "Project Dev", 1, ["🗺", "🗺"], ""),
    ("After-Hours Hotfixer", "Der Feierabend-Hotfixer", "Project Dev", 3, ["🔌📱"],
     "[Free] Can be used twice per quarter."),
    # Consultant (10)
    ("Consultant", "Berater", "Consultant", 2, ["🗺", "📊", "📱", "📊"], ""),
    ("Senior Consultant", "Senior-Beraterin", "Consultant", 3, ["🗺📊", "📊📱", "🗺📱"], ""),
    ("Field Service Consultant", "Außendienst-Berater", "Consultant", 2, ["📱", "📱"],
     "+1 card when covering 📱."),
    ("Industry Expert", "Branchenkennerin", "Consultant", 4, ["🗺📊📱"],
     "May also cover 1 missing sector icon."),
    # Sales (11)
    ("Sales Rep", "Vertriebler", "Sales", 2, ["", "", "", "", ""], "When selling: +2 cards."),
    ("Key Account Manager", "Key-Account-Managerin", "Sales", 3, ["", "", ""],
     "When selling: +1 card; +1★ if contract has ★4+."),
    ("Trade Fair Booth Hero", "Messestand-Held", "Sales", 1, ["", ""],
     "[Action] Look at top 3 customer cards, add 1 to the market."),
    ("Pre-Sales Demo Magician", "Pre-Sales-Demozauberer", "Sales", 3, [""],
     "When selling: pending cards count as released."),
    # Support (11)
    ("Support Agent", "Support-Mitarbeiter", "Support", 0, ["", "", "", "", ""], ""),
    ("2nd-Level Support", "2nd-Level-Support", "Support", 1, ["", "", ""], ""),
    ("Hotline Hero", "Hotline-Heldin", "Support", 1, ["", ""],
     "Close 1 🎫 of any player; +1★ if not yours."),
    ("The Person Who Still Has the Confluence Password", "Die Person, die noch das Confluence-Passwort hat",
     "Support", 2, [""], "[Action] Look at top 3 main-deck cards, take 1."),
    # Project Manager (6)
    ("Project Manager", "Projektleiter", "Project Manager", 2, ["", "", "", ""],
     "[Free] Exhaust: ready another of your employees."),
    ("Scrum Master", "Scrum Master", "Project Manager", 1, [""],
     "[Free] Exhaust: ready another employee (not a PM)."),
    ("Gantt Artist", "Gantt-Künstlerin", "Project Manager", 3, [""],
     "At migration: ignore up to 2 of your 🔧."),
]

# 🎫 a Support employee removes with the action "Close tickets" (printed in its standard-action line); default 1.
# Must match closeAmount() in web/engine.js and close_amount() in simulate.py.
CLOSE = {"2nd-Level Support": 2}

# ---------------------------------------------------------------- main deck: bottom strips
# (type, EN, DE, icons, ship cost, stars, data-model flag, flavor)
M, F = "Module", "Feature"
BOTTOMS = [
    (M, "Gas Module", "Fachmodul Gas", "🔥", 2, 3, False, ""),
    (M, "Gas Module", "Fachmodul Gas", "🔥", 2, 3, False, ""),
    (M, "Gas Module", "Fachmodul Gas", "🔥", 2, 3, False, ""),
    (M, "District Heating Module", "Fachmodul Fernwärme", "♨", 2, 3, False, ""),
    (M, "District Heating Module", "Fachmodul Fernwärme", "♨", 2, 3, False, ""),
    (M, "District Heating Module", "Fachmodul Fernwärme", "♨", 2, 3, False, ""),
    (M, "Fibre Module", "Fachmodul Glasfaser", "📡", 2, 3, False, ""),
    (M, "Fibre Module", "Fachmodul Glasfaser", "📡", 2, 3, False, ""),
    (M, "5G Rollout", "5G-Ausbau", "📡", 2, 2, False, "Coverage map not included."),
    (F, "Smart Grid", "Smart Grid", "🔌📊", 2, 2, False, "Electricity, but smarter. Allegedly."),
    # GIS
    (F, "Plotting in A0", "Plotten in A0", "🗺", 0, 1, False, "The plotter is out of cyan."),
    (F, "Layer Manager", "Ebenenverwaltung", "🗺", 1, 1, False, ""),
    (F, "Coordinate Transformation", "Koordinatentransformation", "🗺", 1, 2, False, "Now only 0 km off."),
    (F, "Digitizing Paper Plans from 1973", "Papierpläne von 1973 digitalisieren", "🗺", 2, 2, False,
     "Coffee stain is now a valve."),
    (F, "3D View", "3D-Ansicht", "🗺", 2, 2, False, "Nobody uses it. Sales loves it."),
    (F, "Network Tracing", "Netzverfolgung", "🗺", 1, 2, False, ""),
    (F, "Web Map Viewer", "Web-Auskunft", "🗺", 1, 1, False, ""),
    (F, "Line Information Portal", "Leitungsauskunft", "🗺📱", 2, 2, False, "For excavator drivers. Ideally before digging."),
    (F, "Schematic Plans", "Schemapläne", "🗺", 1, 1, False, ""),
    (F, "New Symbol Catalog", "Neuer Symbolkatalog", "🗺", 1, 3, True, "The hydrant is now blue. Everywhere."),
    (F, "Topology Check", "Topologieprüfung", "🗺", 2, 3, True, "Found 40,000 errors. In the demo data."),
    (F, "Dark Mode for Maps", "Dark Mode für Karten", "🗺", 0, 0, False, ""),
    # Business
    (F, "Excel Export", "Excel-Export", "📊", 0, 0, False, "Most requested feature since 1998."),
    (F, "Maintenance Planning", "Instandhaltungsplanung", "📊", 1, 2, False, ""),
    (F, "Reporting Dashboard", "Reporting-Dashboard", "📊", 1, 1, False, "Exported to Excel daily."),
    (F, "House Connection Process", "Hausanschlussprozess", "📊🗺", 2, 2, False, ""),
    (F, "Cost Center Accounting", "Kostenstellenrechnung", "📊", 1, 1, False, ""),
    (F, "Regulatory Report", "Regulierungsbericht", "📊", 1, 2, False, "Format changes yearly."),
    (F, "Contract Management", "Vertragsverwaltung", "📊", 1, 1, False, ""),
    (F, "Workflow Engine", "Workflow-Engine", "📊", 2, 2, False, ""),
    (F, "Excel Import", "Excel-Import", "📊", 1, 1, False, "Now with 37 new error messages."),
    (F, "New Asset Data Model", "Neues Betriebsmittel-Datenmodell", "📊", 2, 3, True, ""),
    (F, "Historization", "Historisierung", "📊", 1, 3, True, "What was the network like in 2011? Now you know."),
    (F, "AI-Powered (actually an IF)", "KI-gestützt (eigentlich ein IF)", "📊", 1, 2, False, ""),
    # Interfaces
    (F, "ERP Interface", "ERP-Schnittstelle", "🔌", 1, 2, False, ""),
    (F, "REST API", "REST-API", "🔌", 1, 1, False, ""),
    (F, "Shapefile via Email", "Shapefile per E-Mail", "🔌", 0, 0, False, "Attachment too large."),
    (F, "Interface to the Other System", "Schnittstelle zum anderen System", "🔌", 1, 1, False, ""),
    (F, "Single Sign-On", "Single Sign-On", "🔌", 1, 1, False, ""),
    (F, "CSV Import Wizard", "CSV-Import-Assistent", "🔌", 1, 1, False, "Semicolon or comma? Yes."),
    (F, "Billing Interface", "Abrechnungsschnittstelle", "🔌📊", 2, 2, False, ""),
    (F, "Control System Link", "Leitsystem-Anbindung", "🔌", 2, 2, False, ""),
    (F, "Customer Portal", "Kundenportal", "🔌📊", 2, 2, False, ""),
    (F, "Interface to the Interface", "Schnittstelle zur Schnittstelle", "🔌🔌", 2, 2, False, ""),
    (F, "Webhook", "Webhook", "🔌", 1, 1, False, "Nobody knows who calls it."),
    (F, "Standard Exchange Format", "Standard-Austauschformat", "🔌", 2, 3, True, "Version 2 of the standard. Customers use version 1."),
    (F, "Database Upgrade", "Datenbank-Upgrade", "🔌", 1, 2, True, ""),
    (F, "Cloud Edition", "Cloud-Version", "🔌", 2, 4, True, "Someone else's computer."),
    (F, "Mass Data Import", "Massendatenimport", "🔌", 1, 1, False, ""),
    (F, "Map Services (WMS/WFS)", "Kartendienste (WMS/WFS)", "🔌🗺", 2, 2, False, ""),
    # Field / mobile
    (F, "Field App", "Außendienst-App", "📱", 1, 2, False, ""),
    (F, "Offline Mode", "Offlinemodus", "📱", 2, 2, False, "Ignores the 'Dead Zone' event."),
    (F, "Photo Documentation", "Fotodokumentation", "📱", 1, 1, False, "Mostly photos of thumbs."),
    (F, "Damage Report", "Schadensmeldung", "📱", 1, 1, False, ""),
    (F, "GPS Survey", "GPS-Einmessung", "📱🗺", 2, 2, False, ""),
    (F, "Inspection Checklists", "Prüfprotokolle", "📱", 1, 1, False, ""),
    (F, "Offline Sync (mostly works)", "Offline-Sync (klappt meistens)", "📱", 1, 1, False, ""),
    (F, "Tablet Mode", "Tablet-Modus", "📱", 0, 0, False, "The buttons are bigger now."),
    (F, "Construction Site Management", "Baustellenmanagement", "📱📊", 2, 2, False, ""),
    (F, "Barcode Scanner", "Barcode-Scanner", "📱", 1, 1, False, ""),
    (F, "Fault Management", "Störungsmanagement", "📱🔌", 2, 2, False, ""),
    (F, "Push Notifications", "Push-Benachrichtigungen", "📱", 0, 1, False, ""),
    (F, "Augmented Reality (demo only)", "Augmented Reality (nur in der Demo)", "📱", 2, 2, False, ""),
    (F, "Mobile Data Model", "Mobiles Datenmodell", "📱", 2, 3, True, ""),
    (F, "Route Planning", "Routenplanung", "📱", 1, 1, False, ""),
    (F, "Work Orders", "Arbeitsaufträge", "📱📊", 2, 2, False, ""),
]

# ---------------------------------------------------------------- customers
# (EN, DE, type, sectors, tech, license fee, project payout per 🔧, maintenance, stars, keywords)
CUSTOMERS = [
    ("Municipal Utility Hintertupfingen", "Stadtwerke Hintertupfingen", "Small municipal utility", "⚡", "🗺", 1, 2, 1, 3,
     "Can't you just quickly…?"),
    ("Municipal Utility Kleinkleckersdorf", "Stadtwerke Kleinkleckersdorf", "Small municipal utility", "⚡💧", "🗺📊", 2, 2, 1, 4, ""),
    # v0.8: bigger customers need some tech icons twice (features stay relevant after the first copy)
    ("Municipal Utility Schilda", "Stadtwerke Schilda", "Small municipal utility", "⚡🔥💧", "🗺📊📊", 2, 2, 1, 5,
     "Like the old system"),
    ("Municipal Utility Wolkenkuckucksheim", "Stadtwerke Wolkenkuckucksheim", "Small municipal utility", "⚡♨", "🗺📱", 2, 2, 1, 4, ""),
    ("Municipal Utility Bad Irgendwo", "Stadtwerke Bad Irgendwo", "Small municipal utility", "🔥💧", "🗺", 1, 2, 1, 3,
     "Can't you just quickly…?"),
    ("Municipal Utility Oberunterdorf", "Stadtwerke Oberunterdorf", "Small municipal utility", "⚡🔥💧♨", "🗺🗺📊📱", 3, 2, 2, 7,
     "Wants everything."),
    ("Regional Electricity Supplier", "Regionaler Stromversorger", "Regional supplier", "⚡", "📊🔌", 2, 2, 1, 4, ""),
    ("Regional Gas Network", "Regionales Gasnetz", "Regional supplier", "🔥", "🗺🔌", 2, 2, 1, 4, ""),
    ("District Heating Provider", "Fernwärmeversorger", "Regional supplier", "♨", "🗺📊", 2, 2, 1, 4, ""),
    ("Regional Water Supplier", "Regionaler Wasserversorger", "Regional supplier", "💧", "🗺📱", 2, 2, 1, 4, ""),
    ("Regional Multi-Utility", "Regionaler Querverbund", "Regional supplier", "⚡🔥", "📊📊🔌📱", 3, 2, 2, 6, ""),
    ("National Power Grid Operator", "Bundesweiter Stromnetzbetreiber", "National grid operator", "⚡", "🔌🔌📱📱", 4, 3, 2, 7, "National"),
    ("National Gas Transmission Operator", "Bundesweiter Gasnetzbetreiber", "National grid operator", "🔥", "🗺🗺📊🔌", 4, 3, 2, 7, "National"),
    ("National Water Group", "Bundesweiter Wasserkonzern", "National grid operator", "💧", "📊📊🔌📱", 4, 3, 2, 7, "National"),
    ("Fibre Startup 'GlasFix'", "Glasfaser-Startup „GlasFix“", "Fibre startup", "📡", "🗺🗺📱", 0, 3, 0, 6,
     "Pays in shares; Funding deadline"),
    ("County Fibre Rollout", "Glasfaser-Ausbau Landkreis", "Fibre startup", "📡", "🗺📊", 2, 3, 1, 4, "Funding deadline"),
    ("Fibre Cooperative", "Glasfaser-Genossenschaft", "Fibre startup", "📡", "🗺", 1, 2, 1, 3, ""),
    ("Fibre Startup 'Lichtgeschwindigkeit'", "Glasfaser-Startup „Lichtgeschwindigkeit“", "Fibre startup", "📡", "🗺🔌📱📱", 2, 3, 1, 5,
     "Funding deadline"),
    ("Wastewater Association Mittelland", "Abwasserzweckverband Mittelland", "Wastewater association", "💧", "🗺📊", 2, 2, 1, 4, "Committee"),
    ("Wastewater Association Unterland", "Abwasserzweckverband Unterland", "Wastewater association", "💧", "🗺📱", 2, 2, 1, 4, "Committee"),
    ("Water & Wastewater Board", "Wasser- und Abwasserverband", "Wastewater association", "💧", "🗺🗺📊📱", 3, 2, 1, 5, "Committee"),
    ("Telecom Giant", "Telko-Riese", "Telecom giant", "📡", "🗺🗺🔌📱📱", 4, 3, 2, 8, "Public tender"),
    ("Telecom Group", "Telekommunikationskonzern", "Telecom giant", "📡", "🗺📊📊🔌📱", 4, 3, 2, 8, "Public tender"),
    ("County Consortium", "Landkreis-Verbund", "Regional supplier", "⚡💧📡", "🗺🗺📊", 3, 2, 1, 6, "Committee"),
    # v0.4: +6 customers for 4 players
    ("Municipal Utility Krähwinkel", "Stadtwerke Krähwinkel", "Small municipal utility", "⚡💧", "🗺📱", 1, 2, 1, 3,
     "Can't you just quickly…?"),
    ("Gas & Heat Cooperative", "Gas- und Wärmegenossenschaft", "Regional supplier", "🔥♨", "🗺🗺📊", 2, 2, 1, 5, ""),
    ("Regional Power & Fibre Supplier", "Regionaler Strom- und Glasfaserversorger", "Regional supplier", "⚡📡", "🗺📊📊🔌", 3, 2, 1, 5, ""),
    ("Wastewater Association Oberland", "Abwasserzweckverband Oberland", "Wastewater association", "💧", "🗺📊", 2, 2, 1, 4, "Committee"),
    ("Radio Tower Operator", "Funkturmbetreiber", "Telecom giant", "📡", "🗺🔌📱📱", 3, 3, 1, 5, ""),
    ("Big-City Utility", "Großstadtwerke", "National grid operator", "⚡🔥💧♨", "🗺🗺📊📊🔌📱", 4, 3, 2, 9,
     "Public tender; National"),
]

# ---------------------------------------------------------------- roles
ROLES = [
    ("Standard Development", "Standardentwicklung", "Standard Dev", "Shipping costs you 1 less (min. 0). +1★ for every 2nd card you ship.",
     "Not in the standard. Never will be."),
    ("Project Development", "Projektentwicklung", "Project Dev", "Your Project Devs may also cover a missing sector: 2 🔧 and 1 🎫 per sector. In data-model upgrades, your 🔧 count only once.",
     "Just a small script…"),
    ("Sales", "Vertrieb", "Sales",
     "May take contracts missing 1 sector (max. 1 at a time): put them sideways; they pay and score only once the module is released. Still missing at game end: −3★. Your role card gives +1 card when selling.",
     "The roadmap says Q3."),
    ("Consulting", "Beratung", "Consultant", "Your role card covers up to 2 tech icons without 🔧 (not 🔌; only icons BIS already has). Game end: +1★ for every 3 of your contracts without 🔧.",
     "It's all configurable!"),
    ("Project Management", "Projektleitung", "Project Manager",
     "[Free] Once per quarter: ready 1 employee. At migration: ignore up to 2 of your 🔧.",
     "Go-live is moved, not missed."),
    ("Support", "Support", "Support", "Each of your contracts pays +1 maintenance. Your Support employees close +1 🎫; +1★ per 🎫 you close.",
     "Have you tried turning it off and on again?"),
]

# ---------------------------------------------------------------- events
EVENTS = [
    ("Meeting That Could Have Been an Email", "Meeting, das eine Mail hätte sein können",
     "Each player exhausts 1 employee."),
    ("Excavator Finds the Cable", "Bagger findet Leitung",
     "The map was 2 m off. Each player with a 🗺 contract discards 1 card or takes 1 🎫."),
    ("Wrong Coordinate System", "Falsches Koordinatensystem",
     "Everything is 200 km off. Turn the most recently released 🗺 card face down. Any player may fix it (action + exhaust a Standard Dev): turn it back up, +1★."),
    ("New Regulation", "Neue Verordnung", "This quarter, every contract requires +1 📊."),
    ("Funding Deadline", "Förderfrist", "📡 contracts taken this quarter: project payout +2."),
    ("Update During the Customer Demo", "Update während der Kundendemo",
     "The first player who sells this quarter takes 1 🎫."),
    ("Merge Conflict", "Merge-Konflikt",
     "At the Review: if 2+ players shipped this quarter, each of them takes 1 🎫."),
    ("Wiki Reorganization", "Wiki-Umstrukturierung", "Nobody finds anything. Each player discards 1 card."),
    ("Dead Zone", "Funkloch", "This quarter, 📱 in the product doesn't count, unless 'Offline Mode' is released."),
    ("Ticket System Migration", "Ticketsystem-Migration", "Each player with 3+ 🎫 removes 1. (Lost in migration.)"),
    ("Headhunter Calls", "Headhunter ruft an",
     "The player with the most employees discards 1 of them (their choice)."),
    ("Month-End Close", "Monatsabschluss",
     "Hours finally booked: each player draws 1 card per 🔧 on their contracts."),
]

# ---------------------------------------------------------------- awards
AWARDS = [
    ("Feature King", "Featurekönig", "Most cards in your repository."),
    ("Ticket Hero", "Ticketheld", "Fewest 🎫."),
    ("Customer Darling", "Kundenliebling", "Most contracts."),
    ("Municipal Whisperer", "Stadtwerke-Flüsterer", "Most small municipal utility contracts."),
    ("Interface Pope", "Schnittstellenpapst", "Most 🔌 required by your contracts."),
    ("Customizing Artist", "Customizing-Künstler", "Most 🔧 on your contracts."),
    ("Pure Standard", "Reiner Standard", "Most contracts without 🔧."),
    ("Full Coverage", "Flächendeckend", "Contracts in the most different sectors."),
    ("Team Player", "Teamplayer", "Most employees."),
]

QUARTERS = [
    ("Q1 — Budget Approval", "Q1 — Budgetfreigabe", "Each player draws 2 cards."),
    ("Q2 — Trade Fair Season", "Q2 — Messezeit", "Reveal 1 extra contract into the market this quarter."),
    ("Q3 — Summer Holidays", "Q3 — Sommerurlaub", "Each player exhausts 1 employee (on vacation)."),
    ("Q4 — Year-End Rally", "Q4 — Jahresendrallye",
     "Project payout +1 per 🔧. Each 🔧 placed this quarter also gives its placer 1 🎫 (go-live on Dec 23). Migration this quarter can only be paid in 🎫. Reveal 2 extra contracts into the market."),
]

CORE = ("BIS Core", "BIS-Kern", "⚡💧🗺📊", "Starting product. 'Version 1.0, released ages ago.'")

# ================================================================ workbook
HDR_FILL = PatternFill("solid", start_color="1F3864")
HDR_FONT = Font(name="Arial", bold=True, color="FFFFFF")
BODY = Font(name="Arial")


def sheet(wb, title, headers, rows, widths):
    ws = wb.create_sheet(title)
    ws.append(headers)
    for r in rows:
        ws.append(list(r))
    for c in ws[1]:
        c.fill, c.font = HDR_FILL, HDR_FONT
        c.alignment = Alignment(vertical="center", wrap_text=True)
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.font = BODY
            c.alignment = Alignment(vertical="top", wrap_text=True)
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = "B2"
    ws.auto_filter.ref = ws.dimensions
    return ws


def main():
    tops = []
    for en, de, role, cost, skills, ability in EMPLOYEES:
        for s in skills:
            tops.append((en, de, role, cost, s, ability))
    assert len(tops) == 66, len(tops)
    assert len(BOTTOMS) == 66, len(BOTTOMS)

    bottoms = BOTTOMS[:]
    random.Random(SEED).shuffle(bottoms)

    main_rows = []
    for i, (t, b) in enumerate(zip(tops, bottoms), 1):
        main_rows.append((f"M{i:02d}", t[0], t[1], t[2], t[3], t[4], t[5],
                          b[0], b[1], b[2], b[3], "🧬" if b[6] else "", b[4], b[5], b[7]))

    wb = Workbook()
    wb.remove(wb.active)
    ov = wb.create_sheet("Overview")

    sheet(wb, "Main Deck",
          ["ID", "Employee (EN)", "Employee (DE)", "Role", "Hire cost", "Skills", "Ability",
           "Bottom type", "Feature/Module (EN)", "Feature/Module (DE)", "Icons", "Data model",
           "Ship cost", "★", "Flavor"],
          main_rows, [6, 30, 30, 16, 9, 10, 40, 11, 32, 32, 9, 10, 9, 5, 36])
    sheet(wb, "Customers",
          ["ID", "Customer (EN)", "Customer (DE)", "Type", "Sectors", "Tech", "License fee",
           "Project payout / 🔧", "Maintenance / quarter", "★", "Keywords"],
          [(f"C{i:02d}",) + c for i, c in enumerate(CUSTOMERS, 1)],
          [6, 34, 36, 22, 10, 12, 11, 12, 12, 5, 30])
    sheet(wb, "Roles", ["ID", "Role (EN)", "Role (DE)", "Counts as", "Ability", "Flavor"],
          [(f"R{i}",) + r for i, r in enumerate(ROLES, 1)], [5, 24, 24, 16, 60, 36])
    sheet(wb, "Events", ["ID", "Event (EN)", "Event (DE)", "Effect"],
          [(f"E{i:02d}",) + e for i, e in enumerate(EVENTS, 1)], [6, 36, 40, 70])
    sheet(wb, "Awards", ["ID", "Award (EN)", "Award (DE)", "Condition (winner 3★, ties 1★ each; value must be > 0)"],
          [(f"A{i}",) + a for i, a in enumerate(AWARDS, 1)], [5, 24, 26, 50])
    sheet(wb, "Quarters & Core", ["ID", "Card (EN)", "Card (DE)", "Rule / icons"],
          [(f"Q{i}",) + q for i, q in enumerate(QUARTERS, 1)] + [("CORE", CORE[0], CORE[1], f"{CORE[2]} — {CORE[3]}")],
          [6, 28, 28, 70])

    # ---- Overview: live formulas over the sheets above
    n_main = len(main_rows) + 1
    n_cust = len(CUSTOMERS) + 1
    md, cu = "'Main Deck'", "Customers"
    ov["A1"] = "Ship It! / Raus damit! — card list v" + VERSION
    ov["A1"].font = Font(name="Arial", bold=True, size=14)
    ov["A2"] = "Edit the card data in build_cards.py and re-run it; this sheet counts from the other tabs."
    ov["A2"].font = Font(name="Arial", italic=True)

    rows = [("Card counts", None)]
    rows += [(name, f"=COUNTA({ref}!A2:A200)") for name, ref in
             [("Main deck", md), ("Customers", cu), ("Roles", "Roles"), ("Events", "Events"),
              ("Awards", "Awards"), ("Quarters + core", "'Quarters & Core'")]]
    rows.append(("Total cards", "=SUM(B5:B10)"))
    rows.append((None, None))
    rows.append(("Main deck by role", None))
    for role in ["Standard Dev", "Project Dev", "Consultant", "Sales", "Support", "Project Manager"]:
        rows.append((role, f'=COUNTIF({md}!D2:D{n_main},"{role}")'))
    rows.append((None, None))
    rows.append(("Bottom strips", None))
    rows.append(("Modules", f'=COUNTIF({md}!H2:H{n_main},"Module")'))
    rows.append(("Features", f'=COUNTIF({md}!H2:H{n_main},"Feature")'))
    rows.append(("Data-model (🧬)", f'=COUNTIF({md}!L2:L{n_main},"🧬")'))
    rows.append(("Avg. ship cost", f"=AVERAGE({md}!M2:M{n_main})"))
    rows.append(("Total feature ★", f"=SUM({md}!N2:N{n_main})"))
    rows.append((None, None))
    rows.append(("Icon supply (cards with icon) vs. demand (customers needing it)", None))
    for icon in ["⚡", "🔥", "💧", "♨", "📡", "🗺", "📊", "🔌", "📱"]:
        col = "E" if icon in "⚡🔥💧♨📡" else "F"
        rows.append((icon, f'=COUNTIF({md}!K2:K{n_main},"*{icon}*")',
                     f'=COUNTIF({cu}!{col}2:{col}{n_cust},"*{icon}*")'))
    rows.append((None, None))
    rows.append(("Customers", None))
    rows.append(("Avg. ★", f"=AVERAGE({cu}!J2:J{n_cust})"))
    rows.append(("Avg. license fee", f"=AVERAGE({cu}!G2:G{n_cust})"))

    for i, r in enumerate(rows, 4):
        for j, v in enumerate(r, 1):
            if v is not None:
                ov.cell(row=i, column=j, value=v).font = BODY
        if r[1] is None and r[0]:
            ov.cell(row=i, column=1).font = Font(name="Arial", bold=True)
        if r[0] and r[0].startswith("Icon supply"):
            ov.cell(row=i, column=2, value="Supply").font = Font(name="Arial", bold=True)
            ov.cell(row=i, column=3, value="Demand").font = Font(name="Arial", bold=True)
        if r[0] and r[0].startswith("Avg."):
            ov.cell(row=i, column=2).number_format = "0.0"
    ov.column_dimensions["A"].width = 30
    ov.column_dimensions["B"].width = 12
    ov.column_dimensions["C"].width = 12

    wb.save(OUT)
    print(f"Wrote {OUT}: {len(main_rows)} main, {len(CUSTOMERS)} customers")


if __name__ == "__main__":
    main()
