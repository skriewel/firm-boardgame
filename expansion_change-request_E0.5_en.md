# Ship It! — Change Request (expansion, draft E0.5)

*New colleagues, new customers.*

*For the base game from rules v0.11. Card data: `expansion.py`, balance test: `python simulate.py --batch 3000 --players 3 --exp [--objectives] [--motto random]`. English version of `expansion_change-request_E0.5_de.md`; the full balance history is in the German file only.*

## Idea

The expansion brings **more variety, but no new rules**. Everything a new card does is printed on the card itself and uses icons, actions and terms from the base game. The **main deck stays unchanged**: the new roles count as existing employee types, so the mix (e.g. 15 Standard Devs) is preserved.

The expansion consists of a **core pack** that you simply shuffle in, and two **optional modules**.

| Pack | Contents | Shuffle in |
|---|---|---|
| Core pack | 4 roles, 10 customers, 11 events, 7 awards | always, simply into the base game's decks |
| Module Target Agreements | 13 secret goals | optional |
| Module Year Motto | 7 year mottos | optional, deliberately changes the balance |

That's 52 cards in total (32 in the core pack, 20 in the modules), plus 10 extra ticket tokens. **With Change Request you can also play with 5 players** (see section 8).

---

## 1. Changes to setup

- **Roles:** With 10 roles, **everyone gets 2 roles and keeps 1 at every player count**. The special 4-player rule (1 role + 2 open ones to swap) no longer applies.
- **Customers, events, awards:** Shuffle the new cards into their decks. You still reveal 3 awards and draw 1 event per quarter.
- Everything else stays as in the base game.

---

## 2. New roles

As in the base game, each role card is an employee with all four tech skills 🗺 📊 🔌 📱. The only new thing is that it counts as an **existing type**.

| Role | Counts as | Ability | Quote |
|---|---|---|---|
| **QA / Testing** | Support | **[Action]** Exhaust your role card: test a pending card or a contract with 🔧 of another player. They take 1 🎫, you gain 1★ ("Bug found"). | "Works on my machine" is not a test result. |
| **Technical Project Lead** | Project Dev | When selling, each Project Dev you use covers 1 additional tech icon without an extra 🔧. At migration, your 🔧 cost at most 4 in total. | Let me quickly sort that out with the customer. |
| **Administration** (HR / Controlling / PMO) | Project Manager | Hiring and upgrading cost you 1 less (min. 0; for an upgrade: difference − 1). Hand limit 9 instead of 7. Game end: 1★ per **2** cards in hand (instead of per 3). | Please book your hours by Friday. |
| **Product Management** | Standard Dev | When you ship a card with an icon that a contract in the market requires more often than the product provides it: +1★ ("Roadmap delivered"). | It's on the roadmap. Since 2019. |

**How they play**
- **QA** lives off other people shipping. It's the only role that directly annoys others, but each test costs an action.
- **Technical Project Lead** is the hinge between customer and development. It lands big customer projects with few 🔧 and keeps delivery affordable with many customers.
- **Administration** builds up staff cheaply and hoards money ("provisions").
- **Product Management** ships what the market is asking for right now and is rewarded for every roadmap delivered.

---

## 3. New customers

Two new customer types, two more municipal utilities and two regional suppliers.

