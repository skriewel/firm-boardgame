# Raus damit! — Bild-Prompts für alle Karten

Erzeugt von `make_prompts.py` aus den Kartendaten (nicht von Hand bearbeiten, sondern dort ändern und neu erzeugen).
177 Illustrationen. Stil: flache, weich schattierte Vektor-Illustration (siehe `illustrationen_probelauf.md`).

## Anleitung

- Jeder Block unten ist ein **fertiger Prompt** (Motiv + Stil + Farbe + Format) zum Kopieren.
- **Format:** Mitarbeiter **13:5** (z. B. 2000 × 770 px, Midjourney `--ar 13:5`), alle anderen **19:10** (z. B. 1900 × 1000 px, `--ar 19:10`).
- Ergebnis als PNG/WebP unter dem angegebenen **Dateinamen** in `assets/art_raster/` speichern. Zuschnitt und Einbau übernimmt Claude.
- Beim Auswählen prüfen: klein noch erkennbar, **kein Text** im Bild, Hintergrundfarbe passt zur Kartenart.
- Mehrere Karten mit gleichem Namen (z. B. 4× Junior-Entwickler) teilen sich ein Bild.

## Inhalt

- [Mitarbeiter](#mitarbeiter) — 26
- [Rollen (Grundspiel)](#rollen-grundspiel) — 6
- [Rollen (Erweiterung)](#rollen-erweiterung) — 4
- [Kunden (Grundspiel)](#kunden-grundspiel) — 30
- [Kunden (Erweiterung)](#kunden-erweiterung) — 10
- [Ereignisse (Grundspiel)](#ereignisse-grundspiel) — 12
- [Ereignisse (Erweiterung)](#ereignisse-erweiterung) — 11
- [Auszeichnungen (Grundspiel)](#auszeichnungen-grundspiel) — 9
- [Auszeichnungen (Erweiterung)](#auszeichnungen-erweiterung) — 7
- [Quartale](#quartale) — 4
- [Zielvereinbarungen (Erweiterung)](#zielvereinbarungen-erweiterung) — 13
- [Jahresmottos (Erweiterung)](#jahresmottos-erweiterung) — 7
- [Auszeichnungen (Hotfix)](#auszeichnungen-hotfix) — 2
- [Ereignisse (Hotfix)](#ereignisse-hotfix) — 4
- [Zielvereinbarungen (Hotfix)](#zielvereinbarungen-hotfix) — 4
- [Jahresmottos (Hotfix)](#jahresmottos-hotfix) — 4
- [Rollen (Testfall)](#rollen-testfall) — 2
- [Auszeichnungen (Testfall)](#auszeichnungen-testfall) — 1
- [Mitarbeiter (Testfall)](#mitarbeiter-testfall) — 21

## Mitarbeiter

### Junior-Entwickler / Junior Developer
Datei: `junior-developer.png` · Format 13:5 · Standardentwickler

```
A young, slightly overwhelmed junior developer in a hoodie sits at a desk, head resting on one hand, shrugging helplessly at a monitor with coloured code bars and one big red error bar. A steaming coffee mug and two sticky notes on the monitor. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light blue (#cfe0f5); main character wears blue (#2f6fb5). Wide banner format 13:5.
```

### Senior-Entwickler / Senior Developer
Datei: `senior-developer.png` · Format 13:5 · Standardentwickler

```
A relaxed senior developer in his forties with headphones around his neck leans back in his chair, hands behind his head, while three monitors behind him show neat green code bars and a green check mark. A rubber duck sits on the desk. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light blue (#cfe0f5); main character wears blue (#2f6fb5). Wide banner format 13:5.
```

### Datenmodell-Architektin / Data Model Architect
Datei: `data-model-architect.png` · Format 13:5 · Standardentwickler

```
A focused data model architect woman with a high ponytail arranges floating coloured table boxes connected by lines in the air like a puzzle, one box with a small DNA double helix symbol. Calm, precise, slightly proud expression. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light blue (#cfe0f5); main character wears blue (#2f6fb5). Wide banner format 13:5.
```

### Der Kollege, der das alte Datenmodell versteht / The Colleague Who Understands the Old Data Model
Datei: `the-colleague-who-understands-the-old-data-model.png` · Format 13:5 · Standardentwickler

```
An older, serene IT veteran with a grey beard and a cardigan stands in front of a wall covered with a huge tangled diagram of boxes connected by red strings like a conspiracy board, calmly pointing at one box. A floppy disk and a small cobweb in the corner. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light blue (#cfe0f5); main character wears blue (#2f6fb5). Wide banner format 13:5.
```

### Werkstudent / Working Student
Datei: `working-student.png` · Format 13:5 · Standardentwickler

```
A cheerful working student with a backpack and a university scarf types on a laptop with one hand while holding a thick textbook in the other; a wall calendar behind him shows the last day circled in red. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light blue (#cfe0f5); main character wears blue (#2f6fb5). Wide banner format 13:5.
```

### App-Entwicklerin / App Developer
Datei: `app-developer.png` · Format 13:5 · Standardentwickler

```
A young app developer woman with colourful sneakers holds a smartphone up proudly, the screen showing simple app tiles; floating around her are small phone and tablet outlines with map pins. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light blue (#cfe0f5); main character wears blue (#2f6fb5). Wide banner format 13:5.
```

### Projektentwickler / Project Developer
Datei: `project-developer.png` · Format 13:5 · Projektentwickler

```
A practical project developer in a work vest with a laptop under his arm stands at a customer site next to a utility control cabinet, tightening a big friendly wrench symbol onto a software window on his laptop. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light peach-orange (#f7dccd); main character wears burnt orange (#c0562b). Wide banner format 13:5.
```

### Schnittstellenspezialistin / Interface Specialist
Datei: `interface-specialist.png` · Format 13:5 · Projektentwickler

```
An interface specialist woman stands between two very different computer systems and confidently plugs two oversized cables together with a satisfying spark; tidy cable bundles around her. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light peach-orange (#f7dccd); main character wears burnt orange (#c0562b). Wide banner format 13:5.
```

### Skriptzauberer / Script Wizard
Datei: `script-wizard.png` · Format 13:5 · Projektentwickler

```
A grinning script wizard in a hoodie with a pointed wizard hat waves a glowing keyboard like a magic wand; little scroll-shaped code snippets fly around, one of them with a small smoking crack. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light peach-orange (#f7dccd); main character wears burnt orange (#c0562b). Wide banner format 13:5.
```

### Azubi Geoinformatik / GIS Apprentice
Datei: `gis-apprentice.png` · Format 13:5 · Projektentwickler

```
An eager GIS apprentice in his first week holds a big paper map upside down and studies it seriously, a tablet with a digital map under his arm; a patient older colleague's hand turns the map around. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light peach-orange (#f7dccd); main character wears burnt orange (#c0562b). Wide banner format 13:5.
```

### Der Feierabend-Hotfixer / After-Hours Hotfixer
Datei: `after-hours-hotfixer.png` · Format 13:5 · Projektentwickler

```
A tired but determined hotfixer at night in a dark office, lit only by his monitor and a desk lamp, fixing a bug with a soldering-iron-like cursor; the wall clock shows late night, an empty pizza box beside him. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light peach-orange (#f7dccd); main character wears burnt orange (#c0562b). Wide banner format 13:5.
```

### Berater / Consultant
Datei: `consultant.png` · Format 13:5 · Berater

```
A confident consultant in his thirties with a neat beard, rolled-up sleeves and a laptop bag over his shoulder, presenting cheerfully while pointing at a flip chart with a simple diagram of boxes and arrows. A second, much more complicated diagram peeks out from behind the flip chart. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light mint green (#d3ecdf); main character wears green (#2c8a5a). Wide banner format 13:5.
```

### Senior-Beraterin / Senior Consultant
Datei: `senior-consultant.png` · Format 13:5 · Berater

```
A confident senior consultant woman in her fifties with short grey hair, stylish glasses and a blazer raises one eyebrow knowingly and holds up a tablet showing a simple chart going up. A small potted plant and a takeaway coffee cup beside her. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light mint green (#d3ecdf); main character wears green (#2c8a5a). Wide banner format 13:5.
```

### Außendienst-Berater / Field Service Consultant
Datei: `field-service-consultant.png` · Format 13:5 · Berater

```
A field service consultant in a rain jacket and boots stands next to a muddy utility vehicle in a field, showing a rugged tablet with a map to a worker in a hard hat; a smartphone in his chest pocket. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light mint green (#d3ecdf); main character wears green (#2c8a5a). Wide banner format 13:5.
```

### Branchenkennerin / Industry Expert
Datei: `industry-expert.png` · Format 13:5 · Berater

```
An experienced industry expert woman with silver-streaked hair stands in front of a small row of utility icons as 3D objects (power pylon, gas flame, water drop, district heating pipe) and calmly explains them, holding one tiny model pylon in her hand. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light mint green (#d3ecdf); main character wears green (#2c8a5a). Wide banner format 13:5.
```

### Vertriebler / Sales Rep
Datei: `sales-rep.png` · Format 13:5 · Vertriebler

```
An energetic sales rep in a suit with a loosened tie shakes hands enthusiastically with a customer while handing over a contract folder with his other hand; a big confident grin. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light warm gold (#f3e6c4); main character wears mustard gold (#b5892f). Wide banner format 13:5.
```

### Key-Account-Managerin / Key Account Manager
Datei: `key-account-manager.png` · Format 13:5 · Vertriebler

```
A poised key account manager woman in a smart suit walks with a large, important-looking customer through a hallway, carrying a gift basket; a golden star pin on her lapel. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light warm gold (#f3e6c4); main character wears mustard gold (#b5892f). Wide banner format 13:5.
```

### Messestand-Held / Trade Fair Booth Hero
Datei: `trade-fair-booth-hero.png` · Format 13:5 · Vertriebler

```
A trade fair booth hero stands at a small exhibition booth with a roll-up banner showing only a map pattern, handing out branded pens and a bowl of sweets to a queue of visitors, wearing a lanyard and a huge smile. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light warm gold (#f3e6c4); main character wears mustard gold (#b5892f). Wide banner format 13:5.
```

### Pre-Sales-Demozauberer / Pre-Sales Demo Magician
Datei: `pre-sales-demo-magician.png` · Format 13:5 · Vertriebler

```
A pre-sales demo magician in a cape-like blazer presents a laptop to an amazed customer as sparkles and a rabbit pop out of the screen; behind the laptop, a hidden sticky note covers a cable held together with tape. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light warm gold (#f3e6c4); main character wears mustard gold (#b5892f). Wide banner format 13:5.
```

### Support-Mitarbeiter / Support Agent
Datei: `support-agent.png` · Format 13:5 · Supportler

```
A calm, friendly support agent with a headset gives a reassuring thumbs-up while three phones around him light up with little red alert bubbles. On the desk, a short stack of paper tickets, the top one ticked off with a big green check mark. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light lavender (#e3d8f0); main character wears purple (#7b4fa8). Wide banner format 13:5.
```

### 2nd-Level-Support / 2nd-Level Support
Datei: `2nd-level-support.png` · Format 13:5 · Supportler

```
A determined 2nd-level support technician with rolled-up sleeves and a headset dives into an open server rack with a flashlight, two paper tickets clipped to his belt being solved at once. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light lavender (#e3d8f0); main character wears purple (#7b4fa8). Wide banner format 13:5.
```

### Hotline-Heldin / Hotline Hero
Datei: `hotline-hero.png` · Format 13:5 · Supportler

```
A hotline hero woman with a headset and a small superhero cape answers two phones at once, one on each ear, catching a flying paper ticket from a neighbouring desk with a confident wink. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light lavender (#e3d8f0); main character wears purple (#7b4fa8). Wide banner format 13:5.
```

### Die Person, die noch das Confluence-Passwort hat / The Person Who Still Has the Confluence Password
Datei: `the-person-who-still-has-the-confluence-password.png` · Format 13:5 · Supportler

```
A mysterious, smug office worker in a cardigan sits in a corner holding up a tiny golden key, while a crowd of colleagues behind a glass door looks at them pleadingly; a dusty wiki binder on the desk. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light lavender (#e3d8f0); main character wears purple (#7b4fa8). Wide banner format 13:5.
```

### Projektleiter / Project Manager
Datei: `project-manager.png` · Format 13:5 · Projektleiter

```
A busy project manager holding a clipboard and a coffee gently wakes up a sleeping developer at his desk by tapping a bell; a kanban board with sticky notes in the background. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light grey-blue (#dde1e6); main character wears slate grey (#5b6470). Wide banner format 13:5.
```

### Scrum Master
Datei: `scrum-master.png` · Format 13:5 · Projektleiter

```
A cheerful scrum master with a beanie stands at a whiteboard full of colourful sticky notes, holding a timer in one hand and a soft toy ball in the other, energising a small standing team. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light grey-blue (#dde1e6); main character wears slate grey (#5b6470). Wide banner format 13:5.
```

### Gantt-Künstlerin / Gantt Artist
Datei: `gantt-artist.png` · Format 13:5 · Projektleiter

```
A gantt artist woman with paint-stained sleeves paints an enormous, beautiful Gantt chart of coloured bars on a wall like a mural, standing on a small ladder with a palette of bar colours. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light grey-blue (#dde1e6); main character wears slate grey (#5b6470). Wide banner format 13:5.
```


## Rollen (Grundspiel)

### Standardentwicklung / Standard Development
Datei: `standard-development.png` · Format 19:10 · Standardentwickler

```
A small team of developers in blue hoodies proudly lift a large glowing product box onto a shelf where other product boxes stand in a neat row, high-fiving each other. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light blue (#cfe0f5); main character wears blue (#2f6fb5). Wide banner format 19:10.
```

### Projektentwicklung / Project Development
Datei: `project-development.png` · Format 19:10 · Projektentwickler

```
A project development team in orange work vests builds a bespoke bridge of software blocks between a standard product box and a customer's quirky house, using wrenches and lots of tape. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light peach-orange (#f7dccd); main character wears burnt orange (#c0562b). Wide banner format 19:10.
```

### Vertrieb / Sales
Datei: `sales.png` · Format 19:10 · Vertriebler

```
A sales team in gold ties stands in front of a customer's building, presenting a beautiful product roadmap poster with icons on a timeline, one of the icons conspicuously still under construction with scaffolding. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light warm gold (#f3e6c4); main character wears mustard gold (#b5892f). Wide banner format 19:10.
```

### Beratung / Consulting
Datei: `consulting.png` · Format 19:10 · Berater

```
A consulting team in green blazers sits at a meeting table with a customer, drawing simple boxes and arrows on a whiteboard; a big stack of slide printouts and a coffee pot on the table. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light mint green (#d3ecdf); main character wears green (#2c8a5a). Wide banner format 19:10.
```

### Projektleitung / Project Management
Datei: `project-management.png` · Format 19:10 · Projektleiter

```
A project management lead in a grey vest conducts a small orchestra of office workers with a pen as a baton; the sheet music is a timeline chart. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light grey-blue (#dde1e6); main character wears slate grey (#5b6470). Wide banner format 19:10.
```

### Support
Datei: `support.png` · Format 19:10 · Supportler

```
A support team in purple polo shirts at a row of desks with headsets, a big wall board of tickets shrinking from a tall pile to a small one, a team member ringing a small bell in celebration. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light lavender (#e3d8f0); main character wears purple (#7b4fa8). Wide banner format 19:10.
```


## Rollen (Erweiterung)

### QS / Test / QA / Testing
Datei: `qa-testing.png` · Format 19:10 · Supportler

```
A thoughtful tester with glasses and a beard studies a code window through a big magnifying glass that reveals a small green bug, stroking his chin with a slightly suspicious expression. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light lavender (#e3d8f0); main character wears purple (#7b4fa8). Wide banner format 19:10.
```

### Technische Projektleitung / Technical Project Lead
Datei: `technical-project-lead.png` · Format 19:10 · Projektentwickler

```
A technical project lead woman in an orange vest stands on a small platform between developers and a customer site, pointing with a laser pointer at a technical blueprint of connected boxes. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light peach-orange (#f7dccd); main character wears burnt orange (#c0562b). Wide banner format 19:10.
```

### Verwaltung / Administration
Datei: `administration.png` · Format 19:10 · Projektleiter

```
A friendly administration clerk in grey sits at a very tidy desk with neatly stacked folders, a stamp and a big binder, smiling while sliding a pre-filled form across the desk; a small cactus in a pot. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light grey-blue (#dde1e6); main character wears slate grey (#5b6470). Wide banner format 19:10.
```

### Produktmanagement / Product Management
Datei: `product-management.png` · Format 19:10 · Standardentwickler

```
A product manager woman in blue stands on a hill holding a telescope pointed at a horizon of small floating product feature icons, with a winding road map path leading to them. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light blue (#cfe0f5); main character wears blue (#2f6fb5). Wide banner format 19:10.
```


## Kunden (Grundspiel)

### Stadtwerke Hintertupfingen / Municipal Utility Hintertupfingen
Datei: `municipal-utility-hintertupfingen.png` · Format 19:10 · Kleines Stadtwerk

```
A tiny remote German village on a hill with a single church tower, a few houses and a lone power pole with one cable; a customer at the town hall window waves cheerfully at a delivery van that is already leaving. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #3a8f6b. Wide banner format 19:10.
```

### Stadtwerke Kleinkleckersdorf / Municipal Utility Kleinkleckersdorf
Datei: `municipal-utility-kleinkleckersdorf.png` · Format 19:10 · Kleines Stadtwerk

```
A tiny, charming German village on green rolling hills: a few houses with red roofs, a small church tower, an old water tower and a wooden power pole with sagging cables. A curious cow in the foreground. Bright summer day, fluffy clouds. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #3a8f6b. Wide banner format 19:10.
```

### Stadtwerke Schilda / Municipal Utility Schilda
Datei: `municipal-utility-schilda.png` · Format 19:10 · Kleines Stadtwerk

```
A whimsical small town where people carry sunlight into a windowless town hall in buckets and sacks; a gas holder, a water tower and a power pylon in the background. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #3a8f6b. Wide banner format 19:10.
```

### Stadtwerke Wolkenkuckucksheim / Municipal Utility Wolkenkuckucksheim
Datei: `municipal-utility-wolkenkuckucksheim.png` · Format 19:10 · Kleines Stadtwerk

```
A dreamy small town floating on soft clouds, with a power pylon and a district heating chimney puffing tiny heart-shaped clouds; a person with a tablet stands on a cloud looking at a map. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #3a8f6b. Wide banner format 19:10.
```

### Stadtwerke Bad Irgendwo / Municipal Utility Bad Irgendwo
Datei: `municipal-utility-bad-irgendwo.png` · Format 19:10 · Kleines Stadtwerk

```
A sleepy small spa town with a little fountain, a spa building with columns and a gas station sign shape without letters; elderly spa guests in bathrobes stroll past a water tower. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #3a8f6b. Wide banner format 19:10.
```

### Stadtwerke Oberunterdorf / Municipal Utility Oberunterdorf
Datei: `municipal-utility-oberunterdorf.png` · Format 19:10 · Kleines Stadtwerk

```
A small town that has a bit of everything crammed together: a power pylon, a gas holder, a water tower, a district heating plant and a tablet-holding mayor pointing at all of them with outstretched arms. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #3a8f6b. Wide banner format 19:10.
```

### Regionaler Stromversorger / Regional Electricity Supplier
Datei: `regional-electricity-supplier.png` · Format 19:10 · Regionalversorger

```
A modern regional electricity supplier building with solar panels on the roof, wind turbines on the hills and a row of power pylons leading towards it; a small control room window glows. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #2f6fb5. Wide banner format 19:10.
```

### Regionales Gasnetz / Regional Gas Network
Datei: `regional-gas-network.png` · Format 19:10 · Regionalversorger

```
A rural landscape with a yellow gas pipeline marker post, a small gas pressure station with pipes and a flame symbol on a cabinet; pipelines drawn faintly under the ground like a cutaway. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #2f6fb5. Wide banner format 19:10.
```

### Fernwärmeversorger / District Heating Provider
Datei: `district-heating-provider.png` · Format 19:10 · Regionalversorger

```
A compact district heating plant with a tall chimney puffing a little white steam, insulated pipes running to a row of cosy houses with warm glowing windows on a winter evening. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #2f6fb5. Wide banner format 19:10.
```

### Regionaler Wasserversorger / Regional Water Supplier
Datei: `regional-water-supplier.png` · Format 19:10 · Regionalversorger

```
A modern waterworks building next to a clear lake, a water tower and pipes, a technician in waders with a tablet checking a water sample in a glass. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #2f6fb5. Wide banner format 19:10.
```

### Regionaler Querverbund / Regional Multi-Utility
Datei: `regional-multi-utility.png` · Format 19:10 · Regionalversorger

```
A regional multi-utility campus with a power substation, a gas station, a fleet of vans and a small office building, all connected by colourful pipes and cables like a neat network. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #2f6fb5. Wide banner format 19:10.
```

### Bundesweiter Stromnetzbetreiber / National Power Grid Operator
Datei: `national-power-grid-operator.png` · Format 19:10 · Bundesweiter Netzbetreiber

```
A huge high-voltage transmission line marching over a mountain landscape, giant pylons dwarfing a small service helicopter; a sleek glass control centre in the valley. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #26324a. Wide banner format 19:10.
```

### Bundesweiter Gasnetzbetreiber / National Gas Transmission Operator
Datei: `national-gas-transmission-operator.png` · Format 19:10 · Bundesweiter Netzbetreiber

```
A massive gas compressor station with large pipes and valves in an open landscape, a long pipeline vanishing towards the horizon, tiny workers in hard hats. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #26324a. Wide banner format 19:10.
```

### Bundesweiter Wasserkonzern / National Water Group
Datei: `national-water-group.png` · Format 19:10 · Bundesweiter Netzbetreiber

```
A large water group headquarters with a reservoir dam, big pipes and a glass office tower reflecting the water; corporate but friendly. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #26324a. Wide banner format 19:10.
```

### Glasfaser-Startup „GlasFix“ / Fibre Startup 'GlasFix'
Datei: `fibre-startup-glasfix.png` · Format 19:10 · Glasfaser-Startup

```
A young fibre startup team in hoodies in a garage office surrounded by spools of colourful fibre-optic cable, celebrating with a cardboard box of share certificates and a bean bag. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #d06a2b. Wide banner format 19:10.
```

### Glasfaser-Ausbau Landkreis / County Fibre Rollout
Datei: `county-fibre-rollout.png` · Format 19:10 · Glasfaser-Startup

```
A rural county road with a trench being dug for fibre, a small excavator, orange cable ducts and a farmer on a tractor watching curiously; an hourglass on a road sign. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #d06a2b. Wide banner format 19:10.
```

### Glasfaser-Genossenschaft / Fibre Cooperative
Datei: `fibre-cooperative.png` · Format 19:10 · Glasfaser-Startup

```
Villagers in a friendly cooperative dig a fibre trench together with shovels along a village street, passing a bright orange cable duct hand to hand, a little festive flag line above them. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #d06a2b. Wide banner format 19:10.
```

### Glasfaser-Startup „Lichtgeschwindigkeit“ / Fibre Startup 'Lichtgeschwindigkeit'
Datei: `fibre-startup-lichtgeschwindigkeit.png` · Format 19:10 · Glasfaser-Startup

```
A fibre startup founder in sneakers races on an electric scooter while unrolling a glowing fibre cable behind him at high speed, motion lines, a rocket sticker on his laptop bag. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #d06a2b. Wide banner format 19:10.
```

### Abwasserzweckverband Mittelland / Wastewater Association Mittelland
Datei: `wastewater-association-mittelland.png` · Format 19:10 · Abwasserverband

```
A wastewater treatment plant with round clarifier basins seen from above at an angle, ducks swimming nearby; a committee of five people around a meeting table in a small building beside it, slowly passing papers. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #3c8aa6. Wide banner format 19:10.
```

### Abwasserzweckverband Unterland / Wastewater Association Unterland
Datei: `wastewater-association-unterland.png` · Format 19:10 · Abwasserverband

```
A wastewater pumping station in a low-lying marshland with reeds, a manhole cover and a technician with a tablet; a long committee table visible through the window. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #3c8aa6. Wide banner format 19:10.
```

### Wasser- und Abwasserverband / Water & Wastewater Board
Datei: `water-wastewater-board.png` · Format 19:10 · Abwasserverband

```
A board building with a large water drop sculpture in front, inside a long table of board members in suits with many folders, one of them yawning. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #3c8aa6. Wide banner format 19:10.
```

### Telko-Riese / Telecom Giant
Datei: `telecom-giant.png` · Format 19:10 · Telko-Riese

```
A towering, gleaming telecom headquarters with antennas and satellite dishes on top, dwarfing a tiny delivery van and a few small people in front; a thick glowing fibre bundle runs into the building. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #8a3a7a. Wide banner format 19:10.
```

### Telekommunikationskonzern / Telecom Group
Datei: `telecom-group.png` · Format 19:10 · Telko-Riese

```
A row of large glass telecom office buildings connected by sky bridges, with a giant pile of tender documents being wheeled in on a trolley. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #8a3a7a. Wide banner format 19:10.
```

### Landkreis-Verbund / County Consortium
Datei: `county-consortium.png` · Format 19:10 · Regionalversorger

```
Several small town halls of different villages joined by a big ribbon, their mayors around one table each holding a different utility icon object (pylon, water drop, fibre cable), trying to agree. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #2f6fb5. Wide banner format 19:10.
```

### Stadtwerke Krähwinkel / Municipal Utility Krähwinkel
Datei: `municipal-utility-kr-hwinkel.png` · Format 19:10 · Kleines Stadtwerk

```
A tiny crooked village with a leaning church tower and crows on the power line, the mayor running after a departing service car waving one more small request on a note. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #3a8f6b. Wide banner format 19:10.
```

### Gas- und Wärmegenossenschaft / Gas & Heat Cooperative
Datei: `gas-heat-cooperative.png` · Format 19:10 · Regionalversorger

```
A cooperative-owned small gas and heating plant in a village, residents in winter jackets warming their hands at a heating pipe with a small flame logo shape, a heat pump unit beside it. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #2f6fb5. Wide banner format 19:10.
```

### Regionaler Strom- und Glasfaserversorger / Regional Power & Fibre Supplier
Datei: `regional-power-fibre-supplier.png` · Format 19:10 · Regionalversorger

```
A regional utility worker on a cherry picker mounts both a power line and a bright orange fibre cable on the same pole, a van below with cable reels. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #2f6fb5. Wide banner format 19:10.
```

### Abwasserzweckverband Oberland / Wastewater Association Oberland
Datei: `wastewater-association-oberland.png` · Format 19:10 · Abwasserverband

```
A wastewater treatment plant high in the hills with mountains behind, cows grazing next to the clarifier basins, a committee meeting in a small hut with a flip chart. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #3c8aa6. Wide banner format 19:10.
```

### Funkturmbetreiber / Radio Tower Operator
Datei: `radio-tower-operator.png` · Format 19:10 · Telko-Riese

```
A tall radio tower on a hill with antennas, a technician climbing it with a safety harness, signal waves drawn around the top, a small service hut below. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #8a3a7a. Wide banner format 19:10.
```

### Großstadtwerke / Big-City Utility
Datei: `big-city-utility.png` · Format 19:10 · Bundesweiter Netzbetreiber

```
A big city skyline with power pylons, gas holders, district heating chimneys and water towers integrated among skyscrapers, a giant tender document stack in front of the utility headquarters. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #26324a. Wide banner format 19:10.
```


## Kunden (Erweiterung)

### Ingenieurbüro Eiche & Partner / Engineering Firm Oak & Partners
Datei: `engineering-firm-oak-partners.png` · Format 19:10 · Ingenieurbüro

```
An engineering firm's arborist with a tablet inspects a large oak tree next to an overhead power line, marking a branch with a tape; a small office building with a tree logo shape. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #6b7f2a. Wide banner format 19:10.
```

### Vermessung Lot & Söhne / Surveyors Plumb & Sons
Datei: `surveyors-plumb-sons.png` · Format 19:10 · Ingenieurbüro

```
A father and two sons in surveyor vests with a tripod total station, a plumb bob and a measuring rod in a field, one son holding up a tablet with a map. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #6b7f2a. Wide banner format 19:10.
```

### Planungsbüro Kreuz & Quer / Planning Office Criss & Cross
Datei: `planning-office-criss-cross.png` · Format 19:10 · Ingenieurbüro

```
A planning office with a large drawing table covered in criss-crossing coloured route lines; a planner with a pencil behind the ear scratches his head at the tangle. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #6b7f2a. Wide banner format 19:10.
```

### Kommunaler IT-Dienstleister / Municipal IT Service Provider
Datei: `municipal-it-service-provider.png` · Format 19:10 · IT-Dienstleister

```
A municipal IT service provider: a modest town hall building connected by a colourful cable to a small server room, an IT technician carrying a server with a sticky note. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #3d4f8a. Wide banner format 19:10.
```

### Systemhaus Netz & Werk / Systems House Grid & Works
Datei: `systems-house-grid-works.png` · Format 19:10 · IT-Dienstleister

```
A systems house office with a big network diagram on the wall connecting a power pylon and a fibre tower, technicians in polo shirts at desks plugging cables into a central hub. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #3d4f8a. Wide banner format 19:10.
```

### Stadtwerke Posemuckel / Municipal Utility Posemuckel
Datei: `municipal-utility-posemuckel.png` · Format 19:10 · Kleines Stadtwerk

```
A tiny utility in a far-away village proudly testing a shiny pre-release tablet app, a staff member holding it up like a trophy while the others crowd around excitedly. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #3a8f6b. Wide banner format 19:10.
```

### Stadtwerke Dingenskirchen / Municipal Utility Dingenskirchen
Datei: `municipal-utility-dingenskirchen.png` · Format 19:10 · Kleines Stadtwerk

```
An old-fashioned utility office with a beige CRT computer from the 1990s still in use, a loyal clerk patting it affectionately; a framed photo of the original installation team on the wall. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #3a8f6b. Wide banner format 19:10.
```

### Netzgesellschaft Mitte (frisch ausgegründet) / Grid Company Centre (freshly spun off)
Datei: `grid-company-centre-freshly-spun-off.png` · Format 19:10 · Regionalversorger

```
A brand-new grid company office with packing boxes, fresh paint and a sign shape without text, staff carrying an old heavy computer from the parent company's building across the street. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #2f6fb5. Wide banner format 19:10.
```

### Wärmewende eG / Heat Transition Cooperative
Datei: `heat-transition-cooperative.png` · Format 19:10 · Regionalversorger

```
Villagers installing heat pumps and laying district heating pipes together on a sunny day, a small solar thermal field and a sand clock showing time running out. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #2f6fb5. Wide banner format 19:10.
```

### Kommunales Rechenzentrum Süd / Municipal Data Centre South
Datei: `municipal-data-centre-south.png` · Format 19:10 · IT-Dienstleister

```
A municipal data centre with rows of server racks, cool blue lights, a technician on a tablet next to a district heating pipe using the servers' waste heat. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft sky and landscape tones; accent colour #3d4f8a. Wide banner format 19:10.
```


## Ereignisse (Grundspiel)

### Meeting, das eine Mail hätte sein können / Meeting That Could Have Been an Email
Datei: `meeting-that-could-have-been-an-email.png` · Format 19:10

```
A meeting room full of bored office workers slumped in chairs; one person presents a single slide that shows only a tiny envelope icon, while the wall clock shows a long time has passed. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light coral red (#f2d3d3); accent colour red (#a33b3b). Wide banner format 19:10.
```

### Bagger findet Leitung / Excavator Finds the Cable
Datei: `excavator-finds-the-cable.png` · Format 19:10

```
A small yellow excavator at a roadside trench has just lifted a thick cable out of the ground, with tiny sparks. The driver leans out of the cab with a shocked face; next to the trench, a surveyor holds a tablet showing a map line drawn clearly beside the real cable. Traffic cones. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light coral red (#f2d3d3); accent colour red (#a33b3b). Wide banner format 19:10.
```

### Falsches Koordinatensystem / Wrong Coordinate System
Datei: `wrong-coordinate-system.png` · Format 19:10

```
A confused field worker stands in the middle of a desert next to a manhole cover, holding a tablet map that points to a green town far away on the horizon; a camel looks on. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light coral red (#f2d3d3); accent colour red (#a33b3b). Wide banner format 19:10.
```

### Neue Verordnung / New Regulation
Datei: `new-regulation.png` · Format 19:10

```
An official in a suit drops a thick new regulation binder onto an already overloaded desk, the desk bending under the weight, while the office worker behind it stares in disbelief. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light coral red (#f2d3d3); accent colour red (#a33b3b). Wide banner format 19:10.
```

### Förderfrist / Funding Deadline
Datei: `funding-deadline.png` · Format 19:10

```
A fibre project team sprinting to a post box with a huge application folder as an hourglass towers behind them, the last grains of sand falling. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light coral red (#f2d3d3); accent colour red (#a33b3b). Wide banner format 19:10.
```

### Update während der Kundendemo / Update During the Customer Demo
Datei: `update-during-the-customer-demo.png` · Format 19:10

```
A presenter at a customer demo freezes in horror as the projected screen shows a big progress bar of an update installing; the customers around the table raise their eyebrows. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light coral red (#f2d3d3); accent colour red (#a33b3b). Wide banner format 19:10.
```

### Merge-Konflikt / Merge Conflict
Datei: `merge-conflict.png` · Format 19:10

```
Two developers each pull on the opposite end of the same long paper strip of code, which tears in the middle; colourful code bars spill out like confetti. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light coral red (#f2d3d3); accent colour red (#a33b3b). Wide banner format 19:10.
```

### Wiki-Umstrukturierung / Wiki Reorganization
Datei: `wiki-reorganization.png` · Format 19:10

```
A small office worker stands lost in an enormous library-like maze of shelves with folders, holding a map and a torch, signs on the shelves showing only arrows pointing in all directions. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light coral red (#f2d3d3); accent colour red (#a33b3b). Wide banner format 19:10.
```

### Funkloch / Dead Zone
Datei: `dead-zone.png` · Format 19:10

```
A field technician on a rural hill holds a smartphone high above his head, standing on one leg, searching for signal; the phone shows an empty signal bar, a cow watches. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light coral red (#f2d3d3); accent colour red (#a33b3b). Wide banner format 19:10.
```

### Ticketsystem-Migration / Ticket System Migration
Datei: `ticket-system-migration.png` · Format 19:10

```
Movers carry boxes full of paper tickets from an old ticket system computer to a new shiny one; a few tickets fall out of a box and flutter away unnoticed. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light coral red (#f2d3d3); accent colour red (#a33b3b). Wide banner format 19:10.
```

### Headhunter ruft an / Headhunter Calls
Datei: `headhunter-calls.png` · Format 19:10

```
A slick headhunter in sunglasses peeks over an office cubicle wall holding a fishing rod with a juicy job offer envelope as bait, while a developer looks tempted. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light coral red (#f2d3d3); accent colour red (#a33b3b). Wide banner format 19:10.
```

### Monatsabschluss / Month-End Close
Datei: `month-end-close.png` · Format 19:10

```
An office worker at a desk on the last day of the month frantically fills in a huge timesheet, a calendar with the last day circled, a stack of booked hours paper sliding into an out-tray. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light coral red (#f2d3d3); accent colour red (#a33b3b). Wide banner format 19:10.
```


## Ereignisse (Erweiterung)

### Kommunale Wärmeplanung / Municipal Heat Planning
Datei: `municipal-heat-planning.png` · Format 19:10

```
A town planning meeting around a big town map where colourful district heating pipes are being drawn in, planners in winter coats, a warm glowing house model on the table. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light coral red (#f2d3d3); accent colour red (#a33b3b). Wide banner format 19:10.
```

### Fachkräftemangel / Skills Shortage
Datei: `skills-shortage.png` · Format 19:10

```
A recruiter stands alone at a job fair booth with a huge stack of job ads and an empty queue, a single tumbleweed rolling past. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light coral red (#f2d3d3); accent colour red (#a33b3b). Wide banner format 19:10.
```

### Release verschoben / Release Postponed
Datei: `release-postponed.png` · Format 19:10

```
A rocket labelled only with a product box shape on a launch pad, its countdown display showing a sad face, engineers in blue hoodies pushing it back into the hangar. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light coral red (#f2d3d3); accent colour red (#a33b3b). Wide banner format 19:10.
```

### Pentest / Penetration Test
Datei: `penetration-test.png` · Format 19:10

```
A friendly hacker in a hoodie and a white hat easily opens a big padlock on a server door with a tiny key, while a security guard behind him facepalms. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light coral red (#f2d3d3); accent colour red (#a33b3b). Wide banner format 19:10.
```

### Lizenzaudit / License Audit
Datei: `license-audit.png` · Format 19:10

```
An auditor with round glasses and a clipboard counts software boxes on a shelf with a magnifying glass, a nervous office worker standing beside her. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light coral red (#f2d3d3); accent colour red (#a33b3b). Wide banner format 19:10.
```

### Weihnachtsfeier / Christmas Party
Datei: `christmas-party.png` · Format 19:10

```
An office Christmas party with a decorated tree, paper party hats and a buffet, a colleague accidentally dropping a paper ticket into the punch bowl, everyone laughing. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light coral red (#f2d3d3); accent colour red (#a33b3b). Wide banner format 19:10.
```

### Herbststurm / Autumn Storm
Datei: `autumn-storm.png` · Format 19:10

```
A strong autumn storm with flying leaves; a big tree has fallen onto an overhead power line, a smug arborist in the foreground with crossed arms and an I-told-you-so expression. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light coral red (#f2d3d3); accent colour red (#a33b3b). Wide banner format 19:10.
```

### Neues Organigramm / New Org Chart
Datei: `new-org-chart.png` · Format 19:10

```
Office workers sit in a mandatory workshop while a consultant rearranges boxes of an org chart on a wall; the new chart looks exactly like the old one hanging next to it. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light coral red (#f2d3d3); accent colour red (#a33b3b). Wide banner format 19:10.
```

### Praktikant löscht die Testdatenbank / Intern Deletes the Test Database
Datei: `intern-deletes-the-test-database.png` · Format 19:10

```
A young intern stares in horror at his screen after pressing a big red button, a trash can icon glowing, colleagues behind him slowly turning around. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light coral red (#f2d3d3); accent colour red (#a33b3b). Wide banner format 19:10.
```

### Hackathon
Datei: `hackathon.png` · Format 19:10

```
A hackathon night with developers on bean bags, pizza boxes, energy drinks and laptops, a whiteboard with a quick sketch of an app, everyone excited and building something fast. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light coral red (#f2d3d3); accent colour red (#a33b3b). Wide banner format 19:10.
```

### Anwendertreffen / User Conference
Datei: `user-conference.png` · Format 19:10

```
A user conference with a lavish buffet in front and a speaker on stage showing a roadmap slide with blurred icons; the audience is busy with the buffet. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light coral red (#f2d3d3); accent colour red (#a33b3b). Wide banner format 19:10.
```


## Auszeichnungen (Grundspiel)

### Featurekönig / Feature King
Datei: `feature-king.png` · Format 19:10

```
A developer wearing a golden crown sits on a throne made of stacked product boxes, holding a keyboard like a sceptre, proud and slightly smug. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light gold with gentle rays (#f6ebc8); accent colour gold (#b08a1e). Wide banner format 19:10.
```

### Ticketheld / Ticket Hero
Datei: `ticket-hero.png` · Format 19:10

```
A proud office worker stands like a superhero on an empty, tidy desk, a blue office blanket as a cape, fists on hips, while a paper shredder at their feet swallows a long stream of paper tickets. A small golden trophy on the desk, confetti in the air. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light gold with gentle rays (#f6ebc8); accent colour gold (#b08a1e). Wide banner format 19:10.
```

### Kundenliebling / Customer Darling
Datei: `customer-darling.png` · Format 19:10

```
A beaming office worker surrounded by happy customers from small utilities who hug and cheer them, one handing over a heart-shaped thank-you card. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light gold with gentle rays (#f6ebc8); accent colour gold (#b08a1e). Wide banner format 19:10.
```

### Stadtwerke-Flüsterer / Municipal Whisperer
Datei: `municipal-whisperer.png` · Format 19:10

```
A calm office worker whispers into the ear of a small cartoon town hall building that smiles back blissfully, little hearts floating up from its chimney. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light gold with gentle rays (#f6ebc8); accent colour gold (#b08a1e). Wide banner format 19:10.
```

### Schnittstellenpapst / Interface Pope
Datei: `interface-pope.png` · Format 19:10

```
An office worker in a tall ceremonial hat made of stacked plugs and sockets blesses a cable connection with a raised hand, cables arranged like a halo behind. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light gold with gentle rays (#f6ebc8); accent colour gold (#b08a1e). Wide banner format 19:10.
```

### Customizing-Künstler / Customizing Artist
Datei: `customizing-artist.png` · Format 19:10

```
An artist with a beret customises a standard product box with brushes and a wrench, adding countless little extra knobs, flags and gears until it looks wildly unique. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light gold with gentle rays (#f6ebc8); accent colour gold (#b08a1e). Wide banner format 19:10.
```

### Reiner Standard / Pure Standard
Datei: `pure-standard.png` · Format 19:10

```
A minimalist office worker presents a perfectly clean, plain product box on a white pedestal like a museum exhibit, with a single spotlight. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light gold with gentle rays (#f6ebc8); accent colour gold (#b08a1e). Wide banner format 19:10.
```

### Flächendeckend / Full Coverage
Datei: `full-coverage.png` · Format 19:10

```
An office worker stands on a small globe-like landscape that contains a power pylon, a gas flame, a water drop, a heating pipe and a fibre tower, arms wide open. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light gold with gentle rays (#f6ebc8); accent colour gold (#b08a1e). Wide banner format 19:10.
```

### Teamplayer / Team Player
Datei: `team-player.png` · Format 19:10

```
A cheerful team lead in the middle of a group photo of many colleagues with arms around each other, everyone giving a thumbs-up. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light gold with gentle rays (#f6ebc8); accent colour gold (#b08a1e). Wide banner format 19:10.
```


## Auszeichnungen (Erweiterung)

### Release-Held / Release Hero
Datei: `release-hero.png` · Format 19:10

```
A developer bursts through a paper banner like an athlete at a finish line, carrying a large product box above the head, colleagues cheering. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light gold with gentle rays (#f6ebc8); accent colour gold (#b08a1e). Wide banner format 19:10.
```

### Außendienst-Profi / Field Service Pro
Datei: `field-service-pro.png` · Format 19:10

```
A field service technician with a rugged tablet, a hard hat and a tool belt stands confidently on top of a utility van, a phone in each pocket. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light gold with gentle rays (#f6ebc8); accent colour gold (#b08a1e). Wide banner format 19:10.
```

### Großkundenbetreuer / Key Account Hero
Datei: `key-account-hero.png` · Format 19:10

```
An office worker carries a huge, smiling customer building on their back like a mountaineer with a rope and a golden medal. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light gold with gentle rays (#f6ebc8); accent colour gold (#b08a1e). Wide banner format 19:10.
```

### Lizenzkönig / License Champion
Datei: `license-champion.png` · Format 19:10

```
An office worker sits behind a desk stacked with neatly piled golden coins and paper licence certificates, a golden crown on a document stack. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light gold with gentle rays (#f6ebc8); accent colour gold (#b08a1e). Wide banner format 19:10.
```

### Kundenvielfalt / Customer Variety
Datei: `customer-variety.png` · Format 19:10

```
An office worker in front of a colourful map with many different pins, each pin topped with a tiny utility building of a different kind. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light gold with gentle rays (#f6ebc8); accent colour gold (#b08a1e). Wide banner format 19:10.
```

### Wartungsweltmeister / Maintenance Champion
Datei: `maintenance-champion.png` · Format 19:10

```
An office worker on a winner's podium holds a golden wrench trophy, a calendar behind them with every quarter checked off. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light gold with gentle rays (#f6ebc8); accent colour gold (#b08a1e). Wide banner format 19:10.
```

### Schlanke Organisation / Lean Organisation
Datei: `lean-organisation.png` · Format 19:10

```
A single office worker sits in a big empty open-plan office with many empty chairs, holding up a small trophy with a satisfied smile. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light gold with gentle rays (#f6ebc8); accent colour gold (#b08a1e). Wide banner format 19:10.
```


## Quartale

### Q1 — Budgetfreigabe / Q1 — Budget Approval
Datei: `q1-budget-approval.png` · Format 19:10

```
A finance manager in a suit cuts the ribbon on a big money box, coins and cards spilling out to a happy team at the start of the year, snow outside the window. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light slate (#d9dee4); accent colour dark slate (#2c3e50). Wide banner format 19:10.
```

### Q2 — Messezeit / Q2 — Trade Fair Season
Datei: `q2-trade-fair-season.png` · Format 19:10

```
A busy trade fair hall with many booths, banners without text and visitors with tote bags, a team carrying a booth wall through the crowd. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light slate (#d9dee4); accent colour dark slate (#2c3e50). Wide banner format 19:10.
```

### Q3 — Sommerurlaub / Q3 — Summer Holidays
Datei: `q3-summer-holidays.png` · Format 19:10

```
An empty office in summer with a fan turning, out-of-office notes on chairs; through the window, colleagues on a beach with sunglasses and an inflatable flamingo. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light slate (#d9dee4); accent colour dark slate (#2c3e50). Wide banner format 19:10.
```

### Q4 — Jahresendrallye / Q4 — Year-End Rally
Datei: `q4-year-end-rally.png` · Format 19:10

```
A frantic year-end office with tinsel and a Christmas tree, developers rushing with boxes towards a door labelled only with a calendar showing December 23, a project manager blowing a whistle. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light slate (#d9dee4); accent colour dark slate (#2c3e50). Wide banner format 19:10.
```


## Zielvereinbarungen (Erweiterung)

### Stadtwerke-Kümmerer / Municipal Caretaker
Datei: `municipal-caretaker.png` · Format 19:10

```
A caring office worker waters two small potted town hall buildings like plants with a watering can, both smiling. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light teal (#cfe6ea); accent colour teal (#1f7a8c). Wide banner format 19:10.
```

### Release-Takt / Release Cadence
Datei: `release-cadence.png` · Format 19:10

```
A metronome on a desk ticking steadily while four product boxes march out of a door in a neat row, one per tick. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light teal (#cfe6ea); accent colour teal (#1f7a8c). Wide banner format 19:10.
```

### Ticket-Disziplin / Ticket Discipline
Datei: `ticket-discipline.png` · Format 19:10

```
An office worker sits at a perfectly empty, clean desk with a single paper ticket neatly pinned to the wall, nodding in satisfaction. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light teal (#cfe6ea); accent colour teal (#1f7a8c). Wide banner format 19:10.
```

### Spartenvielfalt / Sector Spread
Datei: `sector-spread.png` · Format 19:10

```
An office worker juggles a power pylon, a gas flame, a water drop and a heating pipe in the air with ease. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light teal (#cfe6ea); accent colour teal (#1f7a8c). Wide banner format 19:10.
```

### Innovationstreiber / Innovation Driver
Datei: `innovation-driver.png` · Format 19:10

```
An inventor-like office worker with goggles on the forehead pushes a cart with a glowing DNA double helix model through the office, colleagues amazed. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light teal (#cfe6ea); accent colour teal (#1f7a8c). Wide banner format 19:10.
```

### Volle Mannschaft / Full Team
Datei: `full-team.png` · Format 19:10

```
A team lead proudly presents their small team lined up in a row like a sports team photo, everyone in matching hoodies. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light teal (#cfe6ea); accent colour teal (#1f7a8c). Wide banner format 19:10.
```

### Dicker Fisch / Big Fish
Datei: `big-fish.png` · Format 19:10

```
An office worker in a small boat struggles happily with a fishing rod as an enormous fish shaped like a big city skyline breaks the water surface. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light teal (#cfe6ea); accent colour teal (#1f7a8c). Wide banner format 19:10.
```

### Schnittstellen-Champion / Interface Champion
Datei: `interface-champion.png` · Format 19:10

```
An office worker stands in front of a wall full of plugs and sockets, connecting many colourful cables with a champion's belt around the waist. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light teal (#cfe6ea); accent colour teal (#1f7a8c). Wide banner format 19:10.
```

### Außendienst-Offensive / Field Force
Datei: `field-force.png` · Format 19:10

```
A row of field service workers with tablets and hard hats march out of the office door confidently like a team, each holding up a smartphone. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light teal (#cfe6ea); accent colour teal (#1f7a8c). Wide banner format 19:10.
```

### Fachmodul-Verantwortung / Module Owner
Datei: `module-owner.png` · Format 19:10

```
An office worker proudly holds two large puzzle pieces shaped like product modules and fits them into a bigger product puzzle. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light teal (#cfe6ea); accent colour teal (#1f7a8c). Wide banner format 19:10.
```

### Breite Kundenbasis / Broad Customer Base
Datei: `broad-customer-base.png` · Format 19:10

```
An office worker standing on a stage looks out at an audience made up of many small different utility buildings with faces, all waving. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light teal (#cfe6ea); accent colour teal (#1f7a8c). Wide banner format 19:10.
```

### Projektgeschäft / Project Business
Datei: `project-business.png` · Format 19:10

```
An office worker carries a toolbox overflowing with wrenches and spanners toward a customer building, rolling up sleeves determinedly. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light teal (#cfe6ea); accent colour teal (#1f7a8c). Wide banner format 19:10.
```

### Wiederkehrende Umsätze / Recurring Revenue
Datei: `recurring-revenue.png` · Format 19:10

```
A friendly office worker turns the crank of a small machine that drops a card into a tray at regular intervals, a calendar with quarters next to it. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light teal (#cfe6ea); accent colour teal (#1f7a8c). Wide banner format 19:10.
```


## Jahresmottos (Erweiterung)

### Jahr der Cloud / Year of the Cloud
Datei: `year-of-the-cloud.png` · Format 19:10

```
Office desks floating on soft clouds high above a city, developers typing calmly while a cable plug dangles down from the clouds towards the ground. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light violet (#e2d6ee); accent colour violet (#6a3d9a). Wide banner format 19:10.
```

### Neue Geschäftsführung / New Management
Datei: `new-management.png` · Format 19:10

```
A new boss in a sharp suit enters the office carrying a trophy shelf with four empty trophy spots, staff watching curiously from their desks. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light violet (#e2d6ee); accent colour violet (#6a3d9a). Wide banner format 19:10.
```

### Sparjahr / Austerity Year
Datei: `austerity-year.png` · Format 19:10

```
An office worker clutches a small thin wallet in front of a vending machine, a chain and padlock on the office coffee machine behind them. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light violet (#e2d6ee); accent colour violet (#6a3d9a). Wide banner format 19:10.
```

### Wachstumsjahr / Growth Year
Datei: `growth-year.png` · Format 19:10

```
A small office building sprouting upward like a plant, new floors growing out of it, staff watering it with a big watering can. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light violet (#e2d6ee); accent colour violet (#6a3d9a). Wide banner format 19:10.
```

### Agile Transformation
Datei: `agile-transformation.png` · Format 19:10

```
A team of office workers in a sprint relay race passing a baton made of a sticky note, a coach with a stopwatch and a kanban board at the finish line. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light violet (#e2d6ee); accent colour violet (#6a3d9a). Wide banner format 19:10.
```

### Zertifizierungsjahr / Certification Year
Datei: `certification-year.png` · Format 19:10

```
An auditor pins a large certificate seal onto an office worker's chest while a tall stack of paper tickets wobbles dangerously behind them. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light violet (#e2d6ee); accent colour violet (#6a3d9a). Wide banner format 19:10.
```

### Jahr der Wärmewende / Year of the Heat Transition
Datei: `year-of-the-heat-transition.png` · Format 19:10

```
A cosy town in winter with heat pumps, district heating pipes and warm glowing windows, residents in scarves giving a thumbs-up to a heating plant. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light violet (#e2d6ee); accent colour violet (#6a3d9a). Wide banner format 19:10.
```


## Auszeichnungen (Hotfix)

### Wertvollstes Team / Most Valuable Team
Datei: `most-valuable-team.png` · Format 19:10

```
Three proud colleagues in a row hold up a gleaming trophy together, each wearing a slightly too expensive blazer; a stack of polished nameplates and a golden coffee mug stand on a podium beside them. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light gold with gentle rays (#f6ebc8); accent colour gold (#b08a1e). Wide banner format 19:10.
```

### Glasfaser-Pionier / Fibre Pioneer
Datei: `fibre-pioneer.png` · Format 19:10

```
A cheerful field technician plants a small flag on a green hill next to a freshly dug trench, a big reel of glowing orange fibre cable beside her and a radio tower in the distance; a tiny trophy sits on the reel. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light gold with gentle rays (#f6ebc8); accent colour gold (#b08a1e). Wide banner format 19:10.
```


## Ereignisse (Hotfix)

### Budgetkürzung / Budget Cut
Datei: `budget-cut.png` · Format 19:10

```
A manager with giant scissors cuts a long paper budget chart in half while an office worker hastily hides playing cards behind her back; the bars on the chart shrink from green to red. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light coral red (#f2d3d3); accent colour red (#a33b3b). Wide banner format 19:10.
```

### Zurück aus der Elternzeit / Back from Parental Leave
Datei: `back-from-parental-leave.png` · Format 19:10

```
A smiling colleague returns to her desk carrying a box, a baby stroller parked behind her, and finds the desk buried under a mountain of colourful sticky notes; two coworkers peek over a partition wall, delighted. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light coral red (#f2d3d3); accent colour red (#a33b3b). Wide banner format 19:10.
```

### Kundenbeirat / Customer Advisory Board
Datei: `customer-advisory-board.png` · Format 19:10

```
A long meeting table full of customers from different utilities, all raising their hands at once with eager faces, while a product manager at the head of the table frantically writes an endless wish list on a flip chart. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light coral red (#f2d3d3); accent colour red (#a33b3b). Wide banner format 19:10.
```

### Feature-Freeze / Feature Freeze
Datei: `feature-freeze.png` · Format 19:10

```
A laptop frozen solid in a block of ice on an office desk, icicles hanging from its screen, a developer in a woolly hat and scarf gently chiselling at it with a tiny hammer; snowflakes drift through the office. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light coral red (#f2d3d3); accent colour red (#a33b3b). Wide banner format 19:10.
```


## Zielvereinbarungen (Hotfix)

### Wertvolles Team / Valuable Team
Datei: `valuable-team.png` · Format 19:10

```
Two colleagues proudly lean on a small treasure chest overflowing with gold coins in the middle of an open-plan office, a third one polishing a coin with a cloth. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light teal (#cfe6ea); accent colour teal (#1f7a8c). Wide banner format 19:10.
```

### Glasfaser-Offensive / Fibre Offensive
Datei: `fibre-offensive.png` · Format 19:10

```
A small excavator and a technician lay a bright orange fibre cable across a village landscape towards several houses at once, two large cable reels rolling downhill ahead of them. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light teal (#cfe6ea); accent colour teal (#1f7a8c). Wide banner format 19:10.
```

### Früher Vogel / Early Bird
Datei: `early-bird.png` · Format 19:10

```
A cheerful early bird in a tiny tie sits on a desk calendar at sunrise, a worm-shaped USB cable in its beak, while the office behind it is still empty and dark. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light teal (#cfe6ea); accent colour teal (#1f7a8c). Wide banner format 19:10.
```

### Feuerwehreinsatz / Firefighting
Datei: `firefighting.png` · Format 19:10

```
A support agent in a red firefighter helmet sprays a fire extinguisher at a smoking server rack, small flames dancing on top; a pile of yellow ticket slips flutters around her feet. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light teal (#cfe6ea); accent colour teal (#1f7a8c). Wide banner format 19:10.
```


## Jahresmottos (Hotfix)

### Personaljahr / Staffing Year
Datei: `staffing-year.png` · Format 19:10

```
A long, happy queue of new hires walks into an office building through a revolving door, each carrying a cardboard box; a recruiter at the door hands out welcome mugs. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light violet (#e2d6ee); accent colour violet (#6a3d9a). Wide banner format 19:10.
```

### Abrechnungsjahr / Billing Year
Datei: `billing-year.png` · Format 19:10

```
An office worker proudly holds up a clipboard with a fully ticked time sheet while a happy accountant behind him catches a shower of invoices falling from the ceiling. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light violet (#e2d6ee); accent colour violet (#6a3d9a). Wide banner format 19:10.
```

### Kundenjahr / Customer Year
Datei: `customer-year.png` · Format 19:10

```
A busy marketplace stall where many customers from utilities queue to hand over contract scrolls to a delighted salesperson; the queue stretches far into the background. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light violet (#e2d6ee); accent colour violet (#6a3d9a). Wide banner format 19:10.
```

### Jahr der Schnittstellen / Year of Interfaces
Datei: `year-of-interfaces.png` · Format 19:10

```
A central blue product box with many colourful cables and plugs fanning out to small connected buildings around it, an engineer happily plugging in yet another cable. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light violet (#e2d6ee); accent colour violet (#6a3d9a). Wide banner format 19:10.
```


## Rollen (Testfall)

### Geschäftsführung / Management
Datei: `management.png` · Format 19:10 · Vertriebler

```
A beaming managing director in a mustard-gold suit stands at a lectern and points proudly at a large KPI chart on an easel; only one bar rises steeply and a small trophy with a ribbon sits right on top of it, while two employees in the background exchange knowing glances. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light warm gold (#f3e6c4); main character wears mustard gold (#b5892f). Wide banner format 19:10.
```

### Training
Datei: `training.png` · Format 19:10 · Berater

```
A cheerful trainer in a green cardigan stands at a flip chart showing a simple staircase of coloured bars, while a small junior developer climbs real stairs out of the chart and arrives at the top wearing a slightly bigger, more confident outfit; two colleagues in the audience take notes. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light mint green (#d3ecdf); main character wears green (#2c8a5a). Wide banner format 19:10.
```


## Auszeichnungen (Testfall)

### Jahresendspurt / Year-End Closer
Datei: `year-end-closer.png` · Format 19:10

```
A breathless salesperson in a gold tie sprints through a finish-line tape stretched across an office corridor, waving a signed contract scroll above his head; a giant wall calendar behind him shows the last page of the year, and colleagues cheer with confetti and party hats. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light gold with gentle rays (#f6ebc8); accent colour gold (#b08a1e). Wide banner format 19:10.
```


## Mitarbeiter (Testfall)

### Product-Ownerin / Product Owner
Datei: `product-owner.png` · Format 13:5 · Standardentwickler

```
A cheerful product owner woman with short curly hair holds up a sticky note like a winning lottery ticket in front of a wall-sized board of colourful sticky notes in neat columns; one column of notes curls up and almost falls off, and she does not notice. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light blue (#cfe0f5); main character wears blue (#2f6fb5). Wide banner format 13:5.
```

### Software-Architektin / Software Architect
Datei: `software-architect.png` · Format 13:5 · Standardentwickler

```
A thoughtful software architect woman in her fifties with grey bob hair and reading glasses stands at a large whiteboard, pointing at a diagram of neat boxes and arrows; behind her a colleague's sticky-tape bridge connects two of the boxes in a wobbly way, and she raises one eyebrow. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light blue (#cfe0f5); main character wears blue (#2f6fb5). Wide banner format 13:5.
```

### Entwicklungsleiter / Head of Development
Datei: `head-of-development.png` · Format 13:5 · Standardentwickler

```
A smiling head of development with a neat beard and a lanyard walks briskly past a row of desks, handing a single glowing task card over his shoulder to a surprised developer without looking back, a coffee cup in his other hand. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light blue (#cfe0f5); main character wears blue (#2f6fb5). Wide banner format 13:5.
```

### UX-Designerin / UX Designer
Datei: `ux-designer.png` · Format 13:5 · Standardentwickler

```
A young UX designer woman with a colourful hair clip holds a large smartphone mock-up and nudges one button on its screen a tiny bit to the left with a fingertip, squinting with total concentration; colour swatches and wireframe sketches are pinned on a board behind her. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light blue (#cfe0f5); main character wears blue (#2f6fb5). Wide banner format 13:5.
```

### DevOps-Engineer / DevOps Engineer
Datei: `devops-engineer.png` · Format 13:5 · Standardentwickler

```
A calm DevOps engineer with a hoodie and a headset sits cross-legged on top of a humming server rack, balancing a laptop on the knees, while small cartoon flames on a cable behind are casually put out with a tiny fire extinguisher held in the other hand; a pipeline of conveyor-belt boxes runs past below. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light blue (#cfe0f5); main character wears blue (#2f6fb5). Wide banner format 13:5.
```

### Technischer Projektleiter / Tech Lead
Datei: `tech-lead.png` · Format 13:5 · Projektentwickler

```
A confident tech lead in his thirties with rolled-up sleeves stands between a customer and two developers, holding a large network diagram scroll with one hand and an orange wrench in the other, giving a thumbs-up to the customer while glancing sideways at a big wall clock. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light peach-orange (#f7dccd); main character wears burnt orange (#c0562b). Wide banner format 13:5.
```

### Erfahrener Trainer / Experienced Trainer
Datei: `experienced-trainer.png` · Format 13:5 · Berater

```
A seasoned trainer in his sixties with a grey moustache and a green cardigan stands in a customer's meeting room in front of a projected screen with a simple map, holding a laser pointer like a conductor's baton; in front of him a row of utility staff in high-visibility vests sit at laptops, one hiding a phone under the table. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light mint green (#d3ecdf); main character wears green (#2c8a5a). Wide banner format 13:5.
```

### Webinar-Moderatorin / Webinar Host
Datei: `webinar-host.png` · Format 13:5 · Berater

```
A friendly webinar host woman with a headset sits in front of a laptop and a ring light, waving enthusiastically at a screen that shows a grid of small video tiles, most of them dark or showing only a nameless grey silhouette; a cup of tea steams next to her. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light mint green (#d3ecdf); main character wears green (#2c8a5a). Wide banner format 13:5.
```

### Change-Managerin / Change Manager
Datei: `change-manager.png` · Format 13:5 · Berater

```
A patient change manager woman with braided hair gently leads a small group of office workers by the hand across a narrow wooden bridge from an old grey office with a typewriter to a bright new office with a big screen showing a simple map; one worker still clutches a stack of paper forms. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light mint green (#d3ecdf); main character wears green (#2c8a5a). Wide banner format 13:5.
```

### E-Learning-Autor / E-Learning Author
Datei: `e-learning-author.png` · Format 13:5 · Berater

```
A cheerful young e-learning author with a beanie sits at a desk with a microphone on a stand and a big monitor showing a long row of identical video thumbnails stretching far off the edge of the screen; he records with great enthusiasm while a progress bar crawls along. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light mint green (#d3ecdf); main character wears green (#2c8a5a). Wide banner format 13:5.
```

### Prokurist / Authorized Signatory
Datei: `authorized-signatory.png` · Format 13:5 · Vertriebler

```
A well-dressed authorized signatory in his fifties in a mustard-gold suit signs a tall stack of contracts with a big fountain pen without looking, eyes closed and smiling contentedly, while an assistant keeps sliding more sheets under the pen from the side. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light warm gold (#f3e6c4); main character wears mustard gold (#b5892f). Wide banner format 13:5.
```

### Hausjuristin / In-House Counsel
Datei: `in-house-counsel.png` · Format 13:5 · Vertriebler

```
A sharp in-house counsel woman with a neat bun and rectangular glasses holds up a contract scroll so long it unrolls across the floor of the office, pointing with a magnifying glass at one tiny line of fine print while a salesperson behind her sweats nervously. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light warm gold (#f3e6c4); main character wears mustard gold (#b5892f). Wide banner format 13:5.
```

### Bid-Managerin / Bid Manager
Datei: `bid-manager.png` · Format 13:5 · Vertriebler

```
A breathless bid manager woman in a mustard-gold blazer slams her finger on a laptop's enter key at the last second, a large wall clock behind her with both hands pointing straight up to midnight, papers flying around her and an empty coffee pot on the desk. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light warm gold (#f3e6c4); main character wears mustard gold (#b5892f). Wide banner format 13:5.
```

### Partnermanager / Partner Manager
Datei: `partner-manager.png` · Format 13:5 · Vertriebler

```
A beaming partner manager with slicked-back hair shakes hands with a smiling partner across a desk, both holding a giant blank cardboard cheque with only a big star symbol on it; the partner holds a much bigger piece of it, and the partner manager doesn't notice. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light warm gold (#f3e6c4); main character wears mustard gold (#b5892f). Wide banner format 13:5.
```

### Testmanagerin / Test Manager
Datei: `test-manager.png` · Format 13:5 · Supportler

```
A meticulous test manager woman with a purple cardigan and a clipboard ticks off a very long checklist that unrolls down to the floor; a tiny robot next to her runs in circles holding a green flag, and a magnifying glass hangs from her belt. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light lavender (#e3d8f0); main character wears purple (#7b4fa8). Wide banner format 13:5.
```

### Datenschutzbeauftragte / Data Protection Officer
Datei: `data-protection-officer.png` · Format 13:5 · Supportler

```
A serious data protection officer woman with a purple scarf stands in front of a filing cabinet, holding up one hand in a firm stop gesture to a colleague who is carrying a big box of papers; a large padlock hangs on the cabinet, and a small shield badge is pinned to her jacket. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light lavender (#e3d8f0); main character wears purple (#7b4fa8). Wide banner format 13:5.
```

### Release-Managerin / Release Manager
Datei: `release-manager.png` · Format 13:5 · Supportler

```
A determined release manager woman with a purple headset stands like a crossing guard in front of a big red release button, holding up a round stop sign without text, while a developer behind her tries to sneak past with a box labelled only with a rocket symbol; an office window behind them shows a late-afternoon sunset before the weekend. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light lavender (#e3d8f0); main character wears purple (#7b4fa8). Wide banner format 13:5.
```

### Testautomatisierer / Test Automation Engineer
Datei: `test-automation-engineer.png` · Format 13:5 · Supportler

```
A proud test automation engineer with a purple t-shirt and big headphones points at a monitor showing exactly two large green check marks and a lot of empty space; a small toy robot on the desk gives a thumbs-up. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light lavender (#e3d8f0); main character wears purple (#7b4fa8). Wide banner format 13:5.
```

### Personalreferentin / HR Officer
Datei: `hr-officer.png` · Format 13:5 · Projektleiter

```
A friendly HR officer woman with a slate-grey blazer sits behind a desk with a tall stack of job applications and a small potted plant, holding up a welcome mug with a heart symbol towards an empty chair, waiting hopefully. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light grey-blue (#dde1e6); main character wears slate grey (#5b6470). Wide banner format 13:5.
```

### Kaufmännischer Leiter / Head of Finance
Datei: `head-of-finance.png` · Format 13:5 · Projektleiter

```
A calm head of finance in his fifties with a slate-grey waistcoat and half-moon glasses carefully pushes a heavy box labelled only with a coin symbol across a line on the floor marked by a calendar page into the next year, a large calculator tucked under his arm. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light grey-blue (#dde1e6); main character wears slate grey (#5b6470). Wide banner format 13:5.
```

### Controllerin / Controller
Datei: `controller.png` · Format 13:5 · Projektleiter

```
A precise controller woman with a slate-grey suit and a sleek bob holds a single receipt up to the light with tweezers, a huge spreadsheet of coloured cells glowing on the monitor behind her and a row of neatly labelled folders without text on the shelf. Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show only coloured bars, lines, dots or simple map shapes. Background: soft light grey-blue (#dde1e6); main character wears slate grey (#5b6470). Wide banner format 13:5.
```
