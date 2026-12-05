# Simulated 2-player game (seed 7, rules v0.9)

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
  - P2 takes 1 🎫 (update during the customer demo) → 1 🎫.
- **P1 ships** Gas Module [🔥, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Contract Management, Work Orders.
- **P2 hires** Junior Developer [Standard Dev, 🔌] (cost 1).
  - P2 pays 1 card(s) for hiring: Dark Mode for Maps.
- **P1 books hours** (billable: Consulting (role card)).
  - P1 draws 2 (booked hours).
  - P2 pays 1 card(s) for standardizing: Tablet Mode.
- **P2 standardizes** 1 🔧 on Regional Water Supplier with Junior Developer: +1★.
- **P1 hires** Project Developer [Project Dev, 🗺] (cost 2).
  - P1 pays 2 card(s) for hiring: 5G Rollout, Control System Link.
- **P2 hires** Script Wizard [Project Dev, 📊📱🔌🗺] (cost 2).
  - P2 pays 2 card(s) for hiring: Regulatory Report, Route Planning.

**Review**
- Service Release: Gas Module
  - P2 draws 1 (maintenance).
- **P1**: hand 1, 🎫 0, ★tokens 0 | team: *Consulting (role card)*, Junior Developer, Project Developer | repo: Gas Module | contracts: –
- **P2**: hand 6, 🎫 1, ★tokens 1 | team: *Project Development (role card)*, Junior Developer, Script Wizard | repo: – | contracts: Regional Water Supplier

## Q2 — Trade Fair Season / Q2 — Messezeit

*Quarter rule:* Reveal 1 extra contract into the market this quarter.
*Event:* **Month-End Close** — Hours finally booked: each player draws 1 card per 🔧 on their contracts.


*Market:* National Power Grid Operator (⚡+🔌🔌📱📱, ★7); Regional Gas Network (🔥+🗺🔌, ★4); Gas & Heat Cooperative (🔥♨+🗺🗺📊, ★5); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺🗺📊📱, ★7); Telecom Group (📡+🗺📊📊🔌📱, ★8)

- **P1 books hours** (billable: Consulting (role card)).
  - P1 draws 2 (booked hours).
  - Project Dev covers 1 missing sector(s) for 2 🔧.
- **P2 sells** Gas & Heat Cooperative (🔥♨ + 🗺🗺📊, ★5) as **custom deal**; uses: Project Development (role card), Script Wizard.
  - places 3 🔧.
  - P2 draws 8 (license fee + project payout).
  - P2 takes 1 🎫 (Script Wizard) → 2 🎫.
- **P1 ships** Fault Management [📱🔌, ★2] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: GPS Survey, Gas Module.
- **P2 ships** District Heating Module [♨, ★3] with Junior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: REST API, Plotting in A0.
- **P1 books hours** (billable: Project Developer).
  - P1 draws 2 (booked hours).
- **P2 hires** 2nd-Level Support [Support, –] (cost 1).
  - P2 pays 1 card(s) for hiring: Network Tracing.
- **P1 books hours**.
  - P1 draws 1 (booked hours).
- **P2 closes** 2 🎫 with 2nd-Level Support → 0 🎫.

**Review**
- Service Release: Fault Management, District Heating Module
  - P2 migration: 3 unit(s).
  - P2 pays 3 card(s) for migration: Offline Mode, Schematic Plans, Billing Interface.
  - P2 draws 2 (maintenance).
  - P2 pays 1 card(s) for hand limit: Web Map Viewer.
- **P1**: hand 3, 🎫 0, ★tokens 0 | team: *Consulting (role card)*, Junior Developer, Project Developer | repo: Gas Module, Fault Management | contracts: –
- **P2**: hand 7, 🎫 0, ★tokens 1 | team: *Project Development (role card)*, Junior Developer, Script Wizard, 2nd-Level Support | repo: District Heating Module | contracts: Regional Water Supplier, Gas & Heat Cooperative 🔧 🔧 🔧

## Q3 — Summer Holidays / Q3 — Sommerurlaub

*Quarter rule:* Each player exhausts 1 employee (on vacation).
*Event:* **Ticket System Migration** — Each player with 3+ 🎫 removes 1. (Lost in migration.)

  - P1 exhausts Consulting (role card) (summer holidays).
  - P2 exhausts 2nd-Level Support (summer holidays).

