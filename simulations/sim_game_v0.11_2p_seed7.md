# Simulated 2-player game (seed 7, rules v0.11)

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
  - P2 pays 2 card(s) for hiring: Plotting in A0, Route Planning.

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
  - P1 pays 2 card(s) for shipping: Gas Module, GPS Survey.
- **P2 ships** Fibre Module [📡, ★3] with Junior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: REST API, Offline Mode.
- **P1 books hours** (billable: Project Developer).
  - P1 draws 2 (booked hours).
- **P2 hires** Support Agent [Support, –] (cost 0).
- **P1 books hours**.
  - P1 draws 1 (booked hours).
  - free action (once per quarter):
- **P2 closes** 1 🎫 with Support Agent → 1 🎫.
- **P2 books hours**.
  - P2 draws 1 (booked hours).

**Review**
- Service Release: Fault Management, Fibre Module
  - P2 migration: 3 unit(s).
  - P2 pays 3 card(s) for migration: Schematic Plans, Web Map Viewer, Network Tracing.
  - P2 draws 2 (maintenance).
  - P2 pays 3 card(s) for hand limit: ERP Interface, Line Information Portal, Billing Interface.
- **P1**: hand 3, 🎫 0, ★tokens 0 | team: *Consulting (role card)*, Junior Developer, Project Developer | repo: Gas Module, Fault Management | contracts: –
- **P2**: hand 7, 🎫 1, ★tokens 1 | team: *Project Development (role card)*, Junior Developer, Script Wizard, Support Agent | repo: Fibre Module | contracts: Regional Water Supplier, Gas & Heat Cooperative 🔧 🔧 🔧

## Q3 — Summer Holidays / Q3 — Sommerurlaub

*Quarter rule:* Each player exhausts 1 employee (on vacation).
*Event:* **Ticket System Migration** — Each player with 3+ 🎫 removes 1. (Lost in migration.)

  - P1 exhausts Consulting (role card) (summer holidays).
  - P2 exhausts Support Agent (summer holidays).

*Market:* National Power Grid Operator (⚡+🔌🔌📱📱, ★7); Regional Gas Network (🔥+🗺🔌, ★4); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺🗺📊📱, ★7); Telecom Group (📡+🗺📊📊🔌📱, ★8)

- **P1 sells** Regional Gas Network (🔥 + 🗺🔌, ★4) as **license deal**; uses: product only.
  - P1 draws 2 (license fee + project payout).
- **P2 sells** Telecom Group (📡 + 🗺📊📊🔌📱, ★8) as **custom deal**; uses: Project Development (role card).
  - P2 pays 2 card(s) for public tender: Coordinate Transformation, District Heating Module.
  - places 1 🔧.
  - P2 draws 7 (license fee + project payout).
- **P1 ships** Gas Module [🔥, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Push Notifications, Cost Center Accounting.
- **P2 ships** District Heating Module [♨, ★3] with Junior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Excel Export, Webhook.
- **P1 books hours** (billable: Project Developer).
  - P1 draws 2 (booked hours).
- **P2 books hours** (billable: Script Wizard).
  - P2 draws 2 (booked hours).
- **P1 books hours**.
  - P1 draws 1 (booked hours).
- **P2 hires** Working Student [Standard Dev, 📱] (cost 0).

**Review**
- Service Release: Gas Module (duplicate, 1★), District Heating Module
  - P2 migration: 4 unit(s).
  - P2 pays 4 card(s) for migration: Database Upgrade, Single Sign-On, Map Services (WMS/WFS), Interface to the Interface.
  - P1 draws 1 (maintenance).
  - P2 draws 4 (maintenance).
  - P2 pays 3 card(s) for hand limit: Mass Data Import, Maintenance Planning, Augmented Reality (demo only).
- **P1**: hand 6, 🎫 0, ★tokens 0 | team: *Consulting (role card)*, Junior Developer, Project Developer | repo: Gas Module, Fault Management, Gas Module | contracts: Regional Gas Network
- **P2**: hand 7, 🎫 1, ★tokens 1 | team: *Project Development (role card)*, Junior Developer, Script Wizard, Support Agent, Working Student | repo: Fibre Module, District Heating Module | contracts: Regional Water Supplier, Gas & Heat Cooperative 🔧 🔧 🔧, Telecom Group 🔧

## Q4 — Year-End Rally / Q4 — Jahresendrallye

*Quarter rule:* Project payout +1 per 🔧. Each 🔧 placed this quarter also gives its placer 1 🎫 (go-live on Dec 23). Migration this quarter can only be paid in 🎫. Reveal 2 extra contracts into the market.
*Event:* **Wiki Reorganization** — Nobody finds anything. Each player discards 1 card.

  - P1 pays 1 card(s) for wiki reorganization: Shapefile via Email.
  - P2 pays 1 card(s) for wiki reorganization: Customer Portal.

*Market:* National Power Grid Operator (⚡+🔌🔌📱📱, ★7); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺🗺📊📱, ★7); Wastewater Association Oberland (💧+🗺📊, ★4, from Q5); Municipal Utility Schilda (⚡🔥💧+🗺📊📊, ★5); Wastewater Association Mittelland (💧+🗺📊, ★4, from Q5); Radio Tower Operator (📡+🗺🔌📱📱, ★5)

