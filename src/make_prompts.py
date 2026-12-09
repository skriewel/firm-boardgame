"""Writes illustration_prompts.md: one ready-to-copy image-generator prompt per card illustration (flat vector style).

Card list and colours come from web/data.js (via node) and the PnP colour tables, so new cards show up automatically;
cards without a motif below are listed with a TODO. Run: python make_prompts.py
"""
import json
import subprocess
from pathlib import Path

from paths import DOCS, ROOT

HERE = ROOT

STYLE = ("Flat vector illustration with soft gradients and gentle cel shading, clean rounded shapes, thin dark outlines on "
         "characters only, friendly cartoon characters with large expressive eyes and simple faces, slightly exaggerated poses "
         "and gestures. One clear main subject, generous empty space, plain softly lit background with a subtle vignette. "
         "Bold readable silhouettes that still work at a very small size. Humorous, good-natured office satire about a German "
         "utility-software company. Absolutely no text, no letters, no numbers, no logos, no watermark; screens and papers show "
         "only coloured bars, lines, dots or simple map shapes.")

# hire-role colours (frame of the card) -> (light background, strong accent)
ROLE = {
    "Standard Dev": ("soft light blue (#cfe0f5)", "blue (#2f6fb5)"),
    "Project Dev": ("soft light peach-orange (#f7dccd)", "burnt orange (#c0562b)"),
    "Consultant": ("soft light mint green (#d3ecdf)", "green (#2c8a5a)"),
    "Sales": ("soft light warm gold (#f3e6c4)", "mustard gold (#b5892f)"),
    "Support": ("soft light lavender (#e3d8f0)", "purple (#7b4fa8)"),
    "Project Manager": ("soft light grey-blue (#dde1e6)", "slate grey (#5b6470)"),
}
CUST = {
    "Small municipal utility": "#3a8f6b", "Regional supplier": "#2f6fb5", "National grid operator": "#26324a",
    "Fibre startup": "#d06a2b", "Wastewater association": "#3c8aa6", "Telecom giant": "#8a3a7a",
    "Engineering firm": "#6b7f2a", "IT service provider": "#3d4f8a",
}
OTHER = {
    "event": ("soft light coral red (#f2d3d3)", "red (#a33b3b)"),
    "award": ("soft light gold with gentle rays (#f6ebc8)", "gold (#b08a1e)"),
    "quarter": ("soft light slate (#d9dee4)", "dark slate (#2c3e50)"),
    "obj": ("soft light teal (#cfe6ea)", "teal (#1f7a8c)"),
    "motto": ("soft light violet (#e2d6ee)", "violet (#6a3d9a)"),
}

