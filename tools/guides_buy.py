"""Buying-decision guides (checked 2026-12-16): Visit Busan Pass break-even, Busan eSIM comparison.

Every price here was read on the official site on 2026-12-16 and is repeated in the page lead with that date.
Break-even sums are plain addition of the listed adult prices; keep them in step if a price changes.
"""

S_VBP = ('Visit Busan Pass official site: pass prices (checked 2027-01-01)', 'https://www.visitbusanpass.com/')
S_VBPA = ('Visit Busan Pass official site: attraction pages and regular adult prices (checked 2026-12-18)', 'https://www.visitbusanpass.com/attractions')
S_VBPW = ('Visit Busan Pass official site: what the pass is (physical card = top-up transport card; mobile pass)', 'https://www.visitbusanpass.com/visitBusanPass')
S_VBPN = ('Visit Busan Pass official notice: free attractions ending 2026-12-31 (posted 2026-12-07, checked 2026-12-29)', 'https://www.visitbusanpass.com/service/notice_detail?id=PS0000001109')
S_KLN = ('Klook Visit Busan Pass page: facility notice (Suyeongman yacht unavailable), checked 2026-12-18', 'https://www.klook.com/activity/81576-visit-busan-pass/')
S_BUSAN = ('Busan City notice (16 Feb 2024): Visit Busan Pass types and BIG3/BIG5 validity', 'https://www.busan.go.kr/eng/bsnews01/1610727')
S_FUP = ('Airalo: unlimited data plans fair use policy, 3 GB per 24 h then 1 Mbps (checked 2026-12-20)', 'https://www.airalo.com/ko/m/resources/unlimited-data-plans-fair-use-policy')
S_AIRALO = ('Airalo: South Korea unlimited plans, USD (checked 2026-12-20)', 'https://www.airalo.com/south-korea-esim?currency=USD')
S_AIRALO_GB = ('Airalo: South Korea fixed-GB plans, USD (checked 2026-12-20)', 'https://www.airalo.com/south-korea-esim/jang-30days-10gb?currency=USD')
S_YESIM = ('Yesim: South Korea unlimited (5–10 Mbps) and 30-day GB plans with discounts, data only, validity from first connection, activate within 90 days (checked 2026-12-20)', 'https://yesim.app/country/south-korea/')
S_AIRALO_VAL = ('Airalo help: when validity starts, incl. packages that start on install (read 2026-12-20)', 'https://www.airalo.com/help/getting-started-with-airalo/E8DFWD88SHUX/when-can-i-install-my-esim/EQOCBMXDPSB2')
S_AIRALO_DEV = ('Airalo help: check eSIM support with *#06# (EID), carrier lock (read 2026-12-20)', 'https://www.airalo.com/help/about-airalo/NFHQSUXFCZOM/what-devices-support-esim/D2N6OZSVVM9W')


# Calculator items: each one checked on the official Visit Busan Pass attractions data (2026-12-18):
# the pass benefit text says free entry for this product, and the adult price is that same product's regular price.
#   lotte GO0000000270 "1일 종일권 무료"; luge GO0000000268 "루지 2회 또는 하이플라이 무료" (2 rides ₩34,000);
#   xsky GO0000000269 "전망대 무료"; spaland GO0000000094 "사우나 찜질방 4시간 무료"; citytour GO0000000272 "1일 무료 탑승";
#   cable GO0000000267 "왕복 무료(크리스탈 크루즈)"; arte GO0000001236 "주중·주말 무료" (weekday ₩22,000);
#   running GO0000000047 "체험관 무료"; museumone GO0000000040 "전시장 무료"; train GO0000000042 "모든역 탑승권 무료" (₩16,000);
#   tower GO0000000273 "전망대 무료"; movie GO0000000259 "통합 입장권" (listed adult price ₩10,000).
# Left out: SEA LIFE (official: 30% discount, not free); Club D Oasis (free spa 4 h, but the listed ₩33,000 is not tied to that
# product); Diamond Bay Yacht (Klook notice 2026-12-18: Suyeongman yacht operations unavailable); everything "varies by product".
# P = Purple group, B = Blue group. This is a subset of the pass's attractions, not the full list.
CALC_ITEMS = [
  ('lotte', 'P', 49000, {'en': 'Lotte World Adventure Busan (1-day)', 'zh-TW': '樂天世界釜山（一日券）', 'ja': 'ロッテワールド釜山（1日券）', 'ko': '롯데월드 어드벤처 부산 (종일권)'}),
  ('luge', 'P', 34000, {'en': 'Skyline Luge Busan (2 rides)', 'zh-TW': 'Skyline Luge 斜坡滑車（2 次）', 'ja': 'スカイラインリュージュ（2回）', 'ko': '스카이라인 루지 (2회)'}),
  ('xsky', 'P', 29000, {'en': 'BUSAN X the SKY (observatory)', 'zh-TW': 'BUSAN X the SKY（展望台）', 'ja': 'BUSAN X the SKY（展望台）', 'ko': '부산엑스더스카이 (전망대)'}),
  ('spaland', 'P', 26000, {'en': 'Spaland Centum City (4 h)', 'zh-TW': 'Spaland 汗蒸幕（4 小時）', 'ja': 'スパランド センタムシティ（4時間）', 'ko': '스파랜드 센텀시티 (4시간)'}),
  ('citytour', 'P', 20000, {'en': 'Busan City Tour bus (1 day)', 'zh-TW': '釜山城市觀光巴士（一日）', 'ja': '釜山シティツアーバス（1日）', 'ko': '부산 시티투어버스 (1일)'}),
  ('cable', 'B', 24000, {'en': 'Songdo Marine Cable Car (Crystal, round trip)', 'zh-TW': '松島海上纜車（水晶車廂來回）', 'ja': '松島海上ケーブルカー（クリスタル往復）', 'ko': '송도해상케이블카 (크리스탈 왕복)'}),
  ('arte', 'B', 22000, {'en': 'Arte Museum Busan (weekday price)', 'zh-TW': 'Arte Museum 釜山（平日價）', 'ja': 'アルテミュージアム釜山（平日料金）', 'ko': '아르떼뮤지엄 부산 (주중 요금)'}),
  ('running', 'B', 19000, {'en': 'Running Man Busan', 'zh-TW': 'Running Man 釜山', 'ja': 'ランニングマン釜山', 'ko': '런닝맨 부산점'}),
  ('museumone', 'B', 18000, {'en': 'Museum One', 'zh-TW': 'Museum One', 'ja': 'ミュージアムワン', 'ko': '뮤지엄 원'}),
  ('train', 'B', 16000, {'en': 'Haeundae Beach Train (all stations)', 'zh-TW': '海雲台海邊列車（全站票）', 'ja': '海雲台海辺列車（全駅券）', 'ko': '해운대 해변열차 (모든 역)'}),
  ('tower', 'B', 12000, {'en': 'Busan Tower (observatory)', 'zh-TW': '釜山塔（展望台）', 'ja': '釜山タワー（展望台）', 'ko': '부산타워 (전망대)'}),
  ('movie', 'B', 10000, {'en': 'Busan Museum of Movies', 'zh-TW': '釜山電影體驗博物館', 'ja': '釜山映画体験博物館', 'ko': '부산영화체험박물관'}),
]
CALC_TX = {
  'en': {'h': 'Calculator: tick what you plan to visit', 'P': 'Purple', 'B': 'Blue', 'empty': 'Tick the attractions you plan to visit.',
         'span': 'From your first to your last attraction:', 's24': 'Within 24 hours', 's48': 'More than 24, up to 48 hours', 'slong': 'Longer than 48 hours', 'sun': 'Not sure yet',
         'sum': 'Tickets bought separately: ₩{t}', 'opt': '{n}: ₩{c}', 'save': 'save ₩{d}', 'more': '₩{d} more than tickets', 'same': 'same as tickets', 'rest': ' (incl. ₩{r} not covered)',
         'best': 'Best for this plan: {n}', 'none': 'Best for this plan: buy tickets, skip the pass', 'unsure': 'Choose how long your visits take to see which one fits. Until then, 24H and 48H prices count only if you enter everything within that time.',
         'busy': '{n} places in 24 hours is a lot. If it will not fit, choose "More than 24, up to 48 hours".',
         'note': 'Compares 12 of the pass attractions at their regular adult prices (official site, 2026-12-18), not the full list. Online discounts, weekend prices, routes and bookings are not included. Each attraction is entered once. We compare one pass plus tickets for the rest, or tickets only, not combinations of several passes. BIG3 covers 1 Purple + 2 Blue, BIG5 2 Purple + 3 Blue (Busan City); we fill them with your most expensive picks and add the rest at full price.'},
  'zh-TW': {'h': '計算機：勾選你打算去的景點', 'P': '紫色', 'B': '藍色', 'empty': '勾選你打算去的景點。',
         'span': '從第一個到最後一個景點：', 's24': '24 小時內', 's48': '超過 24、48 小時以內', 'slong': '超過 48 小時', 'sun': '還不確定',
         'sum': '分開買票：{t} 韓元', 'opt': '{n}：{c} 韓元', 'save': '省 {d} 韓元', 'more': '比買票多 {d} 韓元', 'same': '和買票一樣', 'rest': '（含 {r} 韓元不在範圍內）',
         'best': '這個行程最划算：{n}', 'none': '這個行程最划算：直接買票，不用買通票', 'unsure': '選擇行程長度，才能看出哪一種適合。在那之前，24H 和 48H 的價格只在你能於該時間內全部入場時才成立。',
         'busy': '24 小時內去 {n} 個地方很趕。走不完的話，請選「超過 24、48 小時以內」。',
         'note': '比較的是通票其中 12 個景點的成人原價（官方網站，2026-12-18），不是全部景點。不含網路折扣、週末價、交通路線與預約。每個景點只能入場一次。只比較「一張通票 + 其餘買票」或「全部買票」，不算多張通票組合。BIG3 含紫色 1 + 藍色 2，BIG5 含紫色 2 + 藍色 3（釜山市）；我們先算進你選的最貴景點，其餘以原價加上。'},
  'ja': {'h': '計算機：行く予定の施設にチェック', 'P': 'パープル', 'B': 'ブルー', 'empty': '行く予定の施設にチェックしてください。',
         'span': '最初の施設から最後の施設まで：', 's24': '24時間以内', 's48': '24時間超〜48時間以内', 'slong': '48時間より長い', 'sun': 'まだ決めていない',
         'sum': 'チケットを個別に買うと：{t}ウォン', 'opt': '{n}：{c}ウォン', 'save': '{d}ウォンお得', 'more': 'チケットより{d}ウォン高い', 'same': 'チケットと同額', 'rest': '（対象外{r}ウォン込み）',
         'best': 'この予定でいちばんお得：{n}', 'none': 'この予定でいちばんお得：パスは買わず個別チケット', 'unsure': '回る期間を選ぶと、どれが合うか表示します。それまでは、24H・48Hの金額はその時間内に全部入場できる場合だけの話です。',
         'busy': '24時間で{n}か所はかなり大変。回りきれなければ「24時間超〜48時間以内」を選んでください。',
         'note': 'パス対象施設のうち12か所を大人の正規料金（公式サイト、2026-12-18）で比べています。全施設ではありません。オンライン割引・週末料金・移動・予約は含みません。各施設は1回入場。比べるのは「パス1枚＋残りは個別チケット」か「個別チケットのみ」で、複数パスの組み合わせは計算しません。BIG3はパープル1＋ブルー2、BIG5はパープル2＋ブルー3（釜山市）。高い施設から当て、残りは正規料金で足しています。'},
  'ko': {'h': '계산기: 갈 곳을 체크하세요', 'P': '보라', 'B': '파랑', 'empty': '갈 예정인 곳을 체크하세요.',
         'span': '첫 시설부터 마지막 시설까지:', 's24': '24시간 안', 's48': '24시간 넘고 48시간 안', 'slong': '48시간 넘게', 'sun': '아직 모름',
         'sum': '따로 사면: {t}원', 'opt': '{n}: {c}원', 'save': '{d}원 절약', 'more': '따로 사는 것보다 {d}원 비쌈', 'same': '따로 사는 것과 같음', 'rest': ' (포함 안 되는 {r}원 포함)',
         'best': '이 일정엔 이게 제일 이득: {n}', 'none': '이 일정엔 패스 없이 따로 사는 게 이득', 'unsure': '도는 기간을 고르면 뭐가 맞는지 알려드려요. 그 전까진 24H·48H 금액은 그 시간 안에 다 입장할 때만 맞아요.',
         'busy': '24시간에 {n}곳은 빡빡해요. 다 못 돌 것 같으면 "24시간 넘고 48시간 안"을 고르세요.',
         'note': '패스 시설 중 12곳을 성인 정가(공식 사이트, 2026-12-18)로 비교한 거예요. 전체 시설이 아니에요. 온라인 할인·주말 요금·이동·예약은 빠져 있어요. 시설마다 1회 입장. "패스 1장 + 나머지 개별권"이나 "개별권만"을 비교하고, 여러 패스 조합은 계산하지 않아요. BIG3는 보라 1 + 파랑 2, BIG5는 보라 2 + 파랑 3(부산시)이고, 비싼 곳부터 넣고 남는 곳은 정가로 더했어요.'},
}

