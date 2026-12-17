// Telegram alerts to the operator. Secrets: env.TG_TOKEN (bot token). The chat id is learned once
// through /api/tg-setup (after the operator sends /start to the bot) and kept in D1.
async function chatId(env) {
  await env.DB.prepare('CREATE TABLE IF NOT EXISTS kv (k TEXT PRIMARY KEY, v TEXT)').run();
  const r = await env.DB.prepare("SELECT v FROM kv WHERE k = 'tg_chat'").first();
  return r && r.v;
}
export async function tg(env, text) {
  try {
    if (!env.TG_TOKEN) return;
    const id = await chatId(env);
    if (!id) return;
    await fetch(`https://api.telegram.org/bot${env.TG_TOKEN.trim()}/sendMessage`, {
      method: 'POST', headers: { 'content-type': 'application/json' },
      body: JSON.stringify({ chat_id: id, text: text.slice(0, 3500), disable_web_page_preview: true }),
    });
  } catch (e) { /* alerts are best-effort */ }
}
// Photo alert with link buttons (url buttons need no webhook).
export async function tgPhoto(env, buf, type, caption, buttons) {
  try {
    if (!env.TG_TOKEN) return;
    const id = await chatId(env);
    if (!id) return;
    const f = new FormData();
    f.append('chat_id', id);
    f.append('caption', caption.slice(0, 1000));
    f.append('photo', new Blob([buf], { type: type || 'image/jpeg' }), 'report.jpg');
    if (buttons) f.append('reply_markup', JSON.stringify({ inline_keyboard: buttons }));
    const r = await fetch(`https://api.telegram.org/bot${env.TG_TOKEN.trim()}/sendPhoto`, { method: 'POST', body: f });
    if (!r.ok) await tg(env, caption + '\n(사진 전송 실패)\n' + buttons.flat().map(b => `${b.text} ${b.url}`).join('\n'));
  } catch (e) { /* alerts are best-effort */ }
}
export { chatId };
