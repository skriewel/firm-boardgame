# Simulated 2-player game (seed 7, rules v0.8)

## Setup

- **P1** is offered *Consulting* / *Project Management* and keeps **Consulting**.
- **P2** is offered *Project Development* / *Standard Development* and keeps **Project Development**.
- Awards this year: Team Player, Ticket Hero, Pure Standard
- P1 starting hand: Sales Rep [Sales, –, cost 2] / Control System Link [🔌, ship 2, ★2]; Project Developer [Project Dev, 🔌, cost 2] / Fault Management [📱🔌, ship 2, ★2]; Support Agent [Support, –, cost 0] / Gas Module [🔥, ship 2, ★3]; Gantt Artist [Project Manager, –, cost 3] / 3D View [🗺, ship 2, ★2]; Junior Developer [Standard Dev, 📱, cost 1] / House Connection Process [📊🗺, ship 2, ★2]
- P2 starting hand: Senior Developer [Standard Dev, 📊🗺, cost 3] / Fibre Module [📡, ship 2, ★3]; Support Agent [Support, –, cost 0] / Regulatory Report [📊, ship 1, ★2]; Senior Consultant [Consultant, 📱🗺, cost 3] / Plotting in A0 [🗺, ship 0, ★1]; Senior Developer [Standard Dev, 🔌🗺, cost 3] / Tablet Mode [📱, ship 0, ★0]; Script Wizard [Project Dev, 📊📱🔌🗺, cost 2] / CSV Import Wizard [🔌, ship 1, ★1]

## Q1 — Budget Approval / Q1 — Budgetfreigabe

*Quarter rule:* Each player draws 2 cards.
*Event:* **Update During the Customer Demo** — The first player who sells this quarter takes 1 🎫.

  - P1 draws 2 (budget approval).
  - P2 draws 2 (budget approval).

*Market:* National Power Grid Operator (⚡+🔌🔌📱📱, ★7); Regional Water Supplier (💧+🗺📱, ★4); Regional Gas Network (🔥+🗺🔌, ★4); Gas & Heat Cooperative (🔥♨+🗺🗺📊, ★5)

- **P1 hires** Junior Developer [Standard Dev, 📱] (cost 1).
  - P1 pays 1 card(s) for hiring: 3D View.
- **P2 sells** Regional Water Supplier (💧 + 🗺📱, ★4) as **custom deal**; uses: Project Development (role card).
  - places 1 🔧.
  - P2 draws 4 (license fee + project payout).
  - P2 draws 1 (Project Development role).
  - P2 takes 1 🎫 (update during the customer demo) → 1 🎫.
- **P1 ships** Gas Module [🔥, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Contract Management, Work Orders.
- **P2 hires** Junior Developer [Standard Dev, 🔌] (cost 1).
  - P2 pays 1 card(s) for hiring: Dark Mode for Maps.
- **P1 books hours** (billable: Consulting (role card)).
  - P1 draws 2 (booked hours).
  - P2 pays 1 card(s) for standardizing: Tablet Mode.
- **P2 standardizes** 1 🔧 on Regional Water Supplier with Junior Developer: +1★.
- **P1 hires** Project Developer [Project Dev, 🔌] (cost 2).
  - P1 pays 2 card(s) for hiring: REST API, Damage Report.
- **P2 hires** Script Wizard [Project Dev, 📊📱🔌🗺] (cost 2).
  - P2 pays 2 card(s) for hiring: Plotting in A0, Route Planning.

**Review**
- Service Release: Gas Module
  - P2 draws 1 (maintenance).
- **P1**: hand 1, 🎫 0, ★tokens 0 | team: *Consulting (role card)*, Junior Developer, Project Developer | repo: Gas Module | contracts: –
- **P2**: hand 7, 🎫 1, ★tokens 1 | team: *Project Development (role card)*, Junior Developer, Script Wizard | repo: – | contracts: Regional Water Supplier

## Q2 — Trade Fair Season / Q2 — Messezeit

*Quarter rule:* Reveal 1 extra contract into the market this quarter.
*Event:* **Month-End Close** — Hours finally booked: each player draws 1 card per 🔧 on their contracts.


*Market:* National Power Grid Operator (⚡+🔌🔌📱📱, ★7); Regional Gas Network (🔥+🗺🔌, ★4); Gas & Heat Cooperative (🔥♨+🗺🗺📊, ★5); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺🗺📊📱, ★7); Telecom Group (📡+🗺📊📊🔌📱, ★8)

