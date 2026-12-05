# Illustrationen im 3D-Animationsfilm-Stil — Probelauf (8 Karten)

Ziel: Prüfen, ob der Stil (wie die Referenz: weiche 3D-Figuren, große ausdrucksstarke Augen, warmes Licht) auf den kleinen Kartenflächen funktioniert und ob Figuren über mehrere Bilder gleich bleiben.

## So gehst du vor

1. Jeden Prompt unten **zusammen mit dem Stil-Block** in den Bildgenerator geben (Stil-Block ans Ende anhängen).
2. **Format:**
   - Midjourney: Mitarbeiterkarten `--ar 13:5`, alle anderen `--ar 19:10` (entspricht den Bildflächen auf den Karten).
   - ChatGPT/DALL·E und andere ohne freies Format: **Querformat 3:2**; das Motiv soll im mittleren Streifen liegen, ich schneide oben und unten zu.
3. Pro Karte 2–4 Varianten erzeugen, die beste als PNG speichern, Dateiname wie in der Tabelle (z. B. `junior-developer.png`).
4. Bilder in den Ordner `art_raster/` legen (neben `art/`). Den Rest — Zuschnitt, Größen für Druck (300 dpi) und Web, Einbau in PnP, Druckexport und Browser-Spiel — übernehme ich.

**Worauf beim Auswählen achten:** Ist das Motiv bei ca. 5 × 2 cm noch klar erkennbar? Ruhiger Hintergrund? Kein Text im Bild (Generatoren erzeugen Buchstabensalat; das Spiel ist bewusst sprachneutral)?

## Stil-Block (an jeden Prompt anhängen)

```
Stylized 3D animated feature film look: soft rounded shapes, large expressive eyes, slightly exaggerated proportions, subsurface skin shading, detailed but soft hair and fabric. Warm cinematic key light with a soft rim light, gentle shallow depth of field. Cozy, saturated but not garish colours. One clear focal subject, simple uncluttered background, readable at small size. Humorous, good-natured office satire. No text, no letters, no numbers, no logos, no watermark.
```

## Wiederkehrende Elemente (für einheitliche Bilder)

- **Die Firma:** modernes, etwas zu volles Großraumbüro eines mittelständischen Softwarehauses; Akzentfarbe **Dunkelblau** (Tassen, Hoodies, Monitorränder), Zimmerpflanzen, Haftnotizen.
- **Die Software BIS:** nur als abstrakte Karten-/Leitungsansichten auf Monitoren (Linien, Punkte, Kartenausschnitt) — nie mit lesbarer Schrift.
- **Kunden:** Versorger (Strom, Gas, Wasser, Fernwärme, Glasfaser) in kleinen deutschen Orten: Strommasten, Wassertürme, Kirchturm, Fachwerk, grüne Hügel.
- **Figuren:** jede Karte zeigt eine eigene Person; Geschlecht wie im deutschen Kartennamen (Senior-*Beraterin* = Frau). Vielfältige Hauttöne und Altersstufen über das ganze Deck.

## Die 8 Probekarten

| # | Karte (Dateiname) | Kartentyp / Format | Prompt |
|---|---|---|---|
| 1 | Junior-Entwickler (`junior-developer.png`) | Mitarbeiter · 13:5 | `A young, slightly overwhelmed junior software developer in his early twenties sits at a cluttered desk in an open-plan office, hoodie in navy blue, holding a comically huge coffee mug with both hands. Two monitors show abstract colourful map lines and code-like blocks without readable text. Sticky notes everywhere on the monitor frame. Window with soft daylight behind him. Wide shot, character on the left third.` |
| 2 | Support-Mitarbeiter (`support-agent.png`) | Mitarbeiter · 13:5 | `A friendly, calm support agent in his thirties with a headset, smiling patiently while three phones and a laptop light up around him with little red alert bubbles. He gives a reassuring thumbs-up. Small stack of paper tickets on the desk being neatly crossed off. Open-plan office background softly blurred.` |
| 3 | Senior-Beraterin (`senior-consultant.png`) | Mitarbeiter · 13:5 | `A confident senior consultant woman in her fifties with short grey hair and stylish glasses, wearing a blazer, standing next to a flip chart with a simple hand-drawn diagram of boxes and arrows (no text). She points at the diagram with a marker and raises one eyebrow knowingly. Meeting room with a large window, warm light.` |
| 4 | Der Kollege, der das alte Datenmodell versteht (`the-colleague-who-understands-the-old-data-model.png`) | Mitarbeiter · 13:5 | `An older, wise IT veteran with a grey beard and cardigan sits in a dim corner office surrounded by towers of dusty folders, floppy disks and a huge tangled printed database diagram pinned to the wall like a conspiracy board with red strings. A small cobweb in the corner. He smiles serenely, the only one who understands it all. Warm desk lamp light.` |
| 5 | Stadtwerke Kleinkleckersdorf (`municipal-utility-kleinkleckersdorf.png`) | Kunde · 19:10 | `A tiny, charming German village on green rolling hills: a handful of houses with red roofs, a small church tower, an old water tower and a wooden power line pole with sagging cables. A cow looks on curiously. Bright summer sky with a few fluffy clouds. Peaceful, slightly sleepy atmosphere. Wide landscape, no people in focus.` |
| 6 | Telko-Riese (`telecom-giant.png`) | Kunde · 19:10 | `A towering, gleaming corporate skyscraper headquarters of a giant telecom company, topped with antennas and satellite dishes, dwarfing a tiny delivery van and a few small people in front of it. A huge fibre-optic cable bundle glows as it runs into the building. Slightly intimidating low-angle view, blue evening sky with glowing windows.` |
| 7 | Bagger findet Leitung (`excavator-finds-the-cable.png`) | Ereignis · 19:10 | `A small yellow excavator at a roadside construction trench has just lifted a thick cable out of the ground, the cable sparking slightly. The excavator driver leans out of the cab with a shocked face, while a surveyor next to the trench stares at a tablet showing a map where the cable line is drawn two metres off. Comic timing, bright daylight, traffic cones.` |
| 8 | Ticketheld (`ticket-hero.png`) | Auszeichnung · 19:10 | `A proud office worker stands like a superhero on top of a neat, empty desk, cape made from a blue office blanket, fists on hips, while a paper shredder at their feet has just eaten a long stream of paper tickets. Colleagues in the blurred background applaud. A small golden trophy on the desk. Triumphant warm backlight.` |

## Was ich danach prüfe

- Wirkung in Originalgröße auf der Karte (PnP-PDF und Browser-Spiel) neben den bisherigen SVG-Karten.
- Ob die Bilder untereinander stimmig wirken (Licht, Farbstimmung, Figurenstil).
- Dateigröße: Web-Version als WebP/JPG (~30–60 KB pro Bild), Druckversion in voller Auflösung.

Wenn der Probelauf überzeugt, schreibe ich die Prompts für die restlichen 131 Illustrationen im gleichen Schema.
