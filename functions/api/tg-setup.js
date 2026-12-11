import { json } from './_lib.js';
import { chatId, tg } from './_tg.js';

// GET /api/tg-setup -> remembers the private chat that last sent /start to the bot.
// Works only while no chat is saved yet, so nobody else can take over the alerts later.
export async function onRequestGet({ env }) {
  if (!env.TG_TOKEN) return json({ ok: false, error: 'no_token' }, 503);
  if (await chatId(env)) return json({ ok: true, already: true });
  const r = await fetch(`https://api.telegram.org/bot${env.TG_TOKEN.trim()}/getUpdates`, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ offset: -20, timeout: 0, allowed_updates: ['message'] }), cache: 'no-store' }).then(x => x.json()).catch(e => ({ ok: false, description: String(e) }));
  if (!r || !r.ok) return json({ ok: false, error: 'telegram', detail: r && r.description }, 502);
  const msgs = (r && r.result || []).map(u => u.message).filter(m => m && m.chat && m.chat.type === 'private' && /^\/start/.test(m.text || ''));
  if (!msgs.length) {
    const me = await fetch(`https://api.telegram.org/bot${env.TG_TOKEN.trim()}/getMe`).then(x => x.json()).catch(() => ({}));
    return json({ ok: false, error: 'send_start_first', bot: me.result && me.result.username, updates: (r.result || []).length, wh: (await fetch(`https://api.telegram.org/bot${env.TG_TOKEN.trim()}/getWebhookInfo`).then(x => x.json()).catch(() => ({}))).result }, 409);
  }
  const id = String(msgs[msgs.length - 1].chat.id);
  await env.DB.prepare("INSERT OR REPLACE INTO kv (k, v) VALUES ('tg_chat', ?)").bind(id).run();
  await tg(env, 'Wherebusan 알림 연결 완료. 제보·문의·알림 신청이 들어오면 여기로 보내요.');
  return json({ ok: true });
}