GUIDES = [
  # ------------------------------------------------------------------ Visit Busan Pass
  {'slug': 'visit-busan-pass', 'area': 'haeundae', 'src': [S_VBP, S_VBPA, S_VBPW, S_BUSAN, S_VBPN, S_KLN], 'pass': True, 'mod': '2027-01-01', 'buy_at': 0, 'calc_at': 0, 'pass_at': [3],
   'see': ['transit-card', 'busan-esim'], 'tx': {
    'en': dict(
      title='Is the Visit Busan Pass worth it? (2027) Prices, break-even math and which pass to pick — Wherebusan',
      desc='Visit Busan Pass 24H ₩55,000, 48H ₩85,000, BIG3 ₩45,000, BIG5 ₩65,000. How many attractions you need to break even, using the official ticket prices.',
      h1='Is the Visit Busan Pass worth it?',
      lead='Short answer: tick your plan in the calculator below. The pass usually pays off with two pricier Purple attractions in one day (Lotte World and the luge are next to each other), or with BIG3 spread over several days. With one cheaper paid attraction or mostly free places, skip it; whether BIG3 saves you money depends on which attractions you pick. Pass prices were checked on the official site on 1 January 2027; attraction prices in the calculator on 18 December 2026.',
      secs=[('10-second pick', [
              ('Skip the pass', 'Mostly free places such as beaches and Gamcheon Culture Village, or one cheaper paid attraction. With one Purple over ₩45,000, such as Lotte World, BIG3 already costs less than its ticket.'),
              ('24H', 'Two pricier Purple attractions on one day. Lotte World + Skyline Luge in Gijang = ₩83,000 in tickets vs ₩55,000.'),
              ('BIG3', 'A few attractions over several days: 1 Purple + 2 Blue for ₩45,000. It pays off when your three picks add up to more than that, for example BUSAN X the SKY + Cable Car + Busan Tower = ₩65,000.'),
              ('BIG5 or 48H', 'Bigger plans. Tick them in the calculator to see which one is cheaper.')]),
            ('Before you buy', [
              ('Who can buy, and children', 'Sold to foreign visitors: Klook says it is not for Korean passport holders, and the official site takes only overseas-issued cards. The pass costs the same at every age, while child tickets are cheaper (Lotte World ₩35,000), so compare child tickets before buying a pass for a child.'),
              ('Weekends', 'Some prices go up at weekends, for example Arte Museum ₩25,000 instead of ₩22,000.'),
              ('The 24 hours start at your first attraction', 'Start early and group attractions by area: Gijang (Lotte World, luge), Haeundae (BUSAN X the SKY, Beach Train, Spaland), Songdo and Nampo (Cable Car, Busan Tower).'),
              ('Check before you go', 'Official notice (posted 2026-12-07): from 2027-01-01 the pass no longer gives free entry to Taejongdae Danubi Train, Busan Diamond Bay Yacht, Surfholic Dadaepo and the Nakdong River Eco Tour Cruise (last free day 2026-12-31). These four attractions are not in the calculator. Do not count them as free admissions when estimating your 2027 pass savings. Klook shows a notice that Suyeongman yacht operations are currently unavailable, so yachts are not in the calculator. Some places, such as SEA LIFE, give a discount rather than free entry. Opening days change; check each attraction on the official site.')]),
            ('Pass prices (official site, 1 Jan 2027)', [
              ('24H: ₩55,000', 'Free entry to the included attractions for 24 hours, counted from your first attraction.'),
              ('48H: ₩85,000', 'The same, for 48 hours.'),
              ('BIG3: ₩45,000', 'Choose 3 attractions: 1 from the Purple group and 2 from the Blue group.'),
              ('BIG5: ₩65,000', 'Choose 5 attractions: 2 Purple and 3 Blue. Busan City\'s February 2024 notice says BIG3 and BIG5 stay valid for 180 days from the first day you use them; check the current terms when you buy.')]),
            ('Break-even: how many do you need?', [
              ('24H (₩55,000)', 'It pays off when the regular prices of what you visit in 24 hours add up to more than ₩55,000. Two of the pricier Purple attractions do it. Lotte World and Skyline Luge are next to each other in Gijang: ₩49,000 + ₩34,000 = ₩83,000, so you save ₩28,000. BUSAN X the SKY plus the luge is ₩63,000, a ₩8,000 saving. But the City Tour bus with BUSAN X the SKY is only ₩49,000, and with the luge ₩54,000: both cost less than the pass.'),
              ('48H (₩85,000)', 'It pays off when the regular prices of what you visit in 48 hours add up to more than ₩85,000. Lotte World + Skyline Luge + BUSAN X the SKY = ₩112,000, saving ₩27,000. Lotte World + the luge + Busan Tower (Blue) = ₩95,000, saving ₩10,000. With only Lotte World and the luge (₩83,000) you pay ₩2,000 more than buying tickets.'),
              ('BIG3 (₩45,000)', 'Pays off when your three picks add up to more than ₩45,000. BUSAN X the SKY + Cable Car + Busan Tower = ₩65,000, saving ₩20,000; with Lotte World as the Purple pick, ₩85,000, saving ₩40,000. Cheap picks do not: City Tour + Busan Tower + Museum of Movies = ₩42,000, less than the pass.'),
              ('BIG5 (₩65,000)', 'For this combination it pays off: Lotte World + Skyline Luge + Cable Car + Busan Tower = ₩119,000, saving ₩54,000 before your fifth pick. With cheaper picks, check the calculator.')])]),
    'zh-TW': dict(
      title='Visit Busan Pass 值得買嗎？（2027）價格、回本計算與怎麼選｜Wherebusan',
      desc='Visit Busan Pass 24H 55,000 韓元、48H 85,000 韓元、BIG3 45,000 韓元、BIG5 65,000 韓元。用官方票價算給你看，去幾個景點才回本。',
      h1='Visit Busan Pass 值得買嗎？',
      lead='先說結論：在下面的計算機勾選你的行程。一天內去兩個票價較高的紫色景點（樂天世界和斜坡滑車就在隔壁），或用 BIG3 分幾天去，通常就划算。只去一個較便宜的付費景點、或大多是免費景點就不用買；BIG3 划不划算要看你選哪些景點。通票價格於 2027 年 1 月 1 日在官方網站確認；計算機裡的景點價格為 2026 年 12 月 18 日確認。',
      secs=[('10 秒決定', [
              ('不用買', '大多是海灘、甘川文化村這類免費景點，或只去一個較便宜的付費景點。如果是樂天世界這種超過 45,000 韓元的紫色景點，BIG3 就已經比門票便宜。'),
              ('24H', '一天去兩個較貴的紫色景點。機張的樂天世界 + 斜坡滑車原價 83,000 韓元，通票 55,000 韓元。'),
              ('BIG3', '分幾天去幾個景點：紫色 1 + 藍色 2，45,000 韓元。三個加起來超過這個金額才划算，例如 BUSAN X the SKY + 纜車 + 釜山塔原價 65,000 韓元。'),
              ('BIG5 或 48H', '行程更多時。用計算機勾選，看哪個比較便宜。')]),
            ('購買前注意', [
              ('誰能買、帶小孩', '這是給外國旅客的商品：Klook 註明韓國護照持有人不能購買，官方網站只收海外發行的信用卡。通票不分年齡同價，但兒童門票比較便宜（樂天世界 35,000 韓元），幫小孩買之前請先比較兒童票。'),
              ('週末', '有些景點週末比較貴，例如 Arte Museum 是 25,000 韓元，平日 22,000 韓元。'),
              ('24 小時從第一個景點開始算', '早點出發，按區域排：機張（樂天世界、斜坡滑車）、海雲台（BUSAN X the SKY、海邊列車、Spaland）、松島與南浦（纜車、釜山塔）。'),
              ('出發前確認', '官方公告（2026-12-07）：2027-01-01 起，太宗台 Danubi 列車、釜山 Diamond Bay 遊艇、Surfholic 多大浦、洛東江生態探訪船不再可用通行證免費入場（最後一天 2026-12-31）。這四處不在計算器裡；估算 2027 年通行證可省多少時，請不要把它們算成免費入場。Klook 公告目前水營灣遊艇暫停營運，所以計算機沒有放遊艇。像 SEA LIFE 這類景點是折扣而不是免費。營業日會變動，請在官方網站確認各景點。')]),
            ('通票價格（官方網站，2027/1/1）', [
              ('24H：55,000 韓元', '從第一個景點入場起 24 小時內，合作景點免費入場。'),
              ('48H：85,000 韓元', '同上，48 小時。'),
              ('BIG3：45,000 韓元', '選 3 個景點：紫色組 1 個、藍色組 2 個。'),
              ('BIG5：65,000 韓元', '選 5 個景點：紫色 2 個、藍色 3 個。根據釜山市 2024 年 2 月公告，BIG3 和 BIG5 從第一次使用那天起 180 天內有效；購買時請再確認最新條款。')]),
            ('回本計算：要去幾個？', [
              ('24H（55,000 韓元）', '24 小時內去的景點原價加起來超過 55,000 韓元就划算。選兩個票價較高的紫色景點就做得到。樂天世界和斜坡滑車都在機張，就在隔壁：49,000 + 34,000 = 83,000 韓元，省 28,000 韓元。BUSAN X the SKY 加斜坡滑車是 63,000 韓元，省 8,000 韓元。但城市觀光巴士加 BUSAN X the SKY 只有 49,000 韓元，加斜坡滑車是 54,000 韓元，都比通票便宜。'),
              ('48H（85,000 韓元）', '48 小時內去的景點原價加起來超過 85,000 韓元就划算。樂天世界 + 斜坡滑車 + BUSAN X the SKY = 112,000 韓元，省 27,000 韓元。樂天世界 + 斜坡滑車 + 釜山塔（藍色）= 95,000 韓元，省 10,000 韓元。只去樂天世界和斜坡滑車（83,000 韓元）的話，反而比買單票多花 2,000 韓元。'),
              ('BIG3（45,000 韓元）', '三個加起來超過 45,000 韓元才划算。BUSAN X the SKY + 纜車 + 釜山塔是 65,000 韓元，省 20,000 韓元；紫色選樂天世界的話是 85,000 韓元，省 40,000 韓元。選便宜的就不划算：城市觀光巴士 + 釜山塔 + 電影體驗博物館 = 42,000 韓元，比通票便宜。'),
              ('BIG5（65,000 韓元）', '這個組合是划算的：樂天世界 + 斜坡滑車 + 纜車 + 釜山塔 = 119,000 韓元，第五個還沒用就已省 54,000 韓元。選比較便宜的景點時，請用計算機確認。')])]),
    'ja': dict(
      title='ビジット釜山パスはお得？（2027）料金・元が取れる計算・選び方｜Wherebusan',
      desc='ビジット釜山パス 24H 55,000ウォン、48H 85,000ウォン、BIG3 45,000ウォン、BIG5 65,000ウォン。公式の入場料で、何か所回れば元が取れるか計算します。',
      h1='ビジット釜山パスはお得？',
      lead='結論：下の計算機で予定をチェックしてください。1日に高めのパープル施設を2つ（ロッテワールドとリュージュは隣同士）回るか、BIG3で数日に分けて使うなら、たいていお得。安めの有料施設が1つだけ、または無料スポット中心なら不要です。BIG3がお得かどうかは選ぶ施設次第です。パスの料金は2027年1月1日、計算機の施設料金は2026年12月18日に公式サイトで確認しました。',
      secs=[('10秒で決める', [
              ('パスは不要', 'ビーチや甘川文化村など無料スポット中心、または安めの有料施設が1つだけ。ロッテワールドのように45,000ウォンを超えるパープル1つなら、BIG3のほうがチケットより安くなります。'),
              ('24H', '高めのパープル施設を1日に2つ。機張のロッテワールド＋スカイラインリュージュは正規83,000ウォン、パス55,000ウォン。'),
              ('BIG3', '数日に分けていくつか：パープル1＋ブルー2で45,000ウォン。3つの合計がそれを超えればお得。例：BUSAN X the SKY＋ケーブルカー＋釜山タワーは正規65,000ウォン。'),
              ('BIG5か48H', '予定が多いとき。計算機でチェックしてどちらが安いか確認を。')]),
            ('買う前に', [
              ('買える人・子ども', '外国人旅行者向けです。Klookは韓国のパスポート所持者は購入不可、公式サイトは海外発行カードのみ。パスは年齢に関係なく同じ料金ですが、子どものチケットは安い（ロッテワールド35,000ウォン）ので、子どもの分は個別チケットと比べてから。'),
              ('週末', '週末に上がる施設もあります。例：アルテミュージアムは平日22,000ウォン、週末25,000ウォン。'),
              ('24時間は最初の施設から', '早めに出て、エリアごとに回りましょう：機張（ロッテワールド、リュージュ）、海雲台（BUSAN X the SKY、海辺列車、スパランド）、松島・南浦（ケーブルカー、釜山タワー）。'),
              ('行く前に確認', '公式のお知らせ（2026-12-07掲載）：2027-01-01から、太宗台ダヌビ列車、釜山ダイヤモンドベイヨット、サーフホリック多大浦、洛東江生態探訪船はパスで無料入場できなくなります（無料は2026-12-31まで）。この4か所は計算機に入っていません。2027年のパスでいくら得になるかを計算するときは、無料入場として数えないでください。Klookに水営湾のヨット運航中止のお知らせがあるため、ヨットは計算機に入れていません。SEA LIFEのように無料ではなく割引の施設もあります。営業日は変わるので、各施設を公式サイトで確認してください。')]),
            ('パスの料金（公式サイト、2027年1月1日）', [
              ('24H：55,000ウォン', '最初のスポットに入った時から24時間、対象スポットに無料で入れます。'),
              ('48H：85,000ウォン', '同じく48時間。'),
              ('BIG3：45,000ウォン', 'スポットを3か所選びます：パープル1か所、ブルー2か所。'),
              ('BIG5：65,000ウォン', '5か所選びます：パープル2か所、ブルー3か所。釜山市の2024年2月の告知では、BIG3・BIG5は初めて使った日から180日間有効です。購入時に最新の条件も確認してください。')]),
            ('元が取れるのは何か所から？', [
              ('24H（55,000ウォン）', '24時間で回るスポットの通常料金の合計が55,000ウォンを超えればお得です。料金の高いパープル2か所ならそうなります。ロッテワールドとリュージュは機張で隣同士：49,000 + 34,000 = 83,000ウォンで、28,000ウォンのお得。BUSAN X the SKYとリュージュなら63,000ウォンで、8,000ウォンのお得。ただしシティツアーバスとBUSAN X the SKYは49,000ウォン、リュージュとでも54,000ウォンで、どちらもパスより安くなります。'),
              ('48H（85,000ウォン）', '48時間で回るスポットの通常料金の合計が85,000ウォンを超えればお得です。ロッテワールド + リュージュ + BUSAN X the SKY = 112,000ウォンで、27,000ウォンのお得。ロッテワールド + リュージュ + 釜山タワー（ブルー）= 95,000ウォンで、10,000ウォンのお得。ロッテワールドとリュージュだけ（83,000ウォン）だと、チケットを買うより2,000ウォン高くなります。'),
              ('BIG3（45,000ウォン）', '3つの合計が45,000ウォンを超えればお得。BUSAN X the SKY＋ケーブルカー＋釜山タワーは65,000ウォンで20,000ウォンお得、パープルをロッテワールドにすると85,000ウォンで40,000ウォンお得。安い施設だけだと逆：シティツアー＋釜山タワー＋映画体験博物館は42,000ウォンでパスより安い。'),
              ('BIG5（65,000ウォン）', 'この組み合わせならお得：ロッテワールド＋リュージュ＋ケーブルカー＋釜山タワー＝119,000ウォン、5つ目を使う前に54,000ウォンお得。安い施設を選ぶなら計算機で確認を。')])]),
    'ko': dict(
      title='비짓부산패스 살 만할까? (2027) 가격·본전 계산·고르는 법 — Wherebusan',
      desc='비짓부산패스 24H 55,000원, 48H 85,000원, BIG3 45,000원, BIG5 65,000원. 공식 입장료로 몇 곳 가야 본전인지 계산해 드려요.',
      h1='비짓부산패스 살 만할까?',
      lead='결론: 아래 계산기에 일정을 체크해 보세요. 하루에 비싼 보라 2곳(롯데월드와 루지는 바로 옆이에요)을 가거나, BIG3로 며칠에 나눠 쓰면 보통 이득이에요. 싼 유료 1곳뿐이거나 무료 명소 위주면 안 사도 돼요. BIG3가 이득인지는 고르는 곳에 따라 달라요. 패스 가격은 2027년 1월 1일, 계산기 시설 가격은 2026년 12월 18일에 공식 사이트에서 확인했어요.',
      secs=[('10초 만에 고르기', [
              ('안 사도 돼요', '해변·감천문화마을 같은 무료 명소 위주이거나 싼 유료 1곳뿐일 때. 롯데월드처럼 45,000원 넘는 보라 1곳이면 BIG3가 그 입장권보다 싸요.'),
              ('24H', '하루에 비싼 보라 2곳. 기장의 롯데월드 + 스카이라인 루지 정가 83,000원 vs 패스 55,000원.'),
              ('BIG3', '며칠에 나눠 몇 곳: 보라 1 + 파랑 2에 45,000원. 세 곳 합이 그보다 커야 이득이에요. 예: 부산엑스더스카이 + 케이블카 + 부산타워 정가 65,000원.'),
              ('BIG5나 48H', '일정이 많을 때. 계산기에 체크해서 뭐가 더 싼지 보세요.')]),
            ('사기 전에', [
              ('누가 살 수 있나·아이', '외국인 여행객용 상품이에요. 클룩은 한국 여권 소지자는 구매 불가라고 하고, 공식 사이트는 해외 발급 카드로만 결제돼요. 패스는 나이와 상관없이 같은 값인데 어린이 입장권은 더 싸서(롯데월드 35,000원), 아이 몫은 개별 입장권과 먼저 비교하세요.'),
              ('주말', '주말에 오르는 곳도 있어요. 예: 아르떼뮤지엄 주중 22,000원, 주말 25,000원.'),
              ('24시간은 첫 입장부터', '일찍 나가서 동네별로 묶으세요: 기장(롯데월드·루지), 해운대(부산엑스더스카이·해변열차·스파랜드), 송도·남포(케이블카·부산타워).'),
              ('가기 전에 확인', '공식 공지(2026-12-07 게시): 2027-01-01부터 태종대 다누비열차, 부산 다이아몬드베이 요트, 서프홀릭 다대포, 낙동강 생태탐방선은 패스로 무료 입장이 안 됩니다(무료는 2026-12-31까지). 이 4곳은 계산기에 포함되어 있지 않으며, 2027년 패스 이용에 따른 절약액을 계산할 때 무료 입장 혜택으로 포함하지 마세요. 클룩에 수영만 요트 운항 중단 공지가 있어서 요트는 계산기에서 뺐어요. 씨라이프처럼 무료가 아니라 할인인 곳도 있어요. 운영일이 바뀌니 공식 사이트에서 곳곳 확인하세요.')]),
            ('패스 가격 (공식 사이트, 2027-01-01)', [
              ('24H: 55,000원', '첫 관광지 입장부터 24시간 동안 제휴 관광지 무료 입장.'),
              ('48H: 85,000원', '같은 조건으로 48시간.'),
              ('BIG3: 45,000원', '관광지 3곳 선택: 보라색 1곳, 파란색 2곳.'),
              ('BIG5: 65,000원', '5곳 선택: 보라색 2곳, 파란색 3곳. 부산시 2024년 2월 공지 기준으로 BIG3·BIG5는 처음 쓴 날부터 180일 동안 유효해요. 살 때 최신 조건도 확인하세요.')]),
            ('본전 계산: 몇 곳 가야 할까?', [
              ('24H (55,000원)', '24시간 안에 가는 곳의 정가 합이 55,000원을 넘으면 이득이에요. 비싼 보라색 두 곳이면 넘어요. 롯데월드랑 루지는 기장에 바로 붙어 있어요: 49,000 + 34,000 = 83,000원, 28,000원 이득. 부산엑스더스카이에 루지를 더하면 63,000원으로 8,000원 이득. 하지만 시티투어버스에 부산엑스더스카이는 49,000원, 루지를 더해도 54,000원이라 둘 다 패스보다 싸요.'),
              ('48H (85,000원)', '48시간 안에 가는 곳의 정가 합이 85,000원을 넘으면 이득이에요. 롯데월드 + 루지 + 부산엑스더스카이 = 112,000원, 27,000원 이득. 롯데월드 + 루지 + 부산타워(파란색) = 95,000원, 10,000원 이득. 롯데월드랑 루지만 가면(83,000원) 표를 따로 사는 것보다 2,000원 손해예요.'),
              ('BIG3 (45,000원)', '세 곳 합이 45,000원을 넘어야 이득이에요. 부산엑스더스카이 + 케이블카 + 부산타워는 65,000원이라 20,000원 이득, 보라를 롯데월드로 고르면 85,000원이라 40,000원 이득. 싼 곳만 고르면 손해예요: 시티투어 + 부산타워 + 영화체험박물관 = 42,000원으로 패스보다 싸요.'),
              ('BIG5 (65,000원)', '이 조합이면 이득이에요: 롯데월드 + 루지 + 케이블카 + 부산타워 = 119,000원, 다섯 번째를 쓰기 전에 54,000원 이득. 싼 곳 위주면 계산기로 확인하세요.')])]),
  }},
  # ------------------------------------------------------------------ eSIM comparison (#46: 10-second pick, same-condition rows, FAQ)
  # Prices read on the official pages on 2026-12-20, in USD (Chrome, live):
  #   Airalo unlimited 3/5/7/10/15/30 d: $11/17/22/29/42/59 (fair use: 3 GB per 24 h, then 1 Mbps).
  #   Airalo GB: 3 d 1 GB $4, 3 GB $6; 7 d 3 GB $7, 5 GB $10, 10 GB $15; 15 d 5 GB $10, 10 GB $17, 20 GB $22; 30 d 10 GB $19, 20 GB $25, 50 GB $45.
  #   Yesim unlimited (5–10 Mbps, no daily cap) 3/5/7/10/15/30 d: $11.55/19.25/26.95/32.93/42.90/62.70.
  #   Yesim GB, all 30 d: 1 GB $2.75; 10 GB $17.60 (-36% of $27.50); 20 GB $25.63 (-53% of $55.00); 30 GB $32.12 (-61% of $82.50).
  {'slug': 'busan-esim', 'area': 'gimhae-airport', 'src': [S_AIRALO, S_AIRALO_GB, S_FUP, S_AIRALO_VAL, S_AIRALO_DEV, S_YESIM], 'aff': ['esim', 'yesim'], 'aff_at': {1: ['esim/plan', 'yesim/plan']}, 'mod': '2026-12-20',
   'see': ['gimhae-airport-to-city', 'taxi'], 'tx': {
    'en': dict(
      title='Busan eSIM (2026): Airalo vs Yesim, unlimited and GB plans compared by days — Wherebusan',
      desc='Airalo and Yesim both sell unlimited and fixed-GB South Korea eSIMs. Same-condition USD prices for 3 to 30 days, how the unlimited plans differ, and what to check before you install. Checked December 2026.',
      h1='Busan eSIM: Airalo vs Yesim',
      lead='Short answer: both sell unlimited and fixed-GB plans for South Korea, and which is cheaper depends on your days and data. Short trip, light use: a small GB plan. Heavy use: unlimited, where Airalo costs less but slows after 3 GB a day and Yesim stays at 5–10 Mbps. Prices in US dollars from each official site on 20 December 2026; Yesim’s 10–30 GB prices are discounts that can end. Confirm at checkout.',
      secs=[('10-second pick', [
              ('Up to a week, maps and messages', 'A small GB plan. Airalo: 3 days 1 GB $4, 3 GB $6; 7 days 3 GB $7. Yesim: 1 GB $2.75, valid 30 days.'),
              ('About 10 GB in a week', 'Airalo 7 days 10 GB $15, or Yesim 10 GB $17.60 (valid 30 days, discount price).'),
              ('Heavy use, you do not want to count', 'Unlimited. 7 days: Airalo $22 (full speed up to 3 GB a day, then 1 Mbps) or Yesim $26.95 (5–10 Mbps the whole time, no daily cap).'),
              ('Two weeks or more', '20 GB: Airalo 15 days $22 or 30 days $25, Yesim 30 days $25.63. More data: Yesim 30 GB $32.12, Airalo 50 GB $45 (30 days).')]),
            ('Same-condition prices, USD (checked 2026-12-20)', [
              ('Unlimited 3 / 5 / 7 days', 'Airalo $11 / $17 / $22 · Yesim $11.55 / $19.25 / $26.95'),
              ('Unlimited 10 / 15 / 30 days', 'Airalo $29 / $42 / $59 · Yesim $32.93 / $42.90 / $62.70'),
              ('30 days 10 GB', 'Airalo $19 · Yesim $17.60'),
              ('30 days 20 GB', 'Airalo $25 · Yesim $25.63'),
              ('The unlimited plans are not the same', 'Airalo: full speed up to 3 GB per 24 hours, then 1 Mbps until it resets. Yesim: 5–10 Mbps for the whole plan by its official listing, no daily limit. Real speed depends on the network.'),
              ('Yesim discounts', 'On 20 Dec Yesim showed 10, 20 and 30 GB at 36%, 53% and 61% off ($27.50, $55.00, $82.50 before discount). Discounts can end.'),
              ('Which days and GB exist', 'Airalo GB plans come as 3, 7, 15 or 30 days; every Yesim GB plan is 30 days. Other combinations are on each site.')]),
            ('Before you buy', [
              ('Data only, no Korean number', 'These plans give data, not a Korean phone number (Yesim lists them as data only; check the Airalo package details). Texts and calls on your home number still go through your own SIM and its roaming rates. App calls such as WhatsApp use data.'),
              ('When the days start', 'For most plans, when the eSIM connects to a network in Korea. A few Airalo packages start as soon as you install, so read the package’s validity policy first.'),
              ('Install before you fly', 'After checking the validity policy, install at home on Wi-Fi so data works when you land at Gimhae. Keep your home SIM in for bank codes by text.'),
              ('Does my phone support eSIM?', 'Dial *#06# in the phone app. If a 32-digit number labelled EID appears, it supports eSIM. The phone must not be locked to your carrier.'),
              ('Running low', 'Many plans can be topped up on the same eSIM; check top-up support in the package details. Network speed and coverage are not guaranteed on either.'),
              ('Phone settings on arrival', 'Turn off data roaming on your home SIM and set the travel eSIM as the line for mobile data, so you are not charged roaming for data.')])]),
    'zh-TW': dict(
      title='釜山 eSIM（2026）：Airalo 還是 Yesim？吃到飽與流量方案依天數比較｜Wherebusan',
      desc='Airalo 和 Yesim 都有韓國吃到飽和固定流量 eSIM。3 到 30 天同條件美元價格、兩家吃到飽差在哪、安裝前要確認的事。2026 年 12 月確認。',
      h1='釜山 eSIM：Airalo 還是 Yesim',
      lead='先說結論：兩家都有韓國吃到飽和固定流量方案，哪家便宜要看天數和用量。短天數、用得少：買小流量方案。用很多：買吃到飽，Airalo 比較便宜但一天超過 3GB 會降速，Yesim 則一直維持 5～10Mbps。價格為 2026 年 12 月 20 日各家官網的美元價格；Yesim 10～30GB 是折扣價，可能會結束。結帳時請再確認。',
      secs=[('10 秒決定', [
              ('一週內、主要用地圖和訊息', '小流量方案。Airalo：3 天 1GB $4、3GB $6；7 天 3GB $7。Yesim：1GB $2.75、效期 30 天。'),
              ('一週大約用 10GB', 'Airalo 7 天 10GB $15，或 Yesim 10GB $17.60（效期 30 天、折扣價）。'),
              ('用很多、不想算流量', '吃到飽。7 天：Airalo $22（每天高速到 3GB，之後 1Mbps）或 Yesim $26.95（整段期間 5～10Mbps，沒有每日上限）。'),
              ('待兩週以上', '20GB：Airalo 15 天 $22 或 30 天 $25，Yesim 30 天 $25.63。要更多：Yesim 30GB $32.12、Airalo 50GB $45（30 天）。')]),
            ('同條件價格（美元，2026-12-20 確認）', [
              ('吃到飽 3 / 5 / 7 天', 'Airalo $11 / $17 / $22 · Yesim $11.55 / $19.25 / $26.95'),
              ('吃到飽 10 / 15 / 30 天', 'Airalo $29 / $42 / $59 · Yesim $32.93 / $42.90 / $62.70'),
              ('30 天 10GB', 'Airalo $19 · Yesim $17.60'),
              ('30 天 20GB', 'Airalo $25 · Yesim $25.63'),
              ('兩家吃到飽不一樣', 'Airalo：每 24 小時高速到 3GB，之後 1Mbps 直到重置。Yesim：官方標示整個方案期間 5～10Mbps，沒有每日上限。實際速度依網路狀況而定。'),
              ('Yesim 折扣', '12/20 Yesim 的 10、20、30GB 顯示 36%、53%、61% 折扣（原價 $27.50、$55.00、$82.50）。折扣可能會結束。'),
              ('有哪些天數和流量', 'Airalo 流量方案有 3、7、15、30 天；Yesim 流量方案全部 30 天。其他組合請看各家網站。')]),
            ('買之前', [
              ('只有網路，沒有韓國號碼', '這些方案只有數據，沒有韓國電話號碼（Yesim 標示為僅數據；Airalo 請看方案說明）。原本號碼的簡訊和通話仍走你自己的 SIM 和漫遊費率。WhatsApp 等 App 通話用的是網路。'),
              ('天數什麼時候開始算', '大部分方案是 eSIM 在韓國連上網路時開始。少數 Airalo 方案一安裝就開始，請先看方案的效期規定。'),
              ('出發前安裝', '確認效期規定後，在家用 Wi-Fi 裝好，降落金海機場就能上網。原本的 SIM 留著，收銀行簡訊驗證碼用。'),
              ('手機支援 eSIM 嗎？', '在電話 App 撥 *#06#。出現標示 EID 的 32 位數字就支援。手機不能被電信商鎖定。'),
              ('快用完時', '很多方案能在同一張 eSIM 加值，請在方案說明確認是否支援。兩家都不保證網速和訊號範圍。'),
              ('落地後的手機設定', '把原本 SIM 的數據漫遊關掉，並把旅遊 eSIM 設為行動數據線路，數據就不會被收漫遊費。')])]),
    'ja': dict(
      title='釜山のeSIM（2026）：AiraloかYesimか、無制限とGBプランを日数で比較｜Wherebusan',
      desc='AiraloとYesimはどちらも韓国の無制限・データ量プランのeSIMがあります。3〜30日の同じ条件のドル料金、無制限の違い、インストール前の確認点。2026年12月確認。',
      h1='釜山のeSIM：AiraloかYesimか',
      lead='結論：どちらも韓国の無制限とデータ量プランがあり、どちらが安いかは日数と使う量しだいです。短い旅で使う量が少なければ小さいGBプラン。たくさん使うなら無制限で、Airaloは安いけれど1日3GBを超えると遅くなり、Yesimはずっと5〜10Mbpsです。料金は2026年12月20日に各社公式サイトで見た米ドル価格で、Yesimの10〜30GBは割引価格なので終わることがあります。購入時に確認してください。',
      secs=[('10秒で決める', [
              ('1週間まで・地図とメッセージ中心', '小さいGBプラン。Airalo：3日1GB $4、3GB $6、7日3GB $7。Yesim：1GB $2.75、30日有効。'),
              ('1週間で10GBくらい', 'Airalo 7日10GB $15、またはYesim 10GB $17.60（30日有効・割引価格）。'),
              ('たくさん使う・量を気にしたくない', '無制限。7日：Airalo $22（高速は1日3GBまで、その後1Mbps）またはYesim $26.95（期間中ずっと5〜10Mbps、1日の上限なし）。'),
              ('2週間以上', '20GB：Airalo 15日 $22か30日 $25、Yesim 30日 $25.63。もっと使うなら：Yesim 30GB $32.12、Airalo 50GB $45（30日）。')]),
            ('同じ条件の料金（米ドル、2026-12-20確認）', [
              ('無制限 3 / 5 / 7日', 'Airalo $11 / $17 / $22 · Yesim $11.55 / $19.25 / $26.95'),
              ('無制限 10 / 15 / 30日', 'Airalo $29 / $42 / $59 · Yesim $32.93 / $42.90 / $62.70'),
              ('30日 10GB', 'Airalo $19 · Yesim $17.60'),
              ('30日 20GB', 'Airalo $25 · Yesim $25.63'),
              ('無制限の中身は同じではない', 'Airalo：24時間ごとに3GBまで高速、その後リセットまで1Mbps。Yesim：公式表示では期間中ずっと5〜10Mbps、1日の上限なし。実際の速度は回線状況しだいです。'),
              ('Yesimの割引', '12/20時点でYesimの10・20・30GBは36%・53%・61%引き（割引前 $27.50・$55.00・$82.50）。割引は終わることがあります。'),
              ('ある日数とGB', 'AiraloのGBプランは3・7・15・30日、YesimのGBプランはすべて30日。ほかの組み合わせは各社サイトで。')]),
            ('買う前に', [
              ('データだけ、韓国の番号なし', 'これらのプランはデータだけで、韓国の電話番号は付きません（Yesimはデータ専用と表示、Airaloはプラン詳細で確認）。自分の番号のSMSや通話は、これまでのSIMとローミング料金のままです。WhatsAppなどのアプリ通話はデータを使います。'),
              ('日数はいつから', 'ほとんどのプランはeSIMが韓国でネットワークにつながった時から。インストールした時点で始まるAiraloのプランもあるので、先に有効期間の規定を読みましょう。'),
              ('出発前にインストール', '有効期間の規定を確認したら、自宅のWi-Fiで入れておけば金海空港に着いてすぐ使えます。銀行のSMS認証用に、いつものSIMは入れたままに。'),
              ('スマホはeSIM対応？', '電話アプリで *#06# を押し、EIDと書かれた32桁の番号が出れば対応しています。キャリアのSIMロックがかかっていないことも必要です。'),
              ('残りが少なくなったら', '同じeSIMにチャージできるプランが多いですが、対応しているかはプラン詳細で確認を。どちらも通信速度やエリアは保証していません。'),
              ('着いたらスマホの設定', 'いつものSIMのデータローミングをオフにし、旅行用eSIMをモバイルデータの回線に設定すれば、データのローミング料金がかかりません。')])]),
    'ko': dict(
      title='부산 eSIM (2026): Airalo vs Yesim, 무제한·용량제를 일수별로 비교 — Wherebusan',
      desc='Airalo와 Yesim 둘 다 한국 무제한·용량제 eSIM이 있어요. 3~30일 같은 조건 달러 가격, 무제한이 어떻게 다른지, 설치 전에 확인할 것. 2026년 12월 확인.',
      h1='부산 eSIM: Airalo vs Yesim',
      lead='결론: 두 곳 다 한국 무제한과 용량제가 있고, 어디가 싼지는 일수와 쓰는 양에 따라 달라요. 짧게 가볍게 쓰면 작은 용량제. 많이 쓰면 무제한인데, Airalo가 더 싸지만 하루 3GB를 넘으면 느려지고 Yesim은 내내 5~10Mbps예요. 가격은 2026년 12월 20일 각 공식 사이트의 달러 가격이고, Yesim 10~30GB는 할인가라 끝날 수 있어요. 결제할 때 다시 확인하세요.',
      secs=[('10초 만에 고르기', [
              ('일주일 이내, 지도·메신저 위주', '작은 용량제. Airalo: 3일 1GB $4, 3GB $6, 7일 3GB $7. Yesim: 1GB $2.75, 기간 30일.'),
              ('일주일에 10GB쯤', 'Airalo 7일 10GB $15, 또는 Yesim 10GB $17.60(기간 30일, 할인가).'),
              ('많이 쓰고 용량 신경 쓰기 싫으면', '무제한. 7일: Airalo $22(하루 3GB까지 고속, 그다음 1Mbps) 또는 Yesim $26.95(기간 내내 5~10Mbps, 하루 한도 없음).'),
              ('2주 이상', '20GB: Airalo 15일 $22 또는 30일 $25, Yesim 30일 $25.63. 더 많이: Yesim 30GB $32.12, Airalo 50GB $45(30일).')]),
            ('같은 조건 가격 (달러, 2026-12-20 확인)', [
              ('무제한 3 / 5 / 7일', 'Airalo $11 / $17 / $22 · Yesim $11.55 / $19.25 / $26.95'),
              ('무제한 10 / 15 / 30일', 'Airalo $29 / $42 / $59 · Yesim $32.93 / $42.90 / $62.70'),
              ('30일 10GB', 'Airalo $19 · Yesim $17.60'),
              ('30일 20GB', 'Airalo $25 · Yesim $25.63'),
              ('무제한이라도 내용이 달라요', 'Airalo: 24시간마다 3GB까지 고속, 그다음 풀릴 때까지 1Mbps. Yesim: 공식 표기로 요금제 기간 내내 5~10Mbps, 하루 한도 없음. 실제 속도는 망 상태에 따라 달라요.'),
              ('Yesim 할인', '12/20 기준 Yesim 10·20·30GB가 36%·53%·61% 할인으로 표시됐어요(할인 전 $27.50·$55.00·$82.50). 할인은 끝날 수 있어요.'),
              ('있는 일수와 용량', 'Airalo 용량제는 3·7·15·30일, Yesim 용량제는 모두 30일이에요. 다른 조합은 각 사이트에서 보세요.')]),
            ('사기 전에', [
              ('데이터만, 한국 번호 없음', '이 요금제들은 데이터만 되고 한국 전화번호는 없어요(Yesim은 데이터 전용으로 표시, Airalo는 상품 상세 확인). 원래 번호의 문자·통화는 원래 유심과 그 로밍 요금으로 가요. 왓츠앱 같은 앱 통화는 데이터를 써요.'),
              ('일수는 언제부터', '대부분 eSIM이 한국에서 네트워크에 연결될 때부터예요. 설치하자마자 시작하는 Airalo 상품도 있으니 상품의 유효기간 정책부터 읽으세요.'),
              ('출국 전에 설치', '유효기간 정책을 확인한 뒤 집 와이파이로 깔아두면 김해공항 내리자마자 돼요. 은행 문자 인증용으로 원래 유심은 그대로 두세요.'),
              ('내 폰이 eSIM 되나요?', '전화 앱에서 *#06#을 눌러 EID라는 32자리 번호가 나오면 돼요. 통신사 잠금이 없어야 해요.'),
              ('다 써갈 때', '같은 eSIM에 충전되는 상품이 많지만, 되는지는 상품 상세에서 확인하세요. 두 곳 모두 속도·커버리지를 보장하진 않아요.'),
              ('도착하면 폰 설정', '원래 유심의 데이터 로밍을 끄고 여행용 eSIM을 모바일 데이터 회선으로 지정하면 데이터 로밍 요금이 안 나가요.')])]),
  }},
]