# Motifs (English for the generator). Characters' gender follows the German card name.
M = {
    # --- Standard Development
    "junior-developer": "A young, slightly overwhelmed junior developer in a hoodie sits at a desk, head resting on one hand, shrugging helplessly at a monitor with coloured code bars and one big red error bar. A steaming coffee mug and two sticky notes on the monitor.",
    "senior-developer": "A relaxed senior developer in his forties with headphones around his neck leans back in his chair, hands behind his head, while three monitors behind him show neat green code bars and a green check mark. A rubber duck sits on the desk.",
    "data-model-architect": "A focused data model architect woman with a high ponytail arranges floating coloured table boxes connected by lines in the air like a puzzle, one box with a small DNA double helix symbol. Calm, precise, slightly proud expression.",
    "the-colleague-who-understands-the-old-data-model": "An older, serene IT veteran with a grey beard and a cardigan stands in front of a wall covered with a huge tangled diagram of boxes connected by red strings like a conspiracy board, calmly pointing at one box. A floppy disk and a small cobweb in the corner.",
    "working-student": "A cheerful working student with a backpack and a university scarf types on a laptop with one hand while holding a thick textbook in the other; a wall calendar behind him shows the last day circled in red.",
    "app-developer": "A young app developer woman with colourful sneakers holds a smartphone up proudly, the screen showing simple app tiles; floating around her are small phone and tablet outlines with map pins.",
    # --- Project Development
    "project-developer": "A practical project developer in a work vest with a laptop under his arm stands at a customer site next to a utility control cabinet, tightening a big friendly wrench symbol onto a software window on his laptop.",
    "interface-specialist": "An interface specialist woman stands between two very different computer systems and confidently plugs two oversized cables together with a satisfying spark; tidy cable bundles around her.",
    "script-wizard": "A grinning script wizard in a hoodie with a pointed wizard hat waves a glowing keyboard like a magic wand; little scroll-shaped code snippets fly around, one of them with a small smoking crack.",
    "gis-apprentice": "An eager GIS apprentice in his first week holds a big paper map upside down and studies it seriously, a tablet with a digital map under his arm; a patient older colleague's hand turns the map around.",
    "after-hours-hotfixer": "A tired but determined hotfixer at night in a dark office, lit only by his monitor and a desk lamp, fixing a bug with a soldering-iron-like cursor; the wall clock shows late night, an empty pizza box beside him.",
    # --- Consulting
    "consultant": "A confident consultant in his thirties with a neat beard, rolled-up sleeves and a laptop bag over his shoulder, presenting cheerfully while pointing at a flip chart with a simple diagram of boxes and arrows. A second, much more complicated diagram peeks out from behind the flip chart.",
    "senior-consultant": "A confident senior consultant woman in her fifties with short grey hair, stylish glasses and a blazer raises one eyebrow knowingly and holds up a tablet showing a simple chart going up. A small potted plant and a takeaway coffee cup beside her.",
    "field-service-consultant": "A field service consultant in a rain jacket and boots stands next to a muddy utility vehicle in a field, showing a rugged tablet with a map to a worker in a hard hat; a smartphone in his chest pocket.",
    "industry-expert": "An experienced industry expert woman with silver-streaked hair stands in front of a small row of utility icons as 3D objects (power pylon, gas flame, water drop, district heating pipe) and calmly explains them, holding one tiny model pylon in her hand.",
    # --- Sales
    "sales-rep": "An energetic sales rep in a suit with a loosened tie shakes hands enthusiastically with a customer while handing over a contract folder with his other hand; a big confident grin.",
    "key-account-manager": "A poised key account manager woman in a smart suit walks with a large, important-looking customer through a hallway, carrying a gift basket; a golden star pin on her lapel.",
    "trade-fair-booth-hero": "A trade fair booth hero stands at a small exhibition booth with a roll-up banner showing only a map pattern, handing out branded pens and a bowl of sweets to a queue of visitors, wearing a lanyard and a huge smile.",
    "pre-sales-demo-magician": "A pre-sales demo magician in a cape-like blazer presents a laptop to an amazed customer as sparkles and a rabbit pop out of the screen; behind the laptop, a hidden sticky note covers a cable held together with tape.",
    # --- Support
    "support-agent": "A calm, friendly support agent with a headset gives a reassuring thumbs-up while three phones around him light up with little red alert bubbles. On the desk, a short stack of paper tickets, the top one ticked off with a big green check mark.",
    "2nd-level-support": "A determined 2nd-level support technician with rolled-up sleeves and a headset dives into an open server rack with a flashlight, two paper tickets clipped to his belt being solved at once.",
    "hotline-hero": "A hotline hero woman with a headset and a small superhero cape answers two phones at once, one on each ear, catching a flying paper ticket from a neighbouring desk with a confident wink.",
    "the-person-who-still-has-the-confluence-password": "A mysterious, smug office worker in a cardigan sits in a corner holding up a tiny golden key, while a crowd of colleagues behind a glass door looks at them pleadingly; a dusty wiki binder on the desk.",
    # --- Project Management
    "project-manager": "A busy project manager holding a clipboard and a coffee gently wakes up a sleeping developer at his desk by tapping a bell; a kanban board with sticky notes in the background.",
    "scrum-master": "A cheerful scrum master with a beanie stands at a whiteboard full of colourful sticky notes, holding a timer in one hand and a soft toy ball in the other, energising a small standing team.",
    "gantt-artist": "A gantt artist woman with paint-stained sleeves paints an enormous, beautiful Gantt chart of coloured bars on a wall like a mural, standing on a small ladder with a palette of bar colours.",
    # --- Roles (base game)
    "standard-development": "A small team of developers in blue hoodies proudly lift a large glowing product box onto a shelf where other product boxes stand in a neat row, high-fiving each other.",
    "project-development": "A project development team in orange work vests builds a bespoke bridge of software blocks between a standard product box and a customer's quirky house, using wrenches and lots of tape.",
    "sales": "A sales team in gold ties stands in front of a customer's building, presenting a beautiful product roadmap poster with icons on a timeline, one of the icons conspicuously still under construction with scaffolding.",
    "consulting": "A consulting team in green blazers sits at a meeting table with a customer, drawing simple boxes and arrows on a whiteboard; a big stack of slide printouts and a coffee pot on the table.",
    "project-management": "A project management lead in a grey vest conducts a small orchestra of office workers with a pen as a baton; the sheet music is a timeline chart.",
    "support": "A support team in purple polo shirts at a row of desks with headsets, a big wall board of tickets shrinking from a tall pile to a small one, a team member ringing a small bell in celebration.",
    # --- Roles (expansion)
    "qa-testing": "A thoughtful tester with glasses and a beard studies a code window through a big magnifying glass that reveals a small green bug, stroking his chin with a slightly suspicious expression.",
    "technical-project-lead": "A technical project lead woman in an orange vest stands on a small platform between developers and a customer site, pointing with a laser pointer at a technical blueprint of connected boxes.",
    "administration": "A friendly administration clerk in grey sits at a very tidy desk with neatly stacked folders, a stamp and a big binder, smiling while sliding a pre-filled form across the desk; a small cactus in a pot.",
    "product-management": "A product manager woman in blue stands on a hill holding a telescope pointed at a horizon of small floating product feature icons, with a winding road map path leading to them.",
    # --- Customers (base game)
    "municipal-utility-hintertupfingen": "A tiny remote German village on a hill with a single church tower, a few houses and a lone power pole with one cable; a customer at the town hall window waves cheerfully at a delivery van that is already leaving.",
    "municipal-utility-kleinkleckersdorf": "A tiny, charming German village on green rolling hills: a few houses with red roofs, a small church tower, an old water tower and a wooden power pole with sagging cables. A curious cow in the foreground. Bright summer day, fluffy clouds.",
    "municipal-utility-schilda": "A whimsical small town where people carry sunlight into a windowless town hall in buckets and sacks; a gas holder, a water tower and a power pylon in the background.",
    "municipal-utility-wolkenkuckucksheim": "A dreamy small town floating on soft clouds, with a power pylon and a district heating chimney puffing tiny heart-shaped clouds; a person with a tablet stands on a cloud looking at a map.",
    "municipal-utility-bad-irgendwo": "A sleepy small spa town with a little fountain, a spa building with columns and a gas station sign shape without letters; elderly spa guests in bathrobes stroll past a water tower.",
    "municipal-utility-oberunterdorf": "A small town that has a bit of everything crammed together: a power pylon, a gas holder, a water tower, a district heating plant and a tablet-holding mayor pointing at all of them with outstretched arms.",
    "regional-electricity-supplier": "A modern regional electricity supplier building with solar panels on the roof, wind turbines on the hills and a row of power pylons leading towards it; a small control room window glows.",
    "regional-gas-network": "A rural landscape with a yellow gas pipeline marker post, a small gas pressure station with pipes and a flame symbol on a cabinet; pipelines drawn faintly under the ground like a cutaway.",
    "district-heating-provider": "A compact district heating plant with a tall chimney puffing a little white steam, insulated pipes running to a row of cosy houses with warm glowing windows on a winter evening.",
    "regional-water-supplier": "A modern waterworks building next to a clear lake, a water tower and pipes, a technician in waders with a tablet checking a water sample in a glass.",
    "regional-multi-utility": "A regional multi-utility campus with a power substation, a gas station, a fleet of vans and a small office building, all connected by colourful pipes and cables like a neat network.",
    "national-power-grid-operator": "A huge high-voltage transmission line marching over a mountain landscape, giant pylons dwarfing a small service helicopter; a sleek glass control centre in the valley.",
    "national-gas-transmission-operator": "A massive gas compressor station with large pipes and valves in an open landscape, a long pipeline vanishing towards the horizon, tiny workers in hard hats.",
    "national-water-group": "A large water group headquarters with a reservoir dam, big pipes and a glass office tower reflecting the water; corporate but friendly.",
    "fibre-startup-glasfix": "A young fibre startup team in hoodies in a garage office surrounded by spools of colourful fibre-optic cable, celebrating with a cardboard box of share certificates and a bean bag.",
    "county-fibre-rollout": "A rural county road with a trench being dug for fibre, a small excavator, orange cable ducts and a farmer on a tractor watching curiously; an hourglass on a road sign.",
    "fibre-cooperative": "Villagers in a friendly cooperative dig a fibre trench together with shovels along a village street, passing a bright orange cable duct hand to hand, a little festive flag line above them.",
    "fibre-startup-lichtgeschwindigkeit": "A fibre startup founder in sneakers races on an electric scooter while unrolling a glowing fibre cable behind him at high speed, motion lines, a rocket sticker on his laptop bag.",
    "wastewater-association-mittelland": "A wastewater treatment plant with round clarifier basins seen from above at an angle, ducks swimming nearby; a committee of five people around a meeting table in a small building beside it, slowly passing papers.",
    "wastewater-association-unterland": "A wastewater pumping station in a low-lying marshland with reeds, a manhole cover and a technician with a tablet; a long committee table visible through the window.",
    "water-wastewater-board": "A board building with a large water drop sculpture in front, inside a long table of board members in suits with many folders, one of them yawning.",
    "telecom-giant": "A towering, gleaming telecom headquarters with antennas and satellite dishes on top, dwarfing a tiny delivery van and a few small people in front; a thick glowing fibre bundle runs into the building.",
    "telecom-group": "A row of large glass telecom office buildings connected by sky bridges, with a giant pile of tender documents being wheeled in on a trolley.",
    "county-consortium": "Several small town halls of different villages joined by a big ribbon, their mayors around one table each holding a different utility icon object (pylon, water drop, fibre cable), trying to agree.",
    "municipal-utility-kr-hwinkel": "A tiny crooked village with a leaning church tower and crows on the power line, the mayor running after a departing service car waving one more small request on a note.",
    "gas-heat-cooperative": "A cooperative-owned small gas and heating plant in a village, residents in winter jackets warming their hands at a heating pipe with a small flame logo shape, a heat pump unit beside it.",
    "regional-power-fibre-supplier": "A regional utility worker on a cherry picker mounts both a power line and a bright orange fibre cable on the same pole, a van below with cable reels.",
    "wastewater-association-oberland": "A wastewater treatment plant high in the hills with mountains behind, cows grazing next to the clarifier basins, a committee meeting in a small hut with a flip chart.",
    "radio-tower-operator": "A tall radio tower on a hill with antennas, a technician climbing it with a safety harness, signal waves drawn around the top, a small service hut below.",
    "big-city-utility": "A big city skyline with power pylons, gas holders, district heating chimneys and water towers integrated among skyscrapers, a giant tender document stack in front of the utility headquarters.",
    # --- Customers (expansion)
    "engineering-firm-oak-partners": "An engineering firm's arborist with a tablet inspects a large oak tree next to an overhead power line, marking a branch with a tape; a small office building with a tree logo shape.",
    "surveyors-plumb-sons": "A father and two sons in surveyor vests with a tripod total station, a plumb bob and a measuring rod in a field, one son holding up a tablet with a map.",
    "planning-office-criss-cross": "A planning office with a large drawing table covered in criss-crossing coloured route lines; a planner with a pencil behind the ear scratches his head at the tangle.",
    "municipal-it-service-provider": "A municipal IT service provider: a modest town hall building connected by a colourful cable to a small server room, an IT technician carrying a server with a sticky note.",
    "systems-house-grid-works": "A systems house office with a big network diagram on the wall connecting a power pylon and a fibre tower, technicians in polo shirts at desks plugging cables into a central hub.",
    "municipal-utility-posemuckel": "A tiny utility in a far-away village proudly testing a shiny pre-release tablet app, a staff member holding it up like a trophy while the others crowd around excitedly.",
    "municipal-utility-dingenskirchen": "An old-fashioned utility office with a beige CRT computer from the 1990s still in use, a loyal clerk patting it affectionately; a framed photo of the original installation team on the wall.",
    "grid-company-centre-freshly-spun-off": "A brand-new grid company office with packing boxes, fresh paint and a sign shape without text, staff carrying an old heavy computer from the parent company's building across the street.",
    "heat-transition-cooperative": "Villagers installing heat pumps and laying district heating pipes together on a sunny day, a small solar thermal field and a sand clock showing time running out.",
    "municipal-data-centre-south": "A municipal data centre with rows of server racks, cool blue lights, a technician on a tablet next to a district heating pipe using the servers' waste heat.",
    # --- Events (base game)
    "meeting-that-could-have-been-an-email": "A meeting room full of bored office workers slumped in chairs; one person presents a single slide that shows only a tiny envelope icon, while the wall clock shows a long time has passed.",
    "excavator-finds-the-cable": "A small yellow excavator at a roadside trench has just lifted a thick cable out of the ground, with tiny sparks. The driver leans out of the cab with a shocked face; next to the trench, a surveyor holds a tablet showing a map line drawn clearly beside the real cable. Traffic cones.",
    "wrong-coordinate-system": "A confused field worker stands in the middle of a desert next to a manhole cover, holding a tablet map that points to a green town far away on the horizon; a camel looks on.",
    "new-regulation": "An official in a suit drops a thick new regulation binder onto an already overloaded desk, the desk bending under the weight, while the office worker behind it stares in disbelief.",
    "funding-deadline": "A fibre project team sprinting to a post box with a huge application folder as an hourglass towers behind them, the last grains of sand falling.",
    "update-during-the-customer-demo": "A presenter at a customer demo freezes in horror as the projected screen shows a big progress bar of an update installing; the customers around the table raise their eyebrows.",
    "merge-conflict": "Two developers each pull on the opposite end of the same long paper strip of code, which tears in the middle; colourful code bars spill out like confetti.",
    "wiki-reorganization": "A small office worker stands lost in an enormous library-like maze of shelves with folders, holding a map and a torch, signs on the shelves showing only arrows pointing in all directions.",
    "dead-zone": "A field technician on a rural hill holds a smartphone high above his head, standing on one leg, searching for signal; the phone shows an empty signal bar, a cow watches.",
    "ticket-system-migration": "Movers carry boxes full of paper tickets from an old ticket system computer to a new shiny one; a few tickets fall out of a box and flutter away unnoticed.",
    "headhunter-calls": "A slick headhunter in sunglasses peeks over an office cubicle wall holding a fishing rod with a juicy job offer envelope as bait, while a developer looks tempted.",
    "month-end-close": "An office worker at a desk on the last day of the month frantically fills in a huge timesheet, a calendar with the last day circled, a stack of booked hours paper sliding into an out-tray.",
    # --- Events (expansion)
    "municipal-heat-planning": "A town planning meeting around a big town map where colourful district heating pipes are being drawn in, planners in winter coats, a warm glowing house model on the table.",
    "skills-shortage": "A recruiter stands alone at a job fair booth with a huge stack of job ads and an empty queue, a single tumbleweed rolling past.",
    "release-postponed": "A rocket labelled only with a product box shape on a launch pad, its countdown display showing a sad face, engineers in blue hoodies pushing it back into the hangar.",
    "penetration-test": "A friendly hacker in a hoodie and a white hat easily opens a big padlock on a server door with a tiny key, while a security guard behind him facepalms.",
    "license-audit": "An auditor with round glasses and a clipboard counts software boxes on a shelf with a magnifying glass, a nervous office worker standing beside her.",
    "christmas-party": "An office Christmas party with a decorated tree, paper party hats and a buffet, a colleague accidentally dropping a paper ticket into the punch bowl, everyone laughing.",
    "autumn-storm": "A strong autumn storm with flying leaves; a big tree has fallen onto an overhead power line, a smug arborist in the foreground with crossed arms and an I-told-you-so expression.",
    "new-org-chart": "Office workers sit in a mandatory workshop while a consultant rearranges boxes of an org chart on a wall; the new chart looks exactly like the old one hanging next to it.",
    "intern-deletes-the-test-database": "A young intern stares in horror at his screen after pressing a big red button, a trash can icon glowing, colleagues behind him slowly turning around.",
    "hackathon": "A hackathon night with developers on bean bags, pizza boxes, energy drinks and laptops, a whiteboard with a quick sketch of an app, everyone excited and building something fast.",
    "user-conference": "A user conference with a lavish buffet in front and a speaker on stage showing a roadmap slide with blurred icons; the audience is busy with the buffet.",
    # --- Awards
    "feature-king": "A developer wearing a golden crown sits on a throne made of stacked product boxes, holding a keyboard like a sceptre, proud and slightly smug.",
    "ticket-hero": "A proud office worker stands like a superhero on an empty, tidy desk, a blue office blanket as a cape, fists on hips, while a paper shredder at their feet swallows a long stream of paper tickets. A small golden trophy on the desk, confetti in the air.",
    "customer-darling": "A beaming office worker surrounded by happy customers from small utilities who hug and cheer them, one handing over a heart-shaped thank-you card.",
    "municipal-whisperer": "A calm office worker whispers into the ear of a small cartoon town hall building that smiles back blissfully, little hearts floating up from its chimney.",
    "interface-pope": "An office worker in a tall ceremonial hat made of stacked plugs and sockets blesses a cable connection with a raised hand, cables arranged like a halo behind.",
    "customizing-artist": "An artist with a beret customises a standard product box with brushes and a wrench, adding countless little extra knobs, flags and gears until it looks wildly unique.",
    "pure-standard": "A minimalist office worker presents a perfectly clean, plain product box on a white pedestal like a museum exhibit, with a single spotlight.",
    "full-coverage": "An office worker stands on a small globe-like landscape that contains a power pylon, a gas flame, a water drop, a heating pipe and a fibre tower, arms wide open.",
    "team-player": "A cheerful team lead in the middle of a group photo of many colleagues with arms around each other, everyone giving a thumbs-up.",
    "release-hero": "A developer bursts through a paper banner like an athlete at a finish line, carrying a large product box above the head, colleagues cheering.",
    "field-service-pro": "A field service technician with a rugged tablet, a hard hat and a tool belt stands confidently on top of a utility van, a phone in each pocket.",
    "key-account-hero": "An office worker carries a huge, smiling customer building on their back like a mountaineer with a rope and a golden medal.",
    "license-champion": "An office worker sits behind a desk stacked with neatly piled golden coins and paper licence certificates, a golden crown on a document stack.",
    "customer-variety": "An office worker in front of a colourful map with many different pins, each pin topped with a tiny utility building of a different kind.",
    "maintenance-champion": "An office worker on a winner's podium holds a golden wrench trophy, a calendar behind them with every quarter checked off.",
    "lean-organisation": "A single office worker sits in a big empty open-plan office with many empty chairs, holding up a small trophy with a satisfied smile.",
    # --- Quarters
    "q1-budget-approval": "A finance manager in a suit cuts the ribbon on a big money box, coins and cards spilling out to a happy team at the start of the year, snow outside the window.",
    "q2-trade-fair-season": "A busy trade fair hall with many booths, banners without text and visitors with tote bags, a team carrying a booth wall through the crowd.",
    "q3-summer-holidays": "An empty office in summer with a fan turning, out-of-office notes on chairs; through the window, colleagues on a beach with sunglasses and an inflatable flamingo.",
    "q4-year-end-rally": "A frantic year-end office with tinsel and a Christmas tree, developers rushing with boxes towards a door labelled only with a calendar showing December 23, a project manager blowing a whistle.",
    # --- Target agreements
    "municipal-caretaker": "A caring office worker waters two small potted town hall buildings like plants with a watering can, both smiling.",
    "release-cadence": "A metronome on a desk ticking steadily while four product boxes march out of a door in a neat row, one per tick.",
    "ticket-discipline": "An office worker sits at a perfectly empty, clean desk with a single paper ticket neatly pinned to the wall, nodding in satisfaction.",
    "sector-spread": "An office worker juggles a power pylon, a gas flame, a water drop and a heating pipe in the air with ease.",
    "innovation-driver": "An inventor-like office worker with goggles on the forehead pushes a cart with a glowing DNA double helix model through the office, colleagues amazed.",
    "full-team": "A team lead proudly presents their small team lined up in a row like a sports team photo, everyone in matching hoodies.",
    "big-fish": "An office worker in a small boat struggles happily with a fishing rod as an enormous fish shaped like a big city skyline breaks the water surface.",
    "interface-champion": "An office worker stands in front of a wall full of plugs and sockets, connecting many colourful cables with a champion's belt around the waist.",
    "field-force": "A row of field service workers with tablets and hard hats march out of the office door confidently like a team, each holding up a smartphone.",
    "module-owner": "An office worker proudly holds two large puzzle pieces shaped like product modules and fits them into a bigger product puzzle.",
    "broad-customer-base": "An office worker standing on a stage looks out at an audience made up of many small different utility buildings with faces, all waving.",
    "project-business": "An office worker carries a toolbox overflowing with wrenches and spanners toward a customer building, rolling up sleeves determinedly.",
    "recurring-revenue": "A friendly office worker turns the crank of a small machine that drops a card into a tray at regular intervals, a calendar with quarters next to it.",
    # --- Year mottos
    "year-of-the-cloud": "Office desks floating on soft clouds high above a city, developers typing calmly while a cable plug dangles down from the clouds towards the ground.",
    "new-management": "A new boss in a sharp suit enters the office carrying a trophy shelf with four empty trophy spots, staff watching curiously from their desks.",
    "austerity-year": "An office worker clutches a small thin wallet in front of a vending machine, a chain and padlock on the office coffee machine behind them.",
    "growth-year": "A small office building sprouting upward like a plant, new floors growing out of it, staff watering it with a big watering can.",
    "agile-transformation": "A team of office workers in a sprint relay race passing a baton made of a sticky note, a coach with a stopwatch and a kanban board at the finish line.",
    "certification-year": "An auditor pins a large certificate seal onto an office worker's chest while a tall stack of paper tickets wobbles dangerously behind them.",
    "year-of-the-heat-transition": "A cosy town in winter with heat pumps, district heating pipes and warm glowing windows, residents in scarves giving a thumbs-up to a heating plant.",
    # --- Mini expansion "Hotfix" (booster.py)
    "most-valuable-team": "Three proud colleagues in a row hold up a gleaming trophy together, each wearing a slightly too expensive blazer; a stack of polished nameplates and a golden coffee mug stand on a podium beside them.",
    "fibre-pioneer": "A cheerful field technician plants a small flag on a green hill next to a freshly dug trench, a big reel of glowing orange fibre cable beside her and a radio tower in the distance; a tiny trophy sits on the reel.",
    "budget-cut": "A manager with giant scissors cuts a long paper budget chart in half while an office worker hastily hides playing cards behind her back; the bars on the chart shrink from green to red.",
    "back-from-parental-leave": "A smiling colleague returns to her desk carrying a box, a baby stroller parked behind her, and finds the desk buried under a mountain of colourful sticky notes; two coworkers peek over a partition wall, delighted.",
    "customer-advisory-board": "A long meeting table full of customers from different utilities, all raising their hands at once with eager faces, while a product manager at the head of the table frantically writes an endless wish list on a flip chart.",
    "feature-freeze": "A laptop frozen solid in a block of ice on an office desk, icicles hanging from its screen, a developer in a woolly hat and scarf gently chiselling at it with a tiny hammer; snowflakes drift through the office.",
    "valuable-team": "Two colleagues proudly lean on a small treasure chest overflowing with gold coins in the middle of an open-plan office, a third one polishing a coin with a cloth.",
    "fibre-offensive": "A small excavator and a technician lay a bright orange fibre cable across a village landscape towards several houses at once, two large cable reels rolling downhill ahead of them.",
    "early-bird": "A cheerful early bird in a tiny tie sits on a desk calendar at sunrise, a worm-shaped USB cable in its beak, while the office behind it is still empty and dark.",
    "firefighting": "A support agent in a red firefighter helmet sprays a fire extinguisher at a smoking server rack, small flames dancing on top; a pile of yellow ticket slips flutters around her feet.",
    "staffing-year": "A long, happy queue of new hires walks into an office building through a revolving door, each carrying a cardboard box; a recruiter at the door hands out welcome mugs.",
    "billing-year": "An office worker proudly holds up a clipboard with a fully ticked time sheet while a happy accountant behind him catches a shower of invoices falling from the ceiling.",
    "customer-year": "A busy marketplace stall where many customers from utilities queue to hand over contract scrolls to a delighted salesperson; the queue stretches far into the background.",
    # --- Mini expansion "Testfall" / "Test Case" (booster2.py, formerly "Hotfix 2")
    "management": "A beaming managing director in a mustard-gold suit stands at a lectern and points proudly at a large KPI chart on an easel; only one bar rises steeply and a small trophy with a ribbon sits right on top of it, while two employees in the background exchange knowing glances.",
    "training": "A cheerful trainer in a green cardigan stands at a flip chart showing a simple staircase of coloured bars, while a small junior developer climbs real stairs out of the chart and arrives at the top wearing a slightly bigger, more confident outfit; two colleagues in the audience take notes.",
    "year-end-closer": "A breathless salesperson in a gold tie sprints through a finish-line tape stretched across an office corridor, waving a signed contract scroll above his head; a giant wall calendar behind him shows the last page of the year, and colleagues cheer with confetti and party hats.",
    # --- Testfall T0.3: main-deck employees (images delivered 9.12.2026)
    "product-owner": 'A cheerful product owner woman with short curly hair holds up a sticky note like a winning lottery ticket in front of a wall-sized board of colourful sticky notes in neat columns; one column of notes curls up and almost falls off, and she does not notice.',
    "software-architect": "A thoughtful software architect woman in her fifties with grey bob hair and reading glasses stands at a large whiteboard, pointing at a diagram of neat boxes and arrows; behind her a colleague's sticky-tape bridge connects two of the boxes in a wobbly way, and she raises one eyebrow.",
    "head-of-development": 'A smiling head of development with a neat beard and a lanyard walks briskly past a row of desks, handing a single glowing task card over his shoulder to a surprised developer without looking back, a coffee cup in his other hand.',
    "ux-designer": 'A young UX designer woman with a colourful hair clip holds a large smartphone mock-up and nudges one button on its screen a tiny bit to the left with a fingertip, squinting with total concentration; colour swatches and wireframe sketches are pinned on a board behind her.',
    "devops-engineer": 'A calm DevOps engineer with a hoodie and a headset sits cross-legged on top of a humming server rack, balancing a laptop on the knees, while small cartoon flames on a cable behind are casually put out with a tiny fire extinguisher held in the other hand; a pipeline of conveyor-belt boxes runs past below.',
    "tech-lead": 'A confident tech lead in his thirties with rolled-up sleeves stands between a customer and two developers, holding a large network diagram scroll with one hand and an orange wrench in the other, giving a thumbs-up to the customer while glancing sideways at a big wall clock.',
    "experienced-trainer": "A seasoned trainer in his sixties with a grey moustache and a green cardigan stands in a customer's meeting room in front of a projected screen with a simple map, holding a laser pointer like a conductor's baton; in front of him a row of utility staff in high-visibility vests sit at laptops, one hiding a phone under the table.",
    "webinar-host": 'A friendly webinar host woman with a headset sits in front of a laptop and a ring light, waving enthusiastically at a screen that shows a grid of small video tiles, most of them dark or showing only a nameless grey silhouette; a cup of tea steams next to her.',
    "change-manager": 'A patient change manager woman with braided hair gently leads a small group of office workers by the hand across a narrow wooden bridge from an old grey office with a typewriter to a bright new office with a big screen showing a simple map; one worker still clutches a stack of paper forms.',
    "e-learning-author": 'A cheerful young e-learning author with a beanie sits at a desk with a microphone on a stand and a big monitor showing a long row of identical video thumbnails stretching far off the edge of the screen; he records with great enthusiasm while a progress bar crawls along.',
    "authorized-signatory": 'A well-dressed authorized signatory in his fifties in a mustard-gold suit signs a tall stack of contracts with a big fountain pen without looking, eyes closed and smiling contentedly, while an assistant keeps sliding more sheets under the pen from the side.',
    "in-house-counsel": 'A sharp in-house counsel woman with a neat bun and rectangular glasses holds up a contract scroll so long it unrolls across the floor of the office, pointing with a magnifying glass at one tiny line of fine print while a salesperson behind her sweats nervously.',
    "bid-manager": "A breathless bid manager woman in a mustard-gold blazer slams her finger on a laptop's enter key at the last second, a large wall clock behind her with both hands pointing straight up to midnight, papers flying around her and an empty coffee pot on the desk.",
    "partner-manager": "A beaming partner manager with slicked-back hair shakes hands with a smiling partner across a desk, both holding a giant blank cardboard cheque with only a big star symbol on it; the partner holds a much bigger piece of it, and the partner manager doesn't notice.",
    "test-manager": 'A meticulous test manager woman with a purple cardigan and a clipboard ticks off a very long checklist that unrolls down to the floor; a tiny robot next to her runs in circles holding a green flag, and a magnifying glass hangs from her belt.',
    "data-protection-officer": 'A serious data protection officer woman with a purple scarf stands in front of a filing cabinet, holding up one hand in a firm stop gesture to a colleague who is carrying a big box of papers; a large padlock hangs on the cabinet, and a small shield badge is pinned to her jacket.',
    "release-manager": 'A determined release manager woman with a purple headset stands like a crossing guard in front of a big red release button, holding up a round stop sign without text, while a developer behind her tries to sneak past with a box labelled only with a rocket symbol; an office window behind them shows a late-afternoon sunset before the weekend.',
    "test-automation-engineer": 'A proud test automation engineer with a purple t-shirt and big headphones points at a monitor showing exactly two large green check marks and a lot of empty space; a small toy robot on the desk gives a thumbs-up.',
    "hr-officer": 'A friendly HR officer woman with a slate-grey blazer sits behind a desk with a tall stack of job applications and a small potted plant, holding up a welcome mug with a heart symbol towards an empty chair, waiting hopefully.',
    "head-of-finance": 'A calm head of finance in his fifties with a slate-grey waistcoat and half-moon glasses carefully pushes a heavy box labelled only with a coin symbol across a line on the floor marked by a calendar page into the next year, a large calculator tucked under his arm.',
    "controller": 'A precise controller woman with a slate-grey suit and a sleek bob holds a single receipt up to the light with tweezers, a huge spreadsheet of coloured cells glowing on the monitor behind her and a row of neatly labelled folders without text on the shelf.',
    "year-of-interfaces": "A central blue product box with many colourful cables and plugs fanning out to small connected buildings around it, an engineer happily plugging in yet another cable.",

}

