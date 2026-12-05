# Simulated 3-player game (seed 7, rules v0.3)

## Setup

- **P1** is offered *Standard Development* / *Sales* and keeps **Sales**.
- **P2** is offered *Project Development* / *Consulting* and keeps **Project Development**.
- **P3** is offered *Project Management* / *Support* and keeps **Support**.
- Awards this year: Customizing Artist, Full Coverage, Pure Standard
- P1 starting hand: Sales Rep [Sales, –, cost 2] / Control System Link [🔌, ship 2, ★2]; Project Developer [Project Dev, 🔌, cost 2] / Fault Management [📱🔌, ship 2, ★2]; Support Agent [Support, –, cost 0] / Gas Module [🔥, ship 2, ★3]; Gantt Artist [Project Manager, –, cost 3] / 3D View [🗺, ship 2, ★2]; Junior Developer [Standard Dev, 📱, cost 1] / House Connection Process [📊🗺, ship 2, ★2]
- P2 starting hand: Senior Developer [Standard Dev, 📊🗺, cost 3] / Fibre Module [📡, ship 2, ★3]; Support Agent [Support, –, cost 0] / Regulatory Report [📊, ship 1, ★2]; Senior Consultant [Consultant, 📱🗺, cost 3] / Plotting in A0 [🗺, ship 0, ★1]; Senior Developer [Standard Dev, 🔌🗺, cost 3] / Tablet Mode [📱, ship 0, ★0]; Script Wizard [Project Dev, 📊📱🔌🗺, cost 2] / CSV Import Wizard [🔌, ship 1, ★1]
- P3 starting hand: Industry Expert [Consultant, 📊📱🗺, cost 4] / Contract Management [📊, ship 1, ★1]; Project Manager [Project Manager, –, cost 2] / Work Orders [📱📊, ship 2, ★2]; Senior Consultant [Consultant, 📊🗺, cost 3] / Dark Mode for Maps [🗺, ship 0, ★0]; App Developer [Standard Dev, 📱, cost 2] / Topology Check [🗺 🧬, ship 2, ★3]; Junior Developer [Standard Dev, 🔌, cost 1] / Workflow Engine [📊, ship 2, ★2]

## Q1 — Budget Approval / Q1 — Budgetfreigabe

*Quarter rule:* Each player draws 2 cards.
*Event:* **Merge Conflict** — At the Review: if 2+ players shipped this quarter, each of them takes 1 🎫.

  - P1 draws 2 (budget approval).
  - P2 draws 2 (budget approval).
  - P3 draws 2 (budget approval).

*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Regional Water Supplier (💧+🗺📱, ★4); Regional Gas Network (🔥+🗺🔌, ★4); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺📊📱, ★7); Telecom Giant (📡+🗺🔌🔌📱, ★8)

- **P1 hires** Junior Developer [Standard Dev, 📱] (cost 1).
  - P1 pays 1 card(s) for hiring: 3D View.
- **P2 sells** Regional Water Supplier (💧 + 🗺📱, ★4) as **custom deal**; uses: Project Development (role card).
  - places 1 🔧.
  - P2 draws 4 (license fee + project payout).
  - P2 draws 1 (Project Development role).
- **P3 hires** Junior Developer [Standard Dev, 🔌] (cost 1).
  - P3 pays 1 card(s) for hiring: REST API.
- **P1 ships** Fault Management [📱🔌, ★2] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Control System Link, Database Upgrade.
- **P2 hires** Senior Developer [Standard Dev, 📊📱] (cost 3).
  - P2 pays 3 card(s) for hiring: Tablet Mode, Route Planning, CSV Import Wizard.
- **P3 hires** Project Developer [Project Dev, 🗺] (cost 2).
  - P3 pays 2 card(s) for hiring: Dark Mode for Maps, Contract Management.
- **P1 books hours**.
  - P1 draws 1 (booked hours).
- **P2 ships** Gas Module [🔥, ★3] with Senior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Regulatory Report, 5G Rollout.
- **P3 books hours** (billable: Project Developer).
  - P3 draws 2 (booked hours).

**Review**
- Service Release: Fault Management, Gas Module
  - P2 migration: 1 unit(s).
  - P2 pays 1 card(s) for migration: Plotting in A0.
  - P1 takes 1 🎫 (merge conflict) → 1 🎫.
  - P2 takes 1 🎫 (merge conflict) → 1 🎫.
  - P2 draws 1 (maintenance).
