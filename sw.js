const CACHE = "nsbs-v1";
const FILES = [
  "Prototype/bus_game.html",
  "Assets/_NUSANTARA_SCIENCE/Data/Science/QuizQuestions/basic_physics.json"
];
self.addEventListener("install", e => {
  self.skipWaiting();
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)));
});
// ambil dari internet dulu supaya selalu versi terbaru, cache dipakai saat offline
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET") return;
  e.respondWith(fetch(e.request).then(r => {
    if (r.ok) {
      const salinan = r.clone();
      caches.open(CACHE).then(c => c.put(e.request, salinan));
    }
    return r;
  }).catch(() => caches.match(e.request, { ignoreSearch: true })));
});
