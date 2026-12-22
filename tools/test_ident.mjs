// Identifier v1 (#53): real SQLite (node:sqlite) behind a small D1-shaped adapter, synthetic data only.
// Old layout + rows -> migration -> the same visitors come back. Run: node --no-warnings tools/test_ident.mjs
import assert from 'node:assert/strict';
import { DatabaseSync } from 'node:sqlite';
import * as spots from '../functions/api/spots.js';
import * as vote from '../functions/api/vote.js';
import * as tags from '../functions/api/tags.js';
import * as notify from '../functions/api/notify.js';
import * as contact from '../functions/api/contact.js';
import * as mod from '../functions/api/mod.js';
import { migrate } from '../functions/api/ident-migrate.js';
import { maint } from '../functions/api/maint.js';
import * as migrateEp from '../functions/api/ident-migrate.js';
import * as maintEp from '../functions/api/maint.js';
import { legacy, ident } from '../functions/api/_ident.js';
import { sig } from '../functions/api/_lib.js';

// ---- D1-shaped adapter ----
function d1() {
  const s = new DatabaseSync(':memory:');
  const db = { s, failOn: null, log: [] };
  const conv = a => a.map(x => (x instanceof ArrayBuffer ? new Uint8Array(x) : x === undefined ? null : x));
  const exec = (q, a) => {
    db.log.push(q);
    if (db.failOn && db.failOn.test(q)) { db.failOn = null; throw new Error('injected failure'); }
    if (db.onQuery) db.onQuery(q);
    return s.prepare(q);
  };
  const stmt = (q, a = []) => ({
    bind: (...b) => stmt(q, b),
    first: async col => { const r = exec(q, a).get(...conv(a)); return r === undefined ? null : col ? r[col] : { ...r }; },
    all: async () => ({ results: exec(q, a).all(...conv(a)).map(r => ({ ...r })) }),
    run: async () => { const r = exec(q, a).run(...conv(a)); return { meta: { changes: Number(r.changes), last_row_id: Number(r.lastInsertRowid) } }; },
    _sync: () => { const r = exec(q, a).run(...conv(a)); return { meta: { changes: Number(r.changes), last_row_id: Number(r.lastInsertRowid) } }; },
  });
  db.prepare = q => stmt(q);
  db.batch = async list => {
    s.exec('BEGIN');
    try { const out = list.map(x => x._sync()); s.exec('COMMIT'); return out; } catch (e) { s.exec('ROLLBACK'); throw e; }
  };
  return db;
}
const OLD = [
  'CREATE TABLE kv (k TEXT PRIMARY KEY, v TEXT)',
  'CREATE TABLE spots (id INTEGER PRIMARY KEY AUTOINCREMENT, type TEXT NOT NULL, lat REAL NOT NULL, lng REAL NOT NULL, photo BLOB, who TEXT, created INTEGER NOT NULL, yes INTEGER NOT NULL DEFAULT 0, no INTEGER NOT NULL DEFAULT 0)',
  'ALTER TABLE spots ADD COLUMN ok INTEGER NOT NULL DEFAULT 1',
  'CREATE TABLE votes (spot INTEGER NOT NULL, who TEXT NOT NULL, v INTEGER NOT NULL, PRIMARY KEY (spot, who))',
  'CREATE INDEX spots_who ON spots (who, created)',
  'CREATE TABLE tags (pid TEXT NOT NULL, who TEXT NOT NULL, k TEXT NOT NULL, v INTEGER NOT NULL, ts INTEGER NOT NULL, PRIMARY KEY (pid, who, k))',
  'CREATE INDEX tags_who ON tags (who, ts)',
  'CREATE TABLE subs (email TEXT NOT NULL, topic TEXT NOT NULL, lang TEXT, who TEXT, ts INTEGER NOT NULL, PRIMARY KEY (email, topic))',
  'CREATE TABLE contacts (id INTEGER PRIMARY KEY AUTOINCREMENT, msg TEXT NOT NULL, reply TEXT, lang TEXT, page TEXT, who TEXT, created INTEGER NOT NULL)',
];
const KEY = 'k'.repeat(48), NOW = Date.now(), H = 3600e3;
const IP = { A: '203.0.113.7', B: '198.51.100.20', C: '192.0.2.99' };
const L = Object.fromEntries(await Promise.all(Object.entries(IP).map(async ([k, ip]) => [k, await legacy(ip)])));

