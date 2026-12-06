# Raus damit! / Ship It!

**Ein satirisches, kompetitives Kartenspiel über Softwareentwicklung für Versorger.**
2–4 Personen (mit Erweiterung bis 5) · 20–45 Minuten · Deutsch und Englisch.

Ihr arbeitet alle bei **FIRMA**, dem Hersteller von **BIS**, einem Betriebsinformationssystem mit GIS und Fachmodulen für Stadtwerke, Netzbetreiber und Glasfaser-Startups. Über ein Geschäftsjahr stellt ihr Kolleginnen und Kollegen ein, entwickelt Features für das gemeinsame Produkt, gewinnt Kunden und customized notfalls so lange, bis vom Standard kaum etwas übrig ist. Der Haken: Jedes Service Release macht Customizings kaputt, und dafür gibt es Jira-Tickets 🎫. Wer nach Q4 die meisten ★ hat, wird **Mitarbeiter des Jahres**.

> *English:* Play online at <https://skriewel.github.io/firm-boardgame/>. A satirical competitive card game about a software company and its product BIS. Hire colleagues, ship features into the shared product, win utility customers – and pay for every customizing when the quarterly service release breaks it. Most ★ after Q4 wins. All rules, cards and the browser game are available in English.

**Stand:** Grundspiel v0.11, Erweiterung „Change Request“ E0.5, Mini-Erweiterung „Hotfix“ H0.1. Balanciert mit tausenden simulierten Partien, noch nicht ausgiebig am Tisch getestet.

---

## Spielen

### Im Browser
**Online spielen: <https://skriewel.github.io/firm-boardgame/>**

Oder lokal [`web/index.html`](web/index.html) im Browser öffnen, kein Server und keine Installation nötig. Freie Plätze übernehmen KI-Mitspielende; ein Tutorial führt durch die erste Partie. Erweiterungen, Zielvereinbarungen und Jahresmottos lassen sich vor dem Start zuschalten.

