import { ensure, sig } from './_lib.js';
// Operator review from the Telegram alert. GET shows a confirm button (so link previews or prefetch can't act);
// POST applies it. Both need the signed link, which only the operator's alert carries.
const page = (body, s = 200) => new Response(`<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>제보 검수</title><body style="font:18px/1.5 system-ui,sans-serif;max-width:420px;margin:40px auto;padding:0 16px">${body}</body>`, { status: s, headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store', 'x-robots-tag': 'noindex' } });
async function check(request, env) {
  const q = new URL(request.url).searchParams;
  const id = Number(q.get('id')), a = q.get('a'), s = q.get('s') || '';
  if (!env.TG_TOKEN || !Number.isInteger(id) || !['ok', 'no'].includes(a) || s !== await sig(env, id, a)) return null;
  return { id, a, s };
}
export async function onRequestGet({ request, env }) {
  const c = await check(request, env);
  if (!c) return page('링크가 맞지 않아요.', 403);
  await ensure(env.DB);
  const r = await env.DB.prepare('SELECT type, ok FROM spots WHERE id = ?').bind(c.id).first();
  if (!r) return page('없는 제보예요.', 404);
  const now = r.ok === 1 ? '공개됨' : r.ok === -1 ? '거절됨' : '검수 대기';
  return page(`<p>제보 #${c.id} (${r.type}) · 지금: <b>${now}</b></p><form method="post"><button style="font:inherit;padding:12px 20px">${c.a === 'ok' ? '✅ 지도에 공개' : '❌ 거절 (사진도 삭제)'}</button></form>`);
}
export async function onRequestPost({ request, env }) {
  const c = await check(request, env);
  if (!c) return page('링크가 맞지 않아요.', 403);
  await ensure(env.DB);
  const sql = c.a === 'ok' ? 'UPDATE spots SET ok = 1 WHERE id = ?' : 'UPDATE spots SET ok = -1, photo = NULL WHERE id = ?';
  const r = await env.DB.prepare(sql).bind(c.id).run();
  if (!r.meta.changes) return page('없는 제보예요.', 404);
  return page(c.a === 'ok' ? `제보 #${c.id} 공개했어요.` : `제보 #${c.id} 거절하고 사진을 지웠어요.`);
}
