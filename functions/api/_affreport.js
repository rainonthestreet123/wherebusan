// Pure helpers for the weekly report (no D1, no fetch) so they can be tested in CI: node tools/test_report.mjs
// pvRows: [{path, n}] real views per page (js: beacon rows, prefix stripped), affRows: [{a: "link@page" | "link" | "host", n}] affiliate clicks,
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

// One row per page. Totals use a fixed denominator: pages whose HTML carries an affiliate row (`pages`).
// Clicks from other pages (e.g. the app's transit tab) are kept, but counted apart so a week with or
// without such a click does not change which pages the totals cover.
export function pageTable(pvRows, affRows, AFF, pages) {
  const pv = new Map(pvRows.map(r => [r.path, Number(r.n)]));
  const { by, old, unknown } = clicksByPage(affRows, AFF);
  const fixed = new Set(pages);
  const row = path => {
    const v = pv.get(path) || 0, c = by.get(path) || 0;
    return { path, pv: v, clicks: c, rate: v ? c / v : null, small: v > 0 && v < 20 };
  };
  const order = (x, y) => y.pv - x.pv || y.clicks - x.clicks || (x.path < y.path ? -1 : 1);
  const rows = [...fixed].map(row).sort(order);
  const extra = [...by.keys()].filter(p => !fixed.has(p)).map(row).sort(order);
  const sum = (list, k) => list.reduce((s, r) => s + r[k], 0);
  return {
    rows, extra, old, unknown,
    pv: sum(rows, 'pv'), clicks: sum(rows, 'clicks'),
    extraClicks: sum(extra, 'clicks'),
    zeroClick20: rows.filter(r => r.pv >= 20 && r.clicks === 0).length,
    noViews: rows.filter(r => r.pv === 0).length,
  };
}

// Telegram lines. "열람당 클릭" is beacon clicks / real-view events (two different event streams, can pass 100%) — not a visitor conversion or purchase rate.
// countsOnly: the week starts before both beacons were in place (CMP_FROM in report.js), so no ratios at all.
export function pageLines(t, top = 5, countsOnly = false) {
  if (!t.rows.length && !t.extra.length) return '';
  const pct = r => r.rate === null ? '-' : (r.rate * 100).toFixed(1) + '%';
  const out = [`제휴 페이지 ${t.rows.length}곳: 실제 열람 ${t.pv} · 비콘 클릭 ${t.clicks}` + (countsOnly ? ' (비교 가능 기간 전이라 비율 생략)' : t.pv >= 20 ? ` · 열람당 클릭 ${(t.clicks / t.pv * 100).toFixed(1)}% (이벤트 비율)` : t.pv ? ' (표본 적음, 비율 생략)' : '')];
  for (const r of t.rows.slice(0, top).filter(r => r.pv || r.clicks)) {
    out.push(`  ${r.path} 열람 ${r.pv} · 클릭 ${r.clicks}` + (countsOnly ? '' : r.small ? ' (표본 적음, 비율 생략)' : ` · ${pct(r)}`));
  }
  const notes = [];
  if (t.zeroClick20 && !countsOnly) notes.push(`열람 20 이상인데 클릭 0: ${t.zeroClick20}곳`);
  if (t.noViews) notes.push(`열람 0: ${t.noViews}곳`);
  if (t.extra.length) notes.push(`목록 밖 페이지 클릭 ${t.extraClicks} (${t.extra.slice(0, 3).map(r => `${r.path} ${r.clicks}`).join(', ')})`);
  if (t.unknown) notes.push(`출처 페이지 없음/? 클릭 ${t.unknown}`);
  if (t.old) notes.push(`구 방식(호스트만) 클릭 ${t.old}`);
  if (notes.length) out.push('  ' + notes.join(' · '));
  return out.join('\n');
}
