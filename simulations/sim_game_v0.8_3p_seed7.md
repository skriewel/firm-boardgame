# Simulated 3-player game (seed 7, rules v0.8)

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
  - P2 draws 1 (Project Development role).
  - P2 takes 1 🎫 (update during the customer demo) → 1 🎫.
- **P3 hires** Junior Developer [Standard Dev, 🔌] (cost 1).
  - P3 pays 1 card(s) for hiring: Dark Mode for Maps.
- **P1 ships** Gas Module [🔥, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Database Upgrade, Control System Link.
- **P2 hires** Senior Developer [Standard Dev, 📊📱] (cost 3).
  - P2 pays 3 card(s) for hiring: Tablet Mode, Plotting in A0, Route Planning.
- **P3 hires** Project Developer [Project Dev, 🗺] (cost 2).
  - P3 pays 2 card(s) for hiring: REST API, Contract Management.
- **P1 books hours** (billable: Consulting (role card)).
  - P1 draws 2 (booked hours).
- **P2 ships** GPS Survey [📱🗺, ★2] with Senior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Regulatory Report, CSV Import Wizard.
- **P3 books hours** (billable: Project Developer).
  - P3 draws 2 (booked hours).

**Review**
- Service Release: Gas Module, GPS Survey
  - P2 migration: 1 unit(s).
  - P2 pays 1 card(s) for migration: 5G Rollout.
  - P2 draws 1 (maintenance).
- **P1**: hand 4, 🎫 0, ★tokens 0 | team: *Consulting (role card)*, Junior Developer | repo: Gas Module | contracts: –
- **P2**: hand 5, 🎫 1, ★tokens 0 | team: *Project Development (role card)*, Senior Developer | repo: GPS Survey | contracts: Regional Water Supplier 🔧
- **P3**: hand 4, 🎫 0, ★tokens 0 | team: *Support (role card)*, Junior Developer, Project Developer | repo: – | contracts: –

## Q2 — Trade Fair Season / Q2 — Messezeit

*Quarter rule:* Reveal 1 extra contract into the market this quarter.
*Event:* **Month-End Close** — Hours finally booked: each player draws 1 card per 🔧 on their contracts.

  - P2 draws 1 (month-end close).

*Market:* National Power Grid Operator (⚡+🔌🔌📱📱, ★7); Regional Gas Network (🔥+🗺🔌, ★4); Gas & Heat Cooperative (🔥♨+🗺🗺📊, ★5); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺🗺📊📱, ★7); Telecom Group (📡+🗺📊📊🔌📱, ★8); Wastewater Association Oberland (💧+🗺📊, ★4, from Q3)

- **P3 books hours** (billable: Project Developer).
  - P3 draws 2 (booked hours).
- **P1 ships** Fault Management [📱🔌, ★2] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Schematic Plans, ERP Interface.
  - Project Dev covers 1 missing sector(s) for 2 🔧.
- **P2 sells** Municipal Utility Oberunterdorf (⚡🔥💧♨ + 🗺🗺📊📱, ★7) as **custom deal**; uses: Project Development (role card).
  - places 2 🔧.
  - P2 draws 7 (license fee + project payout).
  - P2 draws 2 (Project Development role).
- **P3 ships** Gas Module [🔥, ★3] with Junior Developer (cost 2) → pending.
  - P3 pays 2 card(s) for shipping: Cost Center Accounting, Network Tracing.
- **P1 books hours** (billable: Consulting (role card)).
  - P1 draws 2 (booked hours).
- **P2 ships** Fibre Module [📡, ★3] with Senior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Web Map Viewer, Webhook.
- **P3 books hours**.
  - P3 draws 1 (booked hours).
- **P1 books hours**.
  - P1 draws 1 (booked hours).
- **P2 hires** GIS Apprentice [Project Dev, 🗺] (cost 1).
  - P2 pays 1 card(s) for hiring: Push Notifications.

**Review**
- Service Release: Fault Management, Fibre Module, Gas Module
  - P2 migration: 3 unit(s).
  - P2 pays 3 card(s) for migration: Offline Sync (mostly works), Line Information Portal, Standard Exchange Format.
  - P2 draws 3 (maintenance).
  - P2 pays 3 card(s) for hand limit: Interface to the Interface, AI-Powered (actually an IF), Gas Module.
- **P1**: hand 4, 🎫 0, ★tokens 0 | team: *Consulting (role card)*, Junior Developer | repo: Gas Module, Fault Management | contracts: –
- **P2**: hand 7, 🎫 1, ★tokens 0 | team: *Project Development (role card)*, Senior Developer, GIS Apprentice | repo: GPS Survey, Fibre Module | contracts: Regional Water Supplier 🔧, Municipal Utility Oberunterdorf 🔧 🔧
- **P3**: hand 4, 🎫 0, ★tokens 0 | team: *Support (role card)*, Junior Developer, Project Developer | repo: Gas Module | contracts: –

