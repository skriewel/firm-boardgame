# Simulated 3-player game (seed 7, rules v0.4)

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
- **P2 books hours** (billable: Project Development (role card)).
  - P2 draws 2 (booked hours).
- **P3 books hours** (billable: Project Developer).
  - P3 draws 2 (booked hours).

**Review**
- Service Release: Gas Module
  - P1 draws 1 (maintenance).
- **P1**: hand 5, 🎫 1, ★tokens 0 | team: *Consulting (role card)*, Junior Developer | repo: Gas Module | contracts: Regional Water Supplier
- **P2**: hand 2, 🎫 0, ★tokens 0 | team: *Project Development (role card)*, Senior Developer, Script Wizard | repo: – | contracts: –
- **P3**: hand 4, 🎫 0, ★tokens 0 | team: *Support (role card)*, Junior Developer, Project Developer | repo: – | contracts: –

## Q2 — Trade Fair Season / Q2 — Messezeit

*Quarter rule:* Reveal 1 extra contract into the market this quarter.
*Event:* **Month-End Close** — Hours finally booked: each player draws 1 card per 🔧 on their contracts.


*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Regional Gas Network (🔥+🗺🔌, ★4); Gas & Heat Cooperative (🔥♨+🗺📊, ★5); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺📊📱, ★7); Telecom Group (📡+🗺📊🔌📱, ★8); Wastewater Association Oberland (💧+🗺📊, ★4, from Q3)

- **P3 books hours** (billable: Project Developer).
  - P3 draws 2 (booked hours).
- **P1 ships** Fault Management [📱🔌, ★2] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: ERP Interface, Control System Link.
- **P2 sells** Regional Gas Network (🔥 + 🗺🔌, ★4) as **custom deal**; uses: Project Development (role card).
  - places 1 🔧.
  - P2 draws 4 (license fee + project payout).
  - P2 draws 1 (Project Development role).
- **P3 hires** App Developer [Standard Dev, 📱] (cost 2).
  - P3 pays 2 card(s) for hiring: Network Tracing, Schematic Plans.
- **P1 books hours** (billable: Consulting (role card)).
  - P1 draws 2 (booked hours).
- **P2 ships** District Heating Module [♨, ★3] with Senior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Web Map Viewer, Offline Sync (mostly works).
- **P3 ships** Work Orders [📱📊, ★2] with App Developer (cost 1) → pending.
  - P3 pays 1 card(s) for shipping: New Asset Data Model.
- **P1 hires** After-Hours Hotfixer [Project Dev, 📱🔌] (cost 3).
  - P1 pays 3 card(s) for hiring: Map Services (WMS/WFS), Cloud Edition, Gas Module.
- **P2 books hours** (billable: Script Wizard).
  - P2 draws 2 (booked hours).

**Review**
- Service Release: Fault Management, District Heating Module, Work Orders
  - P2 migration: 1 unit(s).
  - P2 pays 1 card(s) for migration: Offline Mode.
  - P1 draws 1 (maintenance).
  - P2 draws 1 (maintenance).
- **P1**: hand 1, 🎫 1, ★tokens 0 | team: *Consulting (role card)*, Junior Developer, After-Hours Hotfixer | repo: Gas Module, Fault Management | contracts: Regional Water Supplier
- **P2**: hand 6, 🎫 0, ★tokens 0 | team: *Project Development (role card)*, Senior Developer, Script Wizard | repo: District Heating Module | contracts: Regional Gas Network 🔧
- **P3**: hand 1, 🎫 0, ★tokens 0 | team: *Support (role card)*, Junior Developer, Project Developer, App Developer | repo: Work Orders | contracts: –

## Q3 — Summer Holidays / Q3 — Sommerurlaub

*Quarter rule:* Each player exhausts 1 employee (on vacation).
*Event:* **Ticket System Migration** — Each player with 3+ 🎫 removes 1. (Lost in migration.)

  - P1 exhausts Consulting (role card) (summer holidays).
  - P2 exhausts Project Development (role card) (summer holidays).
  - P3 exhausts Support (role card) (summer holidays).

*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Gas & Heat Cooperative (🔥♨+🗺📊, ★5); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺📊📱, ★7); Telecom Group (📡+🗺📊🔌📱, ★8); Wastewater Association Oberland (💧+🗺📊, ★4)

- **P3 sells** Municipal Utility Oberunterdorf (⚡🔥💧♨ + 🗺📊📱, ★7) as **license deal**; uses: product only.
  - P3 draws 3 (license fee + project payout).
- **P1 sells** National Power Grid Operator (⚡ + 🔌🔌🔌📱, ★7) as **custom deal**; uses: After-Hours Hotfixer.
  - places 2 🔧.
  - P1 draws 10 (license fee + project payout).
- **P2 sells** Gas & Heat Cooperative (🔥♨ + 🗺📊, ★5) as **license deal**; uses: product only.
  - P2 draws 2 (license fee + project payout).
