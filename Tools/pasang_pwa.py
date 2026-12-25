"""Menjadikan game bisa dipasang di HP dan dimainkan offline. Jalankan sekali."""
import json
import struct
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GAME = ROOT / "Prototype/bus_game.html"


def ikon(n):
    def warna(x, y):
        u, v = x / n, y / n
        if (u - .34) ** 2 + (v - .70) ** 2 < .005 or (u - .66) ** 2 + (v - .70) ** 2 < .005:
            return (17, 17, 17)
        if .24 < v < .40 and any(a < u < a + .12 for a in (.25, .44, .63)):
            return (207, 239, 255)
        if .18 < u < .82 and .18 < v < .68:
            return (245, 179, 1)
        return (20, 22, 26)

    baris = b"".join(b"\x00" + bytes(c for x in range(n) for c in warna(x, y)) for y in range(n))

    def blok(nama, isi):
        return struct.pack(">I", len(isi)) + nama + isi + struct.pack(">I", zlib.crc32(nama + isi))

    (ROOT / f"icon-{n}.png").write_bytes(
        b"\x89PNG\r\n\x1a\n"
        + blok(b"IHDR", struct.pack(">IIBBBBB", n, n, 8, 2, 0, 0, 0))
        + blok(b"IDAT", zlib.compress(baris, 9))
        + blok(b"IEND", b""))


SW = """const CACHE = "nsbs-v1";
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
"""

MANIFEST = {
    "name": "Nusantara Science Bus Simulator",
    "short_name": "Bus Sains",
    "start_url": "Prototype/bus_game.html",
    "scope": "./",
    "display": "standalone",
    "background_color": "#14161a",
    "theme_color": "#14161a",
    "icons": [{"src": f"icon-{n}.png", "sizes": f"{n}x{n}", "type": "image/png"} for n in (192, 512)],
}

html = GAME.read_text(encoding="utf-8")
if "manifest.json" not in html:
    assert "</head>" in html and "</body>" in html, "Struktur bus_game.html tidak dikenali"
    html = html.replace("</head>", '<link rel="manifest" href="../manifest.json">\n</head>', 1)
    daftar = '<script>if ("serviceWorker" in navigator) navigator.serviceWorker.register("../sw.js");</script>\n</body>'
    html = html[::-1].replace("</body>"[::-1], daftar[::-1], 1)[::-1]
    GAME.write_text(html, encoding="utf-8")

ikon(192)
ikon(512)
(ROOT / "sw.js").write_text(SW, encoding="utf-8")
(ROOT / "manifest.json").write_text(json.dumps(MANIFEST, indent=2), encoding="utf-8")
print("Selesai. Lanjutkan dengan git add, commit, push.")
