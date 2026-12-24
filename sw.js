// Wherebusan service worker: app shell + toilet data offline, map tiles straight from the network.
const V = 'wb-v3';  // bumped: drops API answers the old worker kept in its cache
const SHELL = ['/', '/toilets.json', '/vendor/maplibre-gl.js', '/vendor/maplibre-gl.css', '/icons/icon-192.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(V).then(c => c.addAll(SHELL)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== V).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;
  // live data (reports, tags, votes, status) always from the network, never kept in the cache
  if (u.pathname.startsWith('/api/')) return;
  // pages and data: network first so updates show, cache as fallback offline
  if (e.request.mode === 'navigate' || u.pathname === '/toilets.json') {
    e.respondWith(fetch(e.request).then(r => { const c = r.clone(); caches.open(V).then(x => x.put(e.request, c)); return r; })
      .catch(() => caches.match(e.request).then(r => r || caches.match('/'))));
    return;
  }
  e.respondWith(caches.match(e.request).then(r => r || fetch(e.request).then(res => {
    if (res.ok) { const c = res.clone(); caches.open(V).then(x => x.put(e.request, c)); }
    return res;
  })));
});
