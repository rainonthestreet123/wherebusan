import { count, BOT, DC } from '../_middleware.js';
import AFF from './_affmap.js';
import PAGES from './_pages.js';
// Affiliate click beacon: POST /api/hit?a=<host><path>&p=<page path>.
// Only links listed in _affmap.js (generated from the site's own affiliate links) are counted, and the source page
// must be one of the site's real pages (_pages.js, also generated), so made-up values can't pad the report.
// Also POST /api/hit?seen=1&p=<page> (real view, stored as "js:<page>").
// Stored as path "aff:<link>@<page>", e.g. "aff:yesim.tpx.lt/X3bNYSlq@/en/guide/busan-esim/". Unknown pages are stored as "?".
export async function onRequestPost({ request, env, waitUntil }) {
  const q = new URL(request.url).searchParams;
  if (q.get('seen') === '1') {  // page stayed visible 2 s with scripts on (see index.src.html): stored as "js:<page>"
    const sp = (q.get('p') || '').slice(0, 80);
    // script-running crawlers (Googlebot's renderer, headless browsers) can pass the 2 s wait: same UA and
    // datacenter checks as the server-side page count
    const bot = BOT.test(request.headers.get('user-agent') || '') || DC.test((request.cf && request.cf.asOrganization) || '');
    if (!bot && PAGES.has(sp)) waitUntil(count(env, 'js:' + sp, request.cf && request.cf.country));
    return new Response(null, { status: 204 });
  }
  const a = q.get('a') || '';
  if (!Object.prototype.hasOwnProperty.call(AFF, a)) return new Response(null, { status: 204 });
  const raw = (q.get('p') || '').slice(0, 80);
  const p = PAGES.has(raw) ? raw : '?';
  waitUntil(count(env, 'aff:' + a + '@' + p, request.cf && request.cf.country));
  return new Response(null, { status: 204 });
}
