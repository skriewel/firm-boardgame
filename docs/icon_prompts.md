# Icons — Prompts für den Bildgenerator

Erzeugt von `make_icon_prompts.py`. 18 Symbole, die bisher als Emoji auf Karten, im PnP und im Browser-Spiel stehen.

## Gestaltungsregeln

- **Unterscheidbar:** Innerhalb jeder Gruppe hat jedes Symbol eine **eigene Form und eine eigene Farbe**, auch für farbenblinde Spieler und bei 4–5 mm Druckgröße erkennbar.
- **Gas ist blau, Fernwärme rot:** Damit Flamme und Heizkörper nicht verwechselt werden. Siegpunkt (gold) und Auszeichnung (bronze) unterscheiden sich in Farbe und Form.
- **Nur das Symbol:** Schild bzw. Kreis (Sparte = eckig/orange, Technik = rund/blau) zeichnet der Kartencode wie bisher; das Bild enthält nur das Symbol auf weißem Grund.
- **Datenmodelländerung** wird zur Datenbank mit Kreispfeil statt DNA-Helix — klarer, was gemeint ist.

## So gehst du vor

1. Den Codeblock eines Symbols komplett in den Generator geben (Stil ist schon enthalten), Format **1:1**, z. B. 1024 × 1024 px.
2. Alle Symbole möglichst **in einer Sitzung** erzeugen, damit Strichstärke und Stil einheitlich bleiben. Gut ist auch, das erste gelungene Symbol als Stil-Referenz mitzugeben.
3. Ergebnis als PNG unter dem angegebenen Dateinamen in `icons_raster/` speichern. Weißen Hintergrund entfernen, Zuschneiden und Einbau übernimmt Claude.

Beim Auswählen prüfen: auf Daumennagelgröße verkleinert noch erkennbar? Kein Text, keine Zahl? Umriss überall gleich dick?

## Stil-Block (in jedem Prompt enthalten)

```
Single flat vector game icon, centred, filling about 80% of a square canvas. Bold simple silhouette, thick dark navy outline (#1f2a3a) of even width, flat colour fills with at most one lighter highlight shape, no gradients, no texture, no drop shadow, no background shape or circle behind the icon. Must stay instantly recognisable when printed 4 mm wide. Plain pure white background (#ffffff). Absolutely no text, no letters, no numbers, no logos, no watermark. Square format 1:1.
```


## Sparten (eckiges oranges Schild)

### ⚡ Strom / Electricity

Datei: `sector-electricity.png` · Bedeutung: Sparte Strom

```
A single chunky zig-zag lightning bolt, pointing down to the lower left, bright yellow (#f5c400). Single flat vector game icon, centred, filling about 80% of a square canvas. Bold simple silhouette, thick dark navy outline (#1f2a3a) of even width, flat colour fills with at most one lighter highlight shape, no gradients, no texture, no drop shadow, no background shape or circle behind the icon. Must stay instantly recognisable when printed 4 mm wide. Plain pure white background (#ffffff). Absolutely no text, no letters, no numbers, no logos, no watermark. Square format 1:1.
```

### 🔥 Gas / Gas

Datei: `sector-gas.png` · Bedeutung: Sparte Gas

```
A single gas-burner flame shaped like a tall teardrop with two side tongues, vivid blue (#2b7de0) outer flame with a small light-cyan inner flame. Single flat vector game icon, centred, filling about 80% of a square canvas. Bold simple silhouette, thick dark navy outline (#1f2a3a) of even width, flat colour fills with at most one lighter highlight shape, no gradients, no texture, no drop shadow, no background shape or circle behind the icon. Must stay instantly recognisable when printed 4 mm wide. Plain pure white background (#ffffff). Absolutely no text, no letters, no numbers, no logos, no watermark. Square format 1:1.
```

### 💧 Wasser / Abwasser / Water / wastewater

Datei: `sector-water.png` · Bedeutung: Sparte Wasser/Abwasser

```
A single plump water drop, turquoise (#19a7b5), with one small white highlight crescent and three short wavy water lines underneath. Single flat vector game icon, centred, filling about 80% of a square canvas. Bold simple silhouette, thick dark navy outline (#1f2a3a) of even width, flat colour fills with at most one lighter highlight shape, no gradients, no texture, no drop shadow, no background shape or circle behind the icon. Must stay instantly recognisable when printed 4 mm wide. Plain pure white background (#ffffff). Absolutely no text, no letters, no numbers, no logos, no watermark. Square format 1:1.
```

### ♨ Fernwärme / District heating

Datei: `sector-heat.png` · Bedeutung: Sparte Fernwärme

```
A compact heating radiator seen from the front (four vertical ribs), deep red (#c62f3d), with three wavy heat lines rising above it. Single flat vector game icon, centred, filling about 80% of a square canvas. Bold simple silhouette, thick dark navy outline (#1f2a3a) of even width, flat colour fills with at most one lighter highlight shape, no gradients, no texture, no drop shadow, no background shape or circle behind the icon. Must stay instantly recognisable when printed 4 mm wide. Plain pure white background (#ffffff). Absolutely no text, no letters, no numbers, no logos, no watermark. Square format 1:1.
```

