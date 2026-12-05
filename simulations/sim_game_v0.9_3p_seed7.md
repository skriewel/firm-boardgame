# Simulated 3-player game (seed 7, rules v0.9)

## Setup

- **P1** is offered *Consulting* / *Project Management* and keeps **Consulting**.
- **P2** is offered *Project Development* / *Standard Development* and keeps **Project Development**.
- **P3** is offered *Sales* / *Support* and keeps **Support**.
- Awards this year: Team Player, Ticket Hero, Pure Standard
- P1 starting hand: Sales Rep [Sales, –, cost 2] / Control System Link [🔌, ship 2, ★2]; Project Developer [Project Dev, 🔌, cost 2] / Fault Management [📱🔌, ship 2, ★2]; Support Agent [Support, –, cost 0] / Gas Module [🔥, ship 2, ★3]; Gantt Artist [Project Manager, –, cost 3] / 3D View [🗺, ship 2, ★2]; Junior Developer [Standard Dev, 📱, cost 1] / House Connection Process [📊🗺, ship 2, ★2]
- P2 starting hand: Senior Developer [Standard Dev, 📊🗺, cost 3] / Fibre Module [📡, ship 2, ★3]; Support Agent [Support, –, cost 0] / Regulatory Report [📊, ship 1, ★2]; Senior Consultant [Consultant, 📱🗺, cost 3] / Plotting in A0 [🗺, ship 0, ★1]; Senior Developer [Standard Dev, 🔌🗺, cost 3] / Tablet Mode [📱, ship 0, ★0]; Script Wizard [Project Dev, 📊📱🔌🗺, cost 2] / CSV Import Wizard [🔌, ship 1, ★1]
- P3 starting hand: Industry Expert [Consultant, 📊📱🗺, cost 4] / Contract Management [📊, ship 1, ★1]; Project Manager [Project Manager, –, cost 2] / Work Orders [📱📊, ship 2, ★2]; Senior Consultant [Consultant, 📊🗺, cost 3] / Dark Mode for Maps [🗺, ship 0, ★0]; App Developer [Standard Dev, 📱, cost 2] / Topology Check [🗺 🧬, ship 2, ★3]; Junior Developer [Standard Dev, 🔌, cost 1] / Workflow Engine [📊, ship 2, ★2]

## Q1 — Budget Approval / Q1 — Budgetfreigabe

*Quarter rule:* Each player draws 2 cards.
*Event:* **Update During the Customer Demo** — The first player who sells this quarter takes 1 🎫.

  - P1 draws 2 (budget approval).
  - P2 draws 2 (budget approval).
  - P3 draws 2 (budget approval).

*Market:* National Power Grid Operator (⚡+🔌🔌📱📱, ★7); Regional Water Supplier (💧+🗺📱, ★4); Regional Gas Network (🔥+🗺🔌, ★4); Gas & Heat Cooperative (🔥♨+🗺🗺📊, ★5); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺🗺📊📱, ★7)

- **P1 hires** Junior Developer [Standard Dev, 📱] (cost 1).
  - P1 pays 1 card(s) for hiring: 3D View.
- **P2 sells** Regional Water Supplier (💧 + 🗺📱, ★4) as **custom deal**; uses: Project Development (role card).
  - places 1 🔧.
  - P2 draws 4 (license fee + project payout).
  - P2 takes 1 🎫 (update during the customer demo) → 1 🎫.
- **P3 hires** Junior Developer [Standard Dev, 🔌] (cost 1).
  - P3 pays 1 card(s) for hiring: Dark Mode for Maps.
