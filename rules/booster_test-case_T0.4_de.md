# Raus damit! — Testfall (Erweiterung, Entwurf T0.4)

*Zwei neue Rollen, eine neue Auszeichnung und 24 neue Kolleginnen und Kollegen. Ganz oben angesiedelt, ganz unten im Stapel, und dazwischen eine Pflichtschulung.*

*Für das Grundspiel ab Regeln v0.12, mit oder ohne „Change Request“ (E0.5) und „Hotfix“. Kartendaten: `booster2.py`, Balance-Test: `python simulate.py --batch 4000 --players 3 --hotfix2 [--exp]`.*

## Idee

„Testfall“ bringt zwei neue Rollenkarten, die **Geschäftsführung** und das **Training**, eine Ersatzkarte für die **Projektentwicklung**, eine neue Auszeichnung, den **Jahresendspurt**, und **24 neue Hauptkarten** mit neuen Mitarbeitern und Features. Es gibt **keine neuen Regeln**. Alles, was eine Karte tut, steht auf ihr und nutzt Begriffe aus dem Grundspiel. Die Karten-IDs beginnen mit **T**, damit ihr das Paket wieder aussortieren könnt.

| Kartenart | Anzahl | Einmischen |
|---|---|---|
| Rollen | 2 | zu den Rollenkarten |
| Ersatzkarte Projektentwicklung | 1 | ersetzt die Rollenkarte Projektentwicklung des Grundspiels |
| Auszeichnung | 1 | in den Auszeichnungsstapel |
| Hauptkarten | 24 | in den Hauptstapel |

---

## 1. Änderungen am Aufbau

- Legt die Rollenkarte **Projektentwicklung** des Grundspiels zurück in die Schachtel und nehmt stattdessen die Projektentwicklung aus „Testfall“ (ID **TR3**).
- Mischt Geschäftsführung und Training zu den übrigen Rollenkarten, bevor ihr die Rollen verteilt. Jetzt gibt es auch im Grundspiel genug Rollen: **Bei jeder Personenzahl erhalten alle 2 Rollen und behalten 1.** Die Sonderregel für 4 Personen (1 Rolle + 2 offene zum Tauschen) entfällt, wie in „Change Request“.
- Mischt die 24 Hauptkarten (IDs **TM01–TM24**) in den Hauptstapel. Wie alle Hauptkarten sind sie Mitarbeiter, Feature oder Modul und Geld zugleich.
- Mischt den Jahresendspurt in die Auszeichnungen. Es werden weiterhin **3 Auszeichnungen** aufgedeckt.
- **Verträge aus Q4:** Liegt der Jahresendspurt aus, legt Verträge, die ihr in Q4 abschließt, etwas versetzt ab. So seht ihr bei Spielende, welche zählen.
- Wer die Geschäftsführung behält, handelt beim Aufdecken der Auszeichnungen (Aufbau, Schritt 5): Deckt wie üblich die Auszeichnungen auf. Danach zieht die Geschäftsführung **2 weitere**, legt **1** davon offen dazu und mischt die andere zurück. In dieser Partie gibt es also eine Auszeichnung mehr.

---

## 2. Neue Rollen

| Rolle | Zählt als | Fähigkeit | Spruch |
|---|---|---|---|
| **Geschäftsführung** | Vertriebler | **Aufbau:** Ziehe 2 weitere Auszeichnungen und lege 1 davon offen zu den Auszeichnungen dieses Jahres, die andere zurück. **Spielende:** +1★ für jede Auszeichnung, die du gewinnst (auch bei Gleichstand). | Die Geschäftsführung legt die Kennzahlen fest. Und erfüllt sie zufällig selbst. |
| **Training** | Berater | **[Frei]** Einmal pro Quartal darfst du befördern, ohne dafür eine Aktion auszugeben. **+1★**, wenn du einen Mitarbeiter mit Einstellungskosten 0 oder 1 beförderst. | Aus Junioren werden Senioren. Spätestens nach der dritten Pflichtschulung. |
| **Projektentwicklung** (Ersatzkarte) | Projektentwickler | Ersetzt die Projektentwicklung des Grundspiels. Deine Projektentwickler dürfen auch eine fehlende Sparte abdecken: je Sparte **3 🔧** (kein 🎫). Bei Datenmodell-Upgrades zählen deine 🔧 nur einfach. | Nur ein kleines Skript … oder drei. |

