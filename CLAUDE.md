# CLAUDE.md – Raus damit! / Ship It!

Arbeitsanweisungen für Claude-Instanzen (und Menschen), die an diesem Repo arbeiten. Was hier steht, ist mit dem Projektinhaber abgestimmt. Wer davon abweichen will, fragt vorher nach.

Satirisches, kompetitives Kartenspiel über die fiktive Softwarefirma **FIRMA** und ihr Produkt **BIS** (Betriebsinformationssystem mit GIS und Fachmodulen für Versorger). Grundspiel, Erweiterungen „Change Request“ und „Testfall“ / „Test Case“ (Entwurf, früher Mini-Erweiterung „Hotfix 2“), Mini-Erweiterung „Hotfix“, jeweils Deutsch und Englisch, als Print & Play, Regel-PDF, Browserspiel und Regelvideo. Überblick und Build-Befehle: [README.md](README.md). Balance-Historie und offene Punkte: [docs/design_notes.md](docs/design_notes.md).

**Aktueller Stand:** Grundspiel v0.12 · Change Request E0.6 · Hotfix H0.1 · Testfall T0.4. Die Versionsnummern stehen in `src/build_cards.py` (`VERSION`), `src/make_expansion.py` (`EXP`), `src/booster.py` und `src/booster2.py` (`VERSION`). Im Code heißt der Testfall weiter `booster2` bzw. `hotfix2` (Datei `booster2.py`, Simulator-Schalter `--hotfix2`, Browser-Option `hotfix2`), damit gespeicherte Einstellungen gültig bleiben; Dateien, Druck und alles Sichtbare heißen `test-case` bzw. Testfall / Test Case.

---

## 1. Zusammenarbeit und Git

- **Repo:** `main` auf <https://github.com/skriewel/firm-boardgame> (öffentlich). Es arbeiten mehrere Personen und Claude-Sitzungen parallel daran, auch über Pull Requests.
- **Vor dem Arbeiten:** `git status` und `git fetch`. Fremde Änderungen nicht überschreiben; wenn `main` sich bewegt hat, erst holen und bei Bedarf neu bauen.
- **Nach jeder abgeschlossenen Änderung committen**, mit aussagekräftiger deutscher Commit-Nachricht (Stil: `Bereich: was und warum`, z. B. „Browserspiel: Support-Rolle schließt nur eigene Tickets“). Generierte Dateien (PDF, HTML, `web/data.js`, xlsx) gehören in denselben Commit wie ihre Quelle.
- **Pushen nur auf ausdrücklichen Wunsch.** Jeder Push, der `web/` berührt, veröffentlicht das Browserspiel sofort über GitHub Pages (`.github/workflows/pages.yml`).
- **Größere oder experimentelle Umbauten** (neues Tutorial, Bildersatz u. Ä.) auf einem eigenen Branch, Merge erst nach Freigabe.
- **Nicht ins Repo:** `build/` (Video-Zwischenstände, Hörproben), `*.mp4`, `*.wav`, `*.mp3`, Archive, `assets/art_raster/` (Originalbilder). Siehe `.gitignore`.
- **Keine Geheimnisse und keine persönlichen Daten** in Dateien, Commits oder Ausgaben, insbesondere keine API-Schlüssel (siehe Abschnitt 8).

## 2. Quellen und generierte Dateien

Nur die Quellen bearbeiten, dann neu bauen. Generierte Dateien nie von Hand ändern.

