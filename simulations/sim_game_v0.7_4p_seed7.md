# Simulated 4-player game (seed 7, rules v0.7)

## Setup

- **P1** is offered *Consulting* / *Sales* and keeps **Sales**.
- **P2** is offered *Project Management* / *Project Management* and keeps **Project Management**.
- **P3** is offered *Project Development* / *Support* and keeps **Support**.
- **P4** is offered *Standard Development* / *Standard Development* and keeps **Standard Development**.
- Awards this year: Team Player, Ticket Hero, Pure Standard
- P1 starting hand: Sales Rep [Sales, –, cost 2] / Control System Link [🔌, ship 2, ★2]; Project Developer [Project Dev, 🔌, cost 2] / Fault Management [📱🔌, ship 2, ★2]; Support Agent [Support, –, cost 0] / Gas Module [🔥, ship 2, ★3]; Gantt Artist [Project Manager, –, cost 3] / 3D View [🗺, ship 2, ★2]; Junior Developer [Standard Dev, 📱, cost 1] / House Connection Process [📊🗺, ship 2, ★2]
- P2 starting hand: Senior Developer [Standard Dev, 📊🗺, cost 3] / Fibre Module [📡, ship 2, ★3]; Support Agent [Support, –, cost 0] / Regulatory Report [📊, ship 1, ★2]; Senior Consultant [Consultant, 📱🗺, cost 3] / Plotting in A0 [🗺, ship 0, ★1]; Senior Developer [Standard Dev, 🔌🗺, cost 3] / Tablet Mode [📱, ship 0, ★0]; Script Wizard [Project Dev, 📊📱🔌🗺, cost 2] / CSV Import Wizard [🔌, ship 1, ★1]
- P3 starting hand: Industry Expert [Consultant, 📊📱🗺, cost 4] / Contract Management [📊, ship 1, ★1]; Project Manager [Project Manager, –, cost 2] / Work Orders [📱📊, ship 2, ★2]; Senior Consultant [Consultant, 📊🗺, cost 3] / Dark Mode for Maps [🗺, ship 0, ★0]; App Developer [Standard Dev, 📱, cost 2] / Topology Check [🗺 🧬, ship 2, ★3]; Junior Developer [Standard Dev, 🔌, cost 1] / Workflow Engine [📊, ship 2, ★2]
- P4 starting hand: Senior Developer [Standard Dev, 📱🔌, cost 3] / Database Upgrade [🔌 🧬, ship 1, ★2]; After-Hours Hotfixer [Project Dev, 📱🔌, cost 3] / Billing Interface [🔌📊, ship 2, ★2]; GIS Apprentice [Project Dev, 🗺, cost 1] / Route Planning [📱, ship 1, ★1]; Project Manager [Project Manager, –, cost 2] / 5G Rollout [📡, ship 2, ★2]; Project Developer [Project Dev, 🗺, cost 2] / Damage Report [📱, ship 1, ★1]

## Q1 — Budget Approval / Q1 — Budgetfreigabe

*Quarter rule:* Each player draws 2 cards.
*Event:* **Update During the Customer Demo** — The first player who sells this quarter takes 1 🎫.

  - P1 draws 2 (budget approval).
  - P2 draws 2 (budget approval).
  - P3 draws 2 (budget approval).
  - P4 draws 2 (budget approval).

*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Regional Water Supplier (💧+🗺📱, ★4); Regional Gas Network (🔥+🗺🔌, ★4); Gas & Heat Cooperative (🔥♨+🗺📊, ★5); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺📊📱, ★7); Telecom Group (📡+🗺📊🔌📱, ★8)

- **P1 hires** Junior Developer [Standard Dev, 📱] (cost 1).
  - P1 pays 1 card(s) for hiring: REST API.
- **P2 hires** Script Wizard [Project Dev, 📊📱🔌🗺] (cost 2).
  - P2 pays 2 card(s) for hiring: Tablet Mode, Plotting in A0.
- **P3 hires** Junior Developer [Standard Dev, 🔌] (cost 1).
  - P3 pays 1 card(s) for hiring: Dark Mode for Maps.
- **P4 ships** Database Upgrade [🔌 🧬, ★2] with Standard Development (role card) (cost 0) → pending.
  - Standard Development role: +0.5★.
