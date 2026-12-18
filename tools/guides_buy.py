"""Buying-decision guides (checked 2026-12-16): Visit Busan Pass break-even, Busan eSIM comparison.

Every price here was read on the official site on 2026-12-16 and is repeated in the page lead with that date.
Break-even sums are plain addition of the listed adult prices; keep them in step if a price changes.
"""

S_VBP = ('Visit Busan Pass official site: pass prices (checked 2026-12-18)', 'https://www.visitbusanpass.com/')
S_VBPA = ('Visit Busan Pass official site: attraction pages and regular adult prices (checked 2026-12-18)', 'https://www.visitbusanpass.com/attractions')
S_KLN = ('Klook Visit Busan Pass page: facility notice (Suyeongman yacht unavailable), checked 2026-12-18', 'https://www.klook.com/activity/81576-visit-busan-pass/')
S_BUSAN = ('Busan City notice (16 Feb 2024): Visit Busan Pass types and BIG3/BIG5 validity', 'https://www.busan.go.kr/eng/bsnews01/1610727')
S_FUP = ('Airalo: unlimited data plans fair use policy (checked 2026-12-16)', 'https://www.airalo.com/ko/m/resources/unlimited-data-plans-fair-use-policy')
S_AIRALO = ('Airalo: South Korea eSIM plans (checked 2026-12-16)', 'https://www.airalo.com/south-korea-esim')
S_YESIM = ('Yesim: South Korea eSIM plans (checked 2026-12-16)', 'https://yesim.app/country/south-korea/')


