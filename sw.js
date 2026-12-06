const CACHE = 'rijal-al-fajr-c8c87e14d2';
const OFFLINE_URL = './index.html';
const ASSETS = [
  "./",
  "./icon-72.png",
  "./icon-96.png",
  "./icon-128.png",
  "./icon-144.png",
  "./icon-152.png",
  "./icon-192.png",
  "./icon-384.png",
  "./icon-512.png",
  "./favicon.ico",
  "./index.html",
  "./logo.png",
  "./manifest.json"
];
const CDN_ASSETS = [
  "https://cdn.tailwindcss.com/3.4.17",
  "https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js",
  "https://unpkg.com/lucide@0.460.0/dist/umd/lucide.min.js",
  "https://cdn.jsdelivr.net/npm/canvas-confetti@1.9.3/dist/confetti.browser.min.js",
  "https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Inter:wght@400;500;600;700;800&family=Noto+Nastaliq+Urdu:wght@400;600;700&display=swap"
];
const CACHEABLE_CDN_HOSTS = new Set([
  'cdn.tailwindcss.com',
  'cdn.jsdelivr.net',
  'unpkg.com',
  'fonts.googleapis.com',
  'fonts.gstatic.com'
]);

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE).then(async (cache) => {
      await Promise.allSettled(ASSETS.map((url) => cache.add(url)));
      await Promise.allSettled(CDN_ASSETS.map((url) => cache.add(url)));
    }).then(() => self.skipWaiting()).catch(() => {})
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('message', (event) => {
  if (event.data && event.data.type === 'SKIP_WAITING') {
    self.skipWaiting();
  }
});

self.addEventListener('fetch', (event) => {
  if (event.request.method !== 'GET') return;
  const reqUrl = new URL(event.request.url);
  const isSameOrigin = reqUrl.origin === self.location.origin;
  const isCdnAsset = !isSameOrigin && CACHEABLE_CDN_HOSTS.has(reqUrl.hostname);
  if (!isSameOrigin && !isCdnAsset) return;

  if (event.request.mode === 'navigate' && isSameOrigin) {
    event.respondWith(
      caches.match(event.request, { ignoreSearch: true }).then((cached) => {
        const fallbackMatch = cached ? Promise.resolve(cached) : caches.match(OFFLINE_URL);
        return fallbackMatch.then((hit) => {
          const networkFetch = fetch(event.request)
            .then((res) => {
              if (res && res.ok) {
                const copy = res.clone();
                caches.open(CACHE).then((c) => c.put(OFFLINE_URL, copy)).catch(() => {});
              }
              return res;
            })
            .catch(() => hit);
          if (hit) {
            event.waitUntil(networkFetch.catch(() => {}));
            return hit;
          }
          return networkFetch;
        });
      })
    );
    return;
  }

  event.respondWith(
    caches.match(event.request).then((cached) => {
      if (cached) {
        if (isSameOrigin) {
          event.waitUntil(
            fetch(event.request)
              .then((res) => {
                if (res && res.ok) {
                  const copy = res.clone();
                  return caches.open(CACHE).then((c) => c.put(event.request, copy));
                }
              })
              .catch(() => {})
          );
        }
        return cached;
      }
      return fetch(event.request)
        .then((res) => {
          if (res && (res.ok || res.type === 'opaque')) {
            const copy = res.clone();
            caches.open(CACHE).then((c) => c.put(event.request, copy)).catch(() => {});
          }
          return res;
        })
        .catch(() => cached);
    })
  );
});