- **P1 ships** Gas Module [🔥, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Control System Link, 3D View.
- **P2 sells** Regional Water Supplier (💧 + 🗺📱, ★4) as **custom deal**; uses: Script Wizard.
  - places 1 🔧.
  - P2 draws 4 (license fee + project payout).
  - P2 takes 1 🎫 (Script Wizard) → 1 🎫.
  - P2 takes 1 🎫 (update during the customer demo) → 2 🎫.
- **P3 hires** Field Service Consultant [Consultant, 📱] (cost 2).
  - P3 pays 2 card(s) for hiring: Contract Management, Work Orders.
- **P4 hires** GIS Apprentice [Project Dev, 🗺] (cost 1).
  - P4 pays 1 card(s) for hiring: ERP Interface.
- **P1 books hours**.
  - P1 draws 1 (booked hours).
- P2: Project Management (role card) readies Script Wizard (free).
- **P2 hires** Senior Developer [Standard Dev, 📊🗺] (cost 3).
  - P2 pays 3 card(s) for hiring: Network Tracing, Offline Sync (mostly works), Coordinate Transformation.
- **P3 books hours** (billable: Field Service Consultant).
  - P3 draws 2 (booked hours).
- **P4 hires** App Developer [Standard Dev, 📱] (cost 2).
  - P4 pays 2 card(s) for hiring: Damage Report, 5G Rollout.

**Review**
- Service Release: Gas Module, Database Upgrade — **data-model upgrade!**
  - P2 takes 1 🎫 (data-model migration scripts) → 3 🎫.
  - P2 draws 1 (maintenance).
- **P1**: hand 3, 🎫 0, ★tokens 0 | team: *Sales (role card)*, Junior Developer | repo: Gas Module | contracts: –
- **P2**: hand 5, 🎫 3, ★tokens 0 | team: *Project Management (role card)*, Script Wizard, Senior Developer | repo: – | contracts: Regional Water Supplier 🔧
- **P3**: hand 4, 🎫 0, ★tokens 0 | team: *Support (role card)*, Junior Developer, Field Service Consultant | repo: – | contracts: –
- **P4**: hand 1, 🎫 0, ★tokens 0.5 | team: *Standard Development (role card)*, GIS Apprentice, App Developer | repo: Database Upgrade | contracts: –

## Q2 — Trade Fair Season / Q2 — Messezeit

*Quarter rule:* Reveal 1 extra contract into the market this quarter.
*Event:* **Month-End Close** — Hours finally booked: each player draws 1 card per 🔧 on their contracts.

  - P2 draws 1 (month-end close).

*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Regional Gas Network (🔥+🗺🔌, ★4); Gas & Heat Cooperative (🔥♨+🗺📊, ★5); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺📊📱, ★7); Telecom Group (📡+🗺📊🔌📱, ★8); Wastewater Association Oberland (💧+🗺📊, ★4, from Q3); Municipal Utility Schilda (⚡🔥💧+🗺📊, ★5)

- **P3 sells** Regional Gas Network (🔥 + 🗺🔌, ★4) as **license deal**; uses: product only.
  - P3 draws 2 (license fee + project payout).
- **P4 sells** Municipal Utility Schilda (⚡🔥💧 + 🗺📊, ★5) as **custom deal**; uses: GIS Apprentice.
  - places 1 🔧.
  - P4 draws 4 (license fee + project payout).
- **P1 ships** Fault Management [📱🔌, ★2] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Cost Center Accounting, Gas Module.
- **P2 ships** District Heating Module [♨, ★3] with Senior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Offline Mode, Regulatory Report.
- **P3 ships** Standard Exchange Format [🔌 🧬, ★3] with Junior Developer (cost 2) → pending.
  - P3 pays 2 card(s) for shipping: Web Map Viewer, Push Notifications.
- **P4 ships** Fibre Module [📡, ★3] with App Developer (cost 1) → pending.
  - P4 pays 1 card(s) for shipping: Webhook.
  - Standard Development role: +0.5★.
- **P1 sells** Gas & Heat Cooperative (🔥♨ + 🗺📊, ★5) as **presale (sideways)**; uses: product only.
- P2: Project Management (role card) readies Senior Developer (free).
  - P2 pays 1 card(s) for standardizing: GPS Survey.
- **P2 standardizes** 1 🔧 on Regional Water Supplier with Senior Developer: +1★.
- **P3 books hours** (billable: Field Service Consultant).
  - P3 draws 2 (booked hours).
- **P4 ships** District Heating Module [♨, ★3] with Standard Development (role card) (cost 1) → pending.
  - P4 pays 1 card(s) for shipping: Billing Interface.
  - Standard Development role: +0.5★.
- **P1 books hours**.
  - P1 draws 1 (booked hours).
- P2: Project Management role readies Senior Developer (free, once per quarter).
- **P2 books hours** (billable: Script Wizard).
  - P2 draws 2 (booked hours).

