// Ship It! / Raus damit! — game engine (rules v0.11 + optional expansion 'Change Request' E0.5 + mini expansion 'Hotfix' H0.1) with AI players.
// The engine is UI-agnostic: every human decision goes through `this.ui` (see ui.js).
"use strict";

const D = window.GAME_DATA;
const SECT = Array.from("⚡🔥💧♨📡");
const TECH = Array.from("🗺📊🔌📱");
const ALLI = SECT.concat(TECH);
const icons = (s) => Array.from((s || "").replace(/️/g, "")).filter((c) => ALLI.includes(c));
const countOf = (arr) => arr.reduce((m, x) => ((m[x] = (m[x] || 0) + 1), m), {});
const sum = (arr, f = (x) => x) => arr.reduce((a, x) => a + f(x), 0);
// i18n: English names stay the internal ids; these pick the display text for window.LANG (see i18n.js).
const DE = () => window.LANG === "de";
const T = (en, de) => (DE() ? de : en);
const N = (o, f = "name") => (o ? (DE() && o[f + "De"] ? o[f + "De"] : o[f]) : "");
const RL = (key) => (DE() ? (D.roleLabelDe || {})[key] || key : key);
const NM = (en) => N(D.main.find((c) => c.name === en)) || en;
const cardsW = (k) => T(k === 1 ? "card" : "cards", k === 1 ? "Karte" : "Karten");
const ART = (o) => (o && o.art ? `<img class="optart" src="${o.art}" alt="">` : "");
const AB = (s) => (DE() ? String(s || "").replace("[Free]", "[Frei]").replace("[Action]", "[Aktion]") : s);

