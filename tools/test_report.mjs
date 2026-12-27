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
assert.equal(t.rows.length, 4);                          // only listed pages
assert.equal(t.extra.length, 1);                         // centum: clicked, not listed
assert.equal(t.extraClicks, 1);
assert.ok(!row('/en/seomyeon/'));
assert.equal(row('/en/guide/busan-esim/').rate, 5 / 40);
assert.equal(row('/ja/guide/busan-esim/').small, true);  // 10 views: small sample
assert.equal(row('/en/guide/taxi/').pv, 0);
assert.equal(row('/en/guide/taxi/').rate, null);         // 0 views is not "small sample" and has no rate
assert.equal(row('/en/guide/taxi/').small, false);
assert.ok(!row('/en/centum/'));
assert.equal(t.extra[0].path, '/en/centum/');
assert.equal(t.pv, 75); assert.equal(t.clicks, 6);                        // centum's click is not in the fixed total
assert.equal(t.zeroClick20, 1);                          // haeundae: 25 views, 0 clicks
assert.equal(t.noViews, 1);                              // taxi
assert.equal(t.rows[0].path, '/en/guide/busan-esim/');   // sorted by views
const many = Array.from({ length: 8 }, (_, i) => `/en/p${i}/`);
const t2 = pageTable(many.map((p, i) => ({ path: p, n: 30 })), [], AFF, many);
assert.equal(t2.zeroClick20, 8);                         // pages outside the top 5 still count in the totals
assert.equal(t2.pv, 240);
const txt = pageLines(t);
assert.match(txt, /제휴 페이지 4곳: 실제 열람 75 · 비콘 클릭 6 · 열람당 클릭 8\.0% \(이벤트 비율\)/);
assert.match(txt, /\/ja\/guide\/busan-esim\/ 열람 10 · 클릭 1 \(표본 적음, 비율 생략\)/);
assert.doesNotMatch(txt, /조회/);
assert.match(txt, /목록 밖 페이지 클릭 1 \(\/en\/centum\/ 1\)/);
assert.match(txt, /표본 적음/);
assert.match(txt, /구 방식\(호스트만\) 클릭 7/);
assert.equal(pageLines(pageTable([], [], AFF, [])), '');
// week before both beacons were in place: counts only, no ratio anywhere, no "0 clicks" verdict
const co = pageLines(pageTable(pv, aff, AFF, pages), 5, true);
assert.match(co, /비교 가능 기간 전이라 비율 생략/);
assert.doesNotMatch(co, /%|열람 20 이상인데/);
// Same views on an unlisted runtime page, with 0 and with 1 click: the fixed denominator must not move.
const pv3 = [{ path: '/en/guide/taxi/', n: 50 }, { path: '/en/seomyeon/', n: 80 }];
const a0 = pageTable(pv3, [], AFF, ['/en/guide/taxi/']);
const a1 = pageTable(pv3, [{ a: 'klook.tpx.lt/A@/en/seomyeon/', n: 1 }], AFF, ['/en/guide/taxi/']);
assert.deepEqual([a0.rows.length, a0.pv, a0.clicks, a0.zeroClick20], [1, 50, 0, 1]);
assert.deepEqual([a1.rows.length, a1.pv, a1.clicks, a1.zeroClick20], [1, 50, 0, 1]);
assert.equal(a0.extraClicks, 0); assert.equal(a1.extraClicks, 1);
assert.equal(a1.extra[0].pv, 80);
console.log('report tests ok');
