"""Rules-v0.1 simulator for 'Ship It! / Raus damit!' with a simple greedy AI.

python simulate.py --seed 7                 -> writes sim_game_seed7.md (full log)
python simulate.py --batch 500              -> statistics over many games
"""
import argparse
import random
from collections import Counter

import build_cards_v0_1 as B

SECT, TECH = "⚡🔥💧♨📡", "🗺📊🔌📱"
ALL_ICONS = SECT + TECH


def icons(s):
    return [c for c in (s or "").replace("️", "") if c in ALL_ICONS]


class Obj:
    def __init__(self, **kw):
        self.__dict__.update(kw)


# ------------------------------------------------------------------ card setup
def build_main():
    tops = [dict(name=en, role=role, cost=cost, skills=set(icons(s)), ability=ab)
            for en, de, role, cost, skills, ab in B.EMPLOYEES for s in skills]
    bots = B.BOTTOMS[:]
    random.Random(B.SEED).shuffle(bots)  # same pairing as the spreadsheet
    return [Obj(id=f"M{i:02d}", **t, btype=b[0], bname=b[1], bicons=icons(b[3]), ship=b[4], stars=b[5], dm=b[6])
            for i, (t, b) in enumerate(zip(tops, bots), 1)]


def build_customers():
    return [Obj(id=f"C{i:02d}", name=c[0], type=c[2], sectors=icons(c[3]), tech=icons(c[4]), fee=c[5],
                payout=c[6], maint=c[7], stars=c[8], kw=c[9], appeared=None, avail_from=None)
            for i, c in enumerate(B.CUSTOMERS, 1)]


ROLE_KEYS = {r[0]: r[2] for r in B.ROLES}  # "Standard Development" -> "Standard Dev"


def emp_from_card(card):
    return Obj(name=card.name, role=card.role, skills=card.skills, ability=card.ability, card=card,
               is_role=False, exhausted=False, uses=2 if card.name == "After-Hours Hotfixer" else 1)


def emp_from_role(role_name):
    return Obj(name=f"{role_name} (role card)", role=ROLE_KEYS[role_name], skills=set(TECH), ability="ROLE",
               card=None, is_role=True, exhausted=False, uses=1)