- **P1 sells** Regional Gas Network (🔥 + 🗺🔌, ★4) as **custom deal**; uses: Project Developer.
  - places 1 🔧.
  - P1 draws 4 (license fee + project payout).
  - Project Dev covers 1 missing sector(s) for 2 🔧.
- **P2 sells** Gas & Heat Cooperative (🔥♨ + 🗺🗺📊, ★5) as **custom deal**; uses: Project Development (role card), Script Wizard.
  - places 3 🔧.
  - P2 draws 8 (license fee + project payout).
  - P2 draws 3 (Project Development role).
  - P2 takes 1 🎫 (Script Wizard) → 2 🎫.
- **P1 ships** GPS Survey [📱🗺, ★2] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Line Information Portal, District Heating Module.
- **P2 ships** Cloud Edition [🔌 🧬, ★4] with Junior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Web Map Viewer, Cost Center Accounting.
- **P1 books hours** (billable: Consulting (role card)).
  - P1 draws 2 (booked hours).
- **P2 hires** Support Agent [Support, –] (cost 0).
- **P1 books hours**.
  - P1 draws 1 (booked hours).
- **P2 closes** 1 🎫 with Support Agent → 1 🎫.

**Review**
- Service Release: GPS Survey, Cloud Edition — **data-model upgrade!**
  - P1 migration: 2 unit(s).
  - P1 pays 2 card(s) for migration: Push Notifications, Control System Link.
  - P1 takes 1 🎫 (data-model migration scripts) → 1 🎫.
  - P2 migration: 3 unit(s).
  - P2 pays 3 card(s) for migration: Offline Mode, 5G Rollout, Schematic Plans.
  - P2 takes 1 🎫 (data-model migration scripts) → 2 🎫.
  - P1 draws 1 (maintenance).
  - P2 draws 2 (maintenance).
  - P2 pays 6 card(s) for hand limit: ERP Interface, Network Tracing, Offline Sync (mostly works), Billing Interface, Database Upgrade, District Heating Module.
- **P1**: hand 4, 🎫 1, ★tokens 0 | team: *Consulting (role card)*, Junior Developer, Project Developer | repo: Gas Module, GPS Survey | contracts: Regional Gas Network 🔧
- **P2**: hand 7, 🎫 2, ★tokens 1 | team: *Project Development (role card)*, Junior Developer, Script Wizard, Support Agent | repo: Cloud Edition | contracts: Regional Water Supplier, Gas & Heat Cooperative 🔧 🔧 🔧

## Q3 — Summer Holidays / Q3 — Sommerurlaub

*Quarter rule:* Each player exhausts 1 employee (on vacation).
*Event:* **Ticket System Migration** — Each player with 3+ 🎫 removes 1. (Lost in migration.)

  - P1 exhausts Consulting (role card) (summer holidays).
  - P2 exhausts Support Agent (summer holidays).

*Market:* National Power Grid Operator (⚡+🔌🔌📱📱, ★7); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺🗺📊📱, ★7); Telecom Group (📡+🗺📊📊🔌📱, ★8); Wastewater Association Oberland (💧+🗺📊, ★4, from Q4)