| Quelle (bearbeiten) | Daraus erzeugt (nicht bearbeiten) |
|---|---|
| `src/build_cards.py` (Grundspiel-Karten, EN + DE-Namen), `src/i18n_de.py` (deutsche Texte, Schlüssel = exakter englischer Text) | `docs/cards_v*.xlsx`, `print/base/pnp_*`, Teile von `web/data.js` |
| `src/expansion.py`, `src/booster.py`, `src/booster2.py` (Karten der Erweiterungen, EN/DE) | `print/change-request/*`, `print/hotfix/*`, `print/test-case/*`, Teile von `web/data.js` |
| `rules/*.md` (Regeln, DE + EN) | `print/*/rules_*.html/.pdf`, `web/rules/` |
| Kartendaten | `docs/illustration_prompts.md` (`make_prompts.py`), `docs/icon_prompts.md` (`make_icon_prompts.py`) |
| `assets/art_raster/` (Originalbilder) | `assets/art_print/*.jpg` (`make_art.py`), `web/art/*.webp` (`export_web_data.py`) |
| `assets/cover/cover_v*_{de,en}.png` | `web/img/rocket_*.webp` (Rakete der Startseite, Ausschnitt `HERO_BOX` in `export_web_data.py`), `web/img/icon-*.png`, `apple-touch-icon.png`, `favicon-48.png` (App-Icons aus dem englischen Cover, Ausschnitt `APP_ICON_BOX`) |
| Bilder in `web/art`, `web/icons`, `web/img` | `web/precache.json` (Liste, die der Service Worker für offline vorab lädt) |

- Alles neu bauen: `python src/build_all.py`. Die Skripte laufen von jedem Verzeichnis aus; Pfade stehen zentral in `src/paths.py`.
- Bei Ausgaben mit Umlauten und Emoji unter Windows `PYTHONIOENCODING=utf-8` bzw. `python -X utf8` verwenden.
- PDFs entstehen über Microsoft Edge (headless). Ist eine PDF in einem Viewer geöffnet, schlägt das Überschreiben fehl; dann um Schließen bitten.
- **Spielregeln stecken dreifach im Code:** in den Kartendaten, im Simulator `src/simulate.py` und in der Browserspiel-Engine `web/engine.js` (dazu `web/ui.js`, `web/tutorial.js`). Eine Regeländerung muss in allen drei landen, sonst laufen Regeln, Simulation und Browserspiel auseinander.

## 3. Checkliste für jede Regel- oder Kartenänderung

1. **Immer alle Teile mitdenken:** Grundspiel, Change Request, Hotfix **und** Testfall. Auch wenn sich nur das Grundspiel ändert, prüfen, ob Karten oder Regeltexte der Erweiterungen betroffen sind (Beispiel: Befördern änderte die Texte von „Verwaltung“ und „Fachkräftemangel“).
2. **Immer Deutsch und Englisch** synchron halten: Regeln (`rules/*_de.md` und `rules/*.md` bzw. `*_en.md`), Kartentexte, Cover-Texte, Browserspiel (`web/i18n.js` und Texte in `ui.js`).
3. **Simulieren**, bevor eine Balance-Änderung übernommen wird: je Personenzahl mindestens 1.500–2.000 Partien, Grundspiel 2–4, mit `--exp` 2–5, zusätzlich mit `--booster` und `--hotfix2` (Testfall). Ergebnisse für Erweiterungen immer mitberichten.
4. **Regeltexte, Karten, Simulator, Browserspiel** anpassen, dann `python src/build_all.py`.
5. **Dokumentieren** in `docs/design_notes.md`: Problem → Änderung, Simulationstabelle, getestete und verworfene Alternativen, offene Punkte.
6. **Version erhöhen**, wenn sich Regeln oder Karten ändern (Grundspiel `v0.x`, Change Request `E0.x`, Hotfix `H0.x`, Testfall `T0.x`). Alte Regeln/PnP/Videos nach `archive/` verschieben, README-Tabelle und „Stand“ anpassen.
7. **Regelvideo** prüfen: Muss `src/make_video.py` angepasst werden? (siehe Abschnitt 8)
8. **Committen.**

**Hypothetische Varianten:** Wenn nur nach der Wirkung einer Idee gefragt wird („simuliere einmal …“), nur simulieren (`--set key=wert`, eigene Testschalter in `simulate.py`) und berichten. Regeln, Karten und Browserspiel bleiben unverändert, bis die Änderung ausdrücklich beschlossen ist. Ideen, die „im Hinterkopf“ bleiben sollen, in `docs/design_notes.md` unter offenen Punkten notieren.

