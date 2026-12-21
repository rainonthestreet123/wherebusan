// Rating sheet: thanks/donation only after the server saved it, and a late answer never touches another sheet.
// Runs the real handler text from tools/index.src.html against small stubs (no network, no real data). Run: node tools/test_rate.mjs
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
const src = readFileSync(new URL('./index.src.html', import.meta.url), 'utf8');
const cut = (from, to) => { const a = src.indexOf(from); assert.ok(a >= 0, from); const b = src.indexOf(to, a); assert.ok(b > a, to); return src.slice(a, b + to.length); };
const rv = cut('if(el=q("[data-rv]")){', 'return}');
const go = cut('if(q("#rateGo")){', 'toast(tt.failR)});return}');
const openFn = cut('function openRate(', 'openS("rateSheet")}');

function world() {
  const W = { toasts: [], donated: 0, posted: [], pending: [], timers: [], open: new Set(), btn: { disabled: false }, TAGS: {} };
  const el = id => id === 'rateGo' ? W.btn : id === 'rateSheet' ? { classList: { contains: c => c === 'open' && W.open.has('rate'), remove: () => W.open.delete('rate') } } : { textContent: '', innerHTML: '' };
  const env = {
    $: el, t: () => ({ R: { t: '', s: '', send: '', has: '', none: '', clean: '', up: '', down: '', thx: 'THX', pick: 'PICK' }, later: '', failR: 'FAIL' }),
    esc: x => x, openS: () => W.open.add('rate'), renderRes: () => {}, donate: () => { W.donated++; }, toast: m => W.toasts.push(m),
    document: { querySelector: () => (W.open.size ? {} : null) }, setTimeout: f => W.timers.push(f),
    fetch: (u, o) => { W.posted.push(JSON.parse(o.body)); return new Promise((res, rej) => W.pending.push({ res, rej })); },
  };
  const names = Object.keys(env);
  const make = body => new Function(...names, 'S', `with(S){${body}}`);
  const S = { rateP: null, rateC: null, rateV: {}, rateSess: 0, rateBusy: 0, TAGS: W.TAGS, cat: 'toilet', tt: env.t() };
  const run = f => f(...names.map(n => env[n]), S);
  const fOpen = make(openFn + ';openRate(S.pid,S.c)');
  W.openRate = (pid, c = 'toilet') => { S.pid = pid; S.c = c; run(fOpen); };
  const fRv = make('const q=s=>s==="[data-rv]"?S.el:null;let el;' + rv);
  W.pick = (k, v) => { S.el = { dataset: { rv: `${k}:${v}` }, parentNode: { querySelectorAll: () => [] } }; run(fRv); };
  const fGo = make('const q=s=>s==="#rateGo";let el;' + go);
  W.send = () => run(fGo);
  W.S = S;
  W.flush = () => new Promise(r => setImmediate(r));
  W.tick = () => { const ts = W.timers.splice(0); ts.forEach(f => f()); };
  return W;
}
const ok = { ok: true }, bad = { ok: false };

// success: closes, thanks, donation after the delay
let w = world(); w.openRate('A'); w.pick('paper', 1); w.send(); w.send();   // double tap sends once
assert.equal(w.posted.length, 1); w.pending[0].res(ok); await w.flush();
assert.ok(!w.open.has('rate')); assert.deepEqual(w.toasts, ['THX']); w.tick(); assert.equal(w.donated, 1);

// 429 / 5xx / network: sheet stays, failure message, button usable again, no donation
for (const end of [p => p.res(bad), p => p.rej(new Error('net'))]) {
  w = world(); w.openRate('A'); w.pick('paper', 1); w.send(); end(w.pending[0]); await w.flush();
  assert.ok(w.open.has('rate')); assert.deepEqual(w.toasts, ['FAIL']); assert.equal(w.btn.disabled, false); w.tick(); assert.equal(w.donated, 0);
}

// choices are frozen while sending
w = world(); w.openRate('A'); w.pick('paper', 1); w.send(); w.pick('paper', 0);
assert.equal(w.S.rateV.paper, 1); assert.deepEqual(w.posted[0], { p: 'A', paper: 1 });

// A pending -> close -> B opened -> A answers late: B untouched, no thanks, no donation; B still sendable
for (const end of [p => p.res(ok), p => p.rej(new Error('net'))]) {
  w = world(); w.openRate('A'); w.pick('paper', 1); w.send(); w.open.delete('rate');
  w.openRate('B'); w.pick('bidet', 1); end(w.pending[0]); await w.flush(); w.tick();
  assert.ok(w.open.has('rate')); assert.deepEqual(w.toasts, []); assert.equal(w.donated, 0); assert.equal(w.btn.disabled, false);
  assert.equal(w.S.rateV.bidet, 1); w.send(); assert.deepEqual(w.posted[1], { p: 'B', bidet: 1 });
}

// same place reopened while the old request is pending: old answer does not close the new sheet
w = world(); w.openRate('A'); w.pick('paper', 1); w.send(); w.open.delete('rate'); w.openRate('A');
w.pending[0].res(ok); await w.flush(); assert.ok(w.open.has('rate')); assert.deepEqual(w.toasts, []);

// sheet closed and nothing reopened: success saves silently, no popups
w = world(); w.openRate('A'); w.pick('paper', 1); w.send(); w.open.delete('rate');
w.pending[0].res(ok); await w.flush(); w.tick(); assert.deepEqual(w.toasts, []); assert.equal(w.donated, 0);

console.log('rate tests ok');
