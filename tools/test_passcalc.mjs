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
const vbpCalc = new Function(code + '; return vbpCalc;')();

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

// Korean page: Klook's Korean site does not sell the pass, so no sponsored pass link and an eligibility note.
assert.ok(!/klook\.tpx\.lt\/cR3NOdLu/.test(pages.ko), 'dead Korean Klook link is back');
assert.ok(/한국 여권 소지자/.test(pages.ko), 'Korean page must say Korean passport holders cannot buy');
console.log(`pass calculator: ${n} cases ok`);
