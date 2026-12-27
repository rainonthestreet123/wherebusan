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
// real-view beacon rows (js:): page table and top pages use these, not the server rows above
add(1, 'js:/en/guide/busan-esim/', 8); add(7, 'js:/en/guide/busan-esim/', 2);
add(0, 'js:/en/guide/busan-esim/', 70);  // today: left out
add(8, 'js:/en/guide/busan-esim/', 99);  // previous week, before the beacon existed in this fake: must not be compared
add(1, 'bot:', 300);                      // crawler rows: never page views
const { onRequestGet } = await import('../functions/api/report.js');
const env = { DB, TG_TOKEN: 't' };
const r = await onRequestGet({ env });
assert.equal(await r.text(), 'sent');
assert.match(sent, /UTC 2026-12-14 ~ 2026-12-20, 완결된 7일/);
assert.match(sent, /서버 조회\(봇 거른 뒤, 크롤러 섞임\) 40회 \(그 전 7일 505회\)/);
assert.match(sent, /\/en\/guide\/busan-esim\/ 열람 10 · 클릭 4\n/);  // week before CMP_FROM: counts only
assert.match(sent, /비교 가능 기간 전이라 비율 생략/);
assert.doesNotMatch(sent, /%\)|열람당/);
assert.match(sent, /실제 열람\(화면에 2초 이상, 스크립트 실행, 이벤트 수\) 10회 \(집계 시작 2026-12-25, 일부 기간\)/);
assert.match(sent, /많이 본 페이지\(실제 열람\):\n  \/en\/guide\/busan-esim\/ 10/);
assert.match(sent, /걸러낸 봇 300회/);
assert.match(sent, /제휴 비콘 클릭\(추정\) 4회/);
assert.doesNotMatch(sent, /1000|1040|54|99|80회/);
assert.match(sent, /외부 유입 추정\(조회 횟수, 방문자·구매 아님, 집계 시작 주라 일부 기간\): AI 3 \(chatgpt 3\) · google 2/);
const first = sent;
// Later weeks, same handler with the clock moved (report reads Date.now() on each call).
const run = async iso => {
  const t = Date.parse(iso); Date.now = () => t;
  sql.exec("DELETE FROM kv WHERE k = 'rep_last'"); sql.exec('DELETE FROM pv');
  const d = n => new Date(t - n * 864e5).toISOString().slice(0, 10);
  const put = (n, path, v) => sql.prepare('INSERT INTO pv VALUES (?,?,?,?)').run(d(n), path, 'JP', v);
  return { put, go: async () => { sent = ''; assert.equal(await (await onRequestGet({ env })).text(), 'sent'); return sent; } };
};
// Week of 12/21-27: starts before the beacon (12/25) -> partial, no comparison, counts only
let w = await run('2026-12-28T01:00:00Z');
w.put(1, 'js:/en/guide/busan-esim/', 30); w.put(1, 'aff:yesim.tpx.lt/X3bNYSlq@/en/guide/busan-esim/', 3);
let txt = await w.go();
assert.match(txt, /이벤트 수\) 30회 \(집계 시작 2026-12-25, 일부 기간\)/);
assert.match(txt, /비교 가능 기간 전이라 비율 생략/);
// Week of 12/28-1/3: comparable, ratio shown; previous week started before the beacon, so no comparison
w = await run('2027-01-04T01:00:00Z');
w.put(1, 'js:/en/guide/busan-esim/', 40); w.put(1, 'aff:yesim.tpx.lt/X3bNYSlq@/en/guide/busan-esim/', 4); w.put(8, 'js:/en/guide/busan-esim/', 7);
txt = await w.go();
assert.match(txt, /이벤트 수\) 40회 \(지난주는 집계 전이거나 일부 기간이라 비교 없음\)/);
assert.match(txt, /\/en\/guide\/busan-esim\/ 열람 40 · 클릭 4 · 10\.0%/);
// Two full weeks after the start: compared
w = await run('2027-01-11T01:00:00Z'); w.put(1, 'js:/en/', 9); w.put(8, 'js:/en/', 6);
txt = await w.go();
assert.match(txt, /이벤트 수\) 9회 \(그 전 7일 6회\)/);
console.log('report D1 test ok\n---\n' + first);
