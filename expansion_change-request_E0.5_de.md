# Raus damit! — Change Request (Erweiterung, Entwurf E0.5)

*Neue Kolleg:innen, neue Kunden.*

*Für das Grundspiel ab Regeln v0.11. Kartendaten: `expansion.py`, Balance-Test: `python simulate.py --batch 3000 --players 3 --exp [--objectives] [--motto random]`.*

## Idee

Die Erweiterung bringt **mehr Abwechslung, aber keine neuen Regeln**. Alles, was eine neue Karte tut, steht auf der Karte selbst und nutzt Symbole, Aktionen und Begriffe aus dem Grundspiel. Der **Hauptstapel bleibt unverändert**: Die neuen Rollen zählen als bestehende Mitarbeitertypen, so bleibt die Verteilung (z. B. 15 Standardentwickler) erhalten.

Die Erweiterung besteht aus einem **Kernpaket**, das ihr einfach einmischt, und zwei **optionalen Modulen**.

| Paket | Inhalt | Einmischen |
|---|---|---|
| Kernpaket | 4 Rollen, 10 Kunden, 11 Ereignisse, 7 Auszeichnungen | immer, einfach zu den Stapeln des Grundspiels |
| Modul Zielvereinbarungen | 13 geheime Ziele | optional |
| Modul Jahresmotto | 7 Jahresmottos | optional, verändert die Balance absichtlich |

Insgesamt sind das 52 Karten (32 im Kernpaket, 20 in den Modulen), dazu 10 zusätzliche Ticket-Marker. **Mit Change Request könnt ihr auch zu fünft spielen** (siehe Abschnitt 8).

---

## 1. Änderungen am Aufbau

- **Rollen:** Mit 10 Rollen erhalten **bei jeder Personenzahl alle 2 Rollen und behalten 1**. Die Sonderregel für 4 Personen (1 Rolle + 2 offene zum Tauschen) entfällt.
- **Kunden, Ereignisse, Auszeichnungen:** Mischt die neuen Karten in die jeweiligen Stapel. Es werden weiterhin 3 Auszeichnungen aufgedeckt und 1 Ereignis pro Quartal gezogen.
- Sonst bleibt alles wie im Grundspiel.

---

## 2. Neue Rollen

Jede Rollenkarte ist, wie im Grundspiel, ein Mitarbeiter mit allen vier Technik-Fähigkeiten 🗺 📊 🔌 📱. Neu ist nur, dass sie als **bestehender Typ** zählt.

| Rolle | Zählt als | Fähigkeit | Spruch |
|---|---|---|---|
| **QS / Test** | Supportler | **[Aktion]** Erschöpfe deine Rollenkarte: Teste eine ausstehende Karte oder einen Vertrag mit 🔧 einer anderen Person. Sie nimmt 1 🎫, du nimmst dir 1★ („Bug gefunden“). | „Läuft bei mir“ ist kein Testergebnis. |
| **Technische Projektleitung** | Projektentwickler | Beim Verkauf deckt jeder Projektentwickler, den du einsetzt, 1 zusätzliches Technik-Symbol ab, ohne zusätzliches 🔧. Bei der Migration kosten dich deine 🔧 insgesamt höchstens 4. | Das kläre ich kurz mit dem Kunden. |
| **Verwaltung** (HR / Controlling / PMO) | Projektleiter | Einstellen und Befördern kosten dich 1 weniger (min. 0; beim Befördern also Differenz − 1). Handlimit 9 statt 7. Spielende: 1★ je **2** Handkarten (statt je 3). | Bitte Stunden bis Freitag buchen. |
| **Produktmanagement** | Standardentwickler | Wenn du eine Karte mit einem Symbol entwickelst, von dem ein Vertrag im Markt mehr verlangt, als das Produkt hat: +1★ („Roadmap erfüllt“). | Steht auf der Roadmap. Seit 2019. |

