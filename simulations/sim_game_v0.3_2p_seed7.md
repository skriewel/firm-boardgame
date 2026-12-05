# Simulated 2-player game (seed 7, rules v0.3)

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
- **P1 books hours**.
  - P1 draws 1 (booked hours).
- **P2 hires** App Developer [Standard Dev, 📱] (cost 2).
  - P2 pays 2 card(s) for hiring: Regulatory Report, GPS Survey.
  - P1 pays 1 card(s) for standardizing: District Heating Module.
- **P1 standardizes** 1 🔧 on Municipal Utility Schilda with Junior Developer: +1★.
- **P2 ships** Gas Module [🔥, ★3] with App Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Database Upgrade, Billing Interface.
- **P1 books hours**.
  - P1 draws 1 (booked hours).

**Review**
- Service Release: Fibre Module, Gas Module
  - P1's presold Municipal Utility Schilda goes live.
  - P1 draws 2 (presale activated).
  - P1 draws 1 (maintenance).
  - P2 draws 1 (maintenance).
- **P1**: hand 4, 🎫 0, ★tokens 1 | team: *Sales (role card)*, Junior Developer, Project Developer | repo: Fault Management | contracts: Municipal Utility Schilda
- **P2**: hand 1, 🎫 0, ★tokens 1 | team: *Project Development (role card)*, Junior Developer, Script Wizard, App Developer | repo: Fibre Module, Gas Module | contracts: Regional Water Supplier

## Q3 — Summer Holidays / Q3 — Sommerurlaub

*Quarter rule:* Each player exhausts 1 employee (on vacation).
*Event:* **Excavator Finds the Cable** — The map was 2 m off. Each player with a 🗺 contract discards 1 card or takes 1 🎫.

  - P1 exhausts Sales (role card) (summer holidays).
  - P2 exhausts Project Development (role card) (summer holidays).
  - P1 pays 1 card(s) for excavator: ERP Interface.
  - P2 takes 1 🎫 (excavator) → 1 🎫.

*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Regional Gas Network (🔥+🗺🔌, ★4); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺📊📱, ★7); Telecom Giant (📡+🗺🔌🔌📱, ★8)

- **P1 sells** Regional Gas Network (🔥 + 🗺🔌, ★4) as **license deal**; uses: product only.
  - P1 draws 2 (license fee + project payout).
- **P2 books hours** (billable: Script Wizard).
  - P2 draws 2 (booked hours).
- **P1 ships** Line Information Portal [🗺📱, ★2] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Schematic Plans, Network Tracing.
- **P2 books hours**.
  - P2 draws 1 (booked hours).
- **P1 books hours** (billable: Project Developer).
  - P1 draws 2 (booked hours).
- **P2 ships** Gas Module [🔥, ★3] with App Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Cost Center Accounting, Offline Sync (mostly works).
- **P1 hires** GIS Apprentice [Project Dev, 🗺] (cost 1).
  - P1 pays 1 card(s) for hiring: Web Map Viewer.
- **P2 books hours**.
  - P2 draws 1 (booked hours).

**Review**
- Service Release: Line Information Portal, Gas Module
  - P1 draws 2 (maintenance).
  - P2 draws 1 (maintenance).
- **P1**: hand 4, 🎫 0, ★tokens 1 | team: *Sales (role card)*, Junior Developer, Project Developer, GIS Apprentice | repo: Fault Management, Line Information Portal | contracts: Municipal Utility Schilda, Regional Gas Network
- **P2**: hand 3, 🎫 1, ★tokens 1 | team: *Project Development (role card)*, Junior Developer, Script Wizard, App Developer | repo: Fibre Module, Gas Module, Gas Module | contracts: Regional Water Supplier

## Q4 — Year-End Rally / Q4 — Jahresendrallye

*Quarter rule:* Project payout +1 per 🔧. Each 🔧 placed this quarter also gives its placer 1 🎫 (go-live on Dec 23). Migration this quarter can only be paid in 🎫. Reveal 2 extra contracts into the market.
*Event:* **Dead Zone** — This quarter, 📱 in the product doesn't count, unless 'Offline Mode' is released.


