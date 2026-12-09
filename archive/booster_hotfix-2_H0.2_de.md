# Raus damit! — Hotfix 2 (Mini-Erweiterung, Entwurf H0.2)

*Zwei neue Rollen und eine neue Auszeichnung. Ganz oben angesiedelt, ganz unten im Stapel, und dazwischen eine Pflichtschulung.*

*Für das Grundspiel ab Regeln v0.11, mit oder ohne „Change Request“ (E0.5) und „Hotfix“. Kartendaten: `booster2.py`, Balance-Test: `python simulate.py --batch 4000 --players 3 --hotfix2 [--exp]`.*

## Idee

„Hotfix 2“ bringt zwei neue Rollenkarten, die **Geschäftsführung** und das **Training**, und eine neue Auszeichnung, den **Jahresendspurt**. Es gibt **keine neuen Regeln**. Alles, was eine Karte tut, steht auf ihr und nutzt Begriffe aus dem Grundspiel. Die Karten-IDs beginnen mit **H2**, damit ihr das Paket wieder aussortieren könnt.

| Kartenart | Anzahl | Einmischen |
|---|---|---|
| Rollen | 2 | zu den Rollenkarten |
| Auszeichnung | 1 | in den Auszeichnungsstapel |

---

## 1. Änderungen am Aufbau

- Mischt Geschäftsführung und Training zu den übrigen Rollenkarten, bevor ihr die Rollen verteilt. Jetzt gibt es auch im Grundspiel genug Rollen: **Bei jeder Personenzahl erhalten alle 2 Rollen und behalten 1.** Die Sonderregel für 4 Personen (1 Rolle + 2 offene zum Tauschen) entfällt, wie in „Change Request“.
- Mischt den Jahresendspurt in die Auszeichnungen. Es werden weiterhin **3 Auszeichnungen** aufgedeckt.
- **Verträge aus Q4:** Liegt der Jahresendspurt aus, legt Verträge, die ihr in Q4 abschließt, etwas versetzt ab. So seht ihr bei Spielende, welche zählen.
- Wer die Geschäftsführung behält, handelt beim Aufdecken der Auszeichnungen (Aufbau, Schritt 5): Deckt wie üblich die Auszeichnungen auf. Danach zieht die Geschäftsführung **2 weitere**, legt **1** davon offen dazu und mischt die andere zurück. In dieser Partie gibt es also eine Auszeichnung mehr.

---

## 2. Neue Rollen

| Rolle | Zählt als | Fähigkeit | Spruch |
|---|---|---|---|
| **Geschäftsführung** | Vertriebler | **Aufbau:** Ziehe 2 weitere Auszeichnungen und lege 1 davon offen zu den Auszeichnungen dieses Jahres, die andere zurück. **Spielende:** +1★ für jede Auszeichnung, die du gewinnst (auch bei Gleichstand). | Die Geschäftsführung legt die Kennzahlen fest. Und erfüllt sie zufällig selbst. |
| **Training** | Berater | **[Frei]** Einmal pro Quartal darfst du befördern, ohne dafür eine Aktion auszugeben. **+1★**, wenn du einen Mitarbeiter mit Einstellungskosten 0 oder 1 beförderst. | Aus Junioren werden Senioren. Spätestens nach der dritten Pflichtschulung. |

Jede Rollenkarte ist, wie im Grundspiel, ein Mitarbeiter mit allen vier Technik-Fähigkeiten 🗺 📊 🔌 📱. Die Geschäftsführung zählt als **Vertriebler**, das Training als **Berater**.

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

---

## 4. Hinweise

- Die zusätzliche Auszeichnung gilt für **alle**. Wer gegen die Geschäftsführung spielt, kann ihr die eigene Kennzahl wegschnappen.
- Mit dem Jahresmotto „Neue Geschäftsführung“ (4 Auszeichnungen) liegen 5 Auszeichnungen aus. Ja, dann hat die Firma zwei Geschäftsführungen. Das kommt vor.
- Ohne „Change Request“ zieht die Geschäftsführung aus den 9 Auszeichnungen des Grundspiels (mit „Hotfix“ aus 11, jeweils plus Jahresendspurt).
- Mitarbeiter mit Einstellungskosten 0 oder 1 im Hauptstapel: Junior-Entwickler, Werkstudent, Azubi Geoinformatik, Messestand-Held, Support-Mitarbeiter, 2nd-Level-Support, Hotline-Heldin und Scrum Master.
- Ereignisse, die das Befördern teurer machen (z. B. „Fachkräftemangel“ aus „Change Request“), gelten auch für die freie Beförderung.

---

## 8. Balance

Simulation mit gieriger KI (siehe `docs/design_notes.md`). Die KI spielt nicht gezielt auf Auszeichnungen hin.

| Personen (fair) | Geschäftsführung | Training |
|---|---|---|
| 2 (50 %) | 47 % | 50 % |
| 3 (33 %) | 29 % | 34 % |
| 4 (25 %) | 21 % | 21 % |
| 5 mit Change Request (20 %) | 16 % | 17 % |
