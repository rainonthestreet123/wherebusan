import { tg } from './_tg.js';
import { json, ensure } from './_lib.js';
import { ident } from './_ident.js';

// POST /api/notify { email, lang, topic } -> sign up for a one-off alert (e.g. overseas shipping opens)
export async function onRequestPost({ request, env, waitUntil }) {
  const now = Date.now();
  const g = await ident(request, env, 'notify', now);
  if (g instanceof Response) return g;
  await ensure(env.DB);
  let b;
  try { b = await request.json(); } catch { return json({ error: 'bad_json' }, 400); }
  const email = String(b.email || '').trim().toLowerCase();
  if (email.length > 120 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return json({ error: 'email' }, 400);
  const lang = ['en', 'zh-TW', 'ja', 'ko'].includes(b.lang) ? b.lang : 'en';
  const topic = b.topic === 'shop' ? 'shop' : 'other';
  const n = await env.DB.prepare('SELECT COUNT(*) c FROM subs WHERE rl IN (?, ?) AND ts > ?').bind(...g.rlBoth, now - 864e5).first();
  if (n.c >= 5) return json({ error: 'limit' }, 429);
  await env.DB.prepare('INSERT OR REPLACE INTO subs (email, topic, lang, ts, rl) VALUES (?, ?, ?, ?, ?)').bind(email, topic, lang, now, g.rlNow).run();
  const c = await env.DB.prepare('SELECT COUNT(*) c FROM subs').first();
  waitUntil(tg(env, `📬 알림 신청 (${lang}, ${topic}) · 누적 ${c.c}명`));
  return json({ ok: true });
}