async function seeded() {
  const db = d1();
  for (const q of OLD) db.s.exec(q);
  const ph = new Uint8Array(3000);
  const ins = (q, ...a) => db.s.prepare(q).run(...a);
  ins('INSERT INTO spots (type, lat, lng, photo, who, created, yes, no, ok) VALUES (?,?,?,?,?,?,?,?,?)', 'toilet', 35.1, 129.1, ph, L.A, NOW - 10 * 864e5, 1, 0, 1); // 1 public, by A
  ins('INSERT INTO spots (type, lat, lng, photo, who, created, yes, no, ok) VALUES (?,?,?,?,?,?,?,?,?)', 'toilet', 35.2, 129.2, ph, L.A, NOW - 3 * 864e5, 0, 0, 0); // 2 waiting 3 days, by A
  ins('INSERT INTO spots (type, lat, lng, photo, who, created, yes, no, ok) VALUES (?,?,?,?,?,?,?,?,?)', 'bin', 35.15, 129.15, null, L.B, NOW - 2 * H, 0, 1, 1); // 3 public, by B, recent
  ins('INSERT INTO spots (type, lat, lng, photo, who, created, yes, no, ok) VALUES (?,?,?,?,?,?,?,?,?)', 'food', 35.18, 129.18, ph, L.B, NOW - 100 * 864e5, 0, 0, -1); // 4 rejected, old photo
  ins('INSERT INTO votes (spot, who, v) VALUES (1, ?, 1)', L.B);
  ins('INSERT INTO votes (spot, who, v) VALUES (3, ?, -1)', L.A);
  ins('INSERT INTO tags (pid, who, k, v, ts) VALUES (?,?,?,?,?)', 'p1', L.A, 'paper', 1, NOW - H);
  ins('INSERT INTO tags (pid, who, k, v, ts) VALUES (?,?,?,?,?)', 'p1', L.B, 'clean', 4, NOW - 5 * 864e5);
  ins('INSERT INTO subs (email, topic, lang, who, ts) VALUES (?,?,?,?,?)', 'a@example.com', 'shop', 'en', L.A, NOW - H);
  for (let i = 0; i < 5; i++) ins('INSERT INTO contacts (msg, reply, lang, page, who, created) VALUES (?,?,?,?,?,?)', 'hello ' + i, '', 'en', '', L.A, NOW - (i + 1) * H);
  return db;
}
const tgSeen = [];
globalThis.fetch = async (u, o) => { tgSeen.push(String(o && o.body)); return new Response('{}'); };
const envOf = (db, extra = {}) => ({ DB: db, WB_ID_KEY: KEY, TG_TOKEN: 'test-bot', ...extra });
const wait = [];
const ctx = (env, req) => ({ request: req, env, waitUntil: p => wait.push(p) });
const J = (path, ip, body, method = 'POST') => new Request('https://wherebusan.com' + path, { method, headers: ip ? { 'cf-connecting-ip': ip, 'content-type': 'application/json' } : { 'content-type': 'application/json' }, body: method === 'GET' ? undefined : JSON.stringify(body) });
const F = (ip, type, lat, lng) => { const f = new FormData(); f.append('type', type); f.append('lat', String(lat)); f.append('lng', String(lng)); f.append('photo', new File([new Uint8Array(3000)], 'p.jpg', { type: 'image/jpeg' })); return new Request('https://wherebusan.com/api/spots', { method: 'POST', headers: { 'cf-connecting-ip': ip }, body: f }); };
const body = async r => ({ s: r.status, j: await r.json() });
const one = (db, q, ...a) => db.s.prepare(q).get(...a);
const allRows = (db, q) => db.s.prepare(q).all();
const responses = [];
const call = async (fn, env, req) => { const r = await fn(ctx(env, req)); const t = await r.clone().text(); responses.push(t); return body(r); };

