// End-to-end check of report.js against an in-memory SQLite that mimics D1. Run: node tools/test_report_d1.mjs
// Fixes the clock to a Monday 10:00 KST, captures the Telegram text instead of sending it.
import assert from 'node:assert/strict';
import { DatabaseSync } from 'node:sqlite';
const NOW = Date.parse('2026-12-21T01:00:00Z');  // Monday 10:00 KST
Date.now = () => NOW;
const sql = new DatabaseSync(':memory:');
const stmt = (q, args = []) => ({
  bind: (...a) => stmt(q, a),
  all: async () => ({ results: sql.prepare(q).all(...args) }),
  first: async () => sql.prepare(q).get(...args) ?? null,
  run: async () => { const r = sql.prepare(q).run(...args); return { meta: { changes: r.changes } }; },
});
const DB = { prepare: q => stmt(q), batch: async list => Promise.all(list.map(s => s.all())) };
let sent = '';
globalThis.fetch = async (url, opt) => { if (String(url).includes('telegram')) sent = JSON.parse(opt.body).text; return new Response('{}'); };
const day = d => new Date(NOW - d * 864e5).toISOString().slice(0, 10);
sql.exec("CREATE TABLE kv (k TEXT PRIMARY KEY, v TEXT); INSERT INTO kv VALUES ('tg_chat','1')");
sql.exec('CREATE TABLE pv (day TEXT NOT NULL, path TEXT NOT NULL, cc TEXT NOT NULL, n INTEGER NOT NULL, PRIMARY KEY (day, path, cc))');
const add = (d, path, n) => sql.prepare('INSERT INTO pv VALUES (?,?,?,?)').run(day(d), path, 'JP', n);
add(0, '/en/guide/busan-esim/', 1000);   // today (UTC, still running): must be left out
add(1, '/en/guide/busan-esim/', 30);     // last complete day
add(7, '/en/guide/busan-esim/', 10);     // first day of this week
add(8, '/en/guide/busan-esim/', 500);    // previous week
add(14, '/en/guide/busan-esim/', 5);     // first day of previous week
add(15, '/en/guide/busan-esim/', 900);   // outside both
add(1, 'aff:yesim.tpx.lt/X3bNYSlq@/en/guide/busan-esim/', 4);
add(1, 'ref:chatgpt', 3); add(1, 'ref:google', 2);  // arrival rows: must not add to page views
add(0, 'aff:yesim.tpx.lt/X3bNYSlq@/en/guide/busan-esim/', 50);  // today's clicks: left out
const { onRequestGet } = await import('../functions/api/report.js');
const env = { DB, TG_TOKEN: 't' };
const r = await onRequestGet({ env });
assert.equal(await r.text(), 'sent');
assert.match(sent, /UTC 2026-12-14 ~ 2026-12-20, 완결된 7일/);
assert.match(sent, /사람 추정 조회 40회 \(그 전 7일 505회\)/);
assert.match(sent, /\/en\/guide\/busan-esim\/ 조회 40 · 클릭 4 · 10\.0%/);
assert.doesNotMatch(sent, /1000|1040|54/);
assert.match(sent, /외부 유입 추정\(조회 횟수, 방문자·구매 아님, 집계 시작 주라 일부 기간\): AI 3 \(chatgpt 3\) · google 2/);
console.log('report D1 test ok\n---\n' + sent);
