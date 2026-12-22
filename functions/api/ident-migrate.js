import { json, SCHEMA } from './_lib.js';
import { keyFrom, dkOf, rlOf, checkOf, utcDay, kvGet } from './_ident.js';

// One-off switch to identifier v1 (issue #53). Run once by the operator during a short maintenance window:
//   curl -X POST -H "x-migrate-token: <MIGRATE_TOKEN>" https://wherebusan.com/api/ident-migrate
// Needs two Cloudflare secrets set beforehand: WB_ID_KEY (long-term) and MIGRATE_TOKEN (only for the window; delete it after).
// The daily MAINT_TOKEN can't run this.
//
// Steps (each one D1 batch = one transaction; kv.ident_step records the last finished step, so a failed run resumes):
//   0 freeze   kv.ident = 'migrating' (all writes answer 503) and a snapshot of every count/value is stored
//   1 votes    copy into votes_v1 with dk('vote', spot, who) -> drop old -> rename
//   2 tags     copy into tags_v1 with dk('tag', pid, who), rl for rows from the last 48 h -> drop old -> rename
//   3 spots    own = dk('own', id, who), rl for the last 48 h -> drop column who
//   4 subs, contacts   rl for the last 48 h -> drop column who
//   5 verify   same snapshot as step 0 -> kv.ident = 'v1' + key check value; otherwise stay 'migrating' and report
// Old rows stored `who` = the per-IP digest that new requests compute in memory, so they get exactly the codes a
// returning visitor gets now. After step 4 that digest is no longer in the live database.

const LOCK_MS = 10 * 60e3, RECENT_MS = 48 * 3600e3;

async function cols(db, t) {
  try { return (await db.prepare(`PRAGMA table_info(${t})`).all()).results.map(r => r.name); } catch { return []; }
}
async function hash(s) {
  const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s));
  return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
}
const all = async (db, q) => { try { return (await db.prepare(q).all()).results; } catch { return []; } };

// Layout-independent picture of the data. Must be identical before and after.
async function snapshot(db) {
  const parts = {
    spots: await all(db, 'SELECT id, type, lat, lng, created, yes, no, ok, photo IS NOT NULL AS ph FROM spots ORDER BY id'),
    votes: await all(db, 'SELECT spot, v, COUNT(*) n FROM votes GROUP BY spot, v ORDER BY spot, v'),
    tags: await all(db, 'SELECT pid, k, v, ts, COUNT(*) n FROM tags GROUP BY pid, k, v, ts ORDER BY pid, k, v, ts'),
    subs: await all(db, 'SELECT email, topic, lang, ts FROM subs ORDER BY email, topic'),
    contacts: await all(db, 'SELECT id, msg, reply, lang, page, created FROM contacts ORDER BY id'),
  };
  const counts = Object.fromEntries(Object.entries(parts).map(([k, v]) => [k, v.length]));
  return { counts, digest: await hash(JSON.stringify(parts)) };
}

const setKv = (db, k, v) => db.prepare('INSERT INTO kv (k, v) VALUES (?, ?) ON CONFLICT(k) DO UPDATE SET v = excluded.v').bind(k, String(v));

