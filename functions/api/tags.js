import { json, who } from './_lib.js';

// One-tap facts about a place: toilet paper / bidet / cleanliness (1-5) for toilets, recycling for bins.
// One answer per visitor per place per key (changing your mind overwrites it).
const KEYS = { paper: [0, 1], bidet: [0, 1], sep: [0, 1], clean: [1, 5], good: [0, 1], kind: [0, 1], hyg: [0, 1], fmenu: [0, 1], heart: [1, 1] };
const PID = /^[a-z0-9_.-]{2,40}$/;

async function ensureTags(db) {
  await db.batch([
    db.prepare('CREATE TABLE IF NOT EXISTS tags (pid TEXT NOT NULL, who TEXT NOT NULL, k TEXT NOT NULL, v INTEGER NOT NULL, ts INTEGER NOT NULL, PRIMARY KEY (pid, who, k))'),
    db.prepare('CREATE INDEX IF NOT EXISTS tags_who ON tags (who, ts)'),
  ]);
}

// GET /api/tags?p=pid1,pid2 -> { pid: { paper:[yes,no], bidet:[yes,no], sep:[yes,no], clean:[sum,n] } }
export async function onRequestGet({ request, env }) {
  await ensureTags(env.DB);
  const ps = (new URL(request.url).searchParams.get('p') || '').split(',').filter(p => PID.test(p)).slice(0, 20);
  if (!ps.length) return json({});
  const q = `SELECT pid, k, SUM(CASE WHEN v>0 THEN 1 ELSE 0 END) y, SUM(CASE WHEN v=0 THEN 1 ELSE 0 END) n, SUM(v) s, COUNT(*) c FROM tags WHERE pid IN (${ps.map(() => '?').join(',')}) GROUP BY pid, k`;
  const { results } = await env.DB.prepare(q).bind(...ps).all();
  const out = {};
  for (const r of results) {
    const o = (out[r.pid] ||= {});
    o[r.k] = r.k === 'clean' ? [r.s, r.c] : [r.y, r.n];
  }
  return json(out);
}

// POST /api/tags { p, paper?, bidet?, sep?, clean? }
export async function onRequestPost({ request, env }) {
  await ensureTags(env.DB);
  let b;
  try { b = await request.json(); } catch { return json({ error: 'bad_json' }, 400); }
  if (!PID.test(b.p || '')) return json({ error: 'pid' }, 400);
  const { h } = await who(request);
  const since = Date.now() - 864e5;
  const used = await env.DB.prepare('SELECT COUNT(*) c FROM tags WHERE who = ? AND ts > ?').bind(h, since).first();
  if (used.c >= 80) return json({ error: 'limit' }, 429);
  const st = [];
  for (const [k, [lo, hi]] of Object.entries(KEYS)) {
    const v = b[k];
    if (Number.isInteger(v) && v >= lo && v <= hi)
      st.push(env.DB.prepare('INSERT OR REPLACE INTO tags (pid, who, k, v, ts) VALUES (?, ?, ?, ?, ?)').bind(b.p, h, k, v, Date.now()));
  }
  if (!st.length) return json({ error: 'empty' }, 400);
  await env.DB.batch(st);
  return json({ ok: true });
}