## 4. Designprinzipien (Vorgaben des Projektinhabers)

- **Rahmen:** 2–4 Personen (mit Change Request bis 5), 20–45 Minuten (mit Erweiterung bis 60), kompetitiv. Kartenbasiert, **kein Spielbrett**; einfache Marker (🎫, 🔧, ★) und ein Wertungsblock sind in Ordnung. Viele Karten sind Mehrzweckkarten (Mitarbeiter, Feature oder Bezahlung).
- **Einfachheit vor Vollständigkeit:** Erweiterungen bringen **mehr Abwechslung, keine kompliziertere Grundregel**; alles Neue steht möglichst auf den Karten. Die Endwertung darf nie komplizierter sein als das eigentliche Spiel (deshalb wurde die Nutzungswertung „Genutzte Features“ aus v0.8 wieder gestrichen). Neue Regeln sollen sich am Tisch ohne Buchführung nachhalten lassen; Tracking-Probleme lieber durch Hilfsmittel (BIS-Tracker, `make_tracker.py`) lösen als durch Regeln.
- **Balance:** Ziel sind faire Siegquoten je Rolle (50 / 33 / 25 / 20 % bei 2 / 3 / 4 / 5 Personen) und je Sitzplatz. Eine Strategie darf existieren, sie darf nur nicht dominant sein. Bevorzugt kleine, thematisch passende Eingriffe; Mitarbeiterverteilung im Hauptdeck nicht kaputtmachen (Standardentwickler sind zentral).
- **Thema stimmt mit der Realität überein:** Rollen sollen tun, was die Rolle im echten Projektgeschäft tut. Beispiel: Die **Technische Projektleitung** ist das Scharnier zwischen Kunde und Projektentwicklern (technische Abstimmung, System-/Infrastrukturdesign, Auslieferung); die **Projektleitung** ist kaufmännisch (Zeitpläne, Ressourcen, Projektpläne, Jour fixe). Kundentypen sind Versorger, Netzbetreiber, Telekommunikation, Ingenieurbüros und IT-Dienstleister, keine Flughäfen oder Bauämter.
- **Satire, aber freundlich:** FIRMA und BIS sind fiktiv und bleiben vage. **Keine echten Firmen-, Produkt- oder Personennamen, keine Logos.** Witze zielen auf „uns“ (FIRMA, BIS, eigene Prozesse) oder auf allgemeinen IT- und Versorger-Alltag, **nie auf Kunden**. Allgemeine Werkzeuge wie Jira dürfen vorkommen. Viele Karten haben noch keinen Flavor-Text; Vorschläge sammelt `docs/flavor_suggestions.md`, gefüllt werden sie u. a. durch Playtests.
- Running Gag mit Absicht: „KI-gestützt (eigentlich ein IF)“ / „AI-Powered (actually an IF)“, **IF in Großbuchstaben** als Schlüsselwort.

## 5. Sprache und Regeltexte

- **Deutsche Regeln** sprechen die Spielenden mit **du** an und schreiben „Personen“ bzw. „Kolleginnen und Kollegen“ statt „Spieler“. Berufsbezeichnungen auf Karten bleiben kurz (Berater, Projektleiter …); ein Satz in den Regeln stellt klar, dass alle Geschlechter gemeint sind.
- **Feste Begriffe:** Sparten ⚡ 🔥 💧 ♨ 📡 (Strom, Gas, Wasser/Abwasser, Fernwärme, Telekommunikation/Glasfaser) · Technik 🗺 📊 🔌 📱 (GIS/Karte, Fachanwendung, Schnittstellen, Außendienst/Mobil) · 🧬 Datenmodelländerung · 🎫 Ticket · 🔧 Customizing · ★ Siegpunkt. Englische Fachbegriffe wie Service Release, Customizing, Standup, Change Request bleiben englisch.
- **Spielerregeln enthalten keine Meta-Hinweise:** keine Versionshistorie, Balance-Zahlen, Simulationsergebnisse oder Entstehungsgeschichte. Das gehört in `docs/design_notes.md`.
- **Leserfreundlich formatieren**, Beispiele dort, wo sie helfen. Beispiele stehen als Zitatblock `> **Beispiel:** …` (EN `> **Example:** …`); das HTML zeigt sie als farbig hinterlegten Kasten mit runden Ecken in Kursivschrift.
- Antworten an den Projektinhaber auf Deutsch, per **du**.