// ---- 1. before the switch: reads work on the old layout, writes are closed ----
let db = await seeded(), env = envOf(db);
assert.equal((await call(spots.onRequestGet, env, J('/api/spots', IP.A, null, 'GET'))).j.length, 2);
assert.deepEqual((await call(tags.onRequestGet, env, J('/api/tags?p=p1', IP.A, null, 'GET'))).j, { p1: { paper: [1, 0], clean: [4, 1] } });
for (const [fn, b] of [[vote.onRequestPost, { id: 1, v: 1 }], [tags.onRequestPost, { p: 'p1', paper: 0 }], [notify.onRequestPost, { email: 'x@example.com' }], [contact.onRequestPost, { msg: 'hello there' }]])
  assert.equal((await call(fn, env, J('/x', IP.C, b))).s, 503);
assert.equal((await call(spots.onRequestPost, env, F(IP.C, 'toilet', 35.3, 129.0))).s, 503);
assert.equal((await call(vote.onRequestPost, env, J('/x', null, { id: 1, v: 1 }))).s, 400, 'no IP header -> 400, never a shared "0" code');
const beforeAgg = JSON.stringify(allRows(db, 'SELECT id, yes, no, ok FROM spots ORDER BY id'));

// ---- 2. migration ----
assert.equal((await body(await migrate(envOf(db, { WB_ID_KEY: '' })))).s, 503, 'no key -> refuse');
let m = await body(await migrate(env));
assert.equal(m.s, 200, JSON.stringify(m.j)); assert.deepEqual(m.j.counts, { spots: 4, votes: 2, tags: 2, subs: 1, contacts: 5 });
assert.equal((await body(await migrate(env))).s, 409, 'second run refused');
assert.equal(JSON.stringify(allRows(db, 'SELECT id, yes, no, ok FROM spots ORDER BY id')), beforeAgg, 'counts unchanged');
for (const t of ['spots', 'votes', 'tags', 'subs', 'contacts']) assert.ok(!allRows(db, `PRAGMA table_info(${t})`).some(c => c.name === 'who'), t + ' has no who column');
const dump = JSON.stringify(['spots', 'votes', 'tags', 'subs', 'contacts', 'kv'].map(t => allRows(db, 'SELECT * FROM ' + t)));
for (const v of Object.values(L)) assert.ok(!dump.includes(v), 'old per-IP digest gone from the live DB');
for (const ip of Object.values(IP)) assert.ok(!dump.includes(ip), 'no IP stored');

// old code can no longer write
assert.throws(() => db.s.prepare('INSERT INTO votes (spot, who, v) VALUES (1, ?, 1)').run('x'));
assert.throws(() => db.s.prepare("INSERT INTO spots (type, lat, lng, who, created) VALUES ('toilet', 35, 129, 'x', 1)").run());
assert.throws(() => db.s.exec('CREATE INDEX IF NOT EXISTS spots_who ON spots (who, created)'));

