# Raus damit! / Ship It!

**Ein satirisches, kompetitives Kartenspiel über Softwareentwicklung für Versorger.**
2–4 Personen (mit Erweiterung bis 5) · 20–45 Minuten · Deutsch und Englisch.

Ihr arbeitet alle bei **FIRMA**, dem Hersteller von **BIS**, einem Betriebsinformationssystem mit GIS und Fachmodulen für Stadtwerke, Netzbetreiber und Glasfaser-Startups. Über ein Geschäftsjahr stellt ihr Kolleginnen und Kollegen ein, entwickelt Features für das gemeinsame Produkt, gewinnt Kunden und customized notfalls so lange, bis vom Standard kaum etwas übrig ist. Der Haken: Jedes Service Release macht Customizings kaputt, und dafür gibt es Jira-Tickets 🎫. Wer nach Q4 die meisten ★ hat, wird **Mitarbeiter des Jahres**.

> *English:* Play online at <https://skriewel.github.io/firm-boardgame/>. A satirical competitive card game about a software company and its product BIS. Hire colleagues, ship features into the shared product, win utility customers – and pay for every customizing when the quarterly service release breaks it. Most ★ after Q4 wins. All rules, cards and the browser game are available in English.

**Stand:** Grundspiel v0.12, Erweiterung „Change Request“ E0.6, Mini-Erweiterung „Hotfix“ H0.1, Erweiterung „Testfall“ T0.4 (Entwurf). Balanciert mit tausenden simulierten Partien, noch nicht ausgiebig am Tisch getestet.

---

## Spielen

### Im Browser
**Online spielen: <https://skriewel.github.io/firm-boardgame/>**

Oder lokal [`web/index.html`](web/index.html) im Browser öffnen, kein Server und keine Installation nötig. Freie Plätze übernehmen KI-Mitspielende; ein Tutorial führt durch die erste Partie. Erweiterungen, Zielvereinbarungen, Jahresmottos und die Varianten Insolvenz und Rollenwahl (eigene Rolle frei wählen) lassen sich vor dem Start zuschalten.

Auf dem Smartphone lässt sich das Spiel als App installieren (Android/Chrome: Menü → „App installieren“, iPhone/Safari: Teilen → „Zum Home-Bildschirm“). Nach dem ersten Start läuft es auch offline.

