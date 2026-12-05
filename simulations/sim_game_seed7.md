# Simulated 2-player game (seed 7, rules v0.1)

## Setup

- **P1** is offered *Standard Development* / *Sales* and keeps **Sales**.
- **P2** is offered *Project Development* / *Consulting* and keeps **Project Development**.
- Awards this year: Customizing Artist, Full Coverage, Pure Standard
- P1 starting hand: Sales Rep [Sales, –, cost 2] / Control System Link [🔌, ship 2, ★2]; Project Developer [Project Dev, 🔌, cost 2] / Fault Management [📱🔌, ship 2, ★2]; Support Agent [Support, –, cost 1] / Gas Module [🔥, ship 2, ★3]; Gantt Artist [Project Manager, –, cost 4] / 3D View [🗺, ship 2, ★2]; Junior Developer [Standard Dev, 📱, cost 1] / House Connection Process [📊🗺, ship 2, ★2]
- P2 starting hand: Senior Developer [Standard Dev, 📊🗺, cost 3] / Fibre Module [📡, ship 2, ★3]; Support Agent [Support, –, cost 1] / Regulatory Report [📊, ship 1, ★2]; Senior Consultant [Consultant, 📱🗺, cost 3] / Plotting in A0 [🗺, ship 0, ★1]; Senior Developer [Standard Dev, 🔌🗺, cost 3] / Tablet Mode [📱, ship 0, ★0]; Script Wizard [Project Dev, 📊📱🔌🗺, cost 2] / CSV Import Wizard [🔌, ship 1, ★1]

## Q1 — Budget Approval / Q1 — Budgetfreigabe

*Quarter rule:* Each player draws 2 cards.
*Event:* **Merge Conflict** — At the Review: if 2+ players shipped this quarter, each of them takes 1 🎫.

  - P1 draws 2 (budget approval).
  - P2 draws 2 (budget approval).

*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★6); Regional Water Supplier (💧+🗺📱, ★3); Regional Gas Network (🔥+🗺🔌, ★3); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺📊📱, ★6)

- **P1 hires** Junior Developer [Standard Dev, 📱] (cost 1).
  - P1 pays 1 card(s) for hiring: Contract Management.
- **P2 hires** Senior Developer [Standard Dev, 🔌🗺] (cost 3).
  - P2 pays 3 card(s) for hiring: Dark Mode for Maps, Plotting in A0, Regulatory Report.
- **P1 ships** Fault Management [📱🔌, ★2] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Control System Link, 3D View.
- **P2 ships** Fibre Module [📡, ★3] with Senior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: CSV Import Wizard, Topology Check.
- **P1 books hours**.
  - P1 draws 2 (booked hours).
- **P2 books hours** (billable: Project Development (role card)).
  - P2 draws 3 (booked hours).
- **P1 hires** Junior Developer [Standard Dev, 🔌] (cost 1).
  - P1 pays 1 card(s) for hiring: Work Orders.
- **P2 hires** GIS Apprentice [Project Dev, 🗺] (cost 1).
  - P2 pays 1 card(s) for hiring: 5G Rollout.

**Review**
- Service Release: Fault Management, Fibre Module
  - P1 takes 1 🎫 (merge conflict) → 1 🎫.
  - P2 takes 1 🎫 (merge conflict) → 1 🎫.
- **P1**: hand 2, 🎫 1, ★tokens 0 | team: *Sales (role card)*, Junior Developer, Junior Developer | repo: Fault Management | contracts: –
- **P2**: hand 1, 🎫 1, ★tokens 0 | team: *Project Development (role card)*, Senior Developer, GIS Apprentice | repo: Fibre Module | contracts: –

## Q2 — Trade Fair Season / Q2 — Messezeit

*Quarter rule:* Reveal 1 extra contract into the market this quarter.
*Event:* **Meeting That Could Have Been an Email** — Each player exhausts 1 employee.

  - P1 exhausts Sales (role card) (meeting).
  - P2 exhausts Project Development (role card) (meeting).

*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★6); Regional Water Supplier (💧+🗺📱, ★3); Regional Gas Network (🔥+🗺🔌, ★3); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺📊📱, ★6); Telecom Giant (📡+🗺🔌🔌📱, ★7)

