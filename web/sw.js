// Service worker for Ship It! / Raus damit!: makes the browser game installable and playable offline.
// - Code and data (pages, JS, CSS, data.js, manifests): network first, so every deploy shows up at once;
//   the cached copy is the offline fallback (and steps in after 4 s on a very slow connection).
// - Pictures (art, icons, covers): served from the cache, refreshed in the background (stale-while-revalidate).
//   All pictures listed in precache.json (written by export_web_data.py) are loaded ahead, so the installed app shows
//   every card offline; each page load asks for this again and only missing pictures are fetched.
// No version number to bump: nothing here depends on the build.
"use strict";
const CORE = "shipit-core-v1", MEDIA = "shipit-media-v1";
const PRECACHE = ["./", "index.html", "style.css", "i18n.js", "data.js", "engine.js", "tutorial.js", "ui.js", "cards.html",
  "manifest-de.webmanifest", "manifest-en.webmanifest", "img/rocket_de.webp", "img/rocket_en.webp",
  "img/icon-192.png", "img/icon-512.png", "img/favicon-48.png"];

self.addEventListener("install", (ev) => {
  ev.waitUntil(caches.open(CORE).then((c) => c.addAll(PRECACHE)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", (ev) => {
  ev.waitUntil(caches.keys()
    .then((keys) => Promise.all(keys.filter((k) => k.startsWith("shipit-") && k !== CORE && k !== MEDIA).map((k) => caches.delete(k))))
    .then(() => self.clients.claim())
    .then(() => { fillMedia(); }));
});

let filling = null;
function fillMedia() { // fetch every listed picture that is not cached yet (at most one run at a time)
  if (!filling) filling = (async () => {
    const list = await (await fetch("precache.json", { cache: "no-cache" })).json();
    const cache = await caches.open(MEDIA);
    for (const f of list) {
      const req = new Request(f);
      if (!(await cache.match(req))) await cache.add(req).catch(() => {});
    }
  })().catch(() => {}).finally(() => { filling = null; });
  return filling;
}
self.addEventListener("message", (ev) => { if (ev.data === "precache") ev.waitUntil(fillMedia()); });

const isMedia = (url) => /\.(webp|png|jpe?g|svg|gif)$/i.test(url.pathname);

async function networkFirst(req) {
  const cache = await caches.open(CORE);
  const net = fetch(req).then((res) => {
    if (res.ok) cache.put(req, res.clone());
    return res;
  });
  net.catch(() => {}); // a late failure after the cache already answered is fine
  const slow = new Promise((resolve) => setTimeout(resolve, 4000));
  try {
    const res = await Promise.race([net, slow.then(() => cache.match(req, { ignoreSearch: req.mode === "navigate" }))]);
    if (res) return res;
    return await net;
  } catch (e) {
    const hit = await cache.match(req, { ignoreSearch: req.mode === "navigate" });
    if (hit) return hit;
    throw e;
  }
}

async function staleWhileRevalidate(req) {
  const cache = await caches.open(MEDIA);
  const hit = await cache.match(req);
  const net = fetch(req).then((res) => {
    if (res.ok) cache.put(req, res.clone());
    return res;
  }).catch(() => hit);
  return hit || net;
}

self.addEventListener("fetch", (ev) => {
  const req = ev.request;
  const url = new URL(req.url);
  if (req.method !== "GET" || url.origin !== location.origin) return; // GitHub, YouTube etc. go straight to the network
  ev.respondWith(isMedia(url) ? staleWhileRevalidate(req) : networkFirst(req));
});
