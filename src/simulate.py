"""Rules-v0.10 simulator for 'Ship It! / Raus damit!' with a simple greedy AI.

python src/simulate.py --seed 7                 -> writes simulations/sim_game_v<VERSION>_<n>p_seed7.md (full log)
python src/simulate.py --batch 500              -> statistics over many games
python src/simulate.py --batch 500 --exp        -> same with expansion E0.4 (roles, customers, events, awards)
      [--objectives] [--motto random|none|<key>]   optional expansion modules
"""
import argparse
import ast
import copy
import random
from collections import Counter

import build_cards as B
import expansion as X
import booster as BO
import booster2 as B2

SECT, TECH = "⚡🔥💧♨📡", "🗺📊🔌📱"
ALL_ICONS = SECT + TECH


def icons(s):
    return [c for c in (s or "").replace("️", "") if c in ALL_ICONS]


class Obj:
    def __init__(self, **kw):
        self.__dict__.update(kw)


# ------------------------------------------------------------------ card setup
def build_main(hotfix2=False):
    tops = [dict(name=en, role=role, cost=cost, skills=set(icons(s)), ability=ab)
            for en, de, role, cost, skills, ab in B.EMPLOYEES for s in skills]
    bots = B.BOTTOMS[:]
    random.Random(B.SEED).shuffle(bots)  # same pairing as the spreadsheet
    deck = [Obj(id=f"M{i:02d}", **t, btype=b[0], bname=b[1], bicons=icons(b[3]), ship=b[4], stars=b[5], dm=b[6])
            for i, (t, b) in enumerate(zip(tops, bots), 1)]
    if VARIANT["h2_basecopies"]:
        rnd = random.Random(7)
        deck += [Obj(**{**vars(rnd.choice(deck[:66])), "id": f"X{i:02d}"}) for i in range(VARIANT["h2_basecopies"])]
        return deck
    if hotfix2:  # Testfall T0.3: 24 more main-deck cards (booster2.py)
        deck += [Obj(id=c["id"], name=c["name"], role=c["role"], cost=c["cost"], skills=set(icons(c["skills"])), ability=c["ability"],
                     btype=c["btype"], bname=c["bname"], bicons=icons(c["bicons"]), ship=c["ship"], stars=c["stars"], dm=c["dm"])
                 for c in B2.main_cards() if c["id"] not in VARIANT["h2_drop"]]
        base_bots = [b for b in B.BOTTOMS]
        rnd = random.Random(99)
        for c in deck:
            if c.name == "Tech Lead":
                c.cost = VARIANT["tl_cost"]
            if c.name in VARIANT["h2_cost"]:
                c.cost = VARIANT["h2_cost"][c.name]
            if c.id in VARIANT["h2_skills"]:
                c.skills = set(icons(VARIANT["h2_skills"][c.id]))
            if c.id.startswith("TM") and (VARIANT["h2_plain"] or c.name in VARIANT["h2_off"]):
                c.name += " (plain)"
            if c.id in VARIANT["h2_mods"]:
                c.btype, c.bname, c.bicons, c.ship, c.stars, c.dm = "Module", "Test module", [VARIANT["h2_mods"][c.id]], 2, 3, False
            if c.id.startswith("TM") and VARIANT["h2_basebots"]:
                b = rnd.choice(base_bots)
                c.btype, c.bname, c.bicons, c.ship, c.stars, c.dm = b[0], b[1], icons(b[3]), b[4], b[5], b[6]
    return deck


def build_customers(exp=False):
    cs = list(B.CUSTOMERS) + (list(X.EXP_CUSTOMERS) if exp else [])
    return [Obj(id=f"C{i:02d}", name=c[0], type=c[2], sectors=icons(c[3]), tech=icons(c[4]), fee=c[5],
                payout=c[6], maint=c[7], stars=c[8], kw=c[9], appeared=None, avail_from=None)
            for i, c in enumerate(cs, 1)]


# Defaults = rules v0.4 (set below). v0.2: presale_limit=0, sales_role_bonus=2, q4_extra_market=0.
# v0.3: immediate_refill=False, catchup_all=False, projdev_dm_single=False.
VARIANT = dict(presale_limit=1, presale_fee_to_shipper=False, q4_catchup_start=False, sales_role_bonus=0, seat_cards=0, q4_extra_market=2,
               start_bonus=None, role_pick_forward=False, immediate_refill=False, q4_reverse_order=False, projdev_ignore=0, projdev_dm_single=False,
               catchup_all=False, projdev_payout_bonus=1,
               stddev_ship_star={2: 0, 3: 0, 4: 0}, q4_extra_by_n=None, q4_payout_bonus=1, q4_refill_by_n=None, consult_role_cap={},
               consult_review_card=0, consult_sale_star=0, consult_sale_card=0, consult_clean_star=0, consult_book_bonus=0)
VARIANT.update(immediate_refill="q4", catchup_all=True, projdev_dm_single=True)  # v0.4
VARIANT.update(immediate_refill=False, stddev_ship_star={2: 0.5, 3: 0.5, 4: 0.5, 5: 0.5})  # v0.5
VARIANT.update(consult_clean_star=0.5)  # v0.6
# Expansion E0.1 switches
VARIANT.update(qa_mode="action_both", qa_dm_immune=False, pm_mode="count", pm_star=1)
# Expansion E0.2 (for v0.8): QA may also test a contract with 🔧; Technical Project Lead's migration cap 4 (was 3)
VARIANT.update(qa_tools=True, tpl_mig_cap=4)
# Test switches (proposal after v0.6): Project Devs cover missing sectors for 2 🔧 each; opening market guarantees
# at least 2 contracts that BIS Core's sectors can serve.
VARIANT.update(projdev_sector=False, projdev_sector_tools=2, start_market_min=0,
               sector_role_only=False,      # only the Project Development role may cover sectors
               sector_no_payout=False,      # the sector 🔧 give no project payout (migration only)
               sector_once_per_q=False)     # at most one sector-covered sale per player and quarter
VARIANT.update(projdev_sector=True, sector_role_only=True, start_market_min=2)  # v0.7
# v0.8: Consultants only cover tech icons BIS already has (extra copies); features score full ★ only if used
# (per tech icon: as many features as the most demanding active contract needs beyond BIS Core, highest ★ first);
# Standard Development's features always score full; Consulting: +1★ per 3 clean contracts.
VARIANT.update(consult_depth=True, usage_scoring=True, std_full=True, consult_clean_star=1 / 3,
               usage_mode="player",     # each player checks only their own features ("global": all features compete)
               usage_ties="strict")     # exactly `slots` features per icon count fully ("all": ties at the cut-off count too)
# v0.9: usage scoring dropped again (too fiddly at the table). Instead "duplicate features" at release, like
# duplicate modules: a feature whose tech icons BIS already has at least twice each scores only 1★.
# Sales: role card gives +1 card when selling. Project Development: no extra card per 🔧 placed.
VARIANT.update(usage_scoring=False, std_full=False, feat_dup=2, feat_dup_std_exempt=False,
               sales_role_bonus=1, projdev_payout_bonus=0)
# Test switch (playtest feedback after v0.9): upgrade an employee to a hand card of the same role with equal or
# higher hire cost; pay the difference, min. 1 (Administration role: its −1 applies, min. 0).
VARIANT.update(upgrade=False, upgrade_min=1, upgrade_ai_bonus=0)
VARIANT.update(upgrade=True)  # v0.10
# Test switch (after v0.10): Q4 migration may also be paid with cards (AI then pays as many cards as it can,
# since a card in hand is worth only 1/3★ at game end but a 🎫 costs 1★).
VARIANT.update(q4_mig_cards=False)
VARIANT.update(post_review_sale=False)  # test: one more customer per player after the final review
VARIANT.update(support_agent_close=1, free_close=False, support_hire_early=False, free_close_role="full")  # test: Support Agent closes N; free close once per quarter; free_close_role: full | no_star | none
VARIANT.update(free_close=True)  # v0.11: once per quarter, closing tickets is a free action
VARIANT.update(team_award="count", team_obj="count", team_obj_min=5)
VARIANT.update(team_award_extra=False, team_obj_extra=False)
VARIANT.update(booster_awards=(), booster_objs=(), booster_events=())  # test: booster-pack cards (names from BOOSTER_*) added to the pools  # test: "Most Valuable Team" as an additional award / target agreement (team value >= team_obj_min, 3★)  # test: award "Team Player" / objective "Full Team" by team value (sum of printed hire costs) instead of head count
VARIANT.update(emp_score=None, emp_score_ai=0.9)  # test: employees in your team score at game end: None | "flat" (1★) | "cost" (★ = hire cost) | "half" (★ = hire cost / 2, rounded up) | "top3_1"/"top3_2" (cost 3+: 1★/2★) | "top4_2" (cost 4: 2★) | "over2" (★ = cost − 2)
CORE_SECTORS = {"⚡", "💧"}
CORE_TECH = Counter(c for c in B.CORE[2] if c in "🗺📊🔌📱")

