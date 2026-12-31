"""Winter light festivals on the Gwangalli, Haeundae and Nampo area pages (issue #50, Muse 12/22).

Facts checked 2026-12-22 on official pages only (Visit Busan / Busan city calendar). Countdown Busan added from its official site on
2026-12-23 (EXTRA). Late metro from Gwangan/Geumnyeonsan added 2026-12-30 from the official notice (no times). No road closures: not confirmed. Each row carries its own end (Korea time): pages hide it in the browser from then on (script in index.src.html), and
tools/audit.py fails 3 days later so it is taken out of the HTML. Removal PRs: Jan 1 (countdown), Jan 11, Feb 1.
"""

# area -> list of rows (until, official URL, {lang: (title, when, where)}). `until` is a Korea-time date or date+time:
# the row is hidden in the browser from then, and audit.py fails 3 days later so it is also taken out of the HTML.
WINTER = {
  'gwangalli': [
    ('2027-01-01T01:00', 'https://www.countdownbusan.co.kr/', {
     'en': ("Countdown Busan (New Year's Eve)", 'Dec 31, 22:00 – Jan 1, 00:20 · countdown 23:50 · drone show 00:00 · entry from 19:00 (first 1,200) · times may change', 'Gwangalli Beach'),
     'zh-TW': ('2027 釜山跨年倒數 Countdown Busan', '12/31 22:00 – 1/1 00:20 · 23:50 倒數 · 00:00 無人機秀 · 19:00 起入場（前 1,200 名）· 時間可能變動', '廣安里海灘'),
     'ja': ('カウントダウン釜山（大みそか）', '12月31日22:00〜1月1日0:20 · 23:50 カウントダウン · 0:00 ドローンショー · 19:00から入場（先着1,200名）· 時間は変更あり', '広安里ビーチ'),
     'ko': ('2027 카운트다운 부산 (12월 31일)', '12월 31일 22:00~1월 1일 00:20 · 23:50 카운트다운 · 00:00 드론쇼 · 19:00부터 입장(선착순 1,200명) · 현장 상황에 따라 시간 변동', '광안리해수욕장 일원')}),
    # Checked 2026-12-30 on the official Countdown page (#50, GPT 12/30): stations only, no last-train times (they are only in an image).
    ('2027-01-01T03:00', 'https://www.gwangallimdrone.co.kr/notice/2027-kaunteudaun-busan-dosiceoldo-yeonjang-unhaeng-annae-gwanganyeog-geumryeonsanyeog', {
     'en': ('Going home after the countdown: late metro', 'Dec 31: Busan Metro runs extra late trains from Gwangan and Geumnyeonsan stations · see the official timetable · times may shift with crowds', 'Gwangan and Geumnyeonsan stations (Line 2)'),
     'zh-TW': ('跨年後回程：地鐵延長運行', '12/31 釜山地鐵廣安站、金蓮山站延長運行 · 班次時間請看官方時刻表 · 依人潮可能調整', '廣安站・金蓮山站（2 號線）'),
     'ja': ('カウントダウン後の帰り：地下鉄の延長運行', '12月31日、釜山地下鉄の広安駅・金蓮山駅で延長運行 · 時刻は公式の時刻表で確認 · 混雑で変わる場合あり', '広安駅・金蓮山駅（2号線）'),
     'ko': ('카운트다운 뒤 귀가: 도시철도 연장 운행', '12월 31일 광안역·금련산역 도시철도 연장 운행 · 회차별 시간은 공식 시간표 확인 · 혼잡도에 따라 조정될 수 있음', '광안역·금련산역 (2호선)')}),
    ('2027-01-11', 'https://www.busan.go.kr/eng/bsevents/1762643', {
     'en': ('Millak Luce Festa (winter lights)', 'Until Jan 10, 2027 · daily 18:00–23:30 · free', 'Millak Waterfront Park, next to Gwangalli Beach'),
     'zh-TW': ('民樂 Luce 燈光節（冬季燈飾）', '至 2027/1/10 · 每天 18:00–23:30 · 免費', '民樂水邊公園（廣安里海灘旁）'),
     'ja': ('ミラク・ルーチェ・フェスタ（冬のイルミネーション）', '2027年1月10日まで · 毎日18:00〜23:30 · 無料', '民楽水辺公園（広安里ビーチの隣）'),
     'ko': ('밀락 루체 페스타 (겨울 빛축제)', '2027년 1월 10일까지 · 매일 18:00~23:30 · 무료', '민락수변공원 일원 (광안리 해변 옆)')}),
  ],
  'haeundae': [
    ('2027-01-11', 'https://www.busan.go.kr/eng/bsevents/1762645', {
     'en': ('Haeundae Light Festival', 'Until Jan 10, 2027 · 18:00–23:00 · free', 'Haeundae Beach and Gunam-ro (Haeundae Square)'),
     'zh-TW': ('海雲臺燈光節', '至 2027/1/10 · 18:00–23:00 · 免費', '海雲臺海灘與九南路（海雲臺廣場）'),
     'ja': ('海雲台光祭り', '2027年1月10日まで · 18:00〜23:00 · 無料', '海雲台ビーチと九南路（海雲台広場）'),
     'ko': ('해운대 빛축제', '2027년 1월 10일까지 · 18:00~23:00 · 무료', '해운대해수욕장·구남로(해운대광장) 일원')}),
  ],
  'nampo': [
    ('2027-02-01', 'https://www.visitbusan.net/index.do?lang_cd=ko&menuCd=DOM_000000202012001000&uc_seq=3071', {
     'en': ('Gwangbok-ro Winter Light Tree Festival', 'Until Jan 31, 2027 · daily 17:30–22:30 · free', 'Gwangbok-ro and the streets around it'),
     'zh-TW': ('光復路冬季燈光樹節', '至 2027/1/31 · 每天 17:30–22:30 · 免費', '光復路及周邊街道'),
     'ja': ('光復路冬の光ツリー祭り', '2027年1月31日まで · 毎日17:30〜22:30 · 無料', '光復路とその周辺'),
     'ko': ('광복로 겨울빛 트리축제', '2027년 1월 31일까지 · 매일 17:30~22:30 · 무료', '광복로·광복중앙로 일원')}),
  ],
}