Jede Rollenkarte ist, wie im Grundspiel, ein Mitarbeiter mit allen vier Technik-Fähigkeiten 🗺 📊 🔌 📱. Die Geschäftsführung zählt als **Vertriebler**, das Training als **Berater**, die Projektentwicklung wie im Grundspiel als **Projektentwickler**.

**Wie sie sich spielen**
- **Geschäftsführung** setzt beim Aufbau an: Sie wählt eine Auszeichnung, die zu ihrem Plan passt, und spielt dann darauf hin.
- **Training** setzt beim Team an: Wer günstig einstellt und später befördert, spart Aktionen und sammelt ★. Befördern geht wie im Grundspiel (gleiche Art, Einstellungskosten gleich hoch oder höher, zahle die Differenz, mindestens 1). Nur die Aktion fällt einmal pro Quartal weg.
- Den ★ für die Beförderung nimmst du dir sofort als ★-Marker. Er hängt von den Einstellungskosten des **bisherigen** Mitarbeiters ab, nicht von denen des neuen.

> **Beispiel Geschäftsführung:** Aufgedeckt sind Featurekönig, Ticketheld und Kundenliebling. Lena hat die Geschäftsführung, zieht Reiner Standard und Teamplayer und legt Reiner Standard dazu, weil sie ohnehin ohne 🔧 verkaufen will. Am Spielende gewinnt sie Kundenliebling allein (3★ + 1★) und teilt sich Reiner Standard (1★ + 1★): zusammen 6★ aus Auszeichnungen.

> **Beispiel Training:** In Bens Team arbeitet ein Junior-Entwickler (Einstellungskosten 1). Ben hat das Training und einen Senior-Entwickler (3) auf der Hand. In seinem Zug befördert er, ohne eine Aktion auszugeben: Er zahlt 3 − 1 = 2 Karten und nimmt sich 1★. Danach macht er ganz normal seine Aktion. Eine zweite Beförderung im selben Quartal kostet wie üblich die Aktion Einstellen; befördert er dabei einen Berater (Einstellungskosten 2), gibt es keinen ★.

---

## 3. Neue Auszeichnung

| Auszeichnung | Bedingung |
|---|---|
| **Jahresendspurt** | Die meisten ★ auf deinen aktiven Verträgen, die du in Q4 abgeschlossen hast. |

Wie bei allen Auszeichnungen: Sieg 3★, Gleichstand je 1★, ein Wert von 0 gewinnt nie. Ein Presale aus Q4 zählt nur, wenn er bei Spielende aktiv ist. *„Das Jahr wird im Dezember entschieden.“*

## 4. Neue Mitarbeiter

Die neuen Mitarbeiter sind normale Mitarbeiter ihrer Art: Sie beherrschen die Standardaktionen (oben auf der Karte) und haben zusätzlich die Fähigkeit darunter. Vertriebler mit „Beim Verkaufen“ erschöpfst du wie gewohnt beim Verkauf, um ihren Bonus zu nutzen.

Alle anderen Fähigkeiten wirken, solange der Mitarbeiter in deinem Team ist (auch erschöpft), außer es steht etwas anderes darauf.

