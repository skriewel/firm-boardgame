# Ship It! / Raus damit! — Rules

*A competitive card game for 2–4 colleagues at FIRM / FIRMA. 20–45 minutes. Ages: anyone who has ever filed a ticket.*

---

## 1. Theme & goal

You all work at **FIRM**, maker of **BIS** — a business information system with a built-in GIS and lots of industry modules for utilities, grid operators and telecom providers.

Everybody wants the same thing: **Employee of the Year / Mitarbeiter des Jahres**. Over one fiscal year (4 quarters) you hire colleagues, ship features into the **shared BIS product**, win customers and — if needed — customize the product until it barely resembles the standard.

The catch: **every quarterly Service Release breaks customizations**, and data-model upgrades break *everything*. Whoever holds the most customizations collects the most **Jira tickets** 🎫.

**The player with the most ★ after Q4 wins.**

### The game at a glance

| Phase | What happens |
|---|---|
| **Standup** | Turn up the quarter card and an event. |
| **Sprint** | Take turns, 1 action each, until everyone has taken 3 actions: hire, ship, sell, book hours … |
| **Review** | Service Release (pending cards become part of BIS), migration of customizations, collect maintenance, clean up. |

---

## 2. Components

| Component | Count | Notes |
|---|---|---|
| Main deck | 66 | Multi-use: employee (top) / feature or module (bottom) / money |
| Customer deck | 30 | Contracts |
| Role cards | 6 | Your department |
| BIS Core card | 1 | Starting product |
| Quarter cards | 4 | Q1–Q4, round tracker with a quarter rule |
| Event cards | 12 | One per quarter |
| Award cards | 9 | 3 per game |
| 🎫 Ticket tokens | 30 | Bugs, escalations, technical debt |
| 🔧 Customization tokens | 20 | Placed on contracts |
| ★ tokens | 25× "1", 10× "3" | Points earned during play |
| Score pad | 1 | Year-end close |

### Icons

| Icon | Meaning |
|---|---|
| ⚡ 🔥 💧 ♨ 📡 | **Sectors / industry modules:** Electricity, Gas, Water/Wastewater, District heating, Telecom/Fibre |
| 🗺 📊 🔌 📱 | **Technology:** GIS/Map, Business, Interfaces, Field/Mobile |
| 🧬 | Data-model change (triggers a data-model upgrade on release) |
| 🔧 | Customization |
| 🎫 | Ticket (−1★ at game end) |
| ★ | Points |
| ⟳ | Exhaust (turn the card sideways) |

On the cards, **sector icons sit on orange squares** and **tech icons on blue circles**.

### The multi-use card

```
card example
```

Each main-deck card can be used **one** of three ways:

1. **Hire** — play it face up in your **team** as an employee (pay the hire cost).
2. **Ship** — play it into your **repository** as a feature or module (pay the ship cost).
3. **Pay** — discard it as **1 money**.

**Money = cards in hand.** To pay a cost of X, discard X other cards from your hand.

> **Example:** You hold 6 cards and want to hire a Senior Developer (hire cost 3). You put it into your team and discard 3 of the other 5 cards. You have 2 cards left.

**Employee roles:** Standard Dev · Project Dev · Consultant · Sales · Support · Project Manager.

What every employee of its role can do is shown at the top of the card text (action name in bold). The ability below adds to or changes it.

---

## 3. Setup

1. Place the **BIS Core** card in the middle of the table. It provides ⚡ 💧 🗺 📊.
2. Shuffle the role cards.
   - **2–3 players:** deal **2** to each player; keep 1, return the other face down.
   - **4 players:** deal **1** to each player and lay **2** face up. In reverse seat order (last player first), each player may swap their role for a face-up one.
3. Shuffle the main deck and deal **5 cards** to each player.
4. Shuffle the customer deck and build the **market** of **players + 2** contracts (see below).
5. Shuffle the award cards and reveal **3**. These are this year's categories.
6. Stack the quarter cards Q1 (top) to Q4. Shuffle the event deck.
7. Start player: whoever most recently forgot to book their hours.

**The opening market:** reveal customer cards one at a time until **at least 2 contracts need only ⚡ and/or 💧** (the sectors in BIS Core). The market is these 2 contracts plus the first other revealed contracts, up to players + 2 in total. If fewer were revealed, fill up from the deck. Shuffle all other revealed cards back into the customer deck.