**Review**
- Service Release: Fault Management, District Heating Module, Standard Exchange Format, Fibre Module, District Heating Module — **data-model upgrade!**
  - P1 takes 1 🎫 (data-model migration scripts) → 1 🎫.
  - P2 takes 1 🎫 (data-model migration scripts) → 4 🎫.
  - P3 takes 1 🎫 (data-model migration scripts) → 1 🎫.
  - P4 migration: 2 unit(s).
  - P4 takes 2 🎫 (migration) → 2 🎫.
  - P4 takes 1 🎫 (data-model migration scripts) → 3 🎫.
  - P1's presold Gas & Heat Cooperative goes live.
  - P1 draws 2 (presale activated).
  - P1 draws 1 (maintenance).
  - P2 draws 1 (maintenance).
  - P3 draws 2 (maintenance).
  - P4 draws 1 (maintenance).
  - **Escalation:** P2 has 4 🎫 → only 2 actions next quarter.
- **P1**: hand 4, 🎫 1, ★tokens 0 | team: *Sales (role card)*, Junior Developer | repo: Gas Module, Fault Management | contracts: Gas & Heat Cooperative
- **P2**: hand 5, 🎫 4, ★tokens 1 | team: *Project Management (role card)*, Script Wizard, Senior Developer | repo: District Heating Module | contracts: Regional Water Supplier
- **P3**: hand 7, 🎫 1, ★tokens 0 | team: *Support (role card)*, Junior Developer, Field Service Consultant | repo: Standard Exchange Format | contracts: Regional Gas Network
- **P4**: hand 2, 🎫 3, ★tokens 1.5 | team: *Standard Development (role card)*, GIS Apprentice, App Developer | repo: Database Upgrade, Fibre Module, District Heating Module | contracts: Municipal Utility Schilda 🔧

## Q3 — Summer Holidays / Q3 — Sommerurlaub

*Quarter rule:* Each player exhausts 1 employee (on vacation).
*Event:* **Ticket System Migration** — Each player with 3+ 🎫 removes 1. (Lost in migration.)

  - P1 exhausts Sales (role card) (summer holidays).
  - P2 exhausts Project Management (role card) (summer holidays).
  - P3 exhausts Support (role card) (summer holidays).
  - P4 exhausts GIS Apprentice (summer holidays).
  - P2: 1 🎫 lost in migration → 3.
  - P4: 1 🎫 lost in migration → 2.

*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺📊📱, ★7); Telecom Group (📡+🗺📊🔌📱, ★8); Wastewater Association Oberland (💧+🗺📊, ★4); Wastewater Association Mittelland (💧+🗺📊, ★4, from Q4); Radio Tower Operator (📡+🗺🔌📱, ★5)

- **P3 sells** National Power Grid Operator (⚡ + 🔌🔌🔌📱, ★7) as **license deal**; uses: product only.
  - P3 draws 4 (license fee + project payout).
- **P4 sells** Municipal Utility Oberunterdorf (⚡🔥💧♨ + 🗺📊📱, ★7) as **license deal**; uses: product only.
  - P4 draws 3 (license fee + project payout).
- **P1 sells** Telecom Group (📡 + 🗺📊🔌📱, ★8) as **license deal**; uses: product only.
  - P1 pays 4 card(s) for public tender: Digitizing Paper Plans from 1973, Interface to the Interface, AI-Powered (actually an IF), New Symbol Catalog.
  - P1 draws 4 (license fee + project payout).
- **P2 sells** Radio Tower Operator (📡 + 🗺🔌📱, ★5) as **license deal**; uses: product only.
  - *(main deck reshuffled)*
  - P2 draws 3 (license fee + project payout).
- **P3 sells** Wastewater Association Oberland (💧 + 🗺📊, ★4) as **license deal**; uses: product only.
  - P3 draws 2 (license fee + project payout).
- **P4 ships** Mobile Data Model [📱 🧬, ★3] with App Developer (cost 0) → pending.
  - Standard Development role: +0.5★.
- **P1 hires** Working Student [Standard Dev, 🗺] (cost 0).
- **P2 ships** District Heating Module [♨, ★3] with Senior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Shapefile via Email, Tablet Mode.
- **P3 ships** Gas Module [🔥, ★3] with Junior Developer (cost 2) → pending.
  - P3 pays 2 card(s) for shipping: Excel Export, Mass Data Import.
- **P4 ships** Customer Portal [🔌📊, ★2] with Standard Development (role card) (cost 1) → pending.
  - P4 pays 1 card(s) for shipping: Reporting Dashboard.
  - Standard Development role: +0.5★.
