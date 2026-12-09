# Ship It! — Test Case (expansion, draft T0.4)

*Two new roles, one new award and 24 new colleagues. Right at the top, right at the bottom of the deck, and a mandatory training in between.*

*For the base game from rules v0.12, with or without "Change Request" (E0.5) and "Hotfix". Card data: `booster2.py`, balance test: `python simulate.py --batch 4000 --players 3 --hotfix2 [--exp]`.*

## Idea

"Test Case" adds two new role cards, **Management** and **Training**, a replacement card for **Project Development**, a new award, **Year-End Closer**, and **24 new main cards** with new employees and features. There are **no new rules**. Everything a card does is printed on it and uses terms from the base game. The card IDs start with **T**, so you can sort the pack out again.

| Card type | Count | Shuffle into |
|---|---|---|
| Roles | 2 | the role cards |
| Replacement card Project Development | 1 | replaces the base game's Project Development role card |
| Award | 1 | the award deck |
| Main cards | 24 | the main deck |

---

## 1. Changes to setup

- Put the base game's **Project Development** role card back in the box and use the Project Development from "Test Case" instead (ID **TR3**).
- Shuffle Management and Training into the other role cards before you deal the roles. Now there are enough roles in the base game, too: **at every player count, everyone is dealt 2 roles and keeps 1.** The special rule for 4 players (1 role + 2 face up to swap) no longer applies, as in "Change Request".
- Shuffle the 24 main cards (IDs **TM01–TM24**) into the main deck. Like every main card, each is an employee, a feature or module, and money at the same time.
- Shuffle Year-End Closer into the awards. You still reveal **3 awards**.
- **Contracts from Q4:** if Year-End Closer is in play, place contracts you take in Q4 slightly offset, so you can tell at game end which ones count.
- Whoever keeps Management acts when the awards are revealed (setup, step 5): reveal the awards as usual. Then Management draws **2 more**, adds **1** of them face up and shuffles the other back. So this game has one more award.

---

## 2. New roles

| Role | Counts as | Ability | Quote |
|---|---|---|---|
| **Management** | Sales | **Setup:** draw 2 more awards and add 1 of them face up to this year's awards; put the other back. **Game end:** +1★ for each award you win (also when tied). | Management sets the KPIs. And happens to meet them. |
| **Training** | Consultant | **[Free]** Once per quarter you may promote without spending an action. **+1★** when you promote an employee with hire cost 0 or 1. | Juniors become seniors. By the third mandatory training at the latest. |
| **Project Development** (replacement card) | Project Dev | Replaces the base game's Project Development. Your Project Devs may also cover a missing sector: **3 🔧** per sector (no 🎫). In data-model upgrades, your 🔧 count only once. | Just a small script… or three. |

As in the base game, each role card is an employee with all four tech skills 🗺 📊 🔌 📱. Management counts as **Sales**, Training as **Consultant**, Project Development as **Project Dev**, as in the base game.

**How they play**
- **Management** starts at setup: it picks an award that fits its plan and then plays towards it.
- **Training** works on the team: hire cheap, promote later, save actions and collect ★. Promoting works as in the base game (same type, equal or higher hire cost, pay the difference, at least 1). Only the action is skipped once per quarter.
- Take the ★ for the promotion right away as a ★ token. It depends on the hire cost of the **previous** employee, not the new one.

> **Example Management:** Feature King, Ticket Hero and Customer Darling are revealed. Lena has Management, draws Pure Standard and Team Player and adds Pure Standard, because she plans to sell without 🔧 anyway. At game end she wins Customer Darling alone (3★ + 1★) and ties for Pure Standard (1★ + 1★): 6★ from awards in total.

> **Example Training:** Ben's team includes a Junior Developer (hire cost 1). Ben has Training and a Senior Developer (3) in hand. On his turn he promotes without spending an action: he pays 3 − 1 = 2 cards and takes 1★. Then he takes his action as usual. A second promotion in the same quarter costs the Hire action as usual; if he promotes a Consultant (hire cost 2), there is no ★.

