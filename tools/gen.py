"""Build the Wherebusan static site: language homes, area pages, sitemap.

Run from the repo root:  python3 tools/gen.py
Reads tools/index.src.html, tools/icons.json, toilets.json. Writes index.html,
<lang>/index.html, <lang>/<area>/index.html, sitemap.xml, robots.txt.
"""
import html, json, math, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import shopping, oliveyoung, guides, winter, pages_extra as px
from urllib.parse import quote

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = 'https://wherebusan.com'
LANGS = ['en', 'zh-TW', 'ja', 'ko']
SLUG = {'en': 'en', 'zh-TW': 'zh-tw', 'ja': 'ja', 'ko': 'ko'}
HREFLANG = {'en': 'en', 'zh-TW': 'zh-Hant', 'ja': 'ja', 'ko': 'ko'}

AREAS = {
    'haeundae': ([35.1587, 129.1604], {'en': 'Haeundae Beach', 'zh-TW': '海雲台海水浴場', 'ja': '海雲台海水浴場', 'ko': '해운대해수욕장'}),
    'gwangalli': ([35.1532, 129.1186], {'en': 'Gwangalli Beach', 'zh-TW': '廣安里海水浴場', 'ja': '広安里海水浴場', 'ko': '광안리해수욕장'}),
    'seomyeon': ([35.1578, 129.0600], {'en': 'Seomyeon Station', 'zh-TW': '西面站', 'ja': '西面駅', 'ko': '서면역'}),
    'busan-station': ([35.1151, 129.0422], {'en': 'Busan Station', 'zh-TW': '釜山站', 'ja': '釜山駅', 'ko': '부산역'}),
    'nampo': ([35.0980, 129.0300], {'en': 'Nampo-dong & BIFF Square', 'zh-TW': '南浦洞・BIFF廣場', 'ja': '南浦洞・BIFF広場', 'ko': '남포동·BIFF광장'}),
    'jagalchi': ([35.0966, 129.0306], {'en': 'Jagalchi Market', 'zh-TW': '札嘎其市場', 'ja': 'チャガルチ市場', 'ko': '자갈치시장'}),
    'gamcheon': ([35.0975, 129.0106], {'en': 'Gamcheon Culture Village', 'zh-TW': '甘川洞文化村', 'ja': '甘川洞文化村', 'ko': '감천문화마을'}),
    'huinnyeoul': ([35.0782, 129.0450], {'en': 'Huinnyeoul Culture Village', 'zh-TW': '白淺灘文化村', 'ja': '白瀬文化村', 'ko': '흰여울문화마을'}),
    'songdo': ([35.0758, 129.0170], {'en': 'Songdo Beach', 'zh-TW': '松島海水浴場', 'ja': '松島海水浴場', 'ko': '송도해수욕장'}),
    'taejongdae': ([35.0566, 129.0835], {'en': 'Taejongdae', 'zh-TW': '太宗台', 'ja': '太宗台', 'ko': '태종대'}),
    'centum': ([35.1690, 129.1300], {'en': 'Centum City', 'zh-TW': '센텀城 Centum City', 'ja': 'センタムシティ', 'ko': '센텀시티'}),
    'songjeong': ([35.1786, 129.1997], {'en': 'Songjeong Beach', 'zh-TW': '松亭海水浴場', 'ja': '松亭海水浴場', 'ko': '송정해수욕장'}),
    'haedong-yonggungsa': ([35.1883, 129.2233], {'en': 'Haedong Yonggungsa Temple', 'zh-TW': '海東龍宮寺', 'ja': '海東龍宮寺', 'ko': '해동용궁사'}),
    'gimhae-airport': ([35.1734, 128.9468], {'en': 'Gimhae International Airport', 'zh-TW': '金海國際機場', 'ja': '金海国際空港', 'ko': '김해국제공항'}),
}
AREAS['centum'][1]['zh-TW'] = 'Centum City 新世界百貨'

TY = {'en': ['Public toilet', 'Open toilet (in a building)', 'Portable toilet', 'Mobile toilet'],
      'zh-TW': ['公共廁所', '開放廁所', '簡易廁所', '移動廁所'],
      'ja': ['公衆トイレ', '開放トイレ', '簡易トイレ', '移動式トイレ'],
      'ko': ['공중화장실', '개방화장실', '간이화장실', '이동화장실']}

TX = {
    'en': dict(
        home_title='Wherebusan — Busan travel essentials: toilets, transport cards, taxis, luggage',
        home_desc='Busan travel essentials in one place: the nearest of 2,500+ public toilets, metro tickets and T-money, taxis, luggage storage, paying by card and getting in from Gimhae Airport.',
        title='Public toilets near {a}, Busan — Wherebusan',
        desc='The nearest public toilets around {a}, Busan, with a map, walking time, opening hours and accessible stalls. {n} toilets within 1 km, from Busan City open data.',
        h1='Public toilets near {a}', intro='{n} public toilets within 1 km of {a} (straight-line distance). The closest is about {m} on foot, estimated from distance.',
        list='Closest toilets', areas='Popular areas in Busan', h24='Open 24h', acc='Accessible', walk='{m} min walk',
        home_h1='Busan travel essentials'),
    'zh-TW': dict(
        home_title='Wherebusan — 釜山自由行實用攻略：廁所、交通卡、叫車、寄放行李',
        home_desc='釜山自由行實用資訊一次看：2,500 多間公共廁所、地鐵車票與 T-money、叫計程車、寄放行李、刷卡付款、金海機場到市區。',
        title='{a}附近的公共廁所｜釜山 Wherebusan',
        desc='釜山{a}周邊最近的公共廁所，附地圖、步行時間、開放時間與無障礙資訊。1 公里內共 {n} 間，資料來自釜山市公開資料。',
        h1='{a}附近的公共廁所', intro='{a} 1 公里內（直線距離）有 {n} 間公共廁所，最近的依距離估算步行約 {m}。',
        list='最近的廁所', areas='釜山熱門地區', h24='24小時', acc='無障礙', walk='步行 {m} 分鐘',
        home_h1='釜山自由行實用攻略'),
    'ja': dict(
        home_title='Wherebusan — 釜山旅行の実用ガイド：トイレ・交通カード・タクシー・荷物預け',
        home_desc='釜山旅行の困ったをまとめて解決：約2,500か所の公衆トイレ、地下鉄のきっぷとT-money、タクシー、荷物預け、カード払い、金海空港から市内へ。',
        title='{a}近くの公衆トイレ｜釜山 Wherebusan',
        desc='釜山・{a}周辺のいちばん近い公衆トイレを地図・徒歩時間・利用時間つきで。1km以内に{n}か所、釜山市の公開データより。',
        h1='{a}近くの公衆トイレ', intro='{a}から1km以内（直線距離）に公衆トイレが{n}か所。いちばん近いのは距離から見て徒歩約{m}です。',
        list='近くのトイレ', areas='釜山の人気エリア', h24='24時間', acc='多目的トイレ', walk='徒歩{m}分',
        home_h1='釜山旅行の実用ガイド'),
    'ko': dict(
        home_title='Wherebusan — 부산 여행 실전 가이드: 화장실, 교통카드, 택시, 짐보관',
        home_desc='부산 여행 막힐 때 한 번에: 공중화장실 2,500여 곳, 지하철 승차권·티머니, 택시, 짐보관, 카드 결제, 김해공항에서 시내 가는 법.',
        title='{a} 근처 공중화장실 | 부산 Wherebusan',
        desc='부산 {a} 주변에서 가장 가까운 공중화장실을 지도·도보 시간·운영시간과 함께. 1km 안에 {n}곳, 부산시 공공데이터 기준.',
        h1='{a} 근처 공중화장실', intro='{a}에서 1km 안(직선거리)에 공중화장실이 {n}곳 있어요. 가장 가까운 곳은 거리로 따지면 걸어서 약 {m}이에요.',
        list='가까운 화장실', areas='부산 인기 지역', h24='24시간', acc='장애인 화장실', walk='걸어서 {m}분',
        home_h1='부산 여행 실전 가이드'),
}
MINWORD = {'en': '{m} min', 'zh-TW': '{m} 分鐘', 'ja': '{m}分', 'ko': '{m}분'}

