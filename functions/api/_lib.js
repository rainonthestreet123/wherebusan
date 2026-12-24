// Shared helpers for the report API. Binding: env.DB (D1).
export const TYPES = ['toilet', 'bin', 'food'];
export const inBusan = (la, lo) => la > 34.85 && la < 35.45 && lo > 128.7 && lo < 129.35;
export const json = (d, s = 200) => new Response(JSON.stringify(d), { status: s, headers: { 'content-type': 'application/json', 'cache-control': 'no-store' } });
// Tables in the identifier v1 layout (see _ident.js). Only called by writes that already passed ident(), i.e. after
// the migration, so it never meets the old layout. CREATE IF NOT EXISTS keeps it a no-op on a migrated database.
export const SCHEMA = [
  'CREATE TABLE IF NOT EXISTS kv (k TEXT PRIMARY KEY, v TEXT)',
  'CREATE TABLE IF NOT EXISTS spots (id INTEGER PRIMARY KEY AUTOINCREMENT, type TEXT NOT NULL, lat REAL NOT NULL, lng REAL NOT NULL, photo BLOB, created INTEGER NOT NULL, yes INTEGER NOT NULL DEFAULT 0, no INTEGER NOT NULL DEFAULT 0, ok INTEGER NOT NULL DEFAULT 1, own TEXT, rl TEXT)',
  'CREATE INDEX IF NOT EXISTS spots_rl ON spots (rl, created)',
  'CREATE TABLE IF NOT EXISTS votes (spot INTEGER NOT NULL, dk TEXT NOT NULL, v INTEGER NOT NULL, PRIMARY KEY (spot, dk))',
  'CREATE TABLE IF NOT EXISTS tags (pid TEXT NOT NULL, dk TEXT NOT NULL, k TEXT NOT NULL, v INTEGER NOT NULL, ts INTEGER NOT NULL, rl TEXT, PRIMARY KEY (pid, dk, k))',
  'CREATE INDEX IF NOT EXISTS tags_rl ON tags (rl, ts)',
  'CREATE TABLE IF NOT EXISTS subs (email TEXT NOT NULL, topic TEXT NOT NULL, lang TEXT, ts INTEGER NOT NULL, rl TEXT, PRIMARY KEY (email, topic))',
  'CREATE TABLE IF NOT EXISTS contacts (id INTEGER PRIMARY KEY AUTOINCREMENT, msg TEXT NOT NULL, reply TEXT, lang TEXT, page TEXT, created INTEGER NOT NULL, rl TEXT)',
];
export async function ensure(db) {
  await db.batch(SCHEMA.map(q => db.prepare(q)));
}
// Signed approve/reject links for the operator's Telegram alert. Key = the bot token (a secret only the server has).
export async function sig(env, id, a) {
  const k = await crypto.subtle.importKey('raw', new TextEncoder().encode('mod|' + (env.TG_TOKEN || '').trim()), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  const b = await crypto.subtle.sign('HMAC', k, new TextEncoder().encode(id + ':' + a));
  return [...new Uint8Array(b)].slice(0, 16).map(x => x.toString(16).padStart(2, '0')).join('');
}
