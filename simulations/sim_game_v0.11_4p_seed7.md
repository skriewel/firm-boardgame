# Simulated 4-player game (seed 7, rules v0.11)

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

*Market:* National Power Grid Operator (⚡+🔌🔌📱📱, ★7); Regional Water Supplier (💧+🗺📱, ★4); Regional Gas Network (🔥+🗺🔌, ★4); Gas & Heat Cooperative (🔥♨+🗺🗺📊, ★5); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺🗺📊📱, ★7); Telecom Group (📡+🗺📊📊🔌📱, ★8)

- **P1 hires** Junior Developer [Standard Dev, 📱] (cost 1).
  - P1 pays 1 card(s) for hiring: REST API.
- **P2 hires** Script Wizard [Project Dev, 📊📱🔌🗺] (cost 2).
  - P2 pays 2 card(s) for hiring: Tablet Mode, Plotting in A0.
- **P3 hires** Junior Developer [Standard Dev, 🔌] (cost 1).
  - P3 pays 1 card(s) for hiring: Dark Mode for Maps.
- **P4 ships** Billing Interface [🔌📊, ★2] with Standard Development (role card) (cost 1) → pending.
  - P4 pays 1 card(s) for shipping: 5G Rollout.
  - Standard Development role: +0.5★.
- **P1 ships** Gas Module [🔥, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: 3D View, Control System Link.
- **P2 sells** Regional Water Supplier (💧 + 🗺📱, ★4) as **custom deal**; uses: Script Wizard.
  - places 1 🔧.
  - P2 draws 4 (license fee + project payout).
  - P2 takes 1 🎫 (Script Wizard) → 1 🎫.
  - P2 takes 1 🎫 (update during the customer demo) → 2 🎫.
- **P3 hires** Field Service Consultant [Consultant, 📱] (cost 2).
  - P3 pays 2 card(s) for hiring: Contract Management, Work Orders.
- **P4 hires** GIS Apprentice [Project Dev, 🗺] (cost 1).
  - P4 pays 1 card(s) for hiring: Damage Report.
- **P1 hires** Support Agent [Support, –] (cost 0).
- P2: Project Management (role card) readies Script Wizard (free).
- **P2 hires** Senior Developer [Standard Dev, 📊🗺] (cost 3).
  - P2 pays 3 card(s) for hiring: Network Tracing, Offline Sync (mostly works), Coordinate Transformation.
- **P3 books hours** (billable: Field Service Consultant).
  - P3 draws 2 (booked hours).
- **P4 hires** 2nd-Level Support [Support, –] (cost 1).
  - P4 pays 1 card(s) for hiring: Schematic Plans.

**Review**
- Service Release: Gas Module, Billing Interface
  - P2 draws 1 (maintenance).
- **P1**: hand 1, 🎫 0, ★tokens 0 | team: *Sales (role card)*, Junior Developer, Support Agent | repo: Gas Module | contracts: –
- **P2**: hand 5, 🎫 2, ★tokens 0 | team: *Project Management (role card)*, Script Wizard, Senior Developer | repo: – | contracts: Regional Water Supplier 🔧
- **P3**: hand 4, 🎫 0, ★tokens 0 | team: *Support (role card)*, Junior Developer, Field Service Consultant | repo: – | contracts: –
- **P4**: hand 1, 🎫 0, ★tokens 0.5 | team: *Standard Development (role card)*, GIS Apprentice, 2nd-Level Support | repo: Billing Interface | contracts: –

## Q2 — Trade Fair Season / Q2 — Messezeit

*Quarter rule:* Reveal 1 extra contract into the market this quarter.
*Event:* **Month-End Close** — Hours finally booked: each player draws 1 card per 🔧 on their contracts.

  - P2 draws 1 (month-end close).

*Market:* National Power Grid Operator (⚡+🔌🔌📱📱, ★7); Regional Gas Network (🔥+🗺🔌, ★4); Gas & Heat Cooperative (🔥♨+🗺🗺📊, ★5); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺🗺📊📱, ★7); Telecom Group (📡+🗺📊📊🔌📱, ★8); Wastewater Association Oberland (💧+🗺📊, ★4, from Q3); Municipal Utility Schilda (⚡🔥💧+🗺📊📊, ★5)

