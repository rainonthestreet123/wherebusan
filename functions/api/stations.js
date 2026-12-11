// Rail and metro stations in Busan from OpenStreetMap (ODbL, © OpenStreetMap contributors).
// Fetched once through Overpass, kept in D1 kv and the edge cache, so the transit tab works without map tiles.
const Q = '[out:json][timeout:25];node["railway"="station"](34.85,128.7,35.45,129.35);out;';
const SERVERS = ['https://overpass-api.de/api/interpreter', 'https://overpass.kumi.systems/api/interpreter'];

async function load(env) {
  await env.DB.prepare('CREATE TABLE IF NOT EXISTS kv (k TEXT PRIMARY KEY, v TEXT)').run();
  const row = await env.DB.prepare("SELECT v FROM kv WHERE k = 'stations'").first();
  if (row && row.v) return row.v;
  for (const u of SERVERS) {
    try {
      const r = await fetch(u, { method: 'POST', body: 'data=' + encodeURIComponent(Q),
        headers: { 'content-type': 'application/x-www-form-urlencoded', 'user-agent': 'wherebusan.pages.dev' } });
      if (!r.ok) continue;
      const d = await r.json(), t = (x, k) => (x.tags && x.tags[k]) || '';
      const list = (d.elements || []).filter(x => t(x, 'name')).map(x => [
        +x.lat.toFixed(5), +x.lon.toFixed(5), t(x, 'name:ko') || t(x, 'name'), t(x, 'name:en'), t(x, 'name:ja'), t(x, 'name:zh-Hant') || t(x, 'name:zh')]);
      if (list.length < 50) continue;
      const v = JSON.stringify(list);
      await env.DB.prepare("INSERT OR REPLACE INTO kv (k, v) VALUES ('stations', ?)").bind(v).run();
      return v;
    } catch (e) { /* try the next server */ }
  }
  return null;
}

export async function onRequestGet({ env, waitUntil }) {
  const cache = caches.default, key = new Request('https://wherebusan.pages.dev/__stations_v1');
  const hit = await cache.match(key);
  if (hit) return hit;
  const v = await load(env);
  if (!v) return new Response('[]', { status: 503, headers: { 'content-type': 'application/json' } });
  const res = new Response(v, { headers: { 'content-type': 'application/json', 'cache-control': 'public, max-age=86400' } });
  waitUntil(cache.put(key, res.clone()));
  return res;
}
