# Ship It! — Hotfix 2 (mini expansion, draft H0.1)

*One new role. Right at the top, right at the bottom of the deck.*

*For the base game from rules v0.11, with or without "Change Request" (E0.5) and "Hotfix". Card data: `booster2.py`, balance test: `python simulate.py --batch 4000 --players 3 --hotfix2 [--exp]`.*

## Idea

"Hotfix 2" adds one new role card: **Management**. It brings **no new rules**. Everything it does is printed on the card and uses terms from the base game. The card ID starts with **H2**, so you can sort it out again.

---

## 1. Changes to setup

- Shuffle Management into the other role cards before you deal the roles. Dealing works as in the base game (or as in "Change Request").
- Whoever keeps Management acts when the awards are revealed (setup, step 5): reveal the awards as usual. Then Management draws **2 more**, adds **1** of them face up and shuffles the other back. So this game has one more award.

---

## 2. New role

| Role | Counts as | Ability | Quote |
|---|---|---|---|
| **Management** | Sales | **Setup:** draw 2 more awards and add 1 of them face up to this year's awards; put the other back. **Game end:** +1★ for each award you win (also when tied). | Management sets the KPIs. And happens to meet them. |

As in the base game, the role card is an employee with all four tech skills 🗺 📊 🔌 📱. It counts as **Sales**.

> **Example:** Feature King, Ticket Hero and Customer Darling are revealed. Lena has Management, draws Pure Standard and Team Player and adds Pure Standard, because she plans to sell without 🔧 anyway. At game end she wins Customer Darling alone (3★ + 1★) and ties for Pure Standard (1★ + 1★): 6★ from awards in total.

---

## 3. Notes

- The extra award counts for **everyone**. Playing against Management means snatching its own KPI away.
- With the year motto "New Management" (4 awards) there are 5 awards on the table. Yes, the firm then has two managements. It happens.
- Without "Change Request", Management draws from the base game's 9 awards (11 with "Hotfix").

---

## 8. Balance

Simulation with a greedy AI, 4000 games per player count (see `docs/design_notes.md`). The AI does not aim for awards on purpose, so there are two bounds: a random choice of the award, and an "oracle" (picks the one it ends up winning).

| Players (fair) | random | oracle |
|---|---|---|
| 2 (50%) | 41% | 51% |
| 3 (33%) | 30% | 37% |
| 4 (25%) | 21% | 24% |
| 5 (20%) | 17% | 21% |