function makeRng(seed) {
  return function () {
    seed |= 0; seed = (seed + 0x6d2b79f5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

let UID = 0;

class Game {
  constructor({ nPlayers, humanName, ui, seed, options = {} }) {
    this.n = nPlayers;
    this.ui = ui;
    this.seed = seed ?? Math.floor(Math.random() * 1e9);  // shown in bug reports, so a game can be replayed
    this.rnd = makeRng(this.seed);
    // Expansion switches: exp = core pack (roles, customers, events, awards), objectives, motto = null | "random" | key.
    const X = D.exp || {};
    // Guided tutorial (tutorial.js): 2 players, base game only, fixed cards and scripted steps.
    this.tut = options.tutorial && window.ShipItTutorial ? window.ShipItTutorial.create() : null;
    if (this.tut) options = {};
    this.opt = { exp: !!options.exp, objectives: !!options.objectives, motto: options.motto || null, booster: !!options.booster, hotfix2: !!options.hotfix2 && !!D.booster2, insolvency: !!options.insolvency, rolepick: !!options.rolepick };
    const H = D.booster || {}; // mini expansion "Hotfix": awards + events; objectives/mottos join the two modules
    const HB = this.opt.booster && D.booster ? H : { awards: [], events: [], objectives: [], mottos: [] };
    this.hb = HB;
    if (nPlayers > 4) this.opt.exp = true; // 5 players need the expansion's roles and customers
    this.motto = null;
    if (this.opt.motto && X.mottos) {
      const pool = X.mottos.concat(HB.mottos);
      this.motto = this.opt.motto === "random"
        ? pool[Math.floor(this.rnd() * pool.length)]
        : X.mottos.concat(H.mottos || []).find((m) => m.key === this.opt.motto) || null;
    }
    this.mk = this.motto ? this.motto.key : null;
    this.actionsBase = nPlayers === 2 ? 4 : 3;
    const mainCards = D.main.concat(this.opt.hotfix2 && D.booster2.main ? D.booster2.main : []); // Testfall T0.3: +24 cards
    this.deck = this.shuffle(mainCards.map((c) => ({ ...c, skillsArr: icons(c.skills), biconsArr: icons(c.bicons) })));
    this.discardPile = [];
    this.cdeck = this.shuffle(D.customers.concat(this.opt.exp ? X.customers : []).map((c) => ({
      ...c, sectorsArr: icons(c.sectors), techArr: icons(c.tech), appeared: null, availFrom: null,
    })));
    this.events = this.shuffle(D.events.concat(this.opt.exp ? X.events : [], HB.events));
    const awardPool = this.shuffle(D.awards.concat(this.opt.exp ? X.awards : [], HB.awards, this.opt.hotfix2 ? D.booster2.awards : []));
    this.awards = awardPool.slice(0, this.mk === "awards4" ? 4 : 3);
    this.awardPool = awardPool.slice(this.awards.length); // Management (Testfall) draws 2 more from here
    this.market = [];
    this.q = 0;
    this.quarter = null;
    this.event = null;
    this.releaseCounter = 0;
    this.shipSeq = 0;
    this.firstSaleDone = false;
    this.phase = "setup";
    this.over = false;
    const aiNames = ["Alex", "Kim", "Sam", "Robin"].map((n) => n + T(" (AI)", " (KI)"));
    this.players = [];
    for (let i = 0; i < nPlayers; i++) {
      this.players.push({
        idx: i, name: i === 0 ? humanName || T("You", "Du") : aiNames[i - 1], isHuman: i === 0,
        role: null, roleKey: null, hand: [], team: [], repo: [], contracts: [],
        tickets: 0, stars: 0, actions: this.actionsBase, qActions: this.actionsBase, left: 0, shipped: false, shipCount: 0, roleOnce: true,
        objective: null, objOffer: [],
      });
    }
    this.start = 0;
  }

  // ---------------------------------------------------------------- helpers
  shuffle(a) {
    for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(this.rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
    return a;
  }
  log(msg, cls = "") { this.ui.log(this.youGrammar(msg), cls); }
  // Log lines are written in the 3rd person ("<name> zieht 2"). For the default human name "Du"/"You", conjugate the verb.
  youGrammar(msg) {
    const n = this.players && this.players[0] && this.players[0].name;
    if (n !== "Du" && n !== "You") return msg;
    const de = (v) => ({ ist: "bist", wird: "wirst", hat: "hast", darf: "darfst", kann: "kannst", muss: "musst", weiß: "weißt" })[v]
      || (/(ss|ß|tz|z|x)t$/.test(v) ? v : /t$/.test(v) ? v.slice(0, -1) + "st" : v);
    const en = (v) => ({ has: "have", is: "are", does: "do", was: "were" })[v]
      || (/ies$/.test(v) ? v.slice(0, -3) + "y" : /(ch|sh|ss|x)es$/.test(v) ? v.slice(0, -2) : /s$/.test(v) && !/ss$/.test(v) ? v.slice(0, -1) : v);
    const pn = `<b class="pn p0">${n}</b>`;
    return msg
      .split(pn + "'s ").join(`<b class="pn p0">Your</b> `)
      .replace(new RegExp(`(${pn} (?:<b>)?)([A-Za-zÄÖÜäöüß]+)`, "g"), (m, pre, v) => pre + (n === "Du" ? de(v) : en(v)))
      .split(` von ${pn}`).join(` von <b class="pn p0">dir</b>`)
      .split(` of ${pn}`).join(` of <b class="pn p0">yours</b>`)
      .split(`${pn} most recently forgot to book their hours`).join(`${pn} most recently forgot to book your hours`);
  }
  human() { return this.players[0]; }
  others(p) { return this.players.filter((o) => o !== p); }
  pname(p) { return `<b class="pn p${p.idx}">${p.name}</b>`; }

  draw(k) {
    const out = [];
    for (let i = 0; i < k; i++) {
      if (!this.deck.length) {
        if (!this.discardPile.length) break;
        this.deck = this.shuffle(this.discardPile);
        this.discardPile = [];
        this.log(T("Main deck reshuffled.", "Hauptstapel neu gemischt."), "dim");
      }
      out.push(this.deck.pop());
    }
    return out;
  }
  give(p, k, why) {
    if (k <= 0) return;
    const cards = this.draw(k);
    p.hand.push(...cards);
    this.log(T(`${this.pname(p)} draws ${cards.length} (${why}).`, `${this.pname(p)} zieht ${cards.length} (${why}).`), "dim");
  }
  ready(p, role) { return p.team.filter((e) => !e.exhausted && (!role || e.role === role)); }
  exhaust(p, e, times = 1) {
    e.uses -= times;
    if (e.uses <= 0) e.exhausted = true;
    if (e.name === "Working Student") {
      p.team = p.team.filter((x) => x !== e);
      this.discardPile.push(e.card);
      this.log(T(`${this.pname(p)}'s Working Student leaves (semester ends).`, `${e.label} von ${this.pname(p)} geht (Semesterende).`), "dim");
    }
  }
  tools(p) { return sum(p.contracts, (c) => c.tools); }
  migUnits(p) { return sum(p.contracts, (c) => c.tools * (c.c.kw.includes("National") ? 2 : 1)); }
  released(name) {
    return this.players.some((p) => p.repo.some((r) => r.card.bname === name && !r.pending && !r.facedown));
  }
  anyPending() { return this.players.some((p) => p.repo.some((r) => r.pending)); }
  handLimit(p) { return (this.mk === "hand5" ? 5 : 7) + (p.roleKey === "Admin" ? 2 : 0); }
  hireCost(p, c) {
    return Math.max(0, c.cost - (p.roleKey === "Admin" ? 1 : 0) - (this.has(p, "HR Officer") ? 1 : 0) - (this.mk === "hirecut" ? 1 : 0) - (this.event && this.event.name === "Back from Parental Leave" ? 1 : 0))
      + (this.evHits(p, "Skills Shortage") ? 1 : 0);
  }
  // v0.10: upgrade an employee to a hand card of the same role with equal or higher hire cost.
  // Pay the difference, min. 1; Administration: its −1 applies, min. 0. Skills Shortage: +1.
  upgradeCost(p, old, c) {
    const diff = c.cost - old.card.cost;
    const red = (p.roleKey === "Admin" ? 1 : 0) + (this.has(p, "HR Officer") ? 1 : 0); // Administration role, HR Officer (Testfall)
    return (red ? Math.max(0, diff - red) : Math.max(1, diff)) + (this.evHits(p, "Skills Shortage") ? 1 : 0);
  }
  // Testfall, role Training: once per quarter a promotion costs no action; promoting an employee with hire cost 0 or 1 gives +1★.
  canFreeUpgrade(p) { return p.roleKey === "Training" && p.roleOnce; }
  trainingStar(p, old) { return p.roleKey === "Training" && old.card.cost <= 1; }
  upgradeOptions(p, c) {
    return p.team.filter((e) => !e.isRole && e.role === c.role && c.cost >= e.card.cost && this.upgradeCost(p, e, c) <= p.hand.length - 1)
      .map((e) => ({ type: "upgrade", card: c, old: e, cost: this.upgradeCost(p, e, c) }));
  }
  product(withPending = false, p = null) {
    const cnt = countOf(icons(D.core.icons).concat(this.mk === "cloud" ? ["🔌"] : []));
    for (const p of this.players) for (const r of p.repo) {
      if (r.facedown || (r.pending && !withPending)) continue;
      for (const i of r.card.biconsArr) cnt[i] = (cnt[i] || 0) + 1;
    }
    if (this.event && this.event.name === "Dead Zone" && !this.released("Offline Mode") && (!p || this.evHits(p, "Dead Zone"))) cnt["📱"] = 0;
    return cnt;
  }
  tableStars(p) {
    return sum(p.contracts.filter((c) => c.active), (c) => c.c.stars) + sum(p.repo, (r) => r.card.stars);
  }
  hasOldColleague(p) { return p.team.some((e) => e.name.startsWith("The Colleague Who Understands")); }
  // ---------------------------------------------------------------- Testfall T0.3: main-deck employees
  has(p, name) { return p.team.some((e) => e.name === name); }
  // The current event is `name` and affects p. DevOps Engineer shields two events; the Data Protection Officer once per game any
  // event (except those that change the shared product: Release Postponed, Wrong Coordinate System, Intern Deletes the Test Database).
  evHits(p, name) {
    const shield = { "Merge Conflict": "DevOps Engineer", "Update During the Customer Demo": "DevOps Engineer" };
    return !!(this.event && this.event.name === name) && !(shield[name] && this.has(p, shield[name])) && p.evImmuneQ !== this.q;
  }
  // AI: use the Data Protection Officer on this event? Only when it clearly hurts p.
  dpoWorth(p, ev) {
    const max = (f) => Math.max(...this.players.map(f));
    switch (ev) {
      case "Headhunter Calls": return p.team.length === max((o) => o.team.length) && p.team.length > 1;
      case "License Audit": return p.contracts.length > 0 && p.contracts.length === max((o) => o.contracts.length) && p.hand.length >= 2;
      case "Budget Cut": return p.hand.length >= 6;
      case "Penetration Test": return p.contracts.some((c) => c.c.techArr.includes("🔌")) && !this.released("Single Sign-On");
      case "Excavator Finds the Cable": return p.contracts.some((c) => c.c.techArr.includes("🗺")) && this.q >= 3;
      case "Autumn Storm": return p.contracts.some((c) => c.c.sectorsArr.some((s) => s === "⚡" || s === "📡")) && !p.contracts.some((c) => c.c.kw.includes("Tree assessment"));
      default: return (ev === "New Regulation" || ev === "Dead Zone") && this.q >= 3;
    }
  }
  async dataProtection() {
    const ev = this.event.name;
    if (["Release Postponed", "Wrong Coordinate System", "Intern Deletes the Test Database"].includes(ev)) return;
    for (const p of this.players) {
      if (!this.has(p, "Data Protection Officer") || p.dpoUsed) continue;
      const use = p.isHuman
        ? await this.ui.chooseOption({ title: NM("Data Protection Officer"), text: T(`Once per game: shall <b>${N(this.event)}</b> not affect you this quarter?`, `Einmal pro Partie: Soll <b>${N(this.event)}</b> dich in diesem Quartal nicht betreffen?`),
            options: [{ label: T("Yes, use it now", "Ja, jetzt einsetzen"), value: true }, { label: T("No, save it", "Nein, aufheben"), value: false }] })
        : this.dpoWorth(p, ev);
      if (!use) continue;
      p.dpoUsed = true;
      p.evImmuneQ = this.q;
      this.log(T(`${this.pname(p)}: ${NM("Data Protection Officer")} — ${N(this.event)} doesn't affect you this quarter.`, `${this.pname(p)}: ${NM("Data Protection Officer")} — ${N(this.event)} betrifft dich in diesem Quartal nicht.`), "good");
    }
  }
  tenderCost(p, con) { return con.kw.includes("Public tender") && !this.has(p, "In-House Counsel") ? this.n : 0; }
  // [cards, ★] a ready Sales employee (or Sales role card) adds when you sell `con`
  salesBonus(p, e, con) {
    if (e.isRole) return [1, 0]; // v0.9
    if (e.name === "Sales Rep") return [2, 0];
    if (e.name === "Key Account Manager") return [1, con.stars >= 4 ? 1 : 0];
    if (e.name === "Authorized Signatory" || e.name === "Partner Manager") return [1, 0];
    if (e.name === "Bid Manager") return con.kw.includes("Public tender") ? [2, 1] : [1, 0];
    return [0, 0];
  }
  // [extra cards, every other player draws 1] for billable hours with this employee
  bookExtra(e) { return e && e.name === "Experienced Trainer" ? [1, false] : e && e.name === "Webinar Host" ? [1, true] : [0, false]; }
  billable(p) { return this.ready(p).filter((e) => (e.role === "Project Dev" || e.role === "Consultant") && e.name !== "E-Learning Author"); }
  // Head of Development: may also ship with the skills of your other Standard Devs
  shipSkills(p, e) {
    if (e.name !== "Head of Development") return e.skills;
    return [...new Set(e.skills.concat(...p.team.filter((x) => x !== e && x.role === "Standard Dev").map((x) => x.skills)))];
  }
  // Product Owner (card for the roadmap) and UX Designer (feature with 📱) draw 1 card when shipping
  shipDraw(c, e) { return (e.name === "Product Owner" && this.roadmapHit(c)) || (e.name === "UX Designer" && c.btype === "Feature" && c.biconsArr.includes("📱")); }

  empFromCard(card) {
    return { uid: ++UID, card, name: card.name, role: card.role, skills: card.skillsArr, ability: card.ability,
      label: N(card), isRole: false, exhausted: false, uses: card.name === "After-Hours Hotfixer" ? 2 : 1 };
  }
  empFromRole(role) {
    return { uid: ++UID, card: null, role_: role, name: role.name, label: N(role), role: role.key, skills: TECH.slice(), ability: role.ability,
      isRole: true, exhausted: false, uses: 1 };
  }
  // ---------------------------------------------------------------- expansion: objectives
  objectiveMet(p, key) {
    const cs = p.contracts.filter((c) => c.active);
    const cnt = (icon) => sum(cs, (c) => c.c.techArr.filter((i) => i === icon).length);
    switch (key) {
      case "muni2": return cs.filter((c) => c.c.type === "Small municipal utility").length >= 2;
      case "repo4": return p.repo.length >= 4;
      case "tix1": return p.tickets <= 1;
      case "sect4": return new Set(cs.flatMap((c) => c.c.sectorsArr)).size >= 4;
      case "dm2": return p.repo.filter((r) => r.card.dm).length >= 2;
      case "team3": return p.team.length - 1 >= 3;
      case "big1": return cs.some((c) => c.c.stars >= 7);
      case "if4": return cnt("🔌") >= 4;
      case "mob3": return cnt("📱") >= 3;
      case "mod2": return p.repo.filter((r) => r.card.btype === "Module").length >= 2;
      case "types4": return new Set(cs.map((c) => c.c.type)).size >= 4;
      case "tools3": return this.tools(p) >= 3;
      case "maint6": return sum(cs, (c) => c.c.maint) >= 6;
      // mini expansion "Hotfix"
      case "teamval": return this.teamValue(p) >= 5;
      case "fibre2": return cs.filter((c) => c.c.sectorsArr.includes("📡")).length >= 2;
      case "early2": return (p.activeQ2 || 0) >= 2;
      case "closed2": return (p.closed || 0) >= 2;
      default: return false;
    }
  }
  teamValue(p) { return sum(p.team.filter((e) => !e.isRole), (e) => e.card.cost); }
  marketSize() { return this.n + (this.mk === "market3" ? 3 : 2); }
  refreshUses(e) { e.uses = e.name === "After-Hours Hotfixer" ? 2 : 1; }

  // ---------------------------------------------------------------- payments & prompts
  keepValue(p, c) {
    return c.stars + 0.3 * c.biconsArr.length + (this.roleNeed(p, c.role) >= 0.5 ? 1 : 0) + this.rnd() * 0.3;
  }
  aiPick(p, pool, k) { return pool.slice().sort((a, b) => this.keepValue(p, a) - this.keepValue(p, b)).slice(0, k); }

  // Returns the cards to pay, [] for nothing to pay, or null if the human cancelled (only when cancelable).
  async choosePayment(p, k, exclude, why, cancelable = false) {
    if (k <= 0) return [];
    let pool = p.hand.filter((c) => c !== exclude);
    if (pool.length < k) return [];
    if (this.tut && p.isHuman) { const safe = pool.filter((c) => !this.tut.keep(c)); if (safe.length >= k) pool = safe; }
    return p.isHuman
      ? await this.ui.pickCards({ title: T(`Pay ${k} ${cardsW(k)}`, `${k} ${cardsW(k)} zahlen`), text: T(`Discard ${k} ${cardsW(k)} from your hand for ${why}.`, `Wirf ${k} ${cardsW(k)} aus deiner Hand ab für ${why}.`), cards: pool, count: k, suggested: this.aiPick(p, pool, k), cancelable })
      : this.aiPick(p, pool, k);
  }
  commitPayment(p, chosen, why) {
    if (!chosen || !chosen.length) return;
    for (const c of chosen) { p.hand.splice(p.hand.indexOf(c), 1); this.discardPile.push(c); }
    const k = chosen.length;
    this.log(T(`${this.pname(p)} pays ${k} ${cardsW(k)} for ${why}.`, `${this.pname(p)} zahlt ${k} ${cardsW(k)} für ${why}.`), "dim");
  }
  async pay(p, k, exclude, why) {
    if (k <= 0) return true;
    if (p.hand.filter((c) => c !== exclude).length < k) return false;
    this.commitPayment(p, await this.choosePayment(p, k, exclude, why), why);
    return true;
  }
  takeTickets(p, k, why) {
    if (k <= 0) return;
    p.tickets += k;
    this.log(T(`${this.pname(p)} takes ${k} 🎫 (${why}) → ${p.tickets} 🎫.`, `${this.pname(p)} nimmt ${k} 🎫 (${why}) → ${p.tickets} 🎫.`), "bad");
  }
  async chooseEmployee(p, list, title, text, aiChoice, cancelable = false) {
    if (!list.length) return null;
    if (!p.isHuman) return aiChoice;
    return this.ui.chooseOption({ title, text, cancelable, options: list.map((e) => ({ label: `${e.label}${e.isRole ? T(" (role card)", " (Rollenkarte)") : ""} — ${RL(e.role)}`, value: e })) });
  }
  // Free actions of the human can be taken back until the turn's real action is done (they reveal nothing).
  undoable(p, restore) {
    if (p.isHuman && this.ui.pushUndo) this.ui.pushUndo(restore);
  }

  // ---------------------------------------------------------------- setup
  async setup() {
    if (this.tut) return this.tut.setup(this);
    if (this.motto) this.log(`${T("Year motto", "Jahresmotto")}: <b>${N(this.motto)}</b> — ${N(this.motto, "rule")}`, "event");
    // Testfall: its replacement card takes the place of the base game's Project Development
    const repl = this.opt.hotfix2 && D.booster2.replaceRoles ? D.booster2.replaceRoles : [];
    const baseRoles = D.roles.map((r) => repl.find((x) => x.name === r.name) || r);
    const all = baseRoles.concat(this.opt.exp ? D.exp.roles : [], this.opt.hotfix2 ? D.booster2.roles : []);
    const roles = this.shuffle(all.slice());
    if (this.opt.rolepick) { // variant "Role choice": the human picks any available role, the AIs draw from the rest
      const me = this.players.find((q) => q.isHuman);
      const mine = await this.ui.chooseOption({ title: T("Choose your department", "Wähle deine Abteilung"), text: T("Role choice: pick any role. The AI colleagues take theirs from the rest.", "Rollenwahl: Wähle eine beliebige Rolle. Die KI-Kolleginnen und -Kollegen nehmen ihre aus den übrigen."), options: all.map((r) => ({ label: ART(r) + `<b>${N(r)}</b><br><small>${AB(N(r, "ability"))}</small>`, value: r })) });
      const rest = roles.filter((r) => r !== mine);
      for (const p of this.players) this.assignRole(p, p === me ? mine : rest.splice(Math.floor(this.rnd() * rest.length), 1)[0]);
    } else if (2 * this.n <= roles.length) {
      for (const p of this.players) {
        const offer = roles.splice(0, 2);
        const pick = p.isHuman
          ? await this.ui.chooseOption({ title: T("Choose your department", "Wähle deine Abteilung"), text: T("You are dealt two role cards. Keep one.", "Du bekommst zwei Rollenkarten. Behalte eine."), options: offer.map((r) => ({ label: ART(r) + T(`<b>${r.name}</b><br><small>${r.ability}</small>`, `<b>${r.nameDe}</b><br><small>${AB(r.abilityDe)}</small>`), value: r })) })
          : offer[Math.floor(this.rnd() * 2)];
        this.assignRole(p, pick);
      }
    } else {
      const dealt = roles.slice(0, this.n);
      const faceUp = roles.slice(this.n);
      const choice = new Array(this.n);
      for (let i = this.n - 1; i >= 0; i--) {
        const p = this.players[i];
        const opts = [dealt[i], ...faceUp];
        let pick;
        if (p.isHuman) {
          pick = await this.ui.chooseOption({ title: T("Choose your department", "Wähle deine Abteilung"), text: T(`You were dealt <b>${dealt[i].name}</b>. You may keep it or swap it for a face-up role.`, `Du hast <b>${dealt[i].nameDe}</b> bekommen. Du kannst sie behalten oder gegen eine offene Rolle tauschen.`), options: opts.map((r, k) => ({ label: `${ART(r)}${k === 0 ? T("Keep: ", "Behalten: ") : T("Swap for: ", "Tauschen gegen: ")}<b>${N(r)}</b><br><small>${AB(N(r, "ability"))}</small>`, value: r })) });
        } else pick = opts[Math.floor(this.rnd() * opts.length)];
        if (pick !== dealt[i]) faceUp[faceUp.indexOf(pick)] = dealt[i];
        choice[i] = pick;
      }
      this.players.forEach((p, i) => this.assignRole(p, choice[i]));
    }
    for (const p of this.players) p.hand = this.draw(this.mk === "start7" ? 7 : 5);
    await this.managementAward();
    if (this.opt.objectives) await this.dealObjectives();
    this.start = Math.floor(this.rnd() * this.n);
    this.log(T(`${this.pname(this.players[this.start])} most recently forgot to book their hours and starts.`, `${this.pname(this.players[this.start])} hat zuletzt vergessen, Stunden zu buchen, und beginnt.`));
    this.openingMarket();
    this.refill(1);
    this.log(`${T("This year's awards", "Auszeichnungen dieses Jahres")}: <b>${this.awards.map((a) => N(a)).join("</b>, <b>")}</b>.`);
  }
  // Testfall, role Management: draw 2 more awards, add 1 face up, put the other back.
  async managementAward() {
    const p = this.players.find((q) => q.roleKey === "CEO");
    if (!p || this.awardPool.length < 2) return;
    const offer = this.awardPool.splice(0, 2);
    let pick;
    if (p.isHuman) {
      pick = await this.ui.chooseOption({ title: T("Management sets the KPIs", "Die Geschäftsführung legt die Kennzahlen fest"),
        text: T("Add one of these awards to this year's awards. At game end you get +1★ for each award you win.", "Lege eine dieser Auszeichnungen zu den Auszeichnungen dieses Jahres. Bei Spielende bekommst du +1★ für jede Auszeichnung, die du gewinnst."),
        options: offer.map((a) => ({ label: `${ART(a)}<b>${N(a)}</b><br><small>${N(a, "cond")}</small>`, value: a })) });
    } else {
      // the AI counts as Sales: it prefers awards for selling contracts
      const SALES = ["Customer Darling", "License Champion", "Key Account Hero", "Customer Variety", "Maintenance Champion", "Pure Standard", "Full Coverage", "Interface Pope", "Field Service Pro"];
      const rank = (a) => (SALES.includes(a.name) ? 1 : 0) + this.rnd() * 0.5;
      pick = rank(offer[0]) >= rank(offer[1]) ? offer[0] : offer[1];
    }
    this.awards.push(pick);
    this.awardPool.push(offer.find((a) => a !== pick));
    this.log(T(`${this.pname(p)} (Management) adds the award <b>${pick.name}</b>.`, `${this.pname(p)} (Geschäftsführung) legt die Auszeichnung <b>${pick.nameDe}</b> dazu.`), "event");
  }
  async dealObjectives() {
    const objs = this.shuffle(D.exp.objectives.concat(this.hb.objectives));
    for (const p of this.players) {
      const offer = objs.splice(0, 2);
      p.objOffer = offer;
      p.objective = p.isHuman
        ? await this.ui.chooseOption({ title: T("Target agreement", "Zielvereinbarung"), text: T("Keep one target agreement secretly. If you meet it at game end, you score its ★.", "Behalte eine Zielvereinbarung verdeckt. Erfüllst du sie bei Spielende, bekommst du ihre ★."), options: offer.map((o) => ({ label: `${ART(o)}<b>${N(o)}</b> — ★${o.stars}<br><small>${N(o, "cond")}</small>`, value: o })) })
        : offer[Math.floor(this.rnd() * 2)];
    }
    this.log(T("Everyone keeps one secret target agreement.", "Alle behalten eine geheime Zielvereinbarung."), "dim");
  }
  assignRole(p, role) {
    p.role = role;
    p.roleKey = role.abil || role.key; // expansion roles count as an existing type (role.key) but have their own ability
    p.team = [this.empFromRole(role)];
    this.log(T(`${this.pname(p)} works in <b>${role.name}</b>.`, `${this.pname(p)} arbeitet in der Abteilung <b>${role.nameDe}</b>.`));
  }

  // ---------------------------------------------------------------- main loop
  async play() {
    await this.setup();
    this.ui.render();
    await this.tutInfo("intro");
    await this.tutInfo("table");
    for (let q = 1; q <= 4; q++) {
      this.q = q;
      await this.standup();
      await this.tutInfo("standup" + q);
      await this.sprint();
      await this.review();
      if (this.tut && q === 2) {
        const i = this.tut.info("end");
        const goOn = await this.ui.chooseOption({ title: i.title, text: i.text, options: [
          { label: T("Play on to the end", "Bis zum Ende weiterspielen"), value: true },
          { label: T("New game", "Neues Spiel"), value: false }] });
        this.tut = null;
        if (this.ui.setTutStep) this.ui.setTutStep(null);
        if (!goOn) { this.ui.newGame(); return; }
        this.ui.render();
      }
    }
    this.over = true;
    this.phase = "end";
    const res = this.score();
    this.ui.render();
    this.ui.showEnd(res);
  }

  async tutInfo(key) {
    const i = this.tut && this.tut.info(key);
    if (i) await this.ui.chooseOption({ title: i.title, text: i.text, options: [{ label: T("Continue", "Weiter"), value: true }] });
  }

  // v0.7 setup: reveal customers until at least 2 contracts need only BIS Core's sectors (⚡ and/or 💧);
  // surplus cards are shuffled back into the customer deck.
  openingMarket() {
    const core = (c) => c.sectorsArr.every((s) => s === "⚡" || s === "💧");
    const need = 2, size = this.marketSize(), drawn = [];
    while (this.cdeck.length && drawn.filter(core).length < need) drawn.push(this.cdeck.pop());
    if (drawn.length <= size) { for (const c of drawn.reverse()) this.cdeck.push(c); return; }
    const ok = drawn.filter(core).slice(0, need);
    const keep = ok.concat(drawn.filter((c) => !ok.includes(c)).slice(0, size - ok.length));
    const back = drawn.filter((c) => !keep.includes(c));
    this.cdeck.push(...back);
    this.cdeck = this.shuffle(this.cdeck);
    for (const c of keep.reverse()) this.cdeck.push(c); // refill pops from the end -> these come out first
    this.log(T(`Opening market: ${back.length} customer ${back.length === 1 ? "card" : "cards"} shuffled back so that 2 contracts fit BIS Core (⚡ 💧).`,
      `Startmarkt: ${back.length} ${back.length === 1 ? "Kundenkarte" : "Kundenkarten"} zurückgemischt, damit 2 Verträge zum BIS-Kern (⚡ 💧) passen.`), "dim");
  }
  refill(appearQ) {
    while (this.market.length < this.marketSize() && this.cdeck.length) this.reveal(appearQ);
  }
  reveal(appearQ) {
    const c = this.cdeck.pop();
    c.appeared = appearQ;
    c.availFrom = appearQ + (c.kw.includes("Committee") ? 1 : 0);
    this.market.push(c);
    return c;
  }

  async exhaustLeast(p, why) {
    const r = this.ready(p);
    if (!r.length) return;
    const order = { Sales: 0, "Project Manager": 1, Support: 2, Consultant: 3, "Project Dev": 4, "Standard Dev": 5 };
    const ai = r.slice().sort((a, b) => order[a.role] - order[b.role] || (a.isRole ? 1 : 0) - (b.isRole ? 1 : 0))[0];
    const e = await this.chooseEmployee(p, r, T("Exhaust an employee", "Mitarbeiter erschöpfen"), T(`Choose an employee to exhaust (${why}).`, `Wähle einen Mitarbeiter, der erschöpft wird (${why}).`), ai);
    e.exhausted = true;
    this.log(T(`${this.pname(p)} exhausts ${e.label} (${why}).`, `${this.pname(p)} erschöpft ${e.label} (${why}).`), "dim");
  }

  async standup() {
    this.phase = "standup";
    this.quarter = D.quarters[this.q - 1];
    this.event = this.events.pop();
    this.firstSaleDone = false;
    this.ui.quarterBanner(this.quarter, this.event);
    this.ui.render();
    this.log(`<span class="qhead">${N(this.quarter)}</span>`, "q");
    this.log(`${T("Event", "Ereignis")}: <b>${N(this.event)}</b> — ${N(this.event, "effect")}`, "event");
    for (const p of this.players) p.hackUsed = false;
    if (this.event.name === "User Conference") for (let i = 0; i < 2 && this.cdeck.length; i++) this.reveal(this.q);
    if (this.q === 1) for (const p of this.players) this.give(p, 2, T("budget approval", "Budgetfreigabe"));
    if (this.q === 2 && this.cdeck.length) this.reveal(2);
    if (this.q === 4) for (let i = 0; i < 2 && this.cdeck.length; i++) this.reveal(4);
    if (this.q === 3) for (const p of this.players) await this.exhaustLeast(p, T("summer holidays", "Sommerurlaub"));
    const ev = this.event.name;
    await this.dataProtection();
    for (const p of this.players) {
      if (!this.evHits(p, ev)) continue;
      if (ev === "Meeting That Could Have Been an Email") await this.exhaustLeast(p, T("meeting", "Meeting"));
      else if (ev === "Excavator Finds the Cable" && p.contracts.some((c) => c.c.techArr.includes("🗺"))) {
        let payCard = p.hand.length >= 3;
        if (p.isHuman) payCard = p.hand.length > 0 && await this.ui.chooseOption({ title: N(this.event), text: T("You hold a 🗺 contract. Discard 1 card or take 1 🎫?", "Du hast einen 🗺-Vertrag. 1 Karte abwerfen oder 1 🎫 nehmen?"), options: [{ label: T("Discard 1 card", "1 Karte abwerfen"), value: true }, { label: T("Take 1 🎫", "1 🎫 nehmen"), value: false }] });
        if (payCard && p.hand.length) await this.pay(p, 1, null, T("the excavator", "den Bagger"));
        else this.takeTickets(p, 1, T("excavator", "Bagger"));
      } else if (ev === "Wiki Reorganization" && p.hand.length) await this.pay(p, 1, null, T("the wiki reorganization", "die Wiki-Umstrukturierung"));
      else if (ev === "Ticket System Migration" && p.tickets >= 3) {
        p.tickets -= 1;
        this.log(T(`${this.pname(p)}: 1 🎫 lost in migration → ${p.tickets}.`, `${this.pname(p)}: 1 🎫 bei der Migration verloren → ${p.tickets}.`), "good");
      } else if (ev === "Month-End Close") this.give(p, this.tools(p), T("month-end close", "Monatsabschluss"));
      else if (ev === "Penetration Test" && p.contracts.some((c) => c.c.techArr.includes("🔌")) && !this.released("Single Sign-On")) this.takeTickets(p, 1, N(this.event));
      else if (ev === "Christmas Party" && p.tickets) {
        p.tickets -= 1;
        this.log(T(`${this.pname(p)}: Christmas party, 1 🎫 forgotten → ${p.tickets}.`, `${this.pname(p)}: Weihnachtsfeier, 1 🎫 vergessen → ${p.tickets}.`), "good");
      } else if (ev === "Autumn Storm" && p.contracts.some((c) => c.c.sectorsArr.some((s) => s === "⚡" || s === "📡"))) {
        if (p.contracts.some((c) => c.c.kw.includes("Tree assessment"))) {
          p.stars += 1;
          this.log(T(`${this.pname(p)}: the tree assessment paid off — +1★ ("Told you so").`, `${this.pname(p)}: Die Baumbewertung hat sich gelohnt — +1★ („Hab ich doch gesagt“).`), "good");
        } else this.takeTickets(p, 1, N(this.event));
      } else if (ev === "New Org Chart" && p.hand.length) await this.pay(p, 1, null, T("the org chart workshop", "den Organigramm-Workshop"));
      else if (ev === "Budget Cut" && p.hand.length >= 6) await this.pay(p, 2, null, T("the budget cut", "die Budgetkürzung"));
      else if (ev === "Customer Advisory Board" && p.contracts.some((c) => c.active)) this.give(p, 1, N(this.event));
    }
    if (ev === "License Audit") {
      const m = Math.max(...this.players.map((p) => p.contracts.length));
      for (const p of this.players) if (m && p.contracts.length === m && this.evHits(p, ev)) await this.pay(p, Math.min(2, p.hand.length), null, T("the license audit", "das Lizenzaudit"));
    }
    if (ev === "Intern Deletes the Test Database") {
      const rel = this.players.flatMap((o) => o.repo).filter((r) => !r.pending && !r.facedown);
      if (rel.length) {
        const r = rel.reduce((a, b) => (a.order > b.order ? a : b));
        r.pending = true;
        r.shipIdx = ++this.shipSeq;
        this.log(T(`${r.card.bname} is pending again.`, `${r.card.bnameDe} ist wieder ausstehend.`), "bad");
      }
    }
    if (ev === "Headhunter Calls") {
      const m = Math.max(...this.players.map((p) => p.team.length));
      for (const p of this.players) {
        if (p.team.length !== m || m <= 1 || !this.evHits(p, ev)) continue;
        const cand = p.team.filter((e) => !e.isRole && !e.name.startsWith("The Colleague"));
        if (!cand.length) continue;
        const ai = cand.slice().sort((a, b) => (this.roleNeed(p, a.role) + a.card.cost * 0.1) - (this.roleNeed(p, b.role) + b.card.cost * 0.1))[0];
        const e = await this.chooseEmployee(p, cand, N(this.event), T("You have the most employees. Choose one who leaves.", "Du hast die meisten Mitarbeiter. Wähle einen, der geht."), ai);
        p.team = p.team.filter((x) => x !== e);
        this.discardPile.push(e.card);
        this.log(T(`Headhunter: ${this.pname(p)} loses ${e.label}.`, `Headhunter: ${this.pname(p)} verliert ${e.label}.`), "bad");
      }
    }
    if (ev === "Wrong Coordinate System") {
      const rel = this.players.flatMap((o) => o.repo).filter((r) => !r.pending && !r.facedown && r.card.biconsArr.includes("🗺"));
      if (rel.length) {
        const r = rel.reduce((a, b) => (a.order > b.order ? a : b));
        r.facedown = true;
        this.log(T(`${r.card.bname} is turned face down (everything is 200 km off).`, `${r.card.bnameDe} wird verdeckt umgedreht (alles liegt 200 km daneben).`), "bad");
      }
    }
    this.ui.render();
  }

  async sprint() {
    this.phase = "sprint";
    for (const p of this.players) {
      p.qActions = p.actions + (this.mk === "q1action" && this.q === 1 ? 1 : 0);
      p.left = p.qActions;
      p.shipped = false;
      p.freeClose = true; // v0.11: once per quarter, closing tickets costs no action
    }
    while (this.players.some((p) => p.left > 0)) {
      for (let i = 0; i < this.n; i++) {
        const p = this.players[(this.start + i) % this.n];
        if (p.left <= 0) continue;
        this.current = p;
        this.ui.render();
        if (p.isHuman) {
          let r;
          if (this.tut && this.ui.setTutStep) this.ui.setTutStep(this.tut.step());
          do r = await this.execute(p, await this.ui.humanTurn(p)); // "cancel" = back to choosing an action
          while (r === "cancel" || r === "free"); // a free action doesn't end the turn
          if (this.ui.clearUndo) this.ui.clearUndo(); // the real action is done: free actions are final now
          if (this.tut) { this.tut.advance(); if (this.ui.setTutStep) this.ui.setTutStep(null); }
        } else {
          if (this.tut) {
            await this.ui.aiDelay(p);
            await this.execute(p, this.tut.aiAction(this, p));
            const note = this.tut.takeNote();
            if (note) { this.ui.render(); await this.ui.chooseOption({ title: note.title, text: note.text, options: [{ label: T("Continue", "Weiter"), value: true }] }); }
          } else {
            await this.aiFree(p);
            await this.ui.aiDelay(p);
            await this.execute(p, this.aiChoose(p));
          }
        }
        p.left -= 1;
        this.ui.render();
      }
    }
    this.current = null;
  }

  // ---------------------------------------------------------------- legal options (shared by AI and UI)
  hireOptions(p) {
    return p.hand.filter((c) => this.hireCost(p, c) <= p.hand.length - 1);
  }
  shipCost(p, c, e) {
    let cost = c.ship;
    if (p.roleKey === "Standard Dev") cost -= 1;
    if (e.name === "Data Model Architect" && c.dm) cost = 0;
    if (e.name === "App Developer" && c.biconsArr.includes("📱")) cost -= 1;
    cost = Math.max(0, cost) + (this.evHits(p, "Feature Freeze") ? 1 : 0);
    if (this.hackathonFree(p)) cost = 0;
    return cost;
  }
  hackathonFree(p) { return !!(this.event && this.event.name === "Hackathon" && !p.hackUsed); }
  // Product Management: the card brings an icon that a market contract requires more often than the product provides it.
  roadmapHit(c) {
    const prod = this.product();
    return c.biconsArr.some((i) => Math.max(0, ...this.market.map((con) => con.sectorsArr.concat(con.techArr).filter((x) => x === i).length)) > (prod[i] || 0));
  }
  shipOptions(p, card = null) {
    const out = [];
    for (const c of card ? [card] : p.hand) {
      for (const e of this.ready(p, "Standard Dev")) {
        if (c.btype === "Feature" && !c.biconsArr.some((i) => this.shipSkills(p, e).includes(i))) continue;
        const cost = this.shipCost(p, c, e);
        if (p.hand.length - 1 < cost) continue;
        out.push({ type: "ship", card: c, emp: e, cost });
      }
    }
    return out;
  }
  payoutRate(con) {
    let r = con.payout + (this.q === 4 ? 1 : 0);
    if (this.event && this.event.name === "Funding Deadline" && con.sectorsArr.includes("📡")) r += 2;
    if (this.event && this.event.name === "Municipal Heat Planning" && con.sectorsArr.includes("♨")) r += 2;
    return r;
  }
  planSale(p, con, pref = "consult", sectorPD = false) {
    if (this.q < (con.availFrom || 0) && !this.has(p, "In-House Counsel")) return null;
    if (p.hand.length < this.tenderCost(p, con)) return null;
    const presales = this.ready(p).filter((e) => e.name === "Pre-Sales Demo Magician");
    const prod = this.product(presales.length > 0 || con.kw.includes("Pilot customer"), p);
    const req = con.techArr.concat(this.evHits(p, "New Regulation") ? ["📊"] : []);
    const reqC = countOf(req);
    const missing = [];
    for (const [icon, k] of Object.entries(reqC)) for (let i = 0; i < k - (prod[icon] || 0); i++) missing.push(icon);
    const missSect = [...new Set(con.sectorsArr)].filter((s) => !prod[s]);
    const avail = this.ready(p);
    const cap = new Map(), useCount = new Map(), used = [];
    for (const e of avail) {
      if (e.role === "Consultant") cap.set(e, e.isRole ? 2 : 1);
      else if (e.name === "Interface Specialist") cap.set(e, 2);
      else if (e.role === "Project Dev") cap.set(e, e.uses + (p.roleKey === "TPL" ? 1 : 0));
    }
    const tplFree = new Set(); // Technical Project Lead: each Project Dev covers 1 extra icon without an extra 🔧
    const mark = (e, uses = 0) => { if (!used.includes(e)) used.push(e); useCount.set(e, (useCount.get(e) || 0) + uses); };
    let tools = 0, tix = 0, presale = null, fieldBonus = 0, consulted = false, expert = null, sectCov = 0, leadTools = 0, changeMgr = false, sectTix = 0;
    if (sectorPD) {
      // Project Development role: each missing sector = 1 Project Dev use (not the Interface Specialist) + 2 🔧 + 1 🎫 (v0.12);
      // Testfall replacement card: 3 🔧, no 🎫 (role.sectorTools / role.sectorTix)
      if (p.roleKey !== "Project Dev" || !missSect.length) return null;
      for (const s of missSect) {
        const pd = avail.filter((e) => e.role === "Project Dev" && e.name !== "Interface Specialist" && (cap.get(e) || 0) > 0)
          .sort((a, b) => (a.name === "Script Wizard") - (b.name === "Script Wizard"))[0];
        if (!pd) return null;
        cap.set(pd, cap.get(pd) - 1);
        mark(pd, 1);
        tools += this.sectorTools(p)[0];
        sectTix += this.sectorTools(p)[1];
        if (pd.name === "Script Wizard") tix++;
        sectCov++;
      }
    } else if (missSect.length) {
      if (missSect.length > 1) return null;
      expert = avail.find((e) => e.name === "Industry Expert");
      if (expert) mark(expert, 0);
      else if (p.roleKey === "Sales" && !p.contracts.some((c) => !c.active)) presale = missSect[0];
      else return null;
    }
    if (presales.length && this.anyPending()) mark(presales[0], 1);
    const can = (e, icon) => {
      if ((cap.get(e) || 0) <= 0) return false;
      // v0.8: Consultants only cover tech icons BIS already has at least once (an extra copy).
      if (e.role === "Consultant") return icon !== "🔌" && (e.isRole || e.skills.includes(icon)) && (prod[icon] || 0) > 0;
      if (e.name === "Interface Specialist") return icon === "🔌";
      return e.isRole || e.skills.includes(icon);
    };
    missing.sort((a, b) => (a === "🔌" ? -1 : 0) - (b === "🔌" ? -1 : 0));
    for (const icon of missing) {
      const cons = avail.filter((e) => e.role === "Consultant" && can(e, icon));
      const devs = avail.filter((e) => e.role === "Project Dev" && can(e, icon))
        .sort((a, b) => (a.name === "Script Wizard") - (b.name === "Script Wizard"));
      let e = pref === "projdev" ? devs[0] || cons[0] : cons[0] || devs[0];
      if (!e) return null;
      if (e.role === "Consultant") {
        consulted = true;
        if (e.name === "Field Service Consultant" && icon === "📱") fieldBonus++;
        if (e.name === "Change Manager") changeMgr = true;
        if ((useCount.get(e) || 0) === 0) mark(e, 1); else mark(e, 0);
      } else if (p.roleKey === "TPL" && e.name !== "Interface Specialist" && (useCount.get(e) || 0) > 0 && !tplFree.has(e)) {
        tplFree.add(e);
        mark(e, 0);
      } else {
        tools++;
        if (e.name === "Script Wizard") tix++;
        if (e.name === "Tech Lead") leadTools++;
        const perUse = e.name === "Interface Specialist" ? 0 : 1;
        if (e.name === "Interface Specialist" && (useCount.get(e) || 0) === 0) mark(e, 1);
        else mark(e, perUse);
      }
      cap.set(e, cap.get(e) - 1);
    }
    if (con.kw.includes("Like the old system") && tools === 0) {
      const pd = avail.find((e) => e.role === "Project Dev" && (cap.get(e) || 0) > 0);
      if (!pd) return null;
      mark(pd, 1);
      tools++;
    }
    if (expert && (useCount.get(expert) || 0) === 0) useCount.set(expert, 1);
    return { con, used, useCount, tools, tix, presale, fieldBonus, consulted, pref, sectCov, leadTools, changeMgr, sectTix };
  }
  // 🔧 and 🎫 per sector the Project Development role covers: base game v0.12 2 + 1, Testfall replacement card 3 + 0
  sectorTools(p) { return p.role && p.role.sectorTools !== undefined ? [p.role.sectorTools, p.role.sectorTix] : [2, 1]; }
  saleOptions(p) {
    const out = [];
    for (const con of this.market) {
      const a = this.planSale(p, con, "consult");
      const b = this.planSale(p, con, "projdev");
      if (a) out.push({ type: "sell", con, plan: a });
      if (b && (!a || b.tools !== a.tools)) out.push({ type: "sell", con, plan: b });
      for (const pref of ["consult", "projdev"]) {
        const s = this.planSale(p, con, pref, true);
        if (s && !out.some((o) => o.con === con && o.plan.sectCov && o.plan.tools === s.tools)) out.push({ type: "sell", con, plan: s });
      }
    }
    return out;
  }
  closeAmount(p, e) { return (e.name === "2nd-Level Support" ? 2 : 1) + (p.roleKey === "Support" ? 1 : 0); }
  // Base-game variant "Insolvency": FIRM goes bankrupt at game end if everyone together has too many tickets.
  insolvencyLimit() { return { 2: 16, 3: 22, 4: 30, 5: 36 }[this.players.length]; }
  totalTickets() { return sum(this.players, (o) => o.tickets); }
  // AI: are we heading for bankruptcy? Most tickets arrive late (Q4 migration can only be paid with tickets), so project
  // the current total forward: open 🔧 migration (fully in Q4, about half before) plus ~1.5 tickets per remaining quarter.
  insolvencyDanger() {
    if (!this.opt.insolvency) return false;
    const mig = sum(this.players, (o) => this.migUnits(o));
    return this.totalTickets() + mig * (this.q === 4 ? 1 : 0.5) + 1.5 * (4 - this.q) >= this.insolvencyLimit() - 1;
  }
  // Only the Hotline Hero may close other players' tickets (the Support role closes only your own, like everyone else).
  canCloseOthers(p, e) { return e.name === "Hotline Hero"; }

  // ---------------------------------------------------------------- action execution
  async execute(p, a) {
    switch (a.type) {
      case "hire": return this.doHire(p, a.card);
      case "upgrade": return this.doUpgrade(p, a.old, a.card, !!a.free);
      case "ship": return this.doShip(p, a.card, a.emp, a.cost);
      case "sell": return this.doSell(p, a.con, a.plan);
      case "book": return this.doBook(p, a.emp);
      case "close": return this.doClose(p, a.emp, a.target || p, !!a.free);
      case "standardize": return this.doStandardize(p, a.emp, a.contract, a.owner);
      case "fix": return this.doFix(p, a.emp);
      case "tradefair": return this.doTradeFair(p, a.emp);
      case "confluence": return this.doConfluence(p, a.emp);
      case "qa": return this.doQA(p, a.emp, a.target);
      default:
        this.log(T(`${this.pname(p)} passes.`, `${this.pname(p)} passt.`), "dim");
    }
  }

  async doHire(p, c) {
    const why = T(`hiring ${c.name}`, `die Einstellung von ${c.nameDe}`);
    const chosen = await this.choosePayment(p, this.hireCost(p, c), c, why, true);
    if (chosen === null) return "cancel";
    const fresh = this.empFromCard(c);
    const staff = p.team.filter((e) => !e.isRole).concat([fresh]);
    let fire = null;
    if (staff.length > 5) { // choose before anything changes, so the human can still cancel the hire
      const ai = staff.slice().sort((x, y) => this.roleNeed(p, x.role) - this.roleNeed(p, y.role))[0];
      fire = await this.chooseEmployee(p, staff, T("Team is full", "Team ist voll"), T("You may have at most 5 employees. Choose one to let go.", "Du darfst höchstens 5 Mitarbeiter haben. Wähle einen, der gehen muss."), ai, true);
      if (fire === null) return "cancel";
    }
    p.hand.splice(p.hand.indexOf(c), 1);
    const info = `<span class="dim">[${RL(c.role)}${c.skills ? ", " + c.skills : ""}]</span>`;
    this.log(T(`${this.pname(p)} <b>hires</b> ${c.name} ${info}.`, `${this.pname(p)} <b>stellt</b> ${c.nameDe} <b>ein</b> ${info}.`));
    this.commitPayment(p, chosen, why);
    p.team.push(fresh);
    if (fire) {
      p.team = p.team.filter((e) => e !== fire);
      this.discardPile.push(fire.card);
      this.log(T(`${this.pname(p)} lets ${fire.label} go (team full).`, `${this.pname(p)} entlässt ${fire.label} (Team voll).`), "dim");
    }
  }

  async doUpgrade(p, old, c, free = false) {
    const why = T(`upgrading ${old.label} to ${c.name}`, `die Beförderung von ${old.label} zu ${c.nameDe}`);
    const chosen = await this.choosePayment(p, this.upgradeCost(p, old, c), c, why, true);
    if (chosen === null) return "cancel";
    if (free) { // Training: can be taken back until the turn's real action is done
      const snap = { hand: p.hand.slice(), team: p.team.slice(), dl: this.discardPile.length, s: p.stars, ro: p.roleOnce };
      this.undoable(p, () => { p.hand = snap.hand; p.team = snap.team; this.discardPile.length = snap.dl; p.stars = snap.s; p.roleOnce = snap.ro; });
      p.roleOnce = false;
    }
    p.hand.splice(p.hand.indexOf(c), 1);
    const info = `<span class="dim">[${RL(c.role)}${c.skills ? ", " + c.skills : ""}]</span>`;
    const fr = free ? T(" (free, Training)", " (frei, Training)") : "";
    this.log(T(`${this.pname(p)} <b>upgrades</b> ${old.label} → ${c.name} ${info}${fr}.`, `${this.pname(p)} <b>befördert</b> ${old.label} → ${c.nameDe} ${info}${fr}.`));
    this.commitPayment(p, chosen, why);
    const fresh = this.empFromCard(c);
    fresh.exhausted = old.exhausted;  // takes over the old desk: an exhausted employee stays exhausted
    p.team[p.team.indexOf(old)] = fresh;
    this.discardPile.push(old.card);
    if (this.trainingStar(p, old)) {
      p.stars += 1;
      this.log(T(`${this.pname(p)}: Training — junior promoted, +1★.`, `${this.pname(p)}: Training — Junior befördert, +1★.`), "good");
    }
    if (free) return "free";
  }

  async doShip(p, c, e, cost) {
    const why = T(`shipping ${c.bname}`, `die Entwicklung von ${c.bnameDe}`);
    const chosen = await this.choosePayment(p, cost, c, why, true);
    if (chosen === null) return "cancel";
    const roadmap = p.roleKey === "ProdMgmt" && this.roadmapHit(c);
    const draw = this.shipDraw(c, e);
    const hack = this.hackathonFree(p);
    if (hack) p.hackUsed = true;
    p.hand.splice(p.hand.indexOf(c), 1);
    const what = `${N(c, "bname")} ${c.bicons}${c.dm ? " 🧬" : ""} ★${c.stars}`;
    this.log(T(`${this.pname(p)} <b>ships</b> ${what} with ${e.label} → pending.`, `${this.pname(p)} <b>entwickelt</b> ${what} mit ${e.label} → ausstehend.`));
    this.exhaust(p, e);
    this.commitPayment(p, chosen, why);
    p.repo.push({ card: c, pending: true, facedown: false, order: null, dup: false, shipIdx: ++this.shipSeq });
    p.shipped = true;
    p.shipCount += 1;
    if (hack) this.log(T("Hackathon: shipped for free.", "Hackathon: kostenlos entwickelt."), "dim");
    if (draw) this.give(p, 1, e.label);
    if (e.name === "Software Architect" && c.dm) p.archSafe = true; // no 🎫 for migration scripts at its release
    if (roadmap) {
      p.stars += 1;
      this.log(T(`${this.pname(p)}: Product Management — roadmap delivered, +1★.`, `${this.pname(p)}: Produktmanagement — Roadmap erfüllt, +1★.`), "good");
    }
    if (p.roleKey === "Standard Dev" && p.shipCount % 2 === 0) {
      p.stars += 1;
      this.log(T(`${this.pname(p)}: Standard Development role — 2nd ship, +1★.`, `${this.pname(p)}: Rolle Standardentwicklung — 2. Entwicklung, +1★.`), "good");
    }
  }

  async doSell(p, con, plan) {
    const tenderWhy = T("the public tender", "die Ausschreibung");
    const tender = this.tenderCost(p, con) ? await this.choosePayment(p, this.n, null, tenderWhy, true) : [];
    if (tender === null) return "cancel";
    this.market.splice(this.market.indexOf(con), 1);
    const active = plan.presale === null;
    const c = { c: con, tools: plan.tools, active, missing: plan.presale, consulted: plan.consulted, q: this.q };
    p.contracts.push(c);
    const kind = !active ? T("presale (sideways)", "Presale (quer)") : plan.tools ? T("custom deal", "Customizing-Deal") : T("license deal", "Lizenzdeal");
    const users = plan.used.map((e) => e.label).join(", ") || T("product only", "nur Produkt");
    this.log(T(`${this.pname(p)} <b>sells</b> ${con.name} (★${con.stars}) as <b>${kind}</b> — ${users}.`, `${this.pname(p)} <b>verkauft</b> ${con.nameDe} (★${con.stars}) als <b>${kind}</b> — ${users}.`), "sale");
    for (const [e, n] of plan.useCount) if (n > 0) this.exhaust(p, e, n);
    this.commitPayment(p, tender, tenderWhy);
    if (plan.sectCov) this.log(T(`Project Development role: Project Devs cover ${plan.sectCov} missing ${plan.sectCov === 1 ? "sector" : "sectors"} (${this.sectorTools(p)[0] * plan.sectCov} 🔧).`, `Rolle Projektentwicklung: Projektentwickler decken ${plan.sectCov} fehlende ${plan.sectCov === 1 ? "Sparte" : "Sparten"} ab (${this.sectorTools(p)[0] * plan.sectCov} 🔧).`));
    if (c.tools) this.log(T(`Places ${c.tools} 🔧 on ${con.name}.`, `Legt ${c.tools} 🔧 auf ${con.nameDe}.`), "dim");
    if (active) this.give(p, con.fee + c.tools * this.payoutRate(con), T("license fee + project payout", "Lizenzgebühr + Projekterlös"));
    if (plan.fieldBonus) this.give(p, plan.fieldBonus, NM("Field Service Consultant"));
    if (con.kw.includes("Can't you just quickly")) {
      c.tools += 1;
      this.log(T(`“Can't you just quickly…?” — +1 🔧 without payout.`, `„Kann man nicht mal eben…?“ — +1 🔧 ohne Erlös.`), "bad");
    }
    this.takeTickets(p, plan.tix, NM("Script Wizard"));
    this.takeTickets(p, plan.sectTix || 0, T("Project Development role (sector covered)", "Rolle Projektentwicklung (Sparte überbrückt)"));
    if (this.q === 4 && plan.tools) this.takeTickets(p, plan.tools, T("Q4 go-live on Dec 23", "Q4-Go-live am 23.12."));
    for (const e of this.ready(p, "Sales")) {
      const [k, st] = this.salesBonus(p, e, con);
      if (!k && !st) continue;
      this.exhaust(p, e);
      this.give(p, k, e.isRole ? T("Sales role card", "Rollenkarte Vertrieb") : e.label);
      if (st) { p.stars += st; this.log(`${e.label}: +${st}★.`, "good"); }
    }
    if (plan.leadTools) this.give(p, plan.leadTools, NM("Tech Lead"));
    if (plan.changeMgr) await this.changeManager(p);
    if (this.evHits(p, "Update During the Customer Demo") && !this.firstSaleDone) this.takeTickets(p, 1, N(this.event));
    this.firstSaleDone = true;
  }

  // Change Manager (Testfall): after a sale she worked on, remove 1 🔧 from one of your contracts
  async changeManager(p) {
    const own = p.contracts.filter((c) => c.tools);
    if (!own.length) return;
    const ai = own.find((c) => c.c.kw.includes("National")) || own[0];
    const pick = p.isHuman && own.length > 1
      ? await this.ui.chooseOption({ title: NM("Change Manager"), text: T("Remove 1 🔧 from which of your contracts?", "Von welchem deiner Verträge entfernst du 1 🔧?"), options: own.map((c) => ({ label: `${N(c.c)} ${"🔧".repeat(c.tools)}`, value: c })) })
      : ai;
    pick.tools -= 1;
    this.log(T(`${NM("Change Manager")}: −1 🔧 on ${pick.c.name}.`, `${NM("Change Manager")}: −1 🔧 auf ${pick.c.nameDe}.`), "good");
  }

  async doBook(p, emp) {
    if (emp) this.exhaust(p, emp);
    this.log(T(`${this.pname(p)} <b>books hours</b>${emp ? ` (billable: ${emp.label})` : ""}.`, `${this.pname(p)} <b>bucht Stunden</b>${emp ? ` (abrechenbar: ${emp.label})` : ""}.`));
    const [extra, webinar] = this.bookExtra(emp);
    this.give(p, (emp ? (this.mk === "billable3" ? 3 : 2) : 1) + extra, T("booked hours", "gebuchte Stunden"));
    if (webinar) for (const o of this.others(p)) this.give(o, 1, emp.label);
  }
  // E-Learning Author (Testfall): [Free] exhaust, draw 1 card. Draws a card, so it can't be taken back.
  freeDrawOptions(p) { return this.ready(p).filter((e) => e.name === "E-Learning Author"); }
  useFreeDraw(p, e) {
    this.exhaust(p, e);
    this.give(p, 1, e.label);
    if (p.isHuman && this.ui.clearUndo) this.ui.clearUndo();
  }

  async doClose(p, e, target, free = false) {
    const n = Math.min(target.tickets, this.closeAmount(p, e));
    if (free) {
      const snap = { t: target.tickets, s: p.stars, u: e.uses, x: e.exhausted, c: p.closed || 0 };
      this.undoable(p, () => { target.tickets = snap.t; p.stars = snap.s; e.uses = snap.u; e.exhausted = snap.x; p.closed = snap.c; p.freeClose = true; });
      p.freeClose = false;
    }
    this.exhaust(p, e);
    target.tickets -= n;
    p.closed = (p.closed || 0) + n; // Hotfix objective "Firefighting" (tally sheet)
    this.log(T(`${this.pname(p)} <b>closes</b> ${n} 🎫${target !== p ? ` of ${this.pname(target)}` : ""} with ${e.label}${free ? " (free, once per quarter)" : ""}.`, `${this.pname(p)} <b>schließt</b> ${n} 🎫${target !== p ? ` von ${this.pname(target)}` : ""} mit ${e.label}${free ? " (frei, 1× pro Quartal)" : ""}.`), "good");
    if (p.roleKey === "Support" && n) { p.stars += n; this.log(T(`Support role: +${n}★.`, `Rolle Support: +${n}★.`), "good"); }
    if (e.name === "Hotline Hero" && target !== p && n) { p.stars += 1; this.log(`${e.label}: +1★.`, "good"); }
    if (e.name === "Test Automation Engineer" && n && p.shipped) { p.stars += 1; this.log(`${e.label}: +1★.`, "good"); }
    if (free) return "free";
  }

  async doStandardize(p, e, contract, owner) {
    const why = T("standardizing", "das Standardisieren");
    const chosen = await this.choosePayment(p, 1, null, why, true);
    if (chosen === null) return "cancel";
    this.exhaust(p, e);
    this.commitPayment(p, chosen, why);
    contract.tools -= 1;
    p.stars += 1;
    this.log(T(`${this.pname(p)} <b>standardizes</b> 1 🔧 on ${owner === p ? "" : owner.name + "'s "}${contract.c.name}: +1★.`, `${this.pname(p)} <b>standardisiert</b> 1 🔧 auf ${contract.c.nameDe}${owner === p ? "" : " (" + owner.name + ")"}: +1★.`), "good");
  }

  async doFix(p, e) {
    for (const o of this.players) for (const r of o.repo) if (r.facedown) {
      r.facedown = false;
      this.exhaust(p, e);
      p.stars += 1;
      this.log(T(`${this.pname(p)} <b>fixes the coordinate system</b> on ${r.card.bname}: +1★.`, `${this.pname(p)} <b>repariert das Koordinatensystem</b> von ${r.card.bnameDe}: +1★.`), "good");
      return;
    }
  }

  async doTradeFair(p, e) {
    this.exhaust(p, e);
    const top = [];
    for (let i = 0; i < 3 && this.cdeck.length; i++) top.push(this.cdeck.pop());
    let best = top.reduce((a, b) => (b.stars > a.stars ? b : a));
    if (p.isHuman) best = await this.ui.chooseOption({ title: T("Trade fair", "Messe"), text: T("Choose one customer to add to the market.", "Wähle einen Kunden, der in den Markt kommt."), options: top.map((c) => ({ label: `${ART(c)}<b>${N(c)}</b> ${c.sectors} + ${c.tech} ★${c.stars}`, value: c })) });
    top.splice(top.indexOf(best), 1);
    this.cdeck = top.concat(this.cdeck);
    best.appeared = this.q;
    best.availFrom = this.q + (best.kw.includes("Committee") ? 1 : 0);
    this.market.push(best);
    this.log(T(`${this.pname(p)} meets ${best.name} at the trade fair.`, `${this.pname(p)} trifft ${best.nameDe} auf der Messe.`));
  }

  async doConfluence(p, e) {
    this.exhaust(p, e);
    const top = this.draw(3);
    if (!top.length) return;
    let best = top.reduce((a, b) => (this.keepValue(p, b) > this.keepValue(p, a) ? b : a));
    if (p.isHuman) best = await this.ui.chooseOption({ title: T("Search the wiki", "Wiki durchsuchen"), text: T("Take one card; the others go back under the deck.", "Nimm eine Karte; die anderen kommen unter den Stapel."), options: top.map((c) => ({ label: `${ART(c)}<b>${N(c)}</b> (${RL(c.role)}) / <b>${N(c, "bname")}</b> ${c.bicons} ★${c.stars}`, value: c })) });
    top.splice(top.indexOf(best), 1);
    p.hand.push(best);
    this.deck = top.concat(this.deck);
    this.log(T(`${this.pname(p)} searches the wiki and finds something useful.`, `${this.pname(p)} durchsucht das Wiki und findet etwas Brauchbares.`));
  }

  // expansion role QA / Testing: [Action] exhaust the role card, test another player's pending card
  // or (E0.2) one of their contracts with 🔧
  qaTargets(p) {
    if (p.roleKey !== "QA") return [];
    return this.others(p).filter((o) => o.repo.some((r) => r.pending) || o.contracts.some((c) => c.tools > 0));
  }
  qaCard(p) { return p.roleKey === "QA" ? this.ready(p).find((e) => e.isRole) || null : null; }
  async doQA(p, e, target) {
    this.exhaust(p, e);
    const what = target.repo.some((r) => r.pending) ? T("a pending card", "eine ausstehende Karte") : T("a customized contract", "einen customizten Vertrag");
    this.log(T(`${this.pname(p)} <b>tests</b> ${what} of ${this.pname(target)}: bug found!`, `${this.pname(p)} <b>testet</b> ${what} von ${this.pname(target)}: Bug gefunden!`));
    this.takeTickets(target, 1, T(`bug found by ${p.name}`, `Bug gefunden von ${p.name}`));
    p.stars += 1;
    this.log(T(`${this.pname(p)}: +1★ (QA).`, `${this.pname(p)}: +1★ (QS).`), "good");
  }

  // free abilities (no action)
  freeReadyOptions(p) {
    const tired = p.team.filter((e) => e.exhausted);
    if (!tired.length) return [];
    const out = [];
    for (const e of this.ready(p, "Project Manager")) {
      if (e.name === "Gantt Artist") continue;
      const targets = tired.filter((t) => t !== e && !(e.name === "Scrum Master" && t.role === "Project Manager"));
      if (targets.length) out.push({ source: e, targets });
    }
    if (p.roleKey === "Project Manager" && p.roleOnce) out.push({ source: "role", targets: tired });
    return out;
  }
  useFreeReady(p, source, target) {
    const snap = { ro: p.roleOnce, su: source.uses, sx: source.exhausted, tu: target.uses, tx: target.exhausted };
    this.undoable(p, () => {
      if (source === "role") p.roleOnce = snap.ro; else { source.uses = snap.su; source.exhausted = snap.sx; }
      target.uses = snap.tu; target.exhausted = snap.tx;
    });
    if (source === "role") p.roleOnce = false; else this.exhaust(p, source);
    target.exhausted = false;
    this.refreshUses(target);
    const who = source === "role" ? T("Project Management role", "Rolle Projektleitung") : source.label;
    this.log(T(`${this.pname(p)}: ${who} readies ${target.label} (free).`, `${this.pname(p)}: ${who} macht ${target.label} bereit (frei).`), "dim");
  }

  // ---------------------------------------------------------------- review
  async review() {
    this.phase = "review";
    this.log(`<b>Review</b>`, "q");
    this.ui.render();
    await this.tutInfo("review" + this.q);
    const pending = [];
    for (const p of this.players) for (const r of p.repo) if (r.pending) pending.push([p, r]);
    pending.sort((a, b) => a[1].shipIdx - b[1].shipIdx);
    if (pending.length && this.event.name === "Release Postponed") {
      this.log(T("Release postponed: pending cards stay pending, no migration.", "Release verschoben: Ausstehende Karten bleiben quer, keine Migration."), "event");
      pending.length = 0;
    } else if (pending.length) {
      const dm = pending.some(([, r]) => r.card.dm);
      for (const [, r] of pending) {
        const before = this.product();
        r.dup = (r.card.btype === "Module" && (before[r.card.biconsArr[0]] || 0) > 0) || this.featureRedundant(r.card, before);
        r.pending = false;
        r.order = ++this.releaseCounter;
      }
      this.log(`Service Release: ${pending.map(([, r]) => N(r.card, "bname") + (r.dup ? T(" (duplicate, 1★)", " (doppelt, 1★)") : "")).join(", ")}${dm ? T(" — <b>data-model upgrade!</b>", " — <b>Datenmodell-Upgrade!</b>") : ""}`, "event");
      for (const p of this.players) {
        const dmMult = dm && p.roleKey !== "Project Dev" ? 2 : 1;
        let units = this.migUnits(p) * dmMult;
        let ignore = 0;
        if (p.team.some((e) => e.name === "Gantt Artist")) ignore += 2;
        if (p.roleKey === "Project Manager") ignore += 2;
        units = Math.max(0, units - ignore * dmMult);
        if (p.roleKey === "TPL") units = Math.min(units, this.n === 2 ? 6 : 4); // E0.2: was 3; E0.6: 6 with 2 players
        if (units) {
          let payN;
          const q4Tix = this.q === 4 && !this.has(p, "Head of Finance"); // Head of Finance (Testfall): cards allowed in Q4
          if (q4Tix) payN = 0;
          else if (p.isHuman) {
            const max = Math.min(units, p.hand.length);
            payN = max === 0 ? 0 : await this.ui.chooseOption({ title: "Migration", text: T(`Your customizations need <b>${units}</b> migration unit${units > 1 ? "s" : ""}. Each unit costs 1 card or 1 🎫.`, `Deine Customizings brauchen <b>${units}</b> Migrationseinheit${units > 1 ? "en" : ""}. Jede Einheit kostet 1 Karte oder 1 🎫.`), options: Array.from({ length: max + 1 }, (_, k) => ({ label: T(`Pay ${k} ${cardsW(k)}, take ${units - k} 🎫`, `${k} ${cardsW(k)} zahlen, ${units - k} 🎫 nehmen`), value: k })) });
          } else payN = this.q === 4 ? Math.min(units, p.hand.length) : Math.max(0, Math.min(units, p.hand.length - 3));
          this.log(T(`${this.pname(p)} migration: ${units} unit${units > 1 ? "s" : ""}${q4Tix ? " (Q4: tickets only)" : ""}.`, `${this.pname(p)} Migration: ${units} Einheit${units > 1 ? "en" : ""}${q4Tix ? " (Q4: nur Tickets)" : ""}.`));
          await this.pay(p, payN, null, T("migration", "die Migration"));
          this.takeTickets(p, units - payN, T("migration", "Migration"));
        }
        if (dm && p.contracts.length && !this.hasOldColleague(p) && !this.has(p, "Test Manager") && !p.archSafe) this.takeTickets(p, 1, T("data-model migration scripts", "Migrationsskripte"));
        p.archSafe = false;
        if (!this.has(p, "In-House Counsel")) this.takeTickets(p, p.contracts.filter((c) => c.active && c.c.kw.includes("Partner")).length, T("partner's customers call anyway", "die Kunden des Partners rufen trotzdem an"));
      }
      if (this.event.name === "Merge Conflict") {
        const shippers = this.players.filter((p) => p.shipped);
        if (shippers.length >= 2) for (const p of shippers) if (this.evHits(p, "Merge Conflict")) this.takeTickets(p, 1, N(this.event));
      }
      // Release Manager (Testfall): one of your cards is in the release → remove 1 🎫
      for (const p of new Set(pending.map(([o]) => o))) {
        if (!this.has(p, "Release Manager") || !p.tickets) continue;
        p.tickets -= 1;
        this.log(T(`${this.pname(p)}: ${NM("Release Manager")} — clean release, −1 🎫 → ${p.tickets}.`, `${this.pname(p)}: ${NM("Release Manager")} — Release sauber abgenommen, −1 🎫 → ${p.tickets}.`), "good");
      }
    } else this.log(T("No release this quarter.", "Kein Release in diesem Quartal."), "dim");

    const prod = this.product();
    for (const p of this.players) for (const c of p.contracts) {
      if (!c.active && (prod[c.missing] || 0) > 0) {
        c.active = true;
        this.log(T(`${this.pname(p)}'s presold ${c.c.name} goes live.`, `Presale von ${this.pname(p)} geht live: ${c.c.nameDe}.`), "good");
        this.give(p, c.c.fee + c.tools * c.c.payout, T("presale activated", "Presale aktiviert"));
      }
    }
    for (const p of this.players) {
      const inc = sum(p.contracts.filter((c) => c.active), (c) => c.c.maint + (p.roleKey === "Support" ? 1 : 0) + (c.c.kw.includes("Partner") && this.has(p, "Partner Manager") ? 1 : 0));
      if (inc) this.give(p, inc, T("maintenance", "Wartung"));
    }
    for (const p of this.players) {
      p.actions = this.actionsBase - (p.tickets >= 4 ? 1 : 0);
      if (p.tickets >= 4 && this.q < 4) this.log(T(`<b>Escalation:</b> ${this.pname(p)} has ${p.tickets} 🎫 → ${p.actions} actions next quarter.`, `<b>Eskalation:</b> ${this.pname(p)} hat ${p.tickets} 🎫 → ${p.actions} Aktionen im nächsten Quartal.`), "bad");
      for (const e of p.team) { e.exhausted = false; this.refreshUses(e); }
      p.roleOnce = true;
      const lim = this.handLimit(p);
      if (p.hand.length > lim) {
        const k = p.hand.length - lim;
        // After Q4 the game is over and which cards go no longer matters: discard automatically, no dialog.
        const chosen = p.isHuman && this.q < 4
          ? await this.ui.pickCards({ title: T("Hand limit", "Handlimit"), text: T(`Discard ${k} ${cardsW(k)} (hand limit ${lim}).`, `Wirf ${k} ${cardsW(k)} ab (Handlimit ${lim}).`), cards: p.hand, count: k, suggested: this.aiPick(p, p.hand, k) })
          : this.aiPick(p, p.hand, k);
        for (const c of chosen) { p.hand.splice(p.hand.indexOf(c), 1); this.discardPile.push(c); }
        this.log(T(`${this.pname(p)} discards ${k} (hand limit ${lim}${this.q === 4 ? ", automatically after Q4" : ""}).`, `${this.pname(p)} wirft ${k} ab (Handlimit ${lim}${this.q === 4 ? ", nach Q4 automatisch" : ""}).`), "dim");
      }
    }
    for (const c of this.market.slice()) {
      if (c.kw.includes("Funding deadline") && c.appeared === this.q) {
        this.market.splice(this.market.indexOf(c), 1);
        this.log(T(`${c.name} misses its funding deadline and leaves the market.`, `${c.nameDe} verpasst die Förderfrist und verlässt den Markt.`), "dim");
      }
    }
    if (this.q === 2) for (const p of this.players) p.activeQ2 = p.contracts.filter((c) => c.active).length; // Hotfix "Early Bird"
    if (this.q < 4) {
      this.refill(this.q + 1);
      const min = Math.min(...this.players.map((p) => this.tableStars(p)));
      const tied = this.players.filter((p) => this.tableStars(p) === min);
      const cur = this.start;
      const next = tied.reduce((a, b) => (((b.idx - cur + this.n) % this.n) > ((a.idx - cur + this.n) % this.n) ? b : a));
      this.start = next.idx;
      this.log(T(`${this.pname(next)} has the fewest ★ on the table and starts next quarter.`, `${this.pname(next)} hat die wenigsten ★ auf dem Tisch und beginnt das nächste Quartal.`), "dim");
    }
    this.event = null;
    this.ui.render();
    await this.ui.pause(T(`End of ${this.quarter.name.split(" — ")[0]}`, `Ende von ${this.quarter.name.split(" — ")[0]}`), this.q < 4 ? T("Continue to the next quarter", "Weiter zum nächsten Quartal") : T("Year-end close", "Jahresabschluss"));
  }

  // ---------------------------------------------------------------- scoring
  awardMetric(name, p) {
    const cs = p.contracts;
    switch (name) {
      case "Feature King": return p.repo.length;
      case "Ticket Hero": return -p.tickets;
      case "Customer Darling": return cs.length;
      case "Municipal Whisperer": return cs.filter((c) => c.c.type === "Small municipal utility").length;
      case "Interface Pope": return sum(cs, (c) => c.c.techArr.filter((i) => i === "🔌").length);
      case "Customizing Artist": return this.tools(p);
      case "Pure Standard": return cs.filter((c) => c.tools === 0).length;
      case "Full Coverage": return new Set(cs.flatMap((c) => c.c.sectorsArr)).size;
      case "Team Player": return p.team.length - 1;
      case "Release Hero": return p.repo.filter((r) => r.card.ship >= 2).length;
      case "Field Service Pro": return sum(cs, (c) => c.c.techArr.filter((i) => i === "📱").length);
      case "Key Account Hero": return cs.filter((c) => c.c.stars >= 6).length;
      case "License Champion": return sum(cs, (c) => c.c.fee);
      case "Customer Variety": return new Set(cs.map((c) => c.c.type)).size;
      case "Maintenance Champion": return sum(cs.filter((c) => c.active), (c) => c.c.maint);
      case "Lean Organisation": return cs.length ? -(p.team.length - 1) : -99;
      case "Most Valuable Team": return this.teamValue(p);
      case "Fibre Pioneer": return cs.filter((c) => c.active && c.c.sectorsArr.includes("📡")).length;
      case "Year-End Closer": return sum(cs.filter((c) => c.active && c.q === 4), (c) => c.c.stars); // Testfall
      default: return 0;
    }
  }
  // v0.9 "duplicate features": at release, a feature whose tech icons BIS already has at least twice each scores 1★
  // (like duplicate modules). Features with 0–1★ are not affected.
  featureRedundant(c, prod) {
    if (c.btype !== "Feature" || c.stars <= 1) return false;
    const tech = c.biconsArr.filter((i) => TECH.includes(i));
    return tech.length > 0 && tech.every((i) => (prod[i] || 0) >= 2);
  }
  repoStars(p, r) {
    return r.dup ? 1 : r.card.stars;
  }
  expectedStars(p, c) {
    return this.featureRedundant(c, this.product(true)) ? 1 : c.stars;
  }
  score() {
    const res = this.players.map((p) => {
      const active = p.contracts.filter((c) => c.active);
      return {
        p, contracts: sum(active, (c) => c.c.stars + (this.mk === "heat" && c.c.sectorsArr.includes("♨") ? 1 : 0) + (this.mk === "iface" && c.c.techArr.includes("🔌") ? 1 : 0)), presale: -3 * p.contracts.filter((c) => !c.active).length,
        repo: sum(p.repo, (r) => this.repoStars(p, r)), tokens: p.stars, awards: 0,
        hand: Math.floor(p.hand.length / (p.roleKey === "Admin" || this.has(p, "Controller") ? 2 : 3)),
        role: p.roleKey === "Consultant" ? Math.floor(active.filter((c) => c.tools === 0).length / 3) : 0,
        objective: p.objective && this.objectiveMet(p, p.objective.key) ? p.objective.stars : 0,
        tickets: -p.tickets * (this.mk === "tix2" ? 2 : 1), awardWins: [],
      };
    });
    const awardRows = this.awards.map((a) => {
      const vals = this.players.map((p) => this.awardMetric(a.name, p));
      const best = Math.max(...vals);
      const winners = best > 0 || a.name === "Ticket Hero" || (a.name === "Lean Organisation" && best > -99) ? this.players.filter((p, i) => vals[i] === best) : [];
      for (const w of winners) {
        res[w.idx].awards += (winners.length === 1 ? 3 : 1) + (w.roleKey === "CEO" ? 1 : 0); // Management: +1★ per award won
        res[w.idx].awardWins.push(a.name);
      }
      return { award: a, vals, winners };
    });
    for (const r of res) if (r.awards > 0 && this.has(r.p, "Authorized Signatory")) { // Testfall: +2★ with at least 1 award
      r.awards += 2;
      this.log(T(`${this.pname(r.p)}: ${NM("Authorized Signatory")} — award won, +2★.`, `${this.pname(r.p)}: ${NM("Authorized Signatory")} — Auszeichnung gewonnen, +2★.`), "good");
    }
    for (const r of res) r.total = r.contracts + r.presale + r.repo + r.tokens + r.awards + r.hand + r.role + r.objective + r.tickets;
    if (this.opt.objectives) for (const r of res) {
      const o = r.p.objective;
      this.log(T(`${this.pname(r.p)} reveals target agreement <b>${o.name}</b>: ${r.objective ? `met, +${o.stars}★` : "missed"}.`, `${this.pname(r.p)} deckt die Zielvereinbarung <b>${o.nameDe}</b> auf: ${r.objective ? `erfüllt, +${o.stars}★` : "verfehlt"}.`), r.objective ? "good" : "dim");
    }
    const totalTix = this.totalTickets(), limit = this.opt.insolvency ? this.insolvencyLimit() : null;
    const bankrupt = limit !== null && totalTix >= limit;
    // bankrupt: only the fewest tickets count ("I always said so"); ties as usual by ★, then hand cards
    const ranked = res.slice().sort((a, b) => (bankrupt ? a.p.tickets - b.p.tickets : 0) || b.total - a.total || b.tickets - a.tickets || b.p.hand.length - a.p.hand.length);
    if (limit !== null) this.log(bankrupt
      ? T(`<b>FIRM is bankrupt:</b> ${totalTix} 🎫 combined (limit ${limit}). Only the fewest tickets count.`, `<b>FIRMA ist pleite:</b> zusammen ${totalTix} 🎫 (Grenze ${limit}). Es zählen nur die wenigsten Tickets.`)
      : T(`FIRM survives: ${totalTix} 🎫 combined (limit ${limit}).`, `FIRMA überlebt: zusammen ${totalTix} 🎫 (Grenze ${limit}).`), bankrupt ? "bad" : "good");
    this.log(T(`<b>Employee of the Year: ${ranked[0].p.name}</b> with ${ranked[0].total}★.`, `<b>Mitarbeiter des Jahres: ${ranked[0].p.name}</b> mit ${ranked[0].total}★.`), "q");
    const tiebreak = this.tiebreak(ranked, bankrupt);
    if (tiebreak) this.log(this.tiebreakText(tiebreak), "q");
    return { res, ranked, awardRows, bankrupt, totalTix, limit, tiebreak };
  }
  // Which tie-breaker decided the winner? null without a tie at the top. by: "tickets" | "hand" | "none" (still tied after both).
  tiebreak(ranked, bankrupt) {
    const w = ranked[0];
    const tied = ranked.filter((r) => r.total === w.total && (!bankrupt || r.p.tickets === w.p.tickets));
    if (tied.length < 2) return null;
    const others = tied.slice(1);
    let by = "none";
    if (!bankrupt && others.every((r) => r.p.tickets > w.p.tickets)) by = "tickets";
    else if (others.filter((r) => r.p.tickets === w.p.tickets).every((r) => r.p.hand.length < w.p.hand.length)) by = "hand";
    return { by, stars: w.total, bankrupt, tied: tied.map((r) => ({ p: r.p, tickets: r.p.tickets, hand: r.p.hand.length })) };
  }
  tiebreakText(tb) {
    const nm = (p) => String(p.name).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
    const list = (f) => tb.tied.map((t) => `${nm(t.p)} ${f(t)}`).join(", ");
    const head = tb.bankrupt ? T(`Tie on 🎫 and ${tb.stars}★`, `Gleichstand bei 🎫 und ${tb.stars}★`) : T(`Tie on ${tb.stars}★`, `Gleichstand bei ${tb.stars}★`);
    if (tb.by === "tickets") return `${head} — ${T("decided by fewest 🎫", "entschieden durch die wenigsten 🎫")}: ${list((t) => t.tickets)}.`;
    if (tb.by === "hand") return `${head}${tb.bankrupt ? "" : T(" and 🎫", " und 🎫")} — ${T("decided by most cards in hand", "entschieden durch die meisten Handkarten")}: ${list((t) => t.hand)}.`;
    return `${head}, ${T("same number of 🎫 and cards in hand — a shared win", "gleich viele 🎫 und Handkarten — geteilter Sieg")}: ${tb.tied.map((t) => nm(t.p)).join(", ")}.`;
  }

  // ---------------------------------------------------------------- AI
  roleNeed(p, role) {
    const cnt = countOf(p.team.map((e) => e.role));
    const k = cnt[role] || 0;
    if (role === "Standard Dev") return k === 0 ? 1.0 : k === 1 ? 0.6 : 0.2;
    if (role === "Project Dev" || role === "Consultant") {
      const m = (cnt["Project Dev"] || 0) + (cnt["Consultant"] || 0);
      return [0.9, 0.6, 0.35][m] ?? 0.1;
    }
    if (role === "Sales") return k === 0 ? 0.5 : 0.15;
    if (role === "Support") return (p.tickets >= 1 || this.q <= 2) && k === 0 ? 0.6 : 0.2; // v0.11: free closes make Support worth hiring early
    return p.team.length >= 3 ? 0.3 : 0.1;
  }
  saleValue(p, a) {
    const { con, plan } = a;
    const reviewsLeft = 5 - this.q;
    const tender = this.tenderCost(p, con);
    let cards = con.fee + plan.tools * this.payoutRate(con) + (con.maint + (p.roleKey === "Support" ? 1 : 0)) * reviewsLeft;
    const salesBonus = sum(this.ready(p, "Sales"), (e) => this.salesBonus(p, e, con)[0] + 2 * this.salesBonus(p, e, con)[1]) + (plan.leadTools || 0);
    const mig = plan.tools * (con.kw.includes("National") ? 2 : 1) * Math.max(0, 4 - this.q) * 0.6;
    const q4tix = this.q === 4 ? plan.tools : 0;
    const extra = con.kw.includes("Can't you just quickly") ? 1 : 0;
    let v = con.stars + 0.45 * (cards + salesBonus) - 0.6 * mig - 0.35 * plan.used.length - plan.tix - (plan.sectTix || 0) - q4tix
      - 0.45 * tender - 0.6 * extra * Math.max(0, 4 - this.q);
    if (p.roleKey === "Consultant" && plan.tools === 0 && !plan.presale) v += 0.5;
    if (con.kw.includes("Partner") && !this.has(p, "In-House Counsel")) v -= 0.8 * (reviewsLeft - 1);
    if (con.kw.includes("Partner") && this.has(p, "Partner Manager")) v += 0.45 * reviewsLeft;
    if (plan.changeMgr && (plan.tools || p.contracts.some((c) => c.tools))) v += 1 + 0.6 * Math.max(0, 4 - this.q);
    if (p.roleKey === "TPL") v += 0.6 * mig; // migration cost is capped
    if (plan.presale) v = con.stars * 0.6 - 0.35 * plan.used.length;
    return v;
  }
  unmetDemand(bicons) {
    const prod = this.product(true);
    let v = 0;
    for (const icon of bicons) {
      let need = 0;
      for (const con of this.market) {
        if (SECT.includes(icon) && con.sectorsArr.includes(icon) && !prod[icon]) need++;
        else if (TECH.includes(icon) && con.techArr.filter((x) => x === icon).length > (prod[icon] || 0)) need++;
      }
      v += Math.min(need, 3) * 0.5;
    }
    return v;
  }
  upgradeValue(p, a) {
    const c = a.card;
    const gain = 0.3 * (c.skillsArr.length - a.old.skills.length) + 0.25 * (c.cost - a.old.card.cost)
      + (c.name.startsWith("The Colleague") ? 0.5 : 0) + (a.old.name === "Working Student" ? 0.4 : 0);
    return gain * (5 - this.q) / 4 * 2 - 0.4 * a.cost - 0.3 + (p.team.length >= 6 ? 0.6 : 0) + (this.trainingStar(p, a.old) ? 0.9 : 0);
  }
  // billable employee with the best yield (Experienced Trainer, then others; the Webinar Host also feeds the others)
  bestBillable(p) {
    const b = this.billable(p);
    const score = (e) => this.bookExtra(e)[0] - (this.bookExtra(e)[1] ? 0.3 * (this.n - 1) : 0);
    return b.length ? b.reduce((x, y) => (score(y) > score(x) ? y : x)) : null;
  }
  async aiFree(p) {
    if (p.left <= 1) for (const e of this.freeDrawOptions(p)) this.useFreeDraw(p, e); // E-Learning Author: with the last action
    const sup = this.ready(p, "Support");
    if (p.freeClose && p.tickets && sup.length) // v0.11: free ticket close once per quarter
      this.doClose(p, sup.reduce((a, b) => (this.closeAmount(p, b) > this.closeAmount(p, a) ? b : a)), p, true);
    else if (p.freeClose && sup.length && this.insolvencyDanger()) { // insolvency: help the others before FIRM goes under
      const e = sup.find((x) => this.canCloseOthers(p, x));
      const tgt = this.others(p).filter((o) => o.tickets).sort((a, b) => b.tickets - a.tickets)[0];
      if (e && tgt) this.doClose(p, e, tgt, true);
    }
    for (const opt of this.freeReadyOptions(p)) {
      const t = opt.targets.find((e) => ["Standard Dev", "Project Dev", "Consultant"].includes(e.role) && e.exhausted);
      if (t) this.useFreeReady(p, opt.source, t);
    }
    if (this.canFreeUpgrade(p)) { // Training: free promotion once per quarter, if one is worth it
      let best = null, bv = -0.5;
      for (const c of p.hand) for (const a of this.upgradeOptions(p, c)) {
        const v = this.upgradeValue(p, a);
        if (v > bv) { bv = v; best = a; }
      }
      if (best) await this.doUpgrade(p, best.old, best.card, true);
    }
  }
  aiChoose(p) {
    const opts = [];
    const noise = () => this.rnd() * 0.3;
    for (const a of this.saleOptions(p)) {
      if (a.plan.presale && !(this.q <= 2 || p.hand.some((c) => c.biconsArr.includes(a.plan.presale)))) continue;
      opts.push([this.saleValue(p, a) + noise(), a]);
    }
    const anyPending = this.anyPending();
    const dmPending = this.players.some((o) => o.repo.some((r) => r.pending && r.card.dm));
    const oppMig = sum(this.others(p), (o) => this.migUnits(o));
    const myMig = this.migUnits(p);
    for (const a of this.shipOptions(p)) {
      const c = a.card;
      let v = this.expectedStars(p, c) + this.unmetDemand(c.biconsArr) - 0.3 * a.cost - 0.4 + (p.roleKey === "Standard Dev" ? 0.5 : 0)
        + (p.roleKey === "ProdMgmt" && this.roadmapHit(c) ? 1 : 0)
        + (this.shipDraw(c, a.emp) ? 0.45 : 0) + (a.emp.name === "Software Architect" && c.dm && p.contracts.length ? 0.7 : 0);
      if (!anyPending) v += 0.4 * (oppMig - myMig);
      if (c.dm && !dmPending) v += 0.6 * (oppMig - myMig) + 0.7 * this.others(p).filter((o) => o.contracts.length).length - (p.contracts.length && !this.hasOldColleague(p) ? 0.7 : 0);
      opts.push([v + noise(), a]);
    }
    if (p.team.length < 6) for (const c of this.hireOptions(p)) {
      let v = this.roleNeed(p, c.role) * (5 - this.q) / 4 * 3 + 0.3 * c.skillsArr.length - 0.4 * this.hireCost(p, c) - 0.3;
      if (c.name.startsWith("The Colleague")) v += 0.5;
      opts.push([v + noise(), { type: "hire", card: c }]);
    }
    for (const c of p.hand) for (const a of this.upgradeOptions(p, c)) opts.push([this.upgradeValue(p, a) + noise(), a]);
    const bill = this.bestBillable(p);
    opts.push([(p.roleKey === "Admin" ? 0.6 : 0.45) * ((bill ? (this.mk === "billable3" ? 3 : 2) : 1) + this.bookExtra(bill)[0]) + Math.max(0, 4 - p.hand.length) * 0.25 + noise(), { type: "book", emp: bill }]);
    const qa = this.qaCard(p), qaT = this.qaTargets(p);
    if (qa && qaT.length) opts.push([1.6 + noise(), { type: "qa", emp: qa, target: qaT.reduce((a, b) => (b.contracts.length > a.contracts.length ? b : a)) }]);
    const sup = this.ready(p, "Support");
    if (p.tickets && sup.length) {
      const e = sup.reduce((a, b) => (this.closeAmount(p, b) > this.closeAmount(p, a) ? b : a));
      const n = Math.min(p.tickets, this.closeAmount(p, e));
      opts.push([((p.roleKey === "Support" ? 1.9 : 0.9) + (this.insolvencyDanger() ? 0.6 : 0)) * n + (e.name === "Test Automation Engineer" && p.shipped ? 1 : 0) + noise(), { type: "close", emp: e, target: p }]);
    }
    if (this.insolvencyDanger()) { // insolvency: closing other people's tickets keeps FIRM alive
      const e = sup.find((x) => this.canCloseOthers(p, x));
      const tgt = this.others(p).filter((o) => o.tickets).sort((a, b) => b.tickets - a.tickets)[0];
      if (e && tgt) {
        const n = Math.min(tgt.tickets, this.closeAmount(p, e));
        opts.push([1.2 * n + (e.name === "Hotline Hero" ? 1 : 0) + (p.roleKey === "Support" ? n : 0) + noise(), { type: "close", emp: e, target: tgt }]);
      }
    }
    const devs = this.ready(p, "Standard Dev");
    const own = p.contracts.filter((c) => c.tools);
    if (devs.length && p.hand.length && own.length) {
      const con = own.find((c) => c.c.kw.includes("National")) || own[0];
      opts.push([1 + Math.max(0, 4 - this.q) * 0.6 - 0.45 + (this.q === 4 && this.insolvencyDanger() ? 0.8 : 0) + noise(), { type: "standardize", emp: devs[0], contract: con, owner: p }]);
    }
    if (devs.length && this.players.some((o) => o.repo.some((r) => r.facedown))) opts.push([1.5 + noise(), { type: "fix", emp: devs[0] }]);
    for (const e of this.ready(p)) {
      if (e.name === "Trade Fair Booth Hero" && this.cdeck.length) opts.push([0.6 + noise(), { type: "tradefair", emp: e }]);
      if (e.name === "The Person Who Still Has the Confluence Password") opts.push([0.9 + noise(), { type: "confluence", emp: e }]);
    }
    return opts.reduce((a, b) => (b[0] > a[0] ? b : a))[1];
  }
}

window.ShipIt = { Game, icons, SECT, TECH, D, T, N, RL, AB, cardsW };