# ------------------------------------------------------------------ game
class Game:
    def __init__(self, seed, n_players=2, verbose=True):
        self.rng = random.Random(seed)
        self.seed, self.verbose = seed, verbose
        self.log_lines = []
        self.n = n_players
        self.actions_base = 4 if n_players == 2 else 3
        self.deck = build_main()
        self.rng.shuffle(self.deck)
        self.discard = []
        self.cdeck = build_customers()
        self.rng.shuffle(self.cdeck)
        self.events = [Obj(name=e[0], effect=e[2]) for e in B.EVENTS]
        self.rng.shuffle(self.events)
        awards = list(B.AWARDS)
        self.rng.shuffle(awards)
        self.awards = awards[:3]
        self.market = []
        self.q = 0
        self.event = None
        self.release_counter = 0
        self.first_sale_done = False
        self.stats = Counter()

        roles = list(B.ROLES)
        self.rng.shuffle(roles)
        self.players = []
        for i in range(n_players):
            offer = roles[2 * i:2 * i + 2]
            pick = self.rng.choice(offer)
            p = Obj(name=f"P{i + 1}", role=pick[0], role_key=ROLE_KEYS[pick[0]], hand=[], team=[emp_from_role(pick[0])],
                    repo=[], contracts=[], tickets=0, stars=0, actions=self.actions_base, shipped=False,
                    role_once=True, sold_q=Counter())
            self.players.append(p)
            self.log(f"- **{p.name}** is offered *{offer[0][0]}* / *{offer[1][0]}* and keeps **{pick[0]}**.")
        for p in self.players:
            p.hand = self.draw(5)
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

    def product(self, with_pending=False):
        cnt = Counter(icons("⚡🗺📊"))  # BIS Core
        for p in self.players:
            for r in p.repo:
                if r.facedown or (r.pending and not with_pending):
                    continue
                cnt.update(r.card.bicons)
        if self.event and self.event.name == "Dead Zone" and not self.released("Offline Mode"):
            cnt["📱"] = 0
        return cnt

    def card_desc(self, c):
        dm = " 🧬" if c.dm else ""
        return f"{c.name} [{c.role}, {''.join(sorted(c.skills)) or '–'}, cost {c.cost}] / {c.bname} [{''.join(c.bicons)}{dm}, ship {c.ship}, ★{c.stars}]"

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
    def plan_sale(self, p, con):
        if self.q < (con.avail_from or 0):
            return None
        presales = [e for e in self.ready(p) if e.name == "Pre-Sales Demo Magician"]
        prod = self.product(with_pending=bool(presales))
        req = list(con.tech) + (["📊"] if self.event and self.event.name == "New Regulation" else [])
        missing = list((Counter(req) - prod).elements())
        miss_sect = [s for s in set(con.sectors) if prod[s] == 0]
        avail = self.ready(p)
        used, tools, tix, presale = [], 0, 0, None
        cap = {}
        for e in avail:
            if e.role == "Consultant":
                cap[id(e)] = 2 if e.is_role else 1
            elif e.name == "Interface Specialist":
                cap[id(e)] = 2
            elif e.role == "Project Dev":
                cap[id(e)] = e.uses

        def mark(e):
            if e not in used:
                used.append(e)

        if miss_sect:
            if len(miss_sect) > 1:
                return None
            ie = [e for e in avail if e.name == "Industry Expert"]
            if ie:
                mark(ie[0])
            elif p.role_key == "Sales" and (self.q <= 2 or any(miss_sect[0] in c.bicons for c in p.hand)):
                presale = miss_sect[0]
            else:
                return None
        if presales and any(r.pending for o in self.players for r in o.repo):
            mark(presales[0])

        def can(e, icon):
            if cap.get(id(e), 0) <= 0:
                return False
            if e.role == "Consultant":
                return e.is_role or (icon != "🔌" and icon in e.skills)
            if e.name == "Interface Specialist":
                return icon == "🔌"
            return e.is_role or icon in e.skills

        missing.sort(key=lambda i: i != "🔌")  # hardest first
        for icon in missing:
            cons = [e for e in avail if e.role == "Consultant" and can(e, icon)]
            devs = sorted((e for e in avail if e.role == "Project Dev" and can(e, icon)),
                          key=lambda e: e.name == "Script Wizard")
            if cons:
                e = cons[0]
            elif devs:
                e = devs[0]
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
        return Obj(used=used, tools=tools, tix=tix, presale=presale)

    def payout_rate(self, con):
        r = con.payout + (1 if self.q == 4 else 0)
        if self.event and self.event.name == "Funding Deadline" and "📡" in con.sectors:
            r += 2
        return r

    def sale_value(self, p, con, plan):
        reviews_left = 5 - self.q
        tender = self.n if "Public tender" in con.kw else 0
        if len(p.hand) < tender:
            return None
        cards = con.fee + plan.tools * self.payout_rate(con) + con.maint * reviews_left
        if p.role_key == "Project Dev":
            cards += plan.tools
        sales_bonus = sum(2 if (e.name == "Sales Rep" or (e.is_role and e.role == "Sales")) else 1 if e.name == "Key Account Manager" else 0
                          for e in self.ready(p, "Sales"))
        mig = plan.tools * (2 if "National" in con.kw else 1) * max(0, 4 - self.q) * 0.6
        q4_tix = plan.tools if self.q == 4 else 0
        extra_tool = 1 if "Can't you just quickly" in con.kw else 0
        v = con.stars + 0.45 * (cards + sales_bonus) - 0.6 * mig - 0.35 * len(plan.used) - plan.tix - q4_tix \
            - 0.45 * tender - 0.6 * extra_tool * max(0, 4 - self.q)
        if plan.presale:
            v = con.stars * 0.6 - 0.35 * len(plan.used)
        return v

    def do_sell(self, p, con, plan):
        self.market.remove(con)
        active = plan.presale is None
        c = Obj(c=con, tools=plan.tools, active=active, missing=plan.presale)
        p.contracts.append(c)
        p.sold_q[self.q] += 1
        self.stats[f"sales_q{self.q}"] += 1
        names = ", ".join(e.name for e in plan.used) or "product only"
        kind = "presale (sideways)" if not active else ("custom deal" if plan.tools else "license deal")
        self.log(f"- **{p.name} sells** {con.name} ({''.join(con.sectors)} + {''.join(con.tech)}, ★{con.stars}) as **{kind}**; uses: {names}.")
        for e in plan.used:
            self.exhaust(p, e)
        if "Public tender" in con.kw:
            self.pay(p, self.n, why="public tender")
        if c.tools:
            self.log(f"  - places {c.tools} 🔧.")
        if active:
            self.give(p, con.fee + c.tools * self.payout_rate(con), "license fee + project payout")
        if p.role_key == "Project Dev" and c.tools:
            self.give(p, c.tools, "Project Development role")
        if "Can't you just quickly" in con.kw:
            c.tools += 1
            self.log("  - 'Can't you just quickly…?': +1 🔧 without payout.")
        self.take_tickets(p, plan.tix, "Script Wizard")
        if self.q == 4 and plan.tools:
            self.take_tickets(p, plan.tools, "Q4 go-live on Dec 23")
        for e in self.ready(p, "Sales"):
            if e.name == "Sales Rep" or e.is_role:
                self.exhaust(p, e); self.give(p, 2, f"{e.name}")
            elif e.name == "Key Account Manager":
                self.exhaust(p, e); self.give(p, 1, "Key Account Manager")
                if con.stars >= 4:
                    p.stars += 1
                    self.log("  - Key Account Manager: +1★.")
        if self.event and self.event.name == "Update During the Customer Demo" and not self.first_sale_done:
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
                if c.btype == "Feature" and not (set(c.bicons) & e.skills):
                    continue
                cost = c.ship
                if p.role_key == "Standard Dev":
                    cost -= 1
                if e.name == "Data Model Architect" and c.dm:
                    cost = 0
                if e.name == "App Developer" and "📱" in c.bicons:
                    cost -= 1
                cost = max(0, cost)
                if len(p.hand) - 1 < cost:
                    continue
                opp_mig = sum(self.mig_units(o) for o in self.other(p))
                my_mig = self.mig_units(p)
                v = c.stars + self.unmet_demand(c.bicons) - 0.3 * cost - 0.4
                if not any_pending:
                    v += 0.4 * (opp_mig - my_mig)
                if c.dm and not dm_pending:
                    old = any(x.name.startswith("The Colleague Who Understands") for x in p.team)
                    v += 0.6 * (opp_mig - my_mig) + 0.7 * sum(1 for o in self.other(p) if o.contracts) \
                        - (0.7 if p.contracts and not old else 0)
                opts.append((v, c, e, cost))
        return opts

    def do_ship(self, p, c, e, cost):
        p.hand.remove(c)
        self.log(f"- **{p.name} ships** {c.bname} [{''.join(c.bicons)}{' 🧬' if c.dm else ''}, ★{c.stars}] with {e.name} (cost {cost}) → pending.")
        self.exhaust(p, e)
        self.pay(p, cost, why="shipping")
        p.repo.append(Obj(card=c, pending=True, facedown=False, order=None))
        p.shipped = True
        self.stats["ships"] += 1

    # ---------------- AI turn
    def free_abilities(self, p):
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
        opts = []
        noise = lambda: self.rng.random() * 0.3
        for con in self.market:
            plan = self.plan_sale(p, con)
            if plan:
                v = self.sale_value(p, con, plan)
                if v is not None:
                    opts.append((v + noise(), "sell", (con, plan)))
        for v, c, e, cost in self.ship_options(p):
            opts.append((v + noise(), "ship", (c, e, cost)))
        if len(p.team) < 6:
            for c in p.hand:
                if c.cost <= len(p.hand) - 1:
                    v = self.role_need(p, c.role) * (5 - self.q) / 4 * 3 + 0.3 * len(c.skills) - 0.4 * c.cost - 0.3
                    if c.name.startswith("The Colleague"):
                        v += 0.5
                    opts.append((v + noise(), "hire", c))
        billable = [e for e in self.ready(p) if e.role in ("Project Dev", "Consultant")]
        opts.append((0.45 * (3 if billable else 2) + max(0, 4 - len(p.hand)) * 0.25 + noise(), "book", billable[:1]))
        sup = self.ready(p, "Support")
        if p.tickets and sup:
            e = max(sup, key=self.close_amount(p))
            n = min(p.tickets, self.close_amount(p)(e))
            opts.append((0.9 * n + noise(), "close", e))
        devs = self.ready(p, "Standard Dev")
        if devs and p.hand and self.tools(p):
            opts.append((1 + max(0, 4 - self.q) * 0.6 - 0.45 + noise(), "standardize", devs[0]))
        if devs and any(r.facedown for o in self.players for r in o.repo):
            opts.append((1.5 + noise(), "fix", devs[0]))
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
            base = 2 if e.name == "2nd-Level Support" else 1
            return base + (1 if p.role_key == "Support" else 0)
        return f

    def act_sell(self, p, arg):
        self.do_sell(p, *arg)

    def act_ship(self, p, arg):
        self.do_ship(p, *arg)

    def act_hire(self, p, c):
        p.hand.remove(c)
        self.log(f"- **{p.name} hires** {c.name} [{c.role}, {''.join(sorted(c.skills)) or '–'}] (cost {c.cost}).")
        self.pay(p, c.cost, why="hiring")
        p.team.append(emp_from_card(c))
        if len(p.team) > 6:  # role card + 5
            worst = min((e for e in p.team if not e.is_role), key=lambda e: self.role_need(p, e.role))
            p.team.remove(worst)
            self.discard.append(worst.card)
            self.log(f"  - team full: fires {worst.name}.")

    def act_book(self, p, billable):
        self.log(f"- **{p.name} books hours**" + (f" (billable: {billable[0].name})." if billable else "."))
        if billable:
            self.exhaust(p, billable[0])
        self.give(p, 3 if billable else 2, "booked hours")

    def act_close(self, p, e):
        n = min(p.tickets, self.close_amount(p)(e))
        self.exhaust(p, e)
        p.tickets -= n
        self.log(f"- **{p.name} closes** {n} 🎫 with {e.name} → {p.tickets} 🎫.")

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
        best = max(top, key=lambda c: self.keep_value(p, c))
        top.remove(best)
        p.hand.append(best)
        self.deck = top + self.deck
        self.log(f"- **{p.name}** searches the wiki: takes {best.bname}.")

    # ---------------- phases
    def refill(self, appear_q):
        while len(self.market) < self.n + 2 and self.cdeck:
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

    def standup(self):
        qc = B.QUARTERS[self.q - 1]
        self.log(f"\n## {qc[0]} / {qc[1]}\n")
        self.log(f"*Quarter rule:* {qc[2]}")
        self.event = self.events.pop()
        self.log(f"*Event:* **{self.event.name}** — {self.event.effect}\n")
        self.first_sale_done = False
        if self.q == 1:
            for p in self.players:
                self.give(p, 2, "budget approval")
        if self.q == 2 and self.cdeck:
            c = self.cdeck.pop()
            c.appeared, c.avail_from = 2, 2 + (1 if "Committee" in c.kw else 0)
            self.market.append(c)
        if self.q == 3:
            for p in self.players:
                self.exhaust_least(p, "summer holidays")
        ev = self.event.name
        for p in self.players:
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
        if ev == "Headhunter Calls":
            m = max(len(p.team) for p in self.players)
            for p in self.players:
                if len(p.team) == m and m > 1:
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
            p.left = p.actions
            p.shipped = False
        order = self.players[self.start:] + self.players[:self.start]
        while any(p.left for p in order):
            for p in order:
                if p.left:
                    self.take_action(p)
                    p.left -= 1

    def review(self):
        self.log("\n**Review**")
        pending = [(p, r) for p in self.players for r in p.repo if r.pending]
        if pending:
            dm = any(r.card.dm for _, r in pending)
            for _, r in pending:
                self.release_counter += 1
                r.pending, r.order = False, self.release_counter
            self.log(f"- Service Release: {', '.join(r.card.bname for _, r in pending)}" + (" — **data-model upgrade!**" if dm else ""))
            self.stats["releases"] += 1
            self.stats["dm_releases"] += dm
            for p in self.players:
                units = self.mig_units(p) * (2 if dm else 1)
                ignore = 0
                if any(e.name == "Gantt Artist" for e in p.team):
                    ignore += 2
                if p.role_key == "Project Manager":
                    ignore += 2
                units = max(0, units - ignore * (2 if dm else 1))
                if units:
                    pay_n = units if self.q == 4 else max(0, min(units, len(p.hand) - 3))
                    pay_n = min(pay_n, len(p.hand))
                    self.log(f"  - {p.name} migration: {units} unit(s).")
                    self.pay(p, pay_n, why="migration")
                    self.take_tickets(p, units - pay_n, "migration")
                    self.stats["migration_units"] += units
                if dm and p.contracts and not any(e.name.startswith("The Colleague") for e in p.team):
                    self.take_tickets(p, 1, "data-model migration scripts")
            if self.event.name == "Merge Conflict":
                shippers = [p for p in self.players if p.shipped]
                if len(shippers) >= 2:
                    for p in shippers:
                        self.take_tickets(p, 1, "merge conflict")
        else:
            self.log("- No release this quarter.")
        prod = self.product()
        for p in self.players:
            for c in p.contracts:
                if not c.active and prod[c.missing] > 0:
                    c.active = True
                    self.log(f"  - {p.name}'s presold {c.c.name} goes live.")
                    self.give(p, c.c.fee + c.tools * c.c.payout, "presale activated")
        for p in self.players:
            inc = sum(c.c.maint for c in p.contracts if c.active)
            if inc:
                self.give(p, inc, "maintenance")
        for p in self.players:
            p.actions = self.actions_base - (1 if p.tickets >= 5 else 0)
            if p.tickets >= 5:
                self.log(f"  - **Escalation:** {p.name} has {p.tickets} 🎫 → only {p.actions} actions next quarter.")
                self.stats["escalations"] += 1
            for e in p.team:
                e.exhausted = False
                e.uses = 2 if e.name == "After-Hours Hotfixer" else 1
            p.role_once = True
            if len(p.hand) > 7:
                self.pay(p, len(p.hand) - 7, why="hand limit")
        for c in list(self.market):
            if "Funding deadline" in c.kw and c.appeared == self.q:
                self.market.remove(c)
                self.log(f"  - {c.name} misses its funding deadline and leaves the market.")
        self.refill(self.q + 1)
        self.start = (self.start + 1) % self.n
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
            "Team Player": len(p.team) - 1,
        }[name]

    def score(self):
        self.log("\n## Year-end close / Jahresabschluss\n")
        res = {}
        for p in self.players:
            con = sum(c.c.stars for c in p.contracts if c.active) - 3 * sum(not c.active for c in p.contracts)
            rep = sum(r.card.stars for r in p.repo)
            res[p.name] = dict(contracts=con, repo=rep, tokens=p.stars, awards=0, tickets=-p.tickets)
        for a in self.awards:
            vals = {p.name: self.award_metric(a[0], p) for p in self.players}
            best = max(vals.values())
            win = [k for k, v in vals.items() if v == best]
            for k in win:
                res[k]["awards"] += 4 if len(win) == 1 else 2
            self.log(f"- Award **{a[0]}** ({a[2]}): {vals} → {', '.join(win)}")
        self.log("\n| Player | Role | Contracts | Repo features | ★ tokens | Awards | 🎫 | **Total** | Cards in hand |")
        self.log("|---|---|---|---|---|---|---|---|---|")
        for p in self.players:
            r = res[p.name]
            r["total"] = sum(r.values())
            self.log(f"| {p.name} | {p.role} | {r['contracts']} | {r['repo']} | {r['tokens']} | {r['awards']} | {r['tickets']} | **{r['total']}** | {len(p.hand)} |")
        ranked = sorted(self.players, key=lambda p: (res[p.name]["total"], -p.tickets, len(p.hand)), reverse=True)
        self.log(f"\n**Employee of the Year: {ranked[0].name} ({ranked[0].role})**")
        return res, ranked[0]

    def play(self):
        self.refill(1)
        self.log(f"- Awards this year: {', '.join(a[0] for a in self.awards)}")
        for p in self.players:
            self.log(f"- {p.name} starting hand: " + "; ".join(self.card_desc(c) for c in p.hand))
        for q in range(1, 5):
            self.q = q
            self.standup()
            self.sprint()
            self.review()
        return self.score()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--batch", type=int, default=0)
    args = ap.parse_args()
    if args.batch:
        tot, roles_win, roles_play = Counter(), Counter(), Counter()
        scores, margins = [], []
        for s in range(args.batch):
            g = Game(s, verbose=False)
            res, w = g.play()
            tot.update(g.stats)
            roles_win[w.role] += 1
            for p in g.players:
                roles_play[p.role] += 1
                scores.append(res[p.name]["total"])
                for k, v in res[p.name].items():
                    tot[f"score_{k}"] += v
            t = sorted((r["total"] for r in res.values()), reverse=True)
            margins.append(t[0] - t[1])
        n = args.batch
        print(f"{n} games, 2 players")
        print("avg score per player:", round(sum(scores) / len(scores), 1), " min", min(scores), " max", max(scores))
        print("avg winning margin:", round(sum(margins) / n, 1))
        for k in ["contracts", "repo", "tokens", "awards", "tickets"]:
            print(f"  avg {k}: {tot['score_' + k] / (2 * n):.1f}")
        for k in sorted(k for k in tot if not k.startswith("score_")):
            print(f"  {k}: {tot[k] / n:.2f} per game")
        print("win rate by role:")
        for r in roles_play:
            print(f"  {r}: {roles_win[r] / roles_play[r]:.0%} ({roles_play[r]} plays)")
        return
    g = Game(args.seed)
    g.log_lines.insert(0, f"# Simulated 2-player game (seed {args.seed}, rules v0.1)\n\n## Setup\n")
    g.play()
    out = f"sim_game_seed{args.seed}.md"
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(g.log_lines) + "\n")
    print("wrote", out)


if __name__ == "__main__":
    main()
