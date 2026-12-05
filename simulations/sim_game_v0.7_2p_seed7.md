# Simulated 2-player game (seed 7, rules v0.7)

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

*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Regional Water Supplier (💧+🗺📱, ★4); Regional Gas Network (🔥+🗺🔌, ★4); Gas & Heat Cooperative (🔥♨+🗺📊, ★5)

- **P1 sells** Regional Water Supplier (💧 + 🗺📱, ★4) as **license deal**; uses: Consulting (role card).
  - P1 draws 2 (license fee + project payout).
  - P1 takes 1 🎫 (update during the customer demo) → 1 🎫.
- **P2 hires** App Developer [Standard Dev, 📱] (cost 2).
  - P2 pays 2 card(s) for hiring: Tablet Mode, Dark Mode for Maps.
- **P1 hires** Junior Developer [Standard Dev, 🔌] (cost 1).
  - P1 pays 1 card(s) for hiring: Contract Management.
- **P2 ships** Fibre Module [📡, ★3] with App Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Plotting in A0, CSV Import Wizard.
- **P1 ships** Gas Module [🔥, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: 3D View, Work Orders.
- **P2 books hours** (billable: Project Development (role card)).
  - P2 draws 2 (booked hours).
- **P1 hires** Junior Developer [Standard Dev, 📱] (cost 1).
  - P1 pays 1 card(s) for hiring: Database Upgrade.
- **P2 hires** GIS Apprentice [Project Dev, 🗺] (cost 1).
  - P2 pays 1 card(s) for hiring: Regulatory Report.

**Review**
- Service Release: Gas Module, Fibre Module
  - P1 draws 1 (maintenance).
- **P1**: hand 3, 🎫 1, ★tokens 0 | team: *Consulting (role card)*, Junior Developer, Junior Developer | repo: Gas Module | contracts: Regional Water Supplier
- **P2**: hand 1, 🎫 0, ★tokens 0 | team: *Project Development (role card)*, App Developer, GIS Apprentice | repo: Fibre Module | contracts: –

## Q2 — Trade Fair Season / Q2 — Messezeit

*Quarter rule:* Reveal 1 extra contract into the market this quarter.
*Event:* **Month-End Close** — Hours finally booked: each player draws 1 card per 🔧 on their contracts.


*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Regional Gas Network (🔥+🗺🔌, ★4); Gas & Heat Cooperative (🔥♨+🗺📊, ★5); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺📊📱, ★7); Telecom Group (📡+🗺📊🔌📱, ★8)

  - Project Dev covers 1 missing sector(s) for 2 🔧.
- **P2 sells** Gas & Heat Cooperative (🔥♨ + 🗺📊, ★5) as **custom deal**; uses: Project Development (role card).
  - places 2 🔧.
  - P2 draws 6 (license fee + project payout).
  - P2 draws 2 (Project Development role).
- **P1 ships** Fault Management [📱🔌, ★2] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: 5G Rollout, Control System Link.
- **P2 ships** District Heating Module [♨, ★3] with App Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: REST API, Damage Report.
- **P1 books hours** (billable: Consulting (role card)).
  - P1 draws 2 (booked hours).
- **P2 books hours** (billable: GIS Apprentice).
  - P2 draws 2 (booked hours).
- **P1 books hours**.
  - P1 draws 1 (booked hours).
- **P2 hires** App Developer [Standard Dev, 📱] (cost 2).
  - P2 pays 2 card(s) for hiring: Network Tracing, Offline Mode.
- **P1 books hours**.
  - P1 draws 1 (booked hours).

**Review**
- Service Release: Fault Management, District Heating Module
  - P2 migration: 2 unit(s).
  - P2 pays 2 card(s) for migration: GPS Survey, Billing Interface.
  - P1 draws 1 (maintenance).
  - P2 draws 1 (maintenance).
- **P1**: hand 5, 🎫 1, ★tokens 0 | team: *Consulting (role card)*, Junior Developer, Junior Developer | repo: Gas Module, Fault Management | contracts: Regional Water Supplier
- **P2**: hand 4, 🎫 0, ★tokens 0 | team: *Project Development (role card)*, App Developer, GIS Apprentice, App Developer | repo: Fibre Module, District Heating Module | contracts: Gas & Heat Cooperative 🔧 🔧

