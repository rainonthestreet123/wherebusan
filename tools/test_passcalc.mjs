// Tests the Visit Busan Pass calculator code exactly as shipped in the generated pages.
// Run after tools/gen.py: node tools/test_passcalc.mjs
import { readFileSync } from 'node:fs';
import assert from 'node:assert/strict';

const LANGS = ['en', 'zh-tw', 'ja', 'ko'];
const pages = Object.fromEntries(LANGS.map(l => [l, readFileSync(`${l}/guide/visit-busan-pass/index.html`, 'utf8')]));

function extract(html) {
  const m = html.match(/\/\*vbp\*\/([\s\S]*?)\/\*vbp\*\//);
  assert.ok(m, 'calculator function not found');
  return m[1];
}
const code = extract(pages.en);
for (const l of LANGS) assert.equal(extract(pages[l]), code, `calculator code differs in ${l}`);
const { vbpCalc, vbpQ, vbpS } = new Function(code + '; return { vbpCalc, vbpQ, vbpS };')();

// Same items, groups and prices in every language.
const items = l => [...pages[l].matchAll(/data-g="([PB])" data-p="(\d+)"/g)].map(m => m[1] + m[2]).join(',');
for (const l of LANGS) assert.equal(items(l), items('en'), `items differ in ${l}`);
assert.ok(!/data-p="32000"/.test(pages.en), 'SEA LIFE (discount, not free) must not be in the calculator');
assert.ok(!/data-p="33000"/.test(pages.en), 'Club D Oasis (price not tied to the free product) must not be in the calculator');

const P = p => ({ g: 'P', p }), B = p => ({ g: 'B', p });
const cost = (r, n) => r.opts.find(o => o.n === n)?.cost;
let n = 0;
function t(name, sel, span, best, extra) {
  const r = vbpCalc(sel, span);
  assert.equal(r.best, best, `${name}: best ${r.best} != ${best}`);
  if (extra) extra(r);
  n++;
}

t('empty selection', [], '24', null, r => assert.equal(r.t, 0));
t('Lotte World alone: BIG3 beats the ticket', [P(49000)], '24', 'BIG3', r => assert.equal(cost(r, 'BIG3'), 45000));
t('three cheap picks: skip the pass', [P(20000), B(12000), B(10000)], 'long', 'none', r => assert.equal(cost(r, 'BIG3'), 45000));
t('one cheap pick: skip the pass', [P(20000)], '24', 'none');
t('Blue only: BIG3 covers 2 Blue, third at full price', [B(24000), B(22000), B(19000)], 'long', 'BIG3',
  r => { assert.equal(cost(r, 'BIG3'), 45000 + 19000); assert.equal(cost(r, 'BIG5'), 65000); });
t('too many Purple: BIG5 takes the 2 dearest', [P(49000), P(34000), P(29000)], 'long', 'BIG5',
  r => { assert.equal(cost(r, 'BIG5'), 65000 + 29000); assert.equal(cost(r, 'BIG3'), 45000 + 34000 + 29000); });
t('tie with tickets is not a saving', [P(29000), B(24000), B(12000)], 'long', 'BIG3',
  r => assert.equal(cost(r, 'BIG5'), r.t));
t('within 24 h: 24H', [P(49000), P(34000)], '24', '24H', r => assert.equal(r.opts.some(o => o.n === '48H'), false));
t('within 48 h: 48H can win', [P(49000), P(34000), P(29000), B(22000)], '48', '48H',
  r => { assert.equal(r.opts.some(o => o.n === '24H'), false); assert.equal(cost(r, '48H'), 85000); });
t('longer than 48 h: no time passes', [P(49000), P(34000), P(29000), B(22000)], 'long', 'BIG5',
  r => assert.deepEqual(r.opts.map(o => o.n), ['BIG3', 'BIG5']));
t('not sure: no recommendation', [P(49000), P(34000)], 'unsure', null, r => assert.equal(r.opts.length, 4));
t('exact tie with BIG3 picks none', [P(20000), B(15000), B(10000)], 'long', 'none', r => assert.equal(cost(r, 'BIG3'), 45000));

// Share link (#36): the query round-trips, and only known keys and spans are read back.
const keys = [...pages.en.matchAll(/data-k="([a-z]+)"/g)].map(m => m[1]);
for (const l of LANGS) assert.deepEqual([...pages[l].matchAll(/data-k="([a-z]+)"/g)].map(m => m[1]), keys, `keys differ in ${l}`);
assert.equal(keys.length, 12);
assert.equal(vbpS([], 'unsure'), '');
assert.equal(vbpS(['lotte', 'luge'], '24'), '?v=lotte,luge&s=24');
assert.deepEqual(vbpQ(vbpS(['lotte', 'luge'], '24'), keys), { v: ['lotte', 'luge'], s: '24' });
assert.deepEqual(vbpQ('?v=lotte,%3Cscript%3E,lotte,xsky&s=99', keys), { v: ['lotte', 'xsky'], s: 'unsure' }, 'unknown keys, repeats and spans are dropped');
assert.deepEqual(vbpQ('', keys), { v: [], s: 'unsure' });
// Other parameters (campaign tags) survive the address update; the share query carries only v and s.
assert.equal(vbpS(['lotte'], '24', '?utm_source=reddit&utm_medium=social&v=xsky&s=48'), '?utm_source=reddit&utm_medium=social&v=lotte&s=24');
assert.equal(vbpS([], 'unsure', '?utm_source=reddit&v=lotte&s=24'), '?utm_source=reddit', 'unticking everything removes only v and s');
assert.equal(vbpS([], 'unsure', '?utm_source=reddit'), '?utm_source=reddit', 'first load with no pick leaves the query alone');
assert.equal(vbpS(['lotte'], '24'), '?v=lotte&s=24');
// FAQ answer for Lotte World must agree with the calculator (BIG3 cheapest; 24H pays off from ₩55,001).
t('Lotte World + Museum of Movies in 24 h: BIG3 cheapest, 24H still saves', [P(49000), B(10000)], '24', 'BIG3',
  r => assert.equal(r.t - cost(r, '24H'), 4000));
n += 7;
// Buy link under the result: same link as the pass card, Sponsored only where the link is an affiliate link.
for (const l of LANGS) {
  const m = pages[l].match(/<div id="vbpb">.*?href="([^"]+)"/);
  assert.ok(m, `buy link under the result missing in ${l}`);
  assert.equal((pages[l].match(new RegExp(`href="${m[1].replace(/[.?]/g, '\\$&')}"`, 'g')) || []).length >= 2, true, `${l}: pass link under the result and under break-even`);
  assert.ok(pages[l].includes('id="faq"'), `FAQ missing in ${l}`);
}

// Korean page: Klook's Korean site does not sell the pass, so no sponsored pass link and an eligibility note.
assert.ok(!/klook\.tpx\.lt\/cR3NOdLu/.test(pages.ko), 'dead Korean Klook link is back');
assert.ok(/한국 여권 소지자/.test(pages.ko), 'Korean page must say Korean passport holders cannot buy');
console.log(`pass calculator: ${n} cases ok`);
