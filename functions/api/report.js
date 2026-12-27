import AFF from './_affmap.js';
import AFFPAGES from './_affpages.js';
import { pageTable, pageLines } from './_affreport.js';

// aff rows: "link@page" (since 12-18), or older "link" / "host" without a page.
function affLine(rows, total) {
  if (!total) return '제휴 비콘 클릭(추정) 0회';
  const byLink = {}, byPair = [];
  let old = 0;
  for (const r of rows) {
    const [link, page] = r.a.split('@');
    if (!(link in AFF)) { old += r.n; continue; }  // host-only rows from before 12-17
    byLink[AFF[link]] = (byLink[AFF[link]] || 0) + r.n;
    if (page) byPair.push([`${AFF[link]} ← ${page}`, r.n]);
  }
  const top = (o, k) => o.sort((x, y) => y[1] - x[1]).slice(0, k).map(([a, n]) => `${a} ${n}`);
  const out = [`제휴 비콘 클릭(추정) ${total}회` + (Object.keys(byLink).length ? ' (' + top(Object.entries(byLink), 6).join(', ') + ')' : '')];
  if (byPair.length) out.push('  어디서 눌렸나: ' + top(byPair, 5).join(', '));
  if (old) out.push(`  구 방식(호스트만, 링크 구분 없음) ${old}`);
  return out.join('\n');
}
import { tg } from './_tg.js';
// Arrivals from outside the site by source category (AI assistants listed first).
const AI = ['chatgpt', 'perplexity', 'gemini', 'copilot', 'claude'];
function refLine(rows, from) {
  const partial = from < '2026-12-19';  // counting started on 2026-12-18 (UTC); a week that starts earlier is partial
  if (!rows.length) return '외부 유입 추정: 0건' + (partial ? ' (집계는 2026-12-18부터라 일부 기간)' : '');
  const m = Object.fromEntries(rows.map(r => [r.r, r.n]));
  const ai = AI.filter(k => m[k]).map(k => `${k} ${m[k]}`), ai_n = AI.reduce((s, k) => s + (m[k] || 0), 0);
  const rest = rows.filter(r => !AI.includes(r.r)).map(r => `${r.r} ${r.n}`);
  return `외부 유입 추정(조회 횟수, 방문자·구매 아님${partial ? ', 집계 시작 주라 일부 기간' : ''}): AI ${ai_n}` + (ai.length ? ` (${ai.join(', ')})` : '') + (rest.length ? ` · ${rest.join(', ')}` : '');
}
// Weekly summary to the operator's Telegram. Triggered by GitHub Actions every Monday; sends at most once per 2 days.
const ago = d => new Date(Date.now() - d * 864e5).toISOString().slice(0, 10);

async function tp(env) {
  if (!env.TP_TOKEN) return null;
  const h = { 'X-Access-Token': env.TP_TOKEN.trim() };
  try {
    const b = await (await fetch('https://api.travelpayouts.com/finance/v2/get_user_balance', { headers: h })).json();
    const a = await (await fetch('https://api.travelpayouts.com/finance/v2/get_user_actions_affecting_balance?currency=usd&limit=50', { headers: h })).json();
    const since = Date.now() - 7 * 864e5;
    const acts = (a.actions || a.data || []).filter(x => Date.parse(x.date || x.created_at || 0) >= since);
    const week = acts.reduce((s, x) => s + (+(x.amount || x.usd || 0) || 0), 0);
    return { bal: b.balance && b.balance.usd, week: week.toFixed(2), n: acts.length };
  } catch (e) { return { err: String(e).slice(0, 80) }; }
}