- **P1 ships** Fibre Module [📡, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Webhook, Standard Exchange Format.
  - Project Dev covers 1 missing sector(s) for 2 🔧.
- **P2 sells** Telecom Group (📡 + 🗺📊📊🔌📱, ★8) as **custom deal**; uses: Project Development (role card), Script Wizard.
  - P2 pays 2 card(s) for public tender: Coordinate Transformation, Gas Module.
  - places 3 🔧.
  - P2 draws 13 (license fee + project payout).
  - P2 draws 3 (Project Development role).
  - P2 takes 1 🎫 (Script Wizard) → 3 🎫.
- **P1 books hours** (billable: Project Developer).
  - P1 draws 2 (booked hours).
- **P2 ships** District Heating Module [♨, ★3] with Junior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Excel Export, Shapefile via Email.
- **P1 books hours**.
  - P1 draws 1 (booked hours).
- **P2 hires** Working Student [Standard Dev, 📱] (cost 0).
- **P1 books hours**.
  - P1 draws 1 (booked hours).
- **P2 ships** Gas Module [🔥, ★3] with Working Student (cost 2) → pending.
  - Working Student leaves (semester ends).
  - P2 pays 2 card(s) for shipping: Inspection Checklists, Mass Data Import.

**Review**
- Service Release: Fibre Module, District Heating Module, Gas Module
  - P1 migration: 1 unit(s).
  - P1 pays 1 card(s) for migration: Layer Manager.
  - P2 migration: 6 unit(s).
  - P2 pays 6 card(s) for migration: Single Sign-On, Maintenance Planning, Interface to the Interface, Customer Portal, Construction Site Management, Field App.
  - P1 draws 1 (maintenance).
  - *(main deck reshuffled)*
  - P2 draws 4 (maintenance).
  - P2 pays 5 card(s) for hand limit: Barcode Scanner, Cost Center Accounting, Maintenance Planning, Digitizing Paper Plans from 1973, Augmented Reality (demo only).
- **P1**: hand 5, 🎫 1, ★tokens 0 | team: *Consulting (role card)*, Junior Developer, Project Developer | repo: Gas Module, GPS Survey, Fibre Module | contracts: Regional Gas Network 🔧
- **P2**: hand 7, 🎫 3, ★tokens 1 | team: *Project Development (role card)*, Junior Developer, Script Wizard, Support Agent | repo: Cloud Edition, District Heating Module, Gas Module | contracts: Regional Water Supplier, Gas & Heat Cooperative 🔧 🔧 🔧, Telecom Group 🔧 🔧 🔧

## Q4 — Year-End Rally / Q4 — Jahresendrallye

*Quarter rule:* Project payout +1 per 🔧. Each 🔧 placed this quarter also gives its placer 1 🎫 (go-live on Dec 23). Migration this quarter can only be paid in 🎫. Reveal 2 extra contracts into the market.
*Event:* **Wiki Reorganization** — Nobody finds anything. Each player discards 1 card.

  - P1 pays 1 card(s) for wiki reorganization: Photo Documentation.
  - P2 pays 1 card(s) for wiki reorganization: New Symbol Catalog.

*Market:* National Power Grid Operator (⚡+🔌🔌📱📱, ★7); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺🗺📊📱, ★7); Wastewater Association Oberland (💧+🗺📊, ★4); Municipal Utility Schilda (⚡🔥💧+🗺📊📊, ★5); Wastewater Association Mittelland (💧+🗺📊, ★4, from Q5); Radio Tower Operator (📡+🗺🔌📱📱, ★5)

- **P1 sells** National Power Grid Operator (⚡ + 🔌🔌📱📱, ★7) as **custom deal**; uses: Project Developer, Consulting (role card).
  - places 1 🔧.
  - P1 draws 8 (license fee + project payout).
  - P1 takes 1 🎫 (Q4 go-live on Dec 23) → 2 🎫.
- **P2 sells** Municipal Utility Oberunterdorf (⚡🔥💧♨ + 🗺🗺📊📱, ★7) as **license deal**; uses: product only.
  - P2 draws 3 (license fee + project payout).
- **P1 sells** Wastewater Association Oberland (💧 + 🗺📊, ★4) as **license deal**; uses: product only.
  - P1 draws 2 (license fee + project payout).