**Wie sie sich spielen**
- **QS** lebt davon, dass andere entwickeln. Sie ist die einzige Rolle, die andere direkt ärgert, kostet dafür aber jedes Mal eine Aktion.
- **Technische Projektleitung** ist das Scharnier zwischen Kunde und Entwicklung. Sie holt große Kundenprojekte mit wenig 🔧 und hält die Auslieferung bei vielen Kunden bezahlbar.
- **Verwaltung** baut Personal günstig auf und hortet Geld („Rückstellungen“).
- **Produktmanagement** entwickelt das, was der Markt gerade verlangt, und wird für jede erfüllte Roadmap belohnt.

---

## 3. Neue Kunden

Zwei neue Kundentypen, zwei weitere Stadtwerke und zwei Regionalversorger.

| Kunde | Typ | Sparten | Technik | Lizenz | Projekterlös / 🔧 | Wartung | ★ | Stichwort |
|---|---|---|---|---|---|---|---|---|
| Ingenieurbüro Eiche & Partner | Ingenieurbüro | – | 🗺📱 | 1 | 2 | 1 | 3 | Baumbewertung |
| Vermessung Lot & Söhne | Ingenieurbüro | 📡 | 🗺🔌📱 | 2 | 2 | 1 | 5 | |
| Planungsbüro Kreuz & Quer | Ingenieurbüro | – | 🗺📊 | 1 | 2 | 1 | 2 | |
| Kommunaler IT-Dienstleister | IT-Dienstleister | ⚡💧 | 📊🔌🔌 | 3 | 2 | 3 | 5 | Partnerbetrieb |
| Systemhaus Netz & Werk | IT-Dienstleister | ⚡📡 | 🗺🔌🔌 | 2 | 2 | 3 | 5 | Partnerbetrieb |
| Stadtwerke Posemuckel | Kleines Stadtwerk | ⚡💧 | 🗺📊📱 | 2 | 2 | 1 | 4 | Pilotkunde |
| Stadtwerke Dingenskirchen | Kleines Stadtwerk | 🔥♨ | 🗺📊📱 | 0 | 4 | 1 | 5 | Bestandskunde seit 1998 |
| Netzgesellschaft Mitte (frisch ausgegründet) | Regionalversorger | ⚡🔥 | 🗺📊🔌 | 3 | 3 | 1 | 5 | Wie das Altsystem |
| Wärmewende eG | Regionalversorger | ♨ | 🗺📊 | 1 | 3 | 1 | 4 | Förderfrist |
| Kommunales Rechenzentrum Süd | IT-Dienstleister | 💧♨ | 🔌🔌📱 | 2 | 2 | 3 | 5 | Partnerbetrieb |

**Eiche & Partner und Kreuz & Quer verlangen keine Sparte.** Lot & Söhne vermisst für den Glasfaserausbau und braucht deshalb 📡. Für Verträge ohne Sparte braucht es keine neue Regel: „Alle Sparten-Symbole müssen im Produkt sein“ ist bei null Symbolen erfüllt. Sie sind früh verkaufbar und beleben Q1. Zusammen mit dem Ereignis „Anwendertreffen“ steigt die Zahl der Verkäufe in Q1 in der Simulation um 30–65 %.

„Wie das Altsystem“ und „Förderfrist“ kennt ihr aus dem Grundspiel.

**Neue Stichwörter** (der Text steht auf der Karte):

| Stichwort | Wirkung |
|---|---|
| **Baumbewertung** | Findet Gefahrenbäume an Leitungen. Wirkt mit dem Ereignis „Herbststurm“ zusammen. |
| **Partnerbetrieb** | Betreut BIS bei eigenen Kunden. Bei jedem Service Release nimmst du 1 🎫. |
| **Pilotkunde** | Beim Verkauf zählen ausstehende Karten als veröffentlicht. |
| **Bestandskunde seit 1998** | Reiner Hinweistext: keine Lizenzgebühr, aber Projekte zahlen doppelt (steht schon in den Zahlen). |

