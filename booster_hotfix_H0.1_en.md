# Ship It! — Hotfix (mini expansion, draft H0.1)

*14 cards for in between. Rolled out quickly, untested. Just like in real life.*

*For the base game from rules v0.11, with or without "Change Request" (E0.5). Card data: `booster.py`, balance test: `python simulate.py --batch 2000 --players 3 --booster [--exp] [--objectives] [--motto random]`. English version of `booster_hotfix_H0.1_de.md`.*

## Idea

"Hotfix" is a small card pack that you shuffle into the existing decks. It brings **no new rules**, only new cards: awards, events, target agreements and year mottos. Everything a card does is printed on it.

| Card type | Count | Shuffle into |
|---|---|---|
| Awards | 2 | the award deck |
| Events | 4 | the event deck |
| Target agreements | 4 | the target agreements (module, see section 5) |
| Year mottos | 4 | the year mottos (module, see section 6) |

That's 14 cards in total. Card IDs start with **H**, so you can sort the pack out again.

---

## 1. Changes to setup

- Shuffle the new awards and events into their decks. You still reveal **3 awards** and draw **1 event per quarter**.
- Target agreements and year mottos only come into play if you use the respective module.
- **Team value:** some cards count your **team value**: the total printed hire cost of your employees. Your role card doesn't count, and neither do discounts.
- **Closed tickets:** if "Firefighting" may be in the game (Target Agreements module), make a tally mark on the tally sheet (in the print & play) for every 🎫 you close. Everyone does this, so nobody gives away which target agreement they hold.

---

## 2. New awards

| Award | Condition |
|---|---|
| **Most Valuable Team** | Highest team value. |
| **Fibre Pioneer** | Most active contracts with 📡. |

As with all awards: winner 3★, ties 1★ each, a value of 0 never wins.

---

## 3. New events

| Event | Effect |
|---|---|
| **Budget Cut** | Each player with 6 or more cards in hand discards 2. ("Please save 10% by Friday.") |
| **Back from Parental Leave** | This quarter, hiring costs 1 less (min. 0). ("What did I miss? Oh. Everything.") |
| **Customer Advisory Board** | Each player with at least 1 active contract draws 1 card. (The customers want features. All of them. By Q3.) |
| **Feature Freeze** | This quarter, shipping costs +1. (Only bugfixes now. Officially.) |

"Back from Parental Leave" applies to hiring only, not to upgrading. "Feature Freeze" and "Hackathon" (Change Request) can't meet in the same quarter, because only one event is drawn per quarter.

---

## 4. New target agreements

| Target agreement | Condition | ★ |
|---|---|---|
| **Valuable Team** | Team value at least 5. | 3 |
| **Fibre Offensive** | At least 2 active contracts with 📡. | 4 |
| **Early Bird** | At least 2 active contracts at the end of Q2. Met? Then reveal the card at the end of the Q2 Review. | 4 |
| **Firefighting** | You closed at least 2 🎫 during the game (tally sheet). | 4 |

"Early Bird" is the only target agreement decided before game end. If you don't meet it at the end of Q2, you've missed it. Keep the card face down, so nobody notices it went wrong.

---

## 5. Target Agreements module (short version)

This module comes from "Change Request". With the Hotfix cards you can also play it without the expansion (then with the 4 Hotfix goals only).

- **Setup:** Everyone gets 2 target agreements, keeps 1 face down and returns the other unseen.
- **Game end:** If you meet your condition, reveal the card and gain the ★ shown.

---

## 6. Year Motto module (short version)

This module also comes from "Change Request" and works with the Hotfix cards without the expansion, too.

- **Setup:** Reveal 1 year motto. Its rule applies for the whole game.

| Year motto | Rule | Effect in the simulation |
|---|---|---|
| **Staffing Year** | Hiring costs 1 less (min. 0). | Slightly more points (+1★). The roles are even closer together. |
| **Billing Year** | Booking billable hours draws 3 cards instead of 2. | Slightly more points (+1★), hardly any shift. |
| **Customer Year** | The market holds players + 3 contracts. | More choice, +2★, slightly more 🎫. |
| **Year of Interfaces** | At game end, each active contract with 🔌 scores +1★. | +1.5★, slight advantage for Project Development. |

---

## 7. Score pad

Hotfix adds no new scoring rows: awards and target agreements are already on the pad. Only for "Firefighting" do you note the closed 🎫 (section 1). The print & play includes a tally sheet for this.

---

## 8. Balance (simulation, greedy AI)

### H0.1 (base game v0.11, Change Request E0.5)

The 14 cards were tested individually and together, 2,000 games per player count. Results below.