- **P1 books hours**.
  - P1 draws 1 (booked hours).

**Review**
- Service Release: District Heating Module, Gas Module, Mobile Data Model, Customer Portal — **data-model upgrade!**
  - P1 takes 1 🎫 (data-model migration scripts) → 2 🎫.
  - P2 takes 1 🎫 (data-model migration scripts) → 4 🎫.
  - P3 takes 1 🎫 (data-model migration scripts) → 2 🎫.
  - P4 migration: 2 unit(s).
  - P4 takes 2 🎫 (migration) → 4 🎫.
  - P4 takes 1 🎫 (data-model migration scripts) → 5 🎫.
  - P1 draws 3 (maintenance).
  - P2 draws 2 (maintenance).
  - P3 draws 7 (maintenance).
  - P4 draws 3 (maintenance).
  - **Escalation:** P2 has 4 🎫 → only 2 actions next quarter.
  - P3 pays 10 card(s) for hand limit: Dark Mode for Maps, 3D View, Single Sign-On, Network Tracing, Inspection Checklists, Regulatory Report, Interface to the Interface, GPS Survey, Maintenance Planning, Augmented Reality (demo only).
  - **Escalation:** P4 has 5 🎫 → only 2 actions next quarter.
- **P1**: hand 7, 🎫 2, ★tokens 0 | team: *Sales (role card)*, Junior Developer, Working Student | repo: Gas Module, Fault Management | contracts: Gas & Heat Cooperative, Telecom Group
- **P2**: hand 7, 🎫 4, ★tokens 1 | team: *Project Management (role card)*, Script Wizard, Senior Developer | repo: District Heating Module, District Heating Module | contracts: Regional Water Supplier, Radio Tower Operator
- **P3**: hand 7, 🎫 2, ★tokens 0 | team: *Support (role card)*, Junior Developer, Field Service Consultant | repo: Standard Exchange Format, Gas Module | contracts: Regional Gas Network, National Power Grid Operator, Wastewater Association Oberland
- **P4**: hand 5, 🎫 5, ★tokens 2.5 | team: *Standard Development (role card)*, GIS Apprentice, App Developer | repo: Database Upgrade, Fibre Module, District Heating Module, Mobile Data Model, Customer Portal | contracts: Municipal Utility Schilda 🔧, Municipal Utility Oberunterdorf

## Q4 — Year-End Rally / Q4 — Jahresendrallye

*Quarter rule:* Project payout +1 per 🔧. Each 🔧 placed this quarter also gives its placer 1 🎫 (go-live on Dec 23). Migration this quarter can only be paid in 🎫. Reveal 2 extra contracts into the market.
*Event:* **Wiki Reorganization** — Nobody finds anything. Each player discards 1 card.

  - P1 pays 1 card(s) for wiki reorganization: REST API.
  - P2 pays 1 card(s) for wiki reorganization: Webhook.
  - P3 pays 1 card(s) for wiki reorganization: Control System Link.
  - P4 pays 1 card(s) for wiki reorganization: Web Map Viewer.

*Market:* Wastewater Association Mittelland (💧+🗺📊, ★4); Fibre Cooperative (📡+🗺, ★3); County Fibre Rollout (📡+🗺📊, ★4); Regional Multi-Utility (⚡🔥+📊🔌📱, ★6); Fibre Startup 'GlasFix' (📡+🗺📱, ★6); Water & Wastewater Board (💧+🗺📊📱, ★5, from Q5); Telecom Giant (📡+🗺🔌🔌📱, ★8); Municipal Utility Kleinkleckersdorf (⚡💧+🗺📊, ★4)

- **P2 sells** Telecom Giant (📡 + 🗺🔌🔌📱, ★8) as **license deal**; uses: product only.
  - P2 pays 4 card(s) for public tender: Push Notifications, Plotting in A0, Field App, ERP Interface.
  - P2 draws 4 (license fee + project payout).
- **P3 sells** Regional Multi-Utility (⚡🔥 + 📊🔌📱, ★6) as **license deal**; uses: product only.
  - *(main deck reshuffled)*
  - P3 draws 3 (license fee + project payout).
- **P4 sells** Fibre Startup 'GlasFix' (📡 + 🗺📱, ★6) as **license deal**; uses: product only.
- **P1 sells** Municipal Utility Kleinkleckersdorf (⚡💧 + 🗺📊, ★4) as **license deal**; uses: product only.
  - P1 draws 2 (license fee + project payout).
- **P2 sells** Wastewater Association Mittelland (💧 + 🗺📊, ★4) as **license deal**; uses: product only.
  - P2 draws 2 (license fee + project payout).