- **P2 books hours** (billable: GIS Apprentice).
  - P2 draws 3 (booked hours).
- **P1 ships** Database Upgrade [🔌 🧬, ★2] with Junior Developer (cost 1) → pending.
  - P1 pays 1 card(s) for shipping: Gas Module.
- **P2 ships** Gas Module [🔥, ★3] with Senior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Damage Report, REST API.
- **P1 books hours**.
  - P1 draws 2 (booked hours).
- **P2 books hours**.
  - P2 draws 2 (booked hours).
- **P1 sells** Regional Water Supplier (💧 + 🗺📱, ★3) as **presale (sideways)**; uses: product only.
- **P2 books hours**.
  - P2 draws 2 (booked hours).
- **P1 sells** Regional Gas Network (🔥 + 🗺🔌, ★3) as **presale (sideways)**; uses: product only.

**Review**
- Service Release: Database Upgrade, Gas Module — **data-model upgrade!**
  - P1 takes 1 🎫 (data-model migration scripts) → 2 🎫.
  - P1's presold Regional Gas Network goes live.
  - P1 draws 2 (presale activated).
  - P1 draws 1 (maintenance).
- **P1**: hand 5, 🎫 2, ★tokens 0 | team: *Sales (role card)*, Junior Developer, Junior Developer | repo: Fault Management, Database Upgrade | contracts: Regional Water Supplier (sideways), Regional Gas Network
- **P2**: hand 5, 🎫 1, ★tokens 0 | team: *Project Development (role card)*, Senior Developer, GIS Apprentice | repo: Fibre Module, Gas Module | contracts: –

## Q3 — Summer Holidays / Q3 — Sommerurlaub

*Quarter rule:* Each player exhausts 1 employee (on vacation).
*Event:* **Excavator Finds the Cable** — The map was 2 m off. Each player with a 🗺 contract discards 1 card or takes 1 🎫.

  - P1 exhausts Sales (role card) (summer holidays).
  - P2 exhausts Project Development (role card) (summer holidays).
  - P1 pays 1 card(s) for excavator: Network Tracing.

*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★6); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺📊📱, ★6); Telecom Giant (📡+🗺🔌🔌📱, ★7); Municipal Utility Schilda (⚡🔥💧+🗺📊, ★4)

- **P1 sells** Telecom Giant (📡 + 🗺🔌🔌📱, ★7) as **license deal**; uses: product only.
  - P1 pays 2 card(s) for public tender: Coordinate Transformation, Offline Mode.
  - P1 draws 4 (license fee + project payout).
- **P2 ships** ERP Interface [🔌, ★2] with Senior Developer (cost 1) → pending.
  - P2 pays 1 card(s) for shipping: Schematic Plans.
- **P1 ships** Water/Wastewater Module [💧, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Cost Center Accounting, Offline Sync (mostly works).
- **P2 books hours** (billable: GIS Apprentice).
  - P2 draws 3 (booked hours).
- **P1 ships** District Heating Module [♨, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Web Map Viewer, GPS Survey.
- **P2 books hours**.
  - P2 draws 2 (booked hours).
- **P1 books hours**.
  - P1 draws 2 (booked hours).
- **P2 books hours**.
  - P2 draws 2 (booked hours).

**Review**
- Service Release: Water/Wastewater Module, District Heating Module, ERP Interface
  - P1's presold Regional Water Supplier goes live.
  - P1 draws 2 (presale activated).
  - P1 draws 4 (maintenance).
  - P1 pays 1 card(s) for hand limit: Single Sign-On.
  - P2 pays 3 card(s) for hand limit: Excel Export, Push Notifications, Line Information Portal.
- **P1**: hand 7, 🎫 2, ★tokens 0 | team: *Sales (role card)*, Junior Developer, Junior Developer | repo: Fault Management, Database Upgrade, Water/Wastewater Module, District Heating Module | contracts: Regional Water Supplier, Regional Gas Network, Telecom Giant
- **P2**: hand 7, 🎫 1, ★tokens 0 | team: *Project Development (role card)*, Senior Developer, GIS Apprentice | repo: Fibre Module, Gas Module, ERP Interface | contracts: –

## Q4 — Year-End Rally / Q4 — Jahresendrallye

*Quarter rule:* Project payout +1 per 🔧. Each 🔧 placed this quarter also gives its placer 1 🎫 (go-live on Dec 23).
*Event:* **Dead Zone** — This quarter, 📱 in the product doesn't count, unless 'Offline Mode' is released.


*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★6); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺📊📱, ★6); Municipal Utility Schilda (⚡🔥💧+🗺📊, ★4); Telecom Group (📡+🗺📊🔌📱, ★7)

