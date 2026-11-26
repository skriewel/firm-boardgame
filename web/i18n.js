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
  window.setLang = (l) => {
    try { localStorage.setItem("shipit-lang", l); } catch (e) { /* ignore */ }
    const u = new URL(location.href);
    u.searchParams.set("lang", l);
    location.href = u.toString();
  };
})();
