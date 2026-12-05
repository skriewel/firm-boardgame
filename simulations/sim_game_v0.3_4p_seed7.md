# Simulated 4-player game (seed 7, rules v0.3)

## Setup

- **P1** is offered *Standard Development* / *Project Development* and keeps **Project Development**.
- **P2** is offered *Sales* / *Sales* and keeps **Sales**.
- **P3** is offered *Project Development* / *Project Management* and keeps **Project Management**.
- **P4** is offered *Consulting* / *Support* and keeps **Support**.
- Awards this year: Customizing Artist, Full Coverage, Pure Standard
- P1 starting hand: Sales Rep [Sales, –, cost 2] / Control System Link [🔌, ship 2, ★2]; Project Developer [Project Dev, 🔌, cost 2] / Fault Management [📱🔌, ship 2, ★2]; Support Agent [Support, –, cost 0] / Gas Module [🔥, ship 2, ★3]; Gantt Artist [Project Manager, –, cost 3] / 3D View [🗺, ship 2, ★2]; Junior Developer [Standard Dev, 📱, cost 1] / House Connection Process [📊🗺, ship 2, ★2]
- P2 starting hand: Senior Developer [Standard Dev, 📊🗺, cost 3] / Fibre Module [📡, ship 2, ★3]; Support Agent [Support, –, cost 0] / Regulatory Report [📊, ship 1, ★2]; Senior Consultant [Consultant, 📱🗺, cost 3] / Plotting in A0 [🗺, ship 0, ★1]; Senior Developer [Standard Dev, 🔌🗺, cost 3] / Tablet Mode [📱, ship 0, ★0]; Script Wizard [Project Dev, 📊📱🔌🗺, cost 2] / CSV Import Wizard [🔌, ship 1, ★1]
- P3 starting hand: Industry Expert [Consultant, 📊📱🗺, cost 4] / Contract Management [📊, ship 1, ★1]; Project Manager [Project Manager, –, cost 2] / Work Orders [📱📊, ship 2, ★2]; Senior Consultant [Consultant, 📊🗺, cost 3] / Dark Mode for Maps [🗺, ship 0, ★0]; App Developer [Standard Dev, 📱, cost 2] / Topology Check [🗺 🧬, ship 2, ★3]; Junior Developer [Standard Dev, 🔌, cost 1] / Workflow Engine [📊, ship 2, ★2]
- P4 starting hand: Senior Developer [Standard Dev, 📱🔌, cost 3] / Database Upgrade [🔌 🧬, ship 1, ★2]; After-Hours Hotfixer [Project Dev, 📱🔌, cost 3] / Billing Interface [🔌📊, ship 2, ★2]; GIS Apprentice [Project Dev, 🗺, cost 1] / Route Planning [📱, ship 1, ★1]; Project Manager [Project Manager, –, cost 2] / 5G Rollout [📡, ship 2, ★2]; Project Developer [Project Dev, 🗺, cost 2] / Damage Report [📱, ship 1, ★1]

## Q1 — Budget Approval / Q1 — Budgetfreigabe

*Quarter rule:* Each player draws 2 cards.
*Event:* **Merge Conflict** — At the Review: if 2+ players shipped this quarter, each of them takes 1 🎫.

  - P1 draws 2 (budget approval).
  - P2 draws 2 (budget approval).
  - P3 draws 2 (budget approval).
  - P4 draws 2 (budget approval).

*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Regional Water Supplier (💧+🗺📱, ★4); Regional Gas Network (🔥+🗺🔌, ★4); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺📊📱, ★7); Telecom Giant (📡+🗺🔌🔌📱, ★8); Municipal Utility Schilda (⚡🔥💧+🗺📊, ★5)

- **P1 sells** Regional Water Supplier (💧 + 🗺📱, ★4) as **custom deal**; uses: Project Development (role card).
  - places 1 🔧.
  - P1 draws 4 (license fee + project payout).
  - P1 draws 1 (Project Development role).
- **P2 hires** Script Wizard [Project Dev, 📊📱🔌🗺] (cost 2).
  - P2 pays 2 card(s) for hiring: Tablet Mode, Plotting in A0.