- **P3 sells** Regional Gas Network (🔥 + 🗺🔌, ★4) as **license deal**; uses: product only.
  - P3 draws 2 (license fee + project payout).
- **P4 sells** Municipal Utility Schilda (⚡🔥💧 + 🗺📊📊, ★5) as **custom deal**; uses: GIS Apprentice.
  - places 1 🔧.
  - P4 draws 4 (license fee + project payout).
- **P1 books hours**.
  - P1 draws 1 (booked hours).
- **P2 ships** GPS Survey [📱🗺, ★2] with Senior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Web Map Viewer, Offline Mode.
- **P3 ships** Cloud Edition [🔌 🧬, ★4] with Junior Developer (cost 2) → pending.
  - P3 pays 2 card(s) for shipping: Push Notifications, Cost Center Accounting.
- **P4 ships** District Heating Module [♨, ★3] with Standard Development (role card) (cost 1) → pending.
  - P4 pays 1 card(s) for shipping: Webhook.
  - Standard Development role: +0.5★.
- **P1 books hours**.
  - P1 draws 1 (booked hours).
- P2: Project Management (role card) readies Senior Developer (free).
- **P2 ships** District Heating Module [♨, ★3] with Senior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Regulatory Report, Map Services (WMS/WFS).
- **P3 books hours** (billable: Field Service Consultant).
  - P3 draws 2 (booked hours).
- **P4 books hours**.
  - P4 draws 1 (booked hours).
- **P1 ships** Mobile Data Model [📱 🧬, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Excel Export, Fault Management.
- P2: Project Management role readies Senior Developer (free, once per quarter).
- **P2 books hours** (billable: Script Wizard).
  - P2 draws 2 (booked hours).

**Review**
- Service Release: Mobile Data Model, GPS Survey, District Heating Module, Cloud Edition, District Heating Module (duplicate, 1★) — **data-model upgrade!**
  - P2 takes 1 🎫 (data-model migration scripts) → 3 🎫.
  - P3 takes 1 🎫 (data-model migration scripts) → 1 🎫.
  - P4 migration: 2 unit(s).
  - P4 pays 1 card(s) for migration: Fibre Module.
  - P4 takes 1 🎫 (migration) → 1 🎫.
  - P4 takes 1 🎫 (data-model migration scripts) → 2 🎫.
  - P2 draws 1 (maintenance).
  - P3 draws 2 (maintenance).
  - P4 draws 1 (maintenance).
- **P1**: hand 0, 🎫 0, ★tokens 0 | team: *Sales (role card)*, Junior Developer, Support Agent | repo: Gas Module, Mobile Data Model | contracts: –
- **P2**: hand 3, 🎫 3, ★tokens 0 | team: *Project Management (role card)*, Script Wizard, Senior Developer | repo: GPS Survey, District Heating Module | contracts: Regional Water Supplier 🔧
- **P3**: hand 7, 🎫 1, ★tokens 0 | team: *Support (role card)*, Junior Developer, Field Service Consultant | repo: Cloud Edition | contracts: Regional Gas Network
- **P4**: hand 4, 🎫 2, ★tokens 1.0 | team: *Standard Development (role card)*, GIS Apprentice, 2nd-Level Support | repo: Billing Interface, District Heating Module | contracts: Municipal Utility Schilda 🔧

## Q3 — Summer Holidays / Q3 — Sommerurlaub

*Quarter rule:* Each player exhausts 1 employee (on vacation).
*Event:* **Ticket System Migration** — Each player with 3+ 🎫 removes 1. (Lost in migration.)

  - P1 exhausts Sales (role card) (summer holidays).
  - P2 exhausts Project Management (role card) (summer holidays).
  - P3 exhausts Support (role card) (summer holidays).
  - P4 exhausts 2nd-Level Support (summer holidays).
  - P2: 1 🎫 lost in migration → 2.

*Market:* National Power Grid Operator (⚡+🔌🔌📱📱, ★7); Gas & Heat Cooperative (🔥♨+🗺🗺📊, ★5); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺🗺📊📱, ★7); Telecom Group (📡+🗺📊📊🔌📱, ★8); Wastewater Association Oberland (💧+🗺📊, ★4); Wastewater Association Mittelland (💧+🗺📊, ★4, from Q4)

