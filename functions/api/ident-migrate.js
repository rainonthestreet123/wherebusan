import { json, SCHEMA } from './_lib.js';
import { keyFrom, dkOf, rlOf, checkOf, utcDay } from './_ident.js';

// One-off switch to identifier v1 (issue #53). Run by the operator during a short maintenance window:
//   curl -X POST -H "x-migrate-token: <MIGRATE_TOKEN>" https://wherebusan.com/api/ident-migrate
// Needs Cloudflare secrets WB_ID_KEY (long-term) and MIGRATE_TOKEN (only for the window; delete it after). MAINT_TOKEN can't run it.
//
// Safety rules (from the review of PR #57):
// - Read errors on a table that exists stop the run. Only a table that is really absent (sqlite_master) counts as empty.
// - Nothing is dropped until its replacement has been written and checked against the original row by row.
// - The key is fixed when the run starts (its check value is stored); a resume with any other key changes nothing.
// - One run at a time: a lock with a random owner token, never taken over automatically. Every batch that changes data
//   starts with a fence that aborts the batch unless this run still owns the lock and the step is the one it expects.
//   A lock left by a dead run is cleared only by the operator (x-migrate-unlock: 1) after checking it really ended.
//
// Steps (kv.ident_step = last finished step):
//   0 freeze   kv.ident = 'migrating' first (writes answer 503), then a snapshot of every value
//   1 votes    votes_v1 with dk('vote') -> check -> swap   2 tags   same, plus rl for the last 48 h
//   3 spots    own = dk('own'), rl -> check -> drop column who   4 subs, contacts   rl -> check -> drop who
//   5 verify   schema, codes and the same snapshot -> kv.ident = 'v1'

const RECENT_MS = 48 * 3600e3, HEX32 = /^[0-9a-f]{32}$/;
const TABLES = ['spots', 'votes', 'tags', 'subs', 'contacts'];

const hashHex = async bytes => [...new Uint8Array(await crypto.subtle.digest('SHA-256', bytes))].map(x => x.toString(16).padStart(2, '0')).join('');
const hashStr = s => hashHex(new TextEncoder().encode(s));