# Calculator items: adult regular prices from each attraction's page on the official Visit Busan Pass site (2026-12-18).
# P = Purple group, B = Blue group. Only attractions with one fixed adult price are listed (no "varies by product").
# Diamond Bay Yacht is left out: Klook's notice on 2026-12-18 says Suyeongman yacht operations are currently unavailable.
CALC_ITEMS = [
  ('lotte', 'P', 49000, {'en': 'Lotte World Adventure Busan', 'zh-TW': '樂天世界釜山', 'ja': 'ロッテワールド釜山', 'ko': '롯데월드 어드벤처 부산'}),
  ('luge', 'P', 34000, {'en': 'Skyline Luge Busan (2 rides)', 'zh-TW': 'Skyline Luge 斜坡滑車（2 次）', 'ja': 'スカイラインリュージュ（2回）', 'ko': '스카이라인 루지 (2회)'}),
  ('clubd', 'P', 33000, {'en': 'Club D Oasis (water park)', 'zh-TW': 'Club D Oasis 水上樂園', 'ja': 'クラブD オアシス', 'ko': '클럽디 오아시스'}),
  ('xsky', 'P', 29000, {'en': 'BUSAN X the SKY', 'zh-TW': 'BUSAN X the SKY', 'ja': 'BUSAN X the SKY', 'ko': '부산엑스더스카이'}),
  ('spaland', 'P', 26000, {'en': 'Spaland Centum City', 'zh-TW': 'Spaland 汗蒸幕', 'ja': 'スパランド センタムシティ', 'ko': '스파랜드 센텀시티'}),
  ('citytour', 'P', 20000, {'en': 'Busan City Tour bus', 'zh-TW': '釜山城市觀光巴士', 'ja': '釜山シティツアーバス', 'ko': '부산 시티투어버스'}),
  ('sealife', 'B', 32000, {'en': 'SEA LIFE Busan Aquarium', 'zh-TW': 'SEA LIFE 釜山水族館', 'ja': 'シーライフ釜山水族館', 'ko': '씨라이프 부산아쿠아리움'}),
  ('cable', 'B', 24000, {'en': 'Songdo Marine Cable Car (Crystal)', 'zh-TW': '松島海上纜車（水晶車廂）', 'ja': '松島海上ケーブルカー（クリスタル）', 'ko': '송도해상케이블카 (크리스탈)'}),
  ('arte', 'B', 22000, {'en': 'Arte Museum Busan (weekday)', 'zh-TW': 'Arte Museum 釜山（平日）', 'ja': 'アルテミュージアム釜山（平日）', 'ko': '아르떼뮤지엄 부산 (주중)'}),
  ('running', 'B', 19000, {'en': 'Running Man Busan', 'zh-TW': 'Running Man 釜山', 'ja': 'ランニングマン釜山', 'ko': '런닝맨 부산점'}),
  ('museumone', 'B', 18000, {'en': 'Museum One', 'zh-TW': 'Museum One', 'ja': 'ミュージアムワン', 'ko': '뮤지엄 원'}),
  ('train', 'B', 16000, {'en': 'Haeundae Beach Train', 'zh-TW': '海雲台海邊列車', 'ja': '海雲台海辺列車', 'ko': '해운대 해변열차'}),
  ('tower', 'B', 12000, {'en': 'Busan Tower', 'zh-TW': '釜山塔', 'ja': '釜山タワー', 'ko': '부산타워'}),
  ('movie', 'B', 10000, {'en': 'Busan Museum of Movies', 'zh-TW': '釜山電影體驗博物館', 'ja': '釜山映画体験博物館', 'ko': '부산영화체험박물관'}),
]
CALC_TX = {
  'en': {'same': 'same as tickets', 'busy': '{n} places in 24 hours is a lot. If it will not fit, compare 48H or BIG5.', 'h': 'Calculator: tick what you plan to visit', 'P': 'Purple', 'B': 'Blue', 'empty': 'Tick the attractions you plan to visit.',
         'sum': 'Tickets bought separately: ₩{t}', 'opt': '{n}: ₩{c}', 'save': 'save ₩{d}', 'more': '₩{d} more than tickets', 'rest': ' (incl. ₩{r} not covered)',
         'best': 'Best for this plan: {n}', 'none': 'Best for this plan: buy tickets, skip the pass',
         'note': 'Adult prices from the official site (2026-12-18). 24H and 48H assume you fit everything into the time window. BIG3 covers 1 Purple + 2 Blue, BIG5 2 Purple + 3 Blue; we count your most expensive picks and add the rest at full price.'},
  'zh-TW': {'same': '和買票一樣', 'busy': '24 小時內去 {n} 個地方很趕。走不完的話，比較 48H 或 BIG5。', 'h': '計算機：勾選你打算去的景點', 'P': '紫色', 'B': '藍色', 'empty': '勾選你打算去的景點。',
         'sum': '分開買票：{t} 韓元', 'opt': '{n}：{c} 韓元', 'save': '省 {d} 韓元', 'more': '比買票多 {d} 韓元', 'rest': '（含 {r} 韓元不在範圍內）',
         'best': '這個行程最划算：{n}', 'none': '這個行程最划算：直接買票，不用買通票',
         'note': '成人價格來自官方網站（2026-12-18）。24H 和 48H 假設你能在時間內走完。BIG3 含紫色 1 + 藍色 2，BIG5 含紫色 2 + 藍色 3；我們算進你選的最貴景點，其餘以原價加上。'},
  'ja': {'same': 'チケットと同額', 'busy': '24時間で{n}か所はかなり大変。回りきれなければ48HかBIG5と比べて。', 'h': '計算機：行く予定の施設にチェック', 'P': 'パープル', 'B': 'ブルー', 'empty': '行く予定の施設にチェックしてください。',
         'sum': 'チケットを個別に買うと：{t}ウォン', 'opt': '{n}：{c}ウォン', 'save': '{d}ウォンお得', 'more': 'チケットより{d}ウォン高い', 'rest': '（対象外{r}ウォン込み）',
         'best': 'この予定でいちばんお得：{n}', 'none': 'この予定でいちばんお得：パスは買わず個別チケット',
         'note': '大人料金は公式サイト（2026-12-18）より。24H・48Hは時間内に全部回れる前提です。BIG3はパープル1＋ブルー2、BIG5はパープル2＋ブルー3。高い施設から数え、残りは正規料金で足しています。'},
  'ko': {'same': '따로 사는 것과 같음', 'busy': '24시간에 {n}곳은 빡빡해요. 다 못 돌 것 같으면 48H나 BIG5와 비교하세요.', 'h': '계산기: 갈 곳을 체크하세요', 'P': '보라', 'B': '파랑', 'empty': '갈 예정인 곳을 체크하세요.',
         'sum': '따로 사면: {t}원', 'opt': '{n}: {c}원', 'save': '{d}원 절약', 'more': '그냥 사는 것보다 {d}원 더 비쌈', 'rest': ' (포함 안 되는 {r}원 포함)',
         'best': '이 일정엔 이게 제일 이득: {n}', 'none': '이 일정엔 패스 없이 따로 사는 게 이득',
         'note': '성인 요금은 공식 사이트 기준(2026-12-18). 24H·48H는 시간 안에 다 돈다고 가정했어요. BIG3는 보라 1 + 파랑 2, BIG5는 보라 2 + 파랑 3이고, 비싼 곳부터 넣고 남는 곳은 정가로 더했어요.'},
}