- **P1 sells** National Power Grid Operator (⚡ + 🔌🔌📱📱, ★7) as **license deal**; uses: product only.
  - P1 draws 4 (license fee + project payout).
- **P2 sells** Municipal Utility Oberunterdorf (⚡🔥💧♨ + 🗺🗺📊📱, ★7) as **license deal**; uses: product only.
  - P2 draws 3 (license fee + project payout).
- **P3 sells** Gas & Heat Cooperative (🔥♨ + 🗺🗺📊, ★5) as **license deal**; uses: product only.
  - P3 draws 2 (license fee + project payout).
- **P4 sells** Wastewater Association Oberland (💧 + 🗺📊, ★4) as **license deal**; uses: product only.
  - P4 draws 2 (license fee + project payout).
- **P1 hires** Script Wizard [Project Dev, 📊📱🔌🗺] (cost 2).
  - P1 pays 2 card(s) for hiring: Mass Data Import, Augmented Reality (demo only).
- **P2 ships** District Heating Module [♨, ★3] with Senior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Inspection Checklists, Layer Manager.
- **P3 ships** Gas Module [🔥, ★3] with Junior Developer (cost 2) → pending.
  - P3 pays 2 card(s) for shipping: Shapefile via Email, Reporting Dashboard.
- **P4 ships** Database Upgrade [🔌 🧬, ★2] with Standard Development (role card) (cost 0) → pending.
  - Standard Development role: +0.5★.
- **P1 books hours** (billable: Script Wizard).
  - P1 draws 2 (booked hours).
- P2: Project Management role readies Senior Developer (free, once per quarter).
  - P2 pays 1 card(s) for standardizing: AI-Powered (actually an IF).
- **P2 standardizes** 1 🔧 on Regional Water Supplier with Senior Developer: +1★.
- **P3 books hours** (billable: Field Service Consultant).
  - *(main deck reshuffled)*
  - P3 draws 2 (booked hours).
- **P4 books hours** (billable: GIS Apprentice).
  - P4 draws 2 (booked hours).

**Review**
- Service Release: District Heating Module (duplicate, 1★), Gas Module (duplicate, 1★), Database Upgrade (duplicate, 1★) — **data-model upgrade!**
  - P1 takes 1 🎫 (data-model migration scripts) → 1 🎫.
  - P2 takes 1 🎫 (data-model migration scripts) → 3 🎫.
  - P3 takes 1 🎫 (data-model migration scripts) → 2 🎫.
  - P4 migration: 2 unit(s).
  - P4 pays 2 card(s) for migration: Interface to the Other System, Excel Import.
  - P4 takes 1 🎫 (data-model migration scripts) → 3 🎫.
  - P1 draws 2 (maintenance).
  - P2 draws 3 (maintenance).
  - P3 draws 4 (maintenance).
  - P4 draws 2 (maintenance).
  - P3 pays 5 card(s) for hand limit: Shapefile via Email, Tablet Mode, Excel Export, Inspection Checklists, 5G Rollout.
