import { json, who, ensure } from './_lib.js';

// POST /api/vote {id, v: 1 | -1} -> one vote per visitor per spot; reporters can't vote on their own spot
export async function onRequestPost({ request, env }) {
  await ensure(env.DB);
  let b;
  try { b = await request.json(); } catch { return json({ error: 'bad_json' }, 400); }
  const id = Number(b.id), v = b.v === -1 ? -1 : 1;
  if (!Number.isInteger(id)) return json({ error: 'id' }, 400);
  const { h } = await who(request);
  const s = await env.DB.prepare('SELECT who FROM spots WHERE id = ? AND ok = 1').bind(id).first();
  if (!s) return json({ error: 'missing' }, 404);
  if (s.who === h) return json({ ok: true, own: true });
  const r = await env.DB.prepare('INSERT OR IGNORE INTO votes (spot, who, v) VALUES (?, ?, ?)').bind(id, h, v).run();
  if (r.meta.changes) await env.DB.prepare(v > 0 ? 'UPDATE spots SET yes = yes + 1 WHERE id = ?' : 'UPDATE spots SET no = no + 1 WHERE id = ?').bind(id).run();
  return json({ ok: true });
}