- **P3 ships** Mobile Data Model [📱 🧬, ★3] with App Developer (cost 1) → pending.
  - P3 pays 1 card(s) for shipping: Excel Export.
- **P1 sells** Wastewater Association Oberland (💧 + 🗺📊, ★4) as **license deal**; uses: product only.
  - P1 draws 2 (license fee + project payout).
- **P2 ships** Gas Module [🔥, ★3] with Senior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Webhook, Push Notifications.
- **P3 books hours** (billable: Project Developer).
  - P3 draws 2 (booked hours).
- **P1 ships** Fibre Module [📡, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Shapefile via Email, Maintenance Planning.
- **P2 books hours** (billable: Script Wizard).
  - P2 draws 2 (booked hours).

**Review**
- Service Release: Fibre Module, Gas Module, Mobile Data Model — **data-model upgrade!**
  - P1 migration: 8 unit(s).
  - P1 pays 7 card(s) for migration: Mass Data Import, Single Sign-On, Interface to the Interface, Construction Site Management, Field App, District Heating Module, AI-Powered (it's an if).
  - P1 takes 1 🎫 (migration) → 2 🎫.
  - P1 takes 1 🎫 (data-model migration scripts) → 3 🎫.
  - P2 migration: 1 unit(s).
  - P2 pays 1 card(s) for migration: Reporting Dashboard.
  - P2 takes 1 🎫 (data-model migration scripts) → 1 🎫.
  - P3 takes 1 🎫 (data-model migration scripts) → 1 🎫.
  - P1 draws 4 (maintenance).
  - *(main deck reshuffled)*
  - P2 draws 2 (maintenance).
  - P3 draws 3 (maintenance).
  - P2 pays 1 card(s) for hand limit: Photo Documentation.
- **P1**: hand 7, 🎫 3, ★tokens 0 | team: *Consulting (role card)*, Junior Developer, After-Hours Hotfixer | repo: Gas Module, Fault Management, Fibre Module | contracts: Regional Water Supplier, National Power Grid Operator 🔧 🔧, Wastewater Association Oberland
- **P2**: hand 7, 🎫 1, ★tokens 0 | team: *Project Development (role card)*, Senior Developer, Script Wizard | repo: District Heating Module, Gas Module | contracts: Regional Gas Network 🔧, Gas & Heat Cooperative
- **P3**: hand 7, 🎫 1, ★tokens 0 | team: *Support (role card)*, Junior Developer, Project Developer, App Developer | repo: Work Orders, Mobile Data Model | contracts: Municipal Utility Oberunterdorf

## Q4 — Year-End Rally / Q4 — Jahresendrallye

*Quarter rule:* Project payout +1 per 🔧. Each 🔧 placed this quarter also gives its placer 1 🎫 (go-live on Dec 23). Migration this quarter can only be paid in 🎫. Reveal 2 extra contracts into the market; refill the market immediately after every sale.
*Event:* **Wiki Reorganization** — Nobody finds anything. Each player discards 1 card.

  - P1 pays 1 card(s) for wiki reorganization: Interface to the Other System.
  - P2 pays 1 card(s) for wiki reorganization: Cost Center Accounting.
  - P3 pays 1 card(s) for wiki reorganization: Web Map Viewer.

*Market:* Telecom Group (📡+🗺📊🔌📱, ★8); Municipal Utility Schilda (⚡🔥💧+🗺📊, ★5); Wastewater Association Mittelland (💧+🗺📊, ★4, from Q5); Radio Tower Operator (📡+🗺🔌📱, ★5); Fibre Cooperative (📡+🗺, ★3); County Fibre Rollout (📡+🗺📊, ★4); Regional Multi-Utility (⚡🔥+📊🔌📱, ★6)

- **P3 sells** Telecom Group (📡 + 🗺📊🔌📱, ★8) as **license deal**; uses: product only.
  - P3 pays 3 card(s) for public tender: Layer Manager, Inspection Checklists, Interface to the Interface.
  - P3 draws 4 (license fee + project payout).
- **P1 sells** Regional Multi-Utility (⚡🔥 + 📊🔌📱, ★6) as **license deal**; uses: product only.
  - P1 draws 3 (license fee + project payout).
- **P2 sells** Municipal Utility Schilda (⚡🔥💧 + 🗺📊, ★5) as **custom deal**; uses: Project Development (role card).
  - places 1 🔧.
  - P2 draws 5 (license fee + project payout).
  - P2 draws 1 (Project Development role).
  - P2 takes 1 🎫 (Q4 go-live on Dec 23) → 2 🎫.
- **P3 sells** Radio Tower Operator (📡 + 🗺🔌📱, ★5) as **license deal**; uses: product only.
  - P3 draws 3 (license fee + project payout).
- **P1 sells** Fibre Startup 'GlasFix' (📡 + 🗺📱, ★6) as **license deal**; uses: product only.
- **P2 sells** Telecom Giant (📡 + 🗺🔌🔌📱, ★8) as **custom deal**; uses: Script Wizard.
  - P2 pays 3 card(s) for public tender: Reporting Dashboard, 5G Rollout, Offline Sync (mostly works).
  - places 1 🔧.
  - P2 draws 8 (license fee + project payout).
  - P2 draws 1 (Project Development role).
  - P2 takes 1 🎫 (Script Wizard) → 3 🎫.
  - P2 takes 1 🎫 (Q4 go-live on Dec 23) → 4 🎫.
- **P3 ships** Database Upgrade [🔌 🧬, ★2] with Junior Developer (cost 1) → pending.
  - P3 pays 1 card(s) for shipping: Dark Mode for Maps.
- **P1 sells** Municipal Utility Kleinkleckersdorf (⚡💧 + 🗺📊, ★4) as **license deal**; uses: product only.
  - P1 draws 2 (license fee + project payout).
- **P2 sells** County Fibre Rollout (📡 + 🗺📊, ★4) as **license deal**; uses: product only.
  - P2 draws 2 (license fee + project payout).

**Review**
- Service Release: Database Upgrade — **data-model upgrade!**
  - P1 migration: 8 unit(s).
  - P1 takes 8 🎫 (migration) → 11 🎫.
  - P1 takes 1 🎫 (data-model migration scripts) → 12 🎫.
  - P2 migration: 3 unit(s).
  - P2 takes 3 🎫 (migration) → 7 🎫.
  - P2 takes 1 🎫 (data-model migration scripts) → 8 🎫.
  - P3 takes 1 🎫 (data-model migration scripts) → 2 🎫.
  - *(main deck reshuffled)*
  - P1 draws 7 (maintenance).
  - P2 draws 5 (maintenance).
  - P3 draws 0 (maintenance).
  - **Escalation:** P1 has 12 🎫 → only 2 actions next quarter.
  - P1 pays 11 card(s) for hand limit: Layer Manager, Contract Management, 5G Rollout, Web Map Viewer, 3D View, Interface to the Other System, Excel Import, Inspection Checklists, Mass Data Import, Network Tracing, Barcode Scanner.
  - **Escalation:** P2 has 8 🎫 → only 2 actions next quarter.
  - P2 pays 18 card(s) for hand limit: Excel Export, Dark Mode for Maps, Shapefile via Email, Route Planning, Tablet Mode, Plotting in A0, Webhook, Reporting Dashboard, Photo Documentation, Offline Sync (mostly works), Cost Center Accounting, Push Notifications, Line Information Portal, Customer Portal, District Heating Module, Augmented Reality (demo only), Field App, Control System Link.
  - P3 pays 1 card(s) for hand limit: REST API.
- **P1**: hand 7, 🎫 12, ★tokens 0 | team: *Consulting (role card)*, Junior Developer, After-Hours Hotfixer | repo: Gas Module, Fault Management, Fibre Module | contracts: Regional Water Supplier, National Power Grid Operator 🔧 🔧, Wastewater Association Oberland, Regional Multi-Utility, Fibre Startup 'GlasFix', Municipal Utility Kleinkleckersdorf
- **P2**: hand 7, 🎫 8, ★tokens 0 | team: *Project Development (role card)*, Senior Developer, Script Wizard | repo: District Heating Module, Gas Module | contracts: Regional Gas Network 🔧, Gas & Heat Cooperative, Municipal Utility Schilda 🔧, Telecom Giant 🔧, County Fibre Rollout
- **P3**: hand 7, 🎫 2, ★tokens 0 | team: *Support (role card)*, Junior Developer, Project Developer, App Developer | repo: Work Orders, Mobile Data Model, Database Upgrade | contracts: Municipal Utility Oberunterdorf, Telecom Group, Radio Tower Operator

## Year-end close / Jahresabschluss

- Award **Team Player** (Most employees.): {'P1': 2, 'P2': 2, 'P3': 3} → P3
- Award **Ticket Hero** (Fewest 🎫.): {'P1': -12, 'P2': -8, 'P3': -2} → P3
- Award **Pure Standard** (Most contracts without 🔧.): {'P1': 5, 'P2': 2, 'P3': 3} → P1

| Player | Role | Contracts | Repo features | ★ tokens | Awards | 🎫 | Hand (1★ per 3 cards) | **Total** |
|---|---|---|---|---|---|---|---|---|
| P1 | Consulting | 31 | 8 | 0 | 3 | -12 | 2 | **32** |
| P2 | Project Development | 26 | 4 | 0 | 0 | -8 | 2 | **24** |
| P3 | Support | 20 | 7 | 0 | 6 | -2 | 2 | **33** |

**Employee of the Year: P3 (Support)**
