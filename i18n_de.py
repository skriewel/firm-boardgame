"""German card texts for the all-German print-and-play / rules (make_pnp.py --lang de).

Card *names* already have a DE column in build_cards.py; this file translates everything else
(abilities, flavor, roles, events, awards, quarters, keywords, labels). Keys are the exact English
strings from build_cards.py, so a changed English text shows up as a missing key when building.
"""

ROLE_LABEL = {
    "Standard Dev": "Standardentwickler", "Project Dev": "Projektentwickler", "Consultant": "Berater",
    "Sales": "Vertriebler", "Support": "Supportler", "Project Manager": "Projektleiter",
}

CUSTOMER_TYPE = {
    "Small municipal utility": "Kleines Stadtwerk", "Regional supplier": "Regionalversorger",
    "National grid operator": "Bundesweiter Netzbetreiber", "Fibre startup": "Glasfaser-Startup",
    "Wastewater association": "Abwasserverband", "Telecom giant": "Telko-Riese",
}

KEYWORD_TEXT = {
    "Can't you just quickly…?": "Kann man nicht mal eben…? Nimm +1 🔧 (ohne Erlös).",
    "Like the old system": "Wie das Altsystem: mind. 1 🔧 nötig.",
    "Committee": "Gremium: kommt quer in den Markt, erst ab nächstem Quartal nehmbar.",
    "Funding deadline": "Förderfrist: wird in der Retro seines Quartals abgeworfen.",
    "Public tender": "Ausschreibung: wirf zusätzlich so viele Karten ab, wie Personen mitspielen.",
    "National": "Bundesweit: jedes 🔧 kostet bei der Migration doppelt.",
    "Pays in shares": "Zahlt in Anteilen.",
    "Wants everything.": "Will alles.",
}

