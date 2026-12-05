# Simulated 2-player game (seed 7, rules v0.2)

## Setup

- **P1** is offered *Standard Development* / *Sales* and keeps **Sales**.
- **P2** is offered *Project Development* / *Consulting* and keeps **Project Development**.
- Awards this year: Customizing Artist, Full Coverage, Pure Standard
- P1 starting hand: Sales Rep [Sales, –, cost 2] / Control System Link [🔌, ship 2, ★2]; Project Developer [Project Dev, 🔌, cost 2] / Fault Management [📱🔌, ship 2, ★2]; Support Agent [Support, –, cost 0] / Gas Module [🔥, ship 2, ★3]; Gantt Artist [Project Manager, –, cost 3] / 3D View [🗺, ship 2, ★2]; Junior Developer [Standard Dev, 📱, cost 1] / House Connection Process [📊🗺, ship 2, ★2]
- P2 starting hand: Senior Developer [Standard Dev, 📊🗺, cost 3] / Fibre Module [📡, ship 2, ★3]; Support Agent [Support, –, cost 0] / Regulatory Report [📊, ship 1, ★2]; Senior Consultant [Consultant, 📱🗺, cost 3] / Plotting in A0 [🗺, ship 0, ★1]; Senior Developer [Standard Dev, 🔌🗺, cost 3] / Tablet Mode [📱, ship 0, ★0]; Script Wizard [Project Dev, 📊📱🔌🗺, cost 2] / CSV Import Wizard [🔌, ship 1, ★1]

## Q1 — Budget Approval / Q1 — Budgetfreigabe

*Quarter rule:* Each player draws 2 cards.
*Event:* **Merge Conflict** — At the Review: if 2+ players shipped this quarter, each of them takes 1 🎫.

  - P1 draws 2 (budget approval).
  - P2 draws 2 (budget approval).

*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Regional Water Supplier (💧+🗺📱, ★4); Regional Gas Network (🔥+🗺🔌, ★4); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺📊📱, ★7)

- **P1 hires** Junior Developer [Standard Dev, 📱] (cost 1).
  - P1 pays 1 card(s) for hiring: Contract Management.
- **P2 sells** Regional Water Supplier (💧 + 🗺📱, ★4) as **custom deal**; uses: Project Development (role card).
  - places 1 🔧.
  - P2 draws 4 (license fee + project payout).
  - P2 draws 1 (Project Development role).
- **P1 ships** Fault Management [📱🔌, ★2] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Control System Link, 3D View.
- **P2 hires** Junior Developer [Standard Dev, 🔌] (cost 1).
  - P2 pays 1 card(s) for hiring: Tablet Mode.
- **P1 books hours**.
  - P1 draws 1 (booked hours).
  - P2 pays 1 card(s) for standardizing: Dark Mode for Maps.
- **P2 standardizes** 1 🔧 on Regional Water Supplier with Junior Developer: +1★.
- **P1 hires** Project Developer [Project Dev, 🗺] (cost 2).
  - P1 pays 2 card(s) for hiring: Work Orders, Gas Module.
- **P2 hires** Script Wizard [Project Dev, 📊📱🔌🗺] (cost 2).
  - P2 pays 2 card(s) for hiring: Route Planning, 5G Rollout.

**Review**
- Service Release: Fault Management
  - P2 draws 1 (maintenance).
- **P1**: hand 0, 🎫 0, ★tokens 0 | team: *Sales (role card)*, Junior Developer, Project Developer | repo: Fault Management | contracts: –
- **P2**: hand 7, 🎫 0, ★tokens 1 | team: *Project Development (role card)*, Junior Developer, Script Wizard | repo: – | contracts: Regional Water Supplier

## Q2 — Trade Fair Season / Q2 — Messezeit

*Quarter rule:* Reveal 1 extra contract into the market this quarter.
*Event:* **Meeting That Could Have Been an Email** — Each player exhausts 1 employee.

  - P1 exhausts Sales (role card) (meeting).
  - P2 exhausts Project Development (role card) (meeting).

*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Regional Gas Network (🔥+🗺🔌, ★4); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺📊📱, ★7); Telecom Giant (📡+🗺🔌🔌📱, ★8); Municipal Utility Schilda (⚡🔥💧+🗺📊, ★5)

