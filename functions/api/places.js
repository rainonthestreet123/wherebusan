import { json } from './_lib.js';

// GET /api/places?lang=en&type=food&lat=35.15&lng=129.16
// Korea Tourism Organization TourAPI (locationBasedList2), cached ~1 day per 100 m cell.
const SVC = { ko: 'KorService2', en: 'EngService2', ja: 'JpnService2', 'zh-TW': 'ChtService2' };
const CT = { ko: { food: 39, shop: 38 }, other: { food: 82, shop: 79 } };

export async function onRequestGet({ request, env, waitUntil }) {
  const u = new URL(request.url);
  const lang = SVC[u.searchParams.get('lang')] ? u.searchParams.get('lang') : 'en';
  const type = u.searchParams.get('type') === 'shop' ? 'shop' : 'food';
  const lat = Math.round(Number(u.searchParams.get('lat')) * 1000) / 1000;
  const lng = Math.round(Number(u.searchParams.get('lng')) * 1000) / 1000;
  if (!(lat > 34.85 && lat < 35.45 && lng > 128.7 && lng < 129.35)) return json([]);
  if (!env.TOUR_KEY) return json({ error: 'no_key' }, 503);

  const cacheKey = new Request(`https://cache.wherebusan/places/${lang}/${type}/${lat}/${lng}`);
  const cache = caches.default;
  const hit = await cache.match(cacheKey);
  if (hit) return hit;

  const key = env.TOUR_KEY.includes('%') ? env.TOUR_KEY : encodeURIComponent(env.TOUR_KEY);
  const ct = (lang === 'ko' ? CT.ko : CT.other)[type];
  const api = `https://apis.data.go.kr/B551011/${SVC[lang]}/locationBasedList2?serviceKey=${key}` +
    `&MobileOS=ETC&MobileApp=Wherebusan&_type=json&arrange=E&numOfRows=30&pageNo=1` +
    `&mapX=${lng}&mapY=${lat}&radius=2000&contentTypeId=${ct}`;
  let items = [];
  try {
    const r = await fetch(api, { cf: { cacheTtl: 0 } });
    const d = await r.json();
    let it = d?.response?.body?.items?.item || [];
    if (!Array.isArray(it)) it = [it];
    items = it.map(x => ({
      id: String(x.contentid), title: x.title, addr: [x.addr1, x.addr2].filter(Boolean).join(' '),
      lat: Number(x.mapy), lng: Number(x.mapx), img: x.firstimage2 || x.firstimage || '', tel: x.tel || ''
    })).filter(x => x.lat && x.lng);
  } catch (e) {
    return json({ error: 'upstream' }, 502);
  }
  const res = new Response(JSON.stringify(items), { headers: { 'content-type': 'application/json', 'cache-control': 'public, max-age=86400' } });
  waitUntil(cache.put(cacheKey, res.clone()));
  return res;
}
