// /api/hit: affiliate clicks and "seen" beacons only count known links/pages (node --no-warnings tools/test_hit.mjs).
import { onRequestPost } from '../functions/api/hit.js';
import assert from 'node:assert/strict';
const rows = [];
const env = { DB: { prepare: sql => ({ run: async () => {}, bind: (...b) => ({ run: async () => { if (/INSERT/.test(sql)) rows.push(b[1]); } }) }) } };
async function hit(qs, ua = 'Mozilla/5.0', org = 'Korea Telecom') {
  const w = [];
  const r = await onRequestPost({ request: Object.assign(new Request('https://wherebusan.com/api/hit?' + qs, { method: 'POST', headers: { 'user-agent': ua } }), { cf: { country: 'KR', asOrganization: org } }), env, waitUntil: p => w.push(p) });
  await Promise.all(w); assert.equal(r.status, 204);
}
await hit('seen=1&p=' + encodeURIComponent('/en/gwangalli/'));
await hit('seen=1&p=' + encodeURIComponent('/made/up/'));
await hit('seen=1&p=' + encodeURIComponent('/en/'), 'Mozilla/5.0 (compatible; Googlebot/2.1)');
await hit('seen=1&p=' + encodeURIComponent('/en/'), 'Mozilla/5.0', 'Amazon.com, Inc.');
await hit('a=' + encodeURIComponent('yesim.tpx.lt/X3bNYSlq') + '&p=' + encodeURIComponent('/en/guide/busan-esim/'));
await hit('a=evil.example/x&p=/en/');
assert.deepEqual(rows, ['js:/en/gwangalli/', 'aff:yesim.tpx.lt/X3bNYSlq@/en/guide/busan-esim/']);
console.log('test_hit: ok');