## 6. Grafik, Karten und Druck

- **Symbole:** Sparten auf **orangen Quadraten**, Technik auf **blauen Kreisen**. Quadrate und Kreise gleich hoch, Icons zentriert und innerhalb der Form. Gleiche Darstellung auf Karten, Kunden, BIS-Kern, im Browserspiel und im Video.
- **Siegpunkte** immer unten am Kartenrand, durch Linie oder Hintergrundfarbe abgesetzt.
- **Eine Sprache pro Ausgabe:** Englische Karten, Print & Play, Regeln und Titel enthalten keine deutschen Namen oder Zusätze (kein deutscher Untertitel unter dem Kartennamen, kein „/ Raus damit!“), deutsche keine englischen Übersetzungen. Ausgenommen sind die festen englischen Fachbegriffe (Abschnitt 5) und Eigennamen wie „Stadtwerke Krähwinkel“. Dasselbe gilt fürs Browserspiel (Abschnitt 7). Reine Kartenlisten (`web/cards.html`, `docs/cards_v*.xlsx`) dürfen zweisprachig sein, solange die Spielkomponenten selbst einsprachig sind.
- **Lange Kartennamen** umbrechen oder kleiner setzen, nie über den Rand laufen lassen. Bei Features/Modulen steht die Kartenart als eigene Kopfzeile, damit die Icons nebeneinander passen.
- **Standardaktionen** stehen als Textzeilen auf Mitarbeiter- und Rollenkarten (Aktionsname fett), darunter die Fähigkeit. Zahl und Symbol nicht umbrechen (geschütztes Leerzeichen bzw. `nowrap`).
- **Kartenrückseiten:** schlicht, weißes Symbol auf farbigem Grund, **ohne Schrift** (sprachneutral), unterschiedliche Farben/Symbole für Handkarten, Kunden und Sonderkarten (`card_backs.py`).
- **Illustrationen, Icons, Cover** erzeugt der Projektinhaber mit ChatGPT. Claude schreibt die Prompts (`make_prompts.py`, `make_icon_prompts.py`; neue Prompts im gleichen Stil **ans Ende** des Prompt-Dokuments, einzeln kopierbar) und baut gelieferte Bilder ein (Zuschnitt `make_art.py`). Bildvorgaben: **kein Text im Bild**, flacher Vektorstil, Mitarbeiter 13:5, alle anderen 19:10, Icons 1:1. Cover liegen in `assets/cover/` und kommen vom Projektinhaber; SVG-Entwürfe sind nur Platzhalter.
- Icons ersetzen Emoji per `src/icons.py` (`IC.apply(html)`); Emoji bleiben in den Quelltexten.

## 7. Browserspiel (`web/`)