- **P2 sells** Telecom Group (📡 + 🗺📊🔌📱, ★7) as **custom deal**; uses: Project Development (role card).
  - P2 pays 2 card(s) for public tender: Billing Interface, Fibre Module.
  - places 1 🔧.
  - P2 draws 8 (license fee + project payout).
  - P2 draws 1 (Project Development role).
  - P2 takes 1 🎫 (Q4 go-live on Dec 23) → 2 🎫.
- **P1 ships** Field App [📱, ★2] with Junior Developer (cost 1) → pending.
  - P1 pays 1 card(s) for shipping: AI-Powered (it's an if).
- **P2 sells** Municipal Utility Schilda (⚡🔥💧 + 🗺📊, ★4) as **custom deal**; uses: GIS Apprentice.
  - places 1 🔧.
  - P2 draws 5 (license fee + project payout).
  - P2 draws 1 (Project Development role).
  - P2 takes 1 🎫 (Q4 go-live on Dec 23) → 3 🎫.
- **P1 ships** Water/Wastewater Module [💧, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Webhook, Digitizing Paper Plans from 1973.
- **P2 ships** Cloud Edition [🔌 🧬, ★4] with Senior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Shapefile via Email, Reporting Dashboard.
- **P1 books hours**.
  - *(main deck reshuffled)*
  - P1 draws 2 (booked hours).
- **P2 books hours**.
  - P2 draws 2 (booked hours).
- **P1 books hours**.
  - P1 draws 2 (booked hours).

**Review**
- Service Release: Field App, Water/Wastewater Module, Cloud Edition — **data-model upgrade!**
  - P1 takes 1 🎫 (data-model migration scripts) → 3 🎫.
  - P2 migration: 4 unit(s).
  - P2 pays 4 card(s) for migration: Layer Manager, Photo Documentation, Inspection Checklists, Barcode Scanner.
  - P2 takes 1 🎫 (data-model migration scripts) → 4 🎫.
  - P1 draws 4 (maintenance).
  - P2 draws 3 (maintenance).
  - P1 pays 3 card(s) for hand limit: Schematic Plans, Dark Mode for Maps, REST API.
  - P2 pays 11 card(s) for hand limit: Interface to the Other System, 3D View, Excel Import, Maintenance Planning, Mass Data Import, Network Tracing, 5G Rollout, Web Map Viewer, Customer Portal, Construction Site Management, Standard Exchange Format.
- **P1**: hand 7, 🎫 3, ★tokens 0 | team: *Sales (role card)*, Junior Developer, Junior Developer | repo: Fault Management, Database Upgrade, Water/Wastewater Module, District Heating Module, Field App, Water/Wastewater Module | contracts: Regional Water Supplier, Regional Gas Network, Telecom Giant
- **P2**: hand 7, 🎫 4, ★tokens 0 | team: *Project Development (role card)*, Senior Developer, GIS Apprentice | repo: Fibre Module, Gas Module, ERP Interface, Cloud Edition | contracts: Telecom Group 🔧, Municipal Utility Schilda 🔧

## Year-end close / Jahresabschluss

- Award **Customizing Artist** (Most 🔧 on your contracts.): {'P1': 0, 'P2': 2} → P2
- Award **Full Coverage** (Contracts in the most different sectors.): {'P1': 3, 'P2': 4} → P2
- Award **Pure Standard** (Most contracts without 🔧.): {'P1': 3, 'P2': 0} → P1

| Player | Role | Contracts | Repo features | ★ tokens | Awards | 🎫 | **Total** | Cards in hand |
|---|---|---|---|---|---|---|---|---|
| P1 | Sales | 13 | 15 | 0 | 4 | -3 | **29** | 7 |
| P2 | Project Development | 11 | 12 | 0 | 8 | -4 | **27** | 7 |

**Employee of the Year: P1 (Sales)**
