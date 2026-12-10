// Language switch for Ship It! / Raus damit!  —  English or German.
// Order: ?lang=de|en in the URL, then the last choice (localStorage), then the browser language.
"use strict";
(function () {
  let lang = new URLSearchParams(location.search).get("lang");
  try { if (!lang) lang = localStorage.getItem("shipit-lang"); } catch (e) { /* private mode */ }
  if (!lang) lang = (navigator.language || "en").toLowerCase().startsWith("de") ? "de" : "en";
  lang = lang === "de" ? "de" : "en";
  window.LANG = lang;
  document.documentElement.lang = lang;
  // installable web app: one manifest per language (name and start page), plus offline support via the service worker
  const mf = document.createElement("link");
  mf.rel = "manifest";
  mf.href = `manifest-${lang}.webmanifest`;
  document.head.appendChild(mf);
  if ("serviceWorker" in navigator && location.protocol !== "file:")
    window.addEventListener("load", () => {
      navigator.serviceWorker.register("sw.js").catch(() => { /* still playable online */ });
      navigator.serviceWorker.ready.then((r) => r.active && r.active.postMessage("precache")); // all card pictures for offline play
    });
  window.setLang = (l) => {
    try { localStorage.setItem("shipit-lang", l); } catch (e) { /* ignore */ }
    const u = new URL(location.href);
    u.searchParams.set("lang", l);
    location.href = u.toString();
  };
})();