## Q3 — Summer Holidays / Q3 — Sommerurlaub

*Quarter rule:* Each player exhausts 1 employee (on vacation).
*Event:* **Ticket System Migration** — Each player with 3+ 🎫 removes 1. (Lost in migration.)

  - P1 exhausts Consulting (role card) (summer holidays).
  - P2 exhausts Project Development (role card) (summer holidays).
  - P3 exhausts Support (role card) (summer holidays).

*Market:* National Power Grid Operator (⚡+🔌🔌📱📱, ★7); Regional Gas Network (🔥+🗺🔌, ★4); Gas & Heat Cooperative (🔥♨+🗺🗺📊, ★5); Telecom Group (📡+🗺📊📊🔌📱, ★8); Wastewater Association Oberland (💧+🗺📊, ★4)

- **P3 sells** Wastewater Association Oberland (💧 + 🗺📊, ★4) as **license deal**; uses: product only.
  - P3 draws 2 (license fee + project payout).
- **P1 sells** Regional Gas Network (🔥 + 🗺🔌, ★4) as **license deal**; uses: product only.
  - P1 draws 2 (license fee + project payout).
  - Project Dev covers 1 missing sector(s) for 2 🔧.
- **P2 sells** Gas & Heat Cooperative (🔥♨ + 🗺🗺📊, ★5) as **custom deal**; uses: GIS Apprentice.
  - places 2 🔧.
  - P2 draws 6 (license fee + project payout).
  - P2 draws 2 (Project Development role).
- **P3 ships** Shapefile via Email [🔌, ★0] with Junior Developer (cost 0) → pending.
- **P1 ships** Field App [📱, ★2] with Junior Developer (cost 1) → pending.
  - P1 pays 1 card(s) for shipping: Excel Export.
- **P2 ships** Fibre Module [📡, ★3] with Senior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Layer Manager, Reporting Dashboard.
- **P3 books hours** (billable: Project Developer).
  - P3 draws 2 (booked hours).
- **P1 hires** Junior Developer [Standard Dev, 📊] (cost 1).
  - P1 pays 1 card(s) for hiring: Single Sign-On.
- **P2 hires** Junior Developer [Standard Dev, 🗺] (cost 1).
  - P2 pays 1 card(s) for hiring: Photo Documentation.

**Review**
- Service Release: Field App, Fibre Module, Shapefile via Email
  - P2 migration: 5 unit(s).
  - P2 pays 5 card(s) for migration: Inspection Checklists, Map Services (WMS/WFS), Construction Site Management, Customer Portal, District Heating Module.
  - P1 draws 1 (maintenance).
  - *(main deck reshuffled)*
  - P2 draws 4 (maintenance).
  - P3 draws 2 (maintenance).
  - P2 pays 2 card(s) for hand limit: Web Map Viewer, Network Tracing.
  - P3 pays 2 card(s) for hand limit: Interface to the Other System, Cost Center Accounting.
- **P1**: hand 3, 🎫 0, ★tokens 0 | team: *Consulting (role card)*, Junior Developer, Junior Developer | repo: Gas Module, Fault Management, Field App | contracts: Regional Gas Network
- **P2**: hand 7, 🎫 1, ★tokens 0 | team: *Project Development (role card)*, Senior Developer, GIS Apprentice, Junior Developer | repo: GPS Survey, Fibre Module, Fibre Module | contracts: Regional Water Supplier 🔧, Municipal Utility Oberunterdorf 🔧 🔧, Gas & Heat Cooperative 🔧 🔧
- **P3**: hand 7, 🎫 0, ★tokens 0 | team: *Support (role card)*, Junior Developer, Project Developer | repo: Gas Module, Shapefile via Email | contracts: Wastewater Association Oberland

## Q4 — Year-End Rally / Q4 — Jahresendrallye

*Quarter rule:* Project payout +1 per 🔧. Each 🔧 placed this quarter also gives its placer 1 🎫 (go-live on Dec 23). Migration this quarter can only be paid in 🎫. Reveal 2 extra contracts into the market.
*Event:* **Wiki Reorganization** — Nobody finds anything. Each player discards 1 card.

  - P1 pays 1 card(s) for wiki reorganization: Barcode Scanner.
  - P2 pays 1 card(s) for wiki reorganization: Smart Grid.
  - P3 pays 1 card(s) for wiki reorganization: Excel Import.

*Market:* National Power Grid Operator (⚡+🔌🔌📱📱, ★7); Telecom Group (📡+🗺📊📊🔌📱, ★8); Municipal Utility Schilda (⚡🔥💧+🗺📊📊, ★5); Wastewater Association Mittelland (💧+🗺📊, ★4, from Q5); Radio Tower Operator (📡+🗺🔌📱📱, ★5); Fibre Cooperative (📡+🗺, ★3); County Fibre Rollout (📡+🗺📊, ★4)