KIND_LABEL = {
    "emp": "Mitarbeiter", "role": "Rollen (Grundspiel)", "xrole": "Rollen (Erweiterung)", "cust": "Kunden (Grundspiel)",
    "xcust": "Kunden (Erweiterung)", "event": "Ereignisse (Grundspiel)", "xevent": "Ereignisse (Erweiterung)",
    "award": "Auszeichnungen (Grundspiel)", "xaward": "Auszeichnungen (Erweiterung)", "quarter": "Quartale",
    "obj": "Zielvereinbarungen (Erweiterung)", "motto": "Jahresmottos (Erweiterung)",
    # mini expansion "Hotfix": always last, so new prompts are easy to copy out
    "haward": "Auszeichnungen (Hotfix)", "hevent": "Ereignisse (Hotfix)", "hobj": "Zielvereinbarungen (Hotfix)",
    "hmotto": "Jahresmottos (Hotfix)", "h2role": "Rollen (Testfall)", "h2award": "Auszeichnungen (Testfall)",
    "h2emp": "Mitarbeiter (Testfall)",
}

JS = r"""
global.window={};eval(require('fs').readFileSync('web/data.js','utf8'));const D=window.GAME_DATA,X=D.exp||{},H=D.booster||{},H2=D.booster2||{};
const seen=new Set(),out=[];
const add=(kind,c,group)=>{if(!c.art)return;const s=c.art.replace('art/','').replace(/\.(svg|webp|png|jpg)$/,'');if(seen.has(s))return;seen.add(s);
 out.push({kind,slug:s,name:c.name,de:c.nameDe||c.name,group:group||'',groupDe:(D.roleLabelDe||{})[group]||c.typeDe||group||''});};
D.main.forEach(c=>add('emp',c,c.role));D.roles.forEach(c=>add('role',c,c.key));(X.roles||[]).forEach(c=>add('xrole',c,c.key));
D.customers.forEach(c=>add('cust',c,c.type));(X.customers||[]).forEach(c=>add('xcust',c,c.type));
D.events.forEach(c=>add('event',c));(X.events||[]).forEach(c=>add('xevent',c));
D.awards.forEach(c=>add('award',c));(X.awards||[]).forEach(c=>add('xaward',c));
D.quarters.forEach(c=>add('quarter',c));(X.objectives||[]).forEach(c=>add('obj',c));(X.mottos||[]).forEach(c=>add('motto',c));
(H.awards||[]).forEach(c=>add('haward',c));(H.events||[]).forEach(c=>add('hevent',c));(H.objectives||[]).forEach(c=>add('hobj',c));(H.mottos||[]).forEach(c=>add('hmotto',c));
(H2.roles||[]).forEach(c=>add('h2role',c,c.key));(H2.awards||[]).forEach(c=>add('h2award',c));(H2.main||[]).forEach(c=>add('h2emp',c,c.role));
console.log(JSON.stringify(out));
"""


