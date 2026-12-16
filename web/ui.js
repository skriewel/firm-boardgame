// Ship It! / Raus damit! — browser UI. Renders the game state and turns clicks into engine actions.
"use strict";
(function () {
  const { Game, D, T, N, RL, cardsW } = window.ShipIt;
  const $ = (s, el = document) => el.querySelector(s);
  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const ROLE_COLOR = {
    "Standard Dev": "#2f6fb5", "Project Dev": "#c0562b", Consultant: "#2c8a5a",
    Sales: "#b5892f", Support: "#7b4fa8", "Project Manager": "#5b6470",
  };
  const TYPE_COLOR = {
    "Small municipal utility": "#3a8f6b", "Regional supplier": "#2f6fb5", "National grid operator": "#26324a",
    "Fibre startup": "#d06a2b", "Wastewater association": "#3c8aa6", "Telecom giant": "#8a3a7a",
    "Engineering firm": "#6b7b2a", "IT service provider": "#4a5a8a",
  };
  const SPEEDS = { Slow: 1100, Normal: 550, Fast: 150, Instant: 0 };
  const SPEED_DE = { Slow: "Langsam", Normal: "Normal", Fast: "Schnell", Instant: "Sofort" };
  const tag = (t) => esc(t).replace("[Action]", `<b class=tag>${T("ACTION", "AKTION")}</b>`).replace("[Free]", `<b class=tag>${T("FREE", "FREI")}</b>`);
  const typeName = (con) => T(con.type, con.typeDe);
  // Card illustration (web/art/*.svg, copied there by export_web_data.py); empty if a card has none.
  const pic = (o, cls = "pic") => (o && o.art ? `<div class="${cls}"><img src="${o.art}" alt="" loading="lazy" draggable="false"></div>` : "");
  const empAbility = (e) => (e.card ? N(e.card, "ability") : N(e.role_, "ability")) || "";
  // Standard actions of the employee type (data.js stdLines, same lines as the print), above the card's own ability;
  // n = 🎫 removed by "Close tickets" (data.js close, by employee name; role cards 1)
  const closeN = (name) => (D.close && D.close[name]) || 1;
  const withStd = (role, html, n = 1) => {
    const lines = (D.stdLines && D.stdLines[role]) || [];
    if (!lines.length) return html;
    // Word chains joined by U+00A0 ("1 🎫.") stay together: the emoji become <img> later, and Chrome breaks before images despite U+00A0
    const keep = (t) => t.replace(/[^ \u00A0]+(?:\u00A0[^ \u00A0]+)+/g, (m) => `<span class="nw">${m}</span>`);
    const rows = lines.map((l) => `<span class="std"><b>${esc(T(l.name, l.nameDe))}:</b> ${keep(esc(T(l.text, l.textDe).replace("{n}", n)))}</span>`).join("");
    return `<span class="stdblock${html ? " withab" : ""}">${rows}</span>${html}`;
  };
  const kwTitle = (con) => (con.kwText ? T(con.kwText, con.kwTextDe) : N(con, "kw"));
  const OPT_KEY = "shipit-options";
  // Symbols: bigger, each with its own tooltip (data-tip, shown by the tooltip at the end of this file).
  const ICON_TIP = {
    "⚡": ["Electricity", "Strom"], "🔥": ["Gas", "Gas"], "💧": ["Water / wastewater", "Wasser / Abwasser"],
    "♨": ["District heating", "Fernwärme"], "📡": ["Telecom / fibre", "Telekommunikation / Glasfaser"],
    "🗺": ["GIS / map", "GIS / Karte"], "📊": ["Business application", "Fachanwendung"], "🔌": ["Interfaces", "Schnittstellen"],
    "📱": ["Field service / mobile", "Außendienst / Mobil"],
  };
  const SECT_SET = new Set(window.ShipIt.SECT), ICON_RE = /(⚡|🔥|💧|♨️?|📡|🗺️?|📊|🔌|📱)/gu;
  const iconTip = (i, ctx) => {
    const [en, de] = ICON_TIP[i.replace(/️/g, "")];
    const sect = SECT_SET.has(i.replace(/️/g, ""));
    const kind = sect ? T("Sector", "Sparte") : T("Tech", "Technik");
    switch (ctx) {
      case "req": return sect
        ? T(`Sector ${en}: this module must be in BIS.`, `Sparte ${de}: Dieses Fachmodul muss in BIS sein.`)
        : T(`Tech ${en}: must be in BIS, or covered by a Consultant (not 🔌; only if BIS already has it once) or a Project Dev (+🔧).`, `Technik ${de}: muss in BIS sein oder von einem Berater (nicht 🔌; nur wenn BIS es schon einmal hat) bzw. Projektentwickler (+🔧) abgedeckt werden.`);
      case "skill": return T(`Skill ${en}: can ship features with this icon, or cover it when selling.`, `Fähigkeit ${de}: kann Features mit diesem Symbol entwickeln bzw. es beim Verkauf abdecken.`);
      case "ship": return T(`${kind} ${en}: added to BIS once released.`, `${kind} ${de}: kommt nach dem Release ins Produkt BIS.`);
      case "prod": return T(`${kind} ${en} in BIS: released (+ pending).`, `${kind} ${de} in BIS: veröffentlicht (+ ausstehend).`);
      default: return T(`${kind} ${en}`, `${kind} ${de}`);
    }
  };
  // wrap every sector/tech icon in a string (already escaped / plain icon text)
  const ic = (str, ctx = "") => String(str || "").replace(ICON_RE, (i) =>
    `<span class="ico ${SECT_SET.has(i.replace(/️/g, "")) ? "sec" : "tec"}" data-tip="${esc(iconTip(i, ctx))}">${i}</span>`);
  const TIPS = {
    star: ["Victory points (★)", "Siegpunkte (★)"],
    dm: ["🧬 Data-model change: the release doubles everyone's migration, and everyone with contracts takes 1 🎫.", "🧬 Datenmodelländerung: Das Release verdoppelt die Migration aller, und alle mit Verträgen nehmen 1 🎫."],
    ship: ["⚙ Ship cost (cards)", "⚙ Entwicklungskosten (Karten)"],
    cost: ["Hire cost (cards)", "Einstellungskosten (Karten)"],
    fee: ["💰 License fee: cards when you sell", "💰 Lizenzgebühr: Karten beim Verkauf"],
    payout: ["🔧→ Project payout: cards per 🔧 when you sell", "🔧→ Projekterlös: Karten je 🔧 beim Verkauf"],
    maint: ["🔁 Maintenance: cards at every review", "🔁 Wartung: Karten bei jedem Review"],
    tool: ["🔧 Customizing: costs migration (1 card or 1 🎫) at every release", "🔧 Customizing: kostet bei jedem Release Migration (1 Karte oder 1 🎫)"],
    hand: ["✋ Cards in hand (= money)", "✋ Handkarten (= Geld)"],
    ticket: ["🎫 Tickets: −1★ each at game end; 4+ at the review = one action fewer", "🎫 Tickets: je −1★ bei Spielende; 4+ im Review = eine Aktion weniger"],
  };
  const tip = (k, html, extra = "") => `<span class="ico" data-tip="${esc(T(TIPS[k][0], TIPS[k][1]) + extra)}">${html}</span>`;

  const UI = {
    game: null,
    speed: "Normal",
    selected: null,          // selected hand card (human turn)
    turnResolve: null,
    undo: [],                // free actions of this turn that can still be taken back: { restore, logN }
    endData: null,           // final scoring, to reopen it after "Look at the board"
    tutStep: null,           // tutorial: the step the human must do now (see tutorial.js)
    setTutStep(s) { UI.tutStep = s; UI.renderCoach(); },
    renderCoach(warn) {
      const box = $("#coach"), g = UI.game, s = UI.tutStep;
      if (!g || !g.tut) { box.classList.add("hidden"); box.innerHTML = ""; return; }
      box.classList.remove("hidden");
      box.innerHTML = s
        ? `<div class="ch">🎓 ${s.title()} <small>${T(`Step ${s.n} of ${g.tut.total}`, `Schritt ${s.n} von ${g.tut.total}`)}</small></div><div>${s.text()}</div>`
          + (warn ? `<div class="cw">${T("Not now — in the tutorial, please do exactly this step.", "Gerade nicht — im Tutorial bitte genau diesen Schritt machen.")}</div>` : "")
        : `<div class="ch">🎓 Tutorial</div><div class="small">${T("Watch what Alex does — the log tells you.", "Schau zu, was Alex macht — das Log zeigt es.")}</div>`;
      box.classList.remove("warn");
      if (warn) { void box.offsetWidth; box.classList.add("warn"); }
    },
    // ------------------------------------------------------------ engine hooks
    pushUndo(restore) { UI.undo.push({ restore, logN: $("#log").children.length }); },
    clearUndo() { UI.undo = []; },
    takeBack() {
      const u = UI.undo.pop();
      if (!u) return;
      u.restore();
      const box = $("#log");
      while (box.children.length > u.logN) box.lastChild.remove();
      UI.log(T("Free action taken back.", "Freie Aktion zurückgenommen."), "dim");
      UI.render();
    },
    log(msg, cls) {
      const el = document.createElement("div");
      el.className = "logline " + (cls || "");
      el.innerHTML = msg;
      const box = $("#log");
      box.appendChild(el);
      box.scrollTop = box.scrollHeight;
    },
    quarterBanner(q, ev) {
      const b = $("#banner");
      b.innerHTML = `<div class="barts">${pic(q, "bpic")}${pic(ev, "bpic ev")}</div><div class="bq">${esc(N(q))}</div><div class="brule">${esc(N(q, "rule"))}</div>
        <div class="bev"><span>${T("EVENT", "EREIGNIS")}</span> <b>${esc(N(ev))}</b> — ${esc(N(ev, "effect"))}</div>`;
      b.classList.remove("show"); void b.offsetWidth; b.classList.add("show");
    },
    aiDelay() { return new Promise((r) => setTimeout(r, SPEEDS[UI.speed])); },
    humanTurn() {
      UI.selected = null;
      return new Promise((resolve) => { UI.turnResolve = resolve; UI.render(); });
    },
    finish(action) {
      if (UI.tutStep && UI.game.tut && !UI.game.tut.allow(UI.tutStep, action)) { UI.renderCoach(true); return; }
      const r = UI.turnResolve;
      UI.turnResolve = null;
      UI.selected = null;
      r(action);
    },
    chooseOption({ title, text, options, cancelable }) {
      return new Promise((resolve) => {
        UI.modal(`<h3>${title}</h3><p>${text || ""}</p><div class="opts">${options.map((o, i) => `<button class="opt" data-i="${i}">${o.label}</button>`).join("")}</div>
          ${cancelable ? `<div class="pickbar"><button class="ghost" id="optcancel" data-tip="${T("Choose another action", "Andere Aktion wählen")}">${T("Cancel", "Abbrechen")}</button></div>` : ""}`,
          (box) => {
            box.querySelectorAll(".opt").forEach((b) => (b.onclick = () => { UI.closeModal(); resolve(options[+b.dataset.i].value); }));
            if (cancelable) $("#optcancel", box).onclick = () => { UI.closeModal(); resolve(null); };
          });
      });
    },
    pickCards({ title, text, cards, count, suggested, cancelable }) {
      return new Promise((resolve) => {
        const sel = new Set();
        const html = `<h3>${title}</h3><p>${text}</p><div class="pickgrid">${cards.map((c, i) => `<div class="pick" data-i="${i}">${UI.mainCard(c, "mini")}</div>`).join("")}</div>
          <div class="pickbar"><span id="pickcount"></span>${cancelable ? `<button id="pickcancel" class="ghost" data-tip="${T("Choose another action", "Andere Aktion wählen")}">${T("Cancel", "Abbrechen")}</button>` : ""}<button id="picksug" class="ghost">${T("Suggest", "Vorschlag")}</button><button id="pickok" class="primary" disabled>${T("Confirm", "Bestätigen")}</button></div>`;
        UI.modal(html, (box) => {
          const upd = () => {
            box.querySelectorAll(".pick").forEach((el) => el.classList.toggle("on", sel.has(+el.dataset.i)));
            $("#pickcount", box).textContent = `${sel.size} / ${count} ${T("selected", "ausgewählt")}`;
            $("#pickok", box).disabled = sel.size !== count;
          };
          box.querySelectorAll(".pick").forEach((el) => (el.onclick = () => {
            const i = +el.dataset.i;
            if (sel.has(i)) sel.delete(i); else if (sel.size < count) sel.add(i);
            upd();
          }));
          $("#picksug", box).onclick = () => { sel.clear(); suggested.forEach((c) => sel.add(cards.indexOf(c))); upd(); };
          $("#pickok", box).onclick = () => { UI.closeModal(); resolve([...sel].map((i) => cards[i])); };
          if (cancelable) $("#pickcancel", box).onclick = () => { UI.closeModal(); resolve(null); };
          upd();
        }, true);
      });
    },
    pause(title, label) {
      return new Promise((resolve) => {
        UI.modal(`<h3>${title}</h3><p>${T("The quarter's review is done — see the log for details.", "Das Review des Quartals ist erledigt — Details stehen im Log.")}</p><div class="opts"><button class="opt primary">${label}</button></div>`,
          (box) => ($(".opt", box).onclick = () => { UI.closeModal(); resolve(); }));
      });
    },
    showEnd(data) {
      UI.endData = data;
      const { res, ranked, awardRows, bankrupt, totalTix, limit } = data;
      const g = UI.game;
      const rows = [[T("Contracts (active ★)", "Verträge (aktive ★)"), "contracts"], [T("Presales still sideways", "Presales noch quer"), "presale"], [T("Repository (duplicates 1★)", "Repository (doppelte 1★)"), "repo"], [T("★ tokens", "★-Marker"), "tokens"],
        [T("Awards", "Auszeichnungen"), "awards"], [g.opt.exp ? T("Hand (1★ per 3 cards; Administration: per 2)", "Hand (1★ je 3 Karten; Verwaltung: je 2)") : T("Hand (1★ per 3 cards)", "Hand (1★ je 3 Karten)"), "hand"], [T("Role bonus", "Rollenbonus"), "role"]]
        .concat(g.opt.objectives ? [[T("Target agreement", "Zielvereinbarung"), "objective"]] : [])
        .concat([[g.mk === "tix2" ? T("🎫 (2★ each)", "🎫 (je 2★)") : "🎫", "tickets"]]);
      const head = res.map((r) => `<th>${esc(r.p.name)}<br><small>${esc(N(r.p.role))}</small></th>`).join("");
      const body = rows.map(([lab, k]) => `<tr><td>${lab}</td>${res.map((r) => `<td>${r[k]}</td>`).join("")}</tr>`).join("");
      const aw = awardRows.map((a) => `<li>${pic(a.award, "apic")}<b>${esc(N(a.award))}</b> (${esc(N(a.award, "cond"))}): ${a.winners.length ? a.winners.map((w) => esc(w.name) + (w.roleKey === "CEO" ? T(" (+1★ Management)", " (+1★ Geschäftsführung)") : "")).join(", ") : T("nobody", "niemand")}</li>`).join("")
        + (g.opt.objectives ? res.map((r) => `<li>${pic(r.p.objective, "apic")}${esc(r.p.name)}: <b>${esc(N(r.p.objective))}</b> (${esc(N(r.p.objective, "cond"))}) — ${r.objective ? T(`met, +${r.objective}★`, `erfüllt, +${r.objective}★`) : T("missed", "verfehlt")}</li>`).join("") : "");
      const win = ranked[0].p;
      const insolv = limit == null ? "" : bankrupt
        ? `<p class="insolv bad">💸 ${T(`FIRM is bankrupt: ${totalTix} 🎫 combined (limit ${limit}). Only the fewest tickets win. “I always said so.”`, `FIRMA ist pleite: zusammen ${totalTix} 🎫 (Grenze ${limit}). Es gewinnt nur, wer die wenigsten Tickets hat. „Ich hab's ja immer gesagt.“`)}</p>`
        : `<p class="insolv">${T(`FIRM survives the year: ${totalTix} 🎫 combined (limit ${limit}).`, `FIRMA übersteht das Jahr: zusammen ${totalTix} 🎫 (Grenze ${limit}).`)}</p>`;
      UI.modal(`${insolv}<h2 class="winner">${win.isHuman ? T("🏆 You are Employee of the Year!", "🏆 Du bist Mitarbeiter des Jahres!") : T(`🏆 ${esc(win.name)} is Employee of the Year`, `🏆 ${esc(win.name)} ist Mitarbeiter des Jahres`)}</h2>
        <p>${win.isHuman ? T("Everyone else gets a mug.", "Alle anderen bekommen eine Tasse.") : T("You get a mug. ☕", "Du bekommst eine Tasse. ☕")}</p>
        ${data.tiebreak ? `<p class="tiebreak">⚖️ ${g.tiebreakText(data.tiebreak)}</p>` : ""}
        <table class="scoretab"><tr><th></th>${head}</tr>${body}<tr class="tot"><td>${T("Total", "Summe")}</td>${res.map((r) => `<td>${r.total}</td>`).join("")}</tr></table>
        <ul class="awards">${aw}</ul><div class="opts"><button class="opt primary" id="again">${T("Play again", "Nochmal spielen")}</button><button class="opt" id="stay">${T("Look at the board", "Spielfeld ansehen")}</button></div>`,
        (box) => { $("#again", box).onclick = UI.newGame; $("#stay", box).onclick = () => { UI.closeModal(); UI.render(); }; });
      g.ui.render();
    },
    // back to the setup screen (only offered once the game is over)
    newGame() {
      UI.closeModal();
      UI.game = null; UI.endData = null; UI.undo = []; UI.selected = null; UI.turnResolve = null; UI.tutStep = null;
      UI.renderCoach();
      $("#log").innerHTML = "";
      $("#banner").classList.remove("show");
      $("#game").classList.add("hidden");
      $("#setup").classList.remove("hidden");
      window.scrollTo(0, 0);
    },
    // ------------------------------------------------------------ modal
    modal(html, bind, wide) {
      const m = $("#modal");
      m.innerHTML = `<div class="mbox ${wide ? "wide" : ""}">${html}</div>`;
      UI.openDialog(m);
      bind(m.firstChild);
      UI.focusDialog(m);
    },
    closeModal() { $("#modal").innerHTML = ""; UI.closeDialog($("#modal")); },
    // Overlays (#modal, #rulesov) behave as modal dialogs: focus moves in, the page behind is inert, focus returns on close.
    openDialog(el) {
      if (!el.classList.contains("open")) el._back = document.activeElement;
      el.setAttribute("role", "dialog");
      el.setAttribute("aria-modal", "true");
      el.classList.add("open");
      UI.syncInert();
    },
    // focus the primary or only button (e.g. "Next"), else the box itself, so a quick Enter never picks the first option by accident
    focusDialog(el) {
      const box = el.firstElementChild;
      if (!box) return;
      box.tabIndex = -1;
      const btns = box.querySelectorAll("button:not([disabled])");
      (box.querySelector(".opt.primary:not([disabled])") || (btns.length === 1 ? btns[0] : box)).focus({ preventScroll: true });
    },
    closeDialog(el) {
      el.classList.remove("open");
      UI.syncInert();
      const back = el._back;
      el._back = null;
      if (back && back.isConnected && !back.closest("[inert]") && back.offsetParent !== null) back.focus({ preventScroll: true });
    },
    syncInert() {
      const m = $("#modal").classList.contains("open"), r = $("#rulesov").classList.contains("open");
      ["#setup", "#game"].forEach((sel) => { const e = $(sel); if (e) e.inert = m || r; });
      $("#modal").inert = r; // the rules overlay sits on top of a pending prompt
    },

    // ------------------------------------------------------------ card renderers
    mainCard(c, cls = "") {
      return `<div class="card main ${cls}" style="--c:${ROLE_COLOR[c.role]}" data-tip="${esc(N(c, "flavor") || "")}">
        <div class="top"><span class="cost" data-tip="${esc(T(TIPS.cost[0], TIPS.cost[1]))}">${c.cost}</span><span class="role">${esc(RL(c.role)).replace(/(?<=.)(entwickler|developer)/i, "&shy;$1")}</span><span class="skills">${ic(c.skills, "skill")}</span></div>
        <div class="nm">${esc(N(c))}</div>${pic(c)}
        <div class="ab">${withStd(c.role, tag(N(c, "ability")), closeN(c.name))}</div>
        <div class="bot ${c.btype === "Module" ? "mod" : ""}">
          <div class="bt">${c.btype === "Module" ? T("Module", "Modul") : "Feature"}</div><div class="brow"><span class="bi">${ic(c.bicons, "ship")}${c.dm ? tip("dm", "🧬") : ""}</span>${tip("ship", `<span class="sh">⚙${c.ship}</span>`)}${tip("star", `<span class="st">★${c.stars}</span>`)}</div>
          <div class="bn">${esc(N(c, "bname"))}</div>
        </div></div>`;
    },
    customerCard(con, extra = "") {
      const g = UI.game;
      // only committee customers are ever locked (before Q1 every card would otherwise look "from Q1")
      const locked = g && con.kw.includes("Committee") && g.q < (con.availFrom || 0);
      return `<div class="card cust ${locked ? "locked" : ""}" style="--c:${TYPE_COLOR[con.type]}" data-con="${con.id}" data-tip="${esc(kwTitle(con))}">
        <div class="chead">${esc(typeName(con))}</div>
        <div class="nm">${esc(N(con))}</div>${pic(con)}
        <div class="req"><div class="sect">${ic(con.sectors, "req") || `<span class="ico none" data-tip="${esc(T("No sector needed", "Keine Sparte nötig"))}">–</span>`}</div><div class="tech">${ic(con.tech, "req")}</div></div>
        ${locked ? `<div class="lockbadge">${T("Committee — from Q", "Gremium — ab Q")}${con.availFrom}</div>` : ""}${extra}
        <div class="cfoot">
          <div class="stats">${tip("fee", `💰${con.fee}`)}${tip("payout", `🔧→${con.payout}`)}${tip("maint", `🔁${con.maint}`)}</div>
          ${con.kw ? `<div class="kw">${esc(N(con, "kw"))}</div>` : ""}
          <div class="big">${tip("star", `★${con.stars}`)}</div>
        </div></div>`;
    },
    empChip(e, p) {
      const g = UI.game;
      const free = p.isHuman && UI.turnResolve ? g.freeReadyOptions(p).filter((o) => o.source === e || (o.source === "role" && e.isRole)) : [];
      const ab = empAbility(e);
      return `<div class="chip emp ${e.exhausted ? "ex" : ""} ${e.isRole ? "rolecard" : ""}" style="--c:${ROLE_COLOR[e.role]}" data-tip="${esc(ab)}">
        ${pic(e.card || e.role_, "cpic")}<div class="cr">${esc(RL(e.role))}${e.isRole ? T(" · ROLE", " · ROLLE") : ""}</div><div class="cn">${esc(e.label)}</div>
        <div class="cs">${ic(e.isRole ? "🗺📊🔌📱" : e.card.skills, "skill")}</div>${ab || D.stdLines[e.role] ? `<div class="ca">${withStd(e.role, tag(ab), e.card ? closeN(e.card.name) : 1)}</div>` : ""}
        ${free.length ? `<button class="mini free" data-free="${e.uid}">${T("Ready a colleague", "Kollegen bereit machen")}</button>` : ""}
        ${p.isHuman && UI.turnResolve && g.freeDrawOptions(p).includes(e) ? `<button class="mini freedraw" data-fd="${e.uid}" data-tip="${T("Free: exhaust, draw 1 card (no action)", "Frei: erschöpfen, 1 Karte ziehen (keine Aktion)")}">${T("Draw 1 card", "1 Karte ziehen")}</button>` : ""}</div>`;
    },
    repoChip(r) {
      return `<div class="chip repo ${r.pending ? "pending" : ""} ${r.facedown ? "down" : ""} ${r.card.btype === "Module" ? "mod" : ""}" data-tip="${esc(N(r.card, "flavor") || "")}">
        <div class="cn">${r.facedown ? T("🙃 200 km off", "🙃 200 km daneben") : esc(N(r.card, "bname"))}</div><div class="cs">${ic(r.card.bicons, "ship")}${r.card.dm ? tip("dm", "🧬") : ""} ${tip("star", `<b>★${r.dup ? "1" : r.card.stars}</b>`)}${r.pending ? ` <i>${T("pending", "ausstehend")}</i>` : ""}</div></div>`;
    },
    contractChip(c) {
      return `<div class="chip con ${c.active ? "" : "side"}" style="--c:${TYPE_COLOR[c.c.type]}" data-tip="${esc(kwTitle(c.c))}">
        <div class="cn">${esc(N(c.c))}</div><div class="cs">${ic(c.c.sectors)} ${ic(c.c.tech)} ${tip("star", `<b>★${c.c.stars}</b>`)} ${c.tools ? tip("tool", "🔧".repeat(c.tools)) : ""}${c.active ? "" : ` <i>${T("presale: needs", "Presale: braucht")} ${c.missing}</i>`}</div></div>`;
    },

    // ------------------------------------------------------------ main render
    render() {
      const g = UI.game;
      if (!g) return;
      const me = g.human();
      const myTurn = !!UI.turnResolve;
      // header
      $("#status").innerHTML = g.q
        ? `<b>${esc(N(g.quarter))}</b>${g.event ? ` · ${T("Event", "Ereignis")}: <b data-tip="${esc(N(g.event, "effect"))}">${esc(N(g.event))}</b>` : ""} · ${T("Deck", "Stapel")} ${g.deck.length} · ${T("Customers", "Kunden")} ${g.cdeck.length}`
          + (g.opt.insolvency ? ` · <b class="tixsum${g.totalTickets() >= g.insolvencyLimit() ? " bad" : ""}" data-tip="${esc(T("Insolvency variant: if everyone together has this many tickets at game end, FIRM goes bankrupt and only the fewest tickets win.", "Variante Insolvenz: Haben alle zusammen bei Spielende so viele Tickets, geht FIRMA pleite und es gewinnt nur, wer die wenigsten hat."))}">🎫 ${T("total", "gesamt")} ${g.totalTickets()}/${g.insolvencyLimit()}</b>` : "")
        : T("Setup", "Aufbau");
      // product bar
      const rel = g.product(false), pend = g.product(true);
      $("#product").innerHTML = `<span class="lbl">${T("BIS product", "Produkt BIS")}</span>` + window.ShipIt.SECT.concat(window.ShipIt.TECH).map((i) =>
        `<span class="pi ${rel[i] ? "" : "off"}" data-tip="${esc(iconTip(i, "prod"))}">${i}<b>${rel[i] || 0}</b>${pend[i] > (rel[i] || 0) ? `<i>+${pend[i] - (rel[i] || 0)}</i>` : ""}</span>`).join("");
      // this year's awards, motto and your secret target agreement
      const yi = g.awards.map((a) => `<span class="yi" data-tip="${esc(N(a, "cond"))}">${pic(a, "ypic")}🏅 ${esc(N(a))}</span>`);
      if (g.motto) yi.unshift(`<span class="yi motto" data-tip="${esc(N(g.motto, "rule"))}">${pic(g.motto, "ypic")}<b>${T("Motto", "Motto")}:</b> ${esc(N(g.motto))} — ${esc(N(g.motto, "rule"))}</span>`);
      if (me.objective) {
        const ok = g.objectiveMet(me, me.objective.key);
        yi.push(`<span class="yi obj ${ok ? "ok" : ""}" data-tip="${esc(T("Secret — only you can see it. ", "Geheim — nur du siehst sie. ") + N(D.exp, "objectiveFlavor"))}">${pic(me.objective, "ypic")}<b>${T("Your target", "Dein Ziel")}:</b> ${esc(N(me.objective, "cond"))} ★${me.objective.stars} ${ok ? "✔" : "…"}</span>`);
      }
      $("#yearinfo").innerHTML = yi.join("");
      // market
      $("#market").innerHTML = g.market.map((con) => {
        let extra = "";
        if (myTurn) {
          const opts = g.saleOptions(me).filter((a) => a.con === con);
          extra = opts.length
            ? `<div class="sellbtns">${opts.map((a, i) => `<button class="mini sell" data-con="${con.id}" data-k="${i}">${UI.planLabel(a.plan, con)}</button>`).join("")}</div>`
            : `<div class="sellbtns"><span class="no">${
              g.q < (con.availFrom || 0) ? T(`available from Q${con.availFrom}`, `erst ab Q${con.availFrom}`)
              : con.kw.includes("Public tender") && me.hand.length < g.n ? T(`Public tender: needs ${g.n} hand cards`, `Ausschreibung: ${g.n} Handkarten nötig`)
              : T("requirements not met", "Anforderungen nicht erfüllt")}</span></div>`;
        }
        return UI.customerCard(con, extra);
      }).join("");
      // opponents
      $("#opponents").innerHTML = g.players.filter((p) => !p.isHuman).map((p) => UI.playerPanel(p, g)).join("");
      // me
      $("#me").innerHTML = UI.playerPanel(me, g, true);
      $("#hand").innerHTML = me.hand.map((c, i) => `<div class="hcard ${UI.selected === c ? "sel" : ""}" data-h="${i}">${UI.mainCard(c)}</div>`).join("") || `<div class="empty">${T("No cards in hand.", "Keine Handkarten.")}</div>`;
      $("#handcount").textContent = `${me.hand.length} ${cardsW(me.hand.length)} = ${T("money", "Geld")}`;
      UI.renderActions(g, me, myTurn);
      if (UI.tutStep) {
        document.querySelectorAll("#hand .hcard").forEach((el) => el.classList.toggle("tut-hi", UI.tutStep.hand.includes((me.hand[+el.dataset.h] || {}).id)));
        document.querySelectorAll("#market .card.cust").forEach((el) => el.classList.toggle("tut-hi", UI.tutStep.market.includes(el.dataset.con)));
      }
      UI.bind();
    },
    planLabel(plan, con) {
      if (plan.presale) return `Presale (${T("needs", "braucht")} ${plan.presale})`;
      const g = UI.game;
      const pay = con.fee + plan.tools * g.payoutRate(con);
      const sect = plan.sectCov ? ` (${T(`incl. ${plan.sectCov} missing ${plan.sectCov === 1 ? "sector" : "sectors"}`, `inkl. ${plan.sectCov} fehlende ${plan.sectCov === 1 ? "Sparte" : "Sparten"}`)})` : "";
      return plan.tools ? `${T("Custom deal", "Customizing-Deal")}: ${plan.tools}🔧${sect}, +${pay} ${cardsW(pay)}` : `${T("License deal", "Lizenzdeal")}: +${pay} ${cardsW(pay)}`;
    },
    playerPanel(p, g, mine) {
      const cur = g.current === p;
      const tableStars = g.tableStars(p);
      return `<div class="ppanel ${cur ? "cur" : ""} ${mine ? "mine" : ""}">
        <div class="phead"><span class="pn p${p.idx}">${esc(p.name)}</span><span class="prole" style="color:${(p.role && ROLE_COLOR[p.role.key]) || "#555"}">${esc(p.role ? N(p.role) : "")}</span>
          ${g.start === p.idx ? `<span class="badge">${T("start", "Start")}</span>` : ""}${cur ? `<span class="badge cur">${T(`acting · ${p.left} left`, `am Zug · noch ${p.left}`)}</span>` : ""}
          <span class="pstats">${tip("hand", `✋${p.hand.length}`)} · ${tip("ticket", `🎫${p.tickets}`)} · <span class="ico" data-tip="${esc(T("★ tokens (from abilities, standardizing …)", "★-Marker (aus Fähigkeiten, Standardisieren …)"))}">${T("★tok", "★Mark.")} ${p.stars}</span> · <span class="ico" data-tip="${esc(T("★ on the table: active contracts + repository", "★ auf dem Tisch: aktive Verträge + Repository"))}">${T("★table", "★Tisch")} ${tableStars}</span></span></div>
        <div class="zone"><span class="zl">Team</span>${p.team.map((e) => UI.empChip(e, p)).join("")}</div>
        <div class="zone"><span class="zl">Repo</span>${p.repo.map((r) => UI.repoChip(r)).join("") || `<span class="empty">–</span>`}</div>
        <div class="zone"><span class="zl">${T("Customers", "Kunden")}</span>${p.contracts.map((c) => UI.contractChip(c)).join("") || `<span class="empty">–</span>`}</div></div>`;
    },
    renderActions(g, me, myTurn) {
      const box = $("#actions");
      if (g.over) {
        box.innerHTML = `<div class="wait">${T("Game over.", "Spiel vorbei.")}</div><div class="gen">${UI.endData ? `<button class="act" data-a="score">${T("Show final scoring", "Endwertung anzeigen")}</button>` : ""}<button class="act" data-a="newgame">${T("New game", "Neues Spiel")}</button></div>`;
        return;
      }
      if (!myTurn) {
        box.innerHTML = g.current ? `<div class="wait">${esc(g.current.name)} ${T("is thinking…", "denkt nach…")}</div>` : `<div class="wait">…</div>`;
        return;
      }
      let html = `<div class="turnhead">${T("Your action", "Deine Aktion")} <b>${me.qActions - me.left + 1}</b> ${T("of", "von")} ${me.qActions}</div>`;
      if (UI.selected) {
        const c = UI.selected;
        const hc = g.hireCost(me, c);
        const canHire = hc <= me.hand.length - 1;
        const ships = g.shipOptions(me, c);
        const nm = esc(N(c)), bn = esc(N(c, "bname"));
        html += `<div class="selbox"><div class="sbt">${T("Selected", "Ausgewählt")}: <b>${nm}</b> / <b>${bn}</b></div>
          <button class="act" data-a="hire" ${canHire ? "" : "disabled"}>${T(`Hire ${nm} (pay ${hc})`, `${nm} einstellen (zahle ${hc})`)}</button>
          ${g.upgradeOptions(me, c).map((u, i) => (g.canFreeUpgrade(me) ? `<button class="act" data-a="upgrade" data-free="1" data-k="${i}" data-tip="${T("Training: once per quarter, promoting costs no action.", "Training: Einmal pro Quartal kostet Befördern keine Aktion.")}">${T(`Upgrade ${esc(u.old.label)} → ${nm} (pay ${u.cost}) – free, once per quarter`, `${esc(u.old.label)} → ${nm} befördern (zahle ${u.cost}) – frei, 1× pro Quartal`)}${g.trainingStar(me, u.old) ? " +1★" : ""}</button>` : "")
            + `<button class="act" data-a="upgrade" data-k="${i}">${T(`Upgrade ${esc(u.old.label)} → ${nm} (pay ${u.cost})`, `${esc(u.old.label)} → ${nm} befördern (zahle ${u.cost})`)}${g.trainingStar(me, u.old) ? " +1★" : ""}</button>`).join("")}
          ${ships.map((s, i) => `<button class="act" data-a="ship" data-k="${i}">${T(`Ship ${bn} with ${esc(s.emp.label)} (pay ${s.cost})`, `${bn} mit ${esc(s.emp.label)} entwickeln (zahle ${s.cost})`)}</button>`).join("")
            || `<div class="hint">${T(`To ship this, you need a ready Standard Dev with ${c.btype === "Module" ? "any skill" : c.bicons}.`, `Zum Entwickeln brauchst du einen bereiten Standardentwickler mit ${c.btype === "Module" ? "beliebiger Fähigkeit" : c.bicons}.`)}</div>`}
          <button class="ghost" data-a="unselect">${T("Cancel", "Abbrechen")}</button></div>`;
      } else html += `<div class="hint">${T("Click a hand card to hire or ship it. Sell from the market. Hover cards for details.", "Klicke eine Handkarte an, um sie einzustellen oder zu entwickeln. Verkaufen geht über den Markt. Details beim Überfahren der Karten.")}</div>`;
      const billable = g.billable(me).filter((e) => e.name !== "Webinar Host").sort((a, b) => g.bookExtra(b)[0] - g.bookExtra(a)[0]);
      const webinar = g.billable(me).find((e) => e.name === "Webinar Host");
      html += `<div class="gen">`;
      html += `<button class="act" data-a="book">${T("Book hours (+1 card)", "Stunden buchen (+1 Karte)")}</button>`;
      const nb = (e) => (g.mk === "billable3" ? 3 : 2) + g.bookExtra(e)[0];
      if (billable.length) html += `<button class="act" data-a="bookb" data-e="${billable[0].uid}">${T(`Book billable hours with ${esc(billable[0].label)} (+${nb(billable[0])})`, `Abrechenbare Stunden mit ${esc(billable[0].label)} buchen (+${nb(billable[0])})`)}</button>`;
      if (webinar) html += `<button class="act" data-a="bookb" data-e="${webinar.uid}">${T(`Webinar with ${esc(webinar.label)} (+${nb(webinar)}, everyone else +1)`, `Webinar mit ${esc(webinar.label)} (+${nb(webinar)}, alle anderen +1)`)}</button>`;
      for (const e of g.ready(me, "Support")) {
        const others = g.canCloseOthers(me, e) && g.others(me).some((o) => o.tickets);
        if (me.tickets || others) {
          if (me.freeClose) html += `<button class="act" data-a="close" data-free="1" data-e="${e.uid}">${T(`Close tickets with ${esc(e.label)} – free, once per quarter`, `Tickets mit ${esc(e.label)} schließen – frei, 1× pro Quartal`)} (${g.closeAmount(me, e)})</button>`;
          html += `<button class="act" data-a="close" data-e="${e.uid}">${T(`Close tickets with ${esc(e.label)}`, `Tickets mit ${esc(e.label)} schließen`)} (${g.closeAmount(me, e)})</button>`;
        }
      }
      const devs = g.ready(me, "Standard Dev");
      const withTools = g.players.some((o) => o.contracts.some((c) => c.tools));
      if (devs.length && me.hand.length && withTools) html += `<button class="act" data-a="std">${T("Standardize a 🔧 (pay 1, +1★)", "1 🔧 standardisieren (zahle 1, +1★)")}</button>`;
      if (devs.length && g.players.some((o) => o.repo.some((r) => r.facedown))) html += `<button class="act" data-a="fix">${T("Fix the coordinate system (+1★)", "Koordinatensystem reparieren (+1★)")}</button>`;
      for (const e of g.ready(me)) {
        if (e.name === "Trade Fair Booth Hero" && g.cdeck.length) html += `<button class="act" data-a="tradefair" data-e="${e.uid}">${T("Trade fair (look at 3 customers)", "Messe (3 Kunden ansehen)")}</button>`;
        if (e.name === "The Person Who Still Has the Confluence Password") html += `<button class="act" data-a="confluence" data-e="${e.uid}">${T("Search the wiki (look at 3 cards)", "Wiki durchsuchen (3 Karten ansehen)")}</button>`;
      }
      if (g.qaCard(me) && g.qaTargets(me).length) html += `<button class="act" data-a="qa">${T("Test a pending card or 🔧 contract (QA: they take 1 🎫, you +1★)", "Ausstehende Karte oder 🔧-Vertrag testen (QS: 1 🎫 für sie, +1★ für dich)")}</button>`;
      html += `<button class="ghost" data-a="pass">${T("Pass", "Passen")}</button></div>`;
      if (UI.undo.length) html += `<div class="gen"><button class="ghost" data-a="undo">${T("↶ Take back free action", "↶ Freie Aktion zurücknehmen")}</button></div>`;
      box.innerHTML = html;
    },

    // ------------------------------------------------------------ click handling
    bind() {
      const g = UI.game, me = g.human();
      document.querySelectorAll("#hand .hcard").forEach((el) => (el.onclick = () => {
        if (!UI.turnResolve) return;
        const c = me.hand[+el.dataset.h];
        UI.selected = UI.selected === c ? null : c;
        UI.render();
      }));
      document.querySelectorAll("button.sell").forEach((b) => (b.onclick = () => {
        const con = g.market.find((x) => x.id === b.dataset.con);
        const a = g.saleOptions(me).filter((x) => x.con === con)[+b.dataset.k];
        UI.finish(a);
      }));
      document.querySelectorAll("button.free").forEach((b) => (b.onclick = async () => {
        const e = me.team.find((x) => x.uid === +b.dataset.free);
        const opt = g.freeReadyOptions(me).find((o) => o.source === e || (o.source === "role" && e.isRole));
        const t = await g.chooseEmployee(me, opt.targets, T("Ready a colleague", "Kollegen bereit machen"), T("Choose an exhausted employee to ready (free, no action).", "Wähle einen erschöpften Mitarbeiter, den du bereit machst (frei, keine Aktion)."), opt.targets[0], true);
        if (!t) return;
        g.useFreeReady(me, opt.source, t);
        UI.render();
      }));
      document.querySelectorAll("button.freedraw").forEach((b) => (b.onclick = () => {
        const e = me.team.find((x) => x.uid === +b.dataset.fd);
        if (e) { g.useFreeDraw(me, e); UI.render(); }
      }));
      document.querySelectorAll("#actions button").forEach((b) => (b.onclick = () => UI.onAction(b)));
    },
    async onAction(b) {
      const g = UI.game, me = g.human();
      const a = b.dataset.a;
      if (a === "newgame") return UI.newGame();
      if (a === "score") return UI.showEnd(UI.endData);
      if (a === "undo") return UI.takeBack();
      const emp = (id) => me.team.find((e) => e.uid === +id);
      if (a === "unselect") { UI.selected = null; return UI.render(); }
      if (a === "hire") return UI.finish({ type: "hire", card: UI.selected });
      if (a === "upgrade") return UI.finish({ ...g.upgradeOptions(me, UI.selected)[+b.dataset.k], free: b.dataset.free === "1" });
      if (a === "ship") return UI.finish(g.shipOptions(me, UI.selected)[+b.dataset.k]);
      if (a === "book") return UI.finish({ type: "book", emp: null });
      if (a === "bookb") return UI.finish({ type: "book", emp: emp(b.dataset.e) });
      if (a === "close") {
        const e = emp(b.dataset.e);
        let target = me;
        const cand = g.players.filter((o) => o.tickets && (o === me || g.canCloseOthers(me, e)));
        if (cand.length > 1) target = await UI.chooseOption({ title: T("Close tickets", "Tickets schließen"), text: T("Whose tickets do you close?", "Wessen Tickets schließt du?"), options: cand.map((o) => ({ label: `${esc(o.name)} (${o.tickets} 🎫)`, value: o })), cancelable: true });
        else if (cand.length === 1) target = cand[0];
        if (!target) return;
        return UI.finish({ type: "close", emp: e, target, free: b.dataset.free === "1" });
      }
      if (a === "std") {
        const list = g.players.flatMap((o) => o.contracts.filter((c) => c.tools).map((c) => ({ o, c })));
        const pick = await UI.chooseOption({ title: T("Standardize", "Standardisieren"), text: T("Remove 1 🔧 from which contract? (Pay 1 card, gain 1★.)", "Von welchem Vertrag entfernst du 1 🔧? (Zahle 1 Karte, erhalte 1★.)"), options: list.map((x) => ({ label: `${esc(x.o.name)}: ${esc(N(x.c.c))} ${"🔧".repeat(x.c.tools)}`, value: x })), cancelable: true });
        if (!pick) return;
        return UI.finish({ type: "standardize", emp: g.ready(me, "Standard Dev")[0], contract: pick.c, owner: pick.o });
      }
      if (a === "fix") return UI.finish({ type: "fix", emp: g.ready(me, "Standard Dev")[0] });
      if (a === "tradefair") return UI.finish({ type: "tradefair", emp: emp(b.dataset.e) });
      if (a === "confluence") return UI.finish({ type: "confluence", emp: emp(b.dataset.e) });
      if (a === "qa") {
        const cand = g.qaTargets(me);
        const target = cand.length === 1 ? cand[0] : await UI.chooseOption({ title: T("Test", "Testen"), text: T("Whose pending card or customized contract do you test?", "Wessen ausstehende Karte oder customizten Vertrag testest du?"), options: cand.map((o) => ({ label: `${esc(o.name)} (${o.repo.filter((r) => r.pending).map((r) => esc(N(r.card, "bname"))).concat(o.contracts.filter((c) => c.tools > 0).map((c) => esc(N(c.c)) + " 🔧")).join(", ")})`, value: o })), cancelable: true });
        if (!target) return;
        return UI.finish({ type: "qa", emp: g.qaCard(me), target });
      }
      if (a === "pass") return UI.finish({ type: "pass" });
    },
  };

  // ------------------------------------------------------------ setup screen
  function startGame(n, name, tutorial = false) {
    $("#setup").classList.add("hidden");
    $("#game").classList.remove("hidden");
    let options = { tutorial: true };
    if (!tutorial) {
      options = readOptions();
      try { localStorage.setItem(OPT_KEY, JSON.stringify(options)); } catch (e) { /* private mode */ }
    }
    const g = new Game({ nPlayers: n, humanName: name || T("You", "Du"), ui: UI, options, seed: tutorial ? 2026 : undefined });
    UI.game = g;
    UI.renderCoach();
    g.play().catch((err) => { console.error(err); UI.log(`${T("Error", "Fehler")}: ${esc(err.message)}`, "bad"); });
  }
  function readOptions() {
    const m = $("#opt-motto").value;
    return { exp: $("#opt-exp").checked, objectives: $("#opt-obj").checked, motto: m === "off" ? null : m, booster: $("#opt-hotfix").checked, hotfix2: $("#opt-hotfix2").checked, insolvency: $("#opt-insolv").checked, rolepick: $("#opt-rolepick").checked };
  }
  function initOptions() {
    const X = D.exp;
    const sel = $("#opt-motto");
    sel.innerHTML = `<option value="off">${T("Off", "Aus")}</option><option value="random">${T("Random", "Zufällig")}</option>`
      + X.mottos.map((m) => `<option value="${m.key}">${esc(N(m))} — ${esc(N(m, "rule"))}</option>`).join("")
      + ((D.booster && D.booster.mottos) || []).map((m) => `<option value="${m.key}">${esc(N(m))} (Hotfix) — ${esc(N(m, "rule"))}</option>`).join("");
    let saved = {};
    try { saved = JSON.parse(localStorage.getItem(OPT_KEY) || "{}") || {}; } catch (e) { /* ignore */ }
    $("#opt-exp").checked = !!saved.exp;
    $("#opt-obj").checked = !!saved.objectives;
    $("#opt-hotfix").checked = !!saved.booster;
    $("#opt-hotfix2").checked = !!saved.hotfix2;
    $("#opt-insolv").checked = !!saved.insolvency;
    $("#opt-rolepick").checked = !!saved.rolepick;
    sel.value = saved.motto && [...sel.options].some((o) => o.value === saved.motto) ? saved.motto : "off";
    // 5 players only with the expansion's new cards (the base game's 10 roles / 30 customers are not enough)
    // not "disabled": a disabled button gets no hover, and its tooltip explains why it is off
    const upd5 = () => { const off = !$("#opt-exp").checked; $("#pc5").classList.toggle("off", off); $("#pc5").setAttribute("aria-disabled", off); };
    $("#opt-exp").addEventListener("change", upd5);
    upd5();
    // The options are folded away; the badge on their summary says what is switched on (saved from the last game).
    const badge = () => {
      const o = readOptions();
      const on = [o.exp && T("New cards", "Neue Karten"), o.objectives && T("Target agreements", "Zielvereinbarungen"),
        o.motto && T("Motto", "Jahresmotto"), o.booster && "Hotfix", o.hotfix2 && T("Test Case", "Testfall"), o.insolvency && T("Insolvency", "Insolvenz"), o.rolepick && T("Role choice", "Rollenwahl")].filter(Boolean);
      $("#optbadge").textContent = on.length ? on.join(" · ") : T("base game only", "nur Grundspiel");
      $("#optbadge").classList.toggle("on", on.length > 0);
    };
    document.querySelectorAll("#moreopts input, #moreopts select").forEach((el) => el.addEventListener("change", badge));
    badge();
    // Someone who has started a normal game before sees "Play now" first and the way in for new players below.
    if (Object.keys(saved).length) $("#setup").classList.add("returning");
    // "5 players" while it is off: open the options and point at the switch that allows it
    $("#pc5").addEventListener("click", () => {
      if (!$("#pc5").classList.contains("off")) return;
      $("#moreopts").open = true;
      const ck = $("#ck-exp");
      ck.classList.remove("flash"); void ck.offsetWidth; ck.classList.add("flash");
      ck.scrollIntoView({ block: "center", behavior: "smooth" });
    });
  }
  window.addEventListener("DOMContentLoaded", () => {
    // height of the pinned header (+ tutorial bar) as a CSS variable: the sidebar, the banner and scrolling keep clear of it
    const topbar = $(".topbar");
    new ResizeObserver(() => document.documentElement.style.setProperty("--topbar-h", `${topbar.offsetHeight}px`)).observe(topbar);
    initOptions();
    document.querySelectorAll(".ver").forEach((el) => (el.textContent = D.version));
    $("#pname").placeholder = T("You", "Du");
    document.title = T("Ship It!", "Raus damit!");
    document.querySelectorAll("[data-lang]").forEach((b) => {
      b.classList.toggle("on", b.dataset.lang === window.LANG);
      b.onclick = () => window.setLang(b.dataset.lang);
    });
    document.querySelectorAll("#setup .pc").forEach((b) => (b.onclick = () => { if (!b.classList.contains("off")) startGame(+b.dataset.n, $("#pname").value.trim()); }));
    // Start buttons: the explanation of the active language is the whole button's tooltip.
    document.querySelectorAll("#setup button").forEach((b) => {
      const s = b.querySelector(`.l-${window.LANG === "de" ? "de" : "en"}[data-tip]`);
      if (s) b.dataset.tip = s.dataset.tip;
    });
    $("#tutbtn").onclick =() => startGame(2, $("#pname").value.trim(), true);
    const sp = $("#speed");
    sp.innerHTML = Object.keys(SPEEDS).map((k) => `<option value="${k}" ${k === UI.speed ? "selected" : ""}>${T(k, SPEED_DE[k])}</option>`).join("");
    sp.onchange = () => (UI.speed = sp.value);
    // Feedback links (start page and game header): a new GitHub issue, prefilled with version, language,
    // browser and, during a game, its settings and seed. Built on click, so it shows the current quarter.
    const bugUrl = () => {
      const g = UI.game, o = g ? g.opt : null;
      const env = [`${T("Version", "Version")}: v${D.version}${o && o.booster && D.booster ? `, Hotfix H${D.booster.version}` : ""}${o && o.hotfix2 && D.booster2 ? `, ${T("Test Case", "Testfall")} T${D.booster2.version}` : ""}`,
        `${T("Language", "Sprache")}: ${window.LANG}`, `${T("Browser", "Browser")}: ${navigator.userAgent}`];
      if (g) {
        const on = [o.exp && T("New cards", "Neue Karten"), o.objectives && T("Target agreements", "Zielvereinbarungen"),
          o.motto && `${T("Motto", "Jahresmotto")}: ${o.motto}`, o.booster && "Hotfix", o.hotfix2 && T("Test Case", "Testfall"), o.insolvency && T("Insolvency", "Insolvenz"), o.rolepick && T("Role choice", "Rollenwahl"),
          g.tut && "Tutorial"].filter(Boolean);
        env.push(`${T("Players", "Personen")}: ${g.n}`, `${T("Options", "Optionen")}: ${on.join(", ") || "–"}`,
          `${T("Quarter", "Quartal")}: ${g.q ? `Q${g.q}` : T("setup", "Aufbau")}`, `Seed: ${g.seed}`);
      }
      const body = T(
        "**What is it about?** (bug in the browser game, rules question, idea, card text …)\n\n\n**Details** (for a bug: what happened, what did you expect?)\n\n\n---\n",
        "**Worum geht es?** (Fehler im Browserspiel, Regelfrage, Idee, Kartentext …)\n\n\n**Details** (bei einem Fehler: Was ist passiert, was hättest du erwartet?)\n\n\n---\n")
        + env.map((l) => `- ${l}`).join("\n");
      const q = new URLSearchParams({ title: "[Feedback] ", body });
      return `https://github.com/skriewel/firm-boardgame/issues/new?${q}`;
    };
    document.querySelectorAll("a.bugrep").forEach((a) => {
      a.href = bugUrl();
      a.addEventListener("click", () => (a.href = bugUrl()));
    });
    // Rules use their own overlay so they never replace a pending prompt.
    const ov = $("#rulesov");
    $("#rulesbtn").onclick = () => {
      ov.innerHTML = `<div class="mbox wide">${$("#rulestpl").innerHTML}<div class="opts"><button class="opt primary" id="rclose">${T("Close", "Schließen")}</button></div></div>`;
      UI.openDialog(ov);
      $("#rclose", ov).onclick = () => UI.closeDialog(ov);
      ov.firstElementChild.tabIndex = -1;
      ov.firstElementChild.focus({ preventScroll: true }); // start at the top of the rules; Escape or the close button at the end closes them
    };
    document.addEventListener("keydown", (ev) => { if (ev.key === "Escape" && ov.classList.contains("open")) UI.closeDialog(ov); });
  });
  // One floating tooltip for every [data-tip] (innermost wins, so a symbol's tip beats its card's tip).
  // Hovering a card illustration shows the whole, uncropped picture (with the card's tip text below it, if any).
  const tipEl = document.createElement("div");
  tipEl.id = "tip";
  document.addEventListener("DOMContentLoaded", () => document.body.appendChild(tipEl));
  let tipFor = null;
  document.addEventListener("mouseover", (ev) => {
    const img = ev.target.matches && ev.target.matches('img[src^="art/"]') ? ev.target : null;
    const el = img || (ev.target.closest && ev.target.closest("[data-tip]"));
    if (el === tipFor) return;
    tipFor = el;
    const text = img ? (img.closest("[data-tip]") || {}).dataset?.tip || "" : el && el.dataset.tip;
    if (!el || (!img && !text)) { tipEl.classList.remove("show", "art"); return; }
    if (img) {
      tipEl.innerHTML = `<img src="${img.getAttribute("src")}" alt="">${text ? `<div>${tag(text)}</div>` : ""}`;
      tipEl.classList.add("art");
    } else {
      tipEl.innerHTML = tag(text);  // escaped; [Action]/[Free] become the small black tags
      tipEl.classList.remove("art");
    }
    tipEl.classList.add("show");
    const place = () => {
      const r = el.getBoundingClientRect(), t = tipEl.getBoundingClientRect();
      let x = r.left + r.width / 2 - t.width / 2, y = r.top - t.height - 8;
      if (y < 4) y = r.bottom + 8;
      if (y + t.height > window.innerHeight - 4) y = Math.max(4, window.innerHeight - t.height - 4);
      x = Math.max(4, Math.min(x, window.innerWidth - t.width - 4));
      tipEl.style.left = x + "px";
      tipEl.style.top = y + "px";
    };
    place();
    const big = img && tipEl.querySelector("img");
    if (big && !big.complete) big.onload = () => tipFor === el && place();
  });
  document.addEventListener("scroll", () => { tipFor = null; tipEl.classList.remove("show"); }, true);
  document.addEventListener("click", () => { tipFor = null; tipEl.classList.remove("show"); }, true);
  // Drawn icons (web/icons/*.png, from icons.py) instead of the emoji glyphs: every text node that the game renders
  // is scanned, so all templates, the log, modals and tooltips get them without touching each string.
  const ICON_FILE = {
    "⚡": "sector-electricity", "🔥": "sector-gas", "💧": "sector-water", "♨": "sector-heat", "📡": "sector-telecom",
    "🗺": "tech-gis", "📊": "tech-business-app", "🔌": "tech-interfaces", "📱": "tech-mobile",
    "🎫": "ticket", "★": "victory-point", "🔧": "customizing", "🧬": "data-model-change", "⚙": "ship-cost",
    "💰": "license-fee", "🔁": "maintenance", "✋": "hand", "🏆": "award", "🏅": "award",
  };
  const ICON_SPLIT = new RegExp(`(${Object.keys(ICON_FILE).join("|")})️?`, "u");
  const NO_ICON = new Set(["OPTION", "SELECT", "TEXTAREA", "INPUT", "SCRIPT", "STYLE", "TITLE"]);
  function iconText(node) {
    if (!ICON_SPLIT.test(node.data) || !node.parentNode || NO_ICON.has(node.parentNode.nodeName)) return;
    const frag = document.createDocumentFragment();
    node.data.split(ICON_SPLIT).forEach((part, i) => {
      if (i % 2 === 0) { if (part) frag.appendChild(document.createTextNode(part)); return; }
      const im = document.createElement("img");
      im.className = "ic"; im.src = `icons/${ICON_FILE[part]}.png`; im.alt = part; im.draggable = false;
      frag.appendChild(im);
    });
    node.parentNode.replaceChild(frag, node);
  }
  function iconify(root) {
    if (root.nodeType === 3) return iconText(root);
    if (root.nodeType !== 1 || NO_ICON.has(root.nodeName)) return;
    const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT), nodes = [];
    while (w.nextNode()) nodes.push(w.currentNode);
    nodes.forEach(iconText);
  }
  // Very long card names (one long word such as "Schnittstellenspezialistin") would stick out of the card:
  // shrink their font in small steps until they fit (multi-word names simply wrap).
  const FIT_SEL = ".card .nm, .card .bn, .chip .cn";
  function fitNames() {
    document.querySelectorAll(FIT_SEL).forEach((el) => {
      if (!el.clientWidth) return;
      el.style.fontSize = "";
      let size = parseFloat(getComputedStyle(el).fontSize);
      while (el.scrollWidth > el.clientWidth + 1 && size > 7.5) {
        size -= 0.5;
        el.style.fontSize = size + "px";
      }
    });
  }
  let fitQueued = false;
  const queueFit = () => { if (!fitQueued) { fitQueued = true; requestAnimationFrame(() => { fitQueued = false; fitNames(); }); } };
  document.addEventListener("DOMContentLoaded", () => {
    iconify(document.body);
    new MutationObserver((muts) => {
      muts.forEach((m) => {
        if (m.type === "characterData") iconText(m.target);
        else m.addedNodes.forEach(iconify);
      });
      queueFit();
    }).observe(document.body, { childList: true, subtree: true, characterData: true });
    window.addEventListener("resize", queueFit);
  });
  window.ShipItUI = UI;
})();