---

## 4. Neue Ereignisse

| Ereignis | Wirkung |
|---|---|
| **Kommunale Wärmeplanung** | In diesem Quartal genommene ♨-Verträge: Projekterlös +2. |
| **Fachkräftemangel** | In diesem Quartal kosten Einstellen und Befördern +1. |
| **Release verschoben** | In diesem Quartal gibt es kein Service Release: Ausstehende Karten bleiben quer, keine Migration. |
| **Pentest** | Wer einen 🔌-Vertrag hat, nimmt 1 🎫, außer „Single Sign-On“ ist veröffentlicht. |
| **Lizenzaudit** | Wer die meisten Verträge hat, wirft 2 Karten ab. |
| **Weihnachtsfeier** | Alle entfernen 1 🎫. (Die Terminfindung hat bis März gedauert.) |
| **Herbststurm** | Der Baum liegt auf der Freileitung. Wer einen ⚡- oder 📡-Vertrag hat, nimmt 1 🎫, außer er hat einen Vertrag mit Baumbewertung: dann stattdessen 1★ („Hab ich doch gesagt“). |
| **Neues Organigramm** | Pflicht-Workshop: Alle werfen 1 Karte ab. Sonst ändert sich nichts. |
| **Praktikant löscht die Testdatenbank** | Die zuletzt veröffentlichte Karte ist wieder ausstehend (quer drehen). |
| **Hackathon** | In diesem Quartal darf jede Person einmal kostenlos entwickeln (Entwicklungskosten 0). |
| **Anwendertreffen** | Deckt in diesem Quartal 2 zusätzliche Verträge im Markt auf. (Das Buffet war super. Die Roadmap-Folien eher nicht.) |

---

## 5. Neue Auszeichnungen

| Auszeichnung | Bedingung |
|---|---|
| **Release-Held** | Die meisten Repository-Karten mit Entwicklungskosten 2+. |
| **Außendienst-Profi** | Die meisten 📱, die deine Verträge verlangen. |
| **Großkundenbetreuer** | Die meisten Verträge mit ★6 oder mehr. |
| **Lizenzkönig** | Die höchste Summe an Lizenzgebühren deiner Verträge. |
| **Kundenvielfalt** | Verträge mit den meisten verschiedenen Kundentypen. |
| **Wartungsweltmeister** | Die höchste Summe an Wartung deiner Verträge. |
| **Schlanke Organisation** | Die wenigsten Mitarbeiter (du brauchst mindestens 1 Vertrag). Wie beim Ticketheld kann hier auch ein Wert von 0 gewinnen. |

---

## 6. Optionales Modul: Zielvereinbarungen

**Aufbau:** Alle erhalten 2 Zielvereinbarungen, behalten 1 verdeckt und legen die andere ungesehen zurück.
**Spielende:** Wer seine Bedingung erfüllt, deckt die Karte auf und erhält die angegebenen ★.

*Spruch auf allen Karten: „Im Februar vereinbart. Im Dezember erinnert sich keiner.“*

| Zielvereinbarung | Bedingung | ★ |
|---|---|---|
| Stadtwerke-Kümmerer | Mindestens 2 Verträge mit kleinen Stadtwerken. | 3 |
| Release-Takt | Mindestens 4 Karten im Repository. | 3 |
| Ticket-Disziplin | Höchstens 1 🎫. | 4 |
| Spartenvielfalt | Verträge in mindestens 4 verschiedenen Sparten. | 4 |
| Innovationstreiber | Mindestens 2 🧬-Karten im Repository. | 4 |
| Volle Mannschaft | Mindestens 3 Mitarbeiter im Team. | 3 |
| Dicker Fisch | Mindestens 1 Vertrag mit ★7 oder mehr. | 3 |
| Schnittstellen-Champion | Deine Verträge verlangen mindestens 4 🔌. | 4 |
| Außendienst-Offensive | Deine Verträge verlangen mindestens 3 📱. | 4 |
| Fachmodul-Verantwortung | Mindestens 2 Module im Repository. | 3 |
| Breite Kundenbasis | Verträge mit mindestens 4 verschiedenen Kundentypen. | 4 |
| Projektgeschäft | Mindestens 3 🔧 auf deinen Verträgen. | 4 |
| Wiederkehrende Umsätze | Deine Verträge zahlen zusammen mindestens 6 Wartung. | 3 |

