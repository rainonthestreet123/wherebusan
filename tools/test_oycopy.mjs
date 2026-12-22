// Olive Young award picks: "copy Korean name" button. Runs the generated script from en/olive-young/ against stubs.
// Run: node tools/test_oycopy.mjs
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
const html = readFileSync(new URL('../en/olive-young/index.html', import.meta.url), 'utf8');
const js = [...html.matchAll(/<script>(.*?)<\/script>/gs)].map(m => m[1]).find(s => s.includes('data-copyko'));
assert.ok(js, 'copy script present');
const n = (html.match(/data-copyko="/g) || []).length; assert.equal(n, 6, 'six products');

function world(clip) {
  const timers = []; let handler;
  const msg = { textContent: '' };
  const mk = ko => ({ dataset: { copyko: ko, label: 'Copy Korean name' }, textContent: 'Copy Korean name', closest: () => null });
  const btns = [mk('A'), mk('B')]; btns.forEach(b => { b.closest = s => (s === '[data-copyko]' ? b : null); });
  const env = {
    document: { getElementById: () => msg, addEventListener: (t, f) => { handler = f; } },
    navigator: clip === undefined ? {} : { clipboard: { writeText: clip } },
    setTimeout: f => { timers.push(f); return timers.length; }, clearTimeout: () => {}, WeakMap,
  };
  new Function(...Object.keys(env), js)(...Object.values(env));
  return { btns, msg, timers, click: b => handler({ target: b }), flush: () => timers.splice(0).forEach(f => f()) };
}
const okClip = () => Promise.resolve(), noClip = () => Promise.reject(new Error('denied'));

// success, then label comes back
let w = world(okClip); await w.click(w.btns[0]);
assert.equal(w.btns[0].textContent, 'Copied'); assert.equal(w.msg.textContent, ''); w.flush(); assert.equal(w.btns[0].textContent, 'Copy Korean name');
// two quick taps: label still restores (no stuck "Copied")
w = world(okClip); await w.click(w.btns[0]); await w.click(w.btns[0]); w.flush(); assert.equal(w.btns[0].textContent, 'Copy Korean name');
// clipboard refused or missing: never says "Copied", shows the name to show staff
for (const c of [noClip, undefined]) {
  w = world(c); await w.click(w.btns[1]);
  assert.notEqual(w.btns[1].textContent, 'Copied'); assert.match(w.msg.textContent, /Could not copy.*: B$/);
}
// buttons are independent
w = world(okClip); await w.click(w.btns[0]); assert.equal(w.btns[1].textContent, 'Copy Korean name');
console.log('oy copy tests ok');