### 📡 Telekommunikation / Glasfaser / Telecom / fibre

Datei: `sector-telecom.png` · Bedeutung: Sparte Telko/Glasfaser

```
A slim radio mast (a narrow lattice triangle) with two curved signal arcs on each side, plum purple (#8a3a7a). Single flat vector game icon, centred, filling about 80% of a square canvas. Bold simple silhouette, thick dark navy outline (#1f2a3a) of even width, flat colour fills with at most one lighter highlight shape, no gradients, no texture, no drop shadow, no background shape or circle behind the icon. Must stay instantly recognisable when printed 4 mm wide. Plain pure white background (#ffffff). Absolutely no text, no letters, no numbers, no logos, no watermark. Square format 1:1.
```


## Technik (runder blauer Kreis)

### 🗺 GIS / Karte / GIS / map

Datei: `tech-gis.png` · Bedeutung: Technik GIS

```
A folded paper map with three panels in fresh green (#3c9a4f) and a bold red map pin (#e03c31) stuck in the middle panel. Single flat vector game icon, centred, filling about 80% of a square canvas. Bold simple silhouette, thick dark navy outline (#1f2a3a) of even width, flat colour fills with at most one lighter highlight shape, no gradients, no texture, no drop shadow, no background shape or circle behind the icon. Must stay instantly recognisable when printed 4 mm wide. Plain pure white background (#ffffff). Absolutely no text, no letters, no numbers, no logos, no watermark. Square format 1:1.
```

### 📊 Fachanwendung / Business application

Datei: `tech-business-app.png` · Bedeutung: Technik Fachanwendung

```
A small application window (rounded rectangle with a top bar of three dots) showing three rising bars, window frame violet (#6a4fc4), bars white. Single flat vector game icon, centred, filling about 80% of a square canvas. Bold simple silhouette, thick dark navy outline (#1f2a3a) of even width, flat colour fills with at most one lighter highlight shape, no gradients, no texture, no drop shadow, no background shape or circle behind the icon. Must stay instantly recognisable when printed 4 mm wide. Plain pure white background (#ffffff). Absolutely no text, no letters, no numbers, no logos, no watermark. Square format 1:1.
```

### 🔌 Schnittstellen / Interfaces

Datei: `tech-interfaces.png` · Bedeutung: Technik Schnittstellen

```
Two plug connectors facing each other and almost touching, the left one with two prongs, the right one a socket, both orange (#e8772a), a short cable leaving each to the side. Single flat vector game icon, centred, filling about 80% of a square canvas. Bold simple silhouette, thick dark navy outline (#1f2a3a) of even width, flat colour fills with at most one lighter highlight shape, no gradients, no texture, no drop shadow, no background shape or circle behind the icon. Must stay instantly recognisable when printed 4 mm wide. Plain pure white background (#ffffff). Absolutely no text, no letters, no numbers, no logos, no watermark. Square format 1:1.
```

### 📱 Außendienst / Mobil / Field service / mobile

Datei: `tech-mobile.png` · Bedeutung: Technik Außendienst/Mobil

```
An upright smartphone, body dark navy (#26324a), screen bright cyan (#3fc7e8) showing one simple white location pin. Single flat vector game icon, centred, filling about 80% of a square canvas. Bold simple silhouette, thick dark navy outline (#1f2a3a) of even width, flat colour fills with at most one lighter highlight shape, no gradients, no texture, no drop shadow, no background shape or circle behind the icon. Must stay instantly recognisable when printed 4 mm wide. Plain pure white background (#ffffff). Absolutely no text, no letters, no numbers, no logos, no watermark. Square format 1:1.
```


## Marker und Werte

### 🎫 Ticket / Ticket

Datei: `ticket.png` · Bedeutung: Support-Ticket (Minuspunkt am Ende)

```
A single admission-style ticket stub tilted slightly, warm amber yellow (#f2a81d), with a notch on each short side and a dashed perforation line near one end; one small red alarm dot (#d9363e) in a corner. Single flat vector game icon, centred, filling about 80% of a square canvas. Bold simple silhouette, thick dark navy outline (#1f2a3a) of even width, flat colour fills with at most one lighter highlight shape, no gradients, no texture, no drop shadow, no background shape or circle behind the icon. Must stay instantly recognisable when printed 4 mm wide. Plain pure white background (#ffffff). Absolutely no text, no letters, no numbers, no logos, no watermark. Square format 1:1.
```

### ★ Siegpunkt / Victory point

Datei: `victory-point.png` · Bedeutung: Siegpunkt

```
A plump five-pointed star with softly rounded tips, rich gold (#e0a810), one lighter gold facet highlight. Single flat vector game icon, centred, filling about 80% of a square canvas. Bold simple silhouette, thick dark navy outline (#1f2a3a) of even width, flat colour fills with at most one lighter highlight shape, no gradients, no texture, no drop shadow, no background shape or circle behind the icon. Must stay instantly recognisable when printed 4 mm wide. Plain pure white background (#ffffff). Absolutely no text, no letters, no numbers, no logos, no watermark. Square format 1:1.
```