- **P3 hires** Junior Developer [Standard Dev, 🔌] (cost 1).
  - P3 pays 1 card(s) for hiring: Dark Mode for Maps.
- **P4 hires** GIS Apprentice [Project Dev, 🗺] (cost 1).
  - P4 pays 1 card(s) for hiring: ERP Interface.
- **P1 hires** Junior Developer [Standard Dev, 📱] (cost 1).
  - P1 pays 1 card(s) for hiring: REST API.
- **P2 sells** Municipal Utility Schilda (⚡🔥💧 + 🗺📊, ★5) as **presale (sideways)**; uses: Script Wizard.
  - places 1 🔧.
- **P3 hires** Field Service Consultant [Consultant, 📱] (cost 2).
  - P3 pays 2 card(s) for hiring: Contract Management, Work Orders.
- **P4 hires** App Developer [Standard Dev, 📱] (cost 2).
  - P4 pays 2 card(s) for hiring: Damage Report, 5G Rollout.
- **P1 ships** Fault Management [📱🔌, ★2] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Cost Center Accounting, Network Tracing.
- **P2 hires** Senior Developer [Standard Dev, 📊🗺] (cost 3).
  - P2 pays 3 card(s) for hiring: Regulatory Report, GPS Survey, District Heating Module.
- **P3 books hours** (billable: Field Service Consultant).
  - P3 draws 2 (booked hours).
- **P4 books hours** (billable: GIS Apprentice).
  - P4 draws 2 (booked hours).

**Review**
- Service Release: Fault Management
  - P1 migration: 1 unit(s).
  - P1 pays 1 card(s) for migration: 3D View.
  - P2 migration: 1 unit(s).
  - P2 takes 1 🎫 (migration) → 1 🎫.
  - P1 draws 1 (maintenance).
- **P1**: hand 7, 🎫 0, ★tokens 0 | team: *Project Development (role card)*, Junior Developer | repo: Fault Management | contracts: Regional Water Supplier 🔧
- **P2**: hand 0, 🎫 1, ★tokens 0 | team: *Sales (role card)*, Script Wizard, Senior Developer | repo: – | contracts: Municipal Utility Schilda 🔧 (sideways)
- **P3**: hand 4, 🎫 0, ★tokens 0 | team: *Project Management (role card)*, Junior Developer, Field Service Consultant | repo: – | contracts: –
- **P4**: hand 4, 🎫 0, ★tokens 0 | team: *Support (role card)*, GIS Apprentice, App Developer | repo: – | contracts: –

## Q2 — Trade Fair Season / Q2 — Messezeit

*Quarter rule:* Reveal 1 extra contract into the market this quarter.
*Event:* **Meeting That Could Have Been an Email** — Each player exhausts 1 employee.

  - P1 exhausts Project Development (role card) (meeting).
  - P2 exhausts Sales (role card) (meeting).
  - P3 exhausts Project Management (role card) (meeting).
  - P4 exhausts Support (role card) (meeting).

*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Regional Gas Network (🔥+🗺🔌, ★4); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺📊📱, ★7); Telecom Giant (📡+🗺🔌🔌📱, ★8); Telecom Group (📡+🗺📊🔌📱, ★8); Fibre Cooperative (📡+🗺, ★3); County Fibre Rollout (📡+🗺📊, ★4)

- **P2 books hours** (billable: Script Wizard).
  - P2 draws 2 (booked hours).
- **P3 ships** Gas Module [🔥, ★3] with Junior Developer (cost 2) → pending.
  - P3 pays 2 card(s) for shipping: Web Map Viewer, Topology Check.
- **P4 books hours** (billable: GIS Apprentice).
  - P4 draws 2 (booked hours).