*Market:* National Power Grid Operator (⚡+🔌🔌📱📱, ★7); Regional Gas Network (🔥+🗺🔌, ★4); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺🗺📊📱, ★7); Telecom Group (📡+🗺📊📊🔌📱, ★8)

- **P1 sells** Municipal Utility Oberunterdorf (⚡🔥💧♨ + 🗺🗺📊📱, ★7) as **custom deal**; uses: Project Developer.
  - places 1 🔧.
  - P1 draws 5 (license fee + project payout).
  - Project Dev covers 1 missing sector(s) for 2 🔧.
- **P2 sells** Telecom Group (📡 + 🗺📊📊🔌📱, ★8) as **custom deal**; uses: Project Development (role card), Script Wizard.
  - P2 pays 2 card(s) for public tender: Line Information Portal, Coordinate Transformation.
  - places 3 🔧.
  - P2 draws 13 (license fee + project payout).
  - P2 takes 1 🎫 (Script Wizard) → 1 🎫.
- **P1 sells** Regional Gas Network (🔥 + 🗺🔌, ★4) as **license deal**; uses: product only.
  - P1 draws 2 (license fee + project payout).
  - P2 pays 1 card(s) for standardizing: Shapefile via Email.
- **P2 standardizes** 1 🔧 on Gas & Heat Cooperative with Junior Developer: +1★.
- **P1 ships** Fibre Module [📡, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Webhook, Push Notifications.
- **P2 hires** Working Student [Standard Dev, 📱] (cost 0).
- **P1 hires** Script Wizard [Project Dev, 📊📱🔌🗺] (cost 2).
  - P1 pays 2 card(s) for hiring: Cost Center Accounting, Offline Sync (mostly works).
- **P2 ships** Fibre Module [📡, ★3] with Working Student (cost 2) → pending.
  - Working Student leaves (semester ends).
  - P2 pays 2 card(s) for shipping: Excel Export, Mass Data Import.

**Review**
- Service Release: Fibre Module, Fibre Module (duplicate, 1★)
  - P1 migration: 1 unit(s).
  - P1 pays 1 card(s) for migration: Augmented Reality (demo only).
  - P2 migration: 5 unit(s).
  - P2 pays 5 card(s) for migration: Maintenance Planning, Single Sign-On, Interface to the Interface, District Heating Module, Database Upgrade.
  - P1 draws 3 (maintenance).
  - P2 draws 4 (maintenance).
  - P2 pays 5 card(s) for hand limit: Layer Manager, Interface to the Other System, Reporting Dashboard, Photo Documentation, Digitizing Paper Plans from 1973.
- **P1**: hand 6, 🎫 0, ★tokens 0 | team: *Consulting (role card)*, Junior Developer, Project Developer, Script Wizard | repo: Gas Module, Fault Management, Fibre Module | contracts: Municipal Utility Oberunterdorf 🔧, Regional Gas Network
- **P2**: hand 7, 🎫 1, ★tokens 2 | team: *Project Development (role card)*, Junior Developer, Script Wizard, 2nd-Level Support | repo: District Heating Module, Fibre Module | contracts: Regional Water Supplier, Gas & Heat Cooperative 🔧 🔧, Telecom Group 🔧 🔧 🔧

## Q4 — Year-End Rally / Q4 — Jahresendrallye

*Quarter rule:* Project payout +1 per 🔧. Each 🔧 placed this quarter also gives its placer 1 🎫 (go-live on Dec 23). Migration this quarter can only be paid in 🎫. Reveal 2 extra contracts into the market.
*Event:* **Wiki Reorganization** — Nobody finds anything. Each player discards 1 card.

  - P1 pays 1 card(s) for wiki reorganization: Inspection Checklists.
  - P2 pays 1 card(s) for wiki reorganization: District Heating Module.

*Market:* National Power Grid Operator (⚡+🔌🔌📱📱, ★7); Wastewater Association Oberland (💧+🗺📊, ★4, from Q5); Municipal Utility Schilda (⚡🔥💧+🗺📊📊, ★5); Wastewater Association Mittelland (💧+🗺📊, ★4, from Q5); Radio Tower Operator (📡+🗺🔌📱📱, ★5); Fibre Cooperative (📡+🗺, ★3)

- **P1 sells** National Power Grid Operator (⚡ + 🔌🔌📱📱, ★7) as **custom deal**; uses: Script Wizard, Consulting (role card).
  - places 1 🔧.
  - *(main deck reshuffled)*
  - P1 draws 8 (license fee + project payout).
  - P1 takes 1 🎫 (Script Wizard) → 1 🎫.
  - P1 takes 1 🎫 (Q4 go-live on Dec 23) → 2 🎫.
- **P2 sells** Radio Tower Operator (📡 + 🗺🔌📱📱, ★5) as **custom deal**; uses: Project Development (role card).
  - places 1 🔧.
  - P2 draws 7 (license fee + project payout).
  - P2 takes 1 🎫 (Q4 go-live on Dec 23) → 2 🎫.
- **P1 sells** Fibre Cooperative (📡 + 🗺, ★3) as **license deal**; uses: product only.
  - P1 draws 1 (license fee + project payout).
- **P2 sells** Municipal Utility Schilda (⚡🔥💧 + 🗺📊📊, ★5) as **custom deal**; uses: Script Wizard.
  - places 1 🔧.
  - P2 draws 5 (license fee + project payout).
  - P2 takes 1 🎫 (Script Wizard) → 3 🎫.
  - P2 takes 1 🎫 (Q4 go-live on Dec 23) → 4 🎫.
- **P1 ships** Gas Module [🔥, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Excel Export, Layer Manager.
- **P2 ships** Gas Module [🔥, ★3] with Junior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Dark Mode for Maps, Shapefile via Email.
- **P1 books hours** (billable: Project Developer).
  - P1 draws 2 (booked hours).
- **P2 closes** 2 🎫 with 2nd-Level Support → 2 🎫.

**Review**
- Service Release: Gas Module (duplicate, 1★), Gas Module (duplicate, 1★)
  - P1 migration: 3 unit(s).
  - P1 takes 3 🎫 (migration) → 5 🎫.
  - P2 migration: 7 unit(s).
  - P2 takes 7 🎫 (migration) → 9 🎫.
  - P1 draws 6 (maintenance).
  - P2 draws 6 (maintenance).
  - **Escalation:** P1 has 5 🎫 → only 3 actions next quarter.
  - P1 pays 12 card(s) for hand limit: REST API, Route Planning, Photo Documentation, Excel Import, Barcode Scanner, Inspection Checklists, Interface to the Other System, Single Sign-On, Work Orders, Construction Site Management, Billing Interface, Coordinate Transformation.
  - **Escalation:** P2 has 9 🎫 → only 3 actions next quarter.
  - P2 pays 14 card(s) for hand limit: Contract Management, Plotting in A0, Webhook, Reporting Dashboard, Tablet Mode, Push Notifications, Regulatory Report, Network Tracing, Maintenance Planning, 5G Rollout, 3D View, Cost Center Accounting, Offline Sync (mostly works), Field App.
- **P1**: hand 7, 🎫 5, ★tokens 0 | team: *Consulting (role card)*, Junior Developer, Project Developer, Script Wizard | repo: Gas Module, Fault Management, Fibre Module, Gas Module | contracts: Municipal Utility Oberunterdorf 🔧, Regional Gas Network, National Power Grid Operator 🔧, Fibre Cooperative
- **P2**: hand 7, 🎫 9, ★tokens 2 | team: *Project Development (role card)*, Junior Developer, Script Wizard, 2nd-Level Support | repo: District Heating Module, Fibre Module, Gas Module | contracts: Regional Water Supplier, Gas & Heat Cooperative 🔧 🔧, Telecom Group 🔧 🔧 🔧, Radio Tower Operator 🔧, Municipal Utility Schilda 🔧

## Year-end close / Jahresabschluss

- Award **Team Player** (Most employees.): {'P1': 3, 'P2': 3} → P1, P2
- Award **Ticket Hero** (Fewest 🎫.): {'P1': -5, 'P2': -9} → P1
- Award **Pure Standard** (Most contracts without 🔧.): {'P1': 2, 'P2': 1} → P1

| Player | Role | Contracts | Repo features | ★ tokens | Awards | 🎫 | Hand (1★ per 3 cards) | **Total** |
|---|---|---|---|---|---|---|---|---|
| P1 | Consulting | 21 | 9 | 0 | 7 | -5 | 2 | **34** |
| P2 | Project Development | 27 | 5 | 2 | 1 | -9 | 2 | **28** |

**Employee of the Year: P1 (Consulting)**