- **P1 sells** Municipal Utility Oberunterdorf (⚡🔥💧♨ + 🗺🗺📊📱, ★7) as **license deal**; uses: Consulting (role card).
  - P1 draws 3 (license fee + project payout).
  - free action (once per quarter):
- **P2 closes** 1 🎫 with Support Agent → 0 🎫.
- **P2 sells** National Power Grid Operator (⚡ + 🔌🔌📱📱, ★7) as **custom deal**; uses: Project Development (role card), Script Wizard.
  - places 2 🔧.
  - *(main deck reshuffled)*
  - P2 draws 12 (license fee + project payout).
  - P2 takes 1 🎫 (Script Wizard) → 1 🎫.
  - P2 takes 2 🎫 (Q4 go-live on Dec 23) → 3 🎫.
- **P1 ships** Construction Site Management [📱📊, ★2] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Inspection Checklists, Offline Sync (mostly works).
- **P2 ships** Fibre Module [📡, ★3] with Junior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Shapefile via Email, Photo Documentation.
- **P1 books hours** (billable: Project Developer).
  - P1 draws 2 (booked hours).
  - Working Student leaves (semester ends).
  - P2 pays 1 card(s) for standardizing: Barcode Scanner.
- **P2 standardizes** 1 🔧 on National Power Grid Operator with Working Student: +1★.
- **P1 books hours**.
  - P1 draws 1 (booked hours).
- **P2 hires** Working Student [Standard Dev, 🗺] (cost 0).

**Review**
- Service Release: Construction Site Management, Fibre Module (duplicate, 1★)
  - P2 migration: 6 unit(s).
  - P2 takes 6 🎫 (migration) → 9 🎫.
  - P1 draws 3 (maintenance).
  - P2 draws 6 (maintenance).
  - P1 pays 4 card(s) for hand limit: Excel Export, REST API, Tablet Mode, Route Planning.
  - **Escalation:** P2 has 9 🎫 → only 3 actions next quarter.
  - P2 pays 12 card(s) for hand limit: Dark Mode for Maps, Reporting Dashboard, Schematic Plans, Layer Manager, Interface to the Other System, Webhook, Database Upgrade, Customer Portal, Billing Interface, Smart Grid, Map Services (WMS/WFS), Work Orders.
- **P1**: hand 7, 🎫 0, ★tokens 0 | team: *Consulting (role card)*, Junior Developer, Project Developer | repo: Gas Module, Fault Management, Gas Module, Construction Site Management | contracts: Regional Gas Network, Municipal Utility Oberunterdorf
- **P2**: hand 7, 🎫 9, ★tokens 2 | team: *Project Development (role card)*, Junior Developer, Script Wizard, Support Agent, Working Student | repo: Fibre Module, District Heating Module, Fibre Module | contracts: Regional Water Supplier, Gas & Heat Cooperative 🔧 🔧 🔧, Telecom Group 🔧, National Power Grid Operator 🔧

## Year-end close / Jahresabschluss

- Award **Team Player** (Most employees.): {'P1': 2, 'P2': 4} → P2
- Award **Ticket Hero** (Fewest 🎫.): {'P1': 0, 'P2': -9} → P1
- Award **Pure Standard** (Most contracts without 🔧.): {'P1': 2, 'P2': 1} → P1

| Player | Role | Contracts | Repo features | ★ tokens | Awards | 🎫 | Hand (1★ per 3 cards) | **Total** |
|---|---|---|---|---|---|---|---|---|
| P1 | Consulting | 11 | 8 | 0 | 6 | 0 | 2 | **27** |
| P2 | Project Development | 24 | 7 | 2 | 3 | -9 | 2 | **29** |

**Employee of the Year: P2 (Project Development)**
