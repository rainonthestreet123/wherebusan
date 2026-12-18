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
// No photo sending: report photos and locations stay in D1; alerts carry only a signed review link (see /api/mod).
export { chatId };