| Customer | Type | Sectors | Tech | License | Payout / 🔧 | Maintenance | ★ | Keyword |
|---|---|---|---|---|---|---|---|---|
| Engineering Firm Oak & Partners | Engineering firm | – | 🗺📱 | 1 | 2 | 1 | 3 | Tree assessment |
| Surveyors Plumb & Sons | Engineering firm | 📡 | 🗺🔌📱 | 2 | 2 | 1 | 5 | |
| Planning Office Criss & Cross | Engineering firm | – | 🗺📊 | 1 | 2 | 1 | 2 | |
| Municipal IT Service Provider | IT service provider | ⚡💧 | 📊🔌🔌 | 3 | 2 | 3 | 5 | Partner |
| Systems House Grid & Works | IT service provider | ⚡📡 | 🗺🔌🔌 | 2 | 2 | 3 | 5 | Partner |
| Municipal Utility Posemuckel | Small municipal utility | ⚡💧 | 🗺📊📱 | 2 | 2 | 1 | 4 | Pilot customer |
| Municipal Utility Dingenskirchen | Small municipal utility | 🔥♨ | 🗺📊📱 | 0 | 4 | 1 | 5 | Customer since 1998 |
| Grid Company Centre (freshly spun off) | Regional supplier | ⚡🔥 | 🗺📊🔌 | 3 | 3 | 1 | 5 | Like the old system |
| Heat Transition Cooperative | Regional supplier | ♨ | 🗺📊 | 1 | 3 | 1 | 4 | Funding deadline |
| Municipal Data Centre South | IT service provider | 💧♨ | 🔌🔌📱 | 2 | 2 | 3 | 5 | Partner |

**Oak & Partners and Criss & Cross require no sector.** Plumb & Sons surveys for the fibre roll-out and therefore needs 📡. Contracts without a sector need no new rule: "every sector icon must be in the product" is met with zero icons. They can be sold early and liven up Q1. Together with the event "User Conference", Q1 sales rise by 30–65% in the simulation.

You know "Like the old system" and "Funding deadline" from the base game.

**New keywords** (the text is printed on the card):

| Keyword | Effect |
|---|---|
| **Tree assessment** | Identifies hazard trees near power lines. Works together with the event "Autumn Storm". |
| **Partner** | Runs BIS for its own customers. At every Service Release, take 1 🎫. |
| **Pilot customer** | When selling, pending cards count as released. |
| **Customer since 1998** | Reminder text only: no license fee, but projects pay double (already in the numbers). |

---

## 4. New events

| Event | Effect |
|---|---|
| **Municipal Heat Planning** | ♨ contracts taken this quarter: project payout +2. |
| **Skills Shortage** | This quarter, hiring and upgrading cost +1. |
| **Release Postponed** | No Service Release this quarter: pending cards stay sideways, no migration. |
| **Penetration Test** | Each player with a 🔌 contract takes 1 🎫, unless "Single Sign-On" is released. |
| **License Audit** | The player(s) with the most contracts discard 2 cards. |
| **Christmas Party** | Each player removes 1 🎫. (Scheduling took until March.) |
| **Autumn Storm** | The tree is on the overhead line. Each player with a ⚡ or 📡 contract takes 1 🎫, unless they have a contract with Tree assessment: then they gain 1★ instead ("Told you so"). |
| **New Org Chart** | Mandatory workshop: each player discards 1 card. Nothing else changes. |
| **Intern Deletes the Test Database** | The most recently released card becomes pending again (turn it sideways). |
| **Hackathon** | This quarter, everyone may ship one card for free (ship cost 0). |
| **User Conference** | Reveal 2 extra contracts into the market this quarter. (The buffet was great. The roadmap slides less so.) |

---

## 5. New awards

| Award | Condition |
|---|---|
| **Release Hero** | Most repository cards with ship cost 2+. |
| **Field Service Pro** | Most 📱 required by your contracts. |
| **Key Account Hero** | Most contracts with ★6 or more. |
| **License Champion** | Highest total license fee of your contracts. |
| **Customer Variety** | Contracts with the most different customer types. |
| **Maintenance Champion** | Highest total maintenance of your contracts. |
| **Lean Organisation** | Fewest employees (you need at least 1 contract). As with Ticket Hero, a value of 0 can win here. |

---

## 6. Optional module: Target Agreements

**Setup:** Everyone gets 2 target agreements, keeps 1 face down and returns the other unseen.
**Game end:** If you meet your condition, reveal the card and gain the ★ shown.

*Quote on all cards: "Agreed in February. Nobody remembers in December."*