export async function migrate(env, now = Date.now(), opts = {}) {
  const db = env.DB, key = await keyFrom(env);
  if (!key) return json({ error: 'key' }, 503);
  const chk = await checkOf(key);
  await db.batch([db.prepare('CREATE TABLE IF NOT EXISTS kv (k TEXT PRIMARY KEY, v TEXT)'), db.prepare('CREATE TABLE IF NOT EXISTS ident_fence (x INTEGER NOT NULL CHECK (x = 1))')]);
  if (opts.unlock) { await db.prepare("DELETE FROM kv WHERE k = 'ident_lock'").run(); return json({ unlocked: true }); }

  const owner = [...crypto.getRandomValues(new Uint8Array(16))].map(b => b.toString(16).padStart(2, '0')).join('');
  const got = await db.prepare("INSERT OR IGNORE INTO kv (k, v) VALUES ('ident_lock', ?)").bind(owner).run();
  if (!got.meta.changes) return json({ error: 'busy' }, 409);
  const release = () => db.prepare("DELETE FROM kv WHERE k = 'ident_lock' AND v = ?").bind(owner).run();
  // strict read: an error here is a real error, never "no value"
  const kvGet = async (_db, k) => { const r = await db.prepare('SELECT v FROM kv WHERE k = ?').bind(k).first(); return r ? r.v : null; };
  try {
    // re-read everything after taking the lock
    if (await kvGet(db, 'ident') === 'v1') return json({ error: 'done' }, 409);
    const keyChk = await kvGet(db, 'ident_key');
    if (keyChk && keyChk !== chk) return json({ error: 'key_changed' }, 503);
    let step = Number(await kvGet(db, 'ident_step') ?? -1);

    const exists = async t => !!(await db.prepare("SELECT 1 AS x FROM sqlite_master WHERE type = 'table' AND name = ?").bind(t).first());
    const cols = async t => (await exists(t)) ? (await db.prepare(`PRAGMA table_info(${t})`).all()).results.map(r => r.name) : [];
    const rows = async (t, q) => (await exists(t)) ? (await db.prepare(q).all()).results : [];
    // fence: aborts the whole batch (CHECK fails) unless we still own the lock and the step is as expected
    const fence = from => [
      db.prepare("INSERT INTO ident_fence (x) SELECT 0 WHERE NOT EXISTS (SELECT 1 FROM kv WHERE k = 'ident_lock' AND v = ?)").bind(owner),
      db.prepare("INSERT INTO ident_fence (x) SELECT 0 WHERE COALESCE((SELECT v FROM kv WHERE k = 'ident_step'), '-1') <> ?").bind(String(from)),
    ];
    const setKv = (k, v) => db.prepare('INSERT INTO kv (k, v) VALUES (?, ?) ON CONFLICT(k) DO UPDATE SET v = excluded.v').bind(k, String(v));
    const done = (from, list) => db.batch([...fence(from), ...list, setKv('ident_step', from + 1)]);
    const recent = ts => ts > now - RECENT_MS;
    const dk = (kind, t, L) => dkOf(key, kind, t, L), rl = (ep, ts, L) => rlOf(key, ep, utcDay(ts), L);
    const fail = (error, detail) => json({ error, ...detail }, 500);

    // Layout-independent picture: every column the switch must not change, photos by content hash.
    async function snapshot() {
      const spots = [];
      for (const r of await rows('spots', 'SELECT id, type, lat, lng, created, yes, no, ok, photo FROM spots ORDER BY id'))
        spots.push([r.id, r.type, r.lat, r.lng, r.created, r.yes, r.no, r.ok, r.photo ? await hashHex(new Uint8Array(r.photo)) : null]);
      const parts = {
        spots,
        votes: await rows('votes', 'SELECT spot, v, COUNT(*) n FROM votes GROUP BY spot, v ORDER BY spot, v'),
        tags: await rows('tags', 'SELECT pid, k, v, ts, COUNT(*) n FROM tags GROUP BY pid, k, v, ts ORDER BY pid, k, v, ts'),
        subs: await rows('subs', 'SELECT email, topic, lang, ts FROM subs ORDER BY email, topic'),
        contacts: await rows('contacts', 'SELECT id, msg, reply, lang, page, created FROM contacts ORDER BY id'),
      };
      // counts are rows of each part: spots/subs/contacts = rows, votes = (spot, v) groups, tags = (pid, k, v, ts) groups
      return { counts: Object.fromEntries(Object.entries(parts).map(([k, v]) => [k, v.length])), digest: await hashStr(JSON.stringify(parts)) };
    }

    if (step < 0) {
      await db.batch([...fence(-1), setKv('ident', 'migrating'), setKv('ident_key', chk)]);
      const snap = await snapshot();
      const withWho = (await cols('spots')).includes('who') ? (await db.prepare('SELECT COUNT(*) c FROM spots WHERE who IS NOT NULL').first('c')) : 0;
      await done(-1, [setKv('ident_snap', JSON.stringify({ ...snap, withWho }))]);
      step = 0;
    }
    if (step < 1) {
      const list = [];
      if ((await cols('votes')).includes('who')) {
        const src = await rows('votes', 'SELECT spot, who, v FROM votes ORDER BY spot, who');
        await db.batch([...fence(0), db.prepare('DROP TABLE IF EXISTS votes_v1'), db.prepare('CREATE TABLE votes_v1 (spot INTEGER NOT NULL, dk TEXT NOT NULL, v INTEGER NOT NULL, PRIMARY KEY (spot, dk))'),
          ...await Promise.all(src.map(async r => db.prepare('INSERT INTO votes_v1 (spot, dk, v) VALUES (?, ?, ?)').bind(r.spot, await dk('vote', r.spot, r.who), r.v)))]);
        const want = new Map(); for (const r of src) want.set(r.spot + '|' + await dk('vote', r.spot, r.who), r.v);
        const have = (await db.prepare('SELECT spot, dk, v FROM votes_v1').all()).results;
        if (have.length !== src.length || have.some(r => want.get(r.spot + '|' + r.dk) !== r.v)) return fail('votes_check', { src: src.length, copy: have.length });
        list.push(db.prepare('DROP TABLE votes'), db.prepare('ALTER TABLE votes_v1 RENAME TO votes'));
      }
      await done(0, list); step = 1;
    }
    if (step < 2) {
      const list = [];
      if ((await cols('tags')).includes('who')) {
        const src = await rows('tags', 'SELECT pid, who, k, v, ts FROM tags ORDER BY pid, who, k');
        const conv = await Promise.all(src.map(async r => [r.pid, await dk('tag', r.pid, r.who), r.k, r.v, r.ts, recent(r.ts) ? await rl('tag', r.ts, r.who) : null]));
        await db.batch([...fence(1), db.prepare('DROP TABLE IF EXISTS tags_v1'), db.prepare('CREATE TABLE tags_v1 (pid TEXT NOT NULL, dk TEXT NOT NULL, k TEXT NOT NULL, v INTEGER NOT NULL, ts INTEGER NOT NULL, rl TEXT, PRIMARY KEY (pid, dk, k))'),
          ...conv.map(c => db.prepare('INSERT INTO tags_v1 (pid, dk, k, v, ts, rl) VALUES (?, ?, ?, ?, ?, ?)').bind(...c))]);
        const want = new Map(conv.map(c => [c[0] + '|' + c[1] + '|' + c[2], JSON.stringify([c[3], c[4], c[5]])]));
        const have = (await db.prepare('SELECT pid, dk, k, v, ts, rl FROM tags_v1').all()).results;
        if (have.length !== src.length || have.some(r => want.get(r.pid + '|' + r.dk + '|' + r.k) !== JSON.stringify([r.v, r.ts, r.rl]))) return fail('tags_check', { src: src.length, copy: have.length });
        list.push(db.prepare('DROP INDEX IF EXISTS tags_who'), db.prepare('DROP TABLE tags'), db.prepare('ALTER TABLE tags_v1 RENAME TO tags'));
      }
      await done(1, list); step = 2;
    }
    if (step < 3) {
      const list = [], c = await cols('spots');
      if (c.includes('who')) {
        const add = [];
        if (!c.includes('own')) add.push(db.prepare('ALTER TABLE spots ADD COLUMN own TEXT'));
        if (!c.includes('rl')) add.push(db.prepare('ALTER TABLE spots ADD COLUMN rl TEXT'));
        if (add.length) await db.batch([...fence(2), ...add]);
        const src = await rows('spots', 'SELECT id, who, created FROM spots WHERE who IS NOT NULL');
        const conv = await Promise.all(src.map(async r => [await dk('own', r.id, r.who), recent(r.created) ? await rl('spot', r.created, r.who) : null, r.id]));
        await db.batch([...fence(2), ...conv.map(x => db.prepare('UPDATE spots SET own = ?, rl = ? WHERE id = ?').bind(...x))]);
        const want = new Map(conv.map(x => [x[2], JSON.stringify([x[0], x[1]])]));
        const have = (await db.prepare('SELECT id, own, rl FROM spots WHERE who IS NOT NULL').all()).results;
        if (have.length !== src.length || have.some(r => want.get(r.id) !== JSON.stringify([r.own, r.rl]))) return fail('spots_check', { src: src.length });
        list.push(db.prepare('DROP INDEX IF EXISTS spots_who'), db.prepare('ALTER TABLE spots DROP COLUMN who'));
      }
      await done(2, list); step = 3;
    }
    if (step < 4) {
      const list = [];
      for (const [t, tc, ep, idc] of [['subs', 'ts', 'notify', 'rowid'], ['contacts', 'created', 'contact', 'id']]) {
        const c = await cols(t);
        if (!c.includes('who')) continue;
        if (!c.includes('rl')) await db.batch([...fence(3), db.prepare(`ALTER TABLE ${t} ADD COLUMN rl TEXT`)]);
        const src = await rows(t, `SELECT ${idc} AS i, who, ${tc} AS t FROM ${t} WHERE who IS NOT NULL`);
        const conv = await Promise.all(src.map(async r => [recent(r.t) ? await rl(ep, r.t, r.who) : null, r.i]));
        await db.batch([...fence(3), ...conv.map(x => db.prepare(`UPDATE ${t} SET rl = ? WHERE ${idc} = ?`).bind(...x))]);
        const want = new Map(conv.map(x => [x[1], x[0]]));
        const have = (await db.prepare(`SELECT ${idc} AS i, rl FROM ${t} WHERE who IS NOT NULL`).all()).results;
        if (have.length !== src.length || have.some(r => want.get(r.i) !== r.rl)) return fail(t + '_check', { src: src.length });
        list.push(db.prepare(`ALTER TABLE ${t} DROP COLUMN who`));
      }
      await done(3, list); step = 4;
    }
    if (step < 5) {
      await db.batch([...fence(4), ...SCHEMA.map(q => db.prepare(q))]); // absent tables in the v1 layout, new indexes
      const snapRaw = await kvGet(db, 'ident_snap'), before = snapRaw && JSON.parse(snapRaw), after = await snapshot();
      if (!before || before.digest !== after.digest) return fail('mismatch', { before: before && before.counts, after: after.counts });
      const want = { spots: ['own', 'rl'], votes: ['dk'], tags: ['dk', 'rl'], subs: ['rl'], contacts: ['rl'] };
      for (const t of TABLES) { const c = await cols(t); if (c.includes('who') || want[t].some(x => !c.includes(x))) return fail('schema', { table: t }); }
      const idx = (await db.prepare("SELECT name FROM sqlite_master WHERE type = 'index'").all()).results.map(r => r.name);
      if (!['spots_rl', 'tags_rl'].every(n => idx.includes(n)) || idx.some(n => /_who$/.test(n))) return fail('indexes');
      // one query per column: D1 caps the number of terms in a compound SELECT (found in the local D1 rehearsal)
      for (const [t, c] of [['spots', 'own'], ['spots', 'rl'], ['votes', 'dk'], ['tags', 'dk'], ['tags', 'rl'], ['subs', 'rl'], ['contacts', 'rl']]) {
        const vals = (await db.prepare(`SELECT ${c} AS c FROM ${t} WHERE ${c} IS NOT NULL`).all()).results;
        if (vals.some(r => !HEX32.test(r.c))) return fail('codes', { table: t, column: c });
      }
      const owned = await db.prepare('SELECT COUNT(*) c FROM spots WHERE own IS NOT NULL').first('c');
      if (owned < (before.withWho || 0)) return fail('owners', { want: before.withWho, have: owned });
      if (await kvGet(db, 'ident_key') !== chk) return json({ error: 'key_changed' }, 503);
      await done(4, [setKv('ident_chk', chk), setKv('ident', 'v1')]);
    }
    return json({ ok: true, counts: (JSON.parse(await kvGet(db, 'ident_snap'))).counts });
  } finally { await release(); }
}

export async function onRequestPost({ request, env }) {
  const want = (env.MIGRATE_TOKEN || '').trim(), got = (request.headers.get('x-migrate-token') || '').trim();
  if (want.length < 32 || got !== want) return json({ error: 'auth' }, 403);
  if (new URL(request.url).hostname !== 'wherebusan.com') return json({ error: 'host' }, 403);
  return migrate(env, Date.now(), { unlock: request.headers.get('x-migrate-unlock') === '1' });
}
