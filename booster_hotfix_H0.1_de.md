# Raus damit! — Hotfix (Mini-Erweiterung, Entwurf H0.1)

*14 Karten für zwischendurch. Schnell eingespielt, nicht getestet. Wie im echten Leben.*

*Für das Grundspiel ab Regeln v0.11, mit oder ohne „Change Request“ (E0.5). Kartendaten: `booster.py`, Balance-Test: `python simulate.py --batch 2000 --players 3 --booster [--exp] [--objectives] [--motto random]`.*

## Idee

„Hotfix“ ist ein kleines Kartenpaket, das ihr in die vorhandenen Stapel mischt. Es bringt **keine neuen Regeln**, nur neue Karten: Auszeichnungen, Ereignisse, Zielvereinbarungen und Jahresmottos. Alles, was eine Karte tut, steht auf ihr.

| Kartenart | Anzahl | Einmischen |
|---|---|---|
| Auszeichnungen | 2 | in den Auszeichnungsstapel |
| Ereignisse | 4 | in den Ereignisstapel |
| Zielvereinbarungen | 4 | in die Zielvereinbarungen (Modul, siehe Abschnitt 5) |
| Jahresmottos | 4 | in die Jahresmottos (Modul, siehe Abschnitt 6) |

Zusammen sind das 14 Karten. Die Karten-IDs beginnen mit **H**, damit ihr das Paket wieder aussortieren könnt.

---

## 1. Änderungen am Aufbau

- Mischt die neuen Auszeichnungen und Ereignisse in ihre Stapel. Es werden weiterhin **3 Auszeichnungen** aufgedeckt und **1 Ereignis pro Quartal** gezogen.
- Zielvereinbarungen und Jahresmottos kommen nur ins Spiel, wenn ihr das jeweilige Modul nutzt.
- **Teamwert:** Einige Karten zählen den **Teamwert**: die Summe der aufgedruckten Einstellungskosten deiner Mitarbeiter. Deine Rollenkarte zählt nicht mit, Rabatte auch nicht.
- **Geschlossene Tickets:** Wenn „Feuerwehreinsatz“ im Spiel sein kann (Modul Zielvereinbarungen), macht für jedes 🎫, das ihr schließt, einen Strich auf der Strichliste (im Print & Play). Das machen alle, damit niemand verrät, welche Zielvereinbarung er hat.

---

## 2. Neue Auszeichnungen

| Auszeichnung | Bedingung |
|---|---|
| **Wertvollstes Team** | Höchster Teamwert. |
| **Glasfaser-Pionier** | Die meisten aktiven Verträge mit 📡. |

Wie bei allen Auszeichnungen: Sieg 3★, Gleichstand je 1★, ein Wert von 0 gewinnt nie.

---

## 3. Neue Ereignisse

| Ereignis | Wirkung |
|---|---|
| **Budgetkürzung** | Wer 6 oder mehr Handkarten hat, wirft 2 ab. („Bitte bis Freitag 10 % einsparen.“) |
| **Zurück aus der Elternzeit** | In diesem Quartal kostet Einstellen 1 weniger (min. 0). („Was hab ich verpasst? Ach so. Alles.“) |
| **Kundenbeirat** | Wer mindestens 1 aktiven Vertrag hat, zieht 1 Karte. (Die Kunden wünschen sich Features. Alle. Bis Q3.) |
| **Feature-Freeze** | In diesem Quartal kostet Entwickeln +1. (Ab jetzt nur noch Bugfixes. Offiziell.) |

„Zurück aus der Elternzeit“ gilt nur fürs Einstellen, nicht fürs Befördern. „Feature-Freeze“ und „Hackathon“ (Change Request) können nicht im selben Quartal liegen, weil pro Quartal nur ein Ereignis gezogen wird.

---

## 4. Neue Zielvereinbarungen

| Zielvereinbarung | Bedingung | ★ |
|---|---|---|
| **Wertvolles Team** | Teamwert mindestens 5. | 3 |
| **Glasfaser-Offensive** | Mindestens 2 aktive Verträge mit 📡. | 4 |
| **Früher Vogel** | Mindestens 2 aktive Verträge am Ende von Q2. Erfüllt? Dann deckst du die Karte am Ende des Q2-Reviews auf. | 4 |
| **Feuerwehreinsatz** | Du hast im Spiel mindestens 2 🎫 geschlossen (Strichliste). | 4 |

„Früher Vogel“ ist die einzige Zielvereinbarung, die schon vor Spielende entschieden wird. Wer sie am Ende von Q2 nicht erfüllt, hat sie verfehlt. Er behält die Karte verdeckt, damit niemand merkt, dass es schiefgegangen ist.

---

## 5. Modul Zielvereinbarungen (Kurzfassung)

Dieses Modul stammt aus „Change Request“. Ihr könnt es mit den Hotfix-Karten auch ohne die Erweiterung spielen (dann nur mit den 4 Hotfix-Zielen).

- **Aufbau:** Alle erhalten 2 Zielvereinbarungen, behalten 1 verdeckt und legen die andere ungesehen zurück.
- **Spielende:** Wer seine Bedingung erfüllt, deckt die Karte auf und erhält die angegebenen ★.

---

## 6. Modul Jahresmotto (Kurzfassung)

Auch dieses Modul stammt aus „Change Request“ und geht mit den Hotfix-Karten auch ohne die Erweiterung.

- **Aufbau:** Deckt 1 Jahresmotto auf. Seine Regel gilt für die ganze Partie.

| Jahresmotto | Regel | Wirkung in der Simulation |
|---|---|---|
| **Personaljahr** | Einstellen kostet 1 weniger (min. 0). | Etwas mehr Punkte (+1★). Die Rollen liegen sogar enger beieinander. |
| **Abrechnungsjahr** | Abrechenbare Stunden bringen 3 Karten statt 2. | Etwas mehr Punkte (+1★), kaum Verschiebung. |
| **Kundenjahr** | Im Markt liegen Personenzahl + 3 Verträge. | Mehr Auswahl, +2★, etwas mehr 🎫. |
| **Jahr der Schnittstellen** | Bei Spielende bringt jeder aktive Vertrag mit 🔌 +1★. | +1,5★, leichter Vorteil für die Projektentwicklung. |

---

## 7. Wertungsblock

Mit Hotfix kommen keine neuen Wertungszeilen dazu: Auszeichnungen und Zielvereinbarungen stehen schon auf dem Block. Nur für „Feuerwehreinsatz“ notiert ihr die geschlossenen 🎫 (Abschnitt 1). Im Print & Play liegt dafür eine Strichliste bei.

---

## 8. Balance (Simulation, gierige KI)

### H0.1 (Grundspiel v0.11, Change Request E0.5)

Die 14 Karten wurden einzeln und gemeinsam getestet, je 2.000 Partien pro Besetzung. Ergebnisse folgen unten.