Ebenfalls dort: die [Kartenliste](https://skriewel.github.io/firm-boardgame/cards.html) ([`web/cards.html`](web/cards.html)), sortierbar und mit vollständigen Texten.

### Auf Papier (Print & Play)
Alle Karten als A4-PDF zum Ausdrucken und Ausschneiden, jeweils einseitig oder mit Rückseiten für Duplexdruck:

| | Deutsch | English |
|---|---|---|
| **Regeln Grundspiel** | [rules_v0.11_de.pdf](rules_v0.11_de.pdf) | [rules_v0.11.pdf](rules_v0.11.pdf) |
| **Karten Grundspiel** | [pnp_v0.11_de.pdf](pnp_v0.11_de.pdf) · [Duplex](pnp_v0.11_de_duplex.pdf) | [pnp_v0.11.pdf](pnp_v0.11.pdf) · [Duplex](pnp_v0.11_duplex.pdf) |
| **Erweiterung „Change Request“** | [Regeln](rules_change-request_E0.5_de.pdf) · [Karten](pnp_change-request_E0.5_de.pdf) · [Duplex](pnp_change-request_E0.5_de_duplex.pdf) | [Rules](rules_change-request_E0.5_en.pdf) · [Cards](pnp_change-request_E0.5_en.pdf) · [Duplex](pnp_change-request_E0.5_en_duplex.pdf) |
| **Mini-Erweiterung „Hotfix“** | [Regeln](rules_hotfix_H0.1_de.pdf) · [Karten](pnp_hotfix_H0.1_de.pdf) | [Rules](rules_hotfix_H0.1_en.pdf) · [Cards](pnp_hotfix_H0.1_en.pdf) |

Regelvideo (Deutsch): <https://youtu.be/ms6wZx6yW2o>

### Erweiterungen
- **Change Request** – 4 neue Rollen, 10 Kunden (Ingenieurbüros, IT-Dienstleister …), Ereignisse und Auszeichnungen, dazu die Module *Zielvereinbarungen* (geheime Ziele) und *Jahresmotto* (eine Regeländerung pro Partie). Erlaubt 5 Personen.
- **Hotfix** – 14 Zusatzkarten: Auszeichnungen, Ereignisse, Zielvereinbarungen und Jahresmottos. Funktioniert mit und ohne Change Request.

---

## Aufbau des Repositorys

| Bereich | Dateien |
|---|---|
| **Regeln** (Quelltext) | `rules_v0.11.md` / `_de.md`, `expansion_change-request_E0.5_*.md`, `booster_hotfix_H0.1_*.md` |
| **Kartendaten** | `build_cards.py` (Grundspiel, erzeugt `cards_v0.11.xlsx`), `expansion.py`, `booster.py`, `i18n_de.py` (deutsche Texte) |
| **Druckvorlagen** | `make_pnp.py`, `make_rules_pdf.py`, `make_expansion.py`, `make_booster.py`, `card_backs.py`, `make_covers.py` |
| **Grafik** | `icons/`, `art/` (SVG-Generatoren und Platzhalter), `art_print/` (Illustrationen für den Druck), `cover/`, `make_art.py`, `illustration_prompts.md` |
| **Browserspiel** | `web/` (`engine.js` Regeln und KI, `ui.js` Oberfläche, `data.js` aus `export_web_data.py`); wird bei jedem Push auf `main` nach GitHub Pages veröffentlicht (`.github/workflows/pages.yml`) |
| **Simulation** | `simulate.py`, Beispielpartien in `simulations/` |
| **Video** | `make_video.py`, Skript und Untertitel `regelvideo_*` |
| **Designnotizen** | `design_notes.md` (Änderungshistorie, Balance-Entscheidungen) |
| **Archiv** | `old_versions/` |

## Selbst bauen

Voraussetzungen: Python 3.11+ (getestet mit 3.12), `openpyxl`, `Pillow`, `markdown`; für die PDFs Microsoft Edge (headless). Für Video und Screenshots zusätzlich `playwright` und `imageio-ffmpeg`.

```bash
python build_cards.py          # Kartentabelle cards_v0.11.xlsx
python make_pnp.py             # Print & Play englisch (+ Duplex)
python make_pnp.py --lang de   # Print & Play deutsch
python make_rules_pdf.py --lang de   # Regeln als HTML + PDF (--lang en)
python make_expansion.py       # Change Request, DE + EN
python make_booster.py         # Hotfix, DE + EN
python export_web_data.py      # web/data.js, Bilder und Regelseiten fürs Browserspiel
```

## Simulation

`simulate.py` spielt Partien mit einer gierigen KI durch und wertet Siegquoten je Rolle, Punkte und Tickets aus:

```bash
python simulate.py --players 3                      # eine Partie mit Protokoll
python simulate.py --batch 2000 --players 4         # 2000 Partien, Statistik
python simulate.py --batch 2000 --players 5 --exp --objectives --motto random --booster
python simulate.py --batch 2000 --set free_close=False   # Regelvariante testen
```

---

## Lizenz

- **Spielinhalte** (Regeln, Kartentexte, Illustrationen, Icons, Cover, PDFs): [CC BY-NC-SA 4.0](LICENSE-CONTENT.md). Spielen, ausdrucken, verändern und weitergeben ist erlaubt, mit Namensnennung, nicht kommerziell und unter gleicher Lizenz.
- **Programmcode** (Python, Browserspiel, Build-Skripte): [MIT](LICENSE).

Die Illustrationen, Cover und Icons wurden mit ChatGPT (OpenAI) generiert; die Prompts stehen in `illustration_prompts.md` und `icon_prompts.md`. Details in [LICENSE-CONTENT.md](LICENSE-CONTENT.md).

> *License:* game content CC BY-NC-SA 4.0, source code MIT. Illustrations and icons are AI-generated (ChatGPT).

---

*FIRMA und BIS sind fiktiv. Ähnlichkeiten mit real existierenden Stadtwerken, Ausschreibungen oder Datenmodellen sind rein zufällig und wahrscheinlich unvermeidlich.*
