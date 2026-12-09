# Raus damit! — Spielregeln

*Ein kompetitives Kartenspiel für 2–4 Kolleginnen und Kollegen bei FIRMA. 20–45 Minuten. Alter: alle, die schon mal ein Ticket angelegt haben.*

---

## 1. Thema & Ziel

Ihr arbeitet alle bei **FIRMA**, dem Hersteller von **BIS** — einem Betriebsinformationssystem mit eingebautem GIS und jeder Menge Fachmodulen für Versorger, Netzbetreiber und Telekommunikationsanbieter.

Alle wollen dasselbe: **Mitarbeiter des Jahres** werden. Über ein Geschäftsjahr (4 Quartale) stellt ihr Kolleginnen und Kollegen ein, entwickelt Features für das **gemeinsame Produkt BIS**, gewinnt Kunden und customized das Produkt notfalls so lange, bis es dem Standard kaum noch ähnelt.

Der Haken: **Jedes quartalsweise Service Release macht Customizings kaputt**, und Datenmodell-Upgrades machen *alles* kaputt. Wer die meisten Customizings hat, sammelt die meisten **Jira-Tickets** 🎫.

**Wer nach Q4 die meisten ★ hat, gewinnt.**

### Das Spiel auf einen Blick

| Phase | Was passiert |
|---|---|
| **Standup** | Quartalskarte und Ereignis aufdecken. |
| **Sprint** | Reihum je 1 Aktion, bis alle 3 Aktionen gemacht haben: einstellen, entwickeln, verkaufen, Stunden buchen … |
| **Review** | Service Release (ausstehende Karten werden Teil von BIS), Migration der Customizings, Wartung kassieren, aufräumen. |

*Berufsbezeichnungen auf den Karten (Berater, Projektleiter …) sind für alle Geschlechter gemeint.*

---

## 2. Spielmaterial

| Material | Anzahl | Hinweis |
|---|---|---|
| Hauptstapel | 66 | Mehrzweckkarten: Mitarbeiter (oben) / Feature oder Modul (unten) / Geld |
| Kundenstapel | 30 | Verträge |
| Rollenkarten | 6 | Deine Abteilung |
| BIS-Kern | 1 | Startprodukt |
| Quartalskarten | 4 | Q1–Q4, Rundenanzeige mit Quartalsregel |
| Ereigniskarten | 12 | Eine pro Quartal |
| Auszeichnungen | 9 | 3 pro Partie |
| 🎫 Ticket-Marker | 30 | Bugs, Eskalationen, technische Schulden |
| 🔧 Customizing-Marker | 20 | Werden auf Verträge gelegt |
| ★-Marker | 25× „1“, 10× „3“ | Punkte während des Spiels |
| Wertungsblock | 1 | Jahresabschluss |

### Symbole

| Symbol | Bedeutung |
|---|---|
| ⚡ 🔥 💧 ♨ 📡 | **Sparten / Fachmodule:** Strom, Gas, Wasser/Abwasser, Fernwärme, Telekommunikation/Glasfaser |
| 🗺 📊 🔌 📱 | **Technik:** GIS/Karte, Fachanwendung, Schnittstellen, Außendienst/Mobil |
| 🧬 | Datenmodelländerung (löst beim Release ein Datenmodell-Upgrade aus) |
| 🔧 | Customizing |
| 🎫 | Ticket (−1★ bei Spielende) |
| ★ | Punkte |
| ⟳ | Erschöpfen (Karte quer drehen) |

Auf den Karten stehen **Sparten-Symbole auf orangen Quadraten** und **Technik-Symbole auf blauen Kreisen**.

### Die Mehrzweckkarte

```
Kartenbeispiel
```

Jede Karte des Hauptstapels kann auf **eine** von drei Arten genutzt werden:

1. **Einstellen** — offen in dein **Team** legen, als Mitarbeiter (Einstellungskosten zahlen).
2. **Entwickeln** — in dein **Repository** legen, als Feature oder Modul (Entwicklungskosten zahlen).
3. **Bezahlen** — als **1 Geld** abwerfen.

