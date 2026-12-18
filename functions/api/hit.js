import { count } from '../_middleware.js';
import AFF from './_affmap.js';
import PAGES from './_pages.js';
// Affiliate click beacon: POST /api/hit?a=<host><path>&p=<page path>.
// Only links listed in _affmap.js (generated from the site's own affiliate links) are counted, and the source page
// must be one of the site's real pages (_pages.js, also generated), so made-up values can't pad the report.
// Stored as path "aff:<link>@<page>", e.g. "aff:yesim.tpx.lt/X3bNYSlq@/en/guide/busan-esim/". Unknown pages are stored as "?".
export async function onRequestPost({ request, env, waitUntil }) {
  const q = new URL(request.url).searchParams;
  const a = q.get('a') || '';
  if (!Object.prototype.hasOwnProperty.call(AFF, a)) return new Response(null, { status: 204 });
  const raw = (q.get('p') || '').slice(0, 80);
  const p = PAGES.has(raw) ? raw : '?';
  waitUntil(count(env, 'aff:' + a + '@' + p, request.cf && request.cf.country));
  return new Response(null, { status: 204 });
}
