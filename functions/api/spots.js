import { tg } from './_tg.js';
import { TYPES, inBusan, json, who, ensure } from './_lib.js';

// GET /api/spots -> every visible reported spot (no photos)
export async function onRequestGet({ env }) {
  await ensure(env.DB);
  // privacy: report photos are kept for 90 days only
  await env.DB.prepare('UPDATE spots SET photo = NULL WHERE photo IS NOT NULL AND created < ?').bind(Date.now() - 90 * 864e5).run();
  const { results } = await env.DB.prepare('SELECT id, type, lat, lng, created, yes, no FROM spots WHERE no < yes + 3 ORDER BY id DESC LIMIT 5000').all();
  return json(results);
}

// POST /api/spots (multipart: type, lat, lng, photo) -> new unverified spot
export async function onRequestPost({ request, env, waitUntil }) {
  await ensure(env.DB);
  let f;
  try { f = await request.formData(); } catch { return json({ error: 'bad_form' }, 400); }
  const type = String(f.get('type') || ''), lat = Number(f.get('lat')), lng = Number(f.get('lng')), photo = f.get('photo');
  if (!TYPES.includes(type)) return json({ error: 'type' }, 400);
  if (!inBusan(lat, lng)) return json({ error: 'outside' }, 400);
  if (!photo || typeof photo === 'string' || photo.size < 2000 || photo.size > 400000 || !/^image\//.test(photo.type)) return json({ error: 'photo' }, 400);
  const { h } = await who(request);
  const since = Date.now() - 864e5;
  const n = await env.DB.prepare('SELECT COUNT(*) AS c FROM spots WHERE who = ? AND created > ?').bind(h, since).first('c');
  if (n >= 10) return json({ error: 'limit' }, 429);
  // the same type already within ~15 m -> count it as a confirmation instead of a duplicate
  const d = 0.00015;
  const dupRow = await env.DB.prepare('SELECT id, who FROM spots WHERE type = ? AND lat BETWEEN ? AND ? AND lng BETWEEN ? AND ? LIMIT 1').bind(type, lat - d, lat + d, lng - d, lng + d).first();
  const dup = dupRow && dupRow.id;
  if (dup && dupRow.who === h) return json({ id: dup, merged: true, own: true });
  if (dup) {
    const r = await env.DB.prepare('INSERT OR IGNORE INTO votes (spot, who, v) VALUES (?, ?, 1)').bind(dup, h).run();
    if (r.meta.changes) await env.DB.prepare('UPDATE spots SET yes = yes + 1 WHERE id = ?').bind(dup).run();
    return json({ id: dup, merged: true });
  }
  const buf = await photo.arrayBuffer();
  const r = await env.DB.prepare('INSERT INTO spots (type, lat, lng, photo, who, created) VALUES (?, ?, ?, ?, ?, ?)').bind(type, lat, lng, buf, h, Date.now()).run();
  waitUntil(tg(env, `📍 새 제보: ${type}\nhttps://www.google.com/maps?q=${lat},${lng}`));
  return json({ id: r.meta.last_row_id });
}