export async function onRequestGet({ env }) {
  const db = env.DB;
  // No auth: only send on Monday (KST) so an early call by someone else can't block the scheduled one.
  const kst = new Date(Date.now() + 9 * 36e5);
  if (kst.getUTCDay() !== 1 || kst.getUTCHours() < 9) return new Response('only on Mondays', { status: 200 });
  await db.prepare('CREATE TABLE IF NOT EXISTS kv (k TEXT PRIMARY KEY, v TEXT)').run();
  const last = await db.prepare("SELECT v FROM kv WHERE k = 'rep_last'").first();
  if (last && Date.now() - +last.v < 2 * 864e5) return new Response('already sent this week', { status: 200 });
  await db.prepare('CREATE TABLE IF NOT EXISTS pv (day TEXT NOT NULL, path TEXT NOT NULL, cc TEXT NOT NULL, n INTEGER NOT NULL, PRIMARY KEY (day, path, cc))').run();
  // Page views and clicks use whole UTC days: this week = [d7, today), last week = [d14, d7). Today is still running, so it is left out.
  const today = ago(0), d7 = ago(7), d14 = ago(14);
  const W = "day >= ? AND day < ?";
  const q = (sql, ...b) => db.prepare(sql).bind(...b);
  const SEEN_FROM = '2026-12-25';  // real-view beacon started (UTC, part day)
  // First full UTC day with both the real-view beacon and the filtered affiliate beacon (#68 shipped 2026-12-27 UTC).
  // Weeks that start earlier show counts only: their clicks include pre-filter rows and their views a part day.
  const CMP_FROM = '2026-12-28';
  const H = "path NOT LIKE 'aff:%' AND path NOT LIKE 'ref:%' AND path NOT LIKE 'js:%' AND path <> 'bot:'";
  const [tot, prev, cc, pages, aff, bots, allPages, refs, seen, seenPrev] = await db.batch([
    q(`SELECT COALESCE(SUM(n),0) n FROM pv WHERE ${W} AND ${H}`, d7, today),
    q(`SELECT COALESCE(SUM(n),0) n FROM pv WHERE ${W} AND ${H}`, d14, d7),
    q(`SELECT cc, SUM(n) n FROM pv WHERE ${W} AND ${H} GROUP BY cc ORDER BY n DESC LIMIT 4`, d7, today),
    q(`SELECT substr(path,4) path, SUM(n) n FROM pv WHERE ${W} AND path LIKE 'js:%' GROUP BY path ORDER BY n DESC LIMIT 5`, d7, today),
    q(`SELECT substr(path,5) a, SUM(n) n FROM pv WHERE ${W} AND path LIKE 'aff:%' GROUP BY path ORDER BY n DESC`, d7, today),
    q(`SELECT COALESCE(SUM(n),0) n FROM pv WHERE ${W} AND path = 'bot:'`, d7, today),
    q(`SELECT substr(path,4) path, SUM(n) n FROM pv WHERE ${W} AND path LIKE 'js:%' GROUP BY path`, d7, today),
    q(`SELECT substr(path,5) r, SUM(n) n FROM pv WHERE ${W} AND path LIKE 'ref:%' GROUP BY path ORDER BY n DESC`, d7, today),
    q(`SELECT COALESCE(SUM(n),0) n FROM pv WHERE ${W} AND path LIKE 'js:%'`, d7, today),
    q(`SELECT COALESCE(SUM(n),0) n FROM pv WHERE ${W} AND path LIKE 'js:%'`, d14, d7),
  ]);
  const n = tot.results[0].n, p = prev.results[0].n;
  const one = async (sql, ...b) => { try { return (await q(sql, ...b).first()).c; } catch (e) { return 0; } };
  const since = Date.now() - 7 * 864e5;
  const hearts = await one("SELECT COUNT(*) c FROM tags WHERE k = 'heart' AND ts >= ?", since);
  const rates = await one("SELECT COUNT(*) c FROM tags WHERE k <> 'heart' AND ts >= ?", since);
  const subs = await one('SELECT COUNT(*) c FROM subs WHERE ts >= ?', since);
  const subsAll = await one('SELECT COUNT(*) c FROM subs');
  const spW = await one('SELECT COUNT(*) c FROM spots WHERE ok <> -9 AND created >= ?', since);
  const spAll = await one('SELECT COUNT(*) c FROM spots WHERE ok <> -9');
  const spWait = await one('SELECT COUNT(*) c FROM spots WHERE ok = 0');
  const spHid = await one('SELECT COUNT(*) c FROM spots WHERE ok = -1 OR no >= yes + 3');
  const votes = await one('SELECT COUNT(*) c FROM votes');
  const affN = aff.results.reduce((s, r) => s + r.n, 0);
  const t = await tp(env);
  const pct = x => n ? Math.round(x / n * 100) + '%' : '0%';
  const lines = [
    `📊 Wherebusan 주간 리포트 (UTC ${d7} ~ ${ago(1)}, 완결된 7일)`,
    `서버 조회(봇 거른 뒤, 크롤러 섞임) ${n}회 (그 전 7일 ${p}회) · 걸러낸 봇 ${bots.results[0].n}회 (조회 수, 방문자 수 아님)`,
    // Real-view beacon started 2026-12-25 (UTC, part day): weeks that start before it are partial, and no week-on-week
    // comparison is shown until both weeks are fully inside the counted period.
    `실제 열람(화면에 2초 이상, 스크립트 실행, 이벤트 수) ${seen.results[0].n}회` + (d7 <= SEEN_FROM ? ` (집계 시작 ${SEEN_FROM}, 일부 기간)` : d14 <= SEEN_FROM ? ' (지난주는 집계 전이거나 일부 기간이라 비교 없음)' : ` (그 전 7일 ${seenPrev.results[0].n}회)`),
    cc.results.length ? '국가(서버 조회 기준): ' + cc.results.map(r => `${r.cc} ${pct(r.n)}`).join(', ') : '',
    pages.results.length ? '많이 본 페이지(실제 열람):\n' + pages.results.map(r => `  ${r.path} ${r.n}`).join('\n') : '',
    refLine(refs.results, d7),
    affLine(aff.results, affN),
    pageLines(pageTable(allPages.results, aff.results, AFF, AFFPAGES), 5, d7 < CMP_FROM),
    `(아래는 최근 7×24시간) 하트 ${hearts} · 평가 ${rates} · 알림 신청 ${subs} (누적 ${subsAll})`,
    `제보 이번 주 ${spW} (누적 ${spAll}) · 검수 대기 ${spWait} · 숨김 ${spHid} · 투표 누적 ${votes}`,
    t ? (t.err ? `Travelpayouts 조회 실패: ${t.err}` : `Travelpayouts 잔고 $${t.bal} · 최근 7일 +$${t.week} (잔고 변동 ${t.n}건, 구매 건수 아님)`) : 'Travelpayouts: 토큰 미등록',
    '서치콘솔: https://search.google.com/search-console?resource_id=https://wherebusan.com/',
  ].filter(Boolean);
  await tg(env, lines.join('\n'));
  await db.prepare("INSERT OR REPLACE INTO kv (k, v) VALUES ('rep_last', ?)").bind(String(Date.now())).run();
  return new Response('sent', { status: 200 });
}
