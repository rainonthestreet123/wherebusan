"""Winter light festivals on the Gwangalli, Haeundae and Nampo area pages (issue #50, Muse 12/22).

Facts checked 2026-12-22 on official pages only (Visit Busan / Busan city calendar). Countdown Busan added from its official site on
2026-12-23 (EXTRA). No last trains or road closures: those are not confirmed. Each block carries its own end date: pages hide it in the browser from that day on
(script in index.src.html), and tools/audit.py fails once the date has passed so the block is removed from the HTML.
"""

# area -> (until (first day the block must be gone), official URL, {lang: (event, when, where/hours line)})
WINTER = {
  'gwangalli': ('2027-01-11', 'https://www.visitbusan.net/index.do?menuCd=DOM_000000302002001000&uc_seq=3087&lang_cd=en', {
     'en': ('Millak Luce Festa (winter lights)', 'Until Jan 10, 2027 · daily 17:00–23:30 · free', 'Millak Waterfront Park, next to Gwangalli Beach'),
     'zh-TW': ('民樂 Luce 燈光節（冬季燈飾）', '至 2027/1/10 · 每天 17:00–23:30 · 免費', '民樂水邊公園（廣安里海灘旁）'),
     'ja': ('ミラク・ルーチェ・フェスタ（冬のイルミネーション）', '2027年1月10日まで · 毎日17:00〜23:30 · 無料', '民楽水辺公園（広安里ビーチの隣）'),
     'ko': ('밀락 루체 페스타 (겨울 빛축제)', '2027년 1월 10일까지 · 매일 17:00~23:30 · 무료', '민락수변공원 일원 (광안리 해변 옆)')}),
  'haeundae': ('2027-01-11', 'https://www.busan.go.kr/eng/bsnews01/1765134', {
     'en': ('Haeundae Light Festival', 'Until Jan 10, 2027 · 18:00–23:00 · free', 'Haeundae Beach and Gunam-ro (Haeundae Square)'),
     'zh-TW': ('海雲臺燈光節', '至 2027/1/10 · 18:00–23:00 · 免費', '海雲臺海灘與九南路（海雲臺廣場）'),
     'ja': ('海雲台光祭り', '2027年1月10日まで · 18:00〜23:00 · 無料', '海雲台ビーチと九南路（海雲台広場）'),
     'ko': ('해운대 빛축제', '2027년 1월 10일까지 · 18:00~23:00 · 무료', '해운대해수욕장·구남로(해운대광장) 일원')}),
  'nampo': ('2027-02-01', 'https://www.visitbusan.net/index.do?menuCd=DOM_000000302011001000&uc_seq=3071&lang_cd=en', {
     'en': ('Gwangbok-ro Winter Light Tree Festival', 'Until Jan 31, 2027 · daily 17:30–22:30 · free', 'Gwangbok-ro and the streets around it'),
     'zh-TW': ('光復路冬季燈光樹節', '至 2027/1/31 · 每天 17:30–22:30 · 免費', '光復路及周邊街道'),
     'ja': ('光復路冬の光ツリー祭り', '2027年1月31日まで · 毎日17:30〜22:30 · 無料', '光復路とその周辺'),
     'ko': ('광복로 겨울빛 트리축제', '2027년 1월 31일까지 · 매일 17:30~22:30 · 무료', '광복로·광복중앙로 일원')}),
}

