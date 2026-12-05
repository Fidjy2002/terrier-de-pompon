// Service worker du terrier de Pompon : tout le site est mis en cache pour jouer hors ligne.
// VERSION est recalculée par outils/build.py à chaque publication.
const VERSION = "__VERSION__";
const CACHE = "pompon-" + VERSION;
const FICHIERS = __FICHIERS__;

self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FICHIERS)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", e => {
  e.waitUntil(
    caches.keys()
      .then(noms => Promise.all(noms.filter(n => n.startsWith("pompon-") && n !== CACHE).map(n => caches.delete(n))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", e => {
  const req = e.request;
  if (req.method !== "GET" || new URL(req.url).origin !== location.origin) return;
  if (req.mode === "navigate") {
    // Page : le réseau d'abord (pour avoir la dernière version), le cache si hors ligne.
    e.respondWith(
      fetch(req).then(r => {
        const copie = r.clone();
        caches.open(CACHE).then(c => c.put("./", copie));
        return r;
      }).catch(() => caches.match("./", { ignoreSearch: true }))
    );
    return;
  }
  // Polices, icônes… : le cache d'abord.
  e.respondWith(caches.match(req, { ignoreSearch: true }).then(r => r || fetch(req)));
});
