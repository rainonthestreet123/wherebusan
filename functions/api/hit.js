import { count } from '../_middleware.js';
// Affiliate click beacon: POST /api/hit?a=<host><path>, e.g. klook.tpx.lt/zdn3eHQb. Stored as path "aff:<host><path>".
export async function onRequestPost({ request, env, waitUntil }) {
  const a = (new URL(request.url).searchParams.get('a') || '').replace(/[^a-z0-9./_-]/gi, '').slice(0, 80);
  if (a) waitUntil(count(env, 'aff:' + a, request.cf && request.cf.country));
  return new Response(null, { status: 204 });
}