- Läuft ohne Server direkt aus `web/index.html`; lokale Vorschau über `.claude/launch.json` (Konfiguration `web-game`, Port 8765).
- Daten kommen aus `python src/export_web_data.py` (`web/data.js`, Bilder, Regelseiten); Regeln und KI in `engine.js`, Oberfläche in `ui.js`, Tutorial in `tutorial.js`, Sprache in `i18n.js` (`?lang=de|en`).
- **Bedienkonventionen:** Knöpfe kurz beschriften („Abbrechen“ statt Satz), Erklärungen in Tooltips. Links zu den vollständigen Regeln immer sichtbar, als **HTML** (nicht PDF) und **nur in der aktiven Sprache**; daneben der Link zum Regelvideo und „💬 Feedback“ (neues GitHub-Issue für Fehler, Regelfragen und Ideen, im Spiel vorausgefüllt mit Version, Optionen, Quartal und Seed). Hovern über ein Kartenbild zeigt es groß. Optionen (Change Request: Neue Karten, Zielvereinbarungen; Testfall: Neue Karten; Hotfix-Karten; Jahresmotto; Varianten Insolvenz und Rollenwahl – Mensch wählt eine beliebige Rolle, die KIs bekommen zufällig eine der übrigen) sind vor dem Start zuschaltbar; 5 Personen nur mit „Neue Karten (CR)“.
- **Startseite** (führt neue Personen): Kopfbereich im Cover-Look mit Eckdaten → „Neu hier?“ (Tutorial, Kurzregeln, Regelvideo) → „Direkt losspielen“ (Name, eingeklappte Erweiterungen mit Plakette der aktiven Optionen, Personen-Knöpfe starten sofort) → Regeln/Kartenliste, Feedback als eigener oranger Kasten, Lizenz. Wer schon eine Partie gestartet hat, sieht „Direkt losspielen“ zuerst. Die englische Ansicht enthält keine deutschen Zusätze (und umgekehrt).
- **Tutorial-Hinweise** stehen als gelber Balken fixiert unter der Kopfzeile (bleiben beim Scrollen und auf schmalen Bildschirmen sichtbar); die Höhe von Kopfzeile + Balken steht in `--topbar-h`.
- **Installierbar als Web-App (PWA):** `manifest-de.webmanifest` / `manifest-en.webmanifest` (je Sprache Name und Startseite, `i18n.js` hängt das passende ein) und Service Worker `sw.js`. Code und Daten lädt er **zuerst aus dem Netz** (jeder Push ist sofort da, der Cache ist nur Offline-Ersatz), Bilder aus dem Cache mit Auffrischen im Hintergrund; alle Bilder aus `precache.json` lädt er vorab. Deshalb gibt es keine Cache-Version zum Hochzählen. Neue Seiten oder Skripte, die offline gebraucht werden, in `PRECACHE` in `sw.js` eintragen.
- Nach Änderungen im Browser prüfen (Konsole, Darstellung DE und EN), bevor committet wird.

## 8. Regelvideo (`src/make_video.py`, nur Deutsch)

- Baut `video/regelvideo_v<VERSION>_E<EXP>_de.mp4` samt `.srt` und `_skript.md` aus HTML-Szenen (Playwright mit Edge) und Azure-Sprachausgabe. Das mp4 wird nicht committet, Untertitel und Skript schon.
- **Azure-Schlüssel** nur aus den Umgebungsvariablen `AZURE_SPEECH_KEY` / `AZURE_SPEECH_REGION` lesen; **nie ausgeben, loggen oder in Dateien schreiben**.
- **Abgenommene Stimme und Aussprache:** `de-DE-SeraphinaMultilingualNeural`, Tempo +25 %, englische Begriffe als `en-US` mit −15 % (Liste `PRON`). BIS und GIS als Wörter („Biss“, „Giss“), nie buchstabiert. Nie „Modul“ allein sprechen lassen (wird falsch betont), nur Komposita wie „Fachmodul“. „Repo“ statt „Repository“, kein „Jira“ vor „Tickets“, keine Betonungsvorgabe für „Raus damit“.
- Vor einem kompletten Neubau mit geänderter Sprechertext-Passage eine kurze Hörprobe schicken. `--frames` rendert nur die Bilder zur Kontrolle.
- Das YouTube-Video (<https://youtu.be/ms6wZx6yW2o>) bleibt verlinkt; ein neues Video wird nur bei größeren Regeländerungen hochgeladen.

## 9. Lizenz

Spielinhalte (Regeln, Kartentexte, Bilder, Icons, Cover, PDFs, Videoskript) unter **CC BY-NC-SA 4.0** ([LICENSE-CONTENT.md](LICENSE-CONTENT.md)), Programmcode unter **MIT** ([LICENSE](LICENSE)). Neue Inhalte fallen automatisch darunter; KI-generierte Bilder bleiben in LICENSE-CONTENT.md als solche ausgewiesen.
