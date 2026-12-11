// Rail and metro stations in Busan from OpenStreetMap (ODbL, © OpenStreetMap contributors).
// Fetched once through Overpass, kept in D1 kv and the edge cache, so the transit tab works without map tiles.
const Q = '[out:json][timeout:25];node["railway"="station"](34.85,128.7,35.45,129.35);out;';
const SERVERS = ['https://overpass.private.coffee/api/interpreter', 'https://maps.mail.ru/osm/tools/overpass/api/interpreter',
  'https://overpass.kumi.systems/api/interpreter', 'https://overpass-api.de/api/interpreter'];

async function load(env, log) {
  await env.DB.prepare('CREATE TABLE IF NOT EXISTS kv (k TEXT PRIMARY KEY, v TEXT)').run();
  const row = await env.DB.prepare("SELECT v FROM kv WHERE k = 'stations'").first();
  if (row && row.v) return row.v;
  for (const u of SERVERS) {
    try {
      const r = await fetch(u + '?data=' + encodeURIComponent(Q), { headers: { 'user-agent': 'wherebusan.pages.dev (contact page)', accept: 'application/json' } });
      if (!r.ok) { log.push(u + ' ' + r.status); continue; }
      const txt = await r.text();
      if (txt[0] !== '{') { log.push(u + ' ' + txt.slice(0, 160).replace(/\s+/g, ' ')); continue; }
      const d = JSON.parse(txt), t = (x, k) => (x.tags && x.tags[k]) || '';
      const list = (d.elements || []).filter(x => t(x, 'name')).map(x => [
        +x.lat.toFixed(5), +x.lon.toFixed(5), t(x, 'name:ko') || t(x, 'name'), t(x, 'name:en'), t(x, 'name:ja'), t(x, 'name:zh-Hant') || t(x, 'name:zh')]);
      if (list.length < 50) { log.push(u + ' n=' + list.length); continue; }
      const v = JSON.stringify(list);
      await env.DB.prepare("INSERT OR REPLACE INTO kv (k, v) VALUES ('stations', ?)").bind(v).run();
      return v;
    } catch (e) { log.push(u + ' ' + String(e).slice(0, 120)); }
  }
  return null;
}

export async function onRequestGet({ env, waitUntil }) {
  const cache = caches.default, key = new Request('https://wherebusan.pages.dev/__stations_v1');
  const hit = await cache.match(key);
  if (hit) return hit;
  const log = [], v = await load(env, log);
  if (!v) return new Response(JSON.stringify({ err: log }), { status: 503, headers: { 'content-type': 'application/json' } });
  const res = new Response(v, { headers: { 'content-type': 'application/json', 'cache-control': 'public, max-age=86400' } });
  waitUntil(cache.put(key, res.clone()));
  return res;
}