Auf dem Wertungsblock kommt eine Zeile „Zielvereinbarung“ dazu.

---

## 7. Optionales Modul: Jahresmotto

**Aufbau:** Deckt 1 Jahresmotto auf. Seine Regel gilt für die ganze Partie.

| Jahresmotto | Regel | Wirkung in der Simulation (3 Personen) |
|---|---|---|
| **Jahr der Cloud** | Der BIS-Kern liefert zusätzlich 🔌. | Mehr Verkäufe in Q1 (1,4 statt 1,2). Beratung profitiert deutlich (44 %). |
| **Neue Geschäftsführung** | Deckt 4 Auszeichnungen statt 3 auf. | Kaum Verschiebung. |
| **Sparjahr** | Handlimit 5 statt 7. | Etwas weniger Punkte (22 statt 24). |
| **Wachstumsjahr** | Alle starten mit 7 statt 5 Karten. | Etwas mehr Punkte (26). |
| **Agile Transformation** | In Q1 haben alle 1 Aktion mehr. | Mehr Verkäufe in Q1, ausgeglichen. |
| **Zertifizierungsjahr** | Bei Spielende kostet jedes 🎫 2★ statt 1★. | Hart: Ø 19 Punkte, Projektentwicklung fällt auf 22 %. Für Leute, die es spannend mögen. |
| **Jahr der Wärmewende** | Bei Spielende bringt jeder ♨-Vertrag +1★. | Etwas mehr Punkte (25), kaum Verschiebung. |

---

## 8. Zu fünft spielen

Mit Change Request steigt die maximale Spielerzahl auf **5 Personen**. Es gilt alles wie zu viert, mit diesen Ergänzungen:

- **Rollen:** Alle erhalten 2 Rollen und behalten 1. Die 10 Rollen reichen genau.
- **Markt:** Personenzahl + 2, also 7 Verträge.
- **Aktionen:** 3 pro Quartal, wie zu dritt und zu viert.
- **Ticket-Marker:** Legt die 10 zusätzlichen 🎫 aus dem Print & Play dazu (40 insgesamt). Zu fünft liegen oft mehr als 30 Tickets gleichzeitig aus.
- **Variante Insolvenz:** Zu fünft geht FIRMA bei **30+ 🎫** zusammen pleite.
- **Nur mit Erweiterung:** Die 30 Kundenkarten des Grundspiels reichen zu fünft nicht immer. Spielt zu fünft deshalb immer mit Change Request.
- **Spieldauer:** Rechnet mit **bis etwa 60 Minuten**. Zwischen deinen Zügen spielen vier andere; das ist noch nicht am Tisch getestet.

---

## 9. Balance (Simulation, gierige KI)

### E0.4 → E0.5 (Anpassung an Grundspiel v0.11)

Das Grundspiel v0.11 führt das **freie Ticketschließen** ein: Einmal pro Quartal kostet Tickets schließen keine Aktion (Supportler erschöpfen wie üblich, alle Fähigkeiten gelten). Die Erweiterungskarten bleiben unverändert. Je 2.000 Partien mit Kernpaket, ohne optionale Module:

| Gewinnquoten der Rollen (fair: 50 / 33 / 25 / 20 %) | 2 Personen | 3 Personen | 4 Personen | 5 Personen |
|---|---|---|---|---|
| E0.4 mit Grundspiel v0.10 | 46–56 % | 29–40 % | 20–28 % | 16–26 % |
| **E0.5 mit Grundspiel v0.11** | **46–57 %** | **29–39 %** | **21–31 %** | **14–25 %** |
| Support-Rolle (v0.10 → v0.11) | 53 → 50 % | 32 → 33 % | 27 → 29 % | 22 → 25 % |

