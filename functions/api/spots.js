import { tg } from './_tg.js';
import { TYPES, inBusan, json, ensure, sig } from './_lib.js';
import { ident } from './_ident.js';

// GET /api/spots -> every visible reported spot (no photos). Read-only apart from the 90-day photo clean-up,
// which is skipped while the identifier migration runs (the daily /api/maint job also does it).
export async function onRequestGet({ env }) {
  try {
    // the condition makes the clean-up a no-op if the migration starts in between (same statement, no race)
    await env.DB.prepare("UPDATE spots SET photo = NULL WHERE photo IS NOT NULL AND created < ? AND NOT EXISTS (SELECT 1 FROM kv WHERE k = 'ident' AND v = 'migrating')").bind(Date.now() - 90 * 864e5).run();
  } catch (e) { /* best effort; the daily /api/maint job does it too */ }
  try {
    const { results } = await env.DB.prepare('SELECT id, type, lat, lng, created, yes, no FROM spots WHERE ok = 1 AND no < yes + 3 ORDER BY id DESC LIMIT 5000').all();
    return json(results);
  } catch (e) { return /no such table/.test(String(e && e.message)) ? json([]) : json({ error: 'db' }, 503); }
}

// A new spot is written hidden (ok = -9) without its owner code, then gets the code (needs the id) and moves to review
// (ok = 0). Only then does the operator get an alert. If the second step fails the row stays at -9: never shown, never
// reviewable, deleted by /api/maint after a day.
export const HIDDEN = -9;
const PENDING_SCAN = 20;

// POST /api/spots (multipart: type, lat, lng, photo) -> new spot, hidden until the operator approves it in Telegram
export async function onRequestPost({ request, env, waitUntil }) {
  const now = Date.now();
  const g = await ident(request, env, 'spot', now);
  if (g instanceof Response) return g;
  await ensure(env.DB);
  let f;
  try { f = await request.formData(); } catch { return json({ error: 'bad_form' }, 400); }
  const type = String(f.get('type') || ''), lat = Number(f.get('lat')), lng = Number(f.get('lng')), photo = f.get('photo');
  if (!TYPES.includes(type)) return json({ error: 'type' }, 400);
  if (!inBusan(lat, lng)) return json({ error: 'outside' }, 400);
  if (!photo || typeof photo === 'string' || photo.size < 2000 || photo.size > 400000 || !/^image\//.test(photo.type)) return json({ error: 'photo' }, 400);
  const since = now - 864e5;
  // limit: 10 reports per visitor per 24 h (rows, as before). rl changes at UTC midnight, so check today's and yesterday's code.
  const n = await env.DB.prepare('SELECT COUNT(*) AS c FROM spots WHERE rl IN (?, ?) AND created > ?').bind(...g.rlBoth, since).first('c');
  if (n >= 10) return json({ error: 'limit' }, 429);
  // the same type already within ~15 m of a *public* spot -> count it as a confirmation instead of a duplicate.
  // Spots still waiting for review are never merged into: if the first one gets rejected, a merged second report would be lost with it.
  const d = 0.00015, box = [type, lat - d, lat + d, lng - d, lng + d];
  const dupRow = await env.DB.prepare('SELECT id, own FROM spots WHERE ok = 1 AND type = ? AND lat BETWEEN ? AND ? AND lng BETWEEN ? AND ? LIMIT 1').bind(...box).first();
  if (dupRow) {
    if (dupRow.own && dupRow.own === await g.dk('own', dupRow.id)) return json({ id: dupRow.id, merged: true, own: true });
    const r = await env.DB.prepare('INSERT OR IGNORE INTO votes (spot, dk, v) VALUES (?, ?, 1)').bind(dupRow.id, await g.dk('vote', dupRow.id)).run();
    if (r.meta.changes) await env.DB.prepare('UPDATE spots SET yes = yes + 1 WHERE id = ?').bind(dupRow.id).run();
    return json({ id: dupRow.id, merged: true });
  }
  // the same person re-sending a spot that is still waiting -> keep the first one. The owner code is per spot, so compare
  // each waiting spot nearby (works however old it is). If there are more than we scan, don't add yet another one.
  const { results: waiting } = await env.DB.prepare('SELECT id, own FROM spots WHERE ok = 0 AND type = ? AND lat BETWEEN ? AND ? AND lng BETWEEN ? AND ? ORDER BY id LIMIT ?').bind(...box, PENDING_SCAN + 1).all();
  for (const w of waiting.slice(0, PENDING_SCAN)) if (w.own && w.own === await g.dk('own', w.id)) return json({ id: w.id, pending: true, own: true });
  if (waiting.length > PENDING_SCAN) return json({ error: 'busy' }, 409);
  const near = waiting.slice(0, 5).map(x => '#' + x.id);
  const buf = await photo.arrayBuffer();
  const ins = await env.DB.prepare('INSERT INTO spots (type, lat, lng, photo, created, ok, rl) VALUES (?, ?, ?, ?, ?, ?, ?)').bind(type, lat, lng, buf, now, HIDDEN, g.rlNow).run();
  const id = ins.meta.last_row_id;
  const up = await env.DB.prepare('UPDATE spots SET own = ?, ok = 0 WHERE id = ? AND ok = ?').bind(await g.dk('own', id), id, HIDDEN).run();
  if (!up.meta.changes) return json({ error: 'retry' }, 503);
  const view = new URL(request.url).origin + '/api/mod?id=' + id + '&a=view&s=';
  const KO = { toilet: '화장실', bin: '쓰레기통', food: '맛집' };
  // privacy: the photo and the location stay in D1 (Cloudflare). Telegram gets only the report number, its type and a signed
  // review link; the operator sees the photo and the map on that page.
  waitUntil((async () => tg(env,
    `📍 새 제보 #${id}: ${KO[type]} (검수 대기, 아직 안 보임)${near.length ? `\n같은 종류 검수 대기 제보가 15m 안에 있음: ${near.join(' ')} — 하나만 공개` : ''}\n사진 보고 공개/거절: ${view}${await sig(env, id, 'view')}`))());
  return json({ id, pending: true });
}