H = {'en': 'Winter lights and New Year events', 'zh-TW': '冬季燈飾與跨年活動', 'ja': '冬のイルミネーションと年越しイベント', 'ko': '겨울 빛축제·새해 행사'}
TOILET = {'en': 'Crowded at night? The nearest 24-hour toilets are in the list below (public data; opening can change on event days).',
          'zh-TW': '晚上人多？最近的 24 小時廁所在下方清單（依公開資料，活動當天開放情況可能不同）。',
          'ja': '夜は混みます。近くの24時間トイレは下のリストに（公開データ基準、イベント当日は利用状況が変わる場合あり）。',
          'ko': '밤에 붐비면 가까운 24시간 화장실은 아래 목록에 있어요 (공개 데이터 기준, 행사 당일엔 개방 여부가 달라질 수 있어요).'}

# Lodging row wording per area (#50): same Klook link, the text points at the area the reader is in.
# No dates here, so nothing in the affiliate row goes stale.
HOTEL_ALT = {
  'gwangalli': {
     'en': ('Find a place to stay near Gwangalli (Klook)', 'Compare Busan hotels by price, then pick the Gwangalli or Suyeong area to stay by the beach.'),
     'zh-TW': ('找廣安里附近住宿（Klook）', '依價格比較釜山飯店，選廣安里或水營一帶就能住在海邊。'),
     'ja': ('広安里周辺の宿を探す（Klook）', '料金で釜山のホテルを比べ、広安里・水営エリアを選べばビーチのそばに泊まれます。'),
     'ko': ('광안리 근처 숙소 찾기 (Klook)', '가격으로 부산 호텔을 비교하고 광안리·수영 지역을 고르면 해변 가까이 묵을 수 있어요.')},
  'haeundae': {
     'en': ('Find a place to stay near Haeundae (Klook)', 'Compare Busan hotels by price, then pick the Haeundae area to find a stay near the beach.'),
     'zh-TW': ('找海雲臺附近住宿（Klook）', '依價格比較釜山飯店，選海雲臺一帶就能找到海邊附近的住宿。'),
     'ja': ('海雲台周辺の宿を探す（Klook）', '料金で釜山のホテルを比べ、海雲台エリアを選べばビーチ近くの宿が見つかります。'),
     'ko': ('해운대 근처 숙소 찾기 (Klook)', '가격으로 부산 호텔을 비교하고 해운대 지역을 고르면 해변 근처 숙소를 찾을 수 있어요.')},
  'nampo': {
     'en': ('Find a place to stay near Nampo (Klook)', 'Compare Busan hotels by price, then pick Nampo or Jung-gu to walk to Gwangbok-ro and Jagalchi.'),
     'zh-TW': ('找南浦附近住宿（Klook）', '依價格比較釜山飯店，選南浦或中區一帶，走路就到光復路和札嘎其。'),
     'ja': ('南浦周辺の宿を探す（Klook）', '料金で釜山のホテルを比べ、南浦・中区エリアを選べば光復路やチャガルチまで歩けます。'),
     'ko': ('남포 근처 숙소 찾기 (Klook)', '가격으로 부산 호텔을 비교하고 남포·중구를 고르면 광복로·자갈치까지 걸어갈 수 있어요.')},
}

# Gwangalli only (#50, Muse 12/24): a row to the luggage guide for people heading to the countdown with bags.
# Internal link, no affiliate; it ends with the countdown row (same data-until), not with the whole block.
LUGGAGE = {'en': 'Going to the countdown with bags? Store them first',
           'zh-TW': '帶著行李去跨年？先寄放再去',
           'ja': '荷物を持ってカウントダウンへ？先に預けて身軽に',
           'ko': '짐 들고 카운트다운 가세요? 먼저 맡기고 가요'}