export async function migrate(env, now = Date.now()) {
  const db = env.DB, key = await keyFrom(env);
  if (!key) return json({ error: 'key' }, 503);
  await db.prepare('CREATE TABLE IF NOT EXISTS kv (k TEXT PRIMARY KEY, v TEXT)').run();
  if (await kvGet(db, 'ident') === 'v1') return json({ error: 'done' }, 409);
  // one run at a time (a lock older than 10 minutes is taken over: the earlier run died)
  const lock = await db.prepare("INSERT INTO kv (k, v) VALUES ('ident_lock', ?) ON CONFLICT(k) DO UPDATE SET v = excluded.v WHERE CAST(kv.v AS INTEGER) < ?").bind(String(now), now - LOCK_MS).run();
  if (!lock.meta.changes) return json({ error: 'busy' }, 409);
  const unlock = () => db.prepare("DELETE FROM kv WHERE k = 'ident_lock'").run();
  try {
    let step = Number(await kvGet(db, 'ident_step') || -1);
    const recent = ts => ts > now - RECENT_MS;
    const dk = (kind, t, L) => dkOf(key, kind, t, L), rl = (ep, ts, L) => rlOf(key, ep, utcDay(ts), L);

    if (step < 0) {
      const snap = await snapshot(db);
      await db.batch([setKv(db, 'ident', 'migrating'), setKv(db, 'ident_snap', JSON.stringify(snap)), setKv(db, 'ident_step', 0)]);
      step = 0;
    }
    if (step < 1) {
      const c = await cols(db, 'votes'), st = [];
      if (c.includes('who')) {
        await db.batch([db.prepare('DROP TABLE IF EXISTS votes_v1'), db.prepare('CREATE TABLE votes_v1 (spot INTEGER NOT NULL, dk TEXT NOT NULL, v INTEGER NOT NULL, PRIMARY KEY (spot, dk))')]);
        for (const r of await all(db, 'SELECT spot, who, v FROM votes'))
          st.push(db.prepare('INSERT INTO votes_v1 (spot, dk, v) VALUES (?, ?, ?)').bind(r.spot, await dk('vote', r.spot, r.who), r.v));
        st.push(db.prepare('DROP TABLE votes'), db.prepare('ALTER TABLE votes_v1 RENAME TO votes'));
      }
      await db.batch([...st, setKv(db, 'ident_step', 1)]);
      step = 1;
    }
    if (step < 2) {
      const c = await cols(db, 'tags'), st = [];
      if (c.includes('who')) {
        await db.batch([db.prepare('DROP TABLE IF EXISTS tags_v1'), db.prepare('CREATE TABLE tags_v1 (pid TEXT NOT NULL, dk TEXT NOT NULL, k TEXT NOT NULL, v INTEGER NOT NULL, ts INTEGER NOT NULL, rl TEXT, PRIMARY KEY (pid, dk, k))')]);
        for (const r of await all(db, 'SELECT pid, who, k, v, ts FROM tags'))
          st.push(db.prepare('INSERT INTO tags_v1 (pid, dk, k, v, ts, rl) VALUES (?, ?, ?, ?, ?, ?)')
            .bind(r.pid, await dk('tag', r.pid, r.who), r.k, r.v, r.ts, recent(r.ts) ? await rl('tag', r.ts, r.who) : null));
        st.push(db.prepare('DROP INDEX IF EXISTS tags_who'), db.prepare('DROP TABLE tags'), db.prepare('ALTER TABLE tags_v1 RENAME TO tags'));
      }
      await db.batch([...st, setKv(db, 'ident_step', 2)]);
      step = 2;
    }
    if (step < 3) {
      const c = await cols(db, 'spots'), st = [];
      if (c.includes('who')) {
        const add = [];
        if (!c.includes('own')) add.push(db.prepare('ALTER TABLE spots ADD COLUMN own TEXT'));
        if (!c.includes('rl')) add.push(db.prepare('ALTER TABLE spots ADD COLUMN rl TEXT'));
        if (add.length) await db.batch(add);
        for (const r of await all(db, 'SELECT id, who, created FROM spots WHERE who IS NOT NULL'))
          st.push(db.prepare('UPDATE spots SET own = ?, rl = ? WHERE id = ?')
            .bind(await dk('own', r.id, r.who), recent(r.created) ? await rl('spot', r.created, r.who) : null, r.id));
        st.push(db.prepare('DROP INDEX IF EXISTS spots_who'), db.prepare('ALTER TABLE spots DROP COLUMN who'));
      }
      await db.batch([...st, setKv(db, 'ident_step', 3)]);
      step = 3;
    }
    if (step < 4) {
      const st = [];
      for (const [t, tcol, ep] of [['subs', 'ts', 'notify'], ['contacts', 'created', 'contact']]) {
        const c = await cols(db, t);
        if (!c.includes('who')) continue;
        if (!c.includes('rl')) await db.prepare(`ALTER TABLE ${t} ADD COLUMN rl TEXT`).run();
        const idc = t === 'subs' ? 'rowid' : 'id';
        for (const r of await all(db, `SELECT ${idc} AS i, who, ${tcol} AS t FROM ${t} WHERE who IS NOT NULL AND ${tcol} > ${now - RECENT_MS}`))
          st.push(db.prepare(`UPDATE ${t} SET rl = ? WHERE ${idc} = ?`).bind(await rl(ep, r.t, r.who), r.i));
        st.push(db.prepare(`ALTER TABLE ${t} DROP COLUMN who`));
      }
      await db.batch([...st, setKv(db, 'ident_step', 4)]);
      step = 4;
    }
    // tables that never existed get the v1 layout; indexes for the new columns
    await db.batch(SCHEMA.map(q => db.prepare(q)));
    const before = JSON.parse(await kvGet(db, 'ident_snap') || 'null'), after = await snapshot(db);
    if (!before || before.digest !== after.digest) return json({ error: 'mismatch', before: before && before.counts, after: after.counts }, 500);
    await db.batch([setKv(db, 'ident_chk', await checkOf(key)), setKv(db, 'ident', 'v1'), setKv(db, 'ident_step', 5)]);
    return json({ ok: true, counts: after.counts });
  } finally { await unlock(); }
}

export async function onRequestPost({ request, env }) {
  const want = (env.MIGRATE_TOKEN || '').trim(), got = (request.headers.get('x-migrate-token') || '').trim();
  if (want.length < 32 || got !== want) return json({ error: 'auth' }, 403);
  if (new URL(request.url).hostname !== 'wherebusan.com') return json({ error: 'host' }, 403);
  return migrate(env);
}
