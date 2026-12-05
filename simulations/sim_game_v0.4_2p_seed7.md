# Simulated 2-player game (seed 7, rules v0.4)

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

- **P2 sells** Regional Gas Network (🔥 + 🗺🔌, ★4) as **custom deal**; uses: Project Development (role card).
  - places 1 🔧.
  - P2 draws 4 (license fee + project payout).
  - P2 draws 1 (Project Development role).
- **P1 ships** Fault Management [📱🔌, ★2] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: 5G Rollout, Control System Link.
- **P2 ships** District Heating Module [♨, ★3] with App Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Damage Report, REST API.
- **P1 books hours** (billable: Consulting (role card)).
  - P1 draws 2 (booked hours).
- **P2 books hours** (billable: GIS Apprentice).
  - P2 draws 2 (booked hours).
- **P1 books hours**.
  - P1 draws 1 (booked hours).
- **P2 hires** App Developer [Standard Dev, 📱] (cost 2).
  - P2 pays 2 card(s) for hiring: ERP Interface, GPS Survey.
- **P1 books hours**.
  - P1 draws 1 (booked hours).

**Review**
- Service Release: Fault Management, District Heating Module
  - P2 migration: 1 unit(s).
  - P2 takes 1 🎫 (migration) → 1 🎫.
  - P1 draws 1 (maintenance).
  - P2 draws 1 (maintenance).
- **P1**: hand 5, 🎫 1, ★tokens 0 | team: *Consulting (role card)*, Junior Developer, Junior Developer | repo: Gas Module, Fault Management | contracts: Regional Water Supplier
- **P2**: hand 3, 🎫 1, ★tokens 0 | team: *Project Development (role card)*, App Developer, GIS Apprentice, App Developer | repo: Fibre Module, District Heating Module | contracts: Regional Gas Network 🔧

## Q3 — Summer Holidays / Q3 — Sommerurlaub

*Quarter rule:* Each player exhausts 1 employee (on vacation).
*Event:* **Ticket System Migration** — Each player with 3+ 🎫 removes 1. (Lost in migration.)

  - P1 exhausts Consulting (role card) (summer holidays).
  - P2 exhausts Project Development (role card) (summer holidays).

*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Gas & Heat Cooperative (🔥♨+🗺📊, ★5); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺📊📱, ★7); Telecom Group (📡+🗺📊🔌📱, ★8)

- **P1 sells** Telecom Group (📡 + 🗺📊🔌📱, ★8) as **license deal**; uses: product only.
  - P1 pays 2 card(s) for public tender: Network Tracing, New Asset Data Model.
  - P1 draws 4 (license fee + project payout).
- **P2 sells** Municipal Utility Oberunterdorf (⚡🔥💧♨ + 🗺📊📱, ★7) as **license deal**; uses: product only.
  - P2 draws 3 (license fee + project payout).
- **P1 sells** Gas & Heat Cooperative (🔥♨ + 🗺📊, ★5) as **license deal**; uses: product only.
  - P1 draws 2 (license fee + project payout).