**Geld = Handkarten.** Um Kosten von X zu zahlen, wirfst du X andere Karten aus deiner Hand ab.

> **Beispiel:** Du hast 6 Karten auf der Hand und willst einen Senior-Entwickler (Einstellungskosten 3) einstellen. Du legst ihn in dein Team und wirfst 3 der übrigen 5 Karten ab. Danach hast du noch 2 Karten.

**Mitarbeiterrollen:** Standardentwickler · Projektentwickler · Berater · Vertriebler · Supportler · Projektleiter.

Was jeder Mitarbeiter seiner Rolle kann, steht oben im Kartentext (Aktionsname fett). Die Fähigkeit darunter ergänzt oder ändert das.

---

## 3. Aufbau

1. Legt den **BIS-Kern** in die Tischmitte. Er liefert ⚡ 💧 🗺 📊.
2. Mischt die Rollenkarten.
   - **2–3 Personen:** Alle erhalten **2**; behalte 1 und lege die andere verdeckt zurück.
   - **4 Personen:** Alle erhalten **1**, dazu werden **2** offen ausgelegt. In umgekehrter Sitzreihenfolge (die letzte Person zuerst) darf jede ihre Rolle gegen eine offene tauschen.
3. Mischt den Hauptstapel und gebt allen **5 Karten**.
4. Mischt den Kundenstapel und bildet den **Markt** aus **Personenzahl + 2** Verträgen (siehe unten).
5. Mischt die Auszeichnungen und deckt **3** auf. Das sind die Kategorien dieses Jahres.
6. Stapelt die Quartalskarten von Q1 (oben) bis Q4. Mischt die Ereigniskarten.
7. Startperson: wer zuletzt vergessen hat, Stunden zu buchen.

**Der erste Markt:** Deckt Kundenkarten einzeln auf, bis **mindestens 2 Verträge nur ⚡ und/oder 💧 verlangen** (die Sparten im BIS-Kern). Der Markt besteht aus diesen 2 Verträgen plus den zuerst aufgedeckten anderen, insgesamt Personenzahl + 2. Wurden weniger aufgedeckt, füllt vom Stapel auf. Mischt alle übrigen aufgedeckten Karten zurück in den Kundenstapel.

> **Beispiel (3 Personen, Markt = 5):** Ihr deckt nacheinander einen 🔥-Vertrag, einen ⚡-Vertrag, einen ♨-Vertrag, einen 📡-Vertrag und einen ⚡💧-Vertrag auf. Jetzt liegen 2 Verträge mit nur ⚡/💧 aus. Der Markt besteht aus diesen beiden plus den ersten drei anderen (🔥, ♨, 📡).

### Deine Spielfläche

```
Spielfläche
```

**BIS gehört allen:** Das Produkt besteht aus dem BIS-Kern plus **allen veröffentlichten Features und Modulen in den Repositorys aller Personen**. Alle dürfen alles verkaufen, was im Produkt steckt. Die ★ auf einer Feature-Karte gehören aber der Person, die sie entwickelt hat.

---

## 4. Ein Quartal (Runde)

Jedes Quartal hat 3 Phasen: **Standup**, **Sprint** und **Review**.

### 4.1 Standup

1. Deckt die nächste **Quartalskarte** auf und wendet ihre Regel an.
2. Deckt **1 Ereignis** auf und wendet es an (manche gelten das ganze Quartal).

### 4.2 Sprint

Beginnend mit der Startperson macht reihum im Uhrzeigersinn jede **1 Aktion**, bis alle **3 Aktionen** gemacht haben. *Zu zweit: je 4 Aktionen.*

**Erschöpfen ⟳:** Für die meisten Aktionen drehst du einen Mitarbeiter quer. Ein erschöpfter Mitarbeiter kann bis zur Retro nicht wieder eingesetzt werden.

**Deine Rollenkarte ist ebenfalls ein Mitarbeiter** ihrer Rolle, mit allen vier Technik-Fähigkeiten 🗺 📊 🔌 📱.

#### Die Aktionen