NAMES = {
  'visit-busan-pass': {'en': 'Is the Visit Busan Pass worth it?', 'zh-TW': 'Visit Busan Pass 值得買嗎？', 'ja': 'ビジット釜山パスはお得？', 'ko': '비짓부산패스 살 만할까?'},
  'busan-esim': {'en': 'eSIM: Airalo vs Yesim', 'zh-TW': 'eSIM：Airalo 還是 Yesim', 'ja': 'eSIM：AiraloかYesimか', 'ko': 'eSIM: Airalo vs Yesim'},
}

# Buy link under the calculator result and share button (#36). ko links to the official site (no commission), see gen.py PASSURL.
CALC_BUY = {
  'en': {'best': 'Buy the {n} pass on Klook', 'any': 'Visit Busan Pass on Klook', 'small': 'Pick the pass type the calculator shows when you buy.',
         'share': 'Copy a link to this result', 'copied': 'Link copied.', 'copy': 'Copy this link:'},
  'zh-TW': {'best': '在 KKday 買 {n} 通票', 'any': '在 KKday 看 Visit Busan Pass', 'small': '購買時選計算機顯示的通票種類。',
            'share': '複製這個計算結果的連結', 'copied': '已複製連結。', 'copy': '請複製這個連結：'},
  'ja': {'best': '{n}パスを Klook で買う', 'any': 'Klook でビジット釜山パスを見る', 'small': '購入時は計算機に出たパスの種類を選んでください。',
         'share': 'この計算結果のリンクをコピー', 'copied': 'リンクをコピーしました。', 'copy': 'このリンクをコピーしてください：'},
  'ko': {'best': '공식 사이트에서 {n} 패스 보기 (외국인 여행객용)', 'any': '비짓부산패스 공식 사이트 (외국인 여행객용)', 'small': '한국 여권 소지자는 살 수 없어요(클룩 판매 조건). 공식 사이트는 해외 발급 카드로만 결제돼요.',
         'share': '이 계산 결과 링크 복사', 'copied': '링크를 복사했어요.', 'copy': '이 링크를 복사하세요:'},
}
# Question-style FAQ (#36). Answers reuse only facts already on this page (official site and Busan City, checked 2026-12-18).
FAQ = {
  'en': [
    ('Is Lotte World alone enough to make the pass worth it?', 'Lotte World alone (₩49,000) already costs more than BIG3 (₩45,000), so BIG3 is the cheapest choice and your two Blue picks come on top. It is less than 24H (₩55,000), so 24H pays off only when that day adds up to more than ₩55,000: with the Museum of Movies (₩59,000) you save ₩4,000, with the Skyline Luge next door (₩83,000) ₩28,000. Tick your plan in the calculator to see which pass is cheapest.'),
    ('Do children pay the same for the pass?', 'Yes, the pass costs the same at every age, while child tickets are cheaper (Lotte World ₩35,000). Compare child tickets before buying a pass for a child.'),
    ('Can I buy it with a Korean passport?', 'No. It is sold to foreign visitors: Klook says it is not for Korean passport holders, and the official site takes only overseas-issued cards.'),
    ('When do the 24 hours start?', 'At your first attraction, not when you buy. Start early and group attractions by area: Gijang (Lotte World, luge), Haeundae (BUSAN X the SKY, Beach Train, Spaland), Songdo and Nampo (Cable Car, Busan Tower).'),
    ('How long can I use BIG3 and BIG5?', "Busan City's February 2024 notice says BIG3 and BIG5 stay valid for 180 days from the first day you use them. Check the current terms when you buy.")],
  'zh-TW': [
    ('只去樂天世界，買通票划算嗎？', '只去樂天世界（49,000 韓元）就已經比 BIG3（45,000 韓元）貴，所以 BIG3 最划算，還多兩個藍色景點。但比 24H（55,000 韓元）便宜，24H 要那一天合計超過 55,000 韓元才划算：加電影體驗博物館（59,000 韓元）省 4,000 韓元，加隔壁的斜坡滑車（83,000 韓元）省 28,000 韓元。用計算機勾選行程，看哪種通票最便宜。'),
    ('小孩的通票也一樣價錢嗎？', '是，通票不分年齡同價，但兒童門票比較便宜（樂天世界 35,000 韓元）。幫小孩買之前請先比較兒童票。'),
    ('持韓國護照可以買嗎？', '不行。這是給外國旅客的商品：Klook 註明韓國護照持有人不能購買，官方網站只收海外發行的信用卡。'),
    ('24 小時從什麼時候開始算？', '從第一個景點入場開始，不是購買時。早點出發，按區域排：機張（樂天世界、斜坡滑車）、海雲台（BUSAN X the SKY、海邊列車、Spaland）、松島與南浦（纜車、釜山塔）。'),
    ('BIG3、BIG5 可以用多久？', '根據釜山市 2024 年 2 月公告，BIG3 和 BIG5 從第一次使用那天起 180 天內有效。購買時請再確認最新條款。')],
  'ja': [
    ('ロッテワールドだけでも元は取れる？', 'ロッテワールドだけ（49,000ウォン）でBIG3（45,000ウォン）より高いので、いちばん安いのはBIG3で、ブルー2つが上乗せになります。24H（55,000ウォン）よりは安いので、24Hはその日の合計が55,000ウォンを超えたときだけお得：映画体験博物館を足すと59,000ウォンで4,000ウォン、隣のスカイラインリュージュなら83,000ウォンで28,000ウォンお得。どのパスが安いかは計算機で確認を。'),
    ('子どもも同じ料金？', 'はい、パスは年齢に関係なく同じ料金ですが、子どものチケットは安い（ロッテワールド35,000ウォン）ので、子どもの分は個別チケットと比べてから。'),
    ('韓国のパスポートで買える？', '買えません。外国人旅行者向けで、Klookは韓国のパスポート所持者は購入不可、公式サイトは海外発行カードのみです。'),
    ('24時間はいつから数える？', '購入時ではなく最初の施設に入った時からです。早めに出て、エリアごとに回りましょう：機張（ロッテワールド、リュージュ）、海雲台（BUSAN X the SKY、海辺列車、スパランド）、松島・南浦（ケーブルカー、釜山タワー）。'),
    ('BIG3・BIG5はどれくらい使える？', '釜山市の2024年2月の告知では、初めて使った日から180日間有効です。購入時に最新の条件も確認してください。')],
  'ko': [
    ('롯데월드 하나만 가도 본전이에요?', '롯데월드만(49,000원)으로도 BIG3(45,000원)보다 비싸서 제일 싼 건 BIG3이고, 파랑 2곳이 덤이에요. 24H(55,000원)보다는 싸서, 24H는 그날 합계가 55,000원을 넘을 때만 이득이에요: 영화체험박물관을 더하면 59,000원으로 4,000원, 바로 옆 스카이라인 루지면 83,000원으로 28,000원 이득. 어떤 패스가 제일 싼지는 계산기로 확인하세요.'),
    ('아이도 패스 값이 같아요?', '네, 패스는 나이와 상관없이 같은 값인데 어린이 입장권은 더 싸요(롯데월드 35,000원). 아이 몫은 개별 입장권과 먼저 비교하세요.'),
    ('한국 여권으로 살 수 있어요?', '못 사요. 외국인 여행객용 상품이라 클룩은 한국 여권 소지자는 구매 불가라고 하고, 공식 사이트는 해외 발급 카드로만 결제돼요.'),
    ('24시간은 언제부터 세요?', '사는 때가 아니라 첫 시설에 입장할 때부터예요. 일찍 나가서 동네별로 묶으세요: 기장(롯데월드·루지), 해운대(부산엑스더스카이·해변열차·스파랜드), 송도·남포(케이블카·부산타워).'),
    ('BIG3·BIG5는 얼마나 오래 쓸 수 있어요?', '부산시 2024년 2월 공지 기준으로 처음 쓴 날부터 180일 동안 유효해요. 살 때 최신 조건도 확인하세요.')],
}
for _g in GUIDES:
    if _g['slug'] == 'visit-busan-pass':
        for _l, _f in FAQ.items():
            _g['tx'][_l]['faq'] = _f

