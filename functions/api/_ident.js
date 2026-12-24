// Visitor codes for abuse limits and one-vote-per-place (identifier v1, issue #53).
//
// No IP address is stored. L is the old per-IP digest (SHA-256 of ip + fixed suffix, 12 bytes) that the site used to store
// as `who`; it is computed in memory only and never stored, logged or returned. Everything stored is a keyed HMAC of L:
//   dk(kind, target)  one-vote-per-place code. Different for every place, so votes on two places can't be linked.
//                     kinds: 'vote' (spot id), 'own' (spot id: who reported it), 'tag' (place id)
//   rl(endpoint, day) abuse-limit code. Different per endpoint and per UTC day; cleared by /api/maint after 48 hours.
// Because old rows stored L itself, the one-off migration (/api/ident-migrate) turns them into the same dk/rl values a
// returning visitor gets now: no double votes across the switch. HMAC is keyed pseudonymisation, not encryption.
// After the migration L is gone from the live database, so the key can't be rotated: losing WB_ID_KEY means the
// one-vote checks can't be rebuilt (counts stay). Keep a copy of the key somewhere safe.
//
// Writes are allowed only when kv.ident = 'v1' and the key matches the check value stored at migration time.
// Anything else (not migrated yet, migrating, key missing or wrong) -> 503. There is no fallback to the old scheme.

import { json } from './_lib.js';

const enc = new TextEncoder();
const hex = (buf, n) => [...new Uint8Array(buf)].slice(0, n).map(b => b.toString(16).padStart(2, '0')).join('');

export async function legacy(ip) {
  return hex(await crypto.subtle.digest('SHA-256', enc.encode(ip + '|wherebusan')), 12);
}
async function hkey(secret) {
  return crypto.subtle.importKey('raw', enc.encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
}
export async function mac(k, parts) {
  return hex(await crypto.subtle.sign('HMAC', k, enc.encode(JSON.stringify(parts))), 16);
}
export const utcDay = t => new Date(t).toISOString().slice(0, 10);
export const dkOf = (k, kind, target, L) => mac(k, ['dk-v1', kind, String(target), L]);
export const rlOf = (k, ep, day, L) => mac(k, ['rl-v1', ep, day, L]);
export const checkOf = k => mac(k, ['chk-v1', 'wherebusan']);

export async function kvGet(db, k) {
  try { const r = await db.prepare('SELECT v FROM kv WHERE k = ?').bind(k).first(); return r ? r.v : null; } catch { return null; }
}
export async function keyFrom(env) {
  const s = (env.WB_ID_KEY || '').trim();
  return s.length >= 32 ? hkey(s) : null;
}

// For a write endpoint: returns { dk, rl, rlNow, rlBoth } or a Response (400 / 503) to send back as is.
export async function ident(request, env, ep, now = Date.now()) {
  const ip = request.headers.get('cf-connecting-ip');
  if (!ip) return json({ error: 'ip' }, 400);
  if (await kvGet(env.DB, 'ident') !== 'v1') return json({ error: 'maintenance' }, 503);
  const k = await keyFrom(env);
  if (!k || await checkOf(k) !== await kvGet(env.DB, 'ident_chk')) return json({ error: 'maintenance' }, 503);
  const L = await legacy(ip), today = utcDay(now), yday = utcDay(now - 864e5);
  const rlNow = await rlOf(k, ep, today, L), rlYday = await rlOf(k, ep, yday, L);
  return { dk: (kind, target) => dkOf(k, kind, target, L), rlNow, rlBoth: [rlNow, rlYday] };
}

// Operator review and photo clean-up must not run while the migration rewrites tables.
export async function migrating(env) {
  return await kvGet(env.DB, 'ident') === 'migrating';
}