- **P1**: hand 3, 🎫 1, ★tokens 0 | team: *Sales (role card)*, Junior Developer | repo: Fault Management | contracts: –
- **P2**: hand 5, 🎫 1, ★tokens 0 | team: *Project Development (role card)*, Senior Developer | repo: Gas Module | contracts: Regional Water Supplier 🔧
- **P3**: hand 4, 🎫 0, ★tokens 0 | team: *Support (role card)*, Junior Developer, Project Developer | repo: – | contracts: –

## Q2 — Trade Fair Season / Q2 — Messezeit

*Quarter rule:* Reveal 1 extra contract into the market this quarter.
*Event:* **Meeting That Could Have Been an Email** — Each player exhausts 1 employee.

  - P1 exhausts Sales (role card) (meeting).
  - P2 exhausts Project Development (role card) (meeting).
  - P3 exhausts Support (role card) (meeting).

*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Regional Gas Network (🔥+🗺🔌, ★4); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺📊📱, ★7); Telecom Giant (📡+🗺🔌🔌📱, ★8); Municipal Utility Schilda (⚡🔥💧+🗺📊, ★5); Telecom Group (📡+🗺📊🔌📱, ★8)

- **P2 sells** Regional Gas Network (🔥 + 🗺🔌, ★4) as **license deal**; uses: product only.
  - P2 draws 2 (license fee + project payout).
- **P3 sells** Municipal Utility Schilda (⚡🔥💧 + 🗺📊, ★5) as **custom deal**; uses: Project Developer.
  - places 1 🔧.
  - P3 draws 4 (license fee + project payout).
- **P1 sells** Telecom Group (📡 + 🗺📊🔌📱, ★8) as **presale (sideways)**; uses: product only.
  - P1 pays 3 card(s) for public tender: Schematic Plans, Gas Module, Billing Interface.
- **P2 ships** Fibre Module [📡, ★3] with Senior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Offline Sync (mostly works), Network Tracing.
- **P3 ships** ERP Interface [🔌, ★2] with Junior Developer (cost 1) → pending.
  - P3 pays 1 card(s) for shipping: Web Map Viewer.
- **P1 books hours**.
  - P1 draws 1 (booked hours).
- **P2 hires** GIS Apprentice [Project Dev, 🗺] (cost 1).
  - P2 pays 1 card(s) for hiring: GPS Survey.
- **P3 hires** App Developer [Standard Dev, 📱] (cost 2).
  - P3 pays 2 card(s) for hiring: Cost Center Accounting, Work Orders.
- **P1 books hours**.
  - P1 draws 1 (booked hours).

**Review**
- Service Release: Fibre Module, ERP Interface
  - P2 migration: 1 unit(s).
  - P2 takes 1 🎫 (migration) → 2 🎫.
  - P3 migration: 1 unit(s).
  - P3 takes 1 🎫 (migration) → 1 🎫.
  - P1's presold Telecom Group goes live.
  - P1 draws 4 (presale activated).
  - P1 draws 2 (maintenance).
  - P2 draws 2 (maintenance).
  - P3 draws 2 (maintenance).
  - P1 pays 1 card(s) for hand limit: Excel Export.
- **P1**: hand 7, 🎫 1, ★tokens 0 | team: *Sales (role card)*, Junior Developer | repo: Fault Management | contracts: Telecom Group
- **P2**: hand 4, 🎫 2, ★tokens 0 | team: *Project Development (role card)*, Senior Developer, GIS Apprentice | repo: Gas Module, Fibre Module | contracts: Regional Water Supplier 🔧, Regional Gas Network
- **P3**: hand 5, 🎫 1, ★tokens 0 | team: *Support (role card)*, Junior Developer, Project Developer, App Developer | repo: ERP Interface | contracts: Municipal Utility Schilda 🔧

## Q3 — Summer Holidays / Q3 — Sommerurlaub

*Quarter rule:* Each player exhausts 1 employee (on vacation).
*Event:* **Excavator Finds the Cable** — The map was 2 m off. Each player with a 🗺 contract discards 1 card or takes 1 🎫.

  - P1 exhausts Sales (role card) (summer holidays).
  - P2 exhausts Project Development (role card) (summer holidays).
  - P3 exhausts Support (role card) (summer holidays).
  - P1 pays 1 card(s) for excavator: Push Notifications.
  - P2 pays 1 card(s) for excavator: Single Sign-On.
  - P3 pays 1 card(s) for excavator: Map Services (WMS/WFS).