# Same eSIM links, conditional wording right under the price table (#46, fixed after #48 review). USD prices as checked 2026-12-20.
AFF_ALT = {
  ('esim', 'plan'): {
     'en': ('Airalo South Korea eSIM: unlimited or GB', 'Unlimited from $11 for 3 days, GB plans from $4 (20 Dec). Unlimited is full speed up to 3 GB a day.'),
     'zh-TW': ('Airalo 韓國 eSIM：吃到飽或流量', '吃到飽 3 天 $11 起，流量方案 $4 起（12/20）。吃到飽每天高速到 3GB。'),
     'ja': ('Airalo 韓国eSIM：無制限かGBか', '無制限は3日 $11 から、GBプランは $4 から（12/20）。無制限の高速は1日3GBまで。'),
     'ko': ('Airalo 한국 eSIM: 무제한 또는 용량제', '무제한 3일 $11부터, 용량제 $4부터(12/20). 무제한은 하루 3GB까지 고속.')},
  ('yesim', 'plan'): {
     'en': ('Yesim South Korea eSIM: 30-day GB or steady unlimited', 'GB plans from $2.75, all valid 30 days; 10–30 GB were on discount (20 Dec). Unlimited runs at 5–10 Mbps.'),
     'zh-TW': ('Yesim 韓國 eSIM：30 天流量或穩定吃到飽', '流量方案 $2.75 起、效期都是 30 天；10～30GB 為折扣價（12/20）。吃到飽為 5～10Mbps。'),
     'ja': ('Yesim 韓国eSIM：30日GBか一定速度の無制限', 'GBプランは $2.75 から、すべて30日有効。10〜30GBは割引価格（12/20）。無制限は5〜10Mbps。'),
     'ko': ('Yesim 한국 eSIM: 30일 용량제 또는 일정 속도 무제한', '용량제 $2.75부터, 모두 30일. 10~30GB는 할인가(12/20). 무제한은 5~10Mbps.')},
}