- **P1 ships** Gas Module [🔥, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Database Upgrade, Control System Link.
- **P2 hires** Script Wizard [Project Dev, 📊📱🔌🗺] (cost 2).
  - P2 pays 2 card(s) for hiring: Tablet Mode, Route Planning.
- **P3 hires** Project Developer [Project Dev, 🗺] (cost 2).
  - P3 pays 2 card(s) for hiring: REST API, Contract Management.
- **P1 books hours** (billable: Consulting (role card)).
  - P1 draws 2 (booked hours).
- **P2 hires** Senior Developer [Standard Dev, 📊🗺] (cost 3).
  - P2 pays 3 card(s) for hiring: Plotting in A0, 5G Rollout, Regulatory Report.
- **P3 books hours** (billable: Project Developer).
  - P3 draws 2 (booked hours).

**Review**
- Service Release: Gas Module
  - P2 migration: 1 unit(s).
  - P2 pays 1 card(s) for migration: Line Information Portal.
  - P2 draws 1 (maintenance).
- **P1**: hand 4, 🎫 0, ★tokens 0 | team: *Consulting (role card)*, Junior Developer | repo: Gas Module | contracts: –
- **P2**: hand 4, 🎫 1, ★tokens 0 | team: *Project Development (role card)*, Script Wizard, Senior Developer | repo: – | contracts: Regional Water Supplier 🔧
- **P3**: hand 4, 🎫 0, ★tokens 0 | team: *Support (role card)*, Junior Developer, Project Developer | repo: – | contracts: –

## Q2 — Trade Fair Season / Q2 — Messezeit

*Quarter rule:* Reveal 1 extra contract into the market this quarter.
*Event:* **Month-End Close** — Hours finally booked: each player draws 1 card per 🔧 on their contracts.

  - P2 draws 1 (month-end close).

*Market:* National Power Grid Operator (⚡+🔌🔌📱📱, ★7); Regional Gas Network (🔥+🗺🔌, ★4); Gas & Heat Cooperative (🔥♨+🗺🗺📊, ★5); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺🗺📊📱, ★7); Telecom Group (📡+🗺📊📊🔌📱, ★8); Wastewater Association Oberland (💧+🗺📊, ★4, from Q3)

- **P3 ships** ERP Interface [🔌, ★2] with Junior Developer (cost 1) → pending.
  - P3 pays 1 card(s) for shipping: Work Orders.
- **P1 ships** Fault Management [📱🔌, ★2] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Schematic Plans, Billing Interface.
- **P2 sells** Regional Gas Network (🔥 + 🗺🔌, ★4) as **custom deal**; uses: Project Development (role card).
  - places 1 🔧.
  - P2 draws 4 (license fee + project payout).
- **P3 books hours** (billable: Project Developer).
  - P3 draws 2 (booked hours).
- **P1 books hours** (billable: Consulting (role card)).
  - P1 draws 2 (booked hours).
- **P2 ships** District Heating Module [♨, ★3] with Senior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Cost Center Accounting, Offline Mode.
- **P3 books hours**.
  - P3 draws 1 (booked hours).
- **P1 books hours**.
  - P1 draws 1 (booked hours).
- **P2 books hours** (billable: Script Wizard).
  - P2 draws 2 (booked hours).

**Review**
- Service Release: Fault Management, District Heating Module, ERP Interface
  - P2 migration: 2 unit(s).
  - P2 pays 2 card(s) for migration: Network Tracing, Offline Sync (mostly works).
  - P2 draws 2 (maintenance).
  - P2 pays 1 card(s) for hand limit: Excel Export.
- **P1**: hand 4, 🎫 0, ★tokens 0 | team: *Consulting (role card)*, Junior Developer | repo: Gas Module, Fault Management | contracts: –
- **P2**: hand 7, 🎫 1, ★tokens 0 | team: *Project Development (role card)*, Script Wizard, Senior Developer | repo: District Heating Module | contracts: Regional Water Supplier 🔧, Regional Gas Network 🔧
- **P3**: hand 5, 🎫 0, ★tokens 0 | team: *Support (role card)*, Junior Developer, Project Developer | repo: ERP Interface | contracts: –

## Q3 — Summer Holidays / Q3 — Sommerurlaub

*Quarter rule:* Each player exhausts 1 employee (on vacation).
*Event:* **Ticket System Migration** — Each player with 3+ 🎫 removes 1. (Lost in migration.)

  - P1 exhausts Consulting (role card) (summer holidays).
  - P2 exhausts Project Development (role card) (summer holidays).
  - P3 exhausts Support (role card) (summer holidays).

*Market:* National Power Grid Operator (⚡+🔌🔌📱📱, ★7); Gas & Heat Cooperative (🔥♨+🗺🗺📊, ★5); Municipal Utility Oberunterdorf (⚡🔥💧♨+🗺🗺📊📱, ★7); Telecom Group (📡+🗺📊📊🔌📱, ★8); Wastewater Association Oberland (💧+🗺📊, ★4)

- **P3 sells** Municipal Utility Oberunterdorf (⚡🔥💧♨ + 🗺🗺📊📱, ★7) as **custom deal**; uses: Project Developer.
  - places 1 🔧.
  - P3 draws 5 (license fee + project payout).
- **P1 sells** Wastewater Association Oberland (💧 + 🗺📊, ★4) as **license deal**; uses: product only.
  - P1 draws 2 (license fee + project payout).
