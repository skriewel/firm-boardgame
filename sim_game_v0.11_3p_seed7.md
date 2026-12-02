# Simulated 3-player game (seed 7, rules v0.11)

## Setup

- **P1** is offered *Consulting* / *Project Management* and keeps **Consulting**.
- **P2** is offered *Project Development* / *Standard Development* and keeps **Project Development**.
- **P3** is offered *Sales* / *Support* and keeps **Support**.
- Awards this year: Team Player, Ticket Hero, Pure Standard
- P1 starting hand: Sales Rep [Sales, –, cost 2] / Control System Link [🔌, ship 2, ★2]; Project Developer [Project Dev, 🔌, cost 2] / Fault Management [📱🔌, ship 2, ★2]; Support Agent [Support, –, cost 0] / Gas Module [🔥, ship 2, ★3]; Gantt Artist [Project Manager, –, cost 3] / 3D View [🗺, ship 2, ★2]; Junior Developer [Standard Dev, 📱, cost 1] / House Connection Process [📊🗺, ship 2, ★2]
- P2 starting hand: Senior Developer [Standard Dev, 📊🗺, cost 3] / Fibre Module [📡, ship 2, ★3]; Support Agent [Support, –, cost 0] / Regulatory Report [📊, ship 1, ★2]; Senior Consultant [Consultant, 📱🗺, cost 3] / Plotting in A0 [🗺, ship 0, ★1]; Senior Developer [Standard Dev, 🔌🗺, cost 3] / Tablet Mode [📱, ship 0, ★0]; Script Wizard [Project Dev, 📊📱🔌🗺, cost 2] / CSV Import Wizard [🔌, ship 1, ★1]
- P3 starting hand: Industry Expert [Consultant, 📊📱🗺, cost 4] / Contract Management [📊, ship 1, ★1]; Project Manager [Project Manager, –, cost 2] / Work Orders [📱📊, ship 2, ★2]; Senior Consultant [Consultant, 📊🗺, cost 3] / Dark Mode for Maps [🗺, ship 0, ★0]; App Developer [Standard Dev, 📱, cost 2] / Topology Check [🗺 🧬, ship 2, ★3]; Junior Developer [Standard Dev, 🔌, cost 1] / Workflow Engine [📊, ship 2, ★2]

## Q1 — Budget Approval / Q1 — Budgetfreigabe

*Quarter rule:* Each player draws 2 cards.
*Event:* **Update During the Customer Demo** — The first player who sells this quarter takes 1 🎫.

  - P1 draws 2 (budget approval).
  - P2 draws 2 (budget approval).
  - P3 draws 2 (budget approval).

*Market:* National Power Grid Operator (⚡+🔌🔌📱📱, ★7); Regional Water Supplier (💧+🗺📱, ★4); Regional Gas Network (🔥+🗺🔌, ★4); Gas & Heat Cooperative (🔥♨+🗺🗺📊, ★5); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺🗺📊📱, ★7)

- **P1 hires** Junior Developer [Standard Dev, 📱] (cost 1).
  - P1 pays 1 card(s) for hiring: 3D View.
- **P2 sells** Regional Water Supplier (💧 + 🗺📱, ★4) as **custom deal**; uses: Project Development (role card).
  - places 1 🔧.
  - P2 draws 4 (license fee + project payout).
  - P2 takes 1 🎫 (update during the customer demo) → 1 🎫.
- **P3 hires** Junior Developer [Standard Dev, 🔌] (cost 1).
  - P3 pays 1 card(s) for hiring: Dark Mode for Maps.
- **P1 ships** Gas Module [🔥, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Database Upgrade, Control System Link.
- **P2 hires** Senior Developer [Standard Dev, 🔌🗺] (cost 3).
  - P2 pays 3 card(s) for hiring: Plotting in A0, CSV Import Wizard, 5G Rollout.
- **P3 hires** Project Developer [Project Dev, 🗺] (cost 2).
  - P3 pays 2 card(s) for hiring: REST API, Contract Management.
- **P1 books hours** (billable: Consulting (role card)).
  - P1 draws 2 (booked hours).
- **P2 ships** Line Information Portal [🗺📱, ★2] with Senior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Route Planning, Regulatory Report.
- **P3 books hours** (billable: Project Developer).
  - P3 draws 2 (booked hours).

**Review**
- Service Release: Gas Module, Line Information Portal
  - P2 migration: 1 unit(s).
  - P2 pays 1 card(s) for migration: GPS Survey.
  - P2 draws 1 (maintenance).
- **P1**: hand 4, 🎫 0, ★tokens 0 | team: *Consulting (role card)*, Junior Developer | repo: Gas Module | contracts: –
- **P2**: hand 4, 🎫 1, ★tokens 0 | team: *Project Development (role card)*, Senior Developer | repo: Line Information Portal | contracts: Regional Water Supplier 🔧
- **P3**: hand 4, 🎫 0, ★tokens 0 | team: *Support (role card)*, Junior Developer, Project Developer | repo: – | contracts: –

## Q2 — Trade Fair Season / Q2 — Messezeit

*Quarter rule:* Reveal 1 extra contract into the market this quarter.
*Event:* **Month-End Close** — Hours finally booked: each player draws 1 card per 🔧 on their contracts.

  - P2 draws 1 (month-end close).

*Market:* National Power Grid Operator (⚡+🔌🔌📱📱, ★7); Regional Gas Network (🔥+🗺🔌, ★4); Gas & Heat Cooperative (🔥♨+🗺🗺📊, ★5); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺🗺📊📱, ★7); Telecom Group (📡+🗺📊📊🔌📱, ★8); Wastewater Association Oberland (💧+🗺📊, ★4, from Q3)

