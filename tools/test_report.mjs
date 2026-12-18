// Unit tests for functions/api/_affreport.js. Run: node tools/test_report.mjs
import assert from 'node:assert/strict';
import { clicksByPage, pageTable, pageLines } from '../functions/api/_affreport.js';
const AFF = { 'klook.tpx.lt/A': '숙소 (en)', 'yesim.tpx.lt/B': 'Yesim eSIM' };
const pages = ['/en/guide/busan-esim/', '/ja/guide/busan-esim/', '/en/haeundae/', '/en/guide/taxi/'];
const pv = [
  { path: '/en/guide/busan-esim/', n: 40 }, { path: '/ja/guide/busan-esim/', n: 10 },
  { path: '/en/haeundae/', n: 25 }, { path: '/en/seomyeon/', n: 99 },  // seomyeon: no affiliate row, no clicks -> not in table
];
const aff = [
  { a: 'yesim.tpx.lt/B@/en/guide/busan-esim/', n: 3 },
  { a: 'klook.tpx.lt/A@/en/guide/busan-esim/', n: 2 },   // two links on one page add up
  { a: 'yesim.tpx.lt/B@/ja/guide/busan-esim/', n: 1 },   // languages stay separate
  { a: 'klook.tpx.lt/A@/en/centum/', n: 1 },             // click from a page not in the list still counts
  { a: 'klook.tpx.lt/A@?', n: 4 },                        // unknown page: excluded, reported
  { a: 'klook.tpx.lt/A', n: 5 },                          // link without page: excluded, reported
  { a: 'klook.tpx.lt', n: 7 },                            // old host-only row: excluded, reported
];
const c = clicksByPage(aff, AFF);
assert.equal(c.by.get('/en/guide/busan-esim/'), 5);
assert.equal(c.by.get('/ja/guide/busan-esim/'), 1);
assert.equal(c.unknown, 9);
assert.equal(c.old, 7);
const t = pageTable(pv, aff, AFF, pages);
const row = p => t.rows.find(r => r.path === p);
assert.equal(t.rows.length, 5);                          // 4 listed pages + centum
assert.ok(!row('/en/seomyeon/'));
assert.equal(row('/en/guide/busan-esim/').rate, 5 / 40);
assert.equal(row('/ja/guide/busan-esim/').small, true);  // 10 views: small sample
assert.equal(row('/en/guide/taxi/').pv, 0);
assert.equal(row('/en/guide/taxi/').rate, null);         // 0 views is not "small sample" and has no rate
assert.equal(row('/en/guide/taxi/').small, false);
assert.equal(row('/en/centum/').rate, null);
assert.equal(t.pv, 75); assert.equal(t.clicks, 7);
assert.equal(t.zeroClick20, 1);                          // haeundae: 25 views, 0 clicks
assert.equal(t.noViews, 2);                              // taxi, centum
assert.equal(t.rows[0].path, '/en/guide/busan-esim/');   // sorted by views
const many = Array.from({ length: 8 }, (_, i) => `/en/p${i}/`);
const t2 = pageTable(many.map((p, i) => ({ path: p, n: 30 })), [], AFF, many);
assert.equal(t2.zeroClick20, 8);                         // pages outside the top 5 still count in the totals
assert.equal(t2.pv, 240);
const txt = pageLines(t);
assert.match(txt, /제휴 페이지 5곳: 조회 75 · 제휴 클릭 7/);
assert.match(txt, /표본 적음/);
assert.match(txt, /구 방식\(호스트만\) 클릭 7/);
assert.equal(pageLines(pageTable([], [], AFF, [])), '');
console.log('report tests ok');