*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺📊📱, ★7); Telecom Giant (📡+🗺🔌🔌📱, ★8); Fibre Cooperative (📡+🗺, ★3); County Fibre Rollout (📡+🗺📊, ★4)

- **P3 sells** Telecom Giant (📡 + 🗺🔌🔌📱, ★8) as **license deal**; uses: product only.
  - P3 pays 3 card(s) for public tender: District Heating Module, Gas Module, Coordinate Transformation.
  - P3 draws 4 (license fee + project payout).
- **P1 sells** County Fibre Rollout (📡 + 🗺📊, ★4) as **license deal**; uses: product only.
  - P1 draws 2 (license fee + project payout).
- **P2 sells** Fibre Cooperative (📡 + 🗺, ★3) as **license deal**; uses: product only.
  - P2 draws 1 (license fee + project payout).
- **P3 ships** Interface to the Interface [🔌🔌, ★2] with Junior Developer (cost 2) → pending.
  - P3 pays 2 card(s) for shipping: Shapefile via Email, AI-Powered (it's an if).
- **P1 sells** Municipal Utility Oberunterdorf (⚡🔥💧♨ + 🗺📊📱, ★7) as **presale (sideways)**; uses: product only.
- **P2 ships** District Heating Module [♨, ★3] with Senior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Customer Portal, Line Information Portal.
- **P3 ships** Field App [📱, ★2] with App Developer (cost 0) → pending.
- **P1 ships** Mobile Data Model [📱 🧬, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Webhook, Mass Data Import.
- **P2 books hours** (billable: GIS Apprentice).
  - P2 draws 2 (booked hours).

**Review**
- Service Release: Mobile Data Model, District Heating Module, Interface to the Interface, Field App — **data-model upgrade!**
  - P1 takes 1 🎫 (data-model migration scripts) → 2 🎫.
  - P2 migration: 2 unit(s).
  - P2 takes 2 🎫 (migration) → 4 🎫.
  - P2 takes 1 🎫 (data-model migration scripts) → 5 🎫.
  - P3 migration: 2 unit(s).
  - P3 takes 2 🎫 (migration) → 3 🎫.
  - P3 takes 1 🎫 (data-model migration scripts) → 4 🎫.
  - P1's presold Municipal Utility Oberunterdorf goes live.
  - P1 draws 3 (presale activated).
  - P1 draws 5 (maintenance).
  - *(main deck reshuffled)*
  - P2 draws 3 (maintenance).
  - P3 draws 5 (maintenance).
  - P1 pays 6 card(s) for hand limit: Inspection Checklists, Reporting Dashboard, Excel Import, Barcode Scanner, Interface to the Other System, Layer Manager.
  - **Escalation:** P2 has 5 🎫 → only 2 actions next quarter.
  - **Escalation:** P3 has 4 🎫 → only 2 actions next quarter.
- **P1**: hand 7, 🎫 2, ★tokens 0 | team: *Sales (role card)*, Junior Developer | repo: Fault Management, Mobile Data Model | contracts: Telecom Group, County Fibre Rollout, Municipal Utility Oberunterdorf
- **P2**: hand 6, 🎫 5, ★tokens 0 | team: *Project Development (role card)*, Senior Developer, GIS Apprentice | repo: Gas Module, Fibre Module, District Heating Module | contracts: Regional Water Supplier 🔧, Regional Gas Network, Fibre Cooperative
- **P3**: hand 6, 🎫 4, ★tokens 0 | team: *Support (role card)*, Junior Developer, Project Developer, App Developer | repo: ERP Interface, Interface to the Interface, Field App | contracts: Municipal Utility Schilda 🔧, Telecom Giant

## Q4 — Year-End Rally / Q4 — Jahresendrallye

*Quarter rule:* Project payout +1 per 🔧. Each 🔧 placed this quarter also gives its placer 1 🎫 (go-live on Dec 23). Migration this quarter can only be paid in 🎫. Reveal 2 extra contracts into the market.
*Event:* **Dead Zone** — This quarter, 📱 in the product doesn't count, unless 'Offline Mode' is released.


*Market:* National Power Grid Operator (⚡+🔌🔌🔌📱, ★7); Fibre Startup 'GlasFix' (📡+🗺📱, ★6); Water & Wastewater Board (💧+🗺📊📱, ★5, from Q5); County Consortium (⚡💧📡+🗺📊, ★6, from Q5); Wastewater Association Unterland (💧+🗺📱, ★4, from Q5); Municipal Utility Bad Irgendwo (🔥💧+🗺, ★3); Fibre Startup 'Lichtgeschwindigkeit' (📡+🗺🔌📱, ★5)

- **P1 sells** Municipal Utility Bad Irgendwo (🔥💧 + 🗺, ★3) as **license deal**; uses: product only.
  - P1 draws 1 (license fee + project payout).
  - 'Can't you just quickly…?': +1 🔧 without payout.
- **P2 sells** National Power Grid Operator (⚡ + 🔌🔌🔌📱, ★7) as **custom deal**; uses: Project Development (role card).
  - places 1 🔧.
  - P2 draws 8 (license fee + project payout).
  - P2 draws 1 (Project Development role).
  - P2 takes 1 🎫 (Q4 go-live on Dec 23) → 6 🎫.
- **P3 closes** 2 🎫 with Support (role card) → 2 🎫.
  - Support role: +2★.
- **P1 ships** District Heating Module [♨, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: 3D View, Photo Documentation.
- **P2 ships** GPS Survey [📱🗺, ★2] with Senior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Shapefile via Email, Dark Mode for Maps.
- **P3 ships** Route Planning [📱, ★1] with App Developer (cost 0) → pending.
- **P1 books hours**.
  - P1 draws 1 (booked hours).

**Review**
- Service Release: District Heating Module, GPS Survey, Route Planning
  - P1 migration: 1 unit(s).
  - P1 takes 1 🎫 (migration) → 3 🎫.
  - P2 migration: 3 unit(s).
  - P2 takes 3 🎫 (migration) → 9 🎫.
  - P3 migration: 1 unit(s).
  - P3 takes 1 🎫 (migration) → 3 🎫.
  - P1 draws 6 (maintenance).
  - P2 draws 5 (maintenance).
  - P3 draws 5 (maintenance).
  - P1 pays 5 card(s) for hand limit: Offline Sync (mostly works), Cost Center Accounting, Push Notifications, Work Orders, Maintenance Planning.
  - **Escalation:** P2 has 9 🎫 → only 2 actions next quarter.
  - P2 pays 10 card(s) for hand limit: Tablet Mode, CSV Import Wizard, Plotting in A0, REST API, 5G Rollout, Mass Data Import, Single Sign-On, Network Tracing, Web Map Viewer, Construction Site Management.
  - P3 pays 3 card(s) for hand limit: Schematic Plans, Excel Export, AI-Powered (it's an if).
  - Fibre Startup 'GlasFix' misses its funding deadline and leaves the market.
  - Fibre Startup 'Lichtgeschwindigkeit' misses its funding deadline and leaves the market.
- **P1**: hand 7, 🎫 3, ★tokens 0 | team: *Sales (role card)*, Junior Developer | repo: Fault Management, Mobile Data Model, District Heating Module | contracts: Telecom Group, County Fibre Rollout, Municipal Utility Oberunterdorf, Municipal Utility Bad Irgendwo 🔧
- **P2**: hand 7, 🎫 9, ★tokens 0 | team: *Project Development (role card)*, Senior Developer, GIS Apprentice | repo: Gas Module, Fibre Module, District Heating Module, GPS Survey | contracts: Regional Water Supplier 🔧, Regional Gas Network, Fibre Cooperative, National Power Grid Operator 🔧
- **P3**: hand 7, 🎫 3, ★tokens 2 | team: *Support (role card)*, Junior Developer, Project Developer, App Developer | repo: ERP Interface, Interface to the Interface, Field App, Route Planning | contracts: Municipal Utility Schilda 🔧, Telecom Giant

## Year-end close / Jahresabschluss

- Award **Customizing Artist** (Most 🔧 on your contracts.): {'P1': 1, 'P2': 2, 'P3': 1} → P2
- Award **Full Coverage** (Contracts in the most different sectors.): {'P1': 5, 'P2': 4, 'P3': 4} → P1
- Award **Pure Standard** (Most contracts without 🔧.): {'P1': 3, 'P2': 2, 'P3': 1} → P1

| Player | Role | Contracts | Repo features | ★ tokens | Awards | 🎫 | Hand (1★ per 3 cards) | **Total** |
|---|---|---|---|---|---|---|---|---|
| P1 | Sales | 22 | 6 | 0 | 6 | -3 | 2 | **33** |
| P2 | Project Development | 18 | 11 | 0 | 3 | -9 | 2 | **25** |
| P3 | Support | 13 | 7 | 2 | 0 | -3 | 2 | **21** |

**Employee of the Year: P1 (Sales)**
