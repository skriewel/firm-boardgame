# Simulated 3-player game (seed 7, rules v0.7)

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

*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Regional Water Supplier (💧+🗺📱, ★4); Regional Gas Network (🔥+🗺🔌, ★4); Gas & Heat Cooperative (🔥♨+🗺📊, ★5); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺📊📱, ★7)

- **P1 sells** Regional Water Supplier (💧 + 🗺📱, ★4) as **license deal**; uses: Consulting (role card).
  - P1 draws 2 (license fee + project payout).
  - P1 takes 1 🎫 (update during the customer demo) → 1 🎫.
- **P2 hires** Senior Developer [Standard Dev, 📊🗺] (cost 3).
  - P2 pays 3 card(s) for hiring: Tablet Mode, Regulatory Report, Plotting in A0.
- **P3 hires** Junior Developer [Standard Dev, 🔌] (cost 1).
  - P3 pays 1 card(s) for hiring: Dark Mode for Maps.
- **P1 hires** Junior Developer [Standard Dev, 📱] (cost 1).
  - P1 pays 1 card(s) for hiring: 3D View.
- **P2 hires** Script Wizard [Project Dev, 📊📱🔌🗺] (cost 2).
  - P2 pays 2 card(s) for hiring: Route Planning, 5G Rollout.
- **P3 hires** Project Developer [Project Dev, 🗺] (cost 2).
  - P3 pays 2 card(s) for hiring: REST API, Contract Management.
- **P1 ships** Gas Module [🔥, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: GPS Survey, Database Upgrade.
  - Project Dev covers 2 missing sector(s) for 4 🔧.
- **P2 sells** Gas & Heat Cooperative (🔥♨ + 🗺📊, ★5) as **custom deal**; uses: Project Development (role card), Script Wizard.
  - places 4 🔧.
  - P2 draws 10 (license fee + project payout).
  - P2 draws 4 (Project Development role).
  - P2 takes 1 🎫 (Script Wizard) → 1 🎫.
- **P3 books hours** (billable: Project Developer).
  - P3 draws 2 (booked hours).

**Review**
- Service Release: Gas Module
  - P2 migration: 4 unit(s).
  - P2 pays 4 card(s) for migration: Schematic Plans, ERP Interface, Offline Sync (mostly works), Network Tracing.
  - P1 draws 1 (maintenance).
  - P2 draws 1 (maintenance).
  - P2 pays 4 card(s) for hand limit: Webhook, Web Map Viewer, Cost Center Accounting, Offline Mode.
- **P1**: hand 5, 🎫 1, ★tokens 0 | team: *Consulting (role card)*, Junior Developer | repo: Gas Module | contracts: Regional Water Supplier
- **P2**: hand 7, 🎫 1, ★tokens 0 | team: *Project Development (role card)*, Senior Developer, Script Wizard | repo: – | contracts: Gas & Heat Cooperative 🔧 🔧 🔧 🔧
- **P3**: hand 4, 🎫 0, ★tokens 0 | team: *Support (role card)*, Junior Developer, Project Developer | repo: – | contracts: –

## Q2 — Trade Fair Season / Q2 — Messezeit

*Quarter rule:* Reveal 1 extra contract into the market this quarter.
*Event:* **Month-End Close** — Hours finally booked: each player draws 1 card per 🔧 on their contracts.

  - P2 draws 4 (month-end close).

*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Regional Gas Network (🔥+🗺🔌, ★4); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺📊📱, ★7); Telecom Group (📡+🗺📊🔌📱, ★8); Wastewater Association Oberland (💧+🗺📊, ★4, from Q3); Municipal Utility Schilda (⚡🔥💧+🗺📊, ★5)

- **P3 ships** Standard Exchange Format [🔌 🧬, ★3] with Junior Developer (cost 2) → pending.
  - P3 pays 2 card(s) for shipping: Push Notifications, Work Orders.
- **P1 ships** Fault Management [📱🔌, ★2] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Fibre Module, Control System Link.
  - Project Dev covers 1 missing sector(s) for 2 🔧.
- **P2 sells** Municipal Utility Oberunterdorf (⚡🔥💧♨ + 🗺📊📱, ★7) as **custom deal**; uses: Project Development (role card), Script Wizard.
  - places 3 🔧.
  - P2 draws 9 (license fee + project payout).
  - P2 draws 3 (Project Development role).
  - P2 takes 1 🎫 (Script Wizard) → 2 🎫.