Supportler werden jetzt deutlich häufiger eingestellt (0,8–1,2 pro Partie statt 0,1–0,2) und lohnen sich für alle Rollen. Durchschnitt/Siegabstand: 28,4/7,5 (2), 23,6/5,5 (3), 23,8/4,9 (4), 23,3/4,6 (5); 🎫 am Ende 4,8–5,1 pro Person (vorher 5,2–5,5).

**Noch offen (E0.5):** Zu fünft liegen Support, Projektentwicklung und Vertrieb bei 25 %, Produktmanagement bei 14 %. Zu dritt führt die Projektentwicklung mit 39 %.

### E0.3 → E0.4 (Anpassung an Grundspiel v0.10)

Das Grundspiel v0.10 führt das **Befördern** ein: einen Mitarbeiter durch eine Handkarte derselben Art mit gleichen oder höheren Einstellungskosten ersetzen und nur die Differenz zahlen (mindestens 1). Für die Erweiterung ändern sich zwei Texte: Bei der **Verwaltung** gilt der Rabatt von 1 auch beim Befördern (Differenz − 1, mindestens 0), und **Fachkräftemangel** verteuert auch das Befördern um 1. Je 1.500 Partien mit Kernpaket, ohne optionale Module:

| Rollen-Siegquote | 2 Personen | 3 Personen | 4 Personen | 5 Personen |
|---|---|---|---|---|
| fair wäre | 50 % | 33 % | 25 % | 20 % |
| E0.3 mit Grundspiel v0.9 (nachgerechnet) | 43–57 % | 31–37 % | 23–30 % | 15–26 % |
| **E0.4 mit Grundspiel v0.10** | **46–56 %** | **29–40 %** | **20–28 %** | **16–26 %** |
| Verwaltung | 50 → 52 % | 37 → 33 % | 27 → 24 % | 17 → 20 % |
| Projektentwicklung | 57 → 52 % | 35 → 40 % | 30 → 28 % | 23 → 24 % |

Die KI befördert selten (etwa 0,2-mal pro Partie), die Verschiebungen liegen im Rauschen der Simulation. Auch die Verwaltung, die am billigsten befördert, wird dadurch nicht stärker.

**Noch offen (E0.4):** Zu dritt liegt die Projektentwicklung mit 40 % vorn, zu viert die Projektleitung mit 20 % hinten. Zu zweit liegt die Technische Projektleitung bei 56 %.

### E0.2 → E0.3 (Anpassung an Grundspiel v0.9)

Die Karten der Erweiterung bleiben unverändert. Das Grundspiel v0.9 streicht die Nutzungswertung („Genutzte Features“) wieder und ersetzt sie durch **doppelte Features** beim Release. Außerdem gibt die Rollenkarte Vertrieb +1 Karte beim Verkauf, und die Projektentwicklung bekommt keine Zusatzkarte mehr je 🔧. Je 1.500 Partien mit Kernpaket, ohne optionale Module:

| Rollen-Siegquote | 2 Personen | 3 Personen | 4 Personen | 5 Personen |
|---|---|---|---|---|
| fair wäre | 50 % | 33 % | 25 % | 20 % |
| E0.2 mit Grundspiel v0.8 | 43–55 % | 28–41 % | 22–29 % | 16–24 % |
| **E0.3 mit Grundspiel v0.9** | **43–57 %** | **31–37 %** | **20–30 %** | **15–26 %** |
| Projektentwicklung | 52 → 57 % | 38 → 35 % | 28 → 30 % | 21 → 23 % |
| Vertrieb | 43 → 43 % | 35 → 31 % | 22 → 28 % | 22 → 24 % |
| Beratung | 52 → 52 % | 41 → 35 % | 23 → 23 % | 18 → 21 % |

