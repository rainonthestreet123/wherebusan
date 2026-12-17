// Shared helpers for the report API. Binding: env.DB (D1).
export const TYPES = ['toilet', 'bin', 'food'];
export const inBusan = (la, lo) => la > 34.85 && la < 35.45 && lo > 128.7 && lo < 129.35;
export const json = (d, s = 200) => new Response(JSON.stringify(d), { status: s, headers: { 'content-type': 'application/json', 'cache-control': 'no-store' } });
export async function who(req) {
  const ip = req.headers.get('cf-connecting-ip') || '0';
  const day = new Date().toISOString().slice(0, 10);
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(ip + '|wherebusan'));
  const h = [...new Uint8Array(buf)].slice(0, 12).map(b => b.toString(16).padStart(2, '0')).join('');
  return { h, day };
}
export async function ensure(db) {
  await db.batch([
    db.prepare('CREATE TABLE IF NOT EXISTS spots (id INTEGER PRIMARY KEY AUTOINCREMENT, type TEXT NOT NULL, lat REAL NOT NULL, lng REAL NOT NULL, photo BLOB, who TEXT, created INTEGER NOT NULL, yes INTEGER NOT NULL DEFAULT 0, no INTEGER NOT NULL DEFAULT 0)'),
    db.prepare('CREATE TABLE IF NOT EXISTS votes (spot INTEGER NOT NULL, who TEXT NOT NULL, v INTEGER NOT NULL, PRIMARY KEY (spot, who))'),
    db.prepare('CREATE INDEX IF NOT EXISTS spots_who ON spots (who, created)'),
  ]);
  // ok: 0 = waiting for the operator, 1 = shown, -1 = rejected. Rows from before review existed were already public, so they default to 1.
  try { await db.prepare('ALTER TABLE spots ADD COLUMN ok INTEGER NOT NULL DEFAULT 1').run(); } catch (e) { /* column exists */ }
}
// Signed approve/reject links for the operator's Telegram alert. Key = the bot token (a secret only the server has).
export async function sig(env, id, a) {
  const k = await crypto.subtle.importKey('raw', new TextEncoder().encode('mod|' + (env.TG_TOKEN || '').trim()), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  const b = await crypto.subtle.sign('HMAC', k, new TextEncoder().encode(id + ':' + a));
  return [...new Uint8Array(b)].slice(0, 16).map(x => x.toString(16).padStart(2, '0')).join('');
}