| Aktion | Kurz |
|---|---|
| A. Einstellen | Mitarbeiter ins Team legen (oder befördern) |
| B. Entwickeln | Feature oder Modul ins Repository legen |
| C. Verkaufen | Vertrag aus dem Markt nehmen und kassieren |
| D. Stunden buchen | 1 Karte ziehen (abrechenbar: 2) |
| E. Tickets schließen | 🎫 loswerden (einmal pro Quartal ohne Aktion) |
| F. Standardisieren | 1 🔧 entfernen, 1★ erhalten |
| G. Fähigkeit einsetzen | Fähigkeit mit [Action] nutzen |

**A. Einstellen**

Lege eine Karte aus deiner Hand in dein Team und zahle ihre Einstellungskosten.
- Höchstens **5 Mitarbeiter** (ohne Rollenkarte). Du darfst einen entlassen (abwerfen), um Platz zu schaffen.
- **Befördern** (statt neu einzustellen): Ersetze einen deiner Mitarbeiter durch eine Handkarte **derselben Art** (z. B. Berater → Berater), deren Einstellungskosten **gleich hoch oder höher** sind. Zahle nur die **Differenz, mindestens aber 1**. Wirf den bisherigen Mitarbeiter ab. Der neue übernimmt Platz und Zustand: War der alte erschöpft, ist es der neue auch.
- Deine Rollenkarte kann nicht befördert werden.

> **Beispiel:** In deinem Team arbeitet ein Junior-Entwickler (Einstellungskosten 1). Du hast einen Senior-Entwickler (Einstellungskosten 3) auf der Hand. Statt ihn neu einzustellen, beförderst du: Der Senior ersetzt den Junior, du zahlst 3 − 1 = 2 Karten, und der Junior kommt auf den Ablagestapel.

**B. Entwickeln**

Erschöpfe einen **Standardentwickler**, der mindestens eines der Technik-Symbole des Features beherrscht. Ein **Modul** kann jeder Standardentwickler entwickeln. Zahle die Entwicklungskosten und lege die Karte **quer** in dein Repository: Sie ist **ausstehend** bis zum nächsten Service Release (Review).

> **Beispiel:** Dein Senior-Entwickler beherrscht 🗺 und 📊. Er kann ein Feature mit 🗺 entwickeln, aber keines, das nur 📱 zeigt. Das Fachmodul Gas 🔥 kann er in jedem Fall entwickeln.

**C. Verkaufen**

Nimm einen Vertrag aus dem Markt. Voraussetzungen:
- **Sparten:** Jedes Sparten-Symbol auf dem Vertrag muss im veröffentlichten Produkt vorhanden sein. *Ausnahmen gibt es nur durch Sonderfähigkeiten und die Rolle Projektentwicklung.*
- **Technik:** Jedes Technik-Symbol muss abgedeckt sein. Symbole werden gezählt: 📊📊 braucht zwei 📊 im Produkt.

Fehlende **Technik**-Symbole kannst du abdecken (Sparten-Symbole nicht):
- **Berater** (ohne 🔧): Erschöpfe einen Berater mit dieser Fähigkeit. Er deckt 1 Technik-Symbol ab, **das BIS schon mindestens einmal hat** (also ein weiteres Exemplar). Berater können **kein 🔌** abdecken und kein Symbol, das BIS noch gar nicht hat. *„Konfigurieren lässt sich nur, was schon da ist.“*
- **Projektentwickler** (mit 🔧): Erschöpfe einen Projektentwickler mit dieser Fähigkeit. Er deckt 1 Technik-Symbol ab, und du legst **1 🔧** auf den Vertrag.

Dann wird bezahlt:
- Ziehe so viele Karten, wie die **Lizenzgebühr** des Vertrags angibt.
- Liegt mindestens ein 🔧 darauf: Ziehe zusätzlich **Projekterlös × Anzahl 🔧**.

Lege den Vertrag in deinen Kundenbereich. Der Markt wird erst in der Retro aufgefüllt. Beim Verkaufen darfst du beliebig viele **Vertriebler** erschöpfen, um ihre Boni zu nutzen.