> **Example (3 players, market = 5):** you reveal a 🔥 contract, a ⚡ contract, a ♨ contract, a 📡 contract and a ⚡💧 contract. Now 2 contracts need only ⚡/💧. The market is these two plus the first three others (🔥, ♨, 📡).

### Your play area

```
play area
```

**The BIS product is shared:** it consists of the BIS Core plus **all released features and modules in every player's repository**. Anyone can sell anything in the product. But the ★ on a feature card belong to whoever shipped it.

---

## 4. A quarter (round)

Each quarter has 3 phases: **Standup**, **Sprint** and **Review**.

### 4.1 Standup

1. Turn up the next **quarter card** and apply its rule.
2. Reveal **1 event** and apply it (some last the whole quarter).

### 4.2 Sprint

Starting with the start player and going clockwise, each player takes **1 action** at a time, until everyone has taken **3 actions**. *2 players: 4 actions each.*

**Exhaust ⟳:** most actions need you to turn an employee sideways. An exhausted employee can't be used again until the Retro.

**Your role card is also an employee** of its role, with all four tech skills 🗺 📊 🔌 📱.

#### The actions

| Action | In short |
|---|---|
| A. Hire | Put an employee into your team (or upgrade one) |
| B. Ship | Put a feature or module into your repository |
| C. Sell | Take a contract from the market and get paid |
| D. Book hours | Draw 1 card (billable: 2) |
| E. Close tickets | Get rid of 🎫 (once per quarter without an action) |
| F. Standardize | Remove 1 🔧, gain 1★ |
| G. Use an ability | Use an ability marked [Action] |

**A. Hire / Einstellen**

Play a card from your hand into your team and pay its hire cost.
- At most **5 employees** (excluding the role card). You may fire one (discard it) to make room.
- **Upgrade** (instead of a new hire): replace one of your employees with a hand card **of the same type** (e.g. Consultant → Consultant) whose hire cost is **equal or higher**. Pay only the **difference, but at least 1**. Discard the old employee. The new one takes over its place and state: if the old one was exhausted, the new one is too.
- Your role card can't be upgraded.

> **Example:** a Junior Developer (hire cost 1) works in your team. You have a Senior Developer (hire cost 3) in hand. Instead of hiring it, you upgrade: the Senior replaces the Junior, you pay 3 − 1 = 2 cards, and the Junior is discarded.

**B. Ship / Entwickeln**

Exhaust a **Standard Dev** whose skills include at least one of the feature's tech icons. Any Standard Dev can ship a **module**. Pay the ship cost and put the card **sideways** in your repository: it's **pending** until the next Service Release (Review).

> **Example:** your Senior Developer has 🗺 and 📊. It can ship a feature with 🗺, but not one that only shows 📱. It can always ship the Gas module 🔥.

**C. Sell / Verkaufen**

Take a contract from the market. Requirements:
- **Sectors:** every sector icon on the contract must be in the released product. *Exceptions only through special abilities and the Project Development role.*
- **Tech:** every tech icon must be covered. Icons are counted: 📊📊 needs two 📊 in the product.