| Target agreement | Condition | ★ |
|---|---|---|
| Municipal Caretaker | At least 2 small municipal utility contracts. | 3 |
| Release Cadence | At least 4 cards in your repository. | 3 |
| Ticket Discipline | At most 1 🎫. | 4 |
| Sector Spread | Contracts in at least 4 different sectors. | 4 |
| Innovation Driver | At least 2 🧬 cards in your repository. | 4 |
| Full Team | At least 3 employees in your team. | 3 |
| Big Fish | At least 1 contract with ★7 or more. | 3 |
| Interface Champion | Your contracts require at least 4 🔌. | 4 |
| Field Force | Your contracts require at least 3 📱. | 4 |
| Module Owner | At least 2 modules in your repository. | 3 |
| Broad Customer Base | Contracts with at least 4 different customer types. | 4 |
| Project Business | At least 3 🔧 on your contracts. | 4 |
| Recurring Revenue | Your contracts pay at least 6 maintenance in total. | 3 |

The score pad gets an extra row "Target agreement".

---

## 7. Optional module: Year Motto

**Setup:** Reveal 1 year motto. Its rule applies for the whole game.

| Year motto | Rule | Effect in the simulation (3 players) |
|---|---|---|
| **Year of the Cloud** | BIS Core also provides 🔌. | More Q1 sales (1.4 instead of 1.2). Consulting benefits clearly (44%). |
| **New Management** | Reveal 4 awards instead of 3. | Hardly any shift. |
| **Austerity Year** | Hand limit 5 instead of 7. | Slightly fewer points (22 instead of 24). |
| **Growth Year** | Everyone starts with 7 cards instead of 5. | Slightly more points (26). |
| **Agile Transformation** | In Q1, everyone has 1 extra action. | More Q1 sales, balanced. |
| **Certification Year** | At game end, each 🎫 costs 2★ instead of 1★. | Harsh: avg. 19 points, Project Development drops to 22%. For people who like it tense. |
| **Year of the Heat Transition** | At game end, each ♨ contract scores +1★. | Slightly more points (25), hardly any shift. |

---

## 8. Playing with 5

With Change Request the maximum player count rises to **5 players**. Everything works as with 4 players, plus:

- **Roles:** Everyone gets 2 roles and keeps 1. The 10 roles are exactly enough.
- **Market:** players + 2, i.e. 7 contracts.
- **Actions:** 3 per quarter, as with 3 and 4 players.
- **Ticket tokens:** Add the 10 extra 🎫 from the print & play (40 in total). With 5 players, often more than 30 tickets are out at the same time.
- **Insolvency variant:** With 5 players, FIRM goes bankrupt at **30+ 🎫** combined.
- **Expansion only:** The base game's 30 customer cards aren't always enough for 5 players. So always play with Change Request at 5.
- **Game length:** Expect **up to about 60 minutes**. Four others play between your turns; this hasn't been tested at the table yet.

---

## 9. Balance (simulation, greedy AI)

### E0.4 → E0.5 (update for base game v0.11)

Base game v0.11 introduces the **free ticket close**: once per quarter, closing tickets costs no action (exhaust a Support employee as usual; all abilities apply). The expansion cards are unchanged. 2,000 games each with the core pack, without optional modules:

| Role win rates (fair: 50 / 33 / 25 / 20 %) | 2 players | 3 players | 4 players | 5 players |
|---|---|---|---|---|
| E0.4 with base game v0.10 | 46–56% | 29–40% | 20–28% | 16–26% |
| **E0.5 with base game v0.11** | **46–57%** | **29–39%** | **21–31%** | **14–25%** |
| Support role (v0.10 → v0.11) | 53 → 50% | 32 → 33% | 27 → 29% | 22 → 25% |

Support employees are now hired much more often (0.8–1.2 per game instead of 0.1–0.2) and pay off for every role. Average score / winning margin: 28.4/7.5 (2), 23.6/5.5 (3), 23.8/4.9 (4), 23.3/4.6 (5); 🎫 at game end 4.8–5.1 per player (before: 5.2–5.5).

**Still open (E0.5):** With 5 players, Support, Project Development and Sales are at 25%, Product Management at 14%. With 3 players, Project Development leads with 39%.

Earlier balance notes (E0.1–E0.4): see `expansion_change-request_E0.5_de.md`.