- **P3 sells** Municipal Utility Schilda (⚡🔥💧 + 🗺📊, ★5) as **custom deal**; uses: Project Developer.
  - places 1 🔧.
  - P3 draws 4 (license fee + project payout).
- **P1 books hours** (billable: Consulting (role card)).
  - P1 draws 2 (booked hours).
- **P2 ships** New Symbol Catalog [🗺 🧬, ★3] with Senior Developer (cost 1) → pending.
  - P2 pays 1 card(s) for shipping: Shapefile via Email.
- **P3 hires** Consultant [Consultant, 🗺] (cost 2).
  - P3 pays 2 card(s) for hiring: Inspection Checklists, Layer Manager.
- **P1 hires** Field Service Consultant [Consultant, 📱] (cost 2).
  - P1 pays 2 card(s) for hiring: Interface to the Other System, Photo Documentation.
- **P2 hires** Working Student [Standard Dev, 📱] (cost 0).

**Review**
- Service Release: Fault Management, New Symbol Catalog, Standard Exchange Format — **data-model upgrade!**
  - P1 takes 1 🎫 (data-model migration scripts) → 2 🎫.
  - P2 migration: 7 unit(s).
  - P2 pays 7 card(s) for migration: Excel Export, Mass Data Import, Single Sign-On, Maintenance Planning, Augmented Reality (demo only), Construction Site Management, Customer Portal.
  - P2 takes 1 🎫 (data-model migration scripts) → 3 🎫.
  - P3 migration: 2 unit(s).
  - P3 takes 2 🎫 (migration) → 2 🎫.
  - P3 takes 1 🎫 (data-model migration scripts) → 3 🎫.
  - P1 draws 1 (maintenance).
  - *(main deck reshuffled)*
  - P2 draws 3 (maintenance).
  - P3 draws 2 (maintenance).
  - P2 pays 9 card(s) for hand limit: Barcode Scanner, Line Information Portal, Map Services (WMS/WFS), Smart Grid, District Heating Module, Digitizing Paper Plans from 1973, Field App, Control System Link, Coordinate Transformation.
- **P1**: hand 2, 🎫 2, ★tokens 0 | team: *Consulting (role card)*, Junior Developer, Field Service Consultant | repo: Gas Module, Fault Management | contracts: Regional Water Supplier
- **P2**: hand 7, 🎫 3, ★tokens 0 | team: *Project Development (role card)*, Senior Developer, Script Wizard, Working Student | repo: New Symbol Catalog | contracts: Gas & Heat Cooperative 🔧 🔧 🔧 🔧, Municipal Utility Oberunterdorf 🔧 🔧 🔧
- **P3**: hand 4, 🎫 3, ★tokens 0 | team: *Support (role card)*, Junior Developer, Project Developer, Consultant | repo: Standard Exchange Format | contracts: Municipal Utility Schilda 🔧

## Q3 — Summer Holidays / Q3 — Sommerurlaub

*Quarter rule:* Each player exhausts 1 employee (on vacation).
*Event:* **Ticket System Migration** — Each player with 3+ 🎫 removes 1. (Lost in migration.)

  - P1 exhausts Consulting (role card) (summer holidays).
  - P2 exhausts Project Development (role card) (summer holidays).
  - P3 exhausts Support (role card) (summer holidays).
  - P2: 1 🎫 lost in migration → 2.
  - P3: 1 🎫 lost in migration → 2.

*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Regional Gas Network (🔥+🗺🔌, ★4); Telecom Group (📡+🗺📊🔌📱, ★8); Wastewater Association Oberland (💧+🗺📊, ★4); Wastewater Association Mittelland (💧+🗺📊, ★4, from Q4)

- **P3 sells** Wastewater Association Oberland (💧 + 🗺📊, ★4) as **license deal**; uses: product only.
  - P3 draws 2 (license fee + project payout).
- **P1 sells** Regional Gas Network (🔥 + 🗺🔌, ★4) as **license deal**; uses: product only.
  - P1 draws 2 (license fee + project payout).
  - Project Dev covers 1 missing sector(s) for 2 🔧.
- **P2 sells** Telecom Group (📡 + 🗺📊🔌📱, ★8) as **custom deal**; uses: Script Wizard.
  - P2 pays 3 card(s) for public tender: District Heating Module, New Asset Data Model, Interface to the Interface.
  - places 2 🔧.
  - P2 draws 10 (license fee + project payout).
  - P2 draws 2 (Project Development role).
  - P2 takes 1 🎫 (Script Wizard) → 3 🎫.
  - P3 pays 1 card(s) for standardizing: Tablet Mode.
