import { tg } from './_tg.js';
import { json, who } from './_lib.js';

// POST /api/notify { email, lang, topic } -> sign up for a one-off alert (e.g. overseas shipping opens)
export async function onRequestPost({ request, env, waitUntil }) {
  let b;
  try { b = await request.json(); } catch { return json({ error: 'bad_json' }, 400); }
  const email = String(b.email || '').trim().toLowerCase();
  if (email.length > 120 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return json({ error: 'email' }, 400);
  const lang = ['en', 'zh-TW', 'ja', 'ko'].includes(b.lang) ? b.lang : 'en';
  const topic = b.topic === 'shop' ? 'shop' : 'other';
  await env.DB.prepare('CREATE TABLE IF NOT EXISTS subs (email TEXT NOT NULL, topic TEXT NOT NULL, lang TEXT, who TEXT, ts INTEGER NOT NULL, PRIMARY KEY (email, topic))').run();
  const { h } = await who(request);
  const n = await env.DB.prepare('SELECT COUNT(*) c FROM subs WHERE who = ? AND ts > ?').bind(h, Date.now() - 864e5).first();
  if (n.c >= 5) return json({ error: 'limit' }, 429);
  await env.DB.prepare('INSERT OR REPLACE INTO subs (email, topic, lang, who, ts) VALUES (?, ?, ?, ?, ?)').bind(email, topic, lang, h, Date.now()).run();
  const c = await env.DB.prepare('SELECT COUNT(*) c FROM subs').first();
  waitUntil(tg(env, `📬 알림 신청 (${lang}, ${topic}) · 누적 ${c.c}명`));
  return json({ ok: true });
}