- **P3 sells** County Fibre Rollout (📡 + 🗺📊, ★4) as **license deal**; uses: product only.
  - P3 draws 2 (license fee + project payout).
- **P4 sells** Fibre Cooperative (📡 + 🗺, ★3) as **license deal**; uses: product only.
  - P4 draws 1 (license fee + project payout).
- **P1 ships** New Symbol Catalog [🗺 🧬, ★3] with Working Student (cost 1) → pending.
  - Working Student leaves (semester ends).
  - P1 pays 1 card(s) for shipping: Inspection Checklists.
- **P3 closes** 2 🎫 with Support (role card) → 0 🎫.
  - Support role: +2★.
- **P1 ships** 5G Rollout [📡, ★2] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Barcode Scanner, Reporting Dashboard.

**Review**
- Service Release: New Symbol Catalog, 5G Rollout — **data-model upgrade!**
  - P1 takes 1 🎫 (data-model migration scripts) → 3 🎫.
  - P2 takes 1 🎫 (data-model migration scripts) → 5 🎫.
  - P3 takes 1 🎫 (data-model migration scripts) → 1 🎫.
  - P4 migration: 2 unit(s).
  - P4 takes 2 🎫 (migration) → 7 🎫.
  - P4 takes 1 🎫 (data-model migration scripts) → 8 🎫.
  - P1 draws 4 (maintenance).
  - P2 draws 5 (maintenance).
  - *(main deck reshuffled)*
  - P3 draws 10 (maintenance).
  - P4 draws 0 (maintenance).
  - **Escalation:** P2 has 5 🎫 → only 2 actions next quarter.
  - P2 pays 6 card(s) for hand limit: REST API, Tablet Mode, Web Map Viewer, Damage Report, Contract Management, Webhook.
  - P3 pays 14 card(s) for hand limit: Barcode Scanner, Excel Export, Cost Center Accounting, Single Sign-On, Inspection Checklists, Plotting in A0, Excel Import, Regulatory Report, ERP Interface, Reporting Dashboard, Network Tracing, GPS Survey, Control System Link, Field App.
  - **Escalation:** P4 has 8 🎫 → only 2 actions next quarter.
- **P1**: hand 7, 🎫 3, ★tokens 0 | team: *Sales (role card)*, Junior Developer | repo: Gas Module, Fault Management, New Symbol Catalog, 5G Rollout | contracts: Gas & Heat Cooperative, Telecom Group, Municipal Utility Kleinkleckersdorf
- **P2**: hand 7, 🎫 5, ★tokens 1 | team: *Project Management (role card)*, Script Wizard, Senior Developer | repo: District Heating Module, District Heating Module | contracts: Regional Water Supplier, Radio Tower Operator, Telecom Giant, Wastewater Association Mittelland
- **P3**: hand 7, 🎫 1, ★tokens 2 | team: *Support (role card)*, Junior Developer, Field Service Consultant | repo: Standard Exchange Format, Gas Module | contracts: Regional Gas Network, National Power Grid Operator, Wastewater Association Oberland, Regional Multi-Utility, County Fibre Rollout
- **P4**: hand 5, 🎫 8, ★tokens 2.5 | team: *Standard Development (role card)*, GIS Apprentice, App Developer | repo: Database Upgrade, Fibre Module, District Heating Module, Mobile Data Model, Customer Portal | contracts: Municipal Utility Schilda 🔧, Municipal Utility Oberunterdorf, Fibre Startup 'GlasFix', Fibre Cooperative

## Year-end close / Jahresabschluss

- Award **Team Player** (Most employees.): {'P1': 1, 'P2': 2, 'P3': 2, 'P4': 2} → P2, P3, P4
- Award **Ticket Hero** (Fewest 🎫.): {'P1': -3, 'P2': -5, 'P3': -1, 'P4': -8} → P3
- Award **Pure Standard** (Most contracts without 🔧.): {'P1': 3, 'P2': 4, 'P3': 5, 'P4': 3} → P3

| Player | Role | Contracts | Repo features | ★ tokens | Awards | 🎫 | Hand (1★ per 3 cards) | **Total** |
|---|---|---|---|---|---|---|---|---|
| P1 | Sales | 17 | 9 | 0 | 0 | -3 | 2 | **25** |
| P2 | Project Management | 21 | 4 | 1 | 1 | -5 | 2 | **24** |
| P3 | Support | 25 | 4 | 2 | 7 | -1 | 2 | **39** |
| P4 | Standard Development | 21 | 11 | 2.5 | 1 | -8 | 1 | **28.5** |

**Employee of the Year: P3 (Support)**