- **P2 ships** Fibre Module [📡, ★3] with Junior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: REST API, Plotting in A0.
- **P1 sells** Municipal Utility Schilda (⚡🔥💧 + 🗺📊, ★5) as **presale (sideways)**; uses: Project Developer.
  - places 1 🔧.
- **P2 books hours** (billable: Script Wizard).
  - P2 draws 2 (booked hours).
- **P1 sells** Regional Gas Network (🔥 + 🗺🔌, ★4) as **presale (sideways)**; uses: product only.
- **P2 hires** App Developer [Standard Dev, 📱] (cost 2).
  - P2 pays 2 card(s) for hiring: Regulatory Report, Billing Interface.
- **P1 books hours**.
  - P1 draws 1 (booked hours).
- **P2 ships** Gas Module [🔥, ★3] with App Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Database Upgrade, GPS Survey.
  - P1 pays 1 card(s) for standardizing: District Heating Module.
- **P1 standardizes** 1 🔧 on Municipal Utility Schilda with Junior Developer: +1★.

**Review**
- Service Release: Fibre Module, Gas Module
  - P1's presold Municipal Utility Schilda goes live.
  - P1 draws 2 (presale activated).
  - P1's presold Regional Gas Network goes live.
  - P1 draws 2 (presale activated).
  - P1 draws 2 (maintenance).
  - P2 draws 1 (maintenance).
- **P1**: hand 6, 🎫 0, ★tokens 1 | team: *Sales (role card)*, Junior Developer, Project Developer | repo: Fault Management | contracts: Municipal Utility Schilda, Regional Gas Network
- **P2**: hand 1, 🎫 0, ★tokens 1 | team: *Project Development (role card)*, Junior Developer, Script Wizard, App Developer | repo: Fibre Module, Gas Module | contracts: Regional Water Supplier

## Q3 — Summer Holidays / Q3 — Sommerurlaub

*Quarter rule:* Each player exhausts 1 employee (on vacation).
*Event:* **Excavator Finds the Cable** — The map was 2 m off. Each player with a 🗺 contract discards 1 card or takes 1 🎫.

  - P1 exhausts Sales (role card) (summer holidays).
  - P2 exhausts Project Development (role card) (summer holidays).
  - P1 pays 1 card(s) for excavator: Network Tracing.
  - P2 takes 1 🎫 (excavator) → 1 🎫.

*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺📊📱, ★7); Telecom Giant (📡+🗺🔌🔌📱, ★8); Telecom Group (📡+🗺📊🔌📱, ★8)

- **P1 sells** Telecom Group (📡 + 🗺📊🔌📱, ★8) as **license deal**; uses: product only.
  - P1 pays 2 card(s) for public tender: Coordinate Transformation, Schematic Plans.
  - P1 draws 4 (license fee + project payout).
- **P2 books hours** (billable: Script Wizard).
  - P2 draws 2 (booked hours).
- **P1 ships** Gas Module [🔥, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Cost Center Accounting, Offline Sync (mostly works).
- **P2 ships** Cloud Edition [🔌 🧬, ★4] with Junior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Offline Mode, Map Services (WMS/WFS).
- **P1 books hours** (billable: Project Developer).
  - P1 draws 2 (booked hours).
- **P2 books hours**.
  - P2 draws 1 (booked hours).
- **P1 books hours**.
  - P1 draws 1 (booked hours).
- **P2 books hours**.
  - P2 draws 1 (booked hours).

**Review**
- Service Release: Gas Module, Cloud Edition — **data-model upgrade!**
  - P1 takes 1 🎫 (data-model migration scripts) → 1 🎫.
  - P2 takes 1 🎫 (data-model migration scripts) → 2 🎫.
  - P1 draws 4 (maintenance).
  - P2 draws 1 (maintenance).
  - P1 pays 4 card(s) for hand limit: Excel Export, Push Notifications, Single Sign-On, Webhook.
- **P1**: hand 7, 🎫 1, ★tokens 1 | team: *Sales (role card)*, Junior Developer, Project Developer | repo: Fault Management, Gas Module | contracts: Municipal Utility Schilda, Regional Gas Network, Telecom Group
- **P2**: hand 3, 🎫 2, ★tokens 1 | team: *Project Development (role card)*, Junior Developer, Script Wizard, App Developer | repo: Fibre Module, Gas Module, Cloud Edition | contracts: Regional Water Supplier

## Q4 — Year-End Rally / Q4 — Jahresendrallye

*Quarter rule:* Project payout +1 per 🔧. Each 🔧 placed this quarter also gives its placer 1 🎫 (go-live on Dec 23). Migration this quarter can only be paid in 🎫.
*Event:* **Dead Zone** — This quarter, 📱 in the product doesn't count, unless 'Offline Mode' is released.


*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺📊📱, ★7); Telecom Giant (📡+🗺🔌🔌📱, ★8); Fibre Cooperative (📡+🗺, ★3)