- **P3 standardizes** 1 🔧 on Municipal Utility Schilda with Junior Developer: +1★.
- **P1 books hours** (billable: Field Service Consultant).
  - P1 draws 2 (booked hours).
  - P2 pays 1 card(s) for standardizing: Excel Export.
- **P2 standardizes** 1 🔧 on Gas & Heat Cooperative with Senior Developer: +1★.
- **P3 books hours** (billable: Project Developer).
  - P3 draws 2 (booked hours).
- **P1 ships** GPS Survey [📱🗺, ★2] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Shapefile via Email, Single Sign-On.
- **P2 ships** District Heating Module [♨, ★3] with Working Student (cost 2) → pending.
  - Working Student leaves (semester ends).
  - P2 pays 2 card(s) for shipping: Dark Mode for Maps, REST API.

**Review**
- Service Release: GPS Survey, District Heating Module
  - P2 migration: 8 unit(s).
  - P2 pays 8 card(s) for migration: Webhook, Photo Documentation, 5G Rollout, Interface to the Other System, Offline Sync (mostly works), Cost Center Accounting, Network Tracing, Augmented Reality (demo only).
  - P1 draws 2 (maintenance).
  - P2 draws 5 (maintenance).
  - P3 draws 4 (maintenance).
  - P2 pays 2 card(s) for hand limit: Layer Manager, Maintenance Planning.
  - P3 pays 4 card(s) for hand limit: Plotting in A0, Contract Management, Push Notifications, 3D View.
- **P1**: hand 5, 🎫 2, ★tokens 0 | team: *Consulting (role card)*, Junior Developer, Field Service Consultant | repo: Gas Module, Fault Management, GPS Survey | contracts: Regional Water Supplier, Regional Gas Network
- **P2**: hand 7, 🎫 3, ★tokens 1 | team: *Project Development (role card)*, Senior Developer, Script Wizard | repo: New Symbol Catalog, District Heating Module | contracts: Gas & Heat Cooperative 🔧 🔧 🔧, Municipal Utility Oberunterdorf 🔧 🔧 🔧, Telecom Group 🔧 🔧
- **P3**: hand 7, 🎫 2, ★tokens 1 | team: *Support (role card)*, Junior Developer, Project Developer, Consultant | repo: Standard Exchange Format | contracts: Municipal Utility Schilda, Wastewater Association Oberland

## Q4 — Year-End Rally / Q4 — Jahresendrallye

*Quarter rule:* Project payout +1 per 🔧. Each 🔧 placed this quarter also gives its placer 1 🎫 (go-live on Dec 23). Migration this quarter can only be paid in 🎫. Reveal 2 extra contracts into the market.
*Event:* **Wiki Reorganization** — Nobody finds anything. Each player discards 1 card.

  - P1 pays 1 card(s) for wiki reorganization: Route Planning.
  - P2 pays 1 card(s) for wiki reorganization: Mass Data Import.
  - P3 pays 1 card(s) for wiki reorganization: Web Map Viewer.

*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Wastewater Association Mittelland (💧+🗺📊, ★4); Radio Tower Operator (📡+🗺🔌📱, ★5); Fibre Cooperative (📡+🗺, ★3); County Fibre Rollout (📡+🗺📊, ★4); Regional Multi-Utility (⚡🔥+📊🔌📱, ★6); Fibre Startup 'GlasFix' (📡+🗺📱, ★6)

- **P3 sells** Regional Multi-Utility (⚡🔥 + 📊🔌📱, ★6) as **license deal**; uses: product only.
  - *(main deck reshuffled)*
  - P3 draws 3 (license fee + project payout).
- **P1 sells** Wastewater Association Mittelland (💧 + 🗺📊, ★4) as **license deal**; uses: product only.
  - P1 draws 2 (license fee + project payout).
- **P2 sells** National Power Grid Operator (⚡ + 🔌🔌🔌📱, ★7) as **custom deal**; uses: Project Development (role card).
  - places 1 🔧.
  - P2 draws 8 (license fee + project payout).
  - P2 draws 1 (Project Development role).
  - P2 takes 1 🎫 (Q4 go-live on Dec 23) → 4 🎫.
- **P3 ships** Database Upgrade [🔌 🧬, ★2] with Junior Developer (cost 1) → pending.
  - P3 pays 1 card(s) for shipping: Contract Management.