- **P3 sells** National Power Grid Operator (⚡ + 🔌🔌📱📱, ★7) as **license deal**; uses: product only.
  - P3 draws 4 (license fee + project payout).
- **P1 sells** Radio Tower Operator (📡 + 🗺🔌📱📱, ★5) as **license deal**; uses: product only.
  - P1 draws 3 (license fee + project payout).
- **P2 sells** Telecom Group (📡 + 🗺📊📊🔌📱, ★8) as **custom deal**; uses: Project Development (role card).
  - P2 pays 3 card(s) for public tender: Map Services (WMS/WFS), District Heating Module, District Heating Module.
  - places 1 🔧.
  - P2 draws 8 (license fee + project payout).
  - P2 draws 1 (Project Development role).
  - P2 takes 1 🎫 (Q4 go-live on Dec 23) → 2 🎫.
- **P3 ships** Database Upgrade [🔌 🧬, ★2] with Junior Developer (cost 1) → pending.
  - P3 pays 1 card(s) for shipping: Excel Export.
- **P1 sells** County Fibre Rollout (📡 + 🗺📊, ★4) as **license deal**; uses: product only.
  - P1 draws 2 (license fee + project payout).
- **P2 sells** Fibre Cooperative (📡 + 🗺, ★3) as **license deal**; uses: product only.
  - P2 draws 1 (license fee + project payout).
- **P3 books hours** (billable: Project Developer).
  - P3 draws 2 (booked hours).
- **P1 ships** Maintenance Planning [📊, ★2] with Junior Developer (cost 1) → pending.
  - P1 pays 1 card(s) for shipping: Webhook.
- **P2 ships** Historization [📊 🧬, ★3] with Senior Developer (cost 1) → pending.
  - P2 pays 1 card(s) for shipping: REST API.

**Review**
- Service Release: Maintenance Planning, Historization, Database Upgrade — **data-model upgrade!**
  - P1 takes 1 🎫 (data-model migration scripts) → 1 🎫.
  - P2 migration: 6 unit(s).
  - P2 takes 6 🎫 (migration) → 8 🎫.
  - P2 takes 1 🎫 (data-model migration scripts) → 9 🎫.
  - P3 takes 1 🎫 (data-model migration scripts) → 1 🎫.
  - P1 draws 3 (maintenance).
  - *(main deck reshuffled)*
  - P2 draws 7 (maintenance).
  - P3 draws 5 (maintenance).
  - P1 pays 1 card(s) for hand limit: Schematic Plans.
  - **Escalation:** P2 has 9 🎫 → only 2 actions next quarter.
  - P2 pays 11 card(s) for hand limit: Tablet Mode, Reporting Dashboard, Route Planning, Layer Manager, Photo Documentation, Contract Management, Push Notifications, Offline Sync (mostly works), Inspection Checklists, Customer Portal, Map Services (WMS/WFS).
  - P3 pays 8 card(s) for hand limit: Excel Export, 3D View, Web Map Viewer, Excel Import, ERP Interface, Work Orders, Coordinate Transformation, AI-Powered (actually an IF).
- **P1**: hand 7, 🎫 1, ★tokens 0 | team: *Consulting (role card)*, Junior Developer, Junior Developer | repo: Gas Module, Fault Management, Field App, Maintenance Planning | contracts: Regional Gas Network, Radio Tower Operator, County Fibre Rollout
- **P2**: hand 7, 🎫 9, ★tokens 0 | team: *Project Development (role card)*, Senior Developer, GIS Apprentice, Junior Developer | repo: GPS Survey, Fibre Module, Fibre Module, Historization | contracts: Regional Water Supplier 🔧, Municipal Utility Oberunterdorf 🔧 🔧, Gas & Heat Cooperative 🔧 🔧, Telecom Group 🔧, Fibre Cooperative
- **P3**: hand 7, 🎫 1, ★tokens 0 | team: *Support (role card)*, Junior Developer, Project Developer | repo: Gas Module, Shapefile via Email, Database Upgrade | contracts: Wastewater Association Oberland, National Power Grid Operator

## Year-end close / Jahresabschluss

- Award **Team Player** (Most employees.): {'P1': 2, 'P2': 3, 'P3': 2} → P2
- Award **Ticket Hero** (Fewest 🎫.): {'P1': -1, 'P2': -9, 'P3': -1} → P1, P3
- Award **Pure Standard** (Most contracts without 🔧.): {'P1': 3, 'P2': 1, 'P3': 2} → P1

| Player | Role | Contracts | Repo features | ★ tokens | Awards | 🎫 | Hand (1★ per 3 cards) | **Total** |
|---|---|---|---|---|---|---|---|---|
| P1 | Consulting | 13 | 9 | 1 | 4 | -1 | 2 | **28** |
| P2 | Project Development | 27 | 9 | 0 | 3 | -9 | 2 | **32** |
| P3 | Support | 11 | 3 | 0 | 1 | -1 | 2 | **16** |

**Employee of the Year: P2 (Project Development)**