def colour_line(kind, group):
    if kind in ("emp", "role", "xrole", "h2role", "h2emp"):
        bg, acc = ROLE[group]
        return f"Background: {bg}; main character wears {acc}."
    if kind in ("cust", "xcust"):
        return f"Background: soft sky and landscape tones; accent colour {CUST[group]}."
    base = kind[2:] if kind.startswith("h2") else kind[1:] if kind[0] in "xh" and kind[1:] in OTHER else kind
    bg, acc = OTHER[base]
    return f"Background: {bg}; accent colour {acc}."


def main():
    cards = json.loads(subprocess.run(["node", "-e", JS], cwd=HERE, capture_output=True, text=True, encoding="utf-8", check=True).stdout)
    lines = [
        "# Raus damit! — Bild-Prompts für alle Karten",
        "",
        "Erzeugt von `make_prompts.py` aus den Kartendaten (nicht von Hand bearbeiten, sondern dort ändern und neu erzeugen).",
        f"{len(cards)} Illustrationen. Stil: flache, weich schattierte Vektor-Illustration (siehe `illustrationen_probelauf.md`).",
        "",
        "## Anleitung",
        "",
        "- Jeder Block unten ist ein **fertiger Prompt** (Motiv + Stil + Farbe + Format) zum Kopieren.",
        "- **Format:** Mitarbeiter **13:5** (z. B. 2000 × 770 px, Midjourney `--ar 13:5`), alle anderen **19:10** (z. B. 1900 × 1000 px, `--ar 19:10`).",
        "- Ergebnis als PNG/WebP unter dem angegebenen **Dateinamen** in `assets/art_raster/` speichern. Zuschnitt und Einbau übernimmt Claude.",
        "- Beim Auswählen prüfen: klein noch erkennbar, **kein Text** im Bild, Hintergrundfarbe passt zur Kartenart.",
        "- Mehrere Karten mit gleichem Namen (z. B. 4× Junior-Entwickler) teilen sich ein Bild.",
        "",
        "## Inhalt",
        "",
    ]
    order = list(KIND_LABEL)
    for k in order:
        n = sum(c["kind"] == k for c in cards)
        if n:
            lines.append(f"- [{KIND_LABEL[k]}](#{KIND_LABEL[k].lower().replace(' ', '-').replace('(', '').replace(')', '')}) — {n}")
    missing = []
    for k in order:
        group = [c for c in cards if c["kind"] == k]
        if not group:
            continue
        lines += ["", f"## {KIND_LABEL[k]}", ""]
        for c in group:
            fmt = "13:5" if k in ("emp", "h2emp") else "19:10"
            motif = M.get(c["slug"])
            if not motif:
                missing.append(c["slug"])
                motif = "TODO: motif missing — describe the scene here."
            who = f" · {c['groupDe']}" if c["groupDe"] else ""
            lines += [f"### {c['de']}" + (f" / {c['name']}" if c["de"] != c["name"] else ""),
                      f"Datei: `{c['slug']}.png` · Format {fmt}{who}", "",
                      "```", f"{motif} {STYLE} {colour_line(k, c['group'])} Wide banner format {fmt}.", "```", ""]
    out = DOCS / "illustration_prompts.md"
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {out.name}: {len(cards)} prompts" + (f", MISSING motifs: {missing}" if missing else ""))


if __name__ == "__main__":
    main()
