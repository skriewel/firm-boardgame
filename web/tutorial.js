// Ship It! / Raus damit! — guided tutorial: the first two quarters with fixed cards (you: Standard Development, Alex (AI): Sales).
// The engine calls into this object (see Game: this.tut); the UI shows the current step in the coach box and only accepts
// the action the step asks for. After Q2 the player may play on (normal game, AI decides freely) or start a new game.
"use strict";
(function () {
  const T = (en, de) => window.ShipIt.T(en, de);

  // Draw order (the deck is popped from the end): your 5, Alex's 5, Q1 budget approval: your 2, Alex's 2.
  const DRAWS = [
    "M03", "M02", "M19", "M56", "M06",   // you: Junior Dev 🔌, Junior Dev 📊 (Mass Data Import), Project Dev 📱, 2nd-Level Support (ERP Interface), Senior Dev 🔌📱
    "M39", "M47", "M53", "M29", "M65",   // Alex
    "M26", "M13",                        // you (Q1)
    "M40", "M61",                        // Alex (Q1)
  ];
  // Customer reveal order: opening market (4), refill after Q1 (2), Q2 trade fair season (1).
  const CUSTOMERS = ["C02", "C07", "C10", "C17", "C01", "C04", "C19"];
  const EVENTS = ["Funding Deadline", "Ticket System Migration"];        // Q1, Q2: harmless here
  const AWARDS = ["Feature King", "Customer Darling", "Pure Standard"];

  // Your eight guided actions.
  const STEPS = [
    { kind: "sell", con: "C02", tools: 0,
      title: () => T("Sell a license deal", "Verkaufe einen Lizenzdeal"),
      text: () => T(
        "<b>Municipal Utility Kleinkleckersdorf</b> requires the sectors ⚡💧 and the tech icons 🗺📊. BIS Core already has all four. Click <b>License deal</b> on that customer in the market. You draw its license fee 💰2 as cards. The contract scores ★4 at the end and pays 🔁 maintenance at every review.",
        "<b>Stadtwerke Kleinkleckersdorf</b> verlangt die Sparten ⚡💧 und die Technik-Symbole 🗺📊. Der BIS-Kern hat alle vier schon. Klicke bei diesem Kunden im Markt auf <b>Lizenzdeal</b>. Du ziehst die Lizenzgebühr 💰2 als Karten. Der Vertrag zählt am Ende ★4 und bringt bei jedem Review 🔁 Wartung.") },
    { kind: "hire", card: "M03",
      title: () => T("Hire an employee", "Stelle einen Mitarbeiter ein"),
      text: () => T(
        "Click the <b>Junior Developer with 🔌</b> in your hand, then <b>Hire</b>. The number top left is the hire cost: 1. You pay with other hand cards, because <b>cards in hand are money</b>. With 🔌 he can later ship features that bring 🔌.",
        "Klicke in deiner Hand den <b>Junior-Entwickler mit 🔌</b> an, dann <b>einstellen</b>. Die Zahl oben links nennt die Einstellungskosten: 1. Du zahlst mit anderen Handkarten, denn <b>Handkarten sind Geld</b>. Mit 🔌 kann er später Features entwickeln, die 🔌 bringen.") },
    { kind: "ship", card: "M02",
      title: () => T("Ship a feature", "Entwickle ein Feature"),
      text: () => T(
        "The bottom half of a card is a feature or module. Click the <b>Junior Developer with 📊</b> and ship its feature <b>Mass Data Import</b> (🔌). Your role card counts as a Standard Dev and has every tech skill. Cost: ⚙1 minus 1 for Standard Development = free. The card goes to your repository as <b>pending</b>; at the review it is released and BIS gains 🔌 — for everyone.",
        "Die untere Hälfte einer Karte ist ein Feature oder Modul. Klicke den <b>Junior-Entwickler mit 📊</b> an und entwickle sein Feature <b>Massendatenimport</b> (🔌). Deine Rollenkarte zählt als Standardentwickler und kann alle Technik-Symbole. Kosten: ⚙1 minus 1 für Standardentwicklung = kostenlos. Die Karte kommt <b>ausstehend</b> in dein Repository; beim Review wird sie veröffentlicht, und BIS kann dann 🔌 — für alle.") },
    { kind: "hire", card: "M19",
      title: () => T("Hire a Project Developer", "Stelle einen Projektentwickler ein"),
      text: () => T(
        "Hire the <b>Project Developer with 📱</b> (cost 2). Project Developers cover tech icons BIS is missing when you sell, as 🔧 customizing. That pays a project payout right away, but every 🔧 costs migration at later releases. Your role card is exhausted after shipping; all employees are ready again after the review.",
        "Stelle den <b>Projektentwickler mit 📱</b> ein (Kosten 2). Projektentwickler decken beim Verkauf Technik-Symbole ab, die BIS fehlen, und zwar als 🔧 Customizing. Das bringt sofort Projekterlös, aber jedes 🔧 kostet bei späteren Releases Migration. Deine Rollenkarte ist nach dem Entwickeln erschöpft; nach dem Review sind alle Mitarbeiter wieder bereit.") },
    { kind: "sell", con: "C07", tools: 0,
      title: () => T("Sell thanks to your feature", "Verkaufe dank deines Features"),
      text: () => T(
        "Mass Data Import is released: BIS now has 🔌. That makes the <b>Regional Electricity Supplier</b> (⚡ + 📊🔌) a license deal. Sell it.",
        "Der Massendatenimport ist veröffentlicht: BIS kann jetzt 🔌. Damit passt der <b>Regionale Stromversorger</b> (⚡ + 📊🔌) als Lizenzdeal. Verkaufe ihn.") },
    { kind: "ship", card: "M56",
      title: () => T("Ship your second card", "Entwickle deine zweite Karte"),
      text: () => T(
        "Click the <b>2nd-Level Support</b> card and ship its feature <b>ERP Interface</b> (🔌) with your Junior Developer (🔌). It is your 2nd shipped card: Standard Development gives you <b>+1★</b> as a token.",
        "Klicke die Karte <b>2nd-Level-Support</b> an und entwickle ihr Feature <b>ERP-Schnittstelle</b> (🔌) mit deinem Junior-Entwickler (🔌). Es ist deine 2. Entwicklung: Standardentwicklung gibt dir <b>+1★</b> als Marker.") },
    { kind: "sell", con: "C10", tools: 1,
      title: () => T("Sell a custom deal", "Verkaufe einen Customizing-Deal"),
      text: () => T(
        "The <b>Regional Water Supplier</b> needs 📱, which BIS does not have. Your Project Developer covers 📱 with 1 🔧. Click <b>Custom deal</b>: license fee 2 + project payout 2 per 🔧 = 4 cards.",
        "Der <b>Regionale Wasserversorger</b> braucht 📱, das kann BIS nicht. Dein Projektentwickler deckt 📱 mit 1 🔧 ab. Klicke auf <b>Customizing-Deal</b>: Lizenzgebühr 2 + Projekterlös 2 je 🔧 = 4 Karten.") },
    { kind: "hire", card: "M06",
      title: () => T("Invest in your team", "Investiere in dein Team"),
      text: () => T(
        "Hire the <b>Senior Developer with 🔌📱</b> (cost 3). Spending cards now keeps your hand under the hand limit of 7 at the review, and he can ship 📱 features later, so BIS no longer needs customizing for 📱.",
        "Stelle den <b>Senior-Entwickler mit 🔌📱</b> ein (Kosten 3). Karten jetzt auszugeben hält deine Hand beim Review unter dem Handlimit von 7, und er kann später 📱-Features entwickeln, damit BIS für 📱 kein Customizing mehr braucht.") },
  ];
  STEPS.forEach((s, i) => { s.n = i + 1; s.needs = s.card ? [s.card] : []; s.hand = s.card ? [s.card] : []; s.market = s.con ? [s.con] : []; });

  // Alex's scripted actions (falls back to booking hours if a step is not possible).
  const AI = [
    { type: "book" },
    { sell: "C17", note: () => [T("Alex sells a presale", "Alex verkauft ein Presale"), T(
      "Alex works in <b>Sales</b>. Sales may take a contract that is missing exactly 1 sector and put it sideways as a presale. It pays and scores only once someone releases the module (here 📡). The Sales role card also gives +1 card per sale.",
      "Alex arbeitet im <b>Vertrieb</b>. Der Vertrieb darf einen Vertrag nehmen, dem genau 1 Sparte fehlt, und ihn quer als Presale hinlegen. Er zahlt und zählt erst, wenn jemand das Fachmodul (hier 📡) veröffentlicht. Die Rollenkarte Vertrieb bringt außerdem +1 Karte pro Verkauf.")] },
    { hire: "M39" },
    { type: "book" },
    { sell: "C01", note: () => [T("“Can't you just quickly…?”", "„Kann man nicht mal eben…?“"), T(
      "Alex sells to Municipal Utility Hintertupfingen. Its keyword puts 1 🔧 on the contract without any payout. Customer keywords are printed on the customer card; hover over a card to read them.",
      "Alex verkauft an die Stadtwerke Hintertupfingen. Deren Schlüsselwort legt 1 🔧 auf den Vertrag, ohne Erlös. Schlüsselwörter stehen auf der Kundenkarte; fahre mit der Maus über eine Karte, um sie zu lesen.")] },
    { hire: "M47" },
    { type: "book" },
    { type: "book" },
  ];

  const INFO = {
    intro: () => [T("Welcome to Ship It!", "Willkommen bei Raus damit!"), T(
      "In this tutorial you play the first two quarters against <b>Alex (AI)</b> with fixed cards. Each of your actions is guided.<br><br>You run <b>Standard Development</b>: shipping costs you 1 less, and every 2nd card you ship gives +1★. Alex runs <b>Sales</b>.<br><br>Whoever has the most ★ after four quarters wins.",
      "In diesem Tutorial spielst du die ersten zwei Quartale gegen <b>Alex (KI)</b> mit festen Karten. Jede deiner Aktionen wird angeleitet.<br><br>Du leitest die <b>Standardentwicklung</b>: Entwickeln kostet dich 1 weniger, und jede 2. Karte, die du entwickelst, bringt +1★. Alex leitet den <b>Vertrieb</b>.<br><br>Wer nach vier Quartalen die meisten ★ hat, gewinnt.")],
    table: () => [T("The table", "Der Tisch"), T(
      "<b>Product BIS</b> (middle): the icons the shared product covers. BIS Core starts with ⚡💧🗺📊.<br><b>Customer market</b>: contracts you can sell if BIS covers their icons.<br><b>Your hand</b> (bottom): cards in hand are money. Every card is an employee (top) and a feature or module (bottom).<br><b>Right</b> (on narrow screens below): your actions and the log.<br><b>Yellow bar</b> under the header: what to do next. It stays visible while you scroll.<br><br>This year's awards are shown above the market. Hover over anything for details.",
      "<b>Produkt BIS</b> (Mitte): die Symbole, die das gemeinsame Produkt abdeckt. Der BIS-Kern startet mit ⚡💧🗺📊.<br><b>Kundenmarkt</b>: Verträge, die du verkaufen kannst, wenn BIS ihre Symbole abdeckt.<br><b>Deine Hand</b> (unten): Handkarten sind Geld. Jede Karte ist ein Mitarbeiter (oben) und ein Feature oder Modul (unten).<br><b>Rechts</b> (auf schmalen Bildschirmen darunter): deine Aktionen und das Log.<br><b>Gelber Balken</b> unter der Kopfzeile: was als Nächstes zu tun ist. Er bleibt beim Scrollen sichtbar.<br><br>Die Auszeichnungen dieses Jahres stehen über dem Markt. Fahre mit der Maus über alles, was du genauer wissen willst.")],
    standup1: () => [T("Q1 — Standup", "Q1 — Standup"), T(
      "Every quarter starts with a <b>quarter rule</b> and an <b>event</b>. Q1: budget approval, everyone draws 2 cards. The event Funding Deadline only affects 📡 contracts.<br><br>Then comes the <b>sprint</b>: in a 2-player game everyone takes 4 actions, one at a time. You start.",
      "Jedes Quartal beginnt mit einer <b>Quartalsregel</b> und einem <b>Ereignis</b>. Q1: Budgetfreigabe, alle ziehen 2 Karten. Das Ereignis Förderfrist betrifft nur 📡-Verträge.<br><br>Dann kommt der <b>Sprint</b>: Zu zweit macht jede Person 4 Aktionen, immer eine nach der anderen. Du beginnst.")],
    review1: () => [T("Q1 — Review", "Q1 — Review"), T(
      "At the end of every quarter:<br>1. <b>Release</b>: pending cards are released. Mass Data Import brings 🔌 into BIS.<br>2. <b>Maintenance</b>: active contracts pay 🔁 cards.<br>3. All employees are ready again.<br>4. <b>Hand limit 7</b>: discard down to 7.<br>5. The market is refilled. Whoever has the fewest ★ on the table starts the next quarter.",
      "Am Ende jedes Quartals:<br>1. <b>Release</b>: Ausstehende Karten werden veröffentlicht. Der Massendatenimport bringt 🔌 in BIS.<br>2. <b>Wartung</b>: Aktive Verträge bringen 🔁 Karten.<br>3. Alle Mitarbeiter sind wieder bereit.<br>4. <b>Handlimit 7</b>: Wirf auf 7 Karten ab.<br>5. Der Markt wird aufgefüllt. Wer die wenigsten ★ auf dem Tisch hat, beginnt das nächste Quartal.")],
    standup2: () => [T("Q2 — Trade fair season", "Q2 — Messesaison"), T(
      "An extra customer comes into the market. Customers with the keyword <b>Committee</b> can only be sold from the next quarter on. Alex has fewer ★ on the table, so Alex starts.",
      "Ein zusätzlicher Kunde kommt in den Markt. Kunden mit dem Schlüsselwort <b>Gremium</b> sind erst ab dem nächsten Quartal verkaufbar. Alex hat weniger ★ auf dem Tisch und beginnt deshalb.")],
    review2: () => [T("Q2 — Review and migration", "Q2 — Review und Migration"), T(
      "Your ERP Interface is released. Because there is a release, every 🔧 on your contracts needs <b>migration</b>: pay 1 card or take 1 🎫 ticket per 🔧. Choose in the next dialog.<br><br>Tickets cost 1★ each at game end, and with 4 or more at a review you get one action fewer. Support employees close tickets. After that the hand limit of 7 applies again.",
      "Deine ERP-Schnittstelle wird veröffentlicht. Weil es ein Release gibt, braucht jedes 🔧 auf deinen Verträgen <b>Migration</b>: Zahle je 🔧 1 Karte oder nimm 1 🎫 Ticket. Das wählst du im nächsten Dialog.<br><br>Tickets kosten am Spielende je 1★, und mit 4 oder mehr beim Review hast du eine Aktion weniger. Support-Mitarbeiter schließen Tickets. Danach gilt wieder das Handlimit von 7.")],
    end: () => [T("Tutorial complete!", "Tutorial geschafft!"), T(
      "You now know the core: <b>sell</b>, <b>hire</b>, <b>ship</b>, <b>customizing</b> and <b>migration</b>.<br><br>Still ahead: Q3 summer holidays (everyone exhausts 1 employee) and Q4 year-end rally (more project payout, but every new 🔧 also brings a 🎫, and migration can only be paid with tickets). At the end you score active contracts, your repository (duplicates 1★), ★ tokens, awards and 1★ per 3 hand cards, minus 🎫.<br><br>Play this game on to the end (Alex then decides freely) or start a new game?",
      "Jetzt kennst du den Kern: <b>verkaufen</b>, <b>einstellen</b>, <b>entwickeln</b>, <b>Customizing</b> und <b>Migration</b>.<br><br>Noch vor dir: Q3 Sommerurlaub (alle erschöpfen 1 Mitarbeiter) und Q4 Jahresendspurt (mehr Projekterlös, aber jedes neue 🔧 bringt auch ein 🎫, und Migration geht nur mit Tickets). Am Ende zählen aktive Verträge, dein Repository (doppelte 1★), ★-Marker, Auszeichnungen und 1★ je 3 Handkarten, minus 🎫.<br><br>Diese Partie bis zum Ende weiterspielen (Alex entscheidet dann frei) oder ein neues Spiel starten?")],
  };

  function create() {
    let i = 0, ai = 0, pendingNote = null;
    const tut = {
      steps: STEPS,
      total: STEPS.length,
      step() { return STEPS[i] || null; },
      advance() { i++; },
      info(key) { const f = INFO[key]; if (!f) return null; const [title, text] = f(); return { title, text }; },
      // cards the human still needs for later steps are never offered as payment
      keep(c) { return STEPS.slice(i).some((s) => s.needs.includes(c.id)); },
      allow(s, a) {
        if (!s || !a || a.type !== s.kind) return false;
        if (s.kind === "sell") return a.con.id === s.con && a.plan.presale === null && a.plan.tools === s.tools;
        return a.card && a.card.id === s.card;
      },
      aiAction(g, p) {
        const s = AI[ai++] || { type: "book" };
        pendingNote = s.note ? s.note() : null;
        if (s.sell) {
          const o = g.saleOptions(p).find((x) => x.con.id === s.sell);
          if (o) return o;
        } else if (s.hire) {
          const c = p.hand.find((x) => x.id === s.hire);
          if (c && g.hireCost(p, c) <= p.hand.length - 1) return { type: "hire", card: c };
        } else return { type: "book", emp: null };
        pendingNote = null;
        return { type: "book", emp: null };
      },
      takeNote() { const n = pendingNote; pendingNote = null; return n && { title: n[0], text: n[1] }; },
      async setup(g) {
        const pull = (arr, pred) => { const k = arr.findIndex(pred); return k < 0 ? null : arr.splice(k, 1)[0]; };
        const top = DRAWS.map((id) => pull(g.deck, (c) => c.id === id));
        g.deck = g.deck.concat(top.reverse());              // popped from the end, so DRAWS[0] comes first
        const cust = CUSTOMERS.map((id) => pull(g.cdeck, (c) => c.id === id));
        g.cdeck = g.cdeck.concat(cust.reverse());
        const ev = EVENTS.map((n) => pull(g.events, (e) => e.name === n));
        g.events = g.events.concat(ev.reverse());
        const D = window.ShipIt.D;
        g.awards = AWARDS.map((n) => D.awards.find((a) => a.name === n));
        const [me, alex] = g.players;
        g.assignRole(me, D.roles.find((r) => r.key === "Standard Dev"));
        g.assignRole(alex, D.roles.find((r) => r.key === "Sales"));
        me.hand = g.draw(5);
        alex.hand = g.draw(5);
        g.start = 0;
        g.refill(1);
        g.log(`${T("This year's awards", "Auszeichnungen dieses Jahres")}: <b>${g.awards.map((a) => window.ShipIt.N(a)).join("</b>, <b>")}</b>.`);
      },
    };
    return tut;
  }
  window.ShipItTutorial = { create };
})();