# role name -> employee type the role card counts as, and the key used for the role ability
ROLE_TYPE = {r[0]: r[2] for r in B.ROLES} | {r[0]: r[2] for r in X.EXP_ROLES}
ROLE_KEYS = {r[0]: r[2] for r in B.ROLES} | {r[0]: r[3] for r in X.EXP_ROLES}
EXP_ROLE_TUPLES = [(r[0], r[1], r[2], r[4], r[6]) for r in X.EXP_ROLES]
# Role "Management" (Geschäftsführung, expansion "Testfall" (formerly "Hotfix 2"), booster2.py; switched on by --hotfix2). Setup: draw 2 extra
# awards, add 1 to the display. Game end: +ceo_bonus★ per award won. Tests: ceo_role = another employee type the role card
# counts as; ceo_pick = random | oracle (upper bound: picks the award it ends up winning).
VARIANT.update(ceo_role=None, ceo_pick="random", ceo_bonus=1)
# test: variant B "Prioritäten setzen" instead: each standup the CEO draws 2 events, plays 1, puts the other under the deck;
# + ceo_b_bonus★ at game end. ceo_pick random | oracle (plays both events out to game end, keeps the better one for the CEO).
VARIANT.update(ceo_mode="kpi", ceo_b_bonus=0, ceo_samples=3)
# Role "Training" (Testfall, formerly Hotfix 2 H0.2, counts as Consultant; switched on by --hotfix2, training=False leaves it out).
# [Free] once per quarter: promote without an action. +train_star★ per promotion of an employee with hire cost <= train_star_maxold.
VARIANT.update(training=True, train_free=True, train_star=1, train_star_maxold=1)
# Testfall T0.3: 24 main-deck cards (booster2.py) with --hotfix2; h2_cards=False leaves them out.
VARIANT.update(h2_cards=True)
# Tests (Project Development too strong with the 4 Tech Leads?): tl_bonus = cards per 🔧 a Tech Lead places; tl_max_tools = bonus only
# if the contract gets at most this many 🔧 (None = always); h2_drop = card IDs left out; tl_cost = his hire cost.
VARIANT.update(tl_bonus=1, tl_max_tools=None, h2_drop=(), tl_cost=3)
# Tests: h2_plain = Testfall employees without their abilities; h2_basebots = Testfall bottoms replaced by copies of base bottoms;
# h2_off = names of Testfall employees whose ability is switched off.
VARIANT.update(h2_plain=False, h2_basebots=False, h2_off=())
# Test: h2_basecopies = instead of the Testfall cards, add this many random copies of base-game main cards (deck-size effect).
VARIANT.update(h2_basecopies=0)
# Test: h2_mods = {card id: sector} turns these Testfall bottoms into modules (2/3★) of that sector.
VARIANT.update(h2_mods={})
# Test: seed_offset shifts the seeds of a batch (replicate a result with other random games).
VARIANT.update(seed_offset=0)
# Test: h2_cost = {employee name: hire cost}, h2_skills = {card id: skills} for Testfall cards.
VARIANT.update(h2_cost={}, h2_skills={})
# Test: tl_nobill = the Tech Lead (Testfall) can't book billable hours.
VARIANT.update(tl_nobill=False)
# Tests (balance of the Project Development role): projdev_dm_mode = "single" (rule: your 🔧 count once at data-model upgrades)
# | "noscript" (they count double like everyone's, but you take no 🎫 for migration scripts) | "half" (only every 2nd 🔧 of yours
# counts double, rounded down); sector_paid = how many of the sector 🔧 earn project payout (None = all).
VARIANT.update(projdev_dm_mode="single", sector_paid=None)
# sector_tix = 🎫 the Project Development role takes per sector it covers (base game v0.12: 1; before: 0).
# pd_replace: with Testfall (--hotfix2) the replacement role card is used: 3 🔧, 0 🎫 per sector (booster2.SECTOR_TOOLS).
VARIANT.update(sector_tix=1, pd_replace=True)
# Test (Technical Project Lead role): tpl_mig_per_contract = migration cap is 1 per active contract instead of tpl_mig_cap.
VARIANT.update(tpl_mig_per_contract=False)
# Tests: tpl_free_per_sale = at most this many free extra icons per sale; tpl_free_per_q = per quarter (None = unlimited).
VARIANT.update(tpl_free_per_sale=None, tpl_free_per_q=None)
# Test: tpl_mig_cap_2p = migration cap of the Technical Project Lead role with 2 players only (None = tpl_mig_cap; 99 = no cap).
VARIANT.update(tpl_mig_cap_2p=6)  # E0.6: "at most 4 (2 players: 6)"
# Test: tpl_ignore = instead of the cap, the Technical Project Lead role ignores up to this many of its 🔧 at migration (like Gantt Artist).
VARIANT.update(tpl_ignore=None)
# events an employee shields its owner from (Testfall main-deck cards)
EVENT_SHIELD = {"Merge Conflict": "DevOps Engineer", "Update During the Customer Demo": "DevOps Engineer"}
# Data Protection Officer (Testfall): once per game an event doesn't affect you (events that change the shared product,
# such as Release Postponed, Wrong Coordinate System or Intern Deletes the Test Database, still apply to everyone).
ROLE_TYPE[B2.ROLES[1][0]], ROLE_KEYS[B2.ROLES[1][0]] = B2.ROLES[1][2], B2.ROLES[1][3]


def emp_from_card(card):
    return Obj(name=card.name, role=card.role, skills=card.skills, ability=card.ability, card=card,
               is_role=False, exhausted=False, uses=2 if card.name == "After-Hours Hotfixer" else 1)


def emp_from_role(role_name):
    return Obj(name=f"{role_name} (role card)", role=ROLE_TYPE[role_name], skills=set(TECH), ability="ROLE",
               card=None, is_role=True, exhausted=False, uses=1)


# ------------------------------------------------------------------ game
# Booster-pack candidates (test only; see VARIANT booster_*). Mottos: market3, iface, hirecut, billable3 (via --motto).
BOOSTER_AWARDS = {
    "Treasurer": ("Kassenwart", "Most cards in hand at game end."),
    "Year-End Closer": ("Jahresendspurt", "Most ★ on your active contracts taken in Q4."),  # Testfall (booster2.py); was: most contracts in Q4 (too many ties)
    "Firefighter": ("Ticket-Feuerwehr", "Most 🎫 closed during the game."),
    "Fibre Pioneer": ("Glasfaser-Pionier", "Most contracts with 📡."),
}
BOOSTER_OBJS = {  # key: (EN, DE, stars)
    "closed3": ("Firefighting", "Feuerwehreinsatz", 3),
    "fibre2": ("Fibre Offensive", "Glasfaser-Offensive", 4),
    "q4two": ("Year-End Business", "Jahresendgeschäft", 3),
    "early2": ("Early Bird", "Früher Vogel", 4),
}
BOOSTER_EVENTS = {
    "Budget Cut": "Each player with 6+ cards in hand discards 2.",
    "Back from Parental Leave": "This quarter, hiring costs 1 less (min. 0).",
    "Customer Advisory Board": "Each player with at least 1 active contract draws 1 card.",
    "Feature Freeze": "This quarter, shipping costs +1.",
}


