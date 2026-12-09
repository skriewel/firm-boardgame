# Ship It! — Hotfix 2 (mini expansion, draft H0.2)

*Two new roles and one new award. Right at the top, right at the bottom of the deck, and a mandatory training in between.*

*For the base game from rules v0.11, with or without "Change Request" (E0.5) and "Hotfix". Card data: `booster2.py`, balance test: `python simulate.py --batch 4000 --players 3 --hotfix2 [--exp]`.*

## Idea

"Hotfix 2" adds two new role cards, **Management** and **Training**, and a new award, **Year-End Closer**. There are **no new rules**. Everything a card does is printed on it and uses terms from the base game. The card IDs start with **H2**, so you can sort the pack out again.

| Card type | Count | Shuffle into |
|---|---|---|
| Roles | 2 | the role cards |
| Award | 1 | the award deck |

---

## 1. Changes to setup

- Shuffle Management and Training into the other role cards before you deal the roles. Now there are enough roles in the base game, too: **at every player count, everyone is dealt 2 roles and keeps 1.** The special rule for 4 players (1 role + 2 face up to swap) no longer applies, as in "Change Request".
- Shuffle Year-End Closer into the awards. You still reveal **3 awards**.
- **Contracts from Q4:** if Year-End Closer is in play, place contracts you take in Q4 slightly offset, so you can tell at game end which ones count.
- Whoever keeps Management acts when the awards are revealed (setup, step 5): reveal the awards as usual. Then Management draws **2 more**, adds **1** of them face up and shuffles the other back. So this game has one more award.

---

## 2. New roles

| Role | Counts as | Ability | Quote |
|---|---|---|---|
| **Management** | Sales | **Setup:** draw 2 more awards and add 1 of them face up to this year's awards; put the other back. **Game end:** +1★ for each award you win (also when tied). | Management sets the KPIs. And happens to meet them. |
| **Training** | Consultant | **[Free]** Once per quarter you may promote without spending an action. **+1★** when you promote an employee with hire cost 0 or 1. | Juniors become seniors. By the third mandatory training at the latest. |

As in the base game, each role card is an employee with all four tech skills 🗺 📊 🔌 📱. Management counts as **Sales**, Training as **Consultant**.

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

---

## 4. Notes

- The extra award counts for **everyone**. Playing against Management means snatching its own KPI away.
- With the year motto "New Management" (4 awards) there are 5 awards on the table. Yes, the firm then has two managements. It happens.
- Without "Change Request", Management draws from the base game's 9 awards (11 with "Hotfix"; plus Year-End Closer in both cases).
- Employees with hire cost 0 or 1 in the main deck: Junior Developer, Working Student, GIS Apprentice, Trade Fair Booth Hero, Support Agent, 2nd-Level Support, Hotline Hero and Scrum Master.
- Events that make promoting more expensive (e.g. "Skills Shortage" from "Change Request") also apply to the free promotion.

---

## 8. Balance

Simulation with a greedy AI (see `docs/design_notes.md`). The AI does not aim for awards on purpose.

| Players (fair) | Management | Training |
|---|---|---|
| 2 (50%) | 47% | 50% |
| 3 (33%) | 29% | 34% |
| 4 (25%) | 21% | 21% |
| 5 with Change Request (20%) | 16% | 17% |