- **P2 sells** National Power Grid Operator (⚡ + 🔌🔌📱📱, ★7) as **custom deal**; uses: Script Wizard.
  - places 1 🔧.
  - P2 draws 7 (license fee + project payout).
  - P2 takes 1 🎫 (Script Wizard) → 2 🎫.
- **P3 ships** Fibre Module [📡, ★3] with Junior Developer (cost 2) → pending.
  - P3 pays 2 card(s) for shipping: Interface to the Interface, Digitizing Paper Plans from 1973.
- **P1 ships** Push Notifications [📱, ★1] with Junior Developer (cost 0) → pending.
- **P2 ships** District Heating Module [♨, ★3] with Senior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Mass Data Import, Single Sign-On.
- **P3 hires** Working Student [Standard Dev, 📱] (cost 0).
- **P1 books hours**.
  - P1 draws 1 (booked hours).
- **P2 hires** Script Wizard [Project Dev, 📊📱🔌🗺] (cost 2).
  - P2 pays 2 card(s) for hiring: Web Map Viewer, Inspection Checklists.

**Review**
- Service Release: Push Notifications, District Heating Module (duplicate, 1★), Fibre Module
  - P2 migration: 4 unit(s).
  - P2 pays 4 card(s) for migration: Maintenance Planning, Construction Site Management, Augmented Reality (demo only), Gas Module.
  - P3 migration: 1 unit(s).
  - P3 pays 1 card(s) for migration: Map Services (WMS/WFS).
  - P1 draws 1 (maintenance).
  - P2 draws 4 (maintenance).
  - *(main deck reshuffled)*
  - P3 draws 3 (maintenance).
  - P2 pays 1 card(s) for hand limit: Photo Documentation.
  - P3 pays 1 card(s) for hand limit: 5G Rollout.
- **P1**: hand 7, 🎫 0, ★tokens 0 | team: *Consulting (role card)*, Junior Developer | repo: Gas Module, Fault Management, Push Notifications | contracts: Wastewater Association Oberland
- **P2**: hand 7, 🎫 2, ★tokens 0 | team: *Project Development (role card)*, Script Wizard, Senior Developer, Script Wizard | repo: District Heating Module, District Heating Module | contracts: Regional Water Supplier 🔧, Regional Gas Network 🔧, National Power Grid Operator 🔧
- **P3**: hand 7, 🎫 0, ★tokens 0 | team: *Support (role card)*, Junior Developer, Project Developer, Working Student | repo: ERP Interface, Fibre Module | contracts: Municipal Utility Oberunterdorf 🔧

## Q4 — Year-End Rally / Q4 — Jahresendrallye

*Quarter rule:* Project payout +1 per 🔧. Each 🔧 placed this quarter also gives its placer 1 🎫 (go-live on Dec 23). Migration this quarter can only be paid in 🎫. Reveal 2 extra contracts into the market.
*Event:* **Wiki Reorganization** — Nobody finds anything. Each player discards 1 card.

  - P1 pays 1 card(s) for wiki reorganization: Shapefile via Email.
  - P2 pays 1 card(s) for wiki reorganization: Interface to the Other System.
  - P3 pays 1 card(s) for wiki reorganization: 3D View.

*Market:* Gas & Heat Cooperative (🔥♨+🗺🗺📊, ★5); Telecom Group (📡+🗺📊📊🔌📱, ★8); Municipal Utility Schilda (⚡🔥💧+🗺📊📊, ★5); Wastewater Association Mittelland (💧+🗺📊, ★4, from Q5); Radio Tower Operator (📡+🗺🔌📱📱, ★5); Fibre Cooperative (📡+🗺, ★3); County Fibre Rollout (📡+🗺📊, ★4)

- **P1 sells** Telecom Group (📡 + 🗺📊📊🔌📱, ★8) as **license deal**; uses: Consulting (role card).
  - P1 pays 3 card(s) for public tender: Reporting Dashboard, Webhook, Layer Manager.
  - P1 draws 4 (license fee + project payout).
- **P2 sells** Radio Tower Operator (📡 + 🗺🔌📱📱, ★5) as **license deal**; uses: product only.
  - P2 draws 3 (license fee + project payout).
- **P3 sells** Gas & Heat Cooperative (🔥♨ + 🗺🗺📊, ★5) as **custom deal**; uses: Project Developer.
  - places 1 🔧.
  - P3 draws 5 (license fee + project payout).
  - P3 takes 1 🎫 (Q4 go-live on Dec 23) → 1 🎫.
- **P1 sells** County Fibre Rollout (📡 + 🗺📊, ★4) as **license deal**; uses: product only.
  - P1 draws 2 (license fee + project payout).
