import { tg } from './_tg.js';
import { json, who } from './_lib.js';

// POST /api/contact {msg, reply?, lang?, page?} -> stored in D1 table `contacts`
export async function onRequestPost({ request, env, waitUntil }) {
  await env.DB.prepare('CREATE TABLE IF NOT EXISTS contacts (id INTEGER PRIMARY KEY AUTOINCREMENT, msg TEXT NOT NULL, reply TEXT, lang TEXT, page TEXT, who TEXT, created INTEGER NOT NULL)').run();
  let b;
  try { b = await request.json(); } catch { return json({ error: 'bad_json' }, 400); }
  const msg = String(b.msg || '').trim().slice(0, 2000), reply = String(b.reply || '').trim().slice(0, 200);
  if (msg.length < 5) return json({ error: 'short' }, 400);
  if (String(b.website || '')) return json({ ok: true }); // honeypot
  const { h } = await who(request);
  const n = await env.DB.prepare('SELECT COUNT(*) AS c FROM contacts WHERE who = ? AND created > ?').bind(h, Date.now() - 864e5).first('c');
  if (n >= 5) return json({ error: 'limit' }, 429);
  await env.DB.prepare('INSERT INTO contacts (msg, reply, lang, page, who, created) VALUES (?, ?, ?, ?, ?, ?)')
    .bind(msg, reply, String(b.lang || '').slice(0, 8), String(b.page || '').slice(0, 200), h, Date.now()).run();
  waitUntil(tg(env, `✉️ 문의 (${b.lang || '?'})\n${msg}${b.reply ? '\n답장: ' + String(b.reply).slice(0, 200) : ''}`));
  return json({ ok: true });
}
