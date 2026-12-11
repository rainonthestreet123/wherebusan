import { count } from '../_middleware.js';
// Affiliate click beacon: POST /api/hit?a=<host>. Stored as path "aff:<host>".
export async function onRequestPost({ request, env, waitUntil }) {
  const a = (new URL(request.url).searchParams.get('a') || '').toLowerCase().replace(/[^a-z0-9.-]/g, '').slice(0, 60);
  if (a) waitUntil(count(env, 'aff:' + a, request.cf && request.cf.country));
  return new Response(null, { status: 204 });
}
