# Raus damit! — Hotfix 2 (Mini-Erweiterung, Entwurf H0.1)

*Eine neue Rolle. Ganz oben angesiedelt, ganz unten im Stapel.*

*Für das Grundspiel ab Regeln v0.11, mit oder ohne „Change Request“ (E0.5) und „Hotfix“. Kartendaten: `booster2.py`, Balance-Test: `python simulate.py --batch 4000 --players 3 --hotfix2 [--exp]`.*

## Idee

„Hotfix 2“ bringt eine neue Rollenkarte: die **Geschäftsführung**. Sie bringt **keine neuen Regeln**. Alles, was sie tut, steht auf der Karte und nutzt Begriffe aus dem Grundspiel. Die Karten-ID beginnt mit **H2**, damit ihr sie wieder aussortieren könnt.

---

## 1. Änderungen am Aufbau

- Mischt die Geschäftsführung zu den übrigen Rollenkarten, bevor ihr die Rollen verteilt. Die Verteilung bleibt wie im Grundspiel (bzw. wie in „Change Request“).
- Wer die Geschäftsführung behält, handelt beim Aufdecken der Auszeichnungen (Aufbau, Schritt 5): Deckt wie üblich die Auszeichnungen auf. Danach zieht die Geschäftsführung **2 weitere**, legt **1** davon offen dazu und mischt die andere zurück. In dieser Partie gibt es also eine Auszeichnung mehr.

---

## 2. Neue Rolle

| Rolle | Zählt als | Fähigkeit | Spruch |
|---|---|---|---|
| **Geschäftsführung** | Vertriebler | **Aufbau:** Ziehe 2 weitere Auszeichnungen und lege 1 davon offen zu den Auszeichnungen dieses Jahres, die andere zurück. **Spielende:** +1★ für jede Auszeichnung, die du gewinnst (auch bei Gleichstand). | Die Geschäftsführung legt die Kennzahlen fest. Und erfüllt sie zufällig selbst. |

Die Rollenkarte ist, wie im Grundspiel, ein Mitarbeiter mit allen vier Technik-Fähigkeiten 🗺 📊 🔌 📱 und zählt als **Vertriebler**.

> **Beispiel:** Aufgedeckt sind Featurekönig, Ticketheld und Kundenliebling. Lena hat die Geschäftsführung, zieht Reiner Standard und Teamplayer und legt Reiner Standard dazu, weil sie ohnehin ohne 🔧 verkaufen will. Am Spielende gewinnt sie Kundenliebling allein (3★ + 1★) und teilt sich Reiner Standard (1★ + 1★): zusammen 6★ aus Auszeichnungen.

---

## 3. Hinweise

- Die zusätzliche Auszeichnung gilt für **alle**. Wer gegen die Geschäftsführung spielt, kann ihr die eigene Kennzahl wegschnappen.
- Mit dem Jahresmotto „Neue Geschäftsführung“ (4 Auszeichnungen) liegen 5 Auszeichnungen aus. Ja, dann hat die Firma zwei Geschäftsführungen. Das kommt vor.
- Ohne „Change Request“ zieht die Geschäftsführung aus den 9 Auszeichnungen des Grundspiels (mit „Hotfix“ aus 11).

---

## 8. Balance

Simulation mit gieriger KI, 4000 Partien je Personenzahl (siehe `docs/design_notes.md`). Die KI spielt nicht gezielt auf Auszeichnungen hin; daher zwei Grenzen: zufällige Wahl der Auszeichnung und „Orakel“ (wählt die, die sie am Ende holt).

| Personen (fair) | zufällig | Orakel |
|---|---|---|
| 2 (50 %) | 41 % | 51 % |
| 3 (33 %) | 30 % | 37 % |
| 4 (25 %) | 21 % | 24 % |
| 5 (20 %) | 17 % | 21 % |
