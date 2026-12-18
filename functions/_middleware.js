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

// Where a human page view came from, as a category name only (never the full referrer URL).
// AI assistants first: ChatGPT also tags its links with utm_source=chatgpt.com.
const REF = [['chatgpt', /(^|\.)(chatgpt\.com|openai\.com)$/], ['perplexity', /(^|\.)perplexity\.ai$/], ['gemini', /^gemini\.google\.com$/],
  ['copilot', /^copilot\.microsoft\.com$/], ['claude', /(^|\.)claude\.ai$/], ['google', /(^|\.)google\.[a-z.]+$/], ['bing', /(^|\.)bing\.com$/],
  ['naver', /(^|\.)naver\.com$/], ['yahoo', /(^|\.)yahoo\.(co\.jp|com)$/], ['reddit', /(^|\.)reddit\.com$/]];
function ref(request, u) {
  const tag = (u.searchParams.get('utm_source') || '').toLowerCase();
  let host = '';
  try { host = new URL(request.headers.get('referer') || '').hostname.toLowerCase(); } catch (e) { /* none */ }
  if (host === u.hostname) return '';  // moving inside the site
  for (const [name, re] of REF) if (re.test(host) || re.test(tag)) return name;
  return host ? 'other' : '';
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
    if (page && res.status === 200) {
      const h = human(request), cc = request.cf && request.cf.country;
      waitUntil(count(env, h ? p : 'bot:', cc));
      const r = h && ref(request, u);
      if (r) waitUntil(count(env, 'ref:' + r, cc));  // a second row per arrival from outside: 'ref:<category>'
    }
  } catch (e) { /* ignore */ }
  return res;
}
export { count, ref };