> **Beispiel:** BIS besteht aus dem BIS-Kern (⚡ 💧 🗺 📊) und einem veröffentlichten 📊-Feature. Ein Vertrag verlangt ⚡ sowie 🗺 🗺 📊 📱; Lizenzgebühr 2, Projekterlös 2.
>
> Die Sparte ⚡ ist vorhanden, 📊 auch. Für das zweite 🗺 erschöpfst du einen Berater mit 🗺 (BIS hat 🗺 schon einmal). 📱 hat BIS noch gar nicht, also muss ein Projektentwickler mit 📱 ran: 1 🔧 auf den Vertrag.
>
> Du ziehst 2 Karten Lizenzgebühr + 2 × 1 Karte Projekterlös = **4 Karten**.

**D. Stunden buchen**

Ziehe **1 Karte**. Erschöpfst du dabei einen Projektentwickler oder Berater („abrechenbar!“), ziehst du stattdessen **2**.

**E. Tickets schließen**

Erschöpfe einen **Supportler** und entferne so viele 🎫 von dir, wie er angibt.

*Einmal pro Quartal frei:* Du darfst **einmal pro Quartal Tickets schließen, ohne dafür eine Aktion auszugeben**, jederzeit in deinem Zug. Erschöpfe wie üblich einen Supportler; alle Fähigkeiten gelten (z. B. bei der Support-Rolle +1 🎫 und +1★ je 🎫). *„Schnell zwischen zwei Meetings gefixt.“*

**F. Standardisieren**

Erschöpfe einen **Standardentwickler** und zahle 1 Karte: Entferne **1 🔧** von einem beliebigen Vertrag, deinem oder dem einer anderen Person. Du erhältst **1★**. *(„In den Standard überführen.“)*

**G. Fähigkeit einsetzen**

Manche Mitarbeiter haben eine Fähigkeit mit **[Action]**. Erschöpfe sie, um sie einzusetzen.

**Freie Fähigkeiten** (mit **[Free]** markiert, z. B. bei Projektleitern) kannst du jederzeit in deinem Zug einsetzen; sie kosten keine Aktion. Dasselbe gilt für das freie Ticketschließen einmal pro Quartal (Aktion E).

**Passen:** Du darfst eine Aktion verfallen lassen (ohne Wirkung).

### 4.3 Review

Das Review läuft in vier Schritten ab.

#### Schritt 1: Service Release

Gibt es ausstehende Karten, dreht ihr sie alle aufrecht: Ab jetzt sind sie Teil von BIS.

- **Doppelte Module:** Ein Modul, dessen Sparte beim Release schon in BIS vorhanden war, zählt bei Spielende nur **1★**. Dreht es zur Erinnerung um 180°. Werden zwei Module derselben Sparte zusammen veröffentlicht, zählt das zuerst entwickelte voll.
- **Doppelte Features** („Ein drittes braucht keiner“): Ein Feature, dessen Technik-Symbole beim Release **alle schon mindestens zweimal in BIS** vorhanden sind, zählt ebenfalls nur **1★**. Dreht es auch um 180°. Bei gemeinsamem Release gilt die Reihenfolge der Entwicklung. Features mit 0★ oder 1★ sind nicht betroffen.

> **Beispiel:** BIS hat 📱📱 (aus zwei veröffentlichten Features) und ein 🔌. Ein neues 📱-Feature ist doppelt und zählt nur 1★. Ein neues 📱🔌-Feature ist es nicht, denn 🔌 gibt es erst einmal.

#### Migration (gehört zum Service Release)

Direkt nach dem Release wird migriert:
- Für jedes 🔧, das du hast: **Zahle 1 Karte oder nimm 1 🎫** (deine Wahl, je Marker). **In Q4 kann die Migration nur mit 🎫 bezahlt werden.**
- **Bundesweite** Kunden: Jedes 🔧 kostet **2** Karten oder 2 🎫.
- **Datenmodell-Upgrade:** Enthielt das Release **mindestens eine 🧬**-Karte (egal wie viele), kostet jedes 🔧 diesmal **doppelt**, und alle, die mindestens 1 Vertrag haben, nehmen **1 🎫** (Migrationsskripte).