// ---- 3. the same visitors come back ----
const yes1 = () => one(db, 'SELECT yes FROM spots WHERE id = 1').yes;
assert.equal((await call(vote.onRequestPost, env, J('/x', IP.B, { id: 1, v: 1 }))).s, 200); assert.equal(yes1(), 1, 'B voted before -> not counted again');
assert.equal((await call(vote.onRequestPost, env, J('/x', IP.A, { id: 1, v: 1 }))).j.own, true, 'A reported spot 1 -> own');
assert.equal((await call(vote.onRequestPost, env, J('/x', IP.A, { id: 3, v: -1 }))).s, 200); assert.equal(one(db, 'SELECT no FROM spots WHERE id = 3').no, 1, 'A voted on 3 before');
assert.equal((await call(vote.onRequestPost, env, J('/x', IP.C, { id: 1, v: 1 }))).s, 200); assert.equal(yes1(), 2, 'new visitor counted once');
await call(vote.onRequestPost, env, J('/x', IP.C, { id: 1, v: 1 })); assert.equal(yes1(), 2, 'and only once');
assert.equal((await call(tags.onRequestPost, env, J('/x', IP.A, { p: 'p1', paper: 0 }))).s, 200);
assert.deepEqual(allRows(db, "SELECT v FROM tags WHERE pid = 'p1' AND k = 'paper'").map(r => r.v), [0], 'A changed the same answer (overwrite)');
assert.deepEqual((await call(tags.onRequestGet, env, J('/api/tags?p=p1', IP.A, null, 'GET'))).j, { p1: { paper: [0, 1], clean: [4, 1] } });
let r = await call(spots.onRequestPost, env, F(IP.A, 'toilet', 35.2, 129.2)); assert.deepEqual([r.j.id, r.j.own, r.j.pending], [2, true, true], 'A resends a 3-day-old waiting spot');
r = await call(spots.onRequestPost, env, F(IP.A, 'toilet', 35.1, 129.1)); assert.deepEqual([r.j.id, r.j.own], [1, true], 'A at own public spot');
r = await call(spots.onRequestPost, env, F(IP.C, 'toilet', 35.1, 129.1)); assert.equal(r.j.merged, true); assert.equal(yes1(), 2, 'C already confirmed spot 1');
assert.equal((await call(contact.onRequestPost, env, J('/x', IP.A, { msg: 'hello again' }))).s, 429, 'limit carries over the switch (5 in last 24 h)');
assert.equal((await call(contact.onRequestPost, env, J('/x', IP.B, { msg: 'hello from B' }))).s, 200);
assert.equal((await call(notify.onRequestPost, env, J('/x', IP.B, { email: 'b@example.com', lang: 'en', topic: 'shop' }))).s, 200);

// new report: hidden -> owner code -> waiting, alert only after that
r = await call(spots.onRequestPost, env, F(IP.C, 'toilet', 35.3, 129.0));
assert.equal(r.s, 200); assert.equal(one(db, 'SELECT ok FROM spots WHERE id = ?', r.j.id).ok, 0);
await Promise.all(wait.splice(0));
assert.equal(tgSeen.filter(t => t.includes('#' + r.j.id)).length, 0, 'no alert: tg chat not set up in this test db');
db.s.prepare("INSERT INTO kv (k, v) VALUES ('tg_chat', '1')").run();
r = await call(spots.onRequestPost, env, F(IP.B, 'bin', 35.31, 129.01)); await Promise.all(wait.splice(0));
assert.equal(tgSeen.filter(t => t.includes('#' + r.j.id)).length, 1);
const newId = r.j.id;
// a failure between the two steps leaves a hidden, unreviewable row and no alert
db.failOn = /UPDATE spots SET own/;
r = await call(spots.onRequestPost, env, F(IP.C, 'food', 35.32, 129.02)).catch(e => ({ s: 'threw' }));
await Promise.all(wait.splice(0));
const orphan = one(db, 'SELECT id, ok FROM spots WHERE type = ? AND lat = ?', 'food', 35.32);
assert.equal(orphan.ok, -9); assert.equal(tgSeen.filter(t => t.includes('#' + orphan.id)).length, 0);
const s = await sig({ TG_TOKEN: 'test-bot' }, orphan.id, 'view');
assert.equal((await mod.onRequestGet(ctx(env, new Request(`https://wherebusan.com/api/mod?id=${orphan.id}&a=view&s=${s}`)))).status, 404, 'half-written report not reviewable');
assert.ok(!(await call(spots.onRequestGet, env, J('/api/spots', IP.A, null, 'GET'))).j.some(x => x.id === orphan.id));

