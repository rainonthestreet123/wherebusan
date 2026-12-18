// Referrer categories for the weekly report. Run: node tools/test_ref.mjs
import assert from 'node:assert/strict';
import { ref } from '../functions/_middleware.js';
const t = (referer, url) => ref({ headers: new Headers(referer ? { referer } : {}) }, new URL(url));
const S = 'https://wherebusan.pages.dev';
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