| Mitarbeiter | Art | Kosten | Technik | Fähigkeit |
|---|---|---|---|---|
| **Product-Ownerin** | Standardentwickler | 2 | 📊 | Entwickelt sie eine Karte für die Roadmap (ein Vertrag im Markt verlangt eines der Symbole der Karte öfter, als BIS es hat): +1 Karte. |
| **Software-Architektin** | Standardentwickler | 3 | 🗺🔌 | Entwickelt sie eine 🧬-Karte, nimmst du bei deren Release kein 🎫 für Migrationsskripte. |
| **Entwicklungsleiter** | Standardentwickler | 3 | 📊 | Darf auch Features mit einem Symbol entwickeln, das ein anderer deiner Standardentwickler beherrscht. |
| **UX-Designerin** | Standardentwickler | 2 | 📱 | Entwickelt sie ein Feature mit 📱: +1 Karte. |
| **DevOps-Engineer** | Standardentwickler | 2 | 🔌 | „Merge-Konflikt“ und „Update während der Kundendemo“ betreffen dich nicht. |
| **Technischer Projektleiter** (4×) | Projektentwickler | 3 | 🗺🔌 · 🔌📱 · 📊🔌 · 🗺📱 | Legt er beim Verkauf ein 🔧: +1 Karte. |
| **Erfahrener Trainer** | Berater | 2 | 📱 | Abrechenbare Stunden mit ihm: ziehe 3 statt 2 Karten. |
| **Webinar-Moderatorin** | Berater | 2 | 📊 | Abrechenbare Stunden mit ihr: ziehe 3 statt 2 Karten; alle anderen ziehen 1. |
| **Change-Managerin** | Berater | 2 | 🗺📊 | Deckt sie beim Verkauf ein Symbol ab: Entferne außerdem 1 🔧 von einem deiner Verträge. |
| **E-Learning-Autor** | Berater | 1 | 📱 | **[Frei]** Erschöpfen: ziehe 1 Karte. Kann keine abrechenbaren Stunden buchen. |
| **Prokurist** | Vertriebler | 3 | – | Beim Verkaufen: +1 Karte. Spielende: +2★, wenn du mindestens 1 Auszeichnung gewinnst (auch bei Gleichstand). |
| **Hausjuristin** | Vertriebler | 2 | – | „Ausschreibung“, „Gremium“ und „Partnerbetrieb“ gelten für dich nicht. |
| **Bid-Managerin** | Vertriebler | 3 | – | Beim Verkaufen: +1 Karte; bei einem Vertrag mit „Ausschreibung“ stattdessen +2 Karten und +1★. |
| **Partnermanager** | Vertriebler | 2 | – | Beim Verkaufen: +1 Karte. Deine Verträge mit „Partnerbetrieb“ zahlen +1 Wartung. |
| **Testmanagerin** | Supportler | 1 | – | Du nimmst bei Datenmodell-Upgrades kein 🎫. |
| **Datenschutzbeauftragte** | Supportler | 2 | – | Einmal pro Partie, wenn ein Ereignis aufgedeckt wird: Es betrifft dich in diesem Quartal nicht. Dreh sie danach um 180°. |
| **Release-Managerin** | Supportler | 1 | – | Beim Service Release: Ist mindestens eine deiner Karten dabei, entferne 1 🎫. |
| **Testautomatisierer** | Supportler | 1 | – | Schließt er Tickets: +1★, wenn du in diesem Quartal entwickelt hast. |
| **Personalreferentin** | Projektleiter | 2 | – | Einstellen und Befördern kosten dich 1 weniger (min. 0). |
| **Kaufmännischer Leiter** | Projektleiter | 3 | – | In Q4 darfst du die Migration auch mit Karten bezahlen. |
| **Controllerin** | Projektleiter | 2 | – | Spielende: 1★ je 2 Handkarten (statt je 3). |

> **Beispiel Change-Managerin:** Du verkaufst einen Vertrag und lässt die Change-Managerin ein 📊 abdecken (kein 🔧, wie bei jedem Berater). Danach entfernst du 1 🔧 von deinem bundesweiten Vertrag. Bei der nächsten Migration sparst du dir damit 2 Einheiten.

> **Beispiel Entwicklungsleiter:** Dein Entwicklungsleiter beherrscht nur 📊, deine UX-Designerin 📱. Der Entwicklungsleiter darf deshalb auch ein Feature mit 📱 entwickeln. Die UX-Designerin bleibt dabei bereit.

- **Datenschutzbeauftragte:** Sie wirkt auf alles, was das Ereignis mit dir, deinen Mitarbeitern, Handkarten und Verträgen macht. Ereignisse, die das gemeinsame Produkt verändern („Falsches Koordinatensystem“, „Praktikant löscht die Testdatenbank“, „Release verschoben“), gelten weiter für alle. Die Drehung um 180° erinnert daran, dass sie schon eingesetzt wurde; sie arbeitet ansonsten normal weiter.
- Das Stichwort „Partnerbetrieb“ gibt es nur mit „Change Request“. Ohne die Erweiterung haben Hausjuristin und Partnermanager nur ihren anderen Teil.
- Gleiche Effekte wirken nicht doppelt: Controllerin und Rolle Verwaltung zusammen bleiben bei 1★ je 2 Handkarten. Personalreferentin und Rolle Verwaltung senken Einstellen und Befördern dagegen zusammen um 2.

## 5. Neue Features und Module