- **P3 ships** ERP Interface [🔌, ★2] with Junior Developer (cost 1) → pending.
  - P3 pays 1 card(s) for shipping: Work Orders.
- **P1 ships** Fault Management [📱🔌, ★2] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Schematic Plans, Billing Interface.
  - Project Dev covers 1 missing sector(s) for 2 🔧.
- **P2 sells** Municipal Utility Oberunterdorf (⚡🔥💧♨ + 🗺🗺📊📱, ★7) as **custom deal**; uses: Project Development (role card).
  - places 2 🔧.
  - P2 draws 7 (license fee + project payout).
- **P3 books hours** (billable: Project Developer).
  - P3 draws 2 (booked hours).
- **P1 books hours** (billable: Consulting (role card)).
  - P1 draws 2 (booked hours).
- **P2 ships** Fibre Module [📡, ★3] with Senior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Push Notifications, Offline Sync (mostly works).
- **P3 hires** Project Developer [Project Dev, 🔌] (cost 2).
  - P3 pays 2 card(s) for hiring: Coordinate Transformation, Fibre Module.
- **P1 books hours**.
  - P1 draws 1 (booked hours).
- **P2 hires** GIS Apprentice [Project Dev, 🗺] (cost 1).
  - P2 pays 1 card(s) for hiring: Web Map Viewer.

**Review**
- Service Release: Fault Management, Fibre Module, ERP Interface
  - P2 migration: 3 unit(s).
  - P2 pays 3 card(s) for migration: Cost Center Accounting, Network Tracing, Gas Module.
  - P2 draws 3 (maintenance).
- **P1**: hand 4, 🎫 0, ★tokens 0 | team: *Consulting (role card)*, Junior Developer | repo: Gas Module, Fault Management | contracts: –
- **P2**: hand 7, 🎫 1, ★tokens 0 | team: *Project Development (role card)*, Senior Developer, GIS Apprentice | repo: Line Information Portal, Fibre Module | contracts: Regional Water Supplier 🔧, Municipal Utility Oberunterdorf 🔧 🔧
- **P3**: hand 1, 🎫 0, ★tokens 0 | team: *Support (role card)*, Junior Developer, Project Developer, Project Developer | repo: ERP Interface | contracts: –

## Q3 — Summer Holidays / Q3 — Sommerurlaub

*Quarter rule:* Each player exhausts 1 employee (on vacation).
*Event:* **Ticket System Migration** — Each player with 3+ 🎫 removes 1. (Lost in migration.)

  - P1 exhausts Consulting (role card) (summer holidays).
  - P2 exhausts Project Development (role card) (summer holidays).
  - P3 exhausts Support (role card) (summer holidays).

*Market:* National Power Grid Operator (⚡+🔌🔌📱📱, ★7); Regional Gas Network (🔥+🗺🔌, ★4); Gas & Heat Cooperative (🔥♨+🗺🗺📊, ★5); Telecom Group (📡+🗺📊📊🔌📱, ★8); Wastewater Association Oberland (💧+🗺📊, ★4)

- **P3 sells** National Power Grid Operator (⚡ + 🔌🔌📱📱, ★7) as **license deal**; uses: product only.
  - P3 draws 4 (license fee + project payout).
- **P1 sells** Regional Gas Network (🔥 + 🗺🔌, ★4) as **license deal**; uses: product only.
  - P1 draws 2 (license fee + project payout).
  - Project Dev covers 1 missing sector(s) for 2 🔧.
- **P2 sells** Gas & Heat Cooperative (🔥♨ + 🗺🗺📊, ★5) as **custom deal**; uses: GIS Apprentice.
  - places 2 🔧.
  - P2 draws 6 (license fee + project payout).