- **P1 ships** Gas Module [🔥, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Push Notifications, Offline Sync (mostly works).
  - P2 pays 1 card(s) for standardizing: Fibre Module.
- **P2 standardizes** 1 🔧 on Municipal Utility Schilda with Senior Developer: +1★.
- P3: Project Management role readies Junior Developer (free, once per quarter).
- **P3 books hours** (billable: Field Service Consultant).
  - P3 draws 2 (booked hours).
- **P4 ships** District Heating Module [♨, ★3] with App Developer (cost 2) → pending.
  - P4 pays 2 card(s) for shipping: Webhook, Database Upgrade.
- **P1 hires** GIS Apprentice [Project Dev, 🗺] (cost 1).
  - P1 pays 1 card(s) for hiring: Control System Link.
- **P2 books hours**.
  - P2 draws 1 (booked hours).
- **P3 books hours**.
  - P3 draws 1 (booked hours).
- **P4 books hours**.
  - P4 draws 1 (booked hours).
- **P1 books hours** (billable: GIS Apprentice).
  - P1 draws 2 (booked hours).

**Review**
- Service Release: Gas Module, Gas Module, District Heating Module
  - P1 migration: 1 unit(s).
  - P1 pays 1 card(s) for migration: Interface to the Interface.
  - P2's presold Municipal Utility Schilda goes live.
  - P2 draws 2 (presale activated).
  - P1 draws 1 (maintenance).
  - P2 draws 1 (maintenance).
  - County Fibre Rollout misses its funding deadline and leaves the market.
- **P1**: hand 4, 🎫 0, ★tokens 0 | team: *Project Development (role card)*, Junior Developer, GIS Apprentice | repo: Fault Management, Gas Module | contracts: Regional Water Supplier 🔧
- **P2**: hand 5, 🎫 1, ★tokens 1 | team: *Sales (role card)*, Script Wizard, Senior Developer | repo: – | contracts: Municipal Utility Schilda
- **P3**: hand 4, 🎫 0, ★tokens 0 | team: *Project Management (role card)*, Junior Developer, Field Service Consultant | repo: Gas Module | contracts: –
- **P4**: hand 4, 🎫 0, ★tokens 0 | team: *Support (role card)*, GIS Apprentice, App Developer | repo: District Heating Module | contracts: –

## Q3 — Summer Holidays / Q3 — Sommerurlaub

*Quarter rule:* Each player exhausts 1 employee (on vacation).
*Event:* **Excavator Finds the Cable** — The map was 2 m off. Each player with a 🗺 contract discards 1 card or takes 1 🎫.

  - P1 exhausts Project Development (role card) (summer holidays).
  - P2 exhausts Sales (role card) (summer holidays).
  - P3 exhausts Project Management (role card) (summer holidays).
  - P4 exhausts Support (role card) (summer holidays).
  - P1 pays 1 card(s) for excavator: Shapefile via Email.
  - P2 pays 1 card(s) for excavator: Single Sign-On.

*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Regional Gas Network (🔥+🗺🔌, ★4); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺📊📱, ★7); Telecom Giant (📡+🗺🔌🔌📱, ★8); Telecom Group (📡+🗺📊🔌📱, ★8); Fibre Cooperative (📡+🗺, ★3)

- **P3 sells** Municipal Utility Oberunterdorf (⚡🔥💧♨ + 🗺📊📱, ★7) as **license deal**; uses: product only.
  - P3 draws 3 (license fee + project payout).
- **P4 sells** Regional Gas Network (🔥 + 🗺🔌, ★4) as **license deal**; uses: product only.
  - P4 draws 2 (license fee + project payout).