- **P2 sells** Telecom Giant (📡 + 🗺🔌🔌📱, ★8) as **custom deal**; uses: Project Development (role card).
  - P2 pays 2 card(s) for public tender: District Heating Module, Field App.
  - places 1 🔧.
  - P2 draws 8 (license fee + project payout).
  - P2 draws 1 (Project Development role).
  - P2 takes 1 🎫 (Q4 go-live on Dec 23) → 3 🎫.
- **P1 sells** Fibre Cooperative (📡 + 🗺, ★3) as **license deal**; uses: product only.
  - P1 draws 1 (license fee + project payout).
  - P1 draws 2 (Sales (role card)).
- **P2 ships** District Heating Module [♨, ★3] with App Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Shapefile via Email, Mass Data Import.
- **P1 ships** Mobile Data Model [📱 🧬, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Inspection Checklists, ERP Interface.
- **P2 ships** Fibre Module [📡, ★3] with Junior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Maintenance Planning, Augmented Reality (demo only).
- **P1 books hours** (billable: Project Developer).
  - P1 draws 2 (booked hours).
- **P2 books hours** (billable: Script Wizard).
  - P2 draws 2 (booked hours).
- **P1 books hours**.
  - P1 draws 1 (booked hours).

**Review**
- Service Release: Mobile Data Model, District Heating Module, Fibre Module — **data-model upgrade!**
  - P1 takes 1 🎫 (data-model migration scripts) → 2 🎫.
  - P2 migration: 2 unit(s).
  - P2 takes 2 🎫 (migration) → 5 🎫.
  - P2 takes 1 🎫 (data-model migration scripts) → 6 🎫.
  - *(main deck reshuffled)*
  - P1 draws 5 (maintenance).
  - P2 draws 3 (maintenance).
  - P1 pays 8 card(s) for hand limit: Single Sign-On, Cost Center Accounting, Layer Manager, Excel Import, Barcode Scanner, Digitizing Paper Plans from 1973, Reporting Dashboard, Web Map Viewer.
  - **Escalation:** P2 has 6 🎫 → only 3 actions next quarter.
  - P2 pays 2 card(s) for hand limit: Route Planning, Photo Documentation.
- **P1**: hand 7, 🎫 2, ★tokens 1 | team: *Sales (role card)*, Junior Developer, Project Developer | repo: Fault Management, Gas Module, Mobile Data Model | contracts: Municipal Utility Schilda, Regional Gas Network, Telecom Group, Fibre Cooperative
- **P2**: hand 7, 🎫 6, ★tokens 1 | team: *Project Development (role card)*, Junior Developer, Script Wizard, App Developer | repo: Fibre Module, Gas Module, Cloud Edition, District Heating Module, Fibre Module | contracts: Regional Water Supplier, Telecom Giant 🔧

## Year-end close / Jahresabschluss

- Award **Customizing Artist** (Most 🔧 on your contracts.): {'P1': 0, 'P2': 1} → P2
- Award **Full Coverage** (Contracts in the most different sectors.): {'P1': 4, 'P2': 2} → P1
- Award **Pure Standard** (Most contracts without 🔧.): {'P1': 4, 'P2': 1} → P1

| Player | Role | Contracts | Repo features | ★ tokens | Awards | 🎫 | Hand (1★ per 3 cards) | **Total** |
|---|---|---|---|---|---|---|---|---|
| P1 | Sales | 20 | 6 | 1 | 6 | -2 | 2 | **33** |
| P2 | Project Development | 12 | 14 | 1 | 3 | -6 | 2 | **26** |

**Employee of the Year: P1 (Sales)**