Gab es keine ausstehenden Karten, entfällt das Release mitsamt Migration.

> **Beispiel:** Du hast 3 🔧: zwei auf normalen Verträgen, eines auf einem bundesweiten. Im Release steckt eine 🧬-Karte. Die normalen 🔧 kosten je 2, das bundesweite 4, zusammen **8**. Du zahlst zum Beispiel 5 Karten und nimmst 3 🎫. Dazu kommt 1 🎫 für die Migrationsskripte.

*Tipp: Bündelt Datenmodelländerungen in einem Release. Genau wie im echten Leben. Da macht das auch keiner.*

#### Schritt 2: Einnahmen

Jeder Vertrag zahlt seinen **Wartungswert** in Karten.

#### Schritt 3: Eskalation

Wer **4+ 🎫** hat, bekommt im nächsten Quartal **1 Aktion weniger**.

#### Schritt 4: Retro

- Macht alle erschöpften Mitarbeiter wieder bereit.
- Werft auf **7 Handkarten** ab.
- Füllt den Markt wieder auf Personenzahl + 2 Verträge auf.
- **Neue Startperson:** Wer die wenigsten ★ auf dem Tisch hat (aufgedruckte ★ auf den eigenen aktiven Verträgen + Repository-Karten), beginnt das nächste Quartal. Bei Gleichstand beginnt von den Gleichstehenden, wer im Uhrzeigersinn am weitesten von der bisherigen Startperson entfernt sitzt.

> **Beispiel:** Anna war Startperson. Links von ihr sitzt Ben, dann Cem. Auf dem Tisch hat Anna 9★, Ben und Cem je 6★. Cem sitzt im Uhrzeigersinn weiter von Anna entfernt als Ben und beginnt das nächste Quartal.

**Nach dem Review von Q4 endet das Spiel.**

---

## 5. Quartale

| Quartal | Regel |
|---|---|
| **Q1 — Budgetfreigabe** | Alle ziehen 2 Karten. |
| **Q2 — Messezeit** | Deckt in diesem Quartal 1 zusätzlichen Vertrag im Markt auf. |
| **Q3 — Sommerurlaub** | Alle erschöpfen je 1 Mitarbeiter ihrer Wahl (im Urlaub). |
| **Q4 — Jahresendrallye** | Projekterlös +1 je 🔧 (die Kunden müssen ihr Budget ausgeben). Jedes in diesem Quartal platzierte 🔧 bringt der platzierenden Person zusätzlich 1 🎫 (Go-live am 23.12.). Die Migration kann nur mit 🎫 bezahlt werden. Deckt **2 zusätzliche Verträge** im Markt auf. |

---

## 6. Besondere Kundenregeln

| Stichwort | Wirkung |
|---|---|
| **Kann man nicht mal eben…?** | Beim Nehmen kommt 1 🔧 darauf, auch bei einem reinen Lizenzgeschäft (ohne Erlös dafür). |
| **Wie das Altsystem** | Muss mit mindestens 1 🔧 genommen werden. |
| **Gremium** | Kommt quer in den Markt. Kann erst ab dem nächsten Quartal genommen werden. |
| **Förderfrist** | Liegt er in der Retro des Quartals, in dem er aufgedeckt wurde, noch im Markt, wird er abgeworfen. |
| **Ausschreibung** | Wer ihn nimmt, wirft zusätzlich so viele Karten ab, wie Personen mitspielen. |
| **Bundesweit** | Jedes 🔧 kostet bei der Migration doppelt. |
| **Zahlt in Anteilen** | Keine Lizenzgebühr; dafür mehr ★. |

---

## 7. Spielende & Wertung (Jahresabschluss)

Tragt im Wertungsblock ein:

| Quelle | ★ |
|---|---|
| Verträge (aufgedruckte ★) | + |
| Features & Module **in deinem Repository** (aufgedruckte ★; doppelte Module und Features 1★) | + |
| ★-Marker | + |
| Auszeichnungen: Sieg **3★** (Gleichstand: alle Gleichstehenden **1★**). Mit einem Wert von 0 gewinnt niemand eine Auszeichnung, außer Ticketheld | + |
| Je **3 Handkarten** („unbezahlte Überstunden“) | +1 |
| Rollenbonus (Beratung: je 3 Verträge ohne 🔧) | +1 |
| Jedes 🎫 | −1 |