TEXT = {
    # ---- employee abilities
    "Shipping 🧬 cards costs 0.": "🧬-Karten zu entwickeln kostet 0.",
    "Cannot be poached. You take no 🎫 from data-model upgrades.":
        "Unabwerbbar. Du nimmst keine 🎫 durch Datenmodell-Upgrades.",
    "Discard after use (semester ends).": "Nach dem Einsatz abwerfen (Semesterende).",
    "Ship 📱 cards for 1 less.": "📱-Karten kosten dich beim Entwickeln 1 weniger.",
    "Covers up to 2 🔌 (1 🔧 each).": "Deckt bis zu 2 🔌 ab (je 1 🔧).",
    "Covers any tech icon, but take 1 🎫 (quick & dirty).": "Deckt jedes Technik-Symbol ab, aber nimm 1 🎫 (quick & dirty).",
    "[Free] Can be used twice per quarter.": "[Free] Zweimal pro Quartal einsetzbar.",
    "+1 card when covering 📱.": "+1 Karte, wenn er 📱 abdeckt.",
    "May also cover 1 missing sector icon.": "Kann zusätzlich 1 fehlendes Sparten-Symbol abdecken.",
    "When selling: +2 cards.": "Beim Verkauf: +2 Karten.",
    "When selling: +1 card; +1★ if contract has ★4+.": "Beim Verkauf: +1 Karte; +1★, wenn der Vertrag ★4+ hat.",
    "[Action] Look at top 3 customer cards, add 1 to the market.":
        "[Action] Sieh dir die obersten 3 Kundenkarten an, lege 1 davon in den Markt.",
    "When selling: pending cards count as released.": "Beim Verkauf: ausstehende Karten gelten als veröffentlicht.",
    "Close 1 🎫.": "Schließe 1 🎫.",
    "Close 2 🎫.": "Schließe 2 🎫.",
    "Close 1 🎫 of any player; +1★ if not yours.": "Schließe 1 🎫 von irgendwem; +1★, wenn es nicht deins ist.",
    "[Action] Look at top 3 main-deck cards, take 1.": "[Action] Sieh dir die obersten 3 Karten des Hauptstapels an, nimm 1.",
    "[Free] Exhaust: ready another of your employees.": "[Free] Erschöpfen: mach einen anderen deiner Mitarbeiter bereit.",
    "[Free] Exhaust: ready another employee (not a PM).": "[Free] Erschöpfen: mach einen anderen Mitarbeiter bereit (keinen Projektleiter).",
    "At migration: ignore up to 2 of your 🔧.": "Bei der Migration: ignoriere bis zu 2 deiner 🔧.",
    # ---- feature flavor
    "Coverage map not included.": "Netzabdeckungskarte nicht enthalten.",
    "Electricity, but smarter. Allegedly.": "Strom, nur schlauer. Angeblich.",
    "The plotter is out of cyan.": "Dem Plotter ist das Cyan ausgegangen.",
    "Now only 0 km off.": "Jetzt nur noch 0 km daneben.",
    "Coffee stain is now a valve.": "Der Kaffeefleck ist jetzt ein Schieber.",
    "Nobody uses it. Sales loves it.": "Keiner nutzt sie. Der Vertrieb liebt sie.",
    "For excavator drivers. Ideally before digging.": "Für Baggerfahrer. Idealerweise vor dem Graben.",
    "The hydrant is now blue. Everywhere.": "Der Hydrant ist jetzt blau. Überall.",
    "Found 40,000 errors. In the demo data.": "40.000 Fehler gefunden. In den Demodaten.",
    "Most requested feature since 1998.": "Meistgewünschtes Feature seit 1998.",
    "Exported to Excel daily.": "Wird täglich nach Excel exportiert.",
    "Format changes yearly.": "Das Format ändert sich jährlich.",
    "Now with 37 new error messages.": "Jetzt mit 37 neuen Fehlermeldungen.",
    "What was the network like in 2011? Now you know.": "Wie sah das Netz 2011 aus? Jetzt weißt du's.",
    "Attachment too large.": "Anhang zu groß.",
    "Semicolon or comma? Yes.": "Semikolon oder Komma? Ja.",
    "Nobody knows who calls it.": "Niemand weiß, wer ihn aufruft.",
    "Version 2 of the standard. Customers use version 1.": "Version 2 des Standards. Die Kunden nutzen Version 1.",
    "Someone else's computer.": "Der Computer von jemand anderem.",
    "Ignores the 'Dead Zone' event.": "Ignoriert das Ereignis „Funkloch“.",
    "Mostly photos of thumbs.": "Hauptsächlich Fotos von Daumen.",
    "The buttons are bigger now.": "Die Buttons sind jetzt größer.",
    # ---- role abilities / flavor
    "Shipping costs you 1 less (min. 0). +1★ for every 2nd card you ship. Your features always score full ★.":
        "Entwickeln kostet dich 1 weniger (min. 0). +1★ für jede 2. Karte, die du entwickelst. Deine Features zählen immer volle ★.",
    "Not in the standard. Never will be.": "Nicht im Standard. Wird es auch nie.",
    "Your Project Devs may also cover a missing sector: 2 🔧 per sector. +1 card for each 🔧 you place. In data-model upgrades, your 🔧 count only once.":
        "Deine Projektentwickler dürfen auch eine fehlende Sparte abdecken: je Sparte 2 🔧. +1 Karte für jedes 🔧, das du platzierst. Bei Datenmodell-Upgrades zählen deine 🔧 nur einfach.",
    "Just a small script…": "Nur ein kleines Skript…",
    "May take contracts missing 1 sector (max. 1 at a time): put them sideways; they pay and score only once the module is released. Still missing at game end: −3★. Your role card gives no card bonus when selling.":
        "Darf Verträge nehmen, denen 1 Sparte fehlt (max. 1 gleichzeitig): quer hinlegen; sie zahlen und zählen erst, wenn das Modul veröffentlicht ist. Fehlt es bei Spielende noch: −3★. Deine Rollenkarte gibt beim Verkauf keinen Kartenbonus.",
    "The roadmap says Q3.": "Laut Roadmap kommt das in Q3.",
    "Your role card covers up to 2 tech icons without 🔧 (not 🔌; only icons BIS already has). Game end: +1★ for every 3 of your contracts without 🔧.":
        "Deine Rollenkarte deckt bis zu 2 Technik-Symbole ohne 🔧 ab (nicht 🔌; nur Symbole, die BIS schon hat). Spielende: +1★ je 3 deiner Verträge ohne 🔧.",
    "It's all configurable!": "Das ist alles konfigurierbar!",
    "[Free] Once per quarter: ready 1 employee. At migration: ignore up to 2 of your 🔧.":
        "[Free] Einmal pro Quartal: mach 1 Mitarbeiter bereit. Bei der Migration: ignoriere bis zu 2 deiner 🔧.",
    "Go-live is moved, not missed.": "Der Go-live wird verschoben, nicht verpasst.",
    "Each of your contracts pays +1 maintenance. Your Support employees close +1 🎫; +1★ per 🎫 you close.":
        "Jeder deiner Verträge zahlt +1 Wartung. Deine Supportler schließen +1 🎫; +1★ je 🎫, das du schließt.",
    "Have you tried turning it off and on again?": "Haben Sie es schon mal mit Aus- und Einschalten versucht?",
    # ---- events
    "Each player exhausts 1 employee.": "Alle erschöpfen je 1 Mitarbeiter.",
    "The map was 2 m off. Each player with a 🗺 contract discards 1 card or takes 1 🎫.":
        "Die Karte lag 2 m daneben. Wer einen 🗺-Vertrag hat, wirft 1 Karte ab oder nimmt 1 🎫.",
    "Everything is 200 km off. Turn the most recently released 🗺 card face down. Any player may fix it (action + exhaust a Standard Dev): turn it back up, +1★.":
        "Alles liegt 200 km daneben. Dreht die zuletzt veröffentlichte 🗺-Karte verdeckt um. Wer will, repariert sie (Aktion + einen Standardentwickler erschöpfen): wieder aufdecken, +1★.",
    "This quarter, every contract requires +1 📊.": "In diesem Quartal verlangt jeder Vertrag +1 📊.",
    "📡 contracts taken this quarter: project payout +2.": "In diesem Quartal genommene 📡-Verträge: Projekterlös +2.",
    "The first player who sells this quarter takes 1 🎫.": "Wer in diesem Quartal als Erstes verkauft, nimmt 1 🎫.",
    "At the Review: if 2+ players shipped this quarter, each of them takes 1 🎫.":
        "Im Review: Haben 2+ Personen in diesem Quartal entwickelt, nimmt jede davon 1 🎫.",
    "Nobody finds anything. Each player discards 1 card.": "Keiner findet irgendwas. Alle werfen 1 Karte ab.",
    "This quarter, 📱 in the product doesn't count, unless 'Offline Mode' is released.":
        "In diesem Quartal zählt 📱 im Produkt nicht, außer „Offlinemodus“ ist veröffentlicht.",
    "Each player with 3+ 🎫 removes 1. (Lost in migration.)": "Wer 3+ 🎫 hat, entfernt 1. (Bei der Migration verloren gegangen.)",
    "The player with the most employees discards 1 of them (their choice).":
        "Wer die meisten Mitarbeiter hat, wirft 1 davon ab (eigene Wahl).",
    "Hours finally booked: each player draws 1 card per 🔧 on their contracts.":
        "Endlich Stunden gebucht: Alle ziehen 1 Karte je 🔧 auf ihren Verträgen.",
    # ---- awards
    "Most cards in your repository.": "Die meisten Karten im Repository.",
    "Fewest 🎫.": "Die wenigsten 🎫.",
    "Most contracts.": "Die meisten Verträge.",
    "Most small municipal utility contracts.": "Die meisten Verträge mit kleinen Stadtwerken.",
    "Most 🔌 required by your contracts.": "Die meisten 🔌, die deine Verträge verlangen.",
    "Most 🔧 on your contracts.": "Die meisten 🔧 auf deinen Verträgen.",
    "Most contracts without 🔧.": "Die meisten Verträge ohne 🔧.",
    "Contracts in the most different sectors.": "Verträge in den meisten verschiedenen Sparten.",
    "Most employees.": "Die meisten Mitarbeiter.",
    # ---- quarters
    "Each player draws 2 cards.": "Alle ziehen 2 Karten.",
    "Reveal 1 extra contract into the market this quarter.": "Deckt in diesem Quartal 1 zusätzlichen Vertrag im Markt auf.",
    "Each player exhausts 1 employee (on vacation).": "Alle erschöpfen je 1 Mitarbeiter (im Urlaub).",
    "Project payout +1 per 🔧. Each 🔧 placed this quarter also gives its placer 1 🎫 (go-live on Dec 23). Migration this quarter can only be paid in 🎫. Reveal 2 extra contracts into the market.":
        "Projekterlös +1 je 🔧. Jedes in diesem Quartal platzierte 🔧 bringt zusätzlich 1 🎫 (Go-live am 23.12.). Die Migration kann in diesem Quartal nur mit 🎫 bezahlt werden. Deckt 2 zusätzliche Verträge im Markt auf.",
}

CORE_FLAVOR = "Version 1.0, vor Ewigkeiten veröffentlicht."