- **P3 sells** Wastewater Association Oberland (💧 + 🗺📊, ★4) as **license deal**; uses: product only.
  - P3 draws 2 (license fee + project payout).
- **P1 ships** Mobile Data Model [📱 🧬, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Shapefile via Email, Webhook.
- **P2 ships** District Heating Module [♨, ★3] with Senior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Excel Export, Single Sign-On.
- **P3 ships** District Heating Module [♨, ★3] with Junior Developer (cost 2) → pending.
  - P3 pays 2 card(s) for shipping: Layer Manager, Inspection Checklists.
- **P1 books hours**.
  - P1 draws 1 (booked hours).
- **P2 upgrades** GIS Apprentice → Script Wizard [Project Dev, 📊📱🔌🗺] (pays 1).
  - P2 pays 1 card(s) for upgrade: Mass Data Import.

**Review**
- Service Release: Mobile Data Model (duplicate, 1★), District Heating Module, District Heating Module (duplicate, 1★) — **data-model upgrade!**
  - P1 takes 1 🎫 (data-model migration scripts) → 1 🎫.
  - P2 migration: 5 unit(s).
  - P2 pays 5 card(s) for migration: Maintenance Planning, Construction Site Management, Digitizing Paper Plans from 1973, Augmented Reality (demo only), Map Services (WMS/WFS).
  - P2 takes 1 🎫 (data-model migration scripts) → 2 🎫.
  - P3 takes 1 🎫 (data-model migration scripts) → 1 🎫.
  - P1 draws 1 (maintenance).
  - P2 draws 4 (maintenance).
  - *(main deck reshuffled)*
  - P3 draws 5 (maintenance).
  - P3 pays 2 card(s) for hand limit: Dark Mode for Maps, Contract Management.
- **P1**: hand 5, 🎫 1, ★tokens 0 | team: *Consulting (role card)*, Junior Developer | repo: Gas Module, Fault Management, Mobile Data Model | contracts: Regional Gas Network
- **P2**: hand 7, 🎫 2, ★tokens 0 | team: *Project Development (role card)*, Senior Developer, Script Wizard | repo: Line Information Portal, Fibre Module, District Heating Module | contracts: Regional Water Supplier 🔧, Municipal Utility Oberunterdorf 🔧 🔧, Gas & Heat Cooperative 🔧 🔧
- **P3**: hand 7, 🎫 1, ★tokens 0 | team: *Support (role card)*, Junior Developer, Project Developer, Project Developer | repo: ERP Interface, District Heating Module | contracts: National Power Grid Operator, Wastewater Association Oberland

## Q4 — Year-End Rally / Q4 — Jahresendrallye

*Quarter rule:* Project payout +1 per 🔧. Each 🔧 placed this quarter also gives its placer 1 🎫 (go-live on Dec 23). Migration this quarter can only be paid in 🎫. Reveal 2 extra contracts into the market.
*Event:* **Wiki Reorganization** — Nobody finds anything. Each player discards 1 card.

  - P1 pays 1 card(s) for wiki reorganization: Photo Documentation.
  - P2 pays 1 card(s) for wiki reorganization: Interface to the Other System.
  - P3 pays 1 card(s) for wiki reorganization: CSV Import Wizard.

*Market:* Telecom Group (📡+🗺📊📊🔌📱, ★8); Municipal Utility Schilda (⚡🔥💧+🗺📊📊, ★5); Wastewater Association Mittelland (💧+🗺📊, ★4, from Q5); Radio Tower Operator (📡+🗺🔌📱📱, ★5); Fibre Cooperative (📡+🗺, ★3); County Fibre Rollout (📡+🗺📊, ★4); Regional Multi-Utility (⚡🔥+📊📊🔌📱, ★6)

- **P1 sells** Telecom Group (📡 + 🗺📊📊🔌📱, ★8) as **license deal**; uses: Consulting (role card).
  - P1 pays 3 card(s) for public tender: Reporting Dashboard, District Heating Module, New Symbol Catalog.
  - P1 draws 4 (license fee + project payout).
- **P2 sells** Regional Multi-Utility (⚡🔥 + 📊📊🔌📱, ★6) as **custom deal**; uses: Project Development (role card).
  - places 1 🔧.
  - P2 draws 6 (license fee + project payout).
  - P2 takes 1 🎫 (Q4 go-live on Dec 23) → 3 🎫.
  - free action (once per quarter):
- **P3 closes** 1 🎫 with Support (role card) → 0 🎫.
  - Support role: +1★.
- **P3 sells** Radio Tower Operator (📡 + 🗺🔌📱📱, ★5) as **license deal**; uses: product only.
  - P3 draws 3 (license fee + project payout).
- **P1 sells** County Fibre Rollout (📡 + 🗺📊, ★4) as **license deal**; uses: product only.
  - P1 draws 2 (license fee + project payout).
- **P2 sells** Municipal Utility Schilda (⚡🔥💧 + 🗺📊📊, ★5) as **custom deal**; uses: Script Wizard.
  - places 1 🔧.
  - P2 draws 5 (license fee + project payout).
  - P2 takes 1 🎫 (Script Wizard) → 4 🎫.
  - P2 takes 1 🎫 (Q4 go-live on Dec 23) → 5 🎫.
- **P3 ships** Database Upgrade [🔌 🧬, ★2] with Junior Developer (cost 1) → pending.
  - P3 pays 1 card(s) for shipping: Webhook.
- **P1 sells** Fibre Cooperative (📡 + 🗺, ★3) as **license deal**; uses: product only.
  - P1 draws 1 (license fee + project payout).
- **P2 ships** Gas Module [🔥, ★3] with Senior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Shapefile via Email, Layer Manager.
- **P3 books hours** (billable: Project Developer).
  - P3 draws 2 (booked hours).

**Review**
- Service Release: Gas Module (duplicate, 1★), Database Upgrade (duplicate, 1★) — **data-model upgrade!**
  - P1 takes 1 🎫 (data-model migration scripts) → 2 🎫.
  - P2 migration: 7 unit(s).
  - P2 takes 7 🎫 (migration) → 12 🎫.
  - P2 takes 1 🎫 (data-model migration scripts) → 13 🎫.
  - P3 takes 1 🎫 (data-model migration scripts) → 1 🎫.
  - P1 draws 5 (maintenance).
  - *(main deck reshuffled)*
  - P2 draws 7 (maintenance).
  - P3 draws 7 (maintenance).
  - P1 pays 6 card(s) for hand limit: Inspection Checklists, Push Notifications, Cost Center Accounting, 5G Rollout, Offline Sync (mostly works), Route Planning.
  - **Escalation:** P2 has 13 🎫 → only 2 actions next quarter.
  - P2 pays 14 card(s) for hand limit: Shapefile via Email, Excel Export, Contract Management, Plotting in A0, Mass Data Import, Excel Import, Interface to the Other System, 3D View, Offline Mode, Barcode Scanner, Web Map Viewer, Single Sign-On, Network Tracing, New Symbol Catalog.
  - P3 pays 9 card(s) for hand limit: Dark Mode for Maps, Photo Documentation, CSV Import Wizard, Reporting Dashboard, Layer Manager, REST API, Webhook, Schematic Plans, Regulatory Report.
- **P1**: hand 7, 🎫 2, ★tokens 0 | team: *Consulting (role card)*, Junior Developer | repo: Gas Module, Fault Management, Mobile Data Model | contracts: Regional Gas Network, Telecom Group, County Fibre Rollout, Fibre Cooperative
- **P2**: hand 7, 🎫 13, ★tokens 0 | team: *Project Development (role card)*, Senior Developer, Script Wizard | repo: Line Information Portal, Fibre Module, District Heating Module, Gas Module | contracts: Regional Water Supplier 🔧, Municipal Utility Oberunterdorf 🔧 🔧, Gas & Heat Cooperative 🔧 🔧, Regional Multi-Utility 🔧, Municipal Utility Schilda 🔧
- **P3**: hand 7, 🎫 1, ★tokens 1 | team: *Support (role card)*, Junior Developer, Project Developer, Project Developer | repo: ERP Interface, District Heating Module, Database Upgrade | contracts: National Power Grid Operator, Wastewater Association Oberland, Radio Tower Operator

## Year-end close / Jahresabschluss

- Award **Team Player** (Most employees.): {'P1': 1, 'P2': 2, 'P3': 3} → P3
- Award **Ticket Hero** (Fewest 🎫.): {'P1': -2, 'P2': -13, 'P3': -1} → P3
- Award **Pure Standard** (Most contracts without 🔧.): {'P1': 4, 'P2': 0, 'P3': 3} → P1

| Player | Role | Contracts | Repo features | ★ tokens | Awards | 🎫 | Hand (1★ per 3 cards) | **Total** |
|---|---|---|---|---|---|---|---|---|
| P1 | Consulting | 19 | 6 | 1 | 3 | -2 | 2 | **29** |
| P2 | Project Development | 27 | 9 | 0 | 0 | -13 | 2 | **25** |
| P3 | Support | 16 | 4 | 1 | 6 | -1 | 2 | **28** |

**Employee of the Year: P1 (Consulting)**