*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺📊📱, ★7); Telecom Giant (📡+🗺🔌🔌📱, ★8); Telecom Group (📡+🗺📊🔌📱, ★8); Fibre Cooperative (📡+🗺, ★3); County Fibre Rollout (📡+🗺📊, ★4)

- **P2 sells** Telecom Giant (📡 + 🗺🔌🔌📱, ★8) as **custom deal**; uses: Project Development (role card), Script Wizard.
  - P2 pays 2 card(s) for public tender: Fibre Module, Coordinate Transformation.
  - places 2 🔧.
  - P2 draws 12 (license fee + project payout).
  - P2 draws 2 (Project Development role).
  - P2 takes 1 🎫 (Script Wizard) → 2 🎫.
  - P2 takes 2 🎫 (Q4 go-live on Dec 23) → 4 🎫.
- **P1 sells** County Fibre Rollout (📡 + 🗺📊, ★4) as **license deal**; uses: product only.
  - P1 draws 2 (license fee + project payout).
- **P2 sells** Fibre Cooperative (📡 + 🗺, ★3) as **license deal**; uses: product only.
  - P2 draws 1 (license fee + project payout).
- **P1 ships** Augmented Reality (demo only) [📱, ★2] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Push Notifications, Customer Portal.
- **P2 ships** Field App [📱, ★2] with App Developer (cost 0) → pending.
- **P1 books hours** (billable: Project Developer).
  - P1 draws 2 (booked hours).
- **P2 ships** District Heating Module [♨, ★3] with Junior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Excel Export, Shapefile via Email.
- **P1 books hours** (billable: GIS Apprentice).
  - P1 draws 2 (booked hours).

**Review**
- Service Release: Augmented Reality (demo only), Field App, District Heating Module
  - P2 migration: 2 unit(s).
  - P2 takes 2 🎫 (migration) → 6 🎫.
  - P1 draws 3 (maintenance).
  - *(main deck reshuffled)*
  - P2 draws 4 (maintenance).
  - P1 pays 3 card(s) for hand limit: Reporting Dashboard, Photo Documentation, Layer Manager.
  - **Escalation:** P2 has 6 🎫 → only 3 actions next quarter.
  - P2 pays 9 card(s) for hand limit: Contract Management, Mass Data Import, Webhook, Barcode Scanner, Maintenance Planning, Single Sign-On, AI-Powered (it's an if), Construction Site Management, Smart Grid.
- **P1**: hand 7, 🎫 0, ★tokens 1 | team: *Sales (role card)*, Junior Developer, Project Developer, GIS Apprentice | repo: Fault Management, Line Information Portal, Augmented Reality (demo only) | contracts: Municipal Utility Schilda, Regional Gas Network, County Fibre Rollout
- **P2**: hand 7, 🎫 6, ★tokens 1 | team: *Project Development (role card)*, Junior Developer, Script Wizard, App Developer | repo: Fibre Module, Gas Module, Gas Module, Field App, District Heating Module | contracts: Regional Water Supplier, Telecom Giant 🔧 🔧, Fibre Cooperative

## Year-end close / Jahresabschluss

- Award **Customizing Artist** (Most 🔧 on your contracts.): {'P1': 0, 'P2': 2} → P2
- Award **Full Coverage** (Contracts in the most different sectors.): {'P1': 4, 'P2': 2} → P1
- Award **Pure Standard** (Most contracts without 🔧.): {'P1': 3, 'P2': 2} → P1

| Player | Role | Contracts | Repo features | ★ tokens | Awards | 🎫 | Hand (1★ per 3 cards) | **Total** |
|---|---|---|---|---|---|---|---|---|
| P1 | Sales | 13 | 6 | 1 | 6 | 0 | 2 | **28** |
| P2 | Project Development | 15 | 12 | 1 | 3 | -6 | 2 | **27** |

**Employee of the Year: P1 (Sales)**