- **P2 ships** Gas Module [🔥, ★3] with App Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Push Notifications, Offline Sync (mostly works).
- **P1 ships** Fibre Module [📡, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Web Map Viewer, Webhook.
  - P2 pays 1 card(s) for standardizing: Billing Interface.
- **P2 standardizes** 1 🔧 on Regional Gas Network with App Developer: +1★.
- **P1 ships** Gas Module [🔥, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Cost Center Accounting, Map Services (WMS/WFS).
- **P2 books hours** (billable: GIS Apprentice).
  - P2 draws 2 (booked hours).

**Review**
- Service Release: Fibre Module, Gas Module, Gas Module
  - P1 draws 4 (maintenance).
  - P2 draws 3 (maintenance).
- **P1**: hand 7, 🎫 1, ★tokens 0 | team: *Consulting (role card)*, Junior Developer, Junior Developer | repo: Gas Module, Fault Management, Fibre Module, Gas Module | contracts: Regional Water Supplier, Telecom Group, Gas & Heat Cooperative
- **P2**: hand 7, 🎫 1, ★tokens 1 | team: *Project Development (role card)*, App Developer, GIS Apprentice, App Developer | repo: Fibre Module, District Heating Module, Gas Module | contracts: Regional Gas Network, Municipal Utility Oberunterdorf

## Q4 — Year-End Rally / Q4 — Jahresendrallye

*Quarter rule:* Project payout +1 per 🔧. Each 🔧 placed this quarter also gives its placer 1 🎫 (go-live on Dec 23). Migration this quarter can only be paid in 🎫. Reveal 2 extra contracts into the market; refill the market immediately after every sale.
*Event:* **Wiki Reorganization** — Nobody finds anything. Each player discards 1 card.

  - P1 pays 1 card(s) for wiki reorganization: Excel Export.
  - P2 pays 1 card(s) for wiki reorganization: AI-Powered (it's an if).

*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Wastewater Association Oberland (💧+🗺📊, ★4, from Q5); Municipal Utility Schilda (⚡🔥💧+🗺📊, ★5); Wastewater Association Mittelland (💧+🗺📊, ★4, from Q5); Radio Tower Operator (📡+🗺🔌📱, ★5); Fibre Cooperative (📡+🗺, ★3)

- **P2 sells** Radio Tower Operator (📡 + 🗺🔌📱, ★5) as **license deal**; uses: product only.
  - P2 draws 3 (license fee + project payout).
- **P1 sells** Fibre Cooperative (📡 + 🗺, ★3) as **license deal**; uses: product only.
  - P1 draws 1 (license fee + project payout).
- **P2 sells** Municipal Utility Schilda (⚡🔥💧 + 🗺📊, ★5) as **custom deal**; uses: Project Development (role card).
  - places 1 🔧.
  - P2 draws 5 (license fee + project payout).
  - P2 draws 1 (Project Development role).
  - P2 takes 1 🎫 (Q4 go-live on Dec 23) → 2 🎫.
- **P1 sells** County Fibre Rollout (📡 + 🗺📊, ★4) as **license deal**; uses: product only.
  - P1 draws 2 (license fee + project payout).
- **P2 sells** Regional Multi-Utility (⚡🔥 + 📊🔌📱, ★6) as **license deal**; uses: product only.
  - P2 draws 3 (license fee + project payout).
- **P1 sells** Fibre Startup 'GlasFix' (📡 + 🗺📱, ★6) as **license deal**; uses: product only.
- **P2 ships** District Heating Module [♨, ★3] with App Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Shapefile via Email, Layer Manager.
- **P1 ships** Field App [📱, ★2] with Junior Developer (cost 1) → pending.
  - P1 pays 1 card(s) for shipping: Mass Data Import.

**Review**
- Service Release: Field App, District Heating Module
  - P2 migration: 1 unit(s).
  - P2 takes 1 🎫 (migration) → 3 🎫.
  - *(main deck reshuffled)*
  - P1 draws 6 (maintenance).
  - P2 draws 7 (maintenance).
  - P1 pays 6 card(s) for hand limit: Tablet Mode, Mass Data Import, Single Sign-On, 5G Rollout, Network Tracing, Contract Management.
  - P2 pays 15 card(s) for hand limit: REST API, Excel Import, Layer Manager, Barcode Scanner, Maintenance Planning, Inspection Checklists, Augmented Reality (demo only), Interface to the Other System, Customer Portal, Work Orders, Map Services (WMS/WFS), Construction Site Management, Regulatory Report, New Asset Data Model, Standard Exchange Format.
- **P1**: hand 7, 🎫 1, ★tokens 0 | team: *Consulting (role card)*, Junior Developer, Junior Developer | repo: Gas Module, Fault Management, Fibre Module, Gas Module, Field App | contracts: Regional Water Supplier, Telecom Group, Gas & Heat Cooperative, Fibre Cooperative, County Fibre Rollout, Fibre Startup 'GlasFix'
- **P2**: hand 7, 🎫 3, ★tokens 1 | team: *Project Development (role card)*, App Developer, GIS Apprentice, App Developer | repo: Fibre Module, District Heating Module, Gas Module, District Heating Module | contracts: Regional Gas Network, Municipal Utility Oberunterdorf, Radio Tower Operator, Municipal Utility Schilda 🔧, Regional Multi-Utility

## Year-end close / Jahresabschluss

- Award **Team Player** (Most employees.): {'P1': 2, 'P2': 3} → P2
- Award **Ticket Hero** (Fewest 🎫.): {'P1': -1, 'P2': -3} → P1
- Award **Pure Standard** (Most contracts without 🔧.): {'P1': 6, 'P2': 4} → P1

| Player | Role | Contracts | Repo features | ★ tokens | Awards | 🎫 | Hand (1★ per 3 cards) | **Total** |
|---|---|---|---|---|---|---|---|---|
| P1 | Consulting | 30 | 9 | 0 | 6 | -1 | 2 | **46** |
| P2 | Project Development | 27 | 8 | 1 | 3 | -3 | 2 | **38** |

**Employee of the Year: P1 (Consulting)**
