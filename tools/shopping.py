"""Shopping guide content per language (checked 2026-12-11).

Tax refund: VisitKorea tax refund page, Global Tax Free table via seoulstart.com.
Olive Young Global shipping: global.oliveyoung.com shipping pages.
"""

AREAS_SHOP = [
    # (area key for the toilet page or None, {lang: (place, what)})
    ('seomyeon', {
        'en': ('Seomyeon', 'Seomyeon Underground Shopping Center, Lotte Department Store Busan main branch, and Olive Young and Daiso around the station.'),
        'zh-TW': ('西面', '西面地下街、樂天百貨釜山本店，車站周邊有 Olive Young 和 Daiso。'),
        'ja': ('西面', '西面地下街、ロッテ百貨店釜山本店。駅の周りにオリーブヤングとダイソーが集まっています。'),
        'ko': ('서면', '서면 지하상가, 롯데백화점 부산본점, 역 주변 올리브영·다이소.')}),
    ('nampo', {
        'en': ('Nampo-dong & Gwangbok-ro', 'Gwangbok-ro fashion street, Gukje Market and Bupyeong Kkangtong Market for snacks and souvenirs, Lotte Department Store Gwangbok.'),
        'zh-TW': ('南浦洞・光復路', '光復路時尚街、國際市場、富平罐頭市場（小吃和伴手禮），樂天百貨光復店。'),
        'ja': ('南浦洞・光復路', '光復路ファッション通り、国際市場、富平カントン市場（食べ歩きとお土産）、ロッテ百貨店光復店。'),
        'ko': ('남포동·광복로', '광복로 패션거리, 국제시장·부평깡통시장(먹거리·기념품), 롯데백화점 광복점.')}),
    ('centum', {
        'en': ('Centum City', 'Shinsegae Centum City and Lotte Department Store Centum City: big department stores with tax refund desks.'),
        'zh-TW': ('Centum City', '新世界百貨 Centum City 店、樂天百貨 Centum City 店，大型百貨都有退稅櫃台。'),
        'ja': ('センタムシティ', '新世界センタムシティ、ロッテ百貨店センタムシティ店。大型百貨店で免税カウンターがあります。'),
        'ko': ('센텀시티', '신세계 센텀시티, 롯데백화점 센텀시티점. 대형 백화점이라 택스리펀 데스크가 있어요.')}),
    ('haeundae', {
        'en': ('Haeundae', 'Gunam-ro street from Haeundae Station to the beach, and Haeundae Market for street food.'),
        'zh-TW': ('海雲台', '從海雲台站到海邊的龜南路，還有海雲台市場的街頭小吃。'),
        'ja': ('海雲台', '海雲台駅から海へ続くクナム路と、食べ歩きの海雲台市場。'),
        'ko': ('해운대', '해운대역에서 바다까지 이어지는 구남로, 먹거리 많은 해운대시장.')}),
    (None, {
        'en': ('Gijang (Osiria)', 'Lotte Premium Outlets Dongbusan, near Osiria Station on the Donghae Line.'),
        'zh-TW': ('機張（Osiria）', '樂天名牌折扣購物中心東釜山店，靠近東海線 Osiria 站。'),
        'ja': ('機張（オシリア）', 'ロッテプレミアムアウトレット東釜山店。東海線オシリア駅の近くです。'),
        'ko': ('기장(오시리아)', '롯데프리미엄아울렛 동부산점, 동해선 오시리아역 근처.')}),
]