# Question-style FAQ (#46). Answers use only the official pages above (Airalo, Yesim), read 2026-12-20.
ESIM_FAQ = {
  'en': [
    ('What happens on unlimited after 3 GB in a day?', 'On Airalo, speed drops to 1 Mbps until the 24-hour allowance resets, counted from activation, not midnight. Yesim unlimited has no daily limit but is listed at 5–10 Mbps the whole time; real speed depends on the network. Maps and messages work on both; video is slower.'),
    ('When does the validity period start?', 'Not when you buy. For most Airalo packages it starts when the eSIM connects to a supported network in Korea; a few start as soon as you install, so check the package details. Yesim says validity begins on connection to a compatible network, and the plan must be activated within 90 days of purchase.'),
    ('Should I install it before I leave?', 'Usually, yes: install at home on Wi-Fi so data works when you land at Gimhae. First read the package’s validity policy, because a few Airalo packages start counting days as soon as you install; for those, install just before you fly.'),
    ('How do I know if my phone supports eSIM?', 'Dial *#06# in the phone app. If a 32-digit number labelled EID appears, the phone supports eSIM. It must also not be locked to your carrier; check your settings or ask your carrier.'),
    ('Do I get a Korean phone number or texts?', 'No. These plans give data only. Texts and calls on your home number go through your own SIM and its roaming rates, so keep it in for bank codes. App calls such as WhatsApp use the eSIM data.')],
  'zh-TW': [
    ('吃到飽一天超過 3GB 會怎樣？', 'Airalo 會降到 1Mbps，直到 24 小時額度重置（從啟用時間起算，不是半夜）。Yesim 吃到飽沒有每日上限，但官方標示整段期間 5～10Mbps，實際速度依網路而定。兩家地圖、訊息都能用，影片會比較慢。'),
    ('效期從什麼時候開始算？', '不是購買時。Airalo 大部分方案從 eSIM 在韓國連上支援的網路時開始算；少數方案一安裝就開始，請看方案說明。Yesim 表示效期從連上相容網路時開始，購買後 90 天內要啟用。'),
    ('要出發前先裝好嗎？', '通常要：在家用 Wi-Fi 裝好，降落金海機場就能上網。但請先看方案的效期規定，少數 Airalo 方案一安裝就開始算天數，這種請在出發前一刻再裝。'),
    ('怎麼知道我的手機支不支援 eSIM？', '在電話 App 撥 *#06#。出現標示 EID 的 32 位數字就支援 eSIM。手機也不能被電信商鎖定，請看設定或問你的電信商。'),
    ('會有韓國號碼或簡訊嗎？', '沒有。這些方案只有數據。原本號碼的簡訊和通話走你自己的 SIM 和漫遊費率，所以請留著它收銀行驗證碼。WhatsApp 等 App 通話用的是 eSIM 的網路。')],
  'ja': [
    ('無制限で1日3GBを超えたら？', 'Airaloは24時間ごとのリセット（有効化した時刻から、午前0時ではない）まで1Mbpsに落ちます。Yesimの無制限は1日の上限がない代わりに、公式表示ではずっと5〜10Mbps（実際の速度は回線しだい）です。どちらも地図・メッセージは使えますが、動画は遅めです。'),
    ('有効期間はいつから数える？', '購入時からではありません。Airaloのほとんどのプランは、eSIMが韓国で対応ネットワークにつながった時から。インストールした時点で始まるプランもまれにあるので、プランの説明を確認してください。Yesimは対応ネットワークに接続した時から始まり、購入から90日以内に有効化が必要としています。'),
    ('出発前にインストールすべき？', 'ふつうは、はい。自宅のWi-Fiで入れておけば金海空港に着いてすぐ使えます。ただし先にプランの有効期間の規定を読んでください。インストールした時点で日数が始まるAiraloのプランもあり、その場合は出発の直前に入れましょう。'),
    ('自分のスマホがeSIM対応か知るには？', '電話アプリで *#06# を押し、EIDと書かれた32桁の番号が出れば対応しています。キャリアのSIMロックがかかっていないことも必要なので、設定で確認するかキャリアに問い合わせを。'),
    ('韓国の電話番号やSMSは付く？', '付きません。これらのプランはデータだけです。自分の番号のSMSや通話はいつものSIMとローミング料金のままなので、銀行の認証用に入れたままに。WhatsAppなどのアプリ通話はeSIMのデータを使います。')],
  'ko': [
    ('무제한에서 하루 3GB를 넘기면요?', 'Airalo는 24시간 한도가 풀릴 때까지(자정이 아니라 활성화 시점 기준) 1Mbps로 느려져요. Yesim 무제한은 하루 한도가 없는 대신 공식 표기로 내내 5~10Mbps예요(실제 속도는 망 상태에 따라 달라요). 둘 다 지도·메신저는 되고 영상은 느려요.'),
    ('기간은 언제부터 세요?', '산 때부터가 아니에요. Airalo 대부분 상품은 eSIM이 한국에서 지원 네트워크에 연결될 때부터고, 설치하자마자 시작하는 상품도 드물게 있으니 상품 설명을 확인하세요. Yesim은 호환 네트워크에 연결될 때부터 기간이 시작되고, 산 뒤 90일 안에 활성화해야 한대요.'),
    ('출국 전에 설치해야 해요?', '보통은 네. 집 와이파이로 깔아두면 김해공항 내리자마자 돼요. 다만 상품의 유효기간 정책부터 보세요. 설치하자마자 일수가 시작되는 Airalo 상품도 있어서, 그런 건 출국 직전에 까세요.'),
    ('내 폰이 eSIM 되는지 어떻게 알아요?', '전화 앱에서 *#06#을 눌러 EID라는 32자리 번호가 나오면 eSIM이 돼요. 통신사 잠금도 없어야 하니 설정에서 보거나 통신사에 물어보세요.'),
    ('한국 번호나 문자가 생겨요?', '아니요. 이 요금제들은 데이터만 돼요. 원래 번호의 문자·통화는 원래 유심과 로밍 요금으로 가니, 은행 인증용으로 원래 유심은 그대로 두세요. 왓츠앱 같은 앱 통화는 eSIM 데이터를 써요.')],
}
for _g in GUIDES:
    if _g['slug'] == 'busan-esim':
        for _l, _f in ESIM_FAQ.items():
            _g['tx'][_l]['faq'] = _f
