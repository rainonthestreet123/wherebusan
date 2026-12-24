import { sig } from './_lib.js';
import { migrating } from './_ident.js';
// Operator review from the Telegram alert. The alert carries only a signed "view" link: the photo and the location are
// shown here, straight from D1, so they never leave Cloudflare. GET never changes anything (link previews or prefetch
// can't act); the buttons POST the signed ok/no links. Every link needs a signature only the operator's alert carries.
const page = (body, s = 200) => new Response(`<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><meta name="referrer" content="no-referrer"><title>제보 검수</title><body style="font:18px/1.5 system-ui,sans-serif;max-width:420px;margin:40px auto;padding:0 16px">${body}</body>`, { status: s, headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store', 'x-robots-tag': 'noindex' } });
async function check(request, env, acts) {
  const q = new URL(request.url).searchParams;
  const id = Number(q.get('id')), a = q.get('a'), s = q.get('s') || '';
  if (!env.TG_TOKEN || !Number.isInteger(id) || !acts.includes(a) || s !== await sig(env, id, a)) return null;
  return { id, a, s };
}
const KO = { toilet: '화장실', bin: '쓰레기통', food: '맛집' };
const status = ok => ok === 1 ? '공개됨' : ok === -1 ? '거절됨' : '검수 대기';
function img(photo) {
  if (!photo) return '<p>(사진 없음: 거절됐거나 90일이 지나 지워짐)</p>';
  const u8 = photo instanceof ArrayBuffer ? new Uint8Array(photo) : Uint8Array.from(photo);
  const mime = u8[0] === 0x89 ? 'image/png' : u8[0] === 0x52 ? 'image/webp' : u8[0] === 0x47 ? 'image/gif' : 'image/jpeg';
  let b = '';
  for (let i = 0; i < u8.length; i += 0x8000) b += String.fromCharCode.apply(null, u8.subarray(i, i + 0x8000));
  return `<img alt="" style="width:100%;border-radius:8px" src="data:${mime};base64,${btoa(b)}">`;
}
export async function onRequestGet({ request, env }) {
  const c = await check(request, env, ['view', 'ok', 'no']);
  if (!c) return page('링크가 맞지 않아요.', 403);
  // ok = -9: still being written (or failed half-way) -> not reviewable
  const r = await env.DB.prepare('SELECT type, lat, lng, photo, ok FROM spots WHERE id = ? AND ok IN (0, 1, -1)').bind(c.id).first();
  if (!r) return page('없는 제보예요.', 404);
  const base = `?id=${c.id}&a=`;
  const btn = async a => `<form method="post" action="${base}${a}&s=${await sig(env, c.id, a)}" style="display:inline-block;margin:0 8px 8px 0"><button style="font:inherit;padding:12px 20px">${a === 'ok' ? '✅ 지도에 공개' : '❌ 거절 (사진도 삭제)'}</button></form>`;
  if (c.a !== 'view') return page(`<p>제보 #${c.id} (${KO[r.type] || r.type}) · 지금: <b>${status(r.ok)}</b></p>${await btn(c.a)}`);
  const d = 0.00015;
  const { results } = await env.DB.prepare('SELECT id, ok FROM spots WHERE id != ? AND ok >= 0 AND type = ? AND lat BETWEEN ? AND ? AND lng BETWEEN ? AND ? ORDER BY id LIMIT 10').bind(c.id, r.type, r.lat - d, r.lat + d, r.lng - d, r.lng + d).all();
  const near = results.length ? `<p>15m 안 같은 종류: ${results.map(x => `#${x.id}(${status(x.ok)})`).join(' ')} — 같은 곳이면 하나만 공개</p>` : '';
  return page(`<p>제보 #${c.id} (${KO[r.type] || r.type}) · 지금: <b>${status(r.ok)}</b></p>${img(r.photo)}
<p><a href="https://www.google.com/maps?q=${r.lat},${r.lng}" target="_blank" rel="noopener noreferrer">지도에서 위치 보기</a></p>${near}
<p>얼굴·번호판·간판 광고가 보이면 거절</p>${await btn('ok')}${await btn('no')}`);
}
export async function onRequestPost({ request, env }) {
  const c = await check(request, env, ['ok', 'no']);
  if (!c) return page('링크가 맞지 않아요.', 403);
  if (await migrating(env)) return page('점검 중이에요. 몇 분 뒤에 다시 눌러 주세요.', 503);
  // the NOT EXISTS makes the change a no-op if the migration started after the check above (same statement, no race)
  const guard = " AND NOT EXISTS (SELECT 1 FROM kv WHERE k = 'ident' AND v = 'migrating')";
  const sql = (c.a === 'ok' ? 'UPDATE spots SET ok = 1 WHERE id = ? AND ok IN (0, 1, -1)' : 'UPDATE spots SET ok = -1, photo = NULL WHERE id = ? AND ok IN (0, 1, -1)') + guard;
  const r = await env.DB.prepare(sql).bind(c.id).run();
  if (!r.meta.changes) return await migrating(env) ? page('점검 중이에요. 몇 분 뒤에 다시 눌러 주세요.', 503) : page('없는 제보예요.', 404);
  return page(c.a === 'ok' ? `제보 #${c.id} 공개했어요.` : `제보 #${c.id} 거절하고 사진을 지웠어요.`);
}
