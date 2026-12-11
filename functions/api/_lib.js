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
}
