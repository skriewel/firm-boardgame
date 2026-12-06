# Illustrationen im flachen Vektor-Stil — Prompts

Stil festgelegt nach den Tests vom Dezember 2026: flache, weich schattierte Vektor-Illustration wie die Testbilder „Junior-Entwickler (NullReferenceException)“ und „Bug-Suche mit Lupe“. Passt zu den Kartenrahmen und Symbolen, bleibt klein lesbar und lässt sich Karte für Karte gegen die bisherigen SVGs austauschen.

## So gehst du vor

1. Prompt der Karte + **Stil-Block** + **Farbzeile** der Kartenart zusammen in den Bildgenerator geben.
2. **Format:** Mitarbeiterkarten **13:5** (z. B. 2000 × 770 px, Midjourney `--ar 13:5`), alle anderen Karten **19:10** (z. B. 1900 × 1000 px, `--ar 19:10`). Generatoren ohne freies Format: breitestes Querformat wählen, Motiv im mittleren Streifen; ich schneide zu.
3. Beste Variante als PNG/WebP unter dem Dateinamen der Karte in `art_raster/` speichern (z. B. `consultant.png`). Zuschnitt, Druck- und Webgrößen und den Einbau übernehme ich.

Beim Auswählen prüfen: Motiv bei ca. 5 × 2 cm klar erkennbar? **Kein Text** im Bild? Hintergrundfarbe passend zur Kartenart?

## Stil-Block (immer anhängen)

```
Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One character on the left third, one clear prop or scene on the right, generous empty space, plain softly lit background in a single hue with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens show only coloured bars, lines, dots or simple map shapes.
```

## Farbzeile je Kartenart (anhängen)

Hintergrund in einer **hellen, weichen Tönung** der Rahmenfarbe; Kleidung der Figur gern im kräftigen Ton derselben Farbe.

| Kartenart | Farbzeile |
|---|---|
| Standardentwicklung | `Background: soft light blue (#cfe0f5), character wears blue (#2f6fb5).` |
| Projektentwicklung | `Background: soft light peach-orange (#f7dccd), character wears burnt orange (#c0562b).` |
| Beratung | `Background: soft light mint green (#d3ecdf), character wears green (#2c8a5a).` |
| Vertrieb | `Background: soft light warm gold (#f3e6c4), character wears mustard gold (#b5892f).` |
| Support | `Background: soft light lavender (#e3d8f0), character wears purple (#7b4fa8).` |
| Projektleitung | `Background: soft light grey-blue (#dde1e6), character wears slate grey (#5b6470).` |
| Kunden | `Background: soft sky and landscape tones; accent colour <Kundentyp-Farbe>.` (Stadtwerke #3a8f6b, Regionalversorger #2f6fb5, Netzbetreiber #26324a, Glasfaser #d06a2b, Abwasser #3c8aa6, Telko #8a3a7a, Ingenieurbüro #6b7b2a, IT-Dienstleister #4a5a8a) |
| Ereignisse | `Background: soft light coral red (#f2d3d3), accent red (#a33b3b).` |
| Auszeichnungen | `Background: soft light gold with gentle rays (#f6ebc8), accent gold (#b08a1e).` |
| Quartale | `Background: soft light slate (#d9dee4), accent dark slate (#2c3e50).` |

## Karten-Prompts (Probelauf)

| # | Karte (Dateiname) | Format | Prompt |
|---|---|---|---|
| 1 | Berater (`consultant.png`) | 13:5 | `A confident consultant in his thirties with a neat beard, rolled-up sleeves and a laptop bag over his shoulder, presenting cheerfully to the viewer while pointing at a flip chart with a simple diagram of boxes and arrows. A second, much more complicated diagram is peeking out from behind the flip chart.` |
| 2 | Junior-Entwickler (`junior-developer.png`) | 13:5 | `A young, slightly overwhelmed junior developer in a hoodie sits at a desk, head resting on one hand, shrugging helplessly at a monitor that shows coloured code bars and one big red error bar. A coffee mug with steam and two sticky notes on the monitor.` |
| 3 | Support-Mitarbeiter (`support-agent.png`) | 13:5 | `A calm, friendly support agent with a headset gives a reassuring thumbs-up while three phones around him light up with little red alert bubbles. On the desk, a short stack of paper tickets, the top one being ticked off with a big green check mark.` |
| 4 | Senior-Beraterin (`senior-consultant.png`) | 13:5 | `A confident senior consultant woman in her fifties with short grey hair, stylish glasses and a blazer, raising one eyebrow knowingly and holding up a tablet that shows a simple chart going up. A small potted plant and a takeaway coffee cup beside her.` |
| 5 | Der Kollege, der das alte Datenmodell versteht (`the-colleague-who-understands-the-old-data-model.png`) | 13:5 | `An older, serene IT veteran with a grey beard and a cardigan stands in front of a wall covered with a huge tangled diagram of boxes connected by red strings like a conspiracy board, calmly pointing at one box. A floppy disk and a small cobweb in the corner.` |
| 6 | Stadtwerke Kleinkleckersdorf (`municipal-utility-kleinkleckersdorf.png`) | 19:10 | `A tiny, charming German village on green rolling hills: a few houses with red roofs, a small church tower, an old water tower and a wooden power pole with sagging cables. A curious cow in the foreground. Bright summer day, fluffy clouds.` |
| 7 | Bagger findet Leitung (`excavator-finds-the-cable.png`) | 19:10 | `A small yellow excavator at a roadside trench has just lifted a thick cable out of the ground, with tiny sparks. The driver leans out of the cab with a shocked face; next to the trench, a surveyor holds a tablet showing a map line drawn clearly beside the real cable. Traffic cones.` |
| 8 | Ticketheld (`ticket-hero.png`) | 19:10 | `A proud office worker stands like a superhero on an empty, tidy desk, a blue office blanket as a cape, fists on hips, while a paper shredder at their feet swallows a long stream of paper tickets. A small golden trophy on the desk, confetti in the air.` |

### Beispiel: vollständiger Prompt für den Berater

```
A confident consultant in his thirties with a neat beard, rolled-up sleeves and a laptop bag over his shoulder, presenting cheerfully to the viewer while pointing at a flip chart with a simple diagram of boxes and arrows. A second, much more complicated diagram is peeking out from behind the flip chart. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One character on the left third, one clear prop or scene on the right, generous empty space, plain softly lit background in a single hue with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens show only coloured bars, lines, dots or simple map shapes. Background: soft light mint green (#d3ecdf), character wears green (#2c8a5a). Wide banner format 13:5.
```

Das Bug-Suche-Motiv aus dem Test passt besser zu **QS / Testing** (Erweiterung) — dafür später mit Support-Lila oder eigener Farbe neu erzeugen.

Wenn der Probelauf überzeugt, schreibe ich die Prompts für alle übrigen Karten im gleichen Schema.