# Extra dated rows inside an area's block (#50, Muse 12/23). Same end date as the block it sits in.
# Countdown Busan: checked 2026-12-23 on https://www.countdownbusan.co.kr/ (organizer KNN). Drone count, road closures and
# last trains are not on the official page, so they are not written here.
EXTRA = {
  'gwangalli': [('https://www.countdownbusan.co.kr/', {
     'en': ("Countdown Busan (New Year's Eve)", 'Dec 31, 22:00–00:20 · countdown 23:50, drone & multimedia show 00:00', 'Gwangalli Beach · entry from 19:00 (first 1,200) · times may change'),
     'zh-TW': ('釜山跨年倒數（除夕）', '12/31 22:00–00:20 · 23:50 倒數、00:00 無人機與多媒體秀', '廣安里海灘 · 19:00 起入場（先到 1,200 人）· 時間可能變動'),
     'ja': ('カウントダウン釜山（大みそか）', '12月31日 22:00〜0:20 · 23:50 カウントダウン、0:00 ドローン・マルチメディアショー', '広安里ビーチ · 19:00から入場（先着1,200人）· 時間は変更の場合あり'),
     'ko': ('카운트다운 부산 (12월 31일)', '12월 31일 22:00~00:20 · 23:50 카운트다운, 00:00 드론·멀티미디어쇼', '광안리 해수욕장 · 19:00부터 입장 (선착순 1,200명) · 시간 변동 가능')})],
}

H = {'en': 'On now: winter lights', 'zh-TW': '正在舉辦：冬季燈飾', 'ja': '開催中：冬のイルミネーション', 'ko': '지금 열리는 겨울 빛축제'}
TOILET = {'en': 'Crowded at night? The nearest 24-hour toilets are in the list below.',
          'zh-TW': '晚上人多？最近的 24 小時廁所在下方清單。',
          'ja': '夜は混みます。近くの24時間トイレは下のリストに。',
          'ko': '밤에 붐비면 가까운 24시간 화장실은 아래 목록에 있어요.'}

# Lodging row wording per area (#50): same Klook link, the text points at the area the reader is in.
# No dates here, so nothing in the affiliate row goes stale.
HOTEL_ALT = {
  'gwangalli': {
     'en': ('Find a place to stay near Gwangalli (Klook)', 'Compare Busan hotels by price, then pick the Gwangalli or Suyeong area to stay by the beach.'),
     'zh-TW': ('找廣安里附近住宿（Klook）', '依價格比較釜山飯店，選廣安里或水營一帶就能住在海邊。'),
     'ja': ('広安里周辺の宿を探す（Klook）', '料金で釜山のホテルを比べ、広安里・水営エリアを選べばビーチのそばに泊まれます。'),
     'ko': ('광안리 근처 숙소 찾기 (Klook)', '가격으로 부산 호텔을 비교하고 광안리·수영 지역을 고르면 해변 가까이 묵을 수 있어요.')},
  'haeundae': {
     'en': ('Find a place to stay near Haeundae (Klook)', 'Compare Busan hotels by price. Haeundae has the most beachfront choice in Busan.'),
     'zh-TW': ('找海雲臺附近住宿（Klook）', '依價格比較釜山飯店。海雲臺是釜山海景住宿選擇最多的地方。'),
     'ja': ('海雲台周辺の宿を探す（Klook）', '料金で釜山のホテルを比べられます。海雲台は釜山でビーチ沿いの宿がいちばん多いエリアです。'),
     'ko': ('해운대 근처 숙소 찾기 (Klook)', '가격으로 부산 호텔을 비교해요. 해운대는 부산에서 해변 숙소 선택지가 가장 많아요.')},
  'nampo': {
     'en': ('Find a place to stay near Nampo (Klook)', 'Compare Busan hotels by price, then pick Nampo or Jung-gu to walk to Gwangbok-ro and Jagalchi.'),
     'zh-TW': ('找南浦附近住宿（Klook）', '依價格比較釜山飯店，選南浦或中區一帶，走路就到光復路和札嘎其。'),
     'ja': ('南浦周辺の宿を探す（Klook）', '料金で釜山のホテルを比べ、南浦・中区エリアを選べば光復路やチャガルチまで歩けます。'),
     'ko': ('남포 근처 숙소 찾기 (Klook)', '가격으로 부산 호텔을 비교하고 남포·중구를 고르면 광복로·자갈치까지 걸어갈 수 있어요.')},
}
