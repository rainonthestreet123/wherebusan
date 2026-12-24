import { json, ensure } from './_lib.js';
import { ident } from './_ident.js';

// POST /api/vote {id, v: 1 | -1} -> one vote per visitor per spot; reporters can't vote on their own spot
export async function onRequestPost({ request, env }) {
  const g = await ident(request, env, 'vote', Date.now());
  if (g instanceof Response) return g;
  await ensure(env.DB);
  let b;
  try { b = await request.json(); } catch { return json({ error: 'bad_json' }, 400); }
  const id = Number(b.id), v = b.v === -1 ? -1 : 1;
  if (!Number.isInteger(id)) return json({ error: 'id' }, 400);
  const s = await env.DB.prepare('SELECT own FROM spots WHERE id = ? AND ok = 1').bind(id).first();
  if (!s) return json({ error: 'missing' }, 404);
  // own-spot check uses the 'own' code, the one-vote key uses the 'vote' code (different codes for the same visitor and spot)
  if (s.own && s.own === await g.dk('own', id)) return json({ ok: true, own: true });
  const r = await env.DB.prepare('INSERT OR IGNORE INTO votes (spot, dk, v) VALUES (?, ?, ?)').bind(id, await g.dk('vote', id), v).run();
  if (r.meta.changes) await env.DB.prepare(v > 0 ? 'UPDATE spots SET yes = yes + 1 WHERE id = ?' : 'UPDATE spots SET no = no + 1 WHERE id = ?').bind(id).run();
  return json({ ok: true });
}