GUIDES = [
  # ------------------------------------------------------------------ Visit Busan Pass
  {'slug': 'visit-busan-pass', 'area': 'haeundae', 'src': [S_VBP, S_VBPA, S_BUSAN, S_KLN], 'pass': True, 'mod': '2026-12-18', 'calc_at': 0, 'pass_at': 0,
   'see': ['transit-card', 'busan-esim'], 'tx': {
    'en': dict(
      title='Is the Visit Busan Pass worth it? (2026) Prices, break-even math and which pass to pick — Wherebusan',
      desc='Visit Busan Pass 24H ₩55,000, 48H ₩85,000, BIG3 ₩45,000, BIG5 ₩65,000. How many attractions you need to break even, using the official ticket prices.',
      h1='Is the Visit Busan Pass worth it?',
      lead='Short answer: tick your plan in the calculator below. The pass usually pays off with two pricier Purple attractions in one day (Lotte World and the luge are next to each other), or with BIG3 spread over several days. With one paid attraction or mostly free places, skip it. Prices are from the official site, checked on 18 December 2026.',
      secs=[('10-second pick', [
              ('Skip the pass', 'Only one paid attraction, or mostly free places such as beaches and Gamcheon Culture Village.'),
              ('24H', 'Two pricier Purple attractions on one day. Lotte World + Skyline Luge in Gijang = ₩83,000 in tickets vs ₩55,000.'),
              ('BIG3', 'A few attractions over several days: 1 Purple + 2 Blue for ₩45,000. BUSAN X the SKY + Cable Car + Busan Tower = ₩65,000 in tickets.'),
              ('BIG5 or 48H', 'Bigger plans. Tick them in the calculator to see which one is cheaper.')]),
            ('Before you buy', [
              ('Children', 'The calculator uses adult prices. Child tickets are cheaper (Lotte World ₩35,000, luge rules differ), so a pass pays off less often for kids. Check the child pass on the official site.'),
              ('Weekends', 'Some prices go up at weekends, for example Arte Museum ₩25,000 instead of ₩22,000.'),
              ('The 24 hours start at your first attraction', 'Start early and group attractions by area: Gijang (Lotte World, luge), Haeundae (BUSAN X the SKY, Beach Train, SEA LIFE), Songdo and Nampo (Cable Car, Busan Tower).'),
              ('Check before you go', 'Klook shows a notice that Suyeongman yacht operations are currently unavailable, so yachts are not in the calculator. Opening days change; check each attraction on the official site.')]),
            ('Pass prices (official site, 18 Dec 2026)', [
              ('24H: ₩55,000', 'Free entry to the included attractions for 24 hours, counted from your first attraction.'),
              ('48H: ₩85,000', 'The same, for 48 hours.'),
              ('BIG3: ₩45,000', 'Choose 3 attractions: 1 from the Purple group and 2 from the Blue group.'),
              ('BIG5: ₩65,000', 'Choose 5 attractions: 2 Purple and 3 Blue. Busan City\'s February 2024 notice says BIG3 and BIG5 stay valid for 180 days from the first day you use them; check the current terms when you buy.')]),
            ('Break-even: how many do you need?', [
              ('24H (₩55,000)', 'It pays off when the regular prices of what you visit in 24 hours add up to more than ₩55,000. Two of the pricier Purple attractions do it. Lotte World and Skyline Luge are next to each other in Gijang: ₩49,000 + ₩34,000 = ₩83,000, so you save ₩28,000. BUSAN X the SKY plus the luge is ₩63,000, a ₩8,000 saving. But the City Tour bus with BUSAN X the SKY is only ₩49,000, and with the luge ₩54,000: both cost less than the pass.'),
              ('48H (₩85,000)', 'It pays off when the regular prices of what you visit in 48 hours add up to more than ₩85,000. Lotte World + Skyline Luge + BUSAN X the SKY = ₩112,000, saving ₩27,000. Lotte World + the luge + Busan Tower (Blue) = ₩95,000, saving ₩10,000. With only Lotte World and the luge (₩83,000) you pay ₩2,000 more than buying tickets.'),
              ('BIG3 (₩45,000)', 'Hard to lose. Even BUSAN X the SKY + Cable Car + Busan Tower adds up to ₩65,000, saving ₩20,000. With Lotte World as the Purple pick it is ₩85,000, saving ₩40,000.'),
              ('BIG5 (₩65,000)', 'Two Purple and two Blue already pay for it: Lotte World + Skyline Luge + Cable Car + Busan Tower = ₩119,000, saving ₩54,000 before your fifth pick.')])]),
    'zh-TW': dict(
      title='Visit Busan Pass 值得買嗎？（2026）價格、回本計算與怎麼選｜Wherebusan',
      desc='Visit Busan Pass 24H 55,000 韓元、48H 85,000 韓元、BIG3 45,000 韓元、BIG5 65,000 韓元。用官方票價算給你看，去幾個景點才回本。',
      h1='Visit Busan Pass 值得買嗎？',
      lead='先說結論：在下面的計算機勾選你的行程。一天內去兩個票價較高的紫色景點（樂天世界和斜坡滑車就在隔壁），或用 BIG3 分幾天去，通常就划算。只去一個付費景點、或大多是免費景點就不用買。價格來自官方網站，2026 年 12 月 18 日確認。',
      secs=[('10 秒決定', [
              ('不用買', '只去一個付費景點，或大多是海灘、甘川文化村這類免費景點。'),
              ('24H', '一天去兩個較貴的紫色景點。機張的樂天世界 + 斜坡滑車原價 83,000 韓元，通票 55,000 韓元。'),
              ('BIG3', '分幾天去幾個景點：紫色 1 + 藍色 2，45,000 韓元。BUSAN X the SKY + 纜車 + 釜山塔原價 65,000 韓元。'),
              ('BIG5 或 48H', '行程更多時。用計算機勾選，看哪個比較便宜。')]),
            ('購買前注意', [
              ('小孩', '計算機用的是成人價。兒童票比較便宜（樂天世界 35,000 韓元，斜坡滑車規定不同），所以小孩買通票划算的機會比較少。兒童通票請看官方網站。'),
              ('週末', '有些景點週末比較貴，例如 Arte Museum 是 25,000 韓元，平日 22,000 韓元。'),
              ('24 小時從第一個景點開始算', '早點出發，按區域排：機張（樂天世界、斜坡滑車）、海雲台（BUSAN X the SKY、海邊列車、SEA LIFE）、松島與南浦（纜車、釜山塔）。'),
              ('出發前確認', 'Klook 公告目前水營灣遊艇暫停營運，所以計算機沒有放遊艇。營業日會變動，請在官方網站確認各景點。')]),
            ('通票價格（官方網站，2026/12/18）', [
              ('24H：55,000 韓元', '從第一個景點入場起 24 小時內，合作景點免費入場。'),
              ('48H：85,000 韓元', '同上，48 小時。'),
              ('BIG3：45,000 韓元', '選 3 個景點：紫色組 1 個、藍色組 2 個。'),
              ('BIG5：65,000 韓元', '選 5 個景點：紫色 2 個、藍色 3 個。根據釜山市 2024 年 2 月公告，BIG3 和 BIG5 從第一次使用那天起 180 天內有效；購買時請再確認最新條款。')]),
            ('回本計算：要去幾個？', [
              ('24H（55,000 韓元）', '24 小時內去的景點原價加起來超過 55,000 韓元就划算。選兩個票價較高的紫色景點就做得到。樂天世界和斜坡滑車都在機張，就在隔壁：49,000 + 34,000 = 83,000 韓元，省 28,000 韓元。BUSAN X the SKY 加斜坡滑車是 63,000 韓元，省 8,000 韓元。但城市觀光巴士加 BUSAN X the SKY 只有 49,000 韓元，加斜坡滑車是 54,000 韓元，都比通票便宜。'),
              ('48H（85,000 韓元）', '48 小時內去的景點原價加起來超過 85,000 韓元就划算。樂天世界 + 斜坡滑車 + BUSAN X the SKY = 112,000 韓元，省 27,000 韓元。樂天世界 + 斜坡滑車 + 釜山塔（藍色）= 95,000 韓元，省 10,000 韓元。只去樂天世界和斜坡滑車（83,000 韓元）的話，反而比買單票多花 2,000 韓元。'),
              ('BIG3（45,000 韓元）', '很難虧。就算選 BUSAN X the SKY + 纜車 + 釜山塔，加起來也有 65,000 韓元，省 20,000 韓元。紫色選樂天世界的話是 85,000 韓元，省 40,000 韓元。'),
              ('BIG5（65,000 韓元）', '兩個紫色加兩個藍色就回本：樂天世界 + 斜坡滑車 + 纜車 + 釜山塔 = 119,000 韓元，第五個還沒用就已省 54,000 韓元。')])]),
    'ja': dict(
      title='ビジット釜山パスはお得？（2026）料金・元が取れる計算・選び方｜Wherebusan',
      desc='ビジット釜山パス 24H 55,000ウォン、48H 85,000ウォン、BIG3 45,000ウォン、BIG5 65,000ウォン。公式の入場料で、何か所回れば元が取れるか計算します。',
      h1='ビジット釜山パスはお得？',
      lead='結論：下の計算機で予定をチェックしてください。1日に高めのパープル施設を2つ（ロッテワールドとリュージュは隣同士）回るか、BIG3で数日に分けて使うなら、たいていお得。有料施設が1つだけ、または無料スポット中心なら不要です。料金は公式サイトで2026年12月18日に確認しました。',
      secs=[('10秒で決める', [
              ('パスは不要', '有料施設が1つだけ、またはビーチや甘川文化村など無料スポット中心。'),
              ('24H', '高めのパープル施設を1日に2つ。機張のロッテワールド＋スカイラインリュージュは正規83,000ウォン、パス55,000ウォン。'),
              ('BIG3', '数日に分けていくつか：パープル1＋ブルー2で45,000ウォン。BUSAN X the SKY＋ケーブルカー＋釜山タワーは正規65,000ウォン。'),
              ('BIG5か48H', '予定が多いとき。計算機でチェックしてどちらが安いか確認を。')]),
            ('買う前に', [
              ('子ども', '計算機は大人料金です。子ども料金は安い（ロッテワールド35,000ウォン、リュージュは条件が別）ので、子どもはパスがお得になりにくい。子ども用パスは公式サイトで確認を。'),
              ('週末', '週末に上がる施設もあります。例：アルテミュージアムは平日22,000ウォン、週末25,000ウォン。'),
              ('24時間は最初の施設から', '早めに出て、エリアごとに回りましょう：機張（ロッテワールド、リュージュ）、海雲台（BUSAN X the SKY、海辺列車、SEA LIFE）、松島・南浦（ケーブルカー、釜山タワー）。'),
              ('行く前に確認', 'Klookに水営湾のヨット運航中止のお知らせがあるため、ヨットは計算機に入れていません。営業日は変わるので、各施設を公式サイトで確認してください。')]),
            ('パスの料金（公式サイト、2026年12月18日）', [
              ('24H：55,000ウォン', '最初のスポットに入った時から24時間、対象スポットに無料で入れます。'),
              ('48H：85,000ウォン', '同じく48時間。'),
              ('BIG3：45,000ウォン', 'スポットを3か所選びます：パープル1か所、ブルー2か所。'),
              ('BIG5：65,000ウォン', '5か所選びます：パープル2か所、ブルー3か所。釜山市の2024年2月の告知では、BIG3・BIG5は初めて使った日から180日間有効です。購入時に最新の条件も確認してください。')]),
            ('元が取れるのは何か所から？', [
              ('24H（55,000ウォン）', '24時間で回るスポットの通常料金の合計が55,000ウォンを超えればお得です。料金の高いパープル2か所ならそうなります。ロッテワールドとリュージュは機張で隣同士：49,000 + 34,000 = 83,000ウォンで、28,000ウォンのお得。BUSAN X the SKYとリュージュなら63,000ウォンで、8,000ウォンのお得。ただしシティツアーバスとBUSAN X the SKYは49,000ウォン、リュージュとでも54,000ウォンで、どちらもパスより安くなります。'),
              ('48H（85,000ウォン）', '48時間で回るスポットの通常料金の合計が85,000ウォンを超えればお得です。ロッテワールド + リュージュ + BUSAN X the SKY = 112,000ウォンで、27,000ウォンのお得。ロッテワールド + リュージュ + 釜山タワー（ブルー）= 95,000ウォンで、10,000ウォンのお得。ロッテワールドとリュージュだけ（83,000ウォン）だと、チケットを買うより2,000ウォン高くなります。'),
              ('BIG3（45,000ウォン）', '損しにくいパスです。BUSAN X the SKY + ケーブルカー + 釜山タワーでも合計65,000ウォンで、20,000ウォンのお得。パープルをロッテワールドにすると85,000ウォンで、40,000ウォンのお得。'),
              ('BIG5（65,000ウォン）', 'パープル2か所とブルー2か所で元が取れます：ロッテワールド + リュージュ + ケーブルカー + 釜山タワー = 119,000ウォンで、5か所目を使う前に54,000ウォンのお得。')])]),
    'ko': dict(
      title='비짓부산패스 살 만할까? (2026) 가격·본전 계산·고르는 법 — Wherebusan',
      desc='비짓부산패스 24H 55,000원, 48H 85,000원, BIG3 45,000원, BIG5 65,000원. 공식 입장료로 몇 곳 가야 본전인지 계산해 드려요.',
      h1='비짓부산패스 살 만할까?',
      lead='결론: 아래 계산기에 일정을 체크해 보세요. 하루에 비싼 보라 2곳(롯데월드와 루지는 바로 옆이에요)을 가거나, BIG3로 며칠에 나눠 쓰면 보통 이득이에요. 유료 1곳뿐이거나 무료 명소 위주면 안 사도 돼요. 가격은 공식 사이트에서 2026년 12월 18일에 확인했어요.',
      secs=[('10초 만에 고르기', [
              ('안 사도 돼요', '유료 1곳뿐이거나 해변·감천문화마을 같은 무료 명소 위주.'),
              ('24H', '하루에 비싼 보라 2곳. 기장의 롯데월드 + 스카이라인 루지 정가 83,000원 vs 패스 55,000원.'),
              ('BIG3', '며칠에 나눠 몇 곳: 보라 1 + 파랑 2에 45,000원. 부산엑스더스카이 + 케이블카 + 부산타워 정가 65,000원.'),
              ('BIG5나 48H', '일정이 많을 때. 계산기에 체크해서 뭐가 더 싼지 보세요.')]),
            ('사기 전에', [
              ('아이', '계산기는 성인 요금이에요. 어린이 요금이 더 싸서(롯데월드 35,000원, 루지는 조건이 달라요) 아이는 패스가 이득일 때가 적어요. 어린이 패스는 공식 사이트에서 확인하세요.'),
              ('주말', '주말에 오르는 곳도 있어요. 예: 아르떼뮤지엄 주중 22,000원, 주말 25,000원.'),
              ('24시간은 첫 입장부터', '일찍 나가서 동네별로 묶으세요: 기장(롯데월드·루지), 해운대(부산엑스더스카이·해변열차·씨라이프), 송도·남포(케이블카·부산타워).'),
              ('가기 전에 확인', '클룩에 수영만 요트 운항 중단 공지가 있어서 요트는 계산기에서 뺐어요. 운영일이 바뀌니 공식 사이트에서 곳곳 확인하세요.')]),
            ('패스 가격 (공식 사이트, 2026-12-18)', [
              ('24H: 55,000원', '첫 관광지 입장부터 24시간 동안 제휴 관광지 무료 입장.'),
              ('48H: 85,000원', '같은 조건으로 48시간.'),
              ('BIG3: 45,000원', '관광지 3곳 선택: 보라색 1곳, 파란색 2곳.'),
              ('BIG5: 65,000원', '5곳 선택: 보라색 2곳, 파란색 3곳. 부산시 2024년 2월 공지 기준으로 BIG3·BIG5는 처음 쓴 날부터 180일 동안 유효해요. 살 때 최신 조건도 확인하세요.')]),
            ('본전 계산: 몇 곳 가야 할까?', [
              ('24H (55,000원)', '24시간 안에 가는 곳의 정가 합이 55,000원을 넘으면 이득이에요. 비싼 보라색 두 곳이면 넘어요. 롯데월드랑 루지는 기장에 바로 붙어 있어요: 49,000 + 34,000 = 83,000원, 28,000원 이득. 부산엑스더스카이에 루지를 더하면 63,000원으로 8,000원 이득. 하지만 시티투어버스에 부산엑스더스카이는 49,000원, 루지를 더해도 54,000원이라 둘 다 패스보다 싸요.'),
              ('48H (85,000원)', '48시간 안에 가는 곳의 정가 합이 85,000원을 넘으면 이득이에요. 롯데월드 + 루지 + 부산엑스더스카이 = 112,000원, 27,000원 이득. 롯데월드 + 루지 + 부산타워(파란색) = 95,000원, 10,000원 이득. 롯데월드랑 루지만 가면(83,000원) 표를 따로 사는 것보다 2,000원 손해예요.'),
              ('BIG3 (45,000원)', '손해 보기 어려워요. 부산엑스더스카이 + 케이블카 + 부산타워만 골라도 65,000원이라 20,000원 이득. 보라색을 롯데월드로 고르면 85,000원, 40,000원 이득.'),
              ('BIG5 (65,000원)', '보라색 두 곳에 파란색 두 곳이면 본전이에요: 롯데월드 + 루지 + 케이블카 + 부산타워 = 119,000원, 다섯 번째를 쓰기 전에 이미 54,000원 이득.')])]),
  }},
  # ------------------------------------------------------------------ eSIM comparison
  {'slug': 'busan-esim', 'area': 'gimhae-airport', 'src': [S_AIRALO, S_FUP, S_YESIM], 'aff': ['esim', 'yesim'], 'mod': '2026-12-17',
   'see': ['gimhae-airport-to-city', 'taxi'], 'tx': {
    'en': dict(
      title='Busan eSIM (2026): Airalo unlimited vs Yesim by the GB, compared by trip length — Wherebusan',
      desc='Airalo sells unlimited South Korea data by the day; Yesim sells fixed GB valid for 30 days. Prices side by side for 3, 5 and 7-day trips, checked December 2026.',
      h1='Busan eSIM: Airalo vs Yesim',
      lead='Short answer: if you want data that never runs out, take Airalo unlimited (full speed up to 3 GB a day). If you only need maps and messages, a small Yesim plan costs less. Prices are from each site, checked on 16 December 2026. They change, so confirm at checkout.',
      secs=[('How they differ', [
              ('Airalo', 'Unlimited data, priced by the number of days: 3, 5, 7, 10, 15 or 30. After 3 GB in a day, speed drops to 1 Mbps until the 24-hour allowance resets (counted from activation). Maps, messages and browsing still work; video slows down.'),
              ('Yesim', 'A fixed amount of data (1, 10, 20 or 30 GB). Every plan is valid for 30 days.')]),
            ('Price by trip length', [
              ('3 days', 'Airalo unlimited €10.50 · Yesim 1 GB $2.75 or 10 GB $17.60.'),
              ('5 days', 'Airalo unlimited €16.50 · Yesim 10 GB $17.60.'),
              ('7 days', 'Airalo unlimited €21.00 · Yesim 10 GB $17.60 or 20 GB $25.63.'),
              ('Currencies', 'Airalo showed euros and Yesim showed US dollars, so compare both in your own currency at checkout.')]),
            ('Which to pick', [
              ('Unlimited (Airalo)', 'You want data that never runs out and use up to about 3 GB a day at full speed.'),
              ('By the GB (Yesim)', 'You mostly use maps, translation and messaging, or you stay more than a week and use little data.'),
              ('Set it up before you fly', 'Both are eSIMs for phones that support them. Install at home on Wi-Fi so data works when you land at Gimhae.')])]),
    'zh-TW': dict(
      title='釜山 eSIM（2026）：Airalo 吃到飽 vs Yesim 按流量，依旅行天數比較｜Wherebusan',
      desc='Airalo 依天數賣韓國吃到飽網路，Yesim 賣固定 GB、效期 30 天。3、5、7 天行程的價格並排比較，2026 年 12 月確認。',
      h1='釜山 eSIM：Airalo 還是 Yesim',
      lead='先說結論：想要網路不會用完，選 Airalo 吃到飽（每天高速到 3GB）；只用地圖和訊息的話，Yesim 小流量方案比較便宜。價格來自各家網站，2026 年 12 月 16 日確認。價格會變，結帳時請再確認。',
      secs=[('兩者差在哪', [
              ('Airalo', '吃到飽，依天數計價：3、5、7、10、15、30 天。一天用超過 3GB 後降速到 1Mbps，從啟用時間起每 24 小時重置。地圖、訊息、上網還能用，影片會變慢。'),
              ('Yesim', '固定流量（1、10、20、30 GB），每個方案效期都是 30 天。')]),
            ('依旅行天數比價格', [
              ('3 天', 'Airalo 吃到飽 €10.50 · Yesim 1 GB $2.75 或 10 GB $17.60。'),
              ('5 天', 'Airalo 吃到飽 €16.50 · Yesim 10 GB $17.60。'),
              ('7 天', 'Airalo 吃到飽 €21.00 · Yesim 10 GB $17.60 或 20 GB $25.63。'),
              ('幣別', 'Airalo 顯示歐元、Yesim 顯示美元，結帳時請換成自己的幣別再比較。')]),
            ('怎麼選', [
              ('吃到飽（Airalo）', '想要網路不會用完，每天高速用到約 3GB 就夠。'),
              ('按流量（Yesim）', '主要用地圖、翻譯和訊息，或待超過一週但用量少。'),
              ('出發前先裝好', '兩家都是 eSIM，手機要支援。在家用 Wi-Fi 先裝好，降落金海機場就能上網。')])]),
    'ja': dict(
      title='釜山のeSIM（2026）：Airaloの無制限とYesimのデータ量プランを日数別に比較｜Wherebusan',
      desc='Airaloは韓国の無制限データを日数で、Yesimは30日有効の固定GBで販売。3日・5日・7日の旅行で料金を並べて比べます（2026年12月確認）。',
      h1='釜山のeSIM：AiraloかYesimか',
      lead='結論：データ切れを気にしたくないならAiraloの無制限（高速は1日3GBまで）。地図とメッセージだけならYesimの小さいプランが安く済みます。料金は各社サイトで2026年12月16日に確認したものです。変わることがあるので購入時に確かめてください。',
      secs=[('違い', [
              ('Airalo', 'データ無制限で、日数で料金が決まります：3・5・7・10・15・30日。1日3GBを超えると、有効化した時刻から数えて24時間ごとのリセットまで1Mbpsに落ちます。地図・メッセージ・ネット検索は使えますが、動画は遅くなります。'),
              ('Yesim', '決まったデータ量（1・10・20・30GB）。どのプランも有効期間30日。')]),
            ('旅行日数で比べる', [
              ('3日', 'Airalo 無制限 €10.50 · Yesim 1GB $2.75 または 10GB $17.60。'),
              ('5日', 'Airalo 無制限 €16.50 · Yesim 10GB $17.60。'),
              ('7日', 'Airalo 無制限 €21.00 · Yesim 10GB $17.60 または 20GB $25.63。'),
              ('通貨', 'Airaloはユーロ、Yesimは米ドルで表示されていたので、購入時に自分の通貨で比べてください。')]),
            ('どちらを選ぶ？', [
              ('無制限（Airalo）', 'データが切れる心配をしたくなくて、高速は1日3GBほどで足りる人に。'),
              ('データ量（Yesim）', '地図・翻訳・メッセージが中心の人や、1週間以上でもあまり使わない人に。'),
              ('出発前に設定', 'どちらもeSIM対応のスマホで使えます。自宅のWi-Fiで入れておけば、金海空港に着いてすぐ使えます。')])]),
    'ko': dict(
      title='부산 eSIM (2026): Airalo 무제한 vs Yesim 용량제, 여행 기간별 비교 — Wherebusan',
      desc='Airalo는 한국 무제한 데이터를 일수로, Yesim은 30일짜리 고정 용량으로 팔아요. 3·5·7일 여행 기준 가격을 나란히 비교했어요 (2026년 12월 확인).',
      h1='부산 eSIM: Airalo vs Yesim',
      lead='결론: 데이터 끊길 걱정 없이 쓰려면 Airalo 무제한(고속은 하루 3GB까지), 지도·메신저 정도만 쓰면 Yesim 소용량이 더 싸요. 가격은 각 사이트에서 2026년 12월 16일에 확인했어요. 바뀔 수 있으니 결제할 때 다시 확인하세요.',
      secs=[('차이점', [
              ('Airalo', '데이터 무제한, 일수로 가격이 정해져요: 3·5·7·10·15·30일. 하루 3GB를 넘기면 1Mbps로 느려지고, 활성화 시점부터 24시간마다 다시 풀려요. 지도·메신저·검색은 되지만 영상은 느려져요.'),
              ('Yesim', '정해진 용량(1·10·20·30GB). 모든 요금제 기간은 30일.')]),
            ('여행 기간별 가격', [
              ('3일', 'Airalo 무제한 €10.50 · Yesim 1GB $2.75 또는 10GB $17.60.'),
              ('5일', 'Airalo 무제한 €16.50 · Yesim 10GB $17.60.'),
              ('7일', 'Airalo 무제한 €21.00 · Yesim 10GB $17.60 또는 20GB $25.63.'),
              ('통화', 'Airalo는 유로, Yesim은 달러로 나와서, 결제할 때 내 통화로 바꿔서 비교하세요.')]),
            ('뭘 고를까', [
              ('무제한 (Airalo)', '데이터가 끊길 걱정 없이 쓰고 싶고, 고속은 하루 3GB 정도면 되는 사람.'),
              ('용량제 (Yesim)', '지도·번역·메신저 위주거나, 일주일 넘게 있어도 데이터를 적게 쓰는 사람.'),
              ('출국 전에 설치', '둘 다 eSIM 지원 폰에서 써요. 집 와이파이로 미리 깔아두면 김해공항 내리자마자 돼요.')])]),
  }},
]

NAMES = {
  'visit-busan-pass': {'en': 'Is the Visit Busan Pass worth it?', 'zh-TW': 'Visit Busan Pass 值得買嗎？', 'ja': 'ビジット釜山パスはお得？', 'ko': '비짓부산패스 살 만할까?'},
  'busan-esim': {'en': 'eSIM: Airalo vs Yesim', 'zh-TW': 'eSIM：Airalo 還是 Yesim', 'ja': 'eSIM：AiraloかYesimか', 'ko': 'eSIM: Airalo vs Yesim'},
}