**Noch offen (E0.3):** Zu zweit liegen Projektentwicklung (57 %) und Technische Projektleitung (55 %) vorn, der Vertrieb hinten (43 %). Zu viert ist QS mit 20 % schwach, zu fünft Produktmanagement mit 15 %. Die Spanne zu dritt ist enger als mit E0.2.

### E0.1 → E0.2 (Anpassung an Grundspiel v0.8)

Mit den Regeln v0.8 (Berater decken nur Symbole ab, die BIS schon hat; doppelter Technik-Bedarf großer Kunden; Nutzungswertung) wurden Projektentwickler wichtiger. Die beiden Rollen, die von ihnen leben, waren mit E0.1 zu stark, QS zu schwach. Je 1.000 Partien mit Kernpaket, ohne optionale Module:

| Rollen-Siegquote | 2 Personen | 3 Personen | 4 Personen | 5 Personen |
|---|---|---|---|---|
| E0.1 mit Grundspiel v0.8 | 41–59 % | 27–44 % | 22–31 % | 16–24 % |
| **E0.2** | **41–56 %** | **29–38 %** | **21–29 %** | **17–23 %** |
| Technische Projektleitung E0.1 → E0.2 | 59 → 56 % | 44 → 36 % | 27 → 21 % | 23 → 18 % |
| QS / Test E0.1 → E0.2 | 41 → 46 % | 28 → 33 % | 22 → 22 % | 17 → 17 % |

**Änderungen**
- **QS / Test** darf jetzt auch einen **Vertrag mit 🔧** einer anderen Person testen, nicht nur eine ausstehende Karte. Das gibt QS mehr Ziele und bremst die Customizing-Rollen.
- **Technische Projektleitung:** Bei der Migration kosten ihre 🔧 insgesamt höchstens **4** statt 3.

**Getestet, aber nicht übernommen:** QS +1 Karte je Test (kaum Wirkung), Technische Projektleitung deckt nur 1 zusätzliches Symbol pro Verkauf statt pro Projektentwickler (kaum Wirkung), Projekterlös von Dingenskirchen 3 statt 4 (keine Wirkung). Keiner der neuen Kunden allein ist für die Stärke der Projektentwicklung verantwortlich.

**Noch offen (E0.2):** Projektentwicklung liegt mit Erweiterung zu dritt bei 38 % und zu viert bei 29 % (Grundspiel v0.8: 36 % / 27 %). Vertrieb zu zweit bei 41 %. Beides sind Rollen des Grundspiels.

### E0.1 (Grundspiel v0.6)

Je 3.000 Partien mit Kernpaket, ohne optionale Module. Fair wären 50 / 33 / 25 / 20 %.

| Kennzahl | 2 Personen | 3 Personen | 4 Personen | 5 Personen |
|---|---|---|---|---|
| Siegquoten der Rollen | 45–56 % | 27–41 % | 22–30 % | 16–24 % |
| Grundspiel v0.6 zum Vergleich | 45–53 % | 30–35 % | 21–30 % | – |
| Sitzplätze | 52 / 48 | 34 / 29 / 37 | 26 / 22 / 26 / 26 | 21 / 17 / 18 / 21 / 22 |
| Vertrieb / Beratung | 45 / 56 % | 33 / 39–41 % | 24 / 30 % | 24 / 22 % |
| QS / Test | 46 % | 27 % | 23 % | 17 % |
| Technische Projektleitung | 55 % | 32 % | 26 % | 19 % |
| Verwaltung | 52 % | 33 % | 24 % | 18 % |
| Produktmanagement | 48 % | 33 % | 22 % | 14–16 % |
| Verkäufe in Q1 (v0.6 → E0.1) | 0,7 → 1,1 | 1,0 → 1,3 | 1,3 → 1,7 | – → 2,1 |
| 🎫 pro Partie (alle) | 11,2 | 16,4 | 23,0 | 28,5 |
| Kundenkarten übrig bei Spielende | 27,5 | 23,8 | 18,2 | 13,0 (Grundspiel allein: 4,5, in 6 % der Partien leer) |