You can cover missing **tech** icons (sector icons can't be covered):
- **Consultant** (no 🔧): exhaust a Consultant with that skill. It covers 1 tech icon **that BIS already has at least once** (i.e. an extra copy). Consultants **can't cover 🔌**, nor an icon BIS doesn't have yet. *"You can only configure what's already there."*
- **Project Dev** (with 🔧): exhaust a Project Dev with that skill. It covers 1 tech icon, and you place **1 🔧** on the contract.

Then get paid:
- Draw cards equal to the contract's **license fee**.
- If it carries any 🔧: draw **project payout × number of 🔧** in addition.

Place the contract in your customer area. Don't refill the market until the Retro. You may exhaust any number of **Sales** employees while selling to use their bonuses.

> **Example:** BIS consists of the BIS Core (⚡ 💧 🗺 📊) and one released 📊 feature. A contract needs ⚡ and 🗺 🗺 📊 📱; license fee 2, project payout 2.
>
> The sector ⚡ is there, so is 📊. For the second 🗺 you exhaust a Consultant with 🗺 (BIS already has 🗺 once). BIS has no 📱 at all, so a Project Dev with 📱 has to step in: 1 🔧 on the contract.
>
> You draw 2 cards license fee + 2 × 1 card project payout = **4 cards**.

**D. Book hours / Stunden buchen**

Draw **1 card**. If you exhaust a Project Dev or Consultant ("billable!"), draw **2** instead.

**E. Close tickets / Tickets schließen**

Exhaust a **Support** employee and remove as many 🎫 from yourself as it shows.

*Once per quarter for free:* you may close tickets **once per quarter without spending an action**, at any time during your turn. Exhaust a Support employee as usual; all abilities apply (e.g. the Support role's +1 🎫 and +1★ per 🎫). *"Quickly fixed it between two meetings."*

**F. Standardize / Standardisieren**

Exhaust a **Standard Dev** and pay 1 card: remove **1 🔧** from any contract, yours or another player's. Gain **1★**. *("Move it into the standard.")*

**G. Use an ability**

Some employees have an ability marked **[Action]**. Exhaust them to use it.

**Free abilities** (marked **[Free]**, e.g. Project Managers) can be used at any time during your turn and don't cost an action. The same goes for the once-per-quarter free ticket close (action E).

**Pass:** you may pass an action (no effect).

### 4.3 Review

The Review has four steps.

#### Step 1: Service Release

If any pending cards exist, turn them all upright: they are now part of BIS.

- **Duplicate modules:** a module whose sector was already in BIS when it's released scores only **1★** at game end. Turn it 180° as a reminder. If two modules of the same sector are released together, the one shipped first scores fully.
- **Duplicate features** ("nobody needs a third one"): a feature whose tech icons **BIS already has at least twice each** when it's released also scores only **1★**. Turn it 180° as well. Released together: in the order they were shipped. Features with 0★ or 1★ are not affected.

> **Example:** BIS has 📱📱 (from two released features) and one 🔌. A new 📱 feature is a duplicate and scores only 1★. A new 📱🔌 feature is not, because there's only one 🔌 so far.

#### Migration (part of the Service Release)

Right after the release, customizations are migrated:
- For each 🔧 you hold: **pay 1 card or take 1 🎫** (your choice, per token). **In Q4, migration can only be paid in 🎫.**
- **National** customers: each 🔧 costs **2** cards or 2 🎫.
- **Data-model upgrade:** if the release contained **at least one 🧬** card (no matter how many), every 🔧 costs **double** this time, and every player who holds at least 1 contract takes **1 🎫** (migration scripts).

If there were no pending cards, there's no release and no migration.

> **Example:** you hold 3 🔧: two on normal contracts, one on a national one. The release contains a 🧬 card. The normal 🔧 cost 2 each, the national one 4, **8** in total. You could pay 5 cards and take 3 🎫, for example. On top of that you take 1 🎫 for the migration scripts.

*Tip: bundle data-model changes into one release. Just like in real life. Nobody does it in real life either.*

#### Step 2: Income

Each contract pays its **maintenance** value in cards.

#### Step 3: Escalation

A player with **4+ 🎫** gets **1 action fewer** next quarter.

#### Step 4: Retro

- Ready all exhausted employees.
- Discard down to **7 cards** in hand.
- Refill the market to players + 2 contracts.
- **New start player:** the player with the fewest ★ on the table (printed ★ on their active contracts + repository cards) starts the next quarter. Ties: of the tied players, the one sitting furthest clockwise from the current start player starts.

> **Example:** Anna was start player. Ben sits to her left, then Cem. On the table Anna has 9★, Ben and Cem 6★ each. Cem sits further clockwise from Anna than Ben, so Cem starts the next quarter.

**After the Q4 Review, the game ends.**

---

## 5. Quarters

| Quarter | Rule |
|---|---|
| **Q1 — Budget approval / Budgetfreigabe** | Each player draws 2 cards. |
| **Q2 — Trade fair season / Messezeit** | Reveal 1 extra contract into the market this quarter. |
| **Q3 — Summer holidays / Sommerurlaub** | Each player exhausts 1 employee of their choice (on vacation). |
| **Q4 — Year-end rally / Jahresendrallye** | Project payout +1 per 🔧 (customers must spend their budget). Every 🔧 placed this quarter also gives the placer 1 🎫 (go-live on Dec 23). Migration can only be paid in 🎫. Reveal **2 extra contracts** into the market. |

---

## 6. Special customer rules

| Keyword | Effect |
|---|---|
| **Can't you just quickly…? / Kann man nicht mal eben…?** | When taken, place 1 🔧 even on a pure license deal (no payout for it). |
| **Like the old system / Wie das Altsystem** | Must be taken with at least 1 🔧. |
| **Committee / Gremium** | Enters the market sideways. Can only be taken from the next quarter on. |
| **Funding deadline / Förderfrist** | If still in the market at the Retro of the quarter it appeared, discard it. |
| **Public tender / Ausschreibung** | To take it, additionally discard cards equal to the number of players. |
| **National / Bundesweit** | Each 🔧 costs double at migration. |
| **Pays in shares / Zahlt in Anteilen** | No license fee; higher ★. |

---

## 7. Game end & scoring (year-end close / Jahresabschluss)

Score on the pad:

| Source | ★ |
|---|---|
| Contracts (printed ★) | + |
| Features & modules **in your repository** (printed ★; duplicate modules and features 1★) | + |
| ★ tokens | + |
| Awards: winner **3★** (ties: each tied player **1★**). Nobody wins an award with a value of 0, except Ticket Hero | + |
| Every **3 cards** left in hand ("unpaid overtime") | +1 |
| Role bonus (Consulting: every 3 contracts without 🔧) | +1 |
| Each 🎫 | −1 |

**Tie-breakers:** fewest 🎫, then most cards in hand.

> **Example:** Ben has contracts worth 17★, repository cards worth 8★ (including a duplicate module that scores only 1★) and 3 ★ tokens. He wins one award alone (3★) and ties for a second (1★). His 7 cards in hand give 2★, his 4 🎫 cost 4★. Total: 17 + 8 + 3 + 3 + 1 + 2 − 4 = **30★**.

The winner is **Employee of the Year**. Everyone else gets a mug.

### Optional variant: Insolvency / Insolvenz

If at game end the players hold too many 🎫 combined (**2 players: 16+, 3 players: 22+, 4 players: 30+**), FIRM goes bankrupt. Only the player with the fewest 🎫 wins ("I always warned you").

---

## 8. Roles (quick reference)

Your role card is an employee of its role with all four tech skills 🗺 📊 🔌 📱.

| Role | Ability |
|---|---|
| **Standard Development / Standardentwicklung** | Shipping costs you 1 less (min. 0). **+1★ for every 2nd card you ship** (take a ★ token on your 2nd, 4th, 6th … ship). |
| **Project Development / Projektentwicklung** | **Your Project Devs may also cover a missing sector:** exhaust a Project Dev (any skill; not the Interface Specialist) per missing sector and place **2 🔧** on the contract. In data-model upgrades, your 🔧 count only **once** (not double). |
| **Sales / Vertrieb** | May take contracts missing 1 sector, **max. 1 such contract at a time**. Put it sideways: it pays and scores only once the module is released. Still missing at game end: −3★. When selling, your role card gives **+1 card** (Sales Rep cards: +2). |
| **Consulting / Beratung** | Your role card covers up to 2 tech icons without 🔧 (not 🔌; only icons BIS already has). **Game end: +1★ for every 3 of your contracts without 🔧** ("It's all configurable!"). |
| **Project Management / Projektleitung** | [Free] Once per quarter: ready 1 employee. At migration: ignore up to 2 of your 🔧. |
| **Support** | Each of your contracts pays +1 maintenance. Your Support employees close +1 🎫; +1★ per 🎫 you close. |

> **Example Project Development:** a contract needs 🔥, but BIS has no Gas module yet. You exhaust one of your Project Devs and place 2 🔧 on the contract: the sector counts as covered, and you draw the project payout for both 🔧 right away.

> **Example Sales:** a contract needs ♨, which BIS doesn't have yet. You take it anyway and put it sideways. As soon as someone releases a District Heating module, you turn it upright and only now draw its license fee. From then on it pays maintenance and scores its ★. If no ♨ module arrives by game end, you lose 3★.