### 🔧 Customizing / Customizing

Datei: `customizing.png` · Bedeutung: Customizing-Marker auf Verträgen

```
A single open-end wrench lying diagonally from lower left to upper right, steel blue-grey (#7f8fa3) with a lighter highlight stripe. Single flat vector game icon, centred, filling about 80% of a square canvas. Bold simple silhouette, thick dark navy outline (#1f2a3a) of even width, flat colour fills with at most one lighter highlight shape, no gradients, no texture, no drop shadow, no background shape or circle behind the icon. Must stay instantly recognisable when printed 4 mm wide. Plain pure white background (#ffffff). Absolutely no text, no letters, no numbers, no logos, no watermark. Square format 1:1.
```

### 🧬 Datenmodelländerung / Data-model change

Datei: `data-model-change.png` · Bedeutung: Datenmodelländerung (verdoppelt die Migration)

```
A database cylinder (three stacked discs) in magenta (#b0307a) with a bold white circular two-arrow refresh symbol on its front. Single flat vector game icon, centred, filling about 80% of a square canvas. Bold simple silhouette, thick dark navy outline (#1f2a3a) of even width, flat colour fills with at most one lighter highlight shape, no gradients, no texture, no drop shadow, no background shape or circle behind the icon. Must stay instantly recognisable when printed 4 mm wide. Plain pure white background (#ffffff). Absolutely no text, no letters, no numbers, no logos, no watermark. Square format 1:1.
```

### ⚙ Entwicklungskosten / Ship cost

Datei: `ship-cost.png` · Bedeutung: Kosten zum Entwickeln

```
A single cog wheel with eight square teeth and a round hole, charcoal grey (#4b5563). Single flat vector game icon, centred, filling about 80% of a square canvas. Bold simple silhouette, thick dark navy outline (#1f2a3a) of even width, flat colour fills with at most one lighter highlight shape, no gradients, no texture, no drop shadow, no background shape or circle behind the icon. Must stay instantly recognisable when printed 4 mm wide. Plain pure white background (#ffffff). Absolutely no text, no letters, no numbers, no logos, no watermark. Square format 1:1.
```

### 💰 Lizenzgebühr / License fee

Datei: `license-fee.png` · Bedeutung: Karten beim Verkauf

```
A tied money sack with a round belly, leaf green (#2e9a5a), the cord at the top in darker green, one gold coin leaning against it. Single flat vector game icon, centred, filling about 80% of a square canvas. Bold simple silhouette, thick dark navy outline (#1f2a3a) of even width, flat colour fills with at most one lighter highlight shape, no gradients, no texture, no drop shadow, no background shape or circle behind the icon. Must stay instantly recognisable when printed 4 mm wide. Plain pure white background (#ffffff). Absolutely no text, no letters, no numbers, no logos, no watermark. Square format 1:1.
```

### 🔁 Wartung / Maintenance

Datei: `maintenance.png` · Bedeutung: Karten bei jedem Review

```
Two curved arrows chasing each other in a closed circle, teal (#12857a). Single flat vector game icon, centred, filling about 80% of a square canvas. Bold simple silhouette, thick dark navy outline (#1f2a3a) of even width, flat colour fills with at most one lighter highlight shape, no gradients, no texture, no drop shadow, no background shape or circle behind the icon. Must stay instantly recognisable when printed 4 mm wide. Plain pure white background (#ffffff). Absolutely no text, no letters, no numbers, no logos, no watermark. Square format 1:1.
```

### ✋ Handkarten / Hand cards

Datei: `hand.png` · Bedeutung: Handkarten (= Geld)

```
A fan of three playing cards held upright and slightly spread, card backs navy (#1f3864) with a thin white border, no hand visible. Single flat vector game icon, centred, filling about 80% of a square canvas. Bold simple silhouette, thick dark navy outline (#1f2a3a) of even width, flat colour fills with at most one lighter highlight shape, no gradients, no texture, no drop shadow, no background shape or circle behind the icon. Must stay instantly recognisable when printed 4 mm wide. Plain pure white background (#ffffff). Absolutely no text, no letters, no numbers, no logos, no watermark. Square format 1:1.
```

### 🏆 Auszeichnung / Award

Datei: `award.png` · Bedeutung: Auszeichnung

```
A classic two-handled trophy cup on a short square base, bronze-orange (#c27a2c) with a lighter highlight. Single flat vector game icon, centred, filling about 80% of a square canvas. Bold simple silhouette, thick dark navy outline (#1f2a3a) of even width, flat colour fills with at most one lighter highlight shape, no gradients, no texture, no drop shadow, no background shape or circle behind the icon. Must stay instantly recognisable when printed 4 mm wide. Plain pure white background (#ffffff). Absolutely no text, no letters, no numbers, no logos, no watermark. Square format 1:1.
```