**Was beim Testen geändert wurde**
- **QS** war im ersten Entwurf („einmal pro Release automatisch 1 🎫 verteilen und 1★ nehmen, dazu Schutz vor Datenmodell-Upgrades“) mit 53–67 % Siegquote viel zu stark. Jetzt kostet der Test eine Aktion, und der Schutz ist gestrichen.
- **Vertrieb und Beratung** lagen zu zweit bei 41 % und 56 %. Der Hauptgrund waren die Auszeichnungen: Drei von fünf belohnten das Repository, also Entwickeln statt Verkaufen. „Modulsammler“ und „Datenmodellierer“ wurden durch „Lizenzkönig“ und „Kundenvielfalt“ ersetzt. Zusätzlich braucht Lot & Söhne jetzt 📡 und Dingenskirchen 🔥♨ statt ⚡🔥, damit es weniger mühelose Lizenzgeschäfte für die Beratung und mehr Ziele für Presales des Vertriebs gibt. Ergebnis zu zweit: Vertrieb 45 %, Beratung 53 %, genau wie im Grundspiel.
- **Produktmanagement** griff im ersten Entwurf („Symbol, das noch nicht im Produkt ist“) zu selten und gewann zu viert nur 21 %. Jetzt zählt jedes Symbol, von dem ein Vertrag mehr verlangt, als das Produkt hat. +2★ oder eine Zusatzkarte machten die Rolle zu zweit und zu dritt zu stark (bis 58 %).
- **QS** mit zusätzlicher Karte pro Test wurde getestet und brachte keinen messbaren Unterschied.
- **Zielvereinbarungen:** Mehrere Schwellen wurden angepasst. „Liquidität“ (Handkarten) war fast immer erfüllt und flog raus. „Reiner Standard“ verstärkte die Beratung doppelt und wurde durch „Release-Takt“ ersetzt. Die KI verfolgt die Ziele nicht gezielt. Trotzdem erfüllt sie die meisten zufällig in 15–50 % der Partien, mit Menschen wird es mehr.

**Noch offen**
- **Fünf Personen:** Produktmanagement ist zu fünft mit 14–16 % zu schwach (fair: 20 %). Stärkere Fassungen der Rolle wären zu zweit und zu dritt zu stark. Außerdem ist die Spieldauer zu fünft ungetestet.
- **Beratung zu dritt (39–41 %)** liegt seit den 10 zusätzlichen Karten etwas über fair. Keine einzelne neue Karte ist die Ursache; ohne Produktmanagement im Spiel sind es 38 %.
- **Tickets:** Seit den 10 zusätzlichen Karten fallen pro Partie rund 2 🎫 mehr an (Partnerbetrieb, Hackathon). Zu viert lagen schon vorher in jeder zehnten Partie zeitweise mehr als 30 🎫 aus; jetzt eher öfter.
- **Vertrieb zu zweit (45 %)** liegt wie im Grundspiel leicht unter fair. Ohne Änderung am Grundspiel ist hier nicht mehr herauszuholen.
- **Breite Kundenbasis** gibt es jetzt als Zielvereinbarung (geheim, 4 Typen) und ähnlich als Auszeichnung „Kundenvielfalt“ (offen, die meisten Typen). Das funktioniert, ist aber doppelt. Falls es beim Spielen stört, ersetzt die Zielvereinbarung.
- **QS** wird von der KI selten genutzt (0,4–0,8 Tests pro Partie). Menschen werden das gezielter tun. Das sollte der Papiertest zeigen.
- **Projektleitung** liegt mit Zielvereinbarungen zu viert bei 23 %. Thematisch passt ihre Migrationsfähigkeit eigentlich besser zur Technischen Projektleitung. Das ist ein Kandidat für eine spätere Überarbeitung des Grundspiels.