- **P1 ships** District Heating Module [♨, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Gas Module, Coordinate Transformation.
- **P2 ships** New Symbol Catalog [🗺 🧬, ★3] with Senior Developer (cost 1) → pending.
  - P2 pays 1 card(s) for shipping: AI-Powered (it's an if).
- **P3 ships** Customer Portal [🔌📊, ★2] with Junior Developer (cost 2) → pending.
  - P3 pays 2 card(s) for shipping: Excel Export, Mass Data Import.
- **P4 ships** Field App [📱, ★2] with App Developer (cost 0) → pending.
- **P1 books hours** (billable: GIS Apprentice).
  - P1 draws 2 (booked hours).
- **P2 books hours** (billable: Script Wizard).
  - P2 draws 2 (booked hours).
- P3: Project Management role readies Junior Developer (free, once per quarter).
- **P3 books hours** (billable: Field Service Consultant).
  - P3 draws 2 (booked hours).
- **P4 books hours** (billable: GIS Apprentice).
  - P4 draws 2 (booked hours).
- **P1 books hours**.
  - *(main deck reshuffled)*
  - P1 draws 1 (booked hours).
- **P2 books hours**.
  - P2 draws 1 (booked hours).

**Review**
- Service Release: District Heating Module, New Symbol Catalog, Customer Portal, Field App — **data-model upgrade!**
  - P1 migration: 2 unit(s).
  - P1 takes 2 🎫 (migration) → 2 🎫.
  - P1 takes 1 🎫 (data-model migration scripts) → 3 🎫.
  - P2 takes 1 🎫 (data-model migration scripts) → 2 🎫.
  - P3 takes 1 🎫 (data-model migration scripts) → 1 🎫.
  - P4 takes 1 🎫 (data-model migration scripts) → 1 🎫.
  - P1 draws 1 (maintenance).
  - P2 draws 1 (maintenance).
  - P3 draws 2 (maintenance).
  - P4 draws 2 (maintenance).
  - P3 pays 1 card(s) for hand limit: Interface to the Other System.
  - P4 pays 2 card(s) for hand limit: Barcode Scanner, ERP Interface.
- **P1**: hand 4, 🎫 3, ★tokens 0 | team: *Project Development (role card)*, Junior Developer, GIS Apprentice | repo: Fault Management, Gas Module, District Heating Module | contracts: Regional Water Supplier 🔧
- **P2**: hand 6, 🎫 2, ★tokens 1 | team: *Sales (role card)*, Script Wizard, Senior Developer | repo: New Symbol Catalog | contracts: Municipal Utility Schilda
- **P3**: hand 7, 🎫 1, ★tokens 0 | team: *Project Management (role card)*, Junior Developer, Field Service Consultant | repo: Gas Module, Customer Portal | contracts: Municipal Utility Oberunterdorf
- **P4**: hand 7, 🎫 1, ★tokens 0 | team: *Support (role card)*, GIS Apprentice, App Developer | repo: District Heating Module, Field App | contracts: Regional Gas Network

## Q4 — Year-End Rally / Q4 — Jahresendrallye

*Quarter rule:* Project payout +1 per 🔧. Each 🔧 placed this quarter also gives its placer 1 🎫 (go-live on Dec 23). Migration this quarter can only be paid in 🎫. Reveal 2 extra contracts into the market.
*Event:* **Dead Zone** — This quarter, 📱 in the product doesn't count, unless 'Offline Mode' is released.


*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Telecom Giant (📡+🗺🔌🔌📱, ★8); Telecom Group (📡+🗺📊🔌📱, ★8); Fibre Cooperative (📡+🗺, ★3); Fibre Startup 'GlasFix' (📡+🗺📱, ★6); Water & Wastewater Board (💧+🗺📊📱, ★5, from Q5); County Consortium (⚡💧📡+🗺📊, ★6, from Q5); Wastewater Association Unterland (💧+🗺📱, ★4, from Q5)

- **P4 ships** Construction Site Management [📱📊, ★2] with App Developer (cost 1) → pending.
  - P4 pays 1 card(s) for shipping: 3D View.
- **P1 ships** Work Orders [📱📊, ★2] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Layer Manager, Inspection Checklists.
- **P2 ships** Maintenance Planning [📊, ★2] with Senior Developer (cost 1) → pending.
  - P2 pays 1 card(s) for shipping: Push Notifications.
- **P3 books hours** (billable: Field Service Consultant).
  - P3 draws 2 (booked hours).
- **P4 closes** 1 🎫 with Support (role card) → 0 🎫.
  - Support role: +1★.
- **P1 books hours** (billable: Project Development (role card)).
  - P1 draws 2 (booked hours).
- **P2 books hours** (billable: Script Wizard).
  - P2 draws 2 (booked hours).
- P3: Project Management (role card) readies Field Service Consultant (free).
- **P3 ships** Database Upgrade [🔌 🧬, ★2] with Junior Developer (cost 1) → pending.
  - P3 pays 1 card(s) for shipping: Excel Import.
- **P4 books hours** (billable: GIS Apprentice).
  - P4 draws 2 (booked hours).
- **P1 books hours** (billable: GIS Apprentice).
  - P1 draws 2 (booked hours).
- **P2 books hours**.
  - P2 draws 1 (booked hours).
- P3: Project Management role readies Junior Developer (free, once per quarter).
- **P3 books hours** (billable: Field Service Consultant).
  - P3 draws 2 (booked hours).

**Review**
- Service Release: Work Orders, Maintenance Planning, Database Upgrade, Construction Site Management — **data-model upgrade!**
  - P1 migration: 2 unit(s).
  - P1 takes 2 🎫 (migration) → 5 🎫.
  - P1 takes 1 🎫 (data-model migration scripts) → 6 🎫.
  - P2 takes 1 🎫 (data-model migration scripts) → 3 🎫.
  - P3 takes 1 🎫 (data-model migration scripts) → 2 🎫.
  - P4 takes 1 🎫 (data-model migration scripts) → 1 🎫.
  - P1 draws 1 (maintenance).
  - P2 draws 1 (maintenance).
  - P3 draws 2 (maintenance).
  - P4 draws 2 (maintenance).
  - **Escalation:** P1 has 6 🎫 → only 2 actions next quarter.
  - P2 pays 1 card(s) for hand limit: Excel Export.
  - P3 pays 4 card(s) for hand limit: Shapefile via Email, Tablet Mode, Webhook, Offline Sync (mostly works).
  - P4 pays 2 card(s) for hand limit: 5G Rollout, Cost Center Accounting.
  - Fibre Startup 'GlasFix' misses its funding deadline and leaves the market.
- **P1**: hand 6, 🎫 6, ★tokens 0 | team: *Project Development (role card)*, Junior Developer, GIS Apprentice | repo: Fault Management, Gas Module, District Heating Module, Work Orders | contracts: Regional Water Supplier 🔧
- **P2**: hand 7, 🎫 3, ★tokens 1 | team: *Sales (role card)*, Script Wizard, Senior Developer | repo: New Symbol Catalog, Maintenance Planning | contracts: Municipal Utility Schilda
- **P3**: hand 7, 🎫 2, ★tokens 0 | team: *Project Management (role card)*, Junior Developer, Field Service Consultant | repo: Gas Module, Customer Portal, Database Upgrade | contracts: Municipal Utility Oberunterdorf
- **P4**: hand 7, 🎫 1, ★tokens 1 | team: *Support (role card)*, GIS Apprentice, App Developer | repo: District Heating Module, Field App, Construction Site Management | contracts: Regional Gas Network

## Year-end close / Jahresabschluss

- Award **Customizing Artist** (Most 🔧 on your contracts.): {'P1': 1, 'P2': 0, 'P3': 0, 'P4': 0} → P1
- Award **Full Coverage** (Contracts in the most different sectors.): {'P1': 1, 'P2': 3, 'P3': 4, 'P4': 1} → P3
- Award **Pure Standard** (Most contracts without 🔧.): {'P1': 0, 'P2': 1, 'P3': 1, 'P4': 1} → P2, P3, P4

| Player | Role | Contracts | Repo features | ★ tokens | Awards | 🎫 | Hand (1★ per 3 cards) | **Total** |
|---|---|---|---|---|---|---|---|---|
| P1 | Project Development | 4 | 8 | 0 | 3 | -6 | 2 | **11** |
| P2 | Sales | 5 | 5 | 1 | 1 | -3 | 2 | **11** |
| P3 | Project Management | 7 | 5 | 0 | 4 | -2 | 2 | **16** |
| P4 | Support | 4 | 7 | 1 | 1 | -1 | 2 | **14** |

**Employee of the Year: P3 (Project Management)**