// 31 days later the one-vote codes still match (no date in them)
const realNow = Date.now; Date.now = () => realNow() + 31 * 864e5;
await call(vote.onRequestPost, env, J('/x', IP.B, { id: 1, v: 1 })); assert.equal(yes1(), 2);
r = await call(spots.onRequestPost, env, F(IP.A, 'toilet', 35.2, 129.2)); assert.equal(r.j.id, 2, 'waiting spot still recognised a month on');
Date.now = realNow;

// day boundary: a report at 23:55 UTC still counts at 00:05 UTC
{
  const t0 = Date.UTC(2026, 11, 22, 23, 55), t1 = Date.UTC(2026, 11, 23, 0, 5);
  const g0 = await ident(J('/x', IP.C, {}), env, 'spot', t0), g1 = await ident(J('/x', IP.C, {}), env, 'spot', t1);
  assert.notEqual(g0.rlNow, g1.rlNow); assert.ok(g1.rlBoth.includes(g0.rlNow));
  const g2 = await ident(J('/x', IP.C, {}), env, 'tag', t1); assert.ok(!g2.rlBoth.includes(g0.rlNow), 'codes differ per endpoint');
}

// wrong key of the right shape, or key missing -> writes closed
assert.equal((await call(vote.onRequestPost, envOf(db, { WB_ID_KEY: 'z'.repeat(48) }), J('/x', IP.C, { id: 1, v: 1 }))).s, 503);
assert.equal((await call(tags.onRequestPost, envOf(db, { WB_ID_KEY: undefined }), J('/x', IP.C, { p: 'p1', paper: 1 }))).s, 503);

// ---- 4. daily clean-up ----
db.s.prepare('UPDATE spots SET created = ? WHERE id = ?').run(NOW - 3 * 864e5, orphan.id);
db.s.prepare('UPDATE spots SET photo = ? WHERE id = 4').run(new Uint8Array(3000));
db.s.prepare('UPDATE tags SET ts = ? WHERE pid = ?').run(NOW - 49 * H, 'p1');
let mt = await body(await maint(env));
assert.equal(mt.s, 200); assert.equal(mt.j.orphans, 1); assert.equal(one(db, 'SELECT photo FROM spots WHERE id = 4').photo, null, '90-day photo gone');
assert.equal(one(db, 'SELECT COUNT(*) c FROM tags WHERE rl IS NOT NULL AND ts < ?', NOW - 48 * H).c, 0);
assert.ok(one(db, 'SELECT COUNT(*) c FROM spots WHERE id = ? AND rl IS NOT NULL', newId).c === 1, 'fresh codes kept');
assert.equal((await maintEp.onRequestPost({ request: new Request('https://wherebusan.com/api/maint', { method: 'POST', headers: { 'x-maint-token': 'nope' } }), env: { ...env, MAINT_TOKEN: 'm'.repeat(40) } })).status, 403);
assert.equal((await maintEp.onRequestPost({ request: new Request('https://wherebusan.com/api/maint', { method: 'POST', headers: { 'x-maint-token': '' } }), env: { ...env, MAINT_TOKEN: '' } })).status, 403, 'empty token never matches');
assert.equal((await maintEp.onRequestPost({ request: new Request('https://abc.wherebusan.pages.dev/api/maint', { method: 'POST', headers: { 'x-maint-token': 'm'.repeat(40) } }), env: { ...env, MAINT_TOKEN: 'm'.repeat(40) } })).status, 403, 'preview host refused');
assert.equal((await migrateEp.onRequestPost({ request: new Request('https://wherebusan.com/api/ident-migrate', { method: 'POST', headers: { 'x-migrate-token': 'm'.repeat(40) } }), env: { ...env, MAINT_TOKEN: 'm'.repeat(40) } })).status, 403, 'maint token cannot migrate');

// nothing we sent out carries a code or the old digest
const outText = responses.join('\n') + tgSeen.join('\n');
for (const v of Object.values(L)) assert.ok(!outText.includes(v));
for (const row of allRows(db, 'SELECT own, rl FROM spots UNION ALL SELECT dk, rl FROM tags UNION ALL SELECT dk, NULL FROM votes')) for (const v of Object.values(row)) if (v) assert.ok(!outText.includes(v), 'code leaked');

