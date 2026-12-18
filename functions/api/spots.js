import { tg } from './_tg.js';
import { TYPES, inBusan, json, who, ensure, sig } from './_lib.js';

// GET /api/spots -> every visible reported spot (no photos)
export async function onRequestGet({ env }) {
  await ensure(env.DB);
  // privacy: report photos are kept for 90 days only
  await env.DB.prepare('UPDATE spots SET photo = NULL WHERE photo IS NOT NULL AND created < ?').bind(Date.now() - 90 * 864e5).run();
  const { results } = await env.DB.prepare('SELECT id, type, lat, lng, created, yes, no FROM spots WHERE ok = 1 AND no < yes + 3 ORDER BY id DESC LIMIT 5000').all();
  return json(results);
}

// POST /api/spots (multipart: type, lat, lng, photo) -> new spot, hidden until the operator approves it in Telegram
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
  // the same type already within ~15 m of a *public* spot -> count it as a confirmation instead of a duplicate.
  // Spots still waiting for review are never merged into: if the first one gets rejected, a merged second report would be lost with it.
  const d = 0.00015, box = [type, lat - d, lat + d, lng - d, lng + d];
  const dupRow = await env.DB.prepare('SELECT id, who FROM spots WHERE ok = 1 AND type = ? AND lat BETWEEN ? AND ? AND lng BETWEEN ? AND ? LIMIT 1').bind(...box).first();
  const dup = dupRow && dupRow.id;
  if (dup && dupRow.who === h) return json({ id: dup, merged: true, own: true });
  if (dup) {
    const r = await env.DB.prepare('INSERT OR IGNORE INTO votes (spot, who, v) VALUES (?, ?, 1)').bind(dup, h).run();
    if (r.meta.changes) await env.DB.prepare('UPDATE spots SET yes = yes + 1 WHERE id = ?').bind(dup).run();
    return json({ id: dup, merged: true });
  }
  // the same person re-sending a spot that is still waiting -> keep the first one
  const mine = await env.DB.prepare('SELECT id FROM spots WHERE ok = 0 AND who = ? AND type = ? AND lat BETWEEN ? AND ? AND lng BETWEEN ? AND ? LIMIT 1').bind(h, ...box).first('id');
  if (mine) return json({ id: mine, pending: true, own: true });
  const near = (await env.DB.prepare('SELECT id FROM spots WHERE ok = 0 AND type = ? AND lat BETWEEN ? AND ? AND lng BETWEEN ? AND ? ORDER BY id LIMIT 5').bind(...box).all()).results.map(x => '#' + x.id);
  const buf = await photo.arrayBuffer();
  const r = await env.DB.prepare('INSERT INTO spots (type, lat, lng, photo, who, created, ok) VALUES (?, ?, ?, ?, ?, ?, 0)').bind(type, lat, lng, buf, h, Date.now()).run();
  const id = r.meta.last_row_id, view = new URL(request.url).origin + '/api/mod?id=' + id + '&a=view&s=';
  const KO = { toilet: '화장실', bin: '쓰레기통', food: '맛집' };
  // privacy: the photo and the location stay in D1 (Cloudflare). Telegram gets only the report number, its type and a signed
  // review link; the operator sees the photo and the map on that page.
  waitUntil((async () => tg(env,
    `📍 새 제보 #${id}: ${KO[type]} (검수 대기, 아직 안 보임)${near.length ? `\n같은 종류 검수 대기 제보가 15m 안에 있음: ${near.join(' ')} — 하나만 공개` : ''}\n사진 보고 공개/거절: ${view}${await sig(env, id, 'view')}`))());
  return json({ id, pending: true });
}