| Feature / Modul | Art | Symbole | Entwicklungskosten | ★ |
|---|---|---|---|---|
| **Fachmodul Gas (H2-ready)** | Modul | 🔥 | 2 | 3 |
| **Kalte Nahwärme** | Modul | ♨ | 2 | 3 |
| **Fachmodul Glasfaser (FTTH)** | Modul | 📡 | 2 | 3 |
| **Digitaler Zwilling** | Feature | 🔌🗺 | 2 | 2 |
| **Netzberechnung** | Feature | 🗺📊 | 2 | 2 |
| **Zählerlösung** | Feature | 📊📱 | 2 | 2 |
| **Mobiles Aufmaß** | Feature | 📱🗺 | 2 | 2 |
| **Baumkataster** | Feature | 🗺 🧬 | 1 | 2 |
| **Luftbild-Hintergrund** | Feature | 🗺 | 1 | 1 |
| **Skizzenfunktion** | Feature | 🗺 | 1 | 1 |
| **Anlagenbuchhaltung** | Feature | 📊 🧬 | 1 | 3 |
| **PDF-Export** | Feature | 📊 | 0 | 0 |
| **Zeiterfassung** | Feature | 📊 | 1 | 1 |
| **Audit-Log** | Feature | 📊 | 1 | 1 |
| **Mängelerfassung** | Feature | 📱 | 1 | 1 |
| **Hydrantenprüfung** | Feature | 📱 | 1 | 2 |
| **Sprachnotizen** | Feature | 📱 | 0 | 1 |
| **Bereitschafts-App** | Feature | 📱 | 1 | 2 |
| **Mandantenfähigkeit** | Feature | 🔌 🧬 | 2 | 3 |
| **Lizenzserver** | Feature | 🔌 | 2 | 2 |
| **Schnittstellen-Monitoring** | Feature | 🔌 | 1 | 2 |
| **Smart-Meter-Gateway** | Feature | 🔌 | 2 | 2 |
| **Rechteverwaltung** | Feature | 🔌 | 1 | 1 |
| **API-Gateway** | Feature | 🔌 | 1 | 1 |

Neue Fachmodule zählen wie die des Grundspiels: „Fachmodul Gas (H2-ready)“ ist ein Fachmodul Gas 🔥, „Kalte Nahwärme“ eines für Fernwärme ♨, „Fachmodul Glasfaser (FTTH)“ eines für Glasfaser 📡. Wer ein zweites Modul derselben Sparte veröffentlicht, bekommt wie gewohnt nur 1★.

---

## 6. Hinweise

- Die zusätzliche Auszeichnung gilt für **alle**. Wer gegen die Geschäftsführung spielt, kann ihr die eigene Kennzahl wegschnappen.
- Mit dem Jahresmotto „Neue Geschäftsführung“ (4 Auszeichnungen) liegen 5 Auszeichnungen aus. Ja, dann hat die Firma zwei Geschäftsführungen. Das kommt vor.
- Ohne „Change Request“ zieht die Geschäftsführung aus den 9 Auszeichnungen des Grundspiels (mit „Hotfix“ aus 11, jeweils plus Jahresendspurt).
- Mitarbeiter mit Einstellungskosten 0 oder 1 im Hauptstapel: Junior-Entwickler, Werkstudent, Azubi Geoinformatik, Messestand-Held, Support-Mitarbeiter, 2nd-Level-Support, Hotline-Heldin und Scrum Master.
- Ereignisse, die das Befördern teurer machen (z. B. „Fachkräftemangel“ aus „Change Request“), gelten auch für die freie Beförderung.

---

## 8. Balance

Simulation mit gieriger KI, 4000 Partien je Zeile (siehe `docs/design_notes.md`). Die KI spielt nicht gezielt auf Auszeichnungen hin.

| Personen (fair) | Geschäftsführung | Training |
|---|---|---|
| 2 (50 %) | 49 % | 52 % |
| 3 (33 %) | 31 % | 31 % |
| 4 (25 %) | 23 % | 23 % |
| 5 mit Change Request (20 %) | 16 % | 19 % |

Die 24 Hauptkarten ändern Ø-Punkte (höchstens −0,4) und Sitzplätze nicht nennenswert. Mit der Ersatzkarte liegt die Rolle Projektentwicklung bei 21–50 % (fair, siehe design_notes).
