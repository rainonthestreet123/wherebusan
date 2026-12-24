import { json, ensure } from './_lib.js';
import { ident } from './_ident.js';

// One-tap facts about a place: toilet paper / bidet / cleanliness (1-5) for toilets, recycling for bins.
// One answer per visitor per place per key (changing your mind overwrites it).
const KEYS = { paper: [0, 1], bidet: [0, 1], sep: [0, 1], clean: [1, 5], good: [0, 1], kind: [0, 1], hyg: [0, 1], fmenu: [0, 1], heart: [1, 1] };
const PID = /^[a-z0-9_.-]{2,40}$/;

// GET /api/tags?p=pid1,pid2 -> { pid: { paper:[yes,no], bidet:[yes,no], sep:[yes,no], clean:[sum,n] } }
export async function onRequestGet({ request, env }) {
  const ps = (new URL(request.url).searchParams.get('p') || '').split(',').filter(p => PID.test(p)).slice(0, 20);
  if (!ps.length) return json({});
  const q = `SELECT pid, k, SUM(CASE WHEN v>0 THEN 1 ELSE 0 END) y, SUM(CASE WHEN v=0 THEN 1 ELSE 0 END) n, SUM(v) s, COUNT(*) c FROM tags WHERE pid IN (${ps.map(() => '?').join(',')}) GROUP BY pid, k`;
  let results;
  try { ({ results } = await env.DB.prepare(q).bind(...ps).all()); } catch (e) { return /no such table/.test(String(e && e.message)) ? json({}) : json({ error: 'db' }, 503); }
  const out = {};
  for (const r of results) {
    const o = (out[r.pid] ||= {});
    o[r.k] = r.k === 'clean' ? [r.s, r.c] : [r.y, r.n];
  }
  return json(out);
}

// POST /api/tags { p, paper?, bidet?, sep?, clean? }
export async function onRequestPost({ request, env }) {
  const now = Date.now();
  const g = await ident(request, env, 'tag', now);
  if (g instanceof Response) return g;
  await ensure(env.DB);
  let b;
  try { b = await request.json(); } catch { return json({ error: 'bad_json' }, 400); }
  if (!PID.test(b.p || '')) return json({ error: 'pid' }, 400);
  const since = now - 864e5, dk = await g.dk('tag', b.p);
  // limit: 80 answers (rows) per visitor in 24 h, as before; changing an answer rewrites the same row
  const used = await env.DB.prepare('SELECT COUNT(*) c FROM tags WHERE rl IN (?, ?) AND ts > ?').bind(...g.rlBoth, since).first();
  if (used.c >= 80) return json({ error: 'limit' }, 429);
  const st = [];
  for (const [k, [lo, hi]] of Object.entries(KEYS)) {
    const v = b[k];
    if (Number.isInteger(v) && v >= lo && v <= hi)
      st.push(env.DB.prepare('INSERT OR REPLACE INTO tags (pid, dk, k, v, ts, rl) VALUES (?, ?, ?, ?, ?, ?)').bind(b.p, dk, k, v, now, g.rlNow));
  }
  if (!st.length) return json({ error: 'empty' }, 400);
  await env.DB.batch(st);
  return json({ ok: true });
}
