// Counts page views (no cookies, no IP stored): day x path x country, in D1. Assets are skipped; non-human hits are tallied under 'bot:' only.
export const BOT = /bot|crawl|spider|slurp|preview|lighthouse|headless|curl|wget|python|monitor|scan|fetch|http|java|go-|axios|node|okhttp|scrapy|phantom|selenium|puppeteer|playwright/i;
// Datacenter / cloud networks: real tourists don't browse from these.
export const DC = /amazon|aws|google|microsoft|azure|digitalocean|ovh|hetzner|linode|akamai|vultr|oracle|alibaba|tencent|contabo|leaseweb|m247|choopa|cloudflare|datacamp|hostinger|scaleway|ionos|colocrossing|psychz|quadranet|servers|hosting|data ?center|vps/i;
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
// 1) A recognised referrer host decides: exact registrable domain or its subdomain (google.example.com is NOT google).
// 2) Only when there is no referrer at all, an exactly allowed utm_source tag is used (ChatGPT tags its links with
//    utm_source=chatgpt.com and some apps strip the referrer). A real referrer always beats a conflicting tag.
const HOSTS = [
  ['chatgpt', ['chatgpt.com', 'chat.openai.com']], ['perplexity', ['perplexity.ai']], ['gemini', ['gemini.google.com']],
  ['copilot', ['copilot.microsoft.com']], ['claude', ['claude.ai']],
  ['google', ['google.com', 'google.co.kr', 'google.co.jp', 'google.com.tw', 'google.com.hk', 'google.co.uk', 'google.de', 'google.fr']],
  ['bing', ['bing.com']], ['naver', ['naver.com']], ['yahoo', ['yahoo.co.jp', 'yahoo.com']], ['reddit', ['reddit.com']],
];
const TAGS = new Map([['chatgpt.com', 'chatgpt'], ['perplexity', 'perplexity'], ['perplexity.ai', 'perplexity'], ['copilot.com', 'copilot']]);
const under = (host, d) => host === d || host.endsWith('.' + d);
function classify(host) {
  for (const [name, list] of HOSTS) if (list.some(d => under(host, d))) return name;  // order: gemini before google
  return '';
}
function ref(request, u) {
  let host = '';
  try { host = new URL(request.headers.get('referer') || '').hostname.toLowerCase(); } catch (e) { /* none or malformed */ }
  if (host === u.hostname || OLD.has(host)) return '';  // moving inside the site (old hosts redirect here)
  if (host) return classify(host) || 'other';
  return TAGS.get((u.searchParams.get('utm_source') || '').toLowerCase()) || '';
}

async function count(env, path, cc) {
  try {
    await env.DB.prepare('CREATE TABLE IF NOT EXISTS pv (day TEXT NOT NULL, path TEXT NOT NULL, cc TEXT NOT NULL, n INTEGER NOT NULL, PRIMARY KEY (day, path, cc))').run();
    await env.DB.prepare('INSERT INTO pv (day, path, cc, n) VALUES (?, ?, ?, 1) ON CONFLICT(day, path, cc) DO UPDATE SET n = n + 1')
      .bind(new Date().toISOString().slice(0, 10), path.slice(0, 120), cc || '??').run();
  } catch (e) { /* counting never breaks the page */ }
}

// The site moved to its own domain on 2026-12-21. Old production host and www send every path and query, unchanged,
// to the same URL on wherebusan.com with a permanent redirect. Preview hosts (<hash>.wherebusan.pages.dev) are left alone.
export const CANON = 'wherebusan.com';
const OLD = new Set(['wherebusan.pages.dev', 'www.wherebusan.com']);
// App files an already-open old page fetches from its own origin (a cross-origin redirect would fail CORS / PWA rules).
const STAY = new Set(['/sw.js', '/toilets.json', '/manifest.webmanifest']);
// Only GET/HEAD of public files move. Tabs and installed PWAs opened on the old host keep posting to their own
// origin (/api/hit, /api/spots, /api/vote, /api/tags, /api/notify…), and a service worker must be updated from its
// own origin, so /api/*, /sw.js, /toilets.json and the manifest stay served on the old host by the same handlers and the same D1.
export function moved(url, method = 'GET') {
  const u = new URL(url);
  if (!OLD.has(u.hostname)) return null;
  if (method !== 'GET' && method !== 'HEAD') return null;
  if (u.pathname.startsWith('/api/') || STAY.has(u.pathname)) return null;
  return 'https://' + CANON + u.pathname + u.search;
}

export async function onRequest({ request, env, next, waitUntil }) {
  const to = moved(request.url, request.method);
  // Short cache while the move is new, so a mistake can still be rolled back; lengthen after verification.
  if (to) return new Response(null, { status: 301, headers: { location: to, 'cache-control': 'public, max-age=600' } });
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
