// Counts page views (no cookies, no IP stored): day x path x country, in D1. Bots and assets are skipped.
const BOT = /bot|crawl|spider|slurp|preview|lighthouse|headless|curl|wget|python|monitor/i;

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
    if (page && res.status === 200 && !BOT.test(request.headers.get('user-agent') || '')) waitUntil(count(env, p, request.cf && request.cf.country));
  } catch (e) { /* ignore */ }
  return res;
}
export { count };