e = html.escape


def dist(a, b, c, d):
    r = math.pi / 180
    x = (d - b) * r * math.cos((a + c) / 2 * r)
    y = (c - a) * r
    return math.hypot(x, y) * 6371e3


def alternates(path_tail):
    out = [f'<link rel="alternate" hreflang="{HREFLANG[l]}" href="{BASE}/{SLUG[l]}/{path_tail}">' for l in LANGS]
    out.append(f'<link rel="alternate" hreflang="x-default" href="{BASE}/{path_tail and "en/" + path_tail or ""}">')
    return '\n'.join(out)


def head(lang, title, desc, url, path_tail, ld=None):
    h = [f'<title>{e(title)}</title>', f'<meta name="description" content="{e(desc)}">',
         '<meta name="theme-color" content="#14161a">', '<meta name="msvalidate.01" content="6FAFFB70A7333F21DC9D3DC82D5B3DA5">', f'<link rel="canonical" href="{url}">',
         alternates(path_tail), f'<meta property="og:title" content="{e(title)}">',
         f'<meta property="og:description" content="{e(desc)}">', f'<meta property="og:url" content="{url}">',
         '<meta property="og:type" content="website">', '<meta property="og:site_name" content="Wherebusan">',
         f'<meta property="og:image" content="{BASE}/icons/icon-512.png">', '<meta name="twitter:card" content="summary">']
    if ld:
        h.append('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>')
    return '\n'.join(h)


AIRNOTE = {'ko': '김해공항 국제선·국내선 터미널 안에는 층마다 화장실이 있어요. 아래 목록은 터미널 밖 공중화장실이에요.', 'zh-TW': '金海機場國際線、國內線航廈每層樓都有廁所。下面列出的是航廈外的公共廁所。', 'ja': '金海空港の国際線・国内線ターミナルには各階にトイレがあります。下のリストはターミナルの外の公衆トイレです。', 'en': 'Gimhae Airport’s international and domestic terminals have toilets on every floor. The list below covers public toilets outside the terminals.'}
CTA = {'ko': '근처 화장실·역 바로 찾기', 'zh-TW': '馬上找附近的廁所和車站', 'ja': '近くのトイレと駅をすぐ探す', 'en': 'Find the nearest toilet and station'}
GL_H = {'ko': '여행 가이드', 'zh-TW': '旅遊指南', 'ja': '旅行ガイド', 'en': 'Travel guides'}
MORE = {'ko': '더 보기', 'zh-TW': '查看更多', 'ja': 'もっと見る', 'en': 'Show more'}


def _fold(lang, items, n=5):
    if len(items) <= n + 1:
        return ''.join(items)
    return ''.join(items[:n]) + (f'<details class="more"><summary class="row"><span class="rt"><b>{e(MORE[lang])} ({len(items) - n})</b></span></summary>'
                                 + ''.join(items[n:]) + '</details>')


def area_links(lang):
    tx = TX[lang]
    rows = [f'<a class="row" href="/{SLUG[lang]}/{k}/"><span class="rt"><b>{e(n[lang])}</b></span><span class="chev"></span></a>'
            for k, (c, n) in AREAS.items()]
    order = guides.ORDER[lang]
    gs = sorted(guides.GUIDES, key=lambda g: order.index(g['slug']) if g['slug'] in order else 99)
    gl = [f'<a class="row" href="/{SLUG[lang]}/guide/{g["slug"]}/"><span class="rt"><b>{e(guides.NAMES[g["slug"]][lang])}</b></span><span class="chev"></span></a>' for g in gs]
    gl += [f'<a class="row" href="/{SLUG[lang]}/shopping/"><span class="rt"><b>{e(shopping.SHOP_LINK[lang])}</b></span><span class="chev"></span></a>',
           f'<a class="row" href="/{SLUG[lang]}/olive-young/"><span class="rt"><b>{e(oliveyoung.OY_LINK[lang])}</b></span><span class="chev"></span></a>']
    return (f'<div class="list" id="gl"><div class="sh"><h2>{e(GL_H[lang])}</h2></div><nav class="rows">{_fold(lang, gl)}</nav></div>'
            f'<div class="list"><div class="sh"><h2>{e(tx["areas"])}</h2></div><nav class="rows">{_fold(lang, rows)}</nav></div>')


AFF = {'ko': '일부 링크는 제휴 링크예요. 링크로 구매하면 Wherebusan에 수수료가 들어가고, 가격은 똑같아요.',
       'zh-TW': '部分連結為合作連結。透過連結購買，Wherebusan 會獲得佣金，價格不變。',
       'ja': '一部はアフィリエイトリンクです。リンクから購入すると Wherebusan に手数料が入りますが、価格は変わりません。',
       'en': 'Some links are affiliate links. If you buy through them, Wherebusan earns a commission at no extra cost to you.'}
SPON = {'ko': '제휴', 'zh-TW': '合作', 'ja': 'PR', 'en': 'Sponsored'}

def aff_row(lang, k):
    k, _, alt = k.partition('/')  # 'gjtour/plan': same link, wording from guides.AFF_ALT for that spot
    au, at = guides.AFFS[k]
    au = au[lang] if isinstance(au, dict) else au
    n, d = guides.AFF_ALT[(k, alt)][lang] if alt else at[lang]
    return (f'<a class="row" href="{au}" target="_blank" rel="noopener sponsored"><span class="rt"><b>{e(n)} <span class="chip">{e(SPON[lang])}</span></b>'
            f'<small>{e(d)}</small></span><span class="chev"></span></a>')