TX = {
    'en': dict(
        title='Shopping in Busan: where to shop and how to get your tax refund — Wherebusan',
        desc='Where to shop in Busan by area, how the instant tax refund works (₩15,000 minimum, under ₩1,000,000 per receipt), and how to keep buying Korean products after you fly home.',
        h1='Shopping in Busan', lead='Bring your passport: Tax Free shops take the tax off at the till, and most big shopping streets are next to a toilet on this map.',
        tax_h='Tax refund in 30 seconds',
        tax=[('Who', 'Foreign visitors staying less than 6 months.'),
             ('Minimum', '₩15,000 or more on one receipt, tax included. Receipts from different shops do not add up.'),
             ('Instant refund', 'At shops with a Tax Free sign, show your passport and the tax comes off the price, if the receipt is under ₩1,000,000 and your trip total stays at ₩5,000,000 or less.'),
             ('Bigger purchases', 'Pay full price, keep the refund slip, and claim it at the airport before you check in. Gimhae Airport has refund kiosks.'),
             ('Rules', 'Take the goods out of Korea within 3 months. You get back a bit less than 10%: the refund company keeps a fee.'),
             ('Not covered', 'Cosmetic surgery and skin clinic treatments, since January 1, 2026.')],
        where_h='Where to shop', toilets='Toilets nearby',
        online_h='Buying Korean products online',
        online=[('Olive Young Global', 'Olive Young\'s own online store ships from Korea to 60+ countries, including Taiwan and Japan. Free shipping thresholds differ by country; US direct shipping was suspended in 2026, so check at checkout.', 'https://global.oliveyoung.com/'),
                ('Korean shopping apps', 'Coupang, Naver and Gmarket\'s Korean sites usually need a Korean phone number to sign up. Shop in person while you are here, or use a global store.', None)],
        src='Checked December 2026. Refund amounts depend on the refund company printed on your slip.'),
    'zh-TW': dict(
        title='釜山購物攻略：去哪裡買、怎麼退稅｜Wherebusan',
        desc='釜山各地區購物地點、即時退稅怎麼用（單張收據 15,000 韓元以上、未滿 100 萬韓元），以及回國後怎麼繼續買韓國商品。',
        h1='釜山購物攻略', lead='記得帶護照：有 Tax Free 標誌的店結帳時就能直接扣稅，主要商圈附近的廁所也都在這張地圖上。',
        tax_h='30 秒看懂退稅',
        tax=[('對象', '在韓國停留未滿 6 個月的外國旅客。'),
             ('最低金額', '單張收據含稅 15,000 韓元以上。不同店家的收據不能合併計算。'),
             ('即時退稅', '在有 Tax Free 標誌的店出示護照，結帳時直接扣掉稅金。條件是單張收據未滿 100 萬韓元，整趟旅程合計 500 萬韓元以下。'),
             ('金額較大時', '先付全額並保留退稅單，出境報到前在機場辦理。金海機場有退稅機。'),
             ('注意', '商品須在 3 個月內帶出韓國。實際退回的金額會略低於 10%，退稅公司會收手續費。'),
             ('不適用', '自 2026 年 1 月 1 日起，整形與皮膚科醫美療程不再退稅。')],
        where_h='去哪裡買', toilets='附近的廁所',
        online_h='回國後也能買韓國商品',
        online=[('Olive Young Global', 'Olive Young 官方國際網站從韓國直送 60 多個國家，包含台灣和日本。免運門檻依國家不同，結帳時會顯示。', 'https://global.oliveyoung.com/'),
                ('韓國購物 App', 'Coupang、Naver、Gmarket 韓國站通常需要韓國手機號碼才能註冊。在韓國時直接去實體店買，或用國際版網站。', None)],
        src='2026 年 12 月確認。實際退稅金額依退稅單上的退稅公司而定。'),
    'ja': dict(
        title='釜山ショッピングガイド：どこで買う？免税（タックスリファンド）のしかた｜Wherebusan',
        desc='釜山のエリア別ショッピングスポット、即時還付のしかた（1枚のレシートで15,000ウォン以上・100万ウォン未満）、帰国後に韓国の商品を買う方法。',
        h1='釜山ショッピングガイド', lead='パスポートを忘れずに。Tax Freeのお店ならレジで税金が引かれます。主な買い物エリアの近くのトイレもこの地図にあります。',
        tax_h='30秒でわかる免税',
        tax=[('対象', '韓国滞在6か月未満の外国人旅行者。'),
             ('最低金額', '1枚のレシートで税込15,000ウォン以上。別のお店のレシートは合算できません。'),
             ('即時還付', 'Tax Freeマークのお店でパスポートを見せると、レジで税金分が引かれます。1枚のレシートが100万ウォン未満で、旅行中の合計が500万ウォン以下のときに使えます。'),
             ('高額の買い物', 'いったん全額払って還付伝票をもらい、出国の搭乗手続き前に空港で手続きします。金海空港に還付キオスクがあります。'),
             ('注意', '商品は3か月以内に韓国から持ち出してください。戻ってくるのは10%より少し少なめです（還付会社の手数料）。'),
             ('対象外', '2026年1月1日から、美容整形・皮膚科の施術は還付の対象外です。')],
        where_h='どこで買う？', toilets='近くのトイレ',
        online_h='帰国後も韓国の商品を買う',
        online=[('Olive Young Global', 'オリーブヤング公式のグローバルサイト。韓国から日本・台湾を含む60か国以上に直送しています。送料無料の条件は国によって違います。', 'https://global.oliveyoung.com/'),
                ('韓国のショッピングアプリ', 'Coupang・Naver・Gmarketの韓国サイトは、ふつう韓国の電話番号がないと登録できません。滞在中はお店で、帰国後はグローバルサイトで。', None)],
        src='2026年12月に確認。還付額は伝票に書かれた還付会社によって変わります。'),
    'ko': dict(
        title='부산 쇼핑 안내: 어디서 사고, 택스리펀은 어떻게 받나 | Wherebusan',
        desc='부산 지역별 쇼핑 장소, 즉시 택스리펀 받는 법(영수증 한 장 15,000원 이상·100만 원 미만), 귀국 후에도 한국 물건 사는 법.',
        h1='부산 쇼핑 안내', lead='여권을 꼭 챙기세요. Tax Free 매장에서는 계산할 때 세금을 바로 빼줘요. 주요 쇼핑가 근처 화장실도 이 지도에 다 있어요.',
        tax_h='30초 택스리펀 정리',
        tax=[('대상', '한국 체류 6개월 미만 외국인 관광객.'),
             ('최소 금액', '영수증 한 장에 세금 포함 15,000원 이상. 다른 매장 영수증끼리는 합칠 수 없어요.'),
             ('즉시 환급', 'Tax Free 표시가 있는 매장에서 여권을 보여주면 계산할 때 세금을 빼줘요. 영수증 한 장이 100만 원 미만이고 여행 전체 합계가 500만 원 이하일 때 돼요.'),
             ('큰 금액', '일단 전액 내고 환급 전표를 받아서, 출국 수속 전에 공항에서 환급받아요. 김해공항에 환급 키오스크가 있어요.'),
             ('주의', '물건은 3개월 안에 한국 밖으로 가져가야 해요. 환급 회사 수수료 때문에 10%보다 조금 적게 돌려받아요.'),
             ('제외', '2026년 1월 1일부터 성형·피부과 시술은 환급 대상이 아니에요.')],
        where_h='어디서 살까', toilets='근처 화장실',
        online_h='귀국 후에도 한국 물건 사기',
        online=[('올리브영 글로벌', '올리브영 공식 해외몰. 한국에서 대만·일본을 포함한 60여 개국으로 바로 보내줘요. 무료배송 기준은 나라마다 달라요.', 'https://global.oliveyoung.com/'),
                ('한국 쇼핑 앱', '쿠팡·네이버·G마켓 한국 사이트는 보통 한국 휴대폰 번호가 있어야 가입돼요. 여행 중엔 매장에서, 귀국 후엔 해외몰에서.', None)],
        src='2026년 12월 확인. 환급액은 전표에 적힌 환급 회사에 따라 달라요.'),
}
SHOP_LINK = {'en': 'Shopping & tax refund guide', 'zh-TW': '購物・退稅攻略', 'ja': 'ショッピング・免税ガイド', 'ko': '쇼핑·택스리펀 안내'}
