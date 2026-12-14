// Counts page views (no cookies, no IP stored): day x path x country, in D1. Assets are skipped; non-human hits are tallied under 'bot:' only.
const BOT = /bot|crawl|spider|slurp|preview|lighthouse|headless|curl|wget|python|monitor|scan|fetch|http|java|go-|axios|node|okhttp|scrapy|phantom|selenium|puppeteer|playwright/i;
// Datacenter / cloud networks: real tourists don't browse from these.
const DC = /amazon|aws|google|microsoft|azure|digitalocean|ovh|hetzner|linode|akamai|vultr|oracle|alibaba|tencent|contabo|leaseweb|m247|choopa|cloudflare|datacamp|hostinger|scaleway|ionos|colocrossing|psychz|quadranet|servers|hosting|data ?center|vps/i;
// A real browser navigation sends these; most scripts and scanners don't.
function human(request) {
  const h = request.headers, cf = request.cf || {};
  if (BOT.test(h.get('user-agent') || '')) return false;
  if (!h.get('accept-language')) return false;
  if ((h.get('sec-fetch-mode') || 'navigate') !== 'navigate') return false;
  if (!/text\/html/.test(h.get('accept') || '')) return false;
  if (DC.test(cf.asOrganization || '')) return false;
  return true;
}

async function count(env, path, cc) {
  try {
    await env.DB.prepare('CREATE TABLE IF NOT EXISTS pv (day TEXT NOT NULL, path TEXT NOT NULL, cc TEXT NOT NULL, n INTEGER NOT NULL, PRIMARY KEY (day, path, cc))').run();
    await env.DB.prepare('INSERT INTO pv (day, path, cc, n) VALUES (?, ?, ?, 1) ON CONFLICT(day, path, cc) DO UPDATE SET n = n + 1')
      .bind(new Date().toISOString().slice(0, 10), path.slice(0, 120), cc || '??').run();
  } catch (e) { /* counting never breaks the page */ }
}

export async function onRequest({ request, env, next, waitUntil }) {
  const res = await next();
  try {
    const u = new URL(request.url), p = u.pathname;
    const page = request.method === 'GET' && !p.startsWith('/api/') && (p.endsWith('/') || p.endsWith('.html'));
    if (page && res.status === 200) waitUntil(count(env, human(request) ? p : 'bot:', request.cf && request.cf.country));
  } catch (e) { /* ignore */ }
  return res;
}
export { count };