- **P1**: hand 5, 🎫 1, ★tokens 0 | team: *Sales (role card)*, Junior Developer, Support Agent, Script Wizard | repo: Gas Module, Mobile Data Model | contracts: National Power Grid Operator
- **P2**: hand 5, 🎫 3, ★tokens 1 | team: *Project Management (role card)*, Script Wizard, Senior Developer | repo: GPS Survey, District Heating Module, District Heating Module | contracts: Regional Water Supplier, Municipal Utility Oberunterdorf
- **P3**: hand 7, 🎫 2, ★tokens 0 | team: *Support (role card)*, Junior Developer, Field Service Consultant | repo: Cloud Edition, Gas Module | contracts: Regional Gas Network, Gas & Heat Cooperative
- **P4**: hand 7, 🎫 3, ★tokens 1.5 | team: *Standard Development (role card)*, GIS Apprentice, 2nd-Level Support | repo: Billing Interface, District Heating Module, Database Upgrade | contracts: Municipal Utility Schilda 🔧, Wastewater Association Oberland

## Q4 — Year-End Rally / Q4 — Jahresendrallye

*Quarter rule:* Project payout +1 per 🔧. Each 🔧 placed this quarter also gives its placer 1 🎫 (go-live on Dec 23). Migration this quarter can only be paid in 🎫. Reveal 2 extra contracts into the market.
*Event:* **Wiki Reorganization** — Nobody finds anything. Each player discards 1 card.

  - P1 pays 1 card(s) for wiki reorganization: Barcode Scanner.
  - P2 pays 1 card(s) for wiki reorganization: Schematic Plans.
  - P3 pays 1 card(s) for wiki reorganization: Regulatory Report.
  - P4 pays 1 card(s) for wiki reorganization: REST API.

*Market:* Telecom Group (📡+🗺📊📊🔌📱, ★8); Wastewater Association Mittelland (💧+🗺📊, ★4); Radio Tower Operator (📡+🗺🔌📱📱, ★5); Fibre Cooperative (📡+🗺, ★3); County Fibre Rollout (📡+🗺📊, ★4); Regional Multi-Utility (⚡🔥+📊📊🔌📱, ★6); Fibre Startup 'GlasFix' (📡+🗺🗺📱, ★6); Water & Wastewater Board (💧+🗺🗺📊📱, ★5, from Q5)

  - free action (once per quarter):
- **P1 closes** 1 🎫 with Support Agent → 0 🎫.
- **P1 sells** Regional Multi-Utility (⚡🔥 + 📊📊🔌📱, ★6) as **license deal**; uses: product only.
  - P1 draws 3 (license fee + project payout).
  - P1 draws 1 (Sales (role card)).
- **P2 sells** Wastewater Association Mittelland (💧 + 🗺📊, ★4) as **license deal**; uses: product only.
  - P2 draws 2 (license fee + project payout).
  - free action (once per quarter):
- **P3 closes** 2 🎫 with Support (role card) → 0 🎫.
  - Support role: +2★.
- **P3 books hours** (billable: Field Service Consultant).
  - P3 draws 2 (booked hours).
  - free action (once per quarter):
- **P4 closes** 2 🎫 with 2nd-Level Support → 1 🎫.
- **P4 ships** Standard Exchange Format [🔌 🧬, ★3] with Standard Development (role card) (cost 1) → pending.
  - P4 pays 1 card(s) for shipping: Reporting Dashboard.
  - Standard Development role: +0.5★.
- **P1 books hours** (billable: Script Wizard).
  - P1 draws 2 (booked hours).
- **P2 ships** Fibre Module [📡, ★3] with Senior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: 3D View, Layer Manager.
- **P3 hires** Working Student [Standard Dev, 📱] (cost 0).
- **P4 books hours** (billable: GIS Apprentice).
  - P4 draws 2 (booked hours).
- **P1 ships** Push Notifications [📱, ★1] with Junior Developer (cost 0) → pending.
- P2: Project Management (role card) readies Senior Developer (free).
- **P2 books hours** (billable: Script Wizard).
  - P2 draws 2 (booked hours).
- **P3 ships** Photo Documentation [📱, ★1] with Working Student (cost 1) → pending.
  - Working Student leaves (semester ends).
  - P3 pays 1 card(s) for shipping: Single Sign-On.