- **P1 ships** District Heating Module [♨, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Schematic Plans, Inspection Checklists.
  - Project Dev covers 1 missing sector(s) for 2 🔧.
- **P2 sells** Radio Tower Operator (📡 + 🗺🔌📱, ★5) as **custom deal**; uses: Script Wizard.
  - places 2 🔧.
  - P2 draws 11 (license fee + project payout).
  - P2 draws 2 (Project Development role).
  - P2 takes 1 🎫 (Script Wizard) → 5 🎫.
  - P2 takes 2 🎫 (Q4 go-live on Dec 23) → 7 🎫.
- **P3 closes** 2 🎫 with Support (role card) → 0 🎫.
  - Support role: +2★.
- **P1 books hours** (billable: Consulting (role card)).
  - P1 draws 2 (booked hours).
- **P2 ships** Fibre Module [📡, ★3] with Senior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Shapefile via Email, Webhook.

**Review**
- Service Release: District Heating Module, Fibre Module, Database Upgrade — **data-model upgrade!**
  - P1 takes 1 🎫 (data-model migration scripts) → 3 🎫.
  - P2 migration: 12 unit(s).
  - P2 takes 12 🎫 (migration) → 19 🎫.
  - P2 takes 1 🎫 (data-model migration scripts) → 20 🎫.
  - P3 takes 1 🎫 (data-model migration scripts) → 1 🎫.
  - P1 draws 3 (maintenance).
  - *(main deck reshuffled)*
  - P2 draws 8 (maintenance).
  - P3 draws 2 (maintenance).
  - P1 pays 1 card(s) for hand limit: Dark Mode for Maps.
  - **Escalation:** P2 has 20 🎫 → only 2 actions next quarter.
  - P2 pays 26 card(s) for hand limit: REST API, Tablet Mode, Layer Manager, Plotting in A0, Webhook, Route Planning, Schematic Plans, Inspection Checklists, Offline Sync (mostly works), Mass Data Import, 5G Rollout, Cost Center Accounting, 3D View, Maintenance Planning, Single Sign-On, Web Map Viewer, Network Tracing, Construction Site Management, Line Information Portal, AI-Powered (actually an IF), Field App, District Heating Module, Augmented Reality (demo only), Coordinate Transformation, Control System Link, ERP Interface.
  - P3 pays 2 card(s) for hand limit: Shapefile via Email, Contract Management.
  - County Fibre Rollout misses its funding deadline and leaves the market.
  - Fibre Startup 'GlasFix' misses its funding deadline and leaves the market.
- **P1**: hand 7, 🎫 3, ★tokens 0 | team: *Consulting (role card)*, Junior Developer, Field Service Consultant | repo: Gas Module, Fault Management, GPS Survey, District Heating Module | contracts: Regional Water Supplier, Regional Gas Network, Wastewater Association Mittelland
- **P2**: hand 7, 🎫 20, ★tokens 1 | team: *Project Development (role card)*, Senior Developer, Script Wizard | repo: New Symbol Catalog, District Heating Module, Fibre Module | contracts: Gas & Heat Cooperative 🔧 🔧 🔧, Municipal Utility Oberunterdorf 🔧 🔧 🔧, Telecom Group 🔧 🔧, National Power Grid Operator 🔧, Radio Tower Operator 🔧 🔧
- **P3**: hand 7, 🎫 1, ★tokens 3 | team: *Support (role card)*, Junior Developer, Project Developer, Consultant | repo: Standard Exchange Format, Database Upgrade | contracts: Municipal Utility Schilda, Wastewater Association Oberland, Regional Multi-Utility

## Year-end close / Jahresabschluss

- Award **Team Player** (Most employees.): {'P1': 2, 'P2': 2, 'P3': 3} → P3
- Award **Ticket Hero** (Fewest 🎫.): {'P1': -3, 'P2': -20, 'P3': -1} → P3
- Award **Pure Standard** (Most contracts without 🔧.): {'P1': 3, 'P2': 0, 'P3': 3} → P1, P3

| Player | Role | Contracts | Repo features | ★ tokens | Awards | 🎫 | Hand (1★ per 3 cards) | **Total** |
|---|---|---|---|---|---|---|---|---|
| P1 | Consulting | 12 | 8 | 1 | 1 | -3 | 2 | **21** |
| P2 | Project Development | 32 | 9 | 1 | 0 | -20 | 2 | **24** |
| P3 | Support | 15 | 5 | 3 | 7 | -1 | 2 | **31** |

**Employee of the Year: P3 (Support)**