HOTEL_AREAS = {'haeundae', 'seomyeon', 'busan-station', 'nampo', 'gwangalli', 'jagalchi', 'centum'}
# Area pages where a different affiliate row fits better than lodging: arrivals at the airport want a ride, not a hotel list.
AREA_AFF = {'gimhae-airport': 'transfer'}


def main():
    src = (ROOT / 'tools/index.src.html').read_text(encoding='utf-8')
    icons = json.loads((ROOT / 'tools/icons.json').read_text())
    toi = json.loads((ROOT / 'toilets.json').read_text(encoding='utf-8'))
    areas_js = json.dumps({k: {'c': c, 'n': n} for k, (c, n) in AREAS.items()}, ensure_ascii=False)
    base = src.replace('__SETS__', json.dumps(icons)).replace('__AREAS__', areas_js)
    urls = []
    lastmod = {}  # only pages with a known content date get <lastmod>

    LLMS = {}  # lang -> [(title, url, desc)] for /llms.txt
    AFFPAGES = set()  # page paths with an affiliate row in their HTML, for the weekly report

    def page(path, lang, headhtml, wb, seo, fname='index.html', top=''):
        fl = lang if lang in px.FOOT else 'en'
        c, pv, cr = px.FOOT[fl]
        doc = top
        if wb.get('doc'):
            al = area_links(lang)
            assert seo.endswith(al), path
            doc, seo = seo[:-len(al)], al
            seo = re.sub(r'<a class="row" href="/' + re.escape(path) + r'/">.*?</a>', '', seo)
            cta = f'/{SLUG[lang]}/{wb["near"]}/' if wb.get('near') else f'/{SLUG[lang]}/'
            doc = (f'<a class="back" href="/{SLUG[lang]}/">← Wherebusan</a>' + doc
                   + f'<a class="cta" href="{cta}"><i class="ti" style="--i:url(/icons/tb/toilet-paper.svg)" aria-hidden="true"></i>{e(CTA[lang])}</a>')
        if 'rel="noopener sponsored"' in seo + doc:  # server-rendered affiliate rows only (not the app's runtime templates)
            AFFPAGES.add('/' + path + '/')
        seo = seo + (f'<p class="note foot"><a href="/{SLUG[fl]}/contact/">{e(c)}</a> · <a href="/{SLUG[fl]}/privacy/">{e(pv)}</a> · <a href="https://ko-fi.com/wherebusan" target="_blank" rel="noopener">☕ Ko-fi</a><br>{e(cr)}</p>')
        out = (base.replace('__HTMLLANG__', HREFLANG.get(lang, 'en')).replace('__HEAD__', headhtml)
               .replace('__WB__', json.dumps(wb, ensure_ascii=False)).replace('__SEO__', seo).replace('__DOC__', doc))
        p = ROOT / path / fname
        p.parent.mkdir(parents=True, exist_ok=True)
        # Content fingerprint for tools/indexnow.py: Cloudflare injects its analytics beacon into served HTML,
        # so byte comparison never matches; this tag survives injection and changes whenever the page does.
        out = out.replace('<head>', '<head><meta name="wb-build" content="' + __import__('hashlib').sha256(out.encode()).hexdigest()[:16] + '">', 1)
        p.write_text(out, encoding='utf-8')

    # root: language picker + auto-detect, english SEO copy
    tx = TX['en']
    page('', 'en', head('en', tx['home_title'], tx['home_desc'], BASE + '/', ''), {}, area_links('en'),
         top=f'<h1 class="sr">{e(tx["home_h1"])}</h1>')
    urls.append(BASE + '/')

    for lang in LANGS:
        tx, sl = TX[lang], SLUG[lang]
        url = f'{BASE}/{sl}/'
        ld = {'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'Wherebusan', 'url': url, 'inLanguage': HREFLANG[lang]}
        page(sl, lang, head(lang, tx['home_title'], tx['home_desc'], url, '', ld), {'lang': lang}, area_links(lang),
             top=f'<h1 class="sr">{e(tx["home_h1"])}</h1>')
        urls.append(url)
        for k, (c, names) in AREAS.items():
            a = names[lang]
            near = sorted(((dist(c[0], c[1], r[0], r[1]), r) for r in toi), key=lambda x: x[0])
            within = [x for x in near if x[0] <= 1000]
            n = len(within)
            m = MINWORD[lang].format(m=max(1, round(near[0][0] / 80)))
            url = f'{BASE}/{sl}/{k}/'
            title = tx['title'].format(a=a)
            desc = tx['desc'].format(a=a, n=n)
            rows = []
            places = []
            for d, r in near[:15]:
                tags = []
                if r[4]:
                    tags.append(tx['h24'] if r[4] == '24' else r[4])
                if r[5]:
                    tags.append(tx['acc'])
                gm = f'https://www.google.com/maps/dir/?api=1&destination={r[0]},{r[1]}&travelmode=transit'
                small = e(' · '.join([TY[lang][r[3]]] + tags))
                rows.append(f'<a class="row" href="{gm}" target="_blank" rel="noopener"><span class="rt"><b lang="ko">{e(r[2] or TY[lang][r[3]])}</b><small>{small}</small></span>'
                            f'<span class="rn"><span class="num">{max(1, round(d / 80))}</span><small>{e(MINWORD[lang].format(m="").strip())}</small></span><span class="chev"></span></a>')
                places.append({'@type': 'PublicToilet', 'name': f'{r[2]} ({TY["en"][r[3]]})',
                               'geo': {'@type': 'GeoCoordinates', 'latitude': r[0], 'longitude': r[1]}})
            ld = {'@context': 'https://schema.org', '@type': 'ItemList', 'name': title,
                  'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'item': p} for i, p in enumerate(places)]}
            wn = ''
            if k in winter.WINTER:  # dated rows (#50): each hidden in the browser from its `until`, audit fails 3 days later
                wrows = winter.WINTER[k]
                rr = ''.join(f'<a class="row" data-until="{u}" href="{e(src)}" target="_blank" rel="noopener"><span class="rt"><b>{e(wt[lang][0])}</b><small>{e(wt[lang][1])} · {e(wt[lang][2])}</small></span><span class="chev"></span></a>' for u, src, wt in wrows)
                # Luggage row (#50, Muse 1/2): internal link to the luggage guide, ends with the block (no affiliate, no numbers).
                rr += f'<a class="row" data-until="{max(u for u, _, _ in wrows)}" href="/{SLUG[lang]}/guide/luggage-storage/"><span class="rt"><b>{e(guides.NAMES["luggage-storage"][lang])}</b><small>{e(winter.LUGGAGE[lang])}</small></span><span class="chev"></span></a>'
                wn = (f'<div data-until="{max(u for u, _, _ in wrows)}"><div class="sh"><h2>{e(winter.H[lang])}</h2></div><div class="rows">{rr}</div>'
                      f'<p class="note">{e(winter.TOILET[lang])}</p></div>')
            seo = (f'<div class="list"><div class="sh"><h1 class="h1">{e(tx["h1"].format(a=a))}</h1></div>'
                   f'<p class="lead">{e(AIRNOTE[lang] if k == "gimhae-airport" else tx["intro"].format(a=a, n=n, m=m))}</p>'
                   + wn +
                   f'<div class="sh"><h2>{e(tx["list"])}</h2></div><div class="rows">{"".join(rows)}</div></div>'
                   # Lodging (or AREA_AFF) link sits below the toilet list, never above it.
                   + (f'<div class="list"><div class="rows">{aff_row(lang, "hotel/" + k if k in winter.HOTEL_ALT else "hotel")}</div><p class="note">{e(AFF[lang])}</p></div>' if k in HOTEL_AREAS else '')
                   + (f'<div class="list"><div class="rows">{aff_row(lang, AREA_AFF[k])}</div><p class="note">{e(AFF[lang])}</p></div>' if k in AREA_AFF else '')
                   + (f'<div class="list"><div class="sh"><h2>{e(guides.SEE_H[lang])}</h2></div><nav class="rows">'
                      + ''.join(f'<a class="row" href="/{sl}/guide/{g}/#calc"><span class="rt"><b>{e(guides.NAMES[g][lang])}</b><small>{e(guides.AREA_PASS_NOTE[lang])}</small></span><span class="chev"></span></a>'
                                if g == 'visit-busan-pass' and k in guides.AREA_PASS_CALC else
                                f'<a class="row" href="/{sl}/guide/{g}/"><span class="rt"><b>{e(guides.NAMES[g][lang])}</b></span><span class="chev"></span></a>' for g in guides.AREA_GUIDES.get(k, []))
                      + '</nav></div>' if guides.AREA_GUIDES.get(k) else '')
                   + area_links(lang))
            page(f'{sl}/{k}', lang, head(lang, title, desc, url, f'{k}/', ld), {'lang': lang, 'area': k}, seo)
            urls.append(url)

    for lang in LANGS:
        sx, sl = shopping.TX[lang], SLUG[lang]
        url = f'{BASE}/{sl}/shopping/'
        tax = ''.join(f'<div class="row"><span class="rt"><b>{e(a)}</b><small>{e(b)}</small></span></div>' for a, b in sx['tax'])
        where = ''
        for k, names in shopping.AREAS_SHOP:
            place, what = names[lang]
            link = f'<a href="/{sl}/{k}/">{e(sx["toilets"])} →</a>' if k else ''
            where += f'<div class="row"><span class="rt"><b>{e(place)}</b><small>{e(what)} {link}</small></span></div>'
        # Shoppers who land here get a path to the Olive Young store guide (#50: most-shown page, no in-page link before).
        where += f'<a class="row" href="/{sl}/olive-young/"><span class="rt"><b>{e(oliveyoung.OY_LINK[lang])}</b><small>{e(oliveyoung.OY_SUB[lang])}</small></span><span class="chev"></span></a>'
        online = ''
        for name, what, href in sx['online']:
            if href:
                online += f'<a class="row" href="{href}" target="_blank" rel="noopener"><span class="rt"><b>{e(name)}</b><small>{e(what)}</small></span><span class="chev"></span></a>'
            else:
                online += f'<div class="row"><span class="rt"><b>{e(name)}</b><small>{e(what)}</small></span></div>'
        seo = (f'<div class="list"><div class="sh"><h1 class="h1">{e(sx["h1"])}</h1></div><p class="lead">{e(sx["lead"])}</p>'
               f'<div class="sh"><h2>{e(sx["tax_h"])}</h2></div><div class="rows guide">{tax}</div></div>'
               f'<div class="list"><div class="sh"><h2>{e(sx["where_h"])}</h2></div><div class="rows guide">{where}</div></div>'
               f'<div class="list"><div class="sh"><h2>{e(sx["online_h"])}</h2></div><div class="rows guide">{online}</div>'
               f'<p class="note">{e(sx["src"])}</p></div>' + area_links(lang))
        ld = {'@context': 'https://schema.org', '@type': 'Article', 'headline': sx['h1'], 'inLanguage': HREFLANG[lang], 'dateModified': '2026-12-11'}
        page(f'{sl}/shopping', lang, head(lang, sx['title'], sx['desc'], url, 'shopping/', ld), {'lang': lang, 'doc': 1, 'path': 'shopping/'}, seo)
        urls.append(url)

    for lang in LANGS:
        ox, sl = oliveyoung.TX[lang], SLUG[lang]
        url = f'{BASE}/{sl}/olive-young/'
        stores, items = '', []
        for area, lst in oliveyoung.STORES:
            rows = ''
            for q, names, inst in lst:
                nm, note = names[lang]
                tag = f' · <b style="color:var(--g)">{e(ox["instant"])}</b>' if inst else ''
                rows += (f'<a class="row" href="https://www.google.com/maps/search/?api=1&query={quote(q)}" target="_blank" rel="noopener">'
                         f'<span class="rt"><b>{e(nm)}</b><small>{e(note)}{tag}</small></span><span class="chev"></span></a>')
                items.append({'@type': 'Store', 'name': nm, 'brand': 'Olive Young', 'address': {'@type': 'PostalAddress', 'addressLocality': 'Busan', 'addressCountry': 'KR'}})
            stores += (f'<div class="sh"><h2>{e(oliveyoung.AREA[area][lang])} <small style="font-weight:700;font-size:13px;margin-left:6px"><a style="color:var(--p);text-decoration:none" href="/{sl}/{area}/">{e(ox["toilets"])} →</a></small></h2></div>'
                       f'<div class="rows" style="margin-bottom:14px">{rows}</div>')
        aw = oliveyoung.AW[lang]
        awr = ''.join(f'<div class="row"><span class="rt"><b>{e(nm)}</b><small>{e(tag)} · {e(aw["size"])} {e(sz)}{"" if lang == "ko" else f' · <span lang="ko">{e(ko)}</span>'}</small></span>'
                      f'<button class="lbtn" style="flex:none;margin-left:10px" type="button" data-copyko="{e(ko)}" data-label="{e(aw["copy"])}">{e(aw["copy"])}</button></div>'
                      for ko, _u, names in oliveyoung.AWARDS for nm, tag, sz in [names[lang]])
        awards = (f'<div class="list"><div class="sh"><h2>{e(aw["h"])}</h2></div><p class="note" style="margin:0 0 8px">{e(aw["lead"])}</p>'
                  f'<div class="rows guide">{awr}</div><p class="note" id="oyAm" aria-live="polite"></p>'
                  f'<p class="note">{e(aw["src"])} <a href="{e(oliveyoung.AWARD_URL)}" target="_blank" rel="noopener">{e(aw["l1"])}</a> · '
                  f'<a href="{e(oliveyoung.BASIS_URL)}" target="_blank" rel="noopener">{e(aw["l2"])}</a></p></div>'
                  '<script>(()=>{const T=' + json.dumps({"ok": aw["copied"], "no": aw["fail"]}, ensure_ascii=False) + ',m=document.getElementById("oyAm"),tm=new WeakMap();'
                  'document.addEventListener("click",async ev=>{const b=ev.target.closest("[data-copyko]");if(!b)return;clearTimeout(tm.get(b));'
                  'let ok=false;try{if(navigator.clipboard&&navigator.clipboard.writeText){await navigator.clipboard.writeText(b.dataset.copyko);ok=true}}catch(x){}'
                  'b.textContent=ok?T.ok:b.dataset.label;m.textContent=ok?"":T.no+": "+b.dataset.copyko;'
                  'tm.set(b,setTimeout(()=>{b.textContent=b.dataset.label},1500))})})();</script>')
        # Related guides inside the page flow (#50): pass calculator, luggage storage and eSIM, the guides that carry affiliate links.
        rel = (f'<div class="list"><div class="sh"><h2>{e(ox["rel_h"])}</h2></div><nav class="rows">'
               + ''.join(f'<a class="row" href="/{sl}/guide/{g}/{h}"><span class="rt"><b>{e(t)}</b><small>{e(d)}</small></span><span class="chev"></span></a>' for g, h, t, d in ox['rel'])
               + '</nav></div>')
        buy = ''.join(f'<div class="row"><span class="rt"><b>{e(a)}</b><small>{e(b)}</small></span></div>' for a, b in ox['buy'])
        tax = ''.join(f'<div class="row"><span class="rt"><b>{e(a)}</b><small>{e(b)}</small></span></div>' for a, b in ox['tax'])
        seo = (f'<div class="list"><div class="sh"><h1 class="h1">{e(ox["h1"])}</h1></div><p class="lead">{e(ox["lead"])}</p></div>'
               f'<div class="list"><div class="sh"><h2>{e(ox["stores_h"])}</h2></div>{stores}</div>'
               + awards
               # Paid colour analysis right after the award picks, for people deciding what to buy (no Japanese service, so not on ja)
               + (f'<div class="list"><div class="rows">{aff_row(lang, "beauty")}</div><p class="note">{e(AFF[lang])}</p></div>' if lang in guides.AFFS["beauty"][1] else '') +
               f'<div class="list"><div class="sh"><h2>{e(ox["buy_h"])}</h2></div><div class="rows guide">{buy}</div></div>'
               f'<div class="list"><div class="sh"><h2>{e(ox["tax_h"])}</h2></div><div class="rows guide">{tax}'
               f'<a class="row" href="/{sl}/shopping/"><span class="rt"><b>{e(ox["more"])}</b></span><span class="chev"></span></a></div></div>'
               f'<div class="list"><div class="sh"><h2>{e(ox["home_h"])}</h2></div><p class="note">{e(ox["home"])}</p>'
               f'<div class="rows" style="margin-bottom:8px"><a class="row" href="{e(oliveyoung.GLOBAL_URL)}" target="_blank" rel="noopener"><span class="rt"><b>{e(ox["home_l"])}</b><small>global.oliveyoung.com</small></span><span class="chev"></span></a></div>'
               f'<p class="note" style="margin:0 0 8px">{e(ox["sub"])}</p>'
               f'<form class="subf" id="oyF"><input type="email" id="oyE" required placeholder="{e(ox["ph"])}" autocomplete="email"><button>{e(ox["go"])}</button></form><div class="msg" id="oyM"></div>'
               f'<p class="note">{e(ox["src"])}</p></div>'
               '<script>document.getElementById("oyF").addEventListener("submit",async ev=>{ev.preventDefault();ev.stopPropagation();const i=document.getElementById("oyE"),'
               f'T={json.dumps({"ok": ox["ok"], "bad": ox["bad"]}, ensure_ascii=False)};'
               'try{const r=await fetch("/api/notify",{method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify({email:i.value.trim(),lang:(window.WB||{}).lang,topic:"shop"})});'
               'const m=document.getElementById("oyM");m.className=r.ok?"msg ok":"msg bad";m.textContent=r.ok?T.ok:T.bad;if(r.ok)i.value=""}catch(x){}},true);</script>' + rel + area_links(lang))
        ld = {'@context': 'https://schema.org', '@type': 'Article', 'headline': ox['h1'], 'inLanguage': HREFLANG[lang], 'dateModified': '2026-12-25',
              'about': items}
        page(f'{sl}/olive-young', lang, head(lang, ox['title'], ox['desc'], url, 'olive-young/', ld), {'lang': lang, 'doc': 1, 'path': 'olive-young/'}, seo)
        urls.append(url)

    # ko: Klook's Korean site returns 404 for this product (2026-12-18), so the Korean page links to the official site (no commission).
    PASSURL = {'ko': 'https://www.visitbusanpass.com/', 'ja': 'https://klook.tpx.lt/WiqhK4WL',
               'en': 'https://klook.tpx.lt/N9gy1HSR', 'zh-TW': 'https://kkday.tpx.lt/NXOuvXYZ'}
    # Label every tracked link so the weekly report can tell hotel, pass, pickup and eSIM clicks apart.
    labels = {}
    names = {'transfer': '공항픽업', 'esim': 'Airalo eSIM', 'yesim': 'Yesim eSIM', 'storage': '짐보관', 'hotel': '숙소', 'gjtour': '경주투어', 'beauty': '퍼스널컬러'}
    for k, (u, _) in guides.AFFS.items():
        for lg, url in (u.items() if isinstance(u, dict) else [('', u)]):
            labels[url.split('://', 1)[1]] = names.get(k, k) + (f' ({lg})' if lg else '')
    for lg, url in PASSURL.items():
        if 'tpx.lt' in url:
            labels[url.split('://', 1)[1]] = f'패스 ({lg})'
    (ROOT / 'functions/api/_affmap.js').write_text('// Generated by tools/gen.py — do not edit.\nexport default ' + json.dumps(labels, ensure_ascii=False, indent=1, sort_keys=True) + ';\n', encoding='utf-8')

    def pass_row(lang, tx=None):  # tx: optional {lang: (affiliate title, text, official-site title, text)} wording
        pn, pd = (tx[lang][0], tx[lang][1]) if tx else guides.PASS[lang]
        if 'tpx.lt' in PASSURL[lang]:
            return (f'<a class="row" href="{PASSURL[lang]}" target="_blank" rel="noopener sponsored"><span class="rt"><b>{e(pn)} <span class="chip">{e(SPON[lang])}</span></b><small>{e(pd)}</small></span><span class="chev"></span></a>')
        on, od = (tx[lang][2], tx[lang][3]) if tx else guides.PASS_OFF[lang]
        return (f'<a class="row" href="{PASSURL[lang]}" target="_blank" rel="noopener"><span class="rt"><b>{e(on)}</b><small>{e(od)}</small></span><span class="chev"></span></a>')

    # Pure calculation, kept between /*vbp*/ markers so tools/test_passcalc.mjs can test the exact code shipped in the page.
    VBP_JS = ('/*vbp*/function vbpCalc(sel,span){const t=sel.reduce((a,x)=>a+x.p,0),'
              'A={"24":["24H","BIG3","BIG5"],"48":["48H","BIG3","BIG5"],"long":["BIG3","BIG5"],"unsure":["24H","48H","BIG3","BIG5"]}[span],'
              'D={"24H":[55000,0,0],"48H":[85000,0,0],"BIG3":[45000,1,2],"BIG5":[65000,2,3]},'
              'pp=sel.filter(x=>x.g=="P").map(x=>x.p).sort((a,b)=>b-a),bb=sel.filter(x=>x.g=="B").map(x=>x.p).sort((a,b)=>b-a),'
              'opts=A.map(n=>{const[c,np,nb]=D[n];let r=0;if(np+nb)r=t-pp.slice(0,np).reduce((a,x)=>a+x,0)-bb.slice(0,nb).reduce((a,x)=>a+x,0);return{n,cost:c+r,rest:r}});'
              'let best=null;if(span!="unsure"&&sel.length){best="none";let m=t;for(const o of opts)if(o.cost<m){m=o.cost;best=o.n}}return{t,opts,best}}'
              # Share link state (#36): ?v=lotte,luge&s=24. Only known keys and spans are read back; nothing is stored or sent.
              'function vbpQ(q,keys){const p=new URLSearchParams(q),v=(p.get("v")||"").split(",").filter((x,i,a)=>keys.includes(x)&&a.indexOf(x)==i),'
              's=["24","48","long","unsure"].includes(p.get("s"))?p.get("s"):"unsure";return{v,s}}'
              # vbpS keeps every other parameter of base (utm_* etc.) and changes only v and s; without base it builds the share query.
              'function vbpS(v,s,base){const p=new URLSearchParams(base||"");p.delete("v");p.delete("s");if(v.length)p.set("v",v.join(","));if(s!="unsure")p.set("s",s);'
              'const q=p.toString().replace(/%2C/g,",");return q?"?"+q:""}/*vbp*/')

    def calc_html(lang):
        tx = guides.CALC_TX[lang]
        spans = ''.join(f'<label class="row"><input type="radio" name="vbps" value="{v}"{" checked" if v == "unsure" else ""}><span class="rt"><b>{e(tx[k])}</b></span></label>'
                        for v, k in (('24', 's24'), ('48', 's48'), ('long', 'slong'), ('unsure', 'sun')))
        rows = ''.join(f'<label class="row"><input type="checkbox" data-k="{k}" data-g="{gp}" data-p="{pr}"><span class="rt"><b>{e(nm[lang])}</b><small>{e(tx[gp])}</small></span><span class="rn">₩{pr:,}</span></label>'
                       for k, gp, pr, nm in guides.CALC_ITEMS)
        bx = guides.CALC_BUY[lang]
        spon = 'tpx.lt' in PASSURL[lang]
        chip = f' <span class="chip">{e(SPON[lang])}</span>' if spon else ''
        # Buy link right under the result (#36): names the pass the calculator picked, neutral before any pick, hidden when the answer is "skip the pass".
        # It replaces the separate pass card that used to follow the calculator; the neutral card stays under the break-even section.
        buy = (f'<div id="vbpb"><div class="rows"><a class="row" href="{PASSURL[lang]}" target="_blank" rel="noopener{" sponsored" if spon else ""}">'
               f'<span class="rt"><b><span id="vbpbt">{e(bx["any"])}</span>{chip}</b><small>{e(bx["small"])}</small></span><span class="chev"></span></a></div>'
               + (f'<p class="note">{e(AFF[lang])}</p>' if spon else '') + '</div>')
        share = f'<p class="note"><button type="button" id="vbpl" style="background:none;border:0;padding:0;font:inherit;font-weight:700;color:var(--brand);cursor:pointer;text-decoration:underline">{e(bx["share"])}</button> <span id="vbplm" aria-live="polite"></span></p>'
        js = ('<script>(()=>{' + VBP_JS + 'const T=' + json.dumps({k: v for k, v in tx.items() if k not in ('h', 'note')}, ensure_ascii=False) + ','
              'B=' + json.dumps({k: bx[k] for k in ('best', 'any', 'copied', 'copy')}, ensure_ascii=False) + ';'
              'const box=document.getElementById("vbpc"),sp=document.getElementById("vbps"),out=document.getElementById("vbpr"),f=n=>n.toLocaleString("en-US"),'
              'bb=document.getElementById("vbpb"),bt=document.getElementById("vbpbt"),ins=[...box.querySelectorAll("input")],keys=ins.map(i=>i.dataset.k);'
              '{const q=vbpQ(location.search,keys);ins.forEach(i=>{i.checked=q.v.includes(i.dataset.k)});const r=sp.querySelector(`input[value="${q.s}"]`);if(r)r.checked=true}'
              'let share=location.pathname;function sync(span){const v=ins.filter(i=>i.checked).map(i=>i.dataset.k);share=location.origin+location.pathname+vbpS(v,span);'
              'try{history.replaceState(history.state,"",location.pathname+vbpS(v,span,location.search)+location.hash)}catch(x){}}'
              'function run(){const sel=[...box.querySelectorAll("input:checked")].map(i=>({g:i.dataset.g,p:+i.dataset.p})),span=(sp.querySelector("input:checked")||{}).value||"unsure";'
              'sync(span);document.getElementById("vbplm").textContent="";if(!sel.length){out.textContent=T.empty;bb.hidden=false;bt.textContent=B.any;return}const R=vbpCalc(sel,span),L=[T.sum.replace("{t}",f(R.t))];'
              'bb.hidden=R.best=="none";bt.textContent=R.best&&R.best!="none"?B.best.replace("{n}",R.best):B.any;'
              'for(const o of R.opts){const d=R.t-o.cost;L.push(T.opt.replace("{n}",o.n).replace("{c}",f(o.cost))+(o.rest?T.rest.replace("{r}",f(o.rest)):"")+" · "+(d>0?T.save.replace("{d}",f(d)):d<0?T.more.replace("{d}",f(-d)):T.same))}'
              'if(span=="24"&&sel.length>4)L.push(T.busy.replace("{n}",sel.length));'
              'L.push(R.best===null?T.unsure:R.best=="none"?T.none:T.best.replace("{n}",R.best));'
              'out.innerHTML="";L.forEach((x,i)=>{const b=document.createElement(i==L.length-1?"b":"span");b.textContent=x;out.append(b,document.createElement("br"))})}'
              'box.addEventListener("change",run);sp.addEventListener("change",run);run();'
              'document.getElementById("vbpl").addEventListener("click",async()=>{const m=document.getElementById("vbplm");'
              'try{await navigator.clipboard.writeText(share);m.textContent=B.copied}catch(x){m.textContent=B.copy+" "+share}})})()</script>')
        return (f'<div class="list" id="calc"><div class="sh"><h2>{e(tx["h"])}</h2></div><p class="note">{e(tx["span"])}</p><div class="rows" id="vbps">{spans}</div>'
                f'<div class="rows" id="vbpc" style="margin-top:12px">{rows}</div>'
                f'<p class="lead" id="vbpr" aria-live="polite">{e(tx["empty"])}</p>{buy}{share}<p class="note">{e(tx["note"])}</p></div>' + js)


    # [[guide-slug|text]] or [[guide-slug#anchor|text]] in guide copy → in-text link to that guide (and a section of it)
    LINK_RE = re.compile(r'\[\[([a-z0-9-]+)(#[a-z0-9-]+)?\|(.+?)\]\]')

    def rich(lang, s):
        def a(m):
            if m[1] not in guides.NAMES:
                raise SystemExit(f'unknown guide link [[{m[1]}|…]]')
            return f'<a href="/{SLUG[lang]}/guide/{m[1]}/{m[2] or ""}">{m[3]}</a>'
        return LINK_RE.sub(a, e(s))

    def plain(s):
        return LINK_RE.sub(lambda m: m[3], s)

    for g in guides.GUIDES:
        for lang in LANGS:
            gx, sl = g['tx'][lang], SLUG[lang]
            url = f'{BASE}/{sl}/guide/{g["slug"]}/'
            CALCJ = {'en': 'Calculate your savings ↓', 'zh-TW': '用計算機算算省多少 ↓', 'ja': '計算機で得か確かめる ↓', 'ko': '계산기로 바로 가기 ↓'}
            jump = f'<p class="note"><a href="#calc">{e(CALCJ[lang])}</a></p>' if 'calc_at' in g else ''
            body = f'<div class="list"><div class="sh"><h1 class="h1">{e(gx["h1"])}</h1></div><p class="lead">{e(gx["lead"])}</p>{jump}</div>'
            for si, (h2, rows) in enumerate(gx['secs']):
                body += (f'<div class="list"><div class="sh"><h2>{e(h2)}</h2></div><div class="rows guide">'
                         + ''.join(f'<div class="row"><span class="rt"><b>{e(a)}</b><small>{rich(lang, b)}</small></span></div>' for a, b in rows) + '</div></div>')
                if g.get('buy_at') == si:  # short "decided? buy here" row right after the quick pick, before the calculator (#50)
                    body += f'<div class="list"><div class="rows">{pass_row(lang, guides.PASS_DECIDED)}</div>' + (f'<p class="note">{e(AFF[lang])}</p>' if 'tpx.lt' in PASSURL[lang] else '') + '</div>'
                if g.get('calc_at') == si:
                    body += calc_html(lang)
                if si in (g['pass_at'] if isinstance(g.get('pass_at'), list) else [g.get('pass_at')]):
                    body += f'<div class="list"><div class="rows">{pass_row(lang)}</div>' + (f'<p class="note">{e(AFF[lang])}</p>' if 'tpx.lt' in PASSURL[lang] else '') + '</div>'
                if g.get('aff_at', {}).get(si):  # an affiliate row right after the section that talks about it
                    body += f'<div class="list"><div class="rows">{"".join(aff_row(lang, k) for k in g["aff_at"][si])}</div><p class="note">{e(AFF[lang])}</p></div>'
            if gx.get('faq'):  # real question-and-answer pairs, also sent as FAQPage below
                body += (f'<div class="list" id="faq"><div class="sh"><h2>{e(guides.FAQ_H[lang])}</h2></div><div class="rows guide">'
                         + ''.join(f'<div class="row"><span class="rt"><b>{e(q)}</b><small>{rich(lang, a)}</small></span></div>' for q, a in gx['faq']) + '</div></div>')
            extra = ''
            if g.get('pass') and 'pass_at' not in g:
                extra += pass_row(lang)
            for u, ex in g.get('ext', []):  # official, non-affiliate outbound links (e.g. app store pages)
                n, d = ex[lang]
                extra += (f'<a class="row" href="{e(u)}" target="_blank" rel="noopener"><span class="rt"><b>{e(n)}</b>'
                          f'<small>{e(d)}</small></span><span class="chev"></span></a>')
            for k in g.get('aff', []):
                extra += aff_row(lang, k)
            for sg in g.get('see', []):
                extra += f'<a class="row" href="/{sl}/guide/{sg}/"><span class="rt"><b>{e(guides.NAMES[sg][lang])}</b><small>{e(guides.SEE_H[lang])}</small></span><span class="chev"></span></a>'
            an = AREAS[g['area']][1][lang]
            extra += f'<a class="row" href="/{sl}/{g["area"]}/"><span class="rt"><b>{e(guides.NEAR[lang].format(a=an))}</b></span><span class="chev"></span></a>'
            body += f'<div class="list"><div class="rows">{extra}</div>' + (f'<p class="note">{e(AFF[lang])}</p>' if (g.get('pass') and 'pass_at' not in g and 'tpx.lt' in PASSURL[lang]) or g.get('aff') else '') + '</div>'
            src = '<br>'.join(f'<a href="{u}" target="_blank" rel="noopener">{e(t)}</a>' for t, u in g['src'])
            body += f'<p class="note">{e(g.get("upd", guides.UPD)[lang])}<br>{e(guides.SRC[lang])}:<br>{src}</p>' + area_links(lang)
            # Article with the sources as citations, so search and AI answer engines can see where the numbers come from.
            # FAQPage only for guides with a real on-page question list (gx['faq']); section headings are not questions.
            ld = {'@context': 'https://schema.org', '@type': 'Article', 'headline': gx['h1'], 'inLanguage': HREFLANG[lang],
                  'dateModified': g.get('mod', '2026-12-11'), 'description': gx['desc'], 'url': url,
                  'publisher': {'@type': 'Organization', 'name': 'Wherebusan', 'url': BASE + '/'},
                  'citation': [u for _, u in g['src']]}
            if gx.get('faq'):
                ld = [ld, {'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': HREFLANG[lang], 'url': url,
                           'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a)}} for q, a in gx['faq']]}]
            LLMS.setdefault(lang, []).append((gx['h1'], url, gx['desc']))
            page(f'{sl}/guide/{g["slug"]}', lang, head(lang, gx['title'], gx['desc'], url, f'guide/{g["slug"]}/', ld), {'lang': lang, 'doc': 1, 'path': f'guide/{g["slug"]}/', 'near': g['area']}, body)
            urls.append(url)
            lastmod[url] = g.get('mod', '2026-12-11')

    for lang in LANGS:
        sl, cx = SLUG[lang], px.CONTACT[lang]
        url = f'{BASE}/{sl}/contact/'
        form = (f'<div class="list"><div class="sh"><h1 class="h1">{e(cx["h1"])}</h1></div><p class="note">{e(cx["lead"])}</p>'
                f'<form class="tagc" id="cform" style="padding:16px"><label class="k">{e(cx["msg"])}<textarea class="field" name="msg" rows="6" maxlength="2000" required></textarea></label>'
                f'<label class="k" style="display:block;margin-top:12px">{e(cx["reply"])}<input class="field" name="reply" maxlength="200" autocomplete="email"></label>'
                f'<input name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">'
                f'<button class="pbtn" type="submit">{e(cx["send"])}</button><div class="msg" id="cmsg"></div></form></div>'
                '<script>document.getElementById("cform").addEventListener("submit",async ev=>{ev.preventDefault();const f=ev.target,m=document.getElementById("cmsg"),b=f.querySelector("button");'
                f'const T={json.dumps({k: cx[k] for k in ("ok","short","limit","fail")}, ensure_ascii=False)};b.disabled=true;'
                'try{const r=await fetch("/api/contact",{method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify({msg:f.msg.value,reply:f.reply.value,website:f.website.value,lang:document.documentElement.lang,page:document.referrer})});'
                'const d=await r.json().catch(()=>({}));if(r.ok){m.className="msg ok";m.textContent=T.ok;f.reset()}else{m.className="msg bad";m.textContent=d.error==="short"?T.short:d.error==="limit"?T.limit:T.fail}}'
                'catch(x){m.className="msg bad";m.textContent=T.fail}b.disabled=false});</script>')
        page(f'{sl}/contact', lang, head(lang, cx['title'], cx['desc'], url, 'contact/'), {'lang': lang}, form)
        urls.append(url)
        ptitle, items = px.PRIVACY[lang]
        rows = ''.join(f'<div class="row"><span class="rt"><b>{e(a)}</b><small>{e(b)}</small></span></div>' for a, b in items)
        url = f'{BASE}/{sl}/privacy/'
        page(f'{sl}/privacy', lang, head(lang, f'{ptitle} — Wherebusan', items[0][1], url, 'privacy/'), {'lang': lang},
             f'<div class="list"><div class="sh"><h1 class="h1">{e(ptitle)}</h1></div><div class="rows guide">{rows}</div><p class="note">2026-12-11</p></div>')
        urls.append(url)

    # 404: the English home, marked noindex
    tx = TX['en']
    page('', 'en', head('en', 'Page not found — Wherebusan', tx['home_desc'], BASE + '/', '') + '\n<meta name="robots" content="noindex">', {},
         f'<div class="list"><div class="sh"><h1 class="h1">Page not found · 找不到頁面 · ページが見つかりません · 페이지를 찾을 수 없어요</h1></div></div>' + area_links('en'), '404.html')

    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for u in urls:
        alts = ''
        for l in LANGS:
            pre = f'{BASE}/{SLUG[l]}/'
            if u.startswith(pre):
                tail = u[len(pre):]
                alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{HREFLANG[x]}" href="{BASE}/{SLUG[x]}/{tail}"/>' for x in LANGS)
                alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE}/{tail and "en/" + tail or ""}"/>'
                break
        lm = f'<lastmod>{lastmod[u]}</lastmod>' if u in lastmod else ''  # no run-date stamps: Google ignores lastmod that changes every build
        sm.append(f'<url><loc>{u}</loc>{lm}{alts}</url>')
    sm.append('</urlset>')
    # /llms.txt: a plain map of the site for AI assistants (what each guide answers, in each language).
    LN = {'en': 'English', 'zh-TW': '繁體中文', 'ja': '日本語', 'ko': '한국어'}
    lt = ['# Wherebusan', '',
          '> Busan travel help for foreign visitors in English, Traditional Chinese, Japanese and Korean: nearest public toilets '
          '(about 2,500 from Busan City open data, with hours), plus practical guides with official sources and a checked date on each page.', '',
          'Every guide starts with a short answer, gives prices and times with the date they were checked, and lists its sources at the end. '
          'Some links are affiliate links and are labeled as such.', '']
    for lang in LANGS:
        lt += [f'## Guides ({LN[lang]})', ''] + [f'- [{t}]({u}): {d}' for t, u, d in LLMS.get(lang, [])] + ['']
    lt += ['## Toilet maps by area', ''] + [f'- [{AREAS[k][1]["en"]}]({BASE}/en/{k}/)' for k in AREAS] + ['', '## Optional', '', f'- [Sitemap]({BASE}/sitemap.xml)']
    (ROOT / 'llms.txt').write_text('\n'.join(lt) + '\n', encoding='utf-8')
    (ROOT / 'functions/api/_affpages.js').write_text('// Generated by tools/gen.py — do not edit. Pages whose HTML carries an affiliate row.\nexport default ' + json.dumps(sorted(AFFPAGES), indent=1) + ';\n', encoding='utf-8')
    (ROOT / 'sitemap.xml').write_text('\n'.join(sm) + '\n')
    # Plain-text sitemap (one URL per line). Same URLs as sitemap.xml, no hreflang; GSC kept reporting the XML one as 'couldn't fetch' (#39).
    (ROOT / 'sitemap.txt').write_text('\n'.join(urls) + '\n')
    # Known page paths, so /api/hit records a made-up source page as '?' instead of padding the weekly report.
    (ROOT / 'functions/api/_pages.js').write_text('// Generated by tools/gen.py — do not edit.\nexport default new Set(' + json.dumps(sorted(u[len(BASE):] for u in urls), indent=1) + ');\n', encoding='utf-8')
    (ROOT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\nSitemap: {BASE}/sitemap.txt\n')
    print(len(urls), 'pages')


if __name__ == '__main__':
    main()