## Q3 — Summer Holidays / Q3 — Sommerurlaub

*Quarter rule:* Each player exhausts 1 employee (on vacation).
*Event:* **Ticket System Migration** — Each player with 3+ 🎫 removes 1. (Lost in migration.)

  - P1 exhausts Consulting (role card) (summer holidays).
  - P2 exhausts Project Development (role card) (summer holidays).

*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Regional Gas Network (🔥+🗺🔌, ★4); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺📊📱, ★7); Telecom Group (📡+🗺📊🔌📱, ★8)

- **P1 sells** Telecom Group (📡 + 🗺📊🔌📱, ★8) as **license deal**; uses: product only.
  - P1 pays 2 card(s) for public tender: ERP Interface, Cost Center Accounting.
  - P1 draws 4 (license fee + project payout).
- **P2 sells** Municipal Utility Oberunterdorf (⚡🔥💧♨ + 🗺📊📱, ★7) as **license deal**; uses: product only.
  - P2 draws 3 (license fee + project payout).
- **P1 sells** Regional Gas Network (🔥 + 🗺🔌, ★4) as **license deal**; uses: product only.
  - P1 draws 2 (license fee + project payout).
- **P2 ships** Fibre Module [📡, ★3] with App Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Web Map Viewer, Webhook.
- **P1 ships** Cloud Edition [🔌 🧬, ★4] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Excel Export, Offline Sync (mostly works).
- **P2 ships** District Heating Module [♨, ★3] with App Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Line Information Portal, New Asset Data Model.
- **P1 ships** Mobile Data Model [📱 🧬, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Push Notifications, Map Services (WMS/WFS).
- **P2 books hours** (billable: GIS Apprentice).
  - P2 draws 2 (booked hours).

**Review**
- Service Release: Cloud Edition, Mobile Data Model, Fibre Module, District Heating Module — **data-model upgrade!**
  - P1 takes 1 🎫 (data-model migration scripts) → 2 🎫.
  - P2 migration: 2 unit(s).
  - P2 takes 2 🎫 (migration) → 2 🎫.
  - P2 takes 1 🎫 (data-model migration scripts) → 3 🎫.
  - P1 draws 4 (maintenance).
  - P2 draws 3 (maintenance).
- **P1**: hand 7, 🎫 2, ★tokens 0 | team: *Consulting (role card)*, Junior Developer, Junior Developer | repo: Gas Module, Fault Management, Cloud Edition, Mobile Data Model | contracts: Regional Water Supplier, Telecom Group, Regional Gas Network
- **P2**: hand 6, 🎫 3, ★tokens 0 | team: *Project Development (role card)*, App Developer, GIS Apprentice, App Developer | repo: Fibre Module, District Heating Module, Fibre Module, District Heating Module | contracts: Gas & Heat Cooperative 🔧 🔧, Municipal Utility Oberunterdorf

## Q4 — Year-End Rally / Q4 — Jahresendrallye

*Quarter rule:* Project payout +1 per 🔧. Each 🔧 placed this quarter also gives its placer 1 🎫 (go-live on Dec 23). Migration this quarter can only be paid in 🎫. Reveal 2 extra contracts into the market.
*Event:* **Wiki Reorganization** — Nobody finds anything. Each player discards 1 card.

  - P1 pays 1 card(s) for wiki reorganization: AI-Powered (actually an IF).
  - P2 pays 1 card(s) for wiki reorganization: Shapefile via Email.

*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Wastewater Association Oberland (💧+🗺📊, ★4, from Q5); Municipal Utility Schilda (⚡🔥💧+🗺📊, ★5); Wastewater Association Mittelland (💧+🗺📊, ★4, from Q5); Radio Tower Operator (📡+🗺🔌📱, ★5); Fibre Cooperative (📡+🗺, ★3)

- **P2 sells** National Power Grid Operator (⚡ + 🔌🔌🔌📱, ★7) as **custom deal**; uses: Project Development (role card).
  - places 1 🔧.
  - P2 draws 8 (license fee + project payout).
  - P2 draws 1 (Project Development role).
  - P2 takes 1 🎫 (Q4 go-live on Dec 23) → 4 🎫.
- **P1 sells** Radio Tower Operator (📡 + 🗺🔌📱, ★5) as **license deal**; uses: product only.
  - P1 draws 3 (license fee + project payout).
- **P2 sells** Municipal Utility Schilda (⚡🔥💧 + 🗺📊, ★5) as **custom deal**; uses: GIS Apprentice.
  - places 1 🔧.
  - *(main deck reshuffled)*
  - P2 draws 5 (license fee + project payout).
  - P2 draws 1 (Project Development role).
  - P2 takes 1 🎫 (Q4 go-live on Dec 23) → 5 🎫.
- **P1 ships** Standard Exchange Format [🔌 🧬, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Excel Import, Interface to the Other System.
- **P2 sells** Fibre Cooperative (📡 + 🗺, ★3) as **license deal**; uses: product only.
  - P2 draws 1 (license fee + project payout).
- **P1 ships** Gas Module [🔥, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Barcode Scanner, District Heating Module.
- **P2 ships** Gas Module [🔥, ★3] with App Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Tablet Mode, Dark Mode for Maps.
- **P1 books hours** (billable: Consulting (role card)).
  - P1 draws 2 (booked hours).

**Review**
- Service Release: Standard Exchange Format, Gas Module, Gas Module — **data-model upgrade!**
  - P1 takes 1 🎫 (data-model migration scripts) → 3 🎫.
  - P2 migration: 5 unit(s).
  - P2 takes 5 🎫 (migration) → 10 🎫.
  - P2 takes 1 🎫 (data-model migration scripts) → 11 🎫.
  - P1 draws 5 (maintenance).
  - P2 draws 7 (maintenance).
  - P1 pays 3 card(s) for hand limit: Shapefile via Email, Contract Management, CSV Import Wizard.
  - **Escalation:** P2 has 11 🎫 → only 3 actions next quarter.
  - P2 pays 18 card(s) for hand limit: Excel Export, Layer Manager, REST API, Reporting Dashboard, Damage Report, Mass Data Import, Web Map Viewer, Photo Documentation, Single Sign-On, Inspection Checklists, Augmented Reality (demo only), Offline Sync (mostly works), Cost Center Accounting, 5G Rollout, Maintenance Planning, Smart Grid, Customer Portal, Construction Site Management.
- **P1**: hand 7, 🎫 3, ★tokens 0 | team: *Consulting (role card)*, Junior Developer, Junior Developer | repo: Gas Module, Fault Management, Cloud Edition, Mobile Data Model, Standard Exchange Format, Gas Module | contracts: Regional Water Supplier, Telecom Group, Regional Gas Network, Radio Tower Operator
- **P2**: hand 7, 🎫 11, ★tokens 0 | team: *Project Development (role card)*, App Developer, GIS Apprentice, App Developer | repo: Fibre Module, District Heating Module, Fibre Module, District Heating Module, Gas Module | contracts: Gas & Heat Cooperative 🔧 🔧, Municipal Utility Oberunterdorf, National Power Grid Operator 🔧, Municipal Utility Schilda 🔧, Fibre Cooperative

## Year-end close / Jahresabschluss

- Award **Team Player** (Most employees.): {'P1': 2, 'P2': 3} → P2
- Award **Ticket Hero** (Fewest 🎫.): {'P1': -3, 'P2': -11} → P1
- Award **Pure Standard** (Most contracts without 🔧.): {'P1': 4, 'P2': 2} → P1

| Player | Role | Contracts | Repo features | ★ tokens | Awards | 🎫 | Hand (1★ per 3 cards) | **Total** |
|---|---|---|---|---|---|---|---|---|
| P1 | Consulting | 21 | 16 | 2 | 6 | -3 | 2 | **44** |
| P2 | Project Development | 27 | 9 | 0 | 3 | -11 | 2 | **30** |

**Employee of the Year: P1 (Consulting)**