class Game:
    def __init__(self, seed, n_players=2, verbose=True, exp=False, objectives=False, motto=None, booster=False, hotfix2=False):
        self.rng = random.Random(seed)
        self.exp = exp
        # Project Development role: 🔧 and 🎫 per covered sector (base v0.12: 2 + 1; Testfall replacement card: 3 + 0)
        tf = hotfix2 and VARIANT["pd_replace"]
        self.sector_tools = B2.SECTOR_TOOLS[0] if tf else VARIANT["projdev_sector_tools"]
        self.sector_tix = B2.SECTOR_TOOLS[1] if tf else VARIANT["sector_tix"]
        if motto == "random":
            motto = self.rng.choice(list(X.MOTTOS) + (BO.MOTTOS if booster else []))[4]
        self.motto = motto
        self.seed, self.verbose = seed, verbose
        self.log_lines = []
        self.n = n_players
        self.actions_base = 4 if n_players == 2 else 3
        self.deck = build_main(hotfix2 and VARIANT["h2_cards"])
        self.rng.shuffle(self.deck)
        self.discard = []
        self.cdeck = build_customers(exp)
        self.rng.shuffle(self.cdeck)
        self.events = [Obj(name=e[0], effect=e[2]) for e in B.EVENTS + (X.EXP_EVENTS if exp else [])]
        self.events += [Obj(name=k, effect=BOOSTER_EVENTS[k]) for k in VARIANT["booster_events"]]
        if booster:  # mini expansion "Hotfix" (booster.py)
            self.events += [Obj(name=e[0], effect=e[2]) for e in BO.EVENTS]
        self.rng.shuffle(self.events)
        awards = list(B.AWARDS) + ([a[:3] for a in X.EXP_AWARDS] if exp else [])
        awards += [(k, BOOSTER_AWARDS[k][0], BOOSTER_AWARDS[k][1]) for k in VARIANT["booster_awards"]]
        if booster:
            awards += [a[:3] for a in BO.AWARDS]
        if hotfix2:  # expansion "Testfall" (formerly "Hotfix 2") (booster2.py): its award joins the pool
            awards += [a[:3] for a in B2.AWARDS]
        if VARIANT["team_award_extra"]:
            awards.append(("Most Valuable Team", "Wertvollstes Team", "Highest total hire cost of your employees."))
        self.rng.shuffle(awards)
        self.awards = awards[:4 if motto == "awards4" else 3]
        self.award_pool = awards[len(self.awards):]
        self.ceo_cands = []
        self.market = []
        self.q = 0
        self.event = None
        self.release_counter = 0
        self.first_sale_done = False
        self.stats = Counter()

        roles = list(B.ROLES) + (EXP_ROLE_TUPLES if exp else [])
        if VARIANT["ceo_role"]:
            ROLE_TYPE[B2.ROLES[0][0]], ROLE_KEYS[B2.ROLES[0][0]] = VARIANT["ceo_role"], "CEO"
            roles.append((B2.ROLES[0][0], B2.ROLES[0][1], VARIANT["ceo_role"], "", ""))
        if hotfix2 and VARIANT["training"]:
            roles.append((B2.ROLES[1][0], B2.ROLES[1][1], B2.ROLES[1][2], "", ""))
        self.rng.shuffle(roles)
        self.players = []
        picks = []
        if 2 * n_players <= len(roles):
            for i in range(n_players):
                offer = roles[2 * i:2 * i + 2]
                picks.append((offer, self.rng.choice(offer)))
        else:  # 4 players: deal 1 each, 2 face up; in reverse seat order each may swap with a face-up role
            dealt, face_up = roles[:n_players], roles[n_players:]
            for i in (range(n_players) if VARIANT["role_pick_forward"] else reversed(range(n_players))):
                options = [dealt[i]] + face_up
                choice = self.rng.choice(options)
                if choice is not dealt[i]:
                    face_up[face_up.index(choice)] = dealt[i]
                picks.append(((dealt[i], choice), choice))
            if not VARIANT["role_pick_forward"]:
                picks.reverse()
        for i, (offer, pick) in enumerate(picks):
            p = Obj(name=f"P{i + 1}", role=pick[0], role_key=ROLE_KEYS[pick[0]], hand=[], team=[emp_from_role(pick[0])],
                    repo=[], contracts=[], tickets=0, stars=0, actions=self.actions_base, shipped=False, hack_used=False,
                    role_once=True, sold_q=Counter(), objective=None)
            self.players.append(p)
            self.log(f"- **{p.name}** is offered *{offer[0][0]}* / *{offer[1][0]}* and keeps **{pick[0]}**.")
        ceo = [p for p in self.players if p.role_key == "CEO"]
        if ceo and VARIANT["ceo_mode"] == "kpi" and len(self.award_pool) >= 2:
            self.ceo_cands = self.award_pool[:2]
            if VARIANT["ceo_pick"] == "random":
                self.awards.append(self.rng.choice(self.ceo_cands))
                self.ceo_cands = []
            self.stats["ceo_games"] += 1
        for i, p in enumerate(self.players):
            p.hand = self.draw((7 if motto == "start7" else 5) + i * VARIANT["seat_cards"]
                               + (VARIANT["start_bonus"][i] if VARIANT["start_bonus"] else 0))
        if objectives:
            objs = list(X.OBJECTIVES)
            objs += [(BOOSTER_OBJS[k][0], BOOSTER_OBJS[k][1], "", "", BOOSTER_OBJS[k][2], k) for k in VARIANT["booster_objs"]]
            if booster:
                objs += list(BO.OBJECTIVES)
            if VARIANT["team_obj_extra"]:
                objs.append(("Valuable Team", "Wertvolles Team", "Team value at least 5.", "Teamwert mindestens 5.", 3, "teamval"))
            self.rng.shuffle(objs)
            for i, p in enumerate(self.players):
                p.objective = self.rng.choice(objs[2 * i:2 * i + 2])
                for o in objs[2 * i:2 * i + 2]:
                    self.stats[f"obj_dealt_{o[5]}"] += 1
                self.log(f"- {p.name} keeps objective *{p.objective[0]}* ({p.objective[2]})")
        self.start = 0

    # ---------------- utilities
    def log(self, s=""):
        if self.verbose:
            self.log_lines.append(s)

    def draw(self, k):
        out = []
        for _ in range(k):
            if not self.deck:
                if not self.discard:
                    break
                self.deck, self.discard = self.discard, []
                self.rng.shuffle(self.deck)
                self.log("  - *(main deck reshuffled)*")
                self.stats["reshuffles"] += 1
            out.append(self.deck.pop())
        return out

    def give(self, p, k, why):
        if k <= 0:
            return
        cards = self.draw(k)
        p.hand += cards
        self.log(f"  - {p.name} draws {len(cards)} ({why}).")

    def other(self, p):
        return [o for o in self.players if o is not p]

    def tools(self, p):
        return sum(c.tools for c in p.contracts)

    def mig_units(self, p):
        return sum(c.tools * (2 if "National" in c.c.kw else 1) for c in p.contracts)

    def released(self, name):
        return any(r.card.bname == name and not r.pending and not r.facedown for p in self.players for r in p.repo)

    def hand_limit(self, p):
        return (5 if self.motto == "hand5" else 7) + (2 if p.role_key == "Admin" else 0)

    def hire_cost(self, p, c):
        cost = c.cost - (1 if p.role_key == "Admin" else 0) - (1 if self.motto == "hirecut" else 0) - (1 if self.has(p, "HR Officer") else 0) \
            - (1 if self.event and self.event.name == "Back from Parental Leave" else 0)
        return max(0, cost) + (1 if self.ev_hits(p, "Skills Shortage") else 0)

    def product(self, with_pending=False, p=None):
        cnt = Counter(icons(B.CORE[2]) + (["🔌"] if self.motto == "cloud" else []))  # BIS Core
        for p in self.players:
            for r in p.repo:
                if r.facedown or (r.pending and not with_pending):
                    continue
                cnt.update(r.card.bicons)
        if self.event and self.event.name == "Dead Zone" and not self.released("Offline Mode") and (p is None or self.ev_hits(p, "Dead Zone")):
            cnt["📱"] = 0
        return cnt

    def card_desc(self, c):
        dm = " 🧬" if c.dm else ""
        return f"{c.name} [{c.role}, {''.join(sorted(c.skills)) or '–'}, cost {c.cost}] / {c.bname} [{''.join(c.bicons)}{dm}, ship {c.ship}, ★{c.stars}]"

    @staticmethod
    def has(p, name):
        return any(e.name == name for e in p.team)

    def ev_hits(self, p, name):
        """The current event is `name` and affects p (Testfall: DevOps Engineer shields some; Data Protection Officer once per game)."""
        return bool(self.event) and self.event.name == name and not (name in EVENT_SHIELD and self.has(p, EVENT_SHIELD[name])) \
            and getattr(p, "ev_immune_q", None) != self.q

    def dpo_worth(self, p, ev):
        """AI: use the Data Protection Officer on this event? Only when it clearly hurts p."""
        if ev == "Headhunter Calls":
            m = max(len(o.team) for o in self.players)
            return len(p.team) == m and m > 1
        if ev == "License Audit":
            m = max(len(o.contracts) for o in self.players)
            return m > 0 and len(p.contracts) == m and len(p.hand) >= 2
        if ev == "Budget Cut":
            return len(p.hand) >= 6
        if ev == "Penetration Test":
            return any("🔌" in c.c.tech for c in p.contracts) and not self.released("Single Sign-On")
        if ev == "Excavator Finds the Cable":
            return any("🗺" in c.c.tech for c in p.contracts) and self.q >= 3
        if ev == "Autumn Storm":
            return any(set(c.c.sectors) & {"⚡", "📡"} for c in p.contracts) and not any("Tree assessment" in c.c.kw for c in p.contracts)
        return ev in ("New Regulation", "Dead Zone") and self.q >= 3

    def sales_bonus(self, p, e, con):
        """(cards, ★) a ready Sales employee adds when you sell `con`."""
        if e.name == "Sales Rep":
            return 2, 0
        if e.is_role and e.role == "Sales":
            return VARIANT["sales_role_bonus"], 0
        if e.name == "Key Account Manager":
            return 1, (1 if con.stars >= 4 else 0)
        if e.name in ("Authorized Signatory", "Partner Manager"):
            return 1, 0
        if e.name == "Bid Manager":
            return (2, 1) if "Public tender" in con.kw else (1, 0)
        return 0, 0

    @staticmethod
    def tech_lead_cards(plan):
        if not plan.tools or (VARIANT["tl_max_tools"] is not None and plan.tools > VARIANT["tl_max_tools"]):
            return 0
        return VARIANT["tl_bonus"] * min(plan.tools, sum(e.name == "Tech Lead" for e in plan.used))

    def tender_cost(self, p, con):
        return self.n if "Public tender" in con.kw and not self.has(p, "In-House Counsel") else 0

    def ready(self, p, role=None):
        return [e for e in p.team if not e.exhausted and (role is None or e.role == role)]

    def exhaust(self, p, e):
        e.uses -= 1
        if e.uses <= 0:
            e.exhausted = True
        if e.name == "Working Student":
            p.team.remove(e)
            self.discard.append(e.card)
            self.log(f"  - Working Student leaves (semester ends).")

    @staticmethod
    def emp_points(card):
        """Test switch emp_score: ★ an employee card in your team scores at game end (role cards score nothing)."""
        mode = VARIANT["emp_score"]
        if not mode:
            return 0
        return {"flat": 1, "cost": card.cost, "half": (card.cost + 1) // 2,
                # only expensive employees score: hire cost 3+ / exactly 4 (Old Colleague, Industry Expert)
                "top3_1": 1 if card.cost >= 3 else 0, "top3_2": 2 if card.cost >= 3 else 0,
                "top4_2": 2 if card.cost >= 4 else 0, "over2": max(0, card.cost - 2)}[mode]

    # ---------------- hand valuation & paying
    def role_need(self, p, role):
        cnt = Counter(e.role for e in p.team)
        if role == "Standard Dev":
            return [1.0, 0.6][cnt[role]] if cnt[role] < 2 else 0.2
        if role in ("Project Dev", "Consultant"):
            k = cnt["Project Dev"] + cnt["Consultant"]
            return [0.9, 0.6, 0.35][k] if k < 3 else 0.1
        if role == "Sales":
            return 0.5 if cnt[role] == 0 else 0.15
        if role == "Support":
            if VARIANT["support_hire_early"] or VARIANT["free_close"] or VARIANT["support_agent_close"] > 1:  # stronger Support cards: worth hiring before the tickets pile up
                return 0.6 if (p.tickets >= 1 or self.q <= 2) and cnt[role] == 0 else 0.2
            return 0.6 if p.tickets >= 2 and cnt[role] == 0 else 0.2
        return 0.3 if len(p.team) >= 3 else 0.1

    def keep_value(self, p, c):
        return c.stars + 0.3 * len(c.bicons) + (1.0 if self.role_need(p, c.role) >= 0.5 else 0) + self.rng.random() * 0.3

    def pay(self, p, k, exclude=None, why="cost"):
        if k <= 0:
            return True
        pool = [c for c in p.hand if c is not exclude]
        if len(pool) < k:
            return False
        pool.sort(key=lambda c: self.keep_value(p, c))
        for c in pool[:k]:
            p.hand.remove(c)
            self.discard.append(c)
        self.log(f"  - {p.name} pays {k} card(s) for {why}: {', '.join(c.bname for c in pool[:k])}.")
        return True

    def take_tickets(self, p, k, why):
        if k > 0:
            p.tickets += k
            self.stats["tickets"] += k
            self.log(f"  - {p.name} takes {k} 🎫 ({why}) → {p.tickets} 🎫.")

    # ---------------- selling
    def plan_sale(self, p, con, sector_by_pd=False):
        if self.q + (1 if getattr(self, "final_sale", False) else 0) < (con.avail_from or 0) and not self.has(p, "In-House Counsel"):
            return None
        presales = [e for e in self.ready(p) if e.name == "Pre-Sales Demo Magician"]
        prod = self.product(with_pending=bool(presales) or "Pilot customer" in con.kw, p=p)
        req = list(con.tech) + (["📊"] if self.ev_hits(p, "New Regulation") else [])
        missing = list((Counter(req) - prod).elements())
        miss_sect = [s for s in set(con.sectors) if prod[s] == 0]
        avail = self.ready(p)
        used, tools, tix, presale = [], 0, 0, None
        cap = {}
        for e in avail:
            if e.role == "Consultant":
                cap[id(e)] = VARIANT["consult_role_cap"].get(self.n, 2) if e.is_role else 1
            elif e.name == "Interface Specialist":
                cap[id(e)] = 2
            elif e.role == "Project Dev":
                cap[id(e)] = e.uses
            if p.role_key == "TPL" and e.role == "Project Dev" and self.tpl_frees_left(p) > 0:
                cap[id(e)] += 1  # TPL: each Project Dev covers 1 extra icon without an extra 🔧

        def mark(e):
            if e not in used:
                used.append(e)

        sect_cov = 0
        if miss_sect and sector_by_pd:  # variant: each missing sector = 1 Project Dev use + 2 🔧
            if (VARIANT["sector_role_only"] and p.role_key != "Project Dev") or                     (VARIANT["sector_once_per_q"] and getattr(p, "sector_q", None) == self.q):
                return None
            for sct in miss_sect:
                pds = sorted((e for e in avail if e.role == "Project Dev" and e.name != "Interface Specialist"
                              and cap.get(id(e), 0) > 0), key=lambda e: e.name == "Script Wizard")
                if not pds:
                    return None
                e = pds[0]
                cap[id(e)] -= 1
                mark(e)
                tools += self.sector_tools
                tix += (e.name == "Script Wizard") + self.sector_tix
                sect_cov += 1
            miss_sect = []
        elif sector_by_pd:
            return None  # identical to the normal plan
        if miss_sect:
            if len(miss_sect) > 1:
                return None
            ie = [e for e in avail if e.name == "Industry Expert"]
            if ie:
                mark(ie[0])
            elif p.role_key == "Sales" and (self.q <= 2 or any(miss_sect[0] in c.bicons for c in p.hand)) and                     (not VARIANT["presale_limit"] or sum(not c.active for c in p.contracts) < VARIANT["presale_limit"]):
                presale = miss_sect[0]
            else:
                return None
        if presales and any(r.pending for o in self.players for r in o.repo):
            mark(presales[0])

        def can(e, icon):
            if cap.get(id(e), 0) <= 0:
                return False
            if e.role == "Consultant":  # v0.2: role card no longer covers 🔌; v0.8: only icons BIS already has
                return icon != "🔌" and (e.is_role or icon in e.skills) and (not VARIANT["consult_depth"] or prod[icon] > 0)
            if e.name == "Interface Specialist":
                return icon == "🔌"
            return e.is_role or icon in e.skills

        missing.sort(key=lambda i: i != "🔌")  # hardest first
        tpl_free = min(VARIANT.get("tpl_free_per_sale") or 99, self.tpl_frees_left(p))  # TPL: free extra icons (99 = one per Project Dev)
        tpl_free0 = tpl_free
        for icon in missing:
            cons = [e for e in avail if e.role == "Consultant" and can(e, icon)]
            devs = sorted((e for e in avail if e.role == "Project Dev" and can(e, icon)),
                          key=lambda e: e.name == "Script Wizard")
            if cons:
                e = cons[0]
            elif devs:
                e = devs[0]
                if p.role_key == "TPL" and e in used and tpl_free > 0:
                    tpl_free -= 1
                else:
                    tools += 1
                    if e.name == "Script Wizard":
                        tix += 1
            else:
                return None
            cap[id(e)] -= 1
            mark(e)
        if "Like the old system" in con.kw and tools == 0:
            pd = [e for e in avail if e.role == "Project Dev" and cap.get(id(e), 0) > 0]
            if not pd:
                return None
            mark(pd[0])
            tools += 1
        return Obj(used=used, tools=tools, tix=tix, presale=presale, sect_cov=sect_cov, tpl_frees=tpl_free0 - tpl_free)

    def tpl_frees_left(self, p):
        if VARIANT["tpl_free_per_q"] is None:
            return 99
        return VARIANT["tpl_free_per_q"] - (getattr(p, "tpl_used", 0) if getattr(p, "tpl_q", None) == self.q else 0)

    def paid_tools(self, plan):
        """🔧 that earn project payout (variant: sector 🔧 may earn none)."""
        if VARIANT["sector_no_payout"]:
            return plan.tools - getattr(plan, "sect_cov", 0) * self.sector_tools
        if VARIANT["sector_paid"] is not None:
            return plan.tools - getattr(plan, "sect_cov", 0) * (self.sector_tools - VARIANT["sector_paid"])
        return plan.tools

    def payout_rate(self, con):
        r = con.payout + (VARIANT["q4_payout_bonus"] if self.q == 4 else 0)
        if self.event and self.event.name == "Funding Deadline" and "📡" in con.sectors:
            r += 2
        if self.event and self.event.name == "Municipal Heat Planning" and "♨" in con.sectors:
            r += 2
        return r

    def sale_value(self, p, con, plan):
        reviews_left = 0 if getattr(self, "final_sale", False) else 5 - self.q
        tender = self.tender_cost(p, con)
        if len(p.hand) < tender:
            return None
        cards = con.fee + self.paid_tools(plan) * self.payout_rate(con) + (con.maint + (p.role_key == "Support")) * reviews_left
        if p.role_key == "Project Dev":
            cards += self.paid_tools(plan) * VARIANT["projdev_payout_bonus"]
        sales_bonus = sum(self.sales_bonus(p, e, con)[0] + 2 * self.sales_bonus(p, e, con)[1] for e in self.ready(p, "Sales"))
        if plan.tools:  # Testfall: Tech Lead +1 card; Change Manager removes a 🔧 again
            sales_bonus += self.tech_lead_cards(plan)
        cm = any(e.name == "Change Manager" for e in plan.used) and (plan.tools or any(c.tools for c in p.contracts))
        mig = 0 if getattr(self, "final_sale", False) else plan.tools * (2 if "National" in con.kw else 1) * max(0, 4 - self.q) * 0.6
        q4_tix = plan.tools if self.q == 4 else 0
        extra_tool = 1 if "Can't you just quickly" in con.kw else 0
        v = con.stars + 0.45 * (cards + sales_bonus) - 0.6 * mig - 0.35 * len(plan.used) - plan.tix - q4_tix \
            - 0.45 * tender - 0.6 * extra_tool * max(0, 4 - self.q)
        if p.role_key == "Consultant" and plan.tools == 0 and not plan.presale:
            v += VARIANT["consult_clean_star"]
        if p.role_key == "Consultant" and any(e.role == "Consultant" for e in plan.used):
            v += VARIANT["consult_sale_star"] + 0.45 * (VARIANT["consult_sale_card"] + VARIANT["consult_review_card"] * reviews_left)
        if "Partner" in con.kw and not self.has(p, "In-House Counsel"):
            v -= 0.8 * max(0, reviews_left - 1)
        if "Partner" in con.kw and self.has(p, "Partner Manager"):
            v += 0.45 * reviews_left
        if cm:
            v += 1 + 0.6 * max(0, 4 - self.q)
        if p.role_key == "TPL":
            v += 0.6 * mig  # migration cost is capped
        if plan.presale:
            v = con.stars * 0.6 - 0.35 * len(plan.used)
        return v

    def do_sell(self, p, con, plan):
        self.market.remove(con)
        refill_mode = VARIANT["q4_refill_by_n"].get(self.n, VARIANT["immediate_refill"]) if VARIANT["q4_refill_by_n"] else VARIANT["immediate_refill"]
        if refill_mode is True or (refill_mode == "q4" and self.q == 4):
            self.refill(self.q)
        active = plan.presale is None
        consulted = any(e.role == "Consultant" for e in plan.used)
        pioneer = not any(set(con.sectors) & {s for o in self.players for x in o.contracts for s in x.c.sectors}) and bool(con.sectors)
        c = Obj(c=con, tools=plan.tools, active=active, missing=plan.presale, consulted=consulted, q_sold=self.q, pioneer=pioneer)
        if p.role_key == "Consultant" and consulted:
            if VARIANT["consult_sale_star"]:
                p.stars += VARIANT["consult_sale_star"]
                self.log(f"  - Consulting role: +{VARIANT['consult_sale_star']}★ (consulted sale).")
            if VARIANT["consult_sale_card"]:
                p.hand += self.draw(VARIANT["consult_sale_card"])
                self.log(f"  - Consulting role: +{VARIANT['consult_sale_card']} card(s) (consulted sale).")
        p.contracts.append(c)
        p.sold_q[self.q] += 1
        self.stats[f"sales_q{self.q}"] += 1
        if plan.sect_cov:
            p.sector_q = self.q
            self.stats["sector_by_projdev"] += plan.sect_cov
            self.log(f"  - Project Dev covers {plan.sect_cov} missing sector(s) for {plan.sect_cov * self.sector_tools} 🔧.")
        names = ", ".join(e.name for e in plan.used) or "product only"
        kind = "presale (sideways)" if not active else ("custom deal" if plan.tools else "license deal")
        self.log(f"- **{p.name} sells** {con.name} ({''.join(con.sectors)} + {''.join(con.tech)}, ★{con.stars}) as **{kind}**; uses: {names}.")
        for e in plan.used:
            self.exhaust(p, e)
        if self.tender_cost(p, con):
            self.pay(p, self.n, why="public tender")
        if c.tools:
            self.log(f"  - places {c.tools} 🔧.")
        if active:
            self.give(p, con.fee + self.paid_tools(plan) * self.payout_rate(con), "license fee + project payout")
        if p.role_key == "Project Dev" and self.paid_tools(plan):
            self.give(p, self.paid_tools(plan) * VARIANT["projdev_payout_bonus"], "Project Development role")
        if "Can't you just quickly" in con.kw:
            c.tools += 1
            self.log("  - 'Can't you just quickly…?': +1 🔧 without payout.")
        self.take_tickets(p, plan.tix, "Script Wizard")
        if self.q == 4 and plan.tools:
            self.take_tickets(p, plan.tools, "Q4 go-live on Dec 23")
        for e in self.ready(p, "Sales"):
            k, st = self.sales_bonus(p, e, con)
            if e.is_role or k or st:
                self.exhaust(p, e); self.give(p, k, f"{e.name}")
                if st:
                    p.stars += st
                    self.log(f"  - {e.name}: +{st}★.")
        tl = self.tech_lead_cards(plan)
        if getattr(plan, "tpl_frees", 0):
            p.tpl_used = (p.tpl_used if getattr(p, "tpl_q", None) == self.q else 0) + plan.tpl_frees
            p.tpl_q = self.q
        if tl:
            self.give(p, tl, "Tech Lead")
        if any(e.name == "Change Manager" for e in plan.used):
            own = [x for x in p.contracts if x.tools]
            if own:
                x = max(own, key=lambda x: "National" in x.c.kw)
                x.tools -= 1
                self.stats["change_manager"] += 1
                self.log(f"  - Change Manager: −1 🔧 on {x.c.name}.")
        if self.ev_hits(p, "Update During the Customer Demo") and not self.first_sale_done:
            self.take_tickets(p, 1, "update during the customer demo")
        self.first_sale_done = True

    # ---------------- shipping
    def unmet_demand(self, bicons):
        prod = self.product(with_pending=True)
        v = 0
        for icon in bicons:
            need = 0
            for con in self.market:
                if icon in SECT and icon in con.sectors and prod[icon] == 0:
                    need += 1
                elif icon in TECH and con.tech.count(icon) > prod[icon]:
                    need += 1
            v += min(need, 3) * 0.5
        return v

    def ship_options(self, p):
        opts = []
        devs = self.ready(p, "Standard Dev")
        any_pending = any(r.pending for o in self.players for r in o.repo)
        dm_pending = any(r.pending and r.card.dm for o in self.players for r in o.repo)
        for c in p.hand:
            for e in devs:
                if c.btype == "Feature" and not (set(c.bicons) & self.ship_skills(p, e)):
                    continue
                cost = c.ship
                if p.role_key == "Standard Dev":
                    cost -= 1
                if e.name == "Data Model Architect" and c.dm:
                    cost = 0
                if e.name == "App Developer" and "📱" in c.bicons:
                    cost -= 1
                cost = max(0, cost) + (1 if self.ev_hits(p, "Feature Freeze") else 0)
                if self.event and self.event.name == "Hackathon" and not p.hack_used:
                    cost = 0
                if len(p.hand) - 1 < cost:
                    continue
                opp_mig = sum(self.mig_units(o) for o in self.other(p))
                my_mig = self.mig_units(p)
                v = self.expected_stars(p, c) + self.unmet_demand(c.bicons) - 0.3 * cost - 0.4                    + (VARIANT["stddev_ship_star"].get(self.n, 0) if p.role_key == "Standard Dev" else 0)
                if not any_pending:
                    v += 0.4 * (opp_mig - my_mig)
                if c.dm and not dm_pending:
                    old = any(x.name.startswith("The Colleague Who Understands") for x in p.team)
                    v += 0.6 * (opp_mig - my_mig) + 0.7 * sum(1 for o in self.other(p) if o.contracts) \
                        - (0.7 if p.contracts and not old else 0)
                if p.role_key == "ProdMgmt" and self.roadmap_hit(c):
                    v += VARIANT["pm_star"] + 0.45 * VARIANT.get("pm_draw", 0)
                if self.ship_draw(c, e):
                    v += 0.45
                if e.name == "Software Architect" and c.dm and p.contracts:
                    v += 0.7
                opts.append((v, c, e, cost))
        return opts

    def ship_skills(self, p, e):
        """Testfall: the Head of Development may also ship with the skills of your other Standard Devs."""
        if e.name != "Head of Development":
            return e.skills
        return set(e.skills).union(*(x.skills for x in p.team if x is not e and x.role == "Standard Dev"))

    def feature_redundant(self, p, c, prod):
        """Release-time variant: a feature whose tech icons BIS already has >= feat_dup times each scores only 1★."""
        t = VARIANT.get("feat_dup", 0)
        if not t or c.btype != "Feature" or c.stars <= 1 or (VARIANT.get("feat_dup_std_exempt") and p.role_key == "Standard Dev"):
            return False
        icons = [i for i in c.bicons if i in TECH]
        return bool(icons) and all(prod[i] >= t for i in icons)

    def expected_stars(self, p, c):
        """AI estimate of a card's final ★ under v0.8 usage scoring."""
        if self.feature_redundant(p, c, self.product(with_pending=True)):
            return 1
        if not (VARIANT["usage_scoring"] and c.btype == "Feature" and c.stars > 1) \
                or (VARIANT["std_full"] and p.role_key == "Standard Dev"):
            return c.stars
        if id(c) in self.used_features(extra=(p, c)):
            return c.stars
        # a market contract that needs more of the icon may still make it useful later
        market_need = any(con.tech.count(i) - CORE_TECH[i] > 0 for con in self.market for i in c.bicons)
        return 1 + (0.5 * (c.stars - 1) if market_need else 0)

    def roadmap_hit(self, c):
        """Product Management: card brings an icon that a market contract needs and the product lacks."""
        prod = self.product()
        if VARIANT["pm_mode"] == "count":  # a market contract needs more of the icon than the product has
            return any(max([(con.sectors + con.tech).count(i) for con in self.market] or [0]) > prod[i] for i in c.bicons)
        need = {i for con in self.market for i in con.sectors + con.tech}
        return any(prod[i] == 0 and i in need for i in c.bicons)

    def ship_draw(self, c, e):
        """Testfall: Product Owner (roadmap card) and UX Designer (feature with 📱) draw 1 card when shipping."""
        return (e.name == "Product Owner" and self.roadmap_hit(c)) or (e.name == "UX Designer" and c.btype == "Feature" and "📱" in c.bicons)

    def do_ship(self, p, c, e, cost):
        if self.ship_draw(c, e):
            self.give(p, 1, e.name)
        if e.name == "Software Architect" and c.dm:
            p.arch_safe = True
        if p.role_key == "ProdMgmt" and self.roadmap_hit(c):
            p.stars += VARIANT["pm_star"]
            if VARIANT.get("pm_draw"):
                self.give(p, VARIANT["pm_draw"], "roadmap bonus")
            self.stats["roadmap_hits"] += 1
            self.log("  - Product Management: roadmap delivered, +1★.")
        if self.event and self.event.name == "Hackathon" and not p.hack_used:
            p.hack_used = True
        p.hand.remove(c)
        self.log(f"- **{p.name} ships** {c.bname} [{''.join(c.bicons)}{' 🧬' if c.dm else ''}, ★{c.stars}] with {e.name} (cost {cost}) → pending.")
        self.exhaust(p, e)
        self.pay(p, cost, why="shipping")
        p.repo.append(Obj(card=c, pending=True, facedown=False, order=None))
        p.shipped = True
        self.stats["ships"] += 1
        k = VARIANT["stddev_ship_star"].get(self.n, 0) if p.role_key == "Standard Dev" else 0
        if k:
            p.stars += k
            self.log(f"  - Standard Development role: +{k}★.")

    # ---------------- AI turn
    def free_abilities(self, p):
        for e in self.ready(p):  # Testfall: E-Learning Author, [Free] exhaust: draw 1 card (AI: with its last action)
            if e.name == "E-Learning Author" and getattr(p, "left", 0) <= 1:
                self.exhaust(p, e)
                self.give(p, 1, "E-Learning Author")
        tired = [e for e in p.team if e.exhausted and e.role in ("Standard Dev", "Project Dev", "Consultant")]
        if not tired:
            return
        for e in self.ready(p, "Project Manager"):
            if not tired:
                break
            if e.name == "Scrum Master" or e.name == "Project Manager" or e.is_role:
                t = tired.pop(0)
                self.exhaust(p, e)
                t.exhausted, t.uses = False, (2 if t.name == "After-Hours Hotfixer" else 1)
                self.log(f"- {p.name}: {e.name} readies {t.name} (free).")
        if p.role_key == "Project Manager" and p.role_once and tired:
            t = tired.pop(0)
            p.role_once = False
            t.exhausted = False
            self.log(f"- {p.name}: Project Management role readies {t.name} (free, once per quarter).")

    def take_action(self, p):
        self.free_abilities(p)
        sup = self.ready(p, "Support")
        if p.role_key == "Support" and VARIANT["free_close_role"] != "full":
            sup = [e for e in sup if not e.is_role]  # optional: keep the role Supportler for a ★-earning regular close
        if getattr(p, "free_close", False) and p.tickets and sup:
            p.free_close = False
            self.stats["free_close"] += 1
            self.log(f"  - free action (once per quarter):")
            self.act_close(p, max(sup, key=self.close_amount(p)), free=True)
        opts = []
        noise = lambda: self.rng.random() * 0.3
        for con in self.market:
            for plan in (self.plan_sale(p, con), self.plan_sale(p, con, True) if VARIANT["projdev_sector"] else None):
                if plan:
                    v = self.sale_value(p, con, plan)
                    if v is not None:
                        opts.append((v + noise(), "sell", (con, plan)))
        for v, c, e, cost in self.ship_options(p):
            opts.append((v + noise(), "ship", (c, e, cost)))
        if len(p.team) < 6:
            for c in p.hand:
                hc = self.hire_cost(p, c)
                if hc <= len(p.hand) - 1:
                    v = self.role_need(p, c.role) * (5 - self.q) / 4 * 3 + 0.3 * len(c.skills) - 0.4 * hc - 0.3
                    v += VARIANT["emp_score_ai"] * self.emp_points(c)
                    if c.name.startswith("The Colleague"):
                        v += 0.5
                    opts.append((v + noise(), "hire", c))
        if VARIANT["upgrade"]:
            upg = []
            for c in p.hand:
                for e in p.team:
                    if e.is_role or e.role != c.role or c.cost < e.card.cost:
                        continue
                    pay = self.upgrade_cost(p, e, c)
                    if pay > len(p.hand) - 1:
                        continue
                    gain = 0.3 * (len(c.skills) - len(e.skills)) + 0.25 * (c.cost - e.card.cost)                         + (0.5 if c.name.startswith("The Colleague") else 0) + (0.4 if e.name == "Working Student" else 0)
                    v = gain * (5 - self.q) / 4 * 2 - 0.4 * pay - 0.3 + (0.6 if len(p.team) >= 6 else 0) + VARIANT["upgrade_ai_bonus"]
                    v += VARIANT["emp_score_ai"] * (self.emp_points(c) - self.emp_points(e.card))
                    if self.training_star(p, e):
                        v += 0.9 * VARIANT["train_star"]
                    opts.append((v + noise(), "upgrade", (e, c)))
                    upg.append((v, (e, c)))
            if p.role_key == "Training" and VARIANT["train_free"] and p.role_once and upg:  # free promotion, then the real action
                bv, barg = max(upg, key=lambda o: o[0])
                if bv > -0.5:
                    p.role_once = False
                    self.stats["train_free_upgrade"] += 1
                    self.log("  - free promotion (Training role, once per quarter):")
                    self.act_upgrade(p, barg)
                    return self.take_action(p)
        billable = sorted((e for e in self.ready(p) if e.role in ("Project Dev", "Consultant") and e.name != "E-Learning Author"
                           and not (VARIANT["tl_nobill"] and e.name == "Tech Lead")),
                          key=lambda e: -self.book_extra(e)[0] + (0.3 * (self.n - 1) if self.book_extra(e)[1] else 0))
        nb = ((3 if self.motto == "billable3" else 2) if billable else 1) + (VARIANT["consult_book_bonus"] if p.role_key == "Consultant" else 0) \
            + (self.book_extra(billable[0])[0] if billable else 0)
        opts.append(((0.6 if p.role_key == "Admin" else 0.45) * nb + max(0, 4 - len(p.hand)) * 0.25 + noise(), "book", billable[:1]))
        sup = self.ready(p, "Support")
        if p.tickets and sup:
            e = max(sup, key=self.close_amount(p))
            n = min(p.tickets, self.close_amount(p)(e))
            opts.append(((1.9 if p.role_key == "Support" else 0.9) * n + (1 if e.name == "Test Automation Engineer" and p.shipped else 0) + noise(), "close", e))
        devs = self.ready(p, "Standard Dev")
        if devs and p.hand and self.tools(p):
            opts.append((1 + max(0, 4 - self.q) * 0.6 - 0.45 + noise(), "standardize", devs[0]))
        if devs and any(r.facedown for o in self.players for r in o.repo):
            opts.append((1.5 + noise(), "fix", devs[0]))
        if p.role_key == "QA" and VARIANT["qa_mode"] == "action_both":
            rc = [e for e in self.ready(p) if e.is_role]
            tgt = [o for o in self.other(p) if any(r.pending for r in o.repo)
                   or (VARIANT.get("qa_tools") and self.tools(o))]  # QA may also test a customized contract
            if rc and tgt:
                opts.append((1.6 + noise(), "qa", (rc[0], max(tgt, key=lambda o: len(o.contracts)))))
        for e in self.ready(p):
            if e.name == "Trade Fair Booth Hero" and self.cdeck:
                opts.append((0.6 + noise(), "tradefair", e))
            if e.name == "The Person Who Still Has the Confluence Password":
                opts.append((0.9 + noise(), "confluence", e))
        v, kind, arg = max(opts, key=lambda o: o[0])
        self.stats[f"act_{kind}"] += 1
        getattr(self, f"act_{kind}")(p, arg)

    def close_amount(self, p):
        def f(e):
            base = 2 if e.name == "2nd-Level Support" else VARIANT["support_agent_close"] if e.name == "Support Agent" else 1
            return base + (1 if p.role_key == "Support" else 0)
        return f

    def act_sell(self, p, arg):
        self.do_sell(p, *arg)

    def act_ship(self, p, arg):
        self.do_ship(p, *arg)

    def upgrade_cost(self, p, e, c):
        diff = c.cost - e.card.cost
        red = (p.role_key == "Admin") + self.has(p, "HR Officer")
        cost = max(0, diff - red) if red else max(VARIANT["upgrade_min"], diff)
        return cost + (1 if self.ev_hits(p, "Skills Shortage") else 0)

    def training_star(self, p, e):
        """Training role: a promotion of an employee with hire cost 0 or 1 earns a ★."""
        return p.role_key == "Training" and e.card.cost <= VARIANT["train_star_maxold"]

    def act_upgrade(self, p, arg):
        e, c = arg
        pay = self.upgrade_cost(p, e, c)
        p.hand.remove(c)
        self.log(f"- **{p.name} upgrades** {e.name} → {c.name} [{c.role}, {''.join(sorted(c.skills)) or '–'}] (pays {pay}).")
        self.pay(p, pay, why="upgrade")
        new = emp_from_card(c)
        new.exhausted = e.exhausted  # the new colleague takes over the old one's desk, exhausted or not
        p.team[p.team.index(e)] = new
        self.discard.append(e.card)
        self.stats["upgrades"] += 1
        if self.training_star(p, e):
            p.stars += VARIANT["train_star"]
            self.stats["train_stars"] += VARIANT["train_star"]
            self.log(f"  - Training role: +{VARIANT['train_star']}★.")

    def act_hire(self, p, c):
        p.hand.remove(c)
        self.log(f"- **{p.name} hires** {c.name} [{c.role}, {''.join(sorted(c.skills)) or '–'}] (cost {c.cost}).")
        self.pay(p, self.hire_cost(p, c), why="hiring")
        p.team.append(emp_from_card(c))
        if len(p.team) > 6:  # role card + 5
            worst = min((e for e in p.team if not e.is_role), key=lambda e: self.role_need(p, e.role))
            p.team.remove(worst)
            self.discard.append(worst.card)
            self.log(f"  - team full: fires {worst.name}.")

    def act_qa(self, p, arg):
        e, t = arg
        self.exhaust(p, e)
        self.log(f"- **{p.name} tests** a pending card or customized contract of {t.name}: bug found.")
        self.take_tickets(t, 1, f"bug found by {p.name} (QA)")
        p.stars += 1
        if VARIANT.get("qa_draw"):
            self.give(p, VARIANT["qa_draw"], "QA test report")
        self.stats["qa_bugs"] += 1

    @staticmethod
    def book_extra(e):
        """Testfall: (extra cards, others draw 1) for billable hours with this employee."""
        return {"Experienced Trainer": (1, False), "Webinar Host": (1, True)}.get(e.name, (0, False))

    def act_book(self, p, billable):
        self.log(f"- **{p.name} books hours**" + (f" (billable: {billable[0].name})." if billable else "."))
        extra, webinar = self.book_extra(billable[0]) if billable else (0, False)
        if billable:
            self.exhaust(p, billable[0])
        self.give(p, ((3 if self.motto == "billable3" else 2) if billable else 1) + (VARIANT["consult_book_bonus"] if p.role_key == "Consultant" else 0)
                  + extra, "booked hours")
        if webinar:
            for o in self.other(p):
                self.give(o, 1, "webinar")

    def act_close(self, p, e, free=False):
        role_mode = VARIANT["free_close_role"] if free else "full"
        amt = self.close_amount(p)(e) - (1 if role_mode == "none" and p.role_key == "Support" else 0)
        n = min(p.tickets, amt)
        self.exhaust(p, e)
        p.tickets -= n
        p.closed = getattr(p, "closed", 0) + n
        self.log(f"- **{p.name} closes** {n} 🎫 with {e.name} → {p.tickets} 🎫.")
        if p.role_key == "Support" and role_mode == "full":
            p.stars += n
            self.log(f"  - Support role: +{n}★.")
        if e.name == "Test Automation Engineer" and n and p.shipped:
            p.stars += 1
            self.log("  - Test Automation Engineer: +1★ (shipped this quarter).")

    def act_standardize(self, p, e):
        con = max((c for c in p.contracts if c.tools), key=lambda c: "National" in c.c.kw)
        self.exhaust(p, e)
        self.pay(p, 1, why="standardizing")
        con.tools -= 1
        p.stars += 1
        self.log(f"- **{p.name} standardizes** 1 🔧 on {con.c.name} with {e.name}: +1★.")

    def act_fix(self, p, e):
        for o in self.players:
            for r in o.repo:
                if r.facedown:
                    r.facedown = False
                    self.exhaust(p, e)
                    p.stars += 1
                    self.log(f"- **{p.name} fixes the coordinate system** on {r.card.bname}: +1★.")
                    return

    def act_tradefair(self, p, e):
        self.exhaust(p, e)
        top = [self.cdeck.pop() for _ in range(min(3, len(self.cdeck)))]
        best = max(top, key=lambda c: c.stars)
        top.remove(best)
        best.appeared, best.avail_from = self.q, self.q + (1 if "Committee" in best.kw else 0)
        self.market.append(best)
        self.cdeck = top + self.cdeck
        self.log(f"- **{p.name}** uses Trade Fair Booth Hero: adds {best.name} to the market.")

    def act_confluence(self, p, e):
        self.exhaust(p, e)
        top = self.draw(3)
        if not top:  # deck and discard both empty
            return
        best = max(top, key=lambda c: self.keep_value(p, c))
        top.remove(best)
        p.hand.append(best)
        self.deck = top + self.deck
        self.log(f"- **{p.name}** searches the wiki: takes {best.bname}.")

    # ---------------- phases
    def refill(self, appear_q):
        while len(self.market) < self.n + (3 if self.motto == "market3" else 2) and self.cdeck:
            c = self.cdeck.pop()
            c.appeared, c.avail_from = appear_q, appear_q + (1 if "Committee" in c.kw else 0)
            self.market.append(c)

    def market_str(self):
        return "; ".join(f"{c.name} ({''.join(c.sectors)}+{''.join(c.tech)}, ★{c.stars}"
                         + (f", from Q{c.avail_from}" if c.avail_from and c.avail_from > self.q else "") + ")"
                         for c in self.market)

    def exhaust_least(self, p, why):
        r = self.ready(p)
        if not r:
            return
        order = {"Sales": 0, "Project Manager": 1, "Support": 2, "Consultant": 3, "Project Dev": 4, "Standard Dev": 5}
        e = min(r, key=lambda e: (order[e.role], not e.is_role))
        e.exhausted = True
        self.log(f"  - {p.name} exhausts {e.name} ({why}).")

    def pick_event(self):
        """Variant B: the CEO draws 2 events, 1 is played, the other goes under the deck."""
        ceo = next((p for p in self.players if p.role_key == "CEO"), None)
        if not ceo or len(self.events) < 2:
            return self.events.pop()
        cands = [self.events.pop(), self.events.pop()]
        if VARIANT["ceo_pick"] == "oracle" and not getattr(self, "in_playout", False):
            seeds = [self.rng.random() for _ in range(VARIANT["ceo_samples"])]  # fresh futures: no peeking at the real deck order

            def margin(i):
                return sum(playout(i, sd) for sd in seeds)

            def playout(i, sd):
                g = copy.deepcopy(self)
                g.in_playout, g.verbose = True, False
                g.rng = random.Random(sd)
                g.rng.shuffle(g.deck)
                g.rng.shuffle(g.cdeck)
                g.rng.shuffle(g.events)
                gc = [copy.deepcopy(c) for c in cands]
                g.events.insert(0, gc[1 - i])
                g.event = gc[i]
                g.rest_of_game()
                res, _ = g.result
                return res[ceo.name]["total"] - max(r["total"] for k, r in res.items() if k != ceo.name)
            i = max((0, 1), key=margin)
        else:
            i = self.rng.randrange(2)
        self.events.insert(0, cands[1 - i])
        self.stats["ceo_event_picks"] += 1
        return cands[i]

    def rest_of_game(self):
        """Playout helper for the oracle: finish the current quarter (event already chosen) and play to the end."""
        q = self.q
        self.standup(event_chosen=True)
        self.sprint()
        self.review()
        for nq in range(q + 1, 5):
            self.q = nq
            self.standup()
            self.sprint()
            self.review()
        if VARIANT["post_review_sale"]:
            self.final_sales()
        self.result = self.score()

    def standup(self, event_chosen=False):
        qc = B.QUARTERS[self.q - 1]
        self.log(f"\n## {qc[0]} / {qc[1]}\n")
        self.log(f"*Quarter rule:* {qc[2]}")
        if not event_chosen:
            self.event = self.pick_event() if VARIANT["ceo_mode"] == "events" else self.events.pop()
        self.log(f"*Event:* **{self.event.name}** — {self.event.effect}\n")
        self.first_sale_done = False
        if self.q == 1:
            for p in self.players:
                self.give(p, 2, "budget approval")
        if self.event.name == "User Conference":
            for _ in range(2):
                if self.cdeck:
                    c = self.cdeck.pop()
                    c.appeared, c.avail_from = self.q, self.q + (1 if "Committee" in c.kw else 0)
                    self.market.append(c)
        if self.q == 2 and self.cdeck:
            c = self.cdeck.pop()
            c.appeared, c.avail_from = 2, 2 + (1 if "Committee" in c.kw else 0)
            self.market.append(c)
        if self.q == 3:
            for p in self.players:
                self.exhaust_least(p, "summer holidays")
        if self.q == 4:
            extra = VARIANT["q4_extra_by_n"].get(self.n, VARIANT["q4_extra_market"]) if VARIANT["q4_extra_by_n"] else VARIANT["q4_extra_market"]
            for _ in range(extra):
                if self.cdeck:
                    c = self.cdeck.pop()
                    c.appeared, c.avail_from = 4, 4 + (1 if "Committee" in c.kw else 0)
                    self.market.append(c)
        ev = self.event.name
        for p in self.players:  # Data Protection Officer: once per game, this event doesn't affect you
            if self.has(p, "Data Protection Officer") and not getattr(p, "dpo_used", False) and self.dpo_worth(p, ev):
                p.dpo_used, p.ev_immune_q = True, self.q
                self.stats["dpo_used"] += 1
                self.log(f"  - {p.name}: Data Protection Officer — '{ev}' doesn't affect you.")
        for p in self.players:
            if not self.ev_hits(p, ev):
                continue
            if ev == "Meeting That Could Have Been an Email":
                self.exhaust_least(p, "meeting")
            elif ev == "Excavator Finds the Cable" and any("🗺" in c.c.tech for c in p.contracts):
                if len(p.hand) >= 3:
                    self.pay(p, 1, why="excavator")
                else:
                    self.take_tickets(p, 1, "excavator")
            elif ev == "Wiki Reorganization":
                self.pay(p, 1, why="wiki reorganization")
            elif ev == "Ticket System Migration" and p.tickets >= 3:
                p.tickets -= 1
                self.log(f"  - {p.name}: 1 🎫 lost in migration → {p.tickets}.")
            elif ev == "Month-End Close":
                self.give(p, self.tools(p), "month-end close")
            elif ev == "Penetration Test" and any("🔌" in c.c.tech for c in p.contracts) and not self.released("Single Sign-On"):
                self.take_tickets(p, 1, "penetration test")
            elif ev == "Christmas Party" and p.tickets:
                p.tickets -= 1
                self.log(f"  - {p.name}: Christmas party, 1 🎫 forgotten → {p.tickets}.")
            elif ev == "Autumn Storm" and any(set(c.c.sectors) & {"⚡", "📡"} for c in p.contracts):
                if any("Tree assessment" in c.c.kw for c in p.contracts):
                    p.stars += 1
                    self.log(f"  - {p.name}: tree assessment paid off, +1★.")
                else:
                    self.take_tickets(p, 1, "autumn storm")
            elif ev == "New Org Chart":
                self.pay(p, 1, why="org chart workshop")
            elif ev == "Budget Cut" and len(p.hand) >= 6:
                self.pay(p, 2, why="budget cut")
            elif ev == "Customer Advisory Board" and any(c.active for c in p.contracts):
                self.give(p, 1, "customer advisory board")
        if ev == "License Audit":
            m = max(len(p.contracts) for p in self.players)
            for p in self.players:
                if m and len(p.contracts) == m and self.ev_hits(p, ev):
                    self.pay(p, min(2, len(p.hand)), why="license audit")
        if ev == "Intern Deletes the Test Database":
            rel = [r for o in self.players for r in o.repo if not r.pending and not r.facedown]
            if rel:
                r = max(rel, key=lambda r: r.order)
                r.pending = True
                self.log(f"  - {r.card.bname} is pending again.")
        if ev == "Headhunter Calls":
            m = max(len(p.team) for p in self.players)
            for p in self.players:
                if len(p.team) == m and m > 1 and self.ev_hits(p, ev):
                    cand = [e for e in p.team if not e.is_role and not e.name.startswith("The Colleague")]
                    if cand:
                        e = min(cand, key=lambda e: self.role_need(p, e.role) + e.card.cost * 0.1)
                        p.team.remove(e)
                        self.discard.append(e.card)
                        self.log(f"  - Headhunter: {p.name} loses {e.name}.")
        if ev == "Wrong Coordinate System":
            rel = [r for o in self.players for r in o.repo if not r.pending and not r.facedown and "🗺" in r.card.bicons]
            if rel:
                r = max(rel, key=lambda r: r.order)
                r.facedown = True
                self.log(f"  - {r.card.bname} is turned face down.")
        self.log(f"\n*Market:* {self.market_str()}\n")

    def sprint(self):
        for p in self.players:
            p.left = p.actions + (1 if self.motto == "q1action" and self.q == 1 else 0)
            p.shipped = False
            p.hack_used = False
            p.free_close = VARIANT["free_close"]
        order = self.players[self.start:] + self.players[:self.start]
        if VARIANT["q4_reverse_order"] and self.q == 4:  # Q4 starts with the player who acted last in Q3
            order = [self.players[(self.start - 2 - i) % self.n] for i in range(self.n)]
        while any(p.left for p in order):
            for p in order:
                if p.left:
                    self.take_action(p)
                    p.left -= 1

    def review(self):
        self.log("\n**Review**")
        pending = [(p, r) for p in self.players for r in p.repo if r.pending]
        if pending and self.event.name == "Release Postponed":
            self.log("- Release postponed: pending cards stay pending.")
            pending = []
        if pending:
            dm = any(r.card.dm for _, r in pending)
            for owner, r in pending:
                self.release_counter += 1
                before = self.product()
                feat_dup = self.feature_redundant(owner, r.card, before)
                r.dup = (r.card.btype == "Module" and before[r.card.bicons[0]] > 0) or feat_dup
                r.pending, r.order = False, self.release_counter
                self.stats["dup_features"] += feat_dup
            self.log(f"- Service Release: {', '.join(r.card.bname + (' (duplicate, 1★)' if r.dup else '') for _, r in pending)}"
                     + (" — **data-model upgrade!**" if dm else ""))
            self.stats["releases"] += 1
            self.stats["dm_releases"] += dm
            for p in self.players:
                pd_single = VARIANT["projdev_dm_single"] and p.role_key == "Project Dev"
                if pd_single and dm and VARIANT["projdev_dm_mode"] == "half":
                    units = self.mig_units(p) + self.mig_units(p) // 2
                else:
                    units = self.mig_units(p) * (2 if dm and not (pd_single and VARIANT["projdev_dm_mode"] == "single") else 1)
                ignore = 0
                if any(e.name == "Gantt Artist" for e in p.team):
                    ignore += 2
                if p.role_key == "Project Manager":
                    ignore += 2
                if p.role_key == "Project Dev":
                    ignore += VARIANT["projdev_ignore"]
                units = max(0, units - ignore * (2 if dm else 1))
                if p.role_key == "TPL" and VARIANT["tpl_ignore"] is not None:
                    units = max(0, units - VARIANT["tpl_ignore"] * (2 if dm else 1))
                elif p.role_key == "TPL":
                    cap = sum(1 for c in p.contracts if c.active) if VARIANT["tpl_mig_per_contract"] else VARIANT.get("tpl_mig_cap", 3)
                    if self.n == 2 and VARIANT["tpl_mig_cap_2p"] is not None:
                        cap = VARIANT["tpl_mig_cap_2p"]
                    units = min(units, cap)
                if units:
                    if self.q == 4:  # v0.2: Q4 only tickets (test switch: cards allowed; Testfall: Head of Finance)
                        pay_n = min(units, len(p.hand)) if VARIANT["q4_mig_cards"] or self.has(p, "Head of Finance") else 0
                    else:
                        pay_n = max(0, min(units, len(p.hand) - 3))
                    pay_n = min(pay_n, len(p.hand))
                    self.log(f"  - {p.name} migration: {units} unit(s).")
                    self.pay(p, pay_n, why="migration")
                    self.take_tickets(p, units - pay_n, "migration")
                    self.stats["migration_units"] += units
                if dm and p.contracts and not (p.role_key == "Project Dev" and VARIANT["projdev_dm_mode"] == "noscript") \
                        and not any(e.name.startswith("The Colleague") or e.name == "Test Manager" for e in p.team) \
                        and not (p.role_key == "QA" and VARIANT["qa_dm_immune"]) and not getattr(p, "arch_safe", False):
                    self.take_tickets(p, 1, "data-model migration scripts")
                if not self.has(p, "In-House Counsel"):
                    self.take_tickets(p, sum("Partner" in c.c.kw for c in p.contracts if c.active), "partner's customers call anyway")
                p.arch_safe = False
            for qa in (p for p in self.players if p.role_key == "QA" and VARIANT["qa_mode"].startswith("review")):
                targets = {o.name: o for o, _ in pending if o is not qa}
                if targets:
                    score = lambda o: sum(c.c.stars for c in o.contracts if c.active) + sum(r.card.stars for r in o.repo) - o.tickets
                    t = max(targets.values(), key=score)
                    if VARIANT["qa_mode"] in ("review_both", "review_ticket"):
                        self.take_tickets(t, 1, f"bug found by {qa.name} (QA)")
                    if VARIANT["qa_mode"] in ("review_both", "review_star"):
                        qa.stars += 1
                    self.stats["qa_bugs"] += 1
            if self.event.name == "Merge Conflict":
                shippers = [p for p in self.players if p.shipped]
                if len(shippers) >= 2:
                    for p in shippers:
                        if self.ev_hits(p, "Merge Conflict"):
                            self.take_tickets(p, 1, "merge conflict")
            for p in {id(o): o for o, _ in pending}.values():  # Testfall: Release Manager, one of your cards released: −1 🎫
                if self.has(p, "Release Manager") and p.tickets:
                    p.tickets -= 1
                    self.stats["release_manager"] += 1
                    self.log(f"  - {p.name}: Release Manager — clean release, −1 🎫 → {p.tickets}.")
        else:
            self.log("- No release this quarter.")
        prod = self.product()
        for p in self.players:
            for c in p.contracts:
                if not c.active and prod[c.missing] > 0:
                    c.active = True
                    self.log(f"  - {p.name}'s presold {c.c.name} goes live.")
                    if VARIANT["presale_fee_to_shipper"]:
                        shipper = next((o for o in self.players for r in o.repo
                                        if c.missing in r.card.bicons and r.order == max(
                                            (r2.order for o2 in self.players for r2 in o2.repo if c.missing in r2.card.bicons and r2.order), default=0)), p)
                        self.give(shipper, c.c.fee, f"license fee for delivering {c.missing} to {p.name}'s presale")
                        self.give(p, c.tools * c.c.payout, "presale activated (project payout)")
                    else:
                        self.give(p, c.c.fee + c.tools * c.c.payout, "presale activated")
        for p in self.players:
            inc = sum(c.c.maint + (1 if p.role_key == "Support" else 0) + (1 if "Partner" in c.c.kw and self.has(p, "Partner Manager") else 0)
                      + (VARIANT["consult_review_card"] if p.role_key == "Consultant" and c.consulted else 0)
                      for c in p.contracts if c.active)
            if inc:
                self.give(p, inc, "maintenance")
        for p in self.players:
            p.actions = self.actions_base - (1 if p.tickets >= 4 else 0)
            if p.tickets >= 4:
                self.log(f"  - **Escalation:** {p.name} has {p.tickets} 🎫 → only {p.actions} actions next quarter.")
                self.stats["escalations"] += 1
            for e in p.team:
                e.exhausted = False
                e.uses = 2 if e.name == "After-Hours Hotfixer" else 1
            p.role_once = True
            if len(p.hand) > self.hand_limit(p) and not (VARIANT.get("no_final_retro") and self.q == 4):
                self.pay(p, len(p.hand) - self.hand_limit(p), why="hand limit")
        for c in list(self.market):
            if "Funding deadline" in c.kw and c.appeared == self.q:
                self.market.remove(c)
                self.log(f"  - {c.name} misses its funding deadline and leaves the market.")
        self.refill(self.q + 1)
        if self.q == 2:
            for p in self.players:
                p.active_q2 = sum(1 for c in p.contracts if c.active)
        self.start = (self.start + 1) % self.n
        if VARIANT["catchup_all"]:
            score = lambda p: sum(c.c.stars for c in p.contracts if c.active) + sum(r.card.stars for r in p.repo)
            self.start = self.players.index(min(reversed(self.players), key=score))
        if VARIANT["q4_catchup_start"] and self.q == 3:
            score = lambda p: sum(c.c.stars for c in p.contracts if c.active) + sum(r.card.stars for r in p.repo) - p.tickets
            self.start = self.players.index(min(reversed(self.players), key=score))
        self.event = None
        for p in self.players:
            self.log(f"- {self.summary(p)}")

    def summary(self, p):
        team = ", ".join(("*" if e.is_role else "") + e.name + ("*" if e.is_role else "") for e in p.team)
        cons = ", ".join(f"{c.c.name}{' 🔧' * c.tools}{' (sideways)' if not c.active else ''}" for c in p.contracts) or "–"
        repo = ", ".join(r.card.bname for r in p.repo) or "–"
        return f"**{p.name}**: hand {len(p.hand)}, 🎫 {p.tickets}, ★tokens {p.stars} | team: {team} | repo: {repo} | contracts: {cons}"

    # ---------------- scoring
    def award_metric(self, name, p):
        cs = p.contracts
        return {
            "Feature King": len(p.repo),
            "Ticket Hero": -p.tickets,
            "Customer Darling": len(cs),
            "Municipal Whisperer": sum(c.c.type == "Small municipal utility" for c in cs),
            "Interface Pope": sum(c.c.tech.count("🔌") for c in cs),
            "Customizing Artist": self.tools(p),
            "Pure Standard": sum(c.tools == 0 for c in cs),
            "Full Coverage": len({s for c in cs for s in c.c.sectors}),
            "Most Valuable Team": self.team_value(p),
            "Treasurer": len(p.hand),
            "Year-End Closer": sum(c.c.stars for c in cs if c.q_sold == 4 and c.active),
            "Firefighter": getattr(p, "closed", 0),
            "Fibre Pioneer": sum("📡" in c.c.sectors for c in cs if c.active),
            "Team Player": self.team_value(p) if VARIANT["team_award"] == "value" else len(p.team) - 1,
            "Release Hero": sum(r.card.ship >= 2 for r in p.repo),
            "Module Collector": sum(r.card.btype == "Module" for r in p.repo),
            "Field Service Pro": sum(c.c.tech.count("📱") for c in cs),
            "Data Modeller": sum(r.card.dm for r in p.repo),
            "Key Account Hero": sum(c.c.stars >= 6 for c in cs),
            "License Champion": sum(c.c.fee for c in cs),
            "Customer Variety": len({c.c.type for c in cs}),
            "Maintenance Champion": sum(c.c.maint for c in cs if c.active),
            "Lean Organisation": -(len(p.team) - 1) if cs else -99,
            "Early Bird": sum(1 for c in cs if c.q_sold <= 2),
            "Market Pioneer": sum(1 for c in cs if c.pioneer),
        }[name]

    @staticmethod
    def team_value(p):
        """Sum of the printed hire costs of your employees (role card not counted)."""
        return sum(e.card.cost for e in p.team if not e.is_role)

    def objective_met(self, key, p):
        cs = [c for c in p.contracts if c.active]
        return {
            "muni2": sum(c.c.type == "Small municipal utility" for c in cs) >= 2,
            "repo4": len(p.repo) >= 4,
            "tix1": p.tickets <= 1,
            "sect4": len({s for c in cs for s in c.c.sectors}) >= 4,
            "dm2": sum(r.card.dm for r in p.repo) >= 2,
            "teamval": self.team_value(p) >= VARIANT["team_obj_min"],
            "closed3": getattr(p, "closed", 0) >= VARIANT.get("obj_closed_min", 2),
            "closed2": getattr(p, "closed", 0) >= 2,
            "fibre2": sum("📡" in c.c.sectors for c in cs) >= 2,
            "q4two": p.sold_q[4] >= VARIANT.get("obj_q4_min", 2),
            "early2": getattr(p, "active_q2", 0) >= VARIANT.get("obj_early_min", 2),
            "team3": self.team_value(p) >= VARIANT["team_obj_min"] if VARIANT["team_obj"] == "value" else len(p.team) - 1 >= 3,
            "big1": any(c.c.stars >= 7 for c in cs),
            "if4": sum(c.c.tech.count("🔌") for c in cs) >= 4,
            "mob3": sum(c.c.tech.count("📱") for c in cs) >= 3,
            "mod2": sum(r.card.btype == "Module" for r in p.repo) >= 2,
            "types4": len({c.c.type for c in cs}) >= 4,
            "maint6": sum(c.c.maint for c in cs) >= 6,
            "tools3": self.tools(p) >= 3,
        }[key]

    def used_features(self, extra=None):
        """v0.8 usage scoring: ids of feature cards that score full ★ (extra = hypothetical (owner, card) for the AI)."""
        demand = Counter()
        for p in self.players:
            for c in p.contracts:
                if c.active:
                    for i, k in Counter(c.c.tech).items():
                        demand[i] = max(demand[i], k)
        feats = [(p, r.card) for p in self.players for r in p.repo if r.card.btype == "Feature"]
        if extra:
            feats.append(extra)
        used = set()
        groups = [feats] if VARIANT.get("usage_mode", "player") == "global" else \
            [[(o, c) for o, c in feats if o is p] for p in self.players]
        for grp in groups:
            for icon in TECH:
                slots = demand[icon] - CORE_TECH[icon]
                if slots <= 0:
                    continue
                ranked = sorted((c for _, c in grp if icon in c.bicons), key=lambda c: -c.stars)
                if not ranked:
                    continue
                if VARIANT.get("usage_ties", "strict") == "all":
                    cut = ranked[min(slots, len(ranked)) - 1].stars  # ties at the cut-off all score fully
                    used |= {id(c) for c in ranked if c.stars >= cut}
                else:  # the best `slots` features (owner's choice among equal ★)
                    used |= {id(c) for c in ranked[:slots]}
        return used

    def repo_stars(self, p, r, used):
        if getattr(r, "dup", False):
            return 1
        c = r.card
        if (VARIANT["usage_scoring"] and c.btype == "Feature" and c.stars > 1 and id(c) not in used
                and not (VARIANT["std_full"] and p.role_key == "Standard Dev")):
            self.stats["unused_features"] += 1
            return 1
        return c.stars

    def score(self):
        self.log("\n## Year-end close / Jahresabschluss\n")
        res = {}
        used = self.used_features()
        for p in self.players:
            con = sum(c.c.stars for c in p.contracts if c.active) - 3 * sum(not c.active for c in p.contracts)
            rep = sum(self.repo_stars(p, r, used) for r in p.repo)
            if self.motto == "heat":
                con += sum(1 for c in p.contracts if c.active and "♨" in c.c.sectors)
            if self.motto == "iface":
                con += sum(1 for c in p.contracts if c.active and "🔌" in c.c.tech)
            if p.role_key == "Consultant" and VARIANT["consult_clean_star"]:
                p.stars += int(VARIANT["consult_clean_star"] * sum(1 for c in p.contracts if c.active and c.tools == 0))
            obj = 0
            if p.objective:
                met = self.objective_met(p.objective[5], p)
                obj = p.objective[4] if met else 0
                self.stats[f"obj_kept_{p.objective[5]}"] += 1
                self.stats[f"obj_met_{p.objective[5]}"] += met
            res[p.name] = dict(contracts=con, repo=rep, tokens=p.stars + (VARIANT["ceo_b_bonus"] if p.role_key == "CEO" and VARIANT["ceo_mode"] == "events" else 0), awards=0,
                               tickets=-p.tickets * (2 if self.motto == "tix2" else 1),
                               hand=len(p.hand) // (2 if p.role_key == "Admin" or self.has(p, "Controller") else 3), objective=obj,
                               employees=sum(self.emp_points(e.card) for e in p.team if not e.is_role))
        def winners(a):
            vals = {p.name: self.award_metric(a[0], p) for p in self.players}
            best = max(vals.values())
            ok = best > 0 or a[0] == "Ticket Hero" or (a[0] == "Lean Organisation" and best > -99)
            return vals, ([k for k, v in vals.items() if v == best] if ok else [])
        ceo = next((p for p in self.players if p.role_key == "CEO"), None)
        if self.ceo_cands and ceo:  # oracle: the CEO picked the candidate that turns out best for them
            self.awards.append(max(self.ceo_cands, key=lambda a: (ceo.name in winners(a)[1]) * (3 if len(winners(a)[1]) == 1 else 1)))
            self.ceo_cands = []
        signatory = {p.name for p in self.players if self.has(p, "Authorized Signatory")}
        for a in self.awards:
            vals, win = winners(a)
            for k in win:
                res[k]["awards"] += 3 if len(win) == 1 else 1
                if ceo and k == ceo.name:
                    res[k]["awards"] += VARIANT["ceo_bonus"]
                    self.stats["ceo_awards_won"] += 1
            self.log(f"- Award **{a[0]}** ({a[2]}): {vals} → {', '.join(win) or 'nobody (value 0)'}")
        for k in signatory:  # Testfall: Authorized Signatory, +2★ if you win at least 1 award
            if res[k]["awards"] > 0:
                res[k]["awards"] += 2
                self.stats["signatory_bonus"] += 1
        self.log("\n| Player | Role | Contracts | Repo features | ★ tokens | Awards | 🎫 | Hand (1★ per 3 cards) | **Total** |")
        self.log("|---|---|---|---|---|---|---|---|---|")
        for p in self.players:
            r = res[p.name]
            r["total"] = sum(r.values())
            self.log(f"| {p.name} | {p.role} | {r['contracts']} | {r['repo']} | {r['tokens']} | {r['awards']} | {r['tickets']} | {r['hand']} | **{r['total']}** |")
        ranked = sorted(self.players, key=lambda p: (res[p.name]["total"], -p.tickets, len(p.hand)), reverse=True)
        self.log(f"\n**Employee of the Year: {ranked[0].name} ({ranked[0].role})**")
        return res, ranked[0]

    def opening_market(self):
        """Variant: reveal until >= start_market_min contracts need only BIS Core's sectors; extras go back, reshuffle."""
        need = VARIANT["start_market_min"]
        drawn = []
        while self.cdeck and sum(set(c.sectors) <= CORE_SECTORS for c in drawn) < need:
            drawn.append(self.cdeck.pop())
        if len(drawn) <= self.n + 2:  # nothing drawn beyond the normal market
            self.cdeck.extend(drawn[::-1])
            return
        ok = [c for c in drawn if set(c.sectors) <= CORE_SECTORS][:need]
        rest = [c for c in drawn if c not in ok]
        keep = ok + rest[:self.n + 2 - len(ok)]
        self.cdeck.extend(c for c in drawn if c not in keep)
        self.rng.shuffle(self.cdeck)
        self.stats["opening_redraws"] += len(drawn) - (self.n + 2)
        for c in keep[::-1]:
            self.cdeck.append(c)  # refill pops from the end -> these come out first

    def play(self):
        if VARIANT["start_market_min"]:
            self.opening_market()
        self.refill(1)
        self.log(f"- Awards this year: {', '.join(a[0] for a in self.awards)}")
        for p in self.players:
            self.log(f"- {p.name} starting hand: " + "; ".join(self.card_desc(c) for c in p.hand))
        for q in range(1, 5):
            self.q = q
            self.standup()
            self.sprint()
            self.review()
        if VARIANT["post_review_sale"]:
            self.final_sales()
        return self.score()

    def final_sales(self):
        """Test switch: after the final review each player may win one more customer (no further review)."""
        self.final_sale = True
        self.log("\n**After the final review: one last customer each**")
        order = self.players[self.start:] + self.players[:self.start]
        for p in order:
            self.free_abilities(p)
            opts = []
            for con in self.market:
                for plan in (self.plan_sale(p, con), self.plan_sale(p, con, True) if VARIANT["projdev_sector"] else None):
                    if plan and not plan.presale:
                        v = self.sale_value(p, con, plan)
                        if v is not None and v > 0:
                            opts.append((v, con, plan))
            if opts:
                v, con, plan = max(opts, key=lambda o: o[0])
                self.do_sell(p, con, plan)
                self.stats["final_sales"] += 1
        self.final_sale = False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--batch", type=int, default=0)
    ap.add_argument("--players", type=int, default=2)
    ap.add_argument("--exp", action="store_true")
    ap.add_argument("--objectives", action="store_true")
    ap.add_argument("--booster", action="store_true", help="mini expansion 'Hotfix' (booster.py): awards, events; objectives/mottos with --objectives/--motto")
    ap.add_argument("--hotfix2", action="store_true", help="expansion 'Test Case' / 'Testfall' (booster2.py, formerly 'Hotfix 2'): roles Management and Training, award Year-End Closer")
    ap.add_argument("--motto", default=None)
    ap.add_argument("--no-final-retro", action="store_true", help="no hand limit after the Q4 review (all hand cards score)")
    ap.add_argument("--projdev-sector", action="store_true", help="test: Project Devs cover missing sectors for 2 🔧 each")
    ap.add_argument("--set", nargs="*", default=[], help="override VARIANT keys: key=python_literal")
    ap.add_argument("--start-market-min", type=int, default=None, help="test: opening market has >= N contracts with core sectors only")
    args = ap.parse_args()
    if args.projdev_sector:
        VARIANT["projdev_sector"] = True
    if args.start_market_min is not None:
        VARIANT["start_market_min"] = args.start_market_min
    if args.hotfix2:
        VARIANT["ceo_role"] = B2.ROLES[0][2]
    for kv in args.set:  # e.g. --set sector_no_payout=True presale_limit=2
        k, v = kv.split("=", 1)
        assert k in VARIANT, k
        VARIANT[k] = ast.literal_eval(v)
    VARIANT["no_final_retro"] = args.no_final_retro
    gkw = dict(exp=args.exp, objectives=args.objectives, motto=args.motto, booster=args.booster, hotfix2=args.hotfix2)
    if args.batch:
        tot, roles_win, roles_play, seat_win = Counter(), Counter(), Counter(), Counter()
        scores, margins = [], []
        for s in range(args.batch):
            g = Game(s + VARIANT["seed_offset"], n_players=args.players, verbose=False, **gkw)
            if g.motto:
                tot[f"motto_{g.motto}_games"] += 1
            res, w = g.play()
            tot.update(g.stats)
            roles_win[w.role] += 1
            seat_win[w.name] += 1
            tot["cdeck_left_end"] += len(g.cdeck)
            tot["market_left_end"] += len(g.market)
            tot["cdeck_empty"] += (len(g.cdeck) == 0)
            for p in g.players:
                roles_play[p.role] += 1
                scores.append(res[p.name]["total"])
                for k, v in res[p.name].items():
                    tot[f"score_{k}"] += v
            t = sorted((r["total"] for r in res.values()), reverse=True)
            margins.append(t[0] - t[1])
        n = args.batch
        print(f"{n} games, {args.players} players")
        print("avg score per player:", round(sum(scores) / len(scores), 1), " min", min(scores), " max", max(scores))
        print("avg winning margin:", round(sum(margins) / n, 1))
        for k in ["contracts", "repo", "tokens", "awards", "tickets", "hand", "objective", "employees"]:
            print(f"  avg {k}: {tot['score_' + k] / (args.players * n):.1f}")
        for k in sorted(k for k in tot if not k.startswith(("score_", "obj_", "motto_"))):
            print(f"  {k}: {tot[k] / n:.2f} per game")
        print("win rate by seat (P1 starts Q1):", {k: f"{v / n:.0%}" for k, v in sorted(seat_win.items())})
        print("win rate by role:")
        for r in roles_play:
            print(f"  {r}: {roles_win[r] / roles_play[r]:.0%} ({roles_play[r]} plays)")
        if args.objectives:
            print("objectives (kept / met):")
            for o in list(X.OBJECTIVES) + (BO.OBJECTIVES if args.booster else []):
                kept, met = tot[f"obj_kept_{o[5]}"], tot[f"obj_met_{o[5]}"]
                print(f"  {o[0]}: met {met / max(kept, 1):.0%} of {kept} kept")
        return
    g = Game(args.seed, n_players=args.players, **gkw)
    g.log_lines.insert(0, f"# Simulated {args.players}-player game (seed {args.seed}, rules v{B.VERSION})\n\n## Setup\n")
    g.play()
    import os
    from paths import SIMS
    os.makedirs(SIMS, exist_ok=True)
    out = str(SIMS / f"sim_game_v{B.VERSION}_{args.players}p_seed{args.seed}.md")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(g.log_lines) + "\n")
    print("wrote", out)


if __name__ == "__main__":
    main()