// ---- 5. failure half-way, then resume (no double HMAC) ----
db = await seeded(); env = envOf(db);
db.failOn = /ALTER TABLE tags_v1 RENAME/;
await assert.rejects(migrate(env));
assert.equal(one(db, "SELECT v FROM kv WHERE k = 'ident_step'").v, '1'); assert.equal(one(db, "SELECT v FROM kv WHERE k = 'ident'").v, 'migrating');
assert.equal((await call(tags.onRequestPost, env, J('/x', IP.C, { p: 'p1', paper: 1 }))).s, 503, 'writes closed while migrating');
const s1 = await sig({ TG_TOKEN: 'test-bot' }, 2, 'ok');
assert.equal((await mod.onRequestPost(ctx(env, new Request(`https://wherebusan.com/api/mod?id=2&a=ok&s=${s1}`, { method: 'POST' })))).status, 503, 'review paused while migrating');
assert.equal((await body(await maint(env))).s, 409, 'clean-up paused while migrating');
const photosBefore = one(db, 'SELECT COUNT(*) c FROM spots WHERE photo IS NOT NULL').c;
await call(spots.onRequestGet, env, J('/api/spots', IP.A, null, 'GET'));
assert.equal(one(db, 'SELECT COUNT(*) c FROM spots WHERE photo IS NOT NULL').c, photosBefore, 'GET spots does not write while migrating');
m = await body(await migrate(env)); assert.equal(m.s, 200, JSON.stringify(m.j));
await call(vote.onRequestPost, env, J('/x', IP.B, { id: 1, v: 1 })); assert.equal(yes1(), 1, 'resumed run: B still recognised');
await call(vote.onRequestPost, env, J('/x', IP.A, { id: 1, v: 1 })); assert.equal(yes1(), 1, 'resumed run: A still owner');

// ---- 6. stray write during the window -> mismatch, stays closed ----
db = await seeded(); env = envOf(db);
db.failOn = /ALTER TABLE votes_v1 RENAME/;
await assert.rejects(migrate(env));
db.s.prepare('UPDATE spots SET yes = yes + 5 WHERE id = 1').run(); // e.g. an old deployment still writing
m = await body(await migrate(env)); assert.equal(m.s, 500); assert.equal(m.j.error, 'mismatch');
assert.equal(one(db, "SELECT v FROM kv WHERE k = 'ident'").v, 'migrating');

// ---- 7. two runs at once -> one is refused ----
db = await seeded(); env = envOf(db);
const [x1, x2] = await Promise.all([migrate(env), migrate(env)]);
assert.deepEqual([x1.status, x2.status].sort(), [200, 409]);