**Gleichstand:** die wenigsten 🎫, dann die meisten Handkarten.

> **Beispiel:** Ben hat Verträge mit 17★, Repository-Karten mit 8★ (darunter ein doppeltes Modul, das nur 1★ zählt) und 3 ★-Marker. Er gewinnt eine Auszeichnung allein (3★) und teilt sich eine zweite (1★). Mit 7 Handkarten bekommt er 2★, für 4 🎫 verliert er 4★. Zusammen: 17 + 8 + 3 + 3 + 1 + 2 − 4 = **30★**.

Wer gewinnt, wird **Mitarbeiter des Jahres**. Alle anderen bekommen eine Tasse.

### Variante: Insolvenz

Haben alle zusammen bei Spielende zu viele 🎫 (**zu zweit 16+, zu dritt 22+, zu viert 30+**), geht FIRMA pleite. Dann gewinnt nur, wer die wenigsten 🎫 hat („Ich hab's ja immer gesagt“).

---

## 8. Rollen (Kurzübersicht)

Deine Rollenkarte ist ein Mitarbeiter ihrer Rolle mit allen vier Technik-Fähigkeiten 🗺 📊 🔌 📱.

| Rolle | Fähigkeit |
|---|---|
| **Standardentwicklung** | Entwickeln kostet dich 1 weniger (min. 0). **+1★ für jede 2. Karte, die du entwickelst** (nimm bei deiner 2., 4., 6. … Entwicklung einen ★-Marker). |
| **Projektentwicklung** | **Deine Projektentwickler dürfen auch eine fehlende Sparte abdecken:** Erschöpfe je fehlender Sparte einen Projektentwickler (beliebige Fähigkeit; nicht die Schnittstellenspezialistin), lege **2 🔧** auf den Vertrag und nimm **1 🎫**. Bei Datenmodell-Upgrades zählen deine 🔧 nur **einfach** (nicht doppelt). |
| **Vertrieb** | Darf Verträge nehmen, denen 1 Sparte fehlt, **höchstens 1 solchen Vertrag gleichzeitig**. Lege ihn quer: Er zahlt und zählt erst, wenn das Modul veröffentlicht ist. Fehlt es bei Spielende noch: −3★. Beim Verkaufen gibt deine Rollenkarte **+1 Karte** (Vertriebler-Karten: +2). |
| **Beratung** | Deine Rollenkarte deckt bis zu 2 Technik-Symbole ohne 🔧 ab (nicht 🔌; nur Symbole, die BIS schon hat). **Spielende: +1★ je 3 deiner Verträge ohne 🔧** („Das ist alles konfigurierbar!“). |
| **Projektleitung** | [Free] Einmal pro Quartal: Mach 1 Mitarbeiter bereit. Bei der Migration: Ignoriere bis zu 2 deiner 🔧. |
| **Support** | Jeder deiner Verträge zahlt +1 Wartung. Deine Supportler schließen +1 🎫; +1★ je 🎫, das du schließt. |

> **Beispiel Projektentwicklung:** Ein Vertrag verlangt 🔥, aber BIS hat noch kein Gasmodul. Du erschöpfst einen deiner Projektentwickler, legst 2 🔧 auf den Vertrag und nimmst 1 🎫 („schnell hingeskriptet“): Die Sparte gilt als abgedeckt, und du kassierst sofort den Projekterlös für beide 🔧.

> **Beispiel Vertrieb:** Ein Vertrag verlangt ♨, das BIS noch fehlt. Du nimmst ihn trotzdem und legst ihn quer. Sobald jemand ein Fernwärme-Modul veröffentlicht, drehst du ihn aufrecht und kassierst jetzt erst die Lizenzgebühr. Ab dann zahlt er Wartung und zählt seine ★. Kommt bis Spielende kein ♨-Modul, verlierst du 3★.
