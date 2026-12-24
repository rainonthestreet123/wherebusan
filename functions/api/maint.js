import { json } from './_lib.js';
import { kvGet } from './_ident.js';
import { HIDDEN } from './spots.js';

// Daily clean-up, called by .github/workflows/maint.yml:
//   POST /api/maint with header x-maint-token: <MAINT_TOKEN>   (Cloudflare secret + GitHub secret, set by the operator)
// - abuse-limit codes (rl) older than 48 hours -> NULL   (runs daily, so a code lives 48 to about 72 hours)
// - report photos older than 90 days -> NULL
// - half-written reports (ok = -9) older than a day -> deleted
// Answers with row counts only. Skipped while the identifier migration runs. Only on the production host.
export async function maint(env, now = Date.now()) {
  const db = env.DB, st = await kvGet(db, 'ident');
  if (st === 'migrating') return json({ skipped: 'migrating' }, 409);
  const out = {};
  // every statement carries the guard, so a migration starting mid-run makes the rest no-ops
  const G = " AND NOT EXISTS (SELECT 1 FROM kv WHERE k = 'ident' AND v = 'migrating')";
  const run = async (name, q, ...a) => { try { out[name] = (await db.prepare(q + G).bind(...a).run()).meta.changes; } catch { out[name] = null; } };
  await run('photos', 'UPDATE spots SET photo = NULL WHERE photo IS NOT NULL AND created < ?', now - 90 * 864e5);
  if (st === 'v1') {
    const old = now - 48 * 3600e3;
    await run('spots_rl', 'UPDATE spots SET rl = NULL WHERE rl IS NOT NULL AND created < ?', old);
    await run('tags_rl', 'UPDATE tags SET rl = NULL WHERE rl IS NOT NULL AND ts < ?', old);
    await run('subs_rl', 'UPDATE subs SET rl = NULL WHERE rl IS NOT NULL AND ts < ?', old);
    await run('contacts_rl', 'UPDATE contacts SET rl = NULL WHERE rl IS NOT NULL AND created < ?', old);
    await run('orphans', 'DELETE FROM spots WHERE ok = ? AND created < ?', HIDDEN, now - 864e5);
  }
  const failed = Object.values(out).some(v => v === null);
  return json({ ident: st || 'none', ...out }, failed ? 500 : 200);
}

// GET /api/maint -> only whether identifier v1 is on (no data), so the workflow can fail loudly when the token is missing.
export async function onRequestGet({ env }) {
  return json({ ident: (await kvGet(env.DB, 'ident')) === 'v1' ? 'v1' : 'off' });
}

export async function onRequestPost({ request, env }) {
  const want = (env.MAINT_TOKEN || '').trim(), got = (request.headers.get('x-maint-token') || '').trim();
  if (want.length < 32 || got !== want) return json({ error: 'auth' }, 403);
  if (new URL(request.url).hostname !== 'wherebusan.com') return json({ error: 'host' }, 403);
  return maint(env);
}
