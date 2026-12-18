// Referrer categories for the weekly report. Run: node tools/test_ref.mjs
import assert from 'node:assert/strict';
import { ref } from '../functions/_middleware.js';
const t = (referer, url) => ref({ headers: new Headers(referer ? { referer } : {}) }, new URL(url));
const S = 'https://wherebusan.pages.dev';
assert.equal(t('https://chatgpt.com/', S + '/en/'), 'chatgpt');
assert.equal(t('', S + '/en/?utm_source=chatgpt.com'), 'chatgpt');   // ChatGPT link tag without referer
assert.equal(t('https://www.perplexity.ai/search/x', S + '/en/'), 'perplexity');
assert.equal(t('https://gemini.google.com/app', S + '/en/'), 'gemini');  // not counted as google
assert.equal(t('https://www.google.co.jp/', S + '/ja/'), 'google');
assert.equal(t('https://m.search.naver.com/', S + '/ko/'), 'naver');
assert.equal(t(S + '/en/', S + '/en/taxi/'), '');                     // inside the site: not an arrival
assert.equal(t('https://example.org/private?token=1', S + '/'), 'other');  // only the category is kept
assert.equal(t('', S + '/'), '');                                     // direct / no referer
assert.equal(t('https://evilchatgpt.com/', S + '/'), 'other');         // look-alike host
console.log('ref tests ok');