Ebenfalls dort: die [Kartenliste](https://skriewel.github.io/firm-boardgame/cards.html) ([`web/cards.html`](web/cards.html)), sortierbar und mit vollständigen Texten.

### Auf Papier (Print & Play)
Alle Karten als A4-PDF zum Ausdrucken und Ausschneiden, jeweils einseitig oder mit Rückseiten für Duplexdruck:

| | Deutsch | English |
|---|---|---|
| **Regeln Grundspiel** | [rules_v0.12_de.pdf](print/base/rules_v0.12_de.pdf) | [rules_v0.12.pdf](print/base/rules_v0.12.pdf) |
| **Karten Grundspiel** | [pnp_v0.12_de.pdf](print/base/pnp_v0.12_de.pdf) · [Duplex](print/base/pnp_v0.12_de_duplex.pdf) | [pnp_v0.12.pdf](print/base/pnp_v0.12.pdf) · [Duplex](print/base/pnp_v0.12_duplex.pdf) |
| **Erweiterung „Change Request“** | [Regeln](print/change-request/rules_change-request_E0.6_de.pdf) · [Karten](print/change-request/pnp_change-request_E0.6_de.pdf) · [Duplex](print/change-request/pnp_change-request_E0.6_de_duplex.pdf) | [Rules](print/change-request/rules_change-request_E0.6_en.pdf) · [Cards](print/change-request/pnp_change-request_E0.6_en.pdf) · [Duplex](print/change-request/pnp_change-request_E0.6_en_duplex.pdf) |
| **Mini-Erweiterung „Hotfix“** | [Regeln](print/hotfix/rules_hotfix_H0.1_de.pdf) · [Karten](print/hotfix/pnp_hotfix_H0.1_de.pdf) | [Rules](print/hotfix/rules_hotfix_H0.1_en.pdf) · [Cards](print/hotfix/pnp_hotfix_H0.1_en.pdf) |
| **Erweiterung „Testfall“ / “Test Case”** | [Regeln](print/test-case/rules_test-case_T0.4_de.pdf) · [Karten](print/test-case/pnp_test-case_T0.4_de.pdf) | [Rules](print/test-case/rules_test-case_T0.4_en.pdf) · [Cards](print/test-case/pnp_test-case_T0.4_en.pdf) |

Regelvideo (Deutsch): <https://youtu.be/ms6wZx6yW2o>

### Erweiterungen
- **Change Request** – 4 neue Rollen, 10 Kunden (Ingenieurbüros, IT-Dienstleister …), Ereignisse und Auszeichnungen, dazu die Module *Zielvereinbarungen* (geheime Ziele) und *Jahresmotto* (eine Regeländerung pro Partie). Erlaubt 5 Personen.
- **Hotfix** – 14 Zusatzkarten: Auszeichnungen, Ereignisse, Zielvereinbarungen und Jahresmottos. Funktioniert mit und ohne Change Request.
- **Testfall** (früher „Hotfix 2“) – die Rollen Geschäftsführung (legt eine zusätzliche Auszeichnung aus, +1★ für jede gewonnene) und Training (einmal pro Quartal befördern ohne Aktion, +1★ für beförderte Junioren), eine Ersatzkarte für die Projektentwicklung (3 🔧 je Sparte, kein 🎫), die Auszeichnung Jahresendspurt (die meisten ★ aus Verträgen in Q4) sowie 24 neue Hauptkarten mit 21 neuen Mitarbeitern (von der Product-Ownerin bis zur Controllerin) und neuen Features und Modulen. Funktioniert mit und ohne die anderen Erweiterungen.

---

## Aufbau des Repositorys

```
print/          fertige Regeln und Print & Play (HTML + PDF): base/, change-request/, hotfix/, drafts/
rules/          Regel-Quelltexte (Markdown), Grundspiel und Erweiterungen, DE + EN
src/            alle Python-Skripte (Kartendaten, Druck, Grafik, Browserspiel-Export, Simulation, Video)
assets/         art/ (SVG-Platzhalter), art_print/ (Illustrationen), icons/, cover/, backs/
web/            Browserspiel, wird bei jedem Push auf main nach GitHub Pages veröffentlicht
docs/           Designnotizen, Bild-Prompts, Kartentabelle cards_v0.12.xlsx
simulations/    Beispielpartien des Simulators
video/          Skript und Untertitel des Regelvideos
archive/        ältere Versionen
```

| Bereich | Dateien |
|---|---|
| **Kartendaten** | `src/build_cards.py` (Grundspiel), `src/expansion.py`, `src/booster.py`, `src/booster2.py`, `src/i18n_de.py` (deutsche Texte) |
| **Druckvorlagen** | `src/make_pnp.py`, `src/make_rules_pdf.py`, `src/make_expansion.py`, `src/make_booster.py`, `src/make_booster2.py`, `src/card_backs.py`, `src/make_covers.py` |
| **Grafik** | `src/make_art.py` (Rohbilder → `assets/art_print/`), `src/icons.py`, `src/gen_*.py` (SVG-Platzhalter), Prompts in `docs/` |
| **Browserspiel** | `web/` (`engine.js` Regeln und KI, `ui.js` Oberfläche, `data.js` aus `src/export_web_data.py`), Workflow `.github/workflows/pages.yml` |
| **Pfade** | `src/paths.py`: alle Ordner an einer Stelle; die Skripte laufen von jedem Verzeichnis aus |
| **Designnotizen** | `docs/design_notes.md` (Änderungshistorie, Balance-Entscheidungen) |

## Selbst bauen

Voraussetzungen: Python 3.11+ (getestet mit 3.12), `openpyxl`, `Pillow`, `markdown`; für die PDFs Microsoft Edge (headless). Für Video und Screenshots zusätzlich `playwright` und `imageio-ffmpeg`.

```bash
python src/build_all.py                 # alles: Kartentabelle, Print & Play, Regeln (DE + EN), Erweiterungen, Browserspiel-Daten
```

Einzeln, z. B. nach einer Regeländerung:

```bash
python src/make_rules_pdf.py --lang de  # Regeln Grundspiel als HTML + PDF (--lang en)
python src/make_pnp.py --lang de        # Print & Play Grundspiel (+ Duplex)
python src/make_expansion.py            # Change Request, DE + EN
python src/make_booster.py              # Hotfix, DE + EN
python src/make_booster2.py             # Testfall, DE + EN
python src/export_web_data.py           # web/data.js, Bilder und Regelseiten fürs Browserspiel
```

## Simulation

`src/simulate.py` spielt Partien mit einer gierigen KI durch und wertet Siegquoten je Rolle, Punkte und Tickets aus:

```bash
python src/simulate.py --players 3                      # eine Partie mit Protokoll
python src/simulate.py --batch 2000 --players 4         # 2000 Partien, Statistik
python src/simulate.py --batch 2000 --players 5 --exp --objectives --motto random --booster
python src/simulate.py --batch 2000 --set free_close=False   # Regelvariante testen
```

---

## Lizenz

- **Spielinhalte** (Regeln, Kartentexte, Illustrationen, Icons, Cover, PDFs): [CC BY-NC-SA 4.0](LICENSE-CONTENT.md). Spielen, ausdrucken, verändern und weitergeben ist erlaubt, mit Namensnennung, nicht kommerziell und unter gleicher Lizenz.
- **Programmcode** (Python, Browserspiel, Build-Skripte): [MIT](LICENSE).

Die Illustrationen, Cover und Icons wurden mit ChatGPT (OpenAI) generiert; die Prompts stehen in `docs/illustration_prompts.md` und `docs/icon_prompts.md`. Details in [LICENSE-CONTENT.md](LICENSE-CONTENT.md).

> *License:* game content CC BY-NC-SA 4.0, source code MIT. Illustrations and icons are AI-generated (ChatGPT).

---

*FIRMA und BIS sind fiktiv. Ähnlichkeiten mit real existierenden Stadtwerken, Ausschreibungen oder Datenmodellen sind rein zufällig und wahrscheinlich unvermeidlich.*
