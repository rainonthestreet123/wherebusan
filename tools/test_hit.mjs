// /api/hit: affiliate clicks and "seen" beacons only count known links/pages (node --no-warnings tools/test_hit.mjs).
import { onRequestPost } from '../functions/api/hit.js';
import assert from 'node:assert/strict';
const rows = [];
const env = { DB: { prepare: sql => ({ run: async () => {}, bind: (...b) => ({ run: async () => { if (/INSERT/.test(sql)) rows.push(b[1]); } }) }) } };
async function hit(qs, ua = 'Mozilla/5.0', org = 'Korea Telecom', origin = 'https://wherebusan.com') {
  const w = [];
  const r = await onRequestPost({ request: Object.assign(new Request('https://wherebusan.com/api/hit?' + qs, { method: 'POST', headers: Object.assign({ 'user-agent': ua }, origin ? { origin } : {}) }), { cf: { country: 'KR', asOrganization: org } }), env, waitUntil: p => w.push(p) });
  await Promise.all(w); assert.equal(r.status, 204);
}
await hit('seen=1&p=' + encodeURIComponent('/en/gwangalli/'));
await hit('seen=1&p=' + encodeURIComponent('/made/up/'));
await hit('seen=1&p=' + encodeURIComponent('/en/'), 'Mozilla/5.0 (compatible; Googlebot/2.1)');
await hit('seen=1&p=' + encodeURIComponent('/en/'), 'Mozilla/5.0', 'Amazon.com, Inc.');
await hit('a=' + encodeURIComponent('yesim.tpx.lt/X3bNYSlq') + '&p=' + encodeURIComponent('/en/guide/busan-esim/'));
await hit('a=evil.example/x&p=/en/');
const Y = 'a=' + encodeURIComponent('yesim.tpx.lt/X3bNYSlq') + '&p=' + encodeURIComponent('/en/guide/busan-esim/');
await hit(Y, 'Mozilla/5.0 (compatible; Googlebot/2.1)');           // crawler UA: not counted
await hit(Y, 'Mozilla/5.0', 'Amazon.com, Inc.');                   // datacenter: not counted
await hit(Y, 'Mozilla/5.0', 'Korea Telecom', 'https://evil.example'); // another site: not counted
await hit(Y, 'Mozilla/5.0', 'Korea Telecom', 'https://wherebusan.pages.dev'); // old host (installed PWA): counted
await hit(Y, 'Mozilla/5.0', 'Korea Telecom', '');                  // no Origin (older browsers): counted
const Ar = 'aff:yesim.tpx.lt/X3bNYSlq@/en/guide/busan-esim/';
assert.deepEqual(rows, ['js:/en/gwangalli/', Ar, Ar, Ar]);
console.log('test_hit: ok');
