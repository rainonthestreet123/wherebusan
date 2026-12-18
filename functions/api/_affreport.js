// Pure helpers for the weekly report (no D1, no fetch) so they can be tested in CI: node tools/test_report.mjs
// pvRows: [{path, n}] human page views, affRows: [{a: "link@page" | "link" | "host", n}] affiliate clicks,
// AFF: {link: label}, pages: paths whose HTML carries an affiliate row (generated _affpages.js).

// Clicks per page, plus what had to be left out (old host-only rows, unknown links, "?" pages).
export function clicksByPage(affRows, AFF) {
  const by = new Map();
  let old = 0, unknown = 0;
  for (const { a, n } of affRows) {
    const at = a.indexOf('@');
    const link = at < 0 ? a : a.slice(0, at), page = at < 0 ? '' : a.slice(at + 1);
    if (!Object.prototype.hasOwnProperty.call(AFF, link)) { old += Number(n); continue; }  // host-only rows from before 12-17
    if (!page || page === '?') { unknown += Number(n); continue; }  // link known, page not recorded or not a real page
    by.set(page, (by.get(page) || 0) + Number(n));
  }
  return { by, old, unknown };
}

// One row per page that shows an affiliate link or got a click: PV, clicks, clicks per view.
export function pageTable(pvRows, affRows, AFF, pages) {
  const pv = new Map(pvRows.map(r => [r.path, Number(r.n)]));
  const { by, old, unknown } = clicksByPage(affRows, AFF);
  const paths = new Set([...pages, ...by.keys()]);  // a click from a page not in the list still counts (e.g. the app's transit tab)
  const rows = [...paths].map(path => {
    const v = pv.get(path) || 0, c = by.get(path) || 0;
    return { path, pv: v, clicks: c, rate: v ? c / v : null, small: v > 0 && v < 20 };
  });
  rows.sort((x, y) => y.pv - x.pv || y.clicks - x.clicks || (x.path < y.path ? -1 : 1));
  const sum = (k) => rows.reduce((s, r) => s + r[k], 0);
  return {
    rows, old, unknown,
    pv: sum('pv'), clicks: sum('clicks'),
    zeroClick20: rows.filter(r => r.pv >= 20 && r.clicks === 0).length,
    noViews: rows.filter(r => r.pv === 0).length,
  };
}

// Telegram lines. "조회당 제휴 클릭" is clicks / views (can pass 100% with repeat clicks) — not a purchase rate.
export function pageLines(t, top = 5) {
  if (!t.rows.length) return '';
  const pct = r => r.rate === null ? '-' : (r.rate * 100).toFixed(1) + '%';
  const out = [`제휴 페이지 ${t.rows.length}곳: 조회 ${t.pv} · 제휴 클릭 ${t.clicks}` + (t.pv ? ` · 조회당 제휴 클릭 ${(t.clicks / t.pv * 100).toFixed(1)}%` : '')];
  for (const r of t.rows.slice(0, top).filter(r => r.pv || r.clicks)) {
    out.push(`  ${r.path} 조회 ${r.pv} · 클릭 ${r.clicks} · ${pct(r)}${r.small ? ' (표본 적음)' : ''}`);
  }
  const notes = [];
  if (t.zeroClick20) notes.push(`조회 20 이상인데 클릭 0: ${t.zeroClick20}곳`);
  if (t.noViews) notes.push(`조회 0: ${t.noViews}곳`);
  if (t.unknown) notes.push(`출처 페이지 없음/? 클릭 ${t.unknown}`);
  if (t.old) notes.push(`구 방식(호스트만) 클릭 ${t.old}`);
  if (notes.length) out.push('  ' + notes.join(' · '));
  return out.join('\n');
}