- **P2 sells** Radio Tower Operator (📡 + 🗺🔌📱📱, ★5) as **custom deal**; uses: Project Development (role card).
  - places 1 🔧.
  - P2 draws 7 (license fee + project payout).
  - P2 draws 1 (Project Development role).
  - P2 takes 1 🎫 (Q4 go-live on Dec 23) → 4 🎫.
- **P1 ships** Construction Site Management [📱📊, ★2] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Shapefile via Email, REST API.
- **P2 sells** Municipal Utility Schilda (⚡🔥💧 + 🗺📊📊, ★5) as **custom deal**; uses: Script Wizard.
  - places 1 🔧.
  - P2 draws 5 (license fee + project payout).
  - P2 draws 1 (Project Development role).
  - P2 takes 1 🎫 (Script Wizard) → 5 🎫.
  - P2 takes 1 🎫 (Q4 go-live on Dec 23) → 6 🎫.
- **P1 hires** Working Student [Standard Dev, 🗺] (cost 0).
- **P2 ships** Fibre Module [📡, ★3] with Junior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Excel Export, Route Planning.

**Review**
- Service Release: Construction Site Management, Fibre Module
  - P1 migration: 3 unit(s).
  - P1 takes 3 🎫 (migration) → 5 🎫.
  - P2 migration: 8 unit(s).
  - P2 takes 8 🎫 (migration) → 14 🎫.
  - P1 draws 4 (maintenance).
  - *(main deck reshuffled)*
  - P2 draws 8 (maintenance).
  - **Escalation:** P1 has 5 🎫 → only 3 actions next quarter.
  - P1 pays 7 card(s) for hand limit: Tablet Mode, Dark Mode for Maps, Damage Report, Webhook, Contract Management, Plotting in A0, Reporting Dashboard.
  - **Escalation:** P2 has 14 🎫 → only 3 actions next quarter.
  - P2 pays 21 card(s) for hand limit: Shapefile via Email, Layer Manager, Offline Sync (mostly works), 3D View, Single Sign-On, Offline Mode, Web Map Viewer, Schematic Plans, Mass Data Import, 5G Rollout, Push Notifications, Inspection Checklists, Interface to the Interface, Customer Portal, Work Orders, Billing Interface, Control System Link, Gas Module, Field App, Standard Exchange Format, District Heating Module.
- **P1**: hand 7, 🎫 5, ★tokens 0 | team: *Consulting (role card)*, Junior Developer, Project Developer, Working Student | repo: Gas Module, GPS Survey, Fibre Module, Construction Site Management | contracts: Regional Gas Network 🔧, National Power Grid Operator 🔧, Wastewater Association Oberland
- **P2**: hand 7, 🎫 14, ★tokens 1 | team: *Project Development (role card)*, Junior Developer, Script Wizard, Support Agent | repo: Cloud Edition, District Heating Module, Gas Module, Fibre Module | contracts: Regional Water Supplier, Gas & Heat Cooperative 🔧 🔧 🔧, Telecom Group 🔧 🔧 🔧, Municipal Utility Oberunterdorf, Radio Tower Operator 🔧, Municipal Utility Schilda 🔧

## Year-end close / Jahresabschluss

- Award **Team Player** (Most employees.): {'P1': 3, 'P2': 3} → P1, P2
- Award **Ticket Hero** (Fewest 🎫.): {'P1': -5, 'P2': -14} → P1
- Award **Pure Standard** (Most contracts without 🔧.): {'P1': 1, 'P2': 2} → P2

| Player | Role | Contracts | Repo features | ★ tokens | Awards | 🎫 | Hand (1★ per 3 cards) | **Total** |
|---|---|---|---|---|---|---|---|---|
| P1 | Consulting | 15 | 10 | 0 | 4 | -5 | 2 | **26** |
| P2 | Project Development | 34 | 9 | 1 | 4 | -14 | 2 | **36** |

**Employee of the Year: P2 (Project Development)**