---

## 3. New award

| Award | Condition |
|---|---|
| **Year-End Closer** | Most ★ on your active contracts taken in Q4. |

As with all awards: winner 3★, ties 1★ each, a value of 0 never wins. A presale from Q4 only counts if it is active at game end. *"The year is decided in December."*

## 4. New employees

The new employees are normal employees of their type: they have the standard actions (at the top of the card) and the ability below. Sales employees with "When selling" are exhausted when you sell, as usual, to use their bonus.

All other abilities work as long as the employee is in your team (even exhausted), unless the card says otherwise.

| Employee | Type | Cost | Skills | Ability |
|---|---|---|---|---|
| **Product Owner** | Standard Dev | 2 | 📊 | When she ships a card for the roadmap (a market contract needs one of the card's icons more often than BIS has it): +1 card. |
| **Software Architect** | Standard Dev | 3 | 🗺🔌 | If she ships a 🧬 card, you take no 🎫 for migration scripts when it is released. |
| **Head of Development** | Standard Dev | 3 | 📊 | May also ship features with an icon that another of your Standard Devs has. |
| **UX Designer** | Standard Dev | 2 | 📱 | When she ships a feature with 📱: +1 card. |
| **DevOps Engineer** | Standard Dev | 2 | 🔌 | 'Merge Conflict' and 'Update During the Customer Demo' don't affect you. |
| **Tech Lead** (4×) | Project Dev | 3 | 🗺🔌 · 🔌📱 · 📊🔌 · 🗺📱 | When he places a 🔧 in a sale: +1 card. |
| **Experienced Trainer** | Consultant | 2 | 📱 | Billable hours with him: draw 3 cards instead of 2. |
| **Webinar Host** | Consultant | 2 | 📊 | Billable hours with her: draw 3 cards instead of 2; every other player draws 1. |
| **Change Manager** | Consultant | 2 | 🗺📊 | When she covers an icon in a sale: also remove 1 🔧 from one of your contracts. |
| **E-Learning Author** | Consultant | 1 | 📱 | **[Free]** Exhaust: draw 1 card. Can't book billable hours. |
| **Authorized Signatory** | Sales | 3 | – | When selling: +1 card. Game end: +2★ if you win at least 1 award (ties count). |
| **In-House Counsel** | Sales | 2 | – | 'Public tender', 'Committee' and 'Partner' don't apply to you. |
| **Bid Manager** | Sales | 3 | – | When selling: +1 card; for a 'Public tender' contract +2 cards and +1★ instead. |
| **Partner Manager** | Sales | 2 | – | When selling: +1 card. Your 'Partner' contracts pay +1 maintenance. |
| **Test Manager** | Support | 1 | – | You take no 🎫 from data-model upgrades. |
| **Data Protection Officer** | Support | 2 | – | Once per game, when an event is revealed: it doesn't affect you this quarter. Then turn her 180°. |
| **Release Manager** | Support | 1 | – | At the Service Release: if at least one of your cards is released, remove 1 🎫. |
| **Test Automation Engineer** | Support | 1 | – | When he closes tickets: +1★ if you shipped this quarter. |
| **HR Officer** | Project Manager | 2 | – | Hiring and upgrading cost you 1 less (min. 0). |
| **Head of Finance** | Project Manager | 3 | – | In Q4 you may also pay migration with cards. |
| **Controller** | Project Manager | 2 | – | Game end: 1★ per 2 cards in hand (instead of per 3). |

> **Example Change Manager:** You sell a contract and have the Change Manager cover a 📊 (no 🔧, like every Consultant). Then you remove 1 🔧 from your national contract. That saves you 2 units at the next migration.

> **Example Head of Development:** Your Head of Development has only 📊, your UX Designer 📱. So the Head of Development may also ship a feature with 📱. The UX Designer stays ready.

- **Data Protection Officer:** she covers everything the event does to you, your employees, hand cards and contracts. Events that change the shared product ("Wrong Coordinate System", "Intern Deletes the Test Database", "Release Postponed") still apply to everyone. Turning her 180° reminds you she has been used; otherwise she keeps working as usual.
- The keyword "Partner" only exists with "Change Request". Without it, the In-House Counsel and the Partner Manager only have their other part.
- The same effect doesn't count twice: the Controller and the Administration role together still give 1★ per 2 cards in hand. The HR Officer and the Administration role, however, together reduce hiring and upgrading by 2.

## 5. New features and modules

| Feature / module | Type | Icons | Ship cost | ★ |
|---|---|---|---|---|
| **Gas Module (H2-ready)** | Module | 🔥 | 2 | 3 |
| **Cold Local Heating** | Module | ♨ | 2 | 3 |
| **Fibre Module (FTTH)** | Module | 📡 | 2 | 3 |
| **Digital Twin** | Feature | 🔌🗺 | 2 | 2 |
| **Network Calculation** | Feature | 🗺📊 | 2 | 2 |
| **Meter Solution** | Feature | 📊📱 | 2 | 2 |
| **Mobile Measurement** | Feature | 📱🗺 | 2 | 2 |
| **Tree Register** | Feature | 🗺 🧬 | 1 | 2 |
| **Aerial Imagery** | Feature | 🗺 | 1 | 1 |
| **Sketch Tool** | Feature | 🗺 | 1 | 1 |
| **Fixed Asset Accounting** | Feature | 📊 🧬 | 1 | 3 |
| **PDF Export** | Feature | 📊 | 0 | 0 |
| **Time Tracking** | Feature | 📊 | 1 | 1 |
| **Audit Log** | Feature | 📊 | 1 | 1 |
| **Defect Capture** | Feature | 📱 | 1 | 1 |
| **Hydrant Inspection** | Feature | 📱 | 1 | 2 |
| **Voice Notes** | Feature | 📱 | 0 | 1 |
| **On-Call App** | Feature | 📱 | 1 | 2 |
| **Multi-Tenancy** | Feature | 🔌 🧬 | 2 | 3 |
| **License Server** | Feature | 🔌 | 2 | 2 |
| **Interface Monitoring** | Feature | 🔌 | 1 | 2 |
| **Smart Meter Gateway** | Feature | 🔌 | 2 | 2 |
| **Permission Management** | Feature | 🔌 | 1 | 1 |
| **API Gateway** | Feature | 🔌 | 1 | 1 |

New industry modules count like those of the base game: "Gas Module (H2-ready)" is a Gas module 🔥, "Cold Local Heating" one for District heating ♨, "Fibre Module (FTTH)" one for Fibre 📡. Whoever releases a second module of the same sector gets only 1★, as usual.

---

## 6. Notes

- The extra award counts for **everyone**. Playing against Management means snatching its own KPI away.
- With the year motto "New Management" (4 awards) there are 5 awards on the table. Yes, the firm then has two managements. It happens.
- Without "Change Request", Management draws from the base game's 9 awards (11 with "Hotfix"; plus Year-End Closer in both cases).
- Employees with hire cost 0 or 1 in the main deck: Junior Developer, Working Student, GIS Apprentice, Trade Fair Booth Hero, Support Agent, 2nd-Level Support, Hotline Hero and Scrum Master.
- Events that make promoting more expensive (e.g. "Skills Shortage" from "Change Request") also apply to the free promotion.

---

## 8. Balance

Simulation with a greedy AI, 4000 games per row (see `docs/design_notes.md`). The AI does not aim for awards on purpose.

| Players (fair) | Management | Training |
|---|---|---|
| 2 (50%) | 49% | 52% |
| 3 (33%) | 31% | 31% |
| 4 (25%) | 23% | 23% |
| 5 with Change Request (20%) | 16% | 19% |

The 24 main cards barely change the average score (at most −0.4) and the seats. With the replacement card, the Project Development role lands at 21–50% (fair, see design_notes).