// ---- 7b. GPT regression cases (PR #57 review) ----
// A: reading the old votes fails once -> stop, original votes untouched
db = await seeded(); env = envOf(db);
db.failOn = /SELECT spot, who, v FROM votes/;
await assert.rejects(migrate(env));
assert.equal(one(db, 'SELECT COUNT(*) c FROM votes').c, 2); assert.ok(allRows(db, 'PRAGMA table_info(votes)').some(c => c.name === 'who'));
assert.equal((await body(await migrate(env))).s, 200, 'resumes fine');
// B: PRAGMA on an existing table fails once -> stop, never 'v1' with the old layout
db = await seeded(); env = envOf(db);
db.failOn = /PRAGMA table_info\(votes\)/;
await assert.rejects(migrate(env));
assert.notEqual(one(db, "SELECT v FROM kv WHERE k = 'ident'").v, 'v1');
m = await body(await migrate(env)); assert.equal(m.s, 200);
assert.ok(!allRows(db, 'PRAGMA table_info(votes)').some(c => c.name === 'who'));
// C: resume with a different key -> refused, nothing changes; resume with the first key -> ok
db = await seeded(); env = envOf(db);
db.failOn = /ALTER TABLE tags_v1 RENAME/;
await assert.rejects(migrate(env));
const envB = envOf(db, { WB_ID_KEY: 'q'.repeat(48) });
const stepBefore = one(db, "SELECT v FROM kv WHERE k = 'ident_step'").v, dumpBefore = JSON.stringify(allRows(db, 'SELECT * FROM votes'));
m = await body(await migrate(envB)); assert.equal(m.s, 503); assert.equal(m.j.error, 'key_changed');
assert.equal(one(db, "SELECT v FROM kv WHERE k = 'ident_step'").v, stepBefore); assert.equal(JSON.stringify(allRows(db, 'SELECT * FROM votes')), dumpBefore);
assert.equal((await body(await migrate(env))).s, 200);
await call(vote.onRequestPost, env, J('/x', IP.B, { id: 1, v: 1 })); assert.equal(yes1(), 1, 'B recognised with the original key');
assert.equal((await call(vote.onRequestPost, envB, J('/x', IP.C, { id: 1, v: 1 }))).s, 503, 'other key cannot write after the switch');
// D: a lock is never taken over by time; only the operator unlock clears it; a run that lost its lock can't write
db = await seeded(); env = envOf(db);
db.s.exec("CREATE TABLE IF NOT EXISTS kv (k TEXT PRIMARY KEY, v TEXT)");
db.s.prepare("INSERT INTO kv (k, v) VALUES ('ident_lock', 'someone-else')").run();
assert.equal((await body(await migrate(env, Date.now() + 3600e3))).s, 409, 'old lock still blocks an hour later');
assert.equal((await body(await migrate(env, Date.now(), { unlock: true }))).s, 200);
db.onQuery = q => { if (/SELECT spot, who, v FROM votes/.test(q)) { db.onQuery = null; db.s.prepare("UPDATE kv SET v = 'other-run' WHERE k = 'ident_lock'").run(); } };
await assert.rejects(migrate(env), /CHECK/);
assert.equal(one(db, 'SELECT COUNT(*) c FROM votes').c, 2); assert.ok(allRows(db, 'PRAGMA table_info(votes)').some(c => c.name === 'who'), 'fenced: no change after losing the lock');
assert.equal(one(db, "SELECT v FROM kv WHERE k = 'ident_lock'").v, 'other-run', 'did not delete the other run\'s lock');
// E: GET spots reports a real DB error as an error, an absent table as empty
{
  const bad = { DB: { prepare: () => ({ bind: () => ({ run: async () => { throw new Error('disk I/O error'); } }), all: async () => { throw new Error('disk I/O error'); } }) } };
  assert.equal((await spots.onRequestGet({ env: bad })).status, 503);
  const fresh = d1(); assert.deepEqual(await (await spots.onRequestGet({ env: { DB: fresh } })).json(), []);
}

// ---- 8. empty database ----
db = d1(); env = envOf(db);
m = await body(await migrate(env)); assert.equal(m.s, 200);
assert.equal((await call(notify.onRequestPost, env, J('/x', IP.A, { email: 'a@example.com', lang: 'ko', topic: 'shop' }))).s, 200);
r = await call(spots.onRequestPost, env, F(IP.A, 'toilet', 35.1, 129.1)); assert.equal(r.s, 200);

// ---- 9. privacy pages say what the code does ----
import('node:fs').then(({ readFileSync }) => {
  const pg = l => readFileSync(new URL(`../${l}/privacy/index.html`, import.meta.url), 'utf8');
  for (const [l, want, gone] of [['en', '48 hours', 'one-way scrambled'], ['ko', '48시간', '되돌릴 수 없는, 되돌릴'], ['ja', '48時間', '元に戻せないコードだけ'], ['zh-tw', '48 小時', '無法還原的代碼']]) {
    assert.ok(pg(l).includes(want), l + ' new text'); assert.ok(!pg(l).includes(gone), l + ' old text gone');
  }
  console.log('ident tests ok');
});