- **P2 sells** Municipal Utility Schilda (⚡🔥💧 + 🗺📊📊, ★5) as **custom deal**; uses: Project Development (role card).
  - places 1 🔧.
  - P2 draws 5 (license fee + project payout).
  - P2 takes 1 🎫 (Q4 go-live on Dec 23) → 3 🎫.
- **P3 sells** Fibre Cooperative (📡 + 🗺, ★3) as **license deal**; uses: product only.
  - P3 draws 1 (license fee + project payout).
- **P1 ships** Gas Module [🔥, ★3] with Junior Developer (cost 2) → pending.
  - P1 pays 2 card(s) for shipping: Contract Management, Mass Data Import.
- **P2 ships** Gas Module [🔥, ★3] with Senior Developer (cost 2) → pending.
  - P2 pays 2 card(s) for shipping: Tablet Mode, Web Map Viewer.
- **P3 ships** Cloud Edition [🔌 🧬, ★4] with Junior Developer (cost 2) → pending.
  - P3 pays 2 card(s) for shipping: Excel Export, Regulatory Report.

**Review**
- Service Release: Gas Module (duplicate, 1★), Gas Module (duplicate, 1★), Cloud Edition (duplicate, 1★) — **data-model upgrade!**
  - P1 takes 1 🎫 (data-model migration scripts) → 1 🎫.
  - P2 migration: 5 unit(s).
  - P2 takes 5 🎫 (migration) → 8 🎫.
  - P2 takes 1 🎫 (data-model migration scripts) → 9 🎫.
  - P3 migration: 4 unit(s).
  - P3 takes 4 🎫 (migration) → 5 🎫.
  - P3 takes 1 🎫 (data-model migration scripts) → 6 🎫.
  - P1 draws 4 (maintenance).
  - *(main deck reshuffled)*
  - P2 draws 6 (maintenance).
  - P3 draws 7 (maintenance).
  - P1 pays 3 card(s) for hand limit: REST API, Single Sign-On, Schematic Plans.
  - **Escalation:** P2 has 9 🎫 → only 2 actions next quarter.
  - P2 pays 10 card(s) for hand limit: Dark Mode for Maps, Route Planning, Photo Documentation, Maintenance Planning, Network Tracing, Excel Import, Inspection Checklists, Offline Sync (mostly works), Barcode Scanner, Offline Mode.
  - **Escalation:** P3 has 6 🎫 → only 2 actions next quarter.
  - P3 pays 9 card(s) for hand limit: Interface to the Other System, 5G Rollout, Regulatory Report, Contract Management, 3D View, Webhook, Plotting in A0, Layer Manager, Cost Center Accounting.
- **P1**: hand 7, 🎫 1, ★tokens 0 | team: *Consulting (role card)*, Junior Developer | repo: Gas Module, Fault Management, Push Notifications, Gas Module | contracts: Wastewater Association Oberland, Telecom Group, County Fibre Rollout
- **P2**: hand 7, 🎫 9, ★tokens 0 | team: *Project Development (role card)*, Script Wizard, Senior Developer, Script Wizard | repo: District Heating Module, District Heating Module, Gas Module | contracts: Regional Water Supplier 🔧, Regional Gas Network 🔧, National Power Grid Operator 🔧, Radio Tower Operator, Municipal Utility Schilda 🔧
- **P3**: hand 7, 🎫 6, ★tokens 0 | team: *Support (role card)*, Junior Developer, Project Developer, Working Student | repo: ERP Interface, Fibre Module, Cloud Edition | contracts: Municipal Utility Oberunterdorf 🔧, Gas & Heat Cooperative 🔧, Fibre Cooperative

## Year-end close / Jahresabschluss

- Award **Team Player** (Most employees.): {'P1': 1, 'P2': 3, 'P3': 3} → P2, P3
- Award **Ticket Hero** (Fewest 🎫.): {'P1': -1, 'P2': -9, 'P3': -6} → P1
- Award **Pure Standard** (Most contracts without 🔧.): {'P1': 3, 'P2': 1, 'P3': 1} → P1

| Player | Role | Contracts | Repo features | ★ tokens | Awards | 🎫 | Hand (1★ per 3 cards) | **Total** |
|---|---|---|---|---|---|---|---|---|
| P1 | Consulting | 16 | 7 | 1 | 6 | -1 | 2 | **31** |
| P2 | Project Development | 25 | 5 | 0 | 1 | -9 | 2 | **24** |
| P3 | Support | 15 | 6 | 0 | 1 | -6 | 2 | **18** |

**Employee of the Year: P1 (Consulting)**