- **P4 books hours**.
  - P4 draws 1 (booked hours).

**Review**
- Service Release: Push Notifications, Fibre Module, Photo Documentation, Standard Exchange Format (duplicate, 1★) — **data-model upgrade!**
  - P1 takes 1 🎫 (data-model migration scripts) → 1 🎫.
  - P2 takes 1 🎫 (data-model migration scripts) → 4 🎫.
  - P3 takes 1 🎫 (data-model migration scripts) → 1 🎫.
  - P4 migration: 2 unit(s).
  - P4 takes 2 🎫 (migration) → 3 🎫.
  - P4 takes 1 🎫 (data-model migration scripts) → 4 🎫.
  - *(main deck reshuffled)*
  - P1 draws 4 (maintenance).
  - P2 draws 4 (maintenance).
  - P3 draws 4 (maintenance).
  - P4 draws 2 (maintenance).
  - P1 pays 6 card(s) for hand limit: Cost Center Accounting, Interface to the Other System, Regulatory Report, Webhook, Plotting in A0, Web Map Viewer.
  - **Escalation:** P2 has 4 🎫 → only 2 actions next quarter.
  - P2 pays 2 card(s) for hand limit: Tablet Mode, REST API.
  - P3 pays 2 card(s) for hand limit: Excel Export, Schematic Plans.
  - **Escalation:** P4 has 4 🎫 → only 2 actions next quarter.
  - P4 pays 2 card(s) for hand limit: Shapefile via Email, Offline Sync (mostly works).
  - County Fibre Rollout misses its funding deadline and leaves the market.
  - Fibre Startup 'GlasFix' misses its funding deadline and leaves the market.
- **P1**: hand 7, 🎫 1, ★tokens 0 | team: *Sales (role card)*, Junior Developer, Support Agent, Script Wizard | repo: Gas Module, Mobile Data Model, Push Notifications | contracts: National Power Grid Operator, Regional Multi-Utility
- **P2**: hand 7, 🎫 4, ★tokens 1 | team: *Project Management (role card)*, Script Wizard, Senior Developer | repo: GPS Survey, District Heating Module, District Heating Module, Fibre Module | contracts: Regional Water Supplier, Municipal Utility Oberunterdorf, Wastewater Association Mittelland
- **P3**: hand 7, 🎫 1, ★tokens 2 | team: *Support (role card)*, Junior Developer, Field Service Consultant | repo: Cloud Edition, Gas Module, Photo Documentation | contracts: Regional Gas Network, Gas & Heat Cooperative
- **P4**: hand 7, 🎫 4, ★tokens 2.0 | team: *Standard Development (role card)*, GIS Apprentice, 2nd-Level Support | repo: Billing Interface, District Heating Module, Database Upgrade, Standard Exchange Format | contracts: Municipal Utility Schilda 🔧, Wastewater Association Oberland

## Year-end close / Jahresabschluss

- Award **Team Player** (Most employees.): {'P1': 3, 'P2': 2, 'P3': 2, 'P4': 2} → P1
- Award **Ticket Hero** (Fewest 🎫.): {'P1': -1, 'P2': -4, 'P3': -1, 'P4': -4} → P1, P3
- Award **Pure Standard** (Most contracts without 🔧.): {'P1': 2, 'P2': 3, 'P3': 2, 'P4': 1} → P2

| Player | Role | Contracts | Repo features | ★ tokens | Awards | 🎫 | Hand (1★ per 3 cards) | **Total** |
|---|---|---|---|---|---|---|---|---|
| P1 | Sales | 13 | 7 | 0 | 4 | -1 | 2 | **25** |
| P2 | Project Management | 15 | 9 | 1 | 3 | -4 | 2 | **26** |
| P3 | Support | 9 | 6 | 2 | 1 | -1 | 2 | **19** |
| P4 | Standard Development | 9 | 5 | 2.0 | 0 | -4 | 2 | **14.0** |

**Employee of the Year: P2 (Project Management)**
