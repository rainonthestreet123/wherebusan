// Referrer categories for the weekly report. Run: node tools/test_ref.mjs
import assert from 'node:assert/strict';
import { ref, moved, onRequest } from '../functions/_middleware.js';
const t = (referer, url) => ref({ headers: new Headers(referer ? { referer } : {}) }, new URL(url));
const S = 'https://wherebusan.com';
assert.equal(t('https://chatgpt.com/', S + '/en/'), 'chatgpt');
assert.equal(t('https://chat.openai.com/c/1', S + '/en/'), 'chatgpt');
assert.equal(t('https://www.perplexity.ai/search/x', S + '/en/'), 'perplexity');
assert.equal(t('https://gemini.google.com/app', S + '/en/'), 'gemini');      // not google
assert.equal(t('https://www.google.co.jp/', S + '/ja/'), 'google');
assert.equal(t('https://m.search.naver.com/', S + '/ko/'), 'naver');
// look-alike hosts are "other", never a known source
assert.equal(t('https://google.example.com/', S + '/'), 'other');
assert.equal(t('https://evilchatgpt.com/', S + '/'), 'other');
assert.equal(t('https://chatgpt.com.evil.io/', S + '/'), 'other');
assert.equal(t('https://notbing.com/', S + '/'), 'other');
// a real referrer beats a conflicting tag
assert.equal(t('https://www.google.com/', S + '/en/?utm_source=chatgpt.com'), 'google');
assert.equal(t('https://example.org/x', S + '/en/?utm_source=chatgpt.com'), 'other');
// no referrer: only exactly allowed tags count
assert.equal(t('', S + '/en/?utm_source=chatgpt.com'), 'chatgpt');
assert.equal(t('', S + '/en/?utm_source=ChatGPT.com'), 'chatgpt');
assert.equal(t('', S + '/en/?utm_source=chatgpt.com.evil'), '');
assert.equal(t('', S + '/en/?utm_source=newsletter'), '');
assert.equal(t('', S + '/'), '');                                            // direct
assert.equal(t(S + '/en/', S + '/en/taxi/'), '');                            // inside the site
assert.equal(t('not a url', S + '/'), '');                                   // malformed referer = none
assert.equal(t('https://example.org/private?token=1', S + '/'), 'other');    // only the category is kept
console.log('ref tests ok');

// domain move: old hosts 301 to the same path+query on wherebusan.com; previews and the new host are untouched
assert.equal(moved('https://wherebusan.pages.dev/zh-tw/gwangalli/?x=1&y=2'), 'https://wherebusan.com/zh-tw/gwangalli/?x=1&y=2');
assert.equal(moved('https://www.wherebusan.com/'), 'https://wherebusan.com/');
assert.equal(moved('https://wherebusan.pages.dev/1cf3cfd7a3bb2d9274ff4dc79199ae70.txt'), 'https://wherebusan.com/1cf3cfd7a3bb2d9274ff4dc79199ae70.txt');
assert.equal(moved('https://abc123.wherebusan.pages.dev/en/'), null);
assert.equal(moved('https://wherebusan.com/en/'), null);
assert.equal(t('https://wherebusan.pages.dev/en/', S + '/en/guide/taxi/'), '');
// old host: API and service worker are never redirected, whatever the method
assert.equal(moved('https://wherebusan.pages.dev/api/hit?a=x&p=/en/', 'POST'), null);
assert.equal(moved('https://wherebusan.pages.dev/api/spots', 'POST'), null);
assert.equal(moved('https://wherebusan.pages.dev/api/stations', 'GET'), null);
assert.equal(moved('https://wherebusan.pages.dev/sw.js', 'GET'), null);
assert.equal(moved('https://wherebusan.pages.dev/toilets.json', 'GET'), null);
assert.equal(moved('https://wherebusan.pages.dev/manifest.webmanifest', 'GET'), null);
assert.equal(moved('https://wherebusan.pages.dev/toilets.json?x=1', 'GET'), null);
assert.equal(moved('https://wherebusan.pages.dev/en/', 'POST'), null);
assert.equal(moved('https://wherebusan.pages.dev/en/', 'HEAD'), 'https://wherebusan.com/en/');
assert.equal(moved('https://evil.example/en/'), null);

// whole handler with stubs: old GET page -> 301 without counting; old API POST -> passes to next unchanged
async function run(url, init = {}) {
  const seen = { next: null, counted: 0 };
  const request = new Request(url, init);
  const res = await onRequest({
    request, env: { DB: { prepare: () => ({ run: async () => {}, bind: () => ({ run: async () => { seen.counted++; } }) }) } },
    next: async () => { seen.next = request; return new Response('ok', { status: 200, headers: { 'content-type': 'application/json' } }); },
    waitUntil: p => p,
  });
  return { res, seen };
}
let r = await run('https://wherebusan.pages.dev/zh-tw/gwangalli/?q=1', { headers: { accept: 'text/html' } });
assert.equal(r.res.status, 301); assert.equal(r.res.headers.get('location'), 'https://wherebusan.com/zh-tw/gwangalli/?q=1');
assert.equal(r.seen.next, null); assert.equal(r.seen.counted, 0);
r = await run('https://wherebusan.pages.dev/api/hit?a=klook.com%2Fx&p=%2Fen%2F', { method: 'POST', body: 'x' });
assert.equal(r.res.status, 200); assert.equal(r.seen.next.method, 'POST'); assert.equal(new URL(r.seen.next.url).search, '?a=klook.com%2Fx&p=%2Fen%2F');
assert.equal(await r.seen.next.text(), 'x');
r = await run('https://wherebusan.pages.dev/sw.js');
assert.equal(r.res.status, 200); assert.ok(r.seen.next);
r = await run('https://abc1.wherebusan.pages.dev/en/');
assert.equal(r.res.status, 200);
r = await run('https://wherebusan.com/en/');
assert.equal(r.res.status, 200);
console.log('moved ok');
