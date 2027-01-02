"""Busan Olive Young guide per language (checked 2026-12-11).

Stores: Korea Tax Refund shop listings (ktriptips.com, updated 2026-03) and CJ Olive Young
press coverage of Nampo Town / Millac The Market (MTN, Metro Seoul, 2026-09-02).
Tax refund basics: Olive Young Myeongdong Global FAQ; see shopping.py for the full rules.
"""

# (google maps query, {lang: (name, note)}, instant_refund_listed)
STORES = [
    ('nampo', [
        ('올리브영 남포타운', {
            'ko': ('올리브영 남포 타운', '수도권 밖에서 가장 큰 올리브영(4개 층). 피부 진단 공간, 더마 코너, 마스크팩 코너가 있어요.'),
            'en': ('Olive Young Nampo Town', 'The biggest Olive Young outside Seoul, on four floors, with a skin check corner, a derma zone and a sheet-mask wall.'),
            'zh-TW': ('Olive Young 南浦 Town', '首都圈以外最大的 Olive Young，共 4 層樓，有肌膚檢測區、醫美保養區和面膜專區。'),
            'ja': ('オリーブヤング 南浦タウン', 'ソウル圏以外で最大のオリーブヤング（4フロア）。肌診断コーナー、ダーマコーナー、マスクパックコーナーがあります。')}, False),
    ]),
    ('gwangalli', [
        ('올리브영 밀락더마켓점', {
            'ko': ('올리브영 밀락더마켓점', '광안대교가 보이는 특화 매장. 박스째 진열, 과자·이너뷰티 코너가 따로 있어요.'),
            'en': ('Olive Young Millac The Market', 'A themed store with a view of Gwangan Bridge. Products are stacked by the box, with snacks and inner-beauty corners.'),
            'zh-TW': ('Olive Young 密樂 The Market 店', '看得到廣安大橋的特色門市，商品整箱陳列，另有零食和內在美容區。'),
            'ja': ('オリーブヤング ミルラクザマーケット店', '広安大橋が見える特化店舗。箱ごと並べた陳列で、お菓子とインナービューティーのコーナーもあります。')}, False),
        ('올리브영 광안리점', {
            'ko': ('올리브영 광안리점', '광안해변로 153-1, 해변 바로 앞.'),
            'en': ('Olive Young Gwangalli', '153-1 Gwanganhaebyeon-ro, right on the beach road.'),
            'zh-TW': ('Olive Young 廣安里店', '廣安海邊路 153-1，就在海邊。'),
            'ja': ('オリーブヤング 広安里店', '広安海辺路153-1、ビーチのすぐ前。')}, False),
    ]),
    ('haeundae', [
        ('올리브영 해운대역점', {
            'ko': ('올리브영 해운대역점', '구남로 8-1, 해운대역 바로 앞. 10:00–22:30.'),
            'en': ('Olive Young Haeundae Station', '8-1 Gunam-ro, right outside Haeundae Station. 10:00–22:30.'),
            'zh-TW': ('Olive Young 海雲台站店', '龜南路 8-1，海雲台站出口旁。10:00–22:30。'),
            'ja': ('オリーブヤング 海雲台駅店', 'クナム路8-1、海雲台駅のすぐ前。10:00–22:30。')}, True),
        ('올리브영 해운대엘시티점', {
            'ko': ('올리브영 해운대엘시티점', '달맞이길 30 (엘시티). 10:00–22:30, 주차·화장실 있음.'),
            'en': ('Olive Young Haeundae LCT', '30 Dalmaji-gil (LCT). 10:00–22:30, with parking and a toilet.'),
            'zh-TW': ('Olive Young 海雲台 LCT 店', '迎月路 30（LCT）。10:00–22:30，有停車場和廁所。'),
            'ja': ('オリーブヤング 海雲台LCT店', 'タルマジ路30（LCT）。10:00–22:30、駐車場・トイレあり。')}, True),
        ('올리브영 해운대센트럴점', {
            'ko': ('올리브영 해운대센트럴점', '해운대로 650. 10:00–23:00, 주차·화장실 있음.'),
            'en': ('Olive Young Haeundae Central', '650 Haeun-daero. 10:00–23:00, with parking and a toilet.'),
            'zh-TW': ('Olive Young 海雲台 Central 店', '海雲台路 650。10:00–23:00，有停車場和廁所。'),
            'ja': ('オリーブヤング 海雲台セントラル店', '海雲台路650。10:00–23:00、駐車場・トイレあり。')}, False),
    ]),
    ('busan-station', [
        ('올리브영 부산역점', {
            'ko': ('올리브영 부산역점', '중앙대로 197 1층, 부산역 건너편. 기차 타기 전에 들르기 좋아요.'),
            'en': ('Olive Young Busan Station', '1F, 197 Jungang-daero, across from Busan Station. Handy before your train.'),
            'zh-TW': ('Olive Young 釜山站店', '中央大路 197 號 1 樓，釜山站對面，搭火車前順路逛。'),
            'ja': ('オリーブヤング 釜山駅店', '中央大路197 1階、釜山駅の向かい。列車に乗る前に寄りやすいです。')}, False),
    ]),
]

AREA = {
    'nampo': {'ko': '남포동', 'en': 'Nampo-dong', 'zh-TW': '南浦洞', 'ja': '南浦洞'},
    'gwangalli': {'ko': '광안리', 'en': 'Gwangalli', 'zh-TW': '廣安里', 'ja': '広安里'},
    'haeundae': {'ko': '해운대', 'en': 'Haeundae', 'zh-TW': '海雲台', 'ja': '海雲台'},
    'busan-station': {'ko': '부산역', 'en': 'Busan Station', 'zh-TW': '釜山站', 'ja': '釜山駅'},
}

# Official overseas store, linked from Olive Young's corporate site (corp.oliveyoung.com/en/business/global, checked 2026-12-25). Not an affiliate link.
GLOBAL_URL = 'https://global.oliveyoung.com/'

# Small line under the Olive Young link on the shopping page (#50): what that page covers, no numbers.
OY_SUB = {'en': 'Stores by area, 2026 award picks and the corners visitors head for.',
          'zh-TW': '各區門市、2026 年度大賞得獎品、外國旅客常逛的專區。',
          'ja': 'エリア別の店舗、2026アワード受賞アイテム、旅行者がよく行くコーナー。',
          'ko': '동네별 매장, 2026 어워즈 수상템, 외국인이 많이 들르는 코너.'}
OY_LINK = {'en': 'Olive Young in Busan: store guide', 'zh-TW': '釜山 Olive Young 攻略', 'ja': '釜山オリーブヤング・ガイド', 'ko': '부산 올리브영 가이드'}

TX = {
    'ko': dict(
        title='부산 올리브영 쇼핑 가이드: 매장·추천 코너·즉시 택스리펀 | Wherebusan',
        desc='부산 올리브영 어디로 갈까? 남포 타운, 광안리 밀락더마켓, 해운대·부산역 매장과 즉시 택스리펀 받는 법, 귀국 후 다시 사는 법까지.',
        h1='부산 올리브영 쇼핑 가이드',
        lead='부산에도 외국인 손님을 위한 큰 올리브영이 생겼어요. 동네별로 갈 만한 매장과 계산대에서 세금 바로 빼는 법을 정리했어요.',
        stores_h='동네별 매장', instant='즉시 환급 매장', toilets='근처 화장실',
        buy_h='외국인이 많이 들르는 코너',
        buy=[('선크림·진정 스킨케어', '더마(피부과 스타일) 코너에 모여 있어요. 남포 타운은 따로 큰 존이 있어요.'),
             ('마스크팩', '종류가 제일 많은 코너. 낱장으로 사서 여러 개 써보기 좋아요.'),
             ('이너뷰티·건강식품', '콜라겐, 비타민 같은 먹는 뷰티 제품.'),
             ('과자·간식', '밀락더마켓점처럼 스낵 코너가 따로 있는 매장도 있어요.')],
        tax_h='계산할 때 세금 빼기',
        tax=[('여권 실물', '사진이나 복사본은 안 돼요. 계산 전에 "Tax Free"라고 말하세요.'),
             ('15,000원 이상', '영수증 한 장 기준이에요. 다른 매장 영수증끼리는 합칠 수 없어요.'),
             ('즉시 환급 표시', 'Tax Free 표시가 있는 매장에서 계산대에서 바로 빼줘요. 아니면 공항에서 환급받아요.')],
        more='택스리펀 전체 규칙 보기',
        home_h='집에 가서도 다시 사고 싶다면',
        home='올리브영 공식 해외몰(올리브영 글로벌)이 대만·일본 등 해외로 배송해요. 한국 안으로는 배송이 안 되니 여행 중엔 매장에서 사세요.',
        home_l='올리브영 글로벌 공식 사이트', rel_h='같이 보면 좋은 가이드',
        rel=[('visit-busan-pass', '#calc', '패스 본전 계산기', '관광지 몇 곳이면 비짓부산패스가 이득인지'), ('luggage-storage', '', '짐보관·물품보관함', '쇼핑백 맡기고 가볍게 다니기'), ('busan-esim', '', 'eSIM: Airalo vs Yesim', '매장 찾기·번역용 데이터')],
        sub='해외 배송 쇼핑을 열면 이메일로 알려드릴게요.', ph='이메일 주소', go='알림 받기', ok='신청됐어요!', bad='이메일 주소를 확인해 주세요.',
        src='2026년 12월 확인. 영업시간과 즉시 환급 여부는 매장 사정에 따라 바뀔 수 있어요.'),
    'en': dict(
        title='Olive Young in Busan: best stores, what to look for, instant tax refund — Wherebusan',
        desc='Which Olive Young to visit in Busan: Nampo Town, Millac The Market in Gwangalli, Haeundae and Busan Station stores, how the instant tax refund works, and how to rebuy at home.',
        h1='Olive Young in Busan',
        lead='Busan now has big Olive Young stores built for visitors. Here is where to go in each area and how to get the tax taken off at the till.',
        stores_h='Stores by area', instant='Instant refund listed', toilets='Toilets nearby',
        buy_h='Corners visitors head for',
        buy=[('Sunscreen & calming skincare', 'Mostly in the derma corner. Nampo Town has a whole zone for it.'),
             ('Sheet masks', 'The biggest corner in most stores. Buy single sheets to try several.'),
             ('Inner beauty & supplements', 'Collagen, vitamins and other beauty products you eat or drink.'),
             ('Snacks', 'Some stores, like Millac The Market, have their own snack corner.')],
        tax_h='Get the tax off at the till',
        tax=[('Real passport', 'Photos or copies are not accepted. Say "Tax Free" before you pay.'),
             ('₩15,000 or more', 'On one receipt. Receipts from different stores do not add up.'),
             ('Instant refund sign', 'Stores with a Tax Free sign take it off at the till. Otherwise claim it at the airport.')],
        more='Full tax refund rules',
        home_h='Want it again after you fly home?',
        home='Olive Young\'s own overseas store (Olive Young Global) ships abroad, including Taiwan and Japan. It does not deliver inside Korea, so buy in store while you are here.',
        home_l='Olive Young Global (official site)', rel_h='Guides to read next',
        rel=[('visit-busan-pass', '#calc', 'Visit Busan Pass calculator', 'Check if the pass pays off for your plan'), ('luggage-storage', '', 'Luggage storage & lockers', 'Drop your shopping bags and keep exploring'), ('busan-esim', '', 'eSIM: Airalo vs Yesim', 'Data for maps and translation while you shop')],
        sub='We will email you when we open overseas shipping.', ph='Email address', go='Notify me', ok='You are on the list!', bad='Please check the email address.',
        src='Checked December 2026. Opening hours and instant refunds can change by store.'),
    'zh-TW': dict(
        title='釜山 Olive Young 購物攻略：門市、必逛區、即時退稅｜Wherebusan',
        desc='釜山 Olive Young 去哪間？南浦 Town、廣安里密樂 The Market、海雲台與釜山站門市，加上即時退稅和回國後怎麼回購。',
        h1='釜山 Olive Young 購物攻略',
        lead='釜山也有專為外國旅客打造的大型 Olive Young。整理各區值得去的門市，還有結帳時直接扣稅的方法。',
        stores_h='各區門市', instant='有即時退稅', toilets='附近的廁所',
        buy_h='外國旅客常逛的專區',
        buy=[('防曬・舒緩保養', '大多在醫美保養區。南浦 Town 有獨立的大專區。'),
             ('面膜', '品項最多的專區，可以單片買來多試幾種。'),
             ('內在美容・保健食品', '膠原蛋白、維他命等吃的保養品。'),
             ('零食', '像密樂 The Market 店這樣有零食專區的門市。')],
        tax_h='結帳時直接扣稅',
        tax=[('護照正本', '照片或影本不行。結帳前說「Tax Free」。'),
             ('15,000 韓元以上', '以單張收據計算，不同門市的收據不能合併。'),
             ('即時退稅標誌', '有 Tax Free 標誌的門市結帳時直接扣稅，否則到機場辦理。')],
        more='看完整退稅規則',
        home_h='回國後還想買？',
        home='Olive Young 官方國際網站（Olive Young Global）可寄到台灣、日本等海外國家，但不寄韓國國內，旅行中請在門市購買。',
        home_l='Olive Young Global 官方網站', rel_h='接著看這些攻略',
        rel=[('visit-busan-pass', '#calc', 'Visit Busan Pass 計算機', '算算你的行程買通票划不划算'), ('luggage-storage', '', '寄放行李與置物櫃', '先寄放購物袋，輕鬆繼續逛'), ('busan-esim', '', 'eSIM：Airalo 還是 Yesim', '逛街時查地圖、翻譯用的網路')],
        sub='開放海外配送購物時，我們會寄 email 通知你。', ph='Email', go='通知我', ok='登記完成！', bad='請確認 email 地址。',
        src='2026 年 12 月確認。營業時間與即時退稅可能依門市而異。'),
    'ja': dict(
        title='釜山オリーブヤング・ガイド：おすすめ店舗、人気コーナー、即時免税｜Wherebusan',
        desc='釜山のオリーブヤングはどこへ？南浦タウン、広安里ミルラクザマーケット、海雲台・釜山駅の店舗、レジで免税する方法と帰国後の買い方。',
        h1='釜山オリーブヤング・ガイド',
        lead='釜山にも旅行者向けの大型オリーブヤングができました。エリア別のおすすめ店舗と、レジで税金を引いてもらう方法をまとめました。',
        stores_h='エリア別の店舗', instant='即時還付あり', toilets='近くのトイレ',
        buy_h='旅行者がよく行くコーナー',
        buy=[('日焼け止め・鎮静スキンケア', 'ダーマ（皮膚科系）コーナーに集まっています。南浦タウンは大きな専用ゾーンがあります。'),
             ('マスクパック', 'いちばん種類が多いコーナー。1枚ずつ買っていろいろ試せます。'),
             ('インナービューティー・健康食品', 'コラーゲン、ビタミンなど飲む・食べる美容アイテム。'),
             ('お菓子', 'ミルラクザマーケット店のようにお菓子コーナーがある店舗もあります。')],
        tax_h='レジで税金を引いてもらう',
        tax=[('パスポート原本', '写真やコピーは不可。会計前に「Tax Free」と伝えてください。'),
             ('15,000ウォン以上', 'レシート1枚あたり。別の店舗のレシートは合算できません。'),
             ('即時還付マーク', 'Tax Freeマークのある店舗ではレジで引いてくれます。それ以外は空港で手続きします。')],
        more='免税のルールをすべて見る',
        home_h='帰国後もまた買いたい？',
        home='オリーブヤング公式の海外向けサイト（Olive Young Global）が日本・台湾などへ配送しています。韓国国内には届かないので、旅行中はお店で買いましょう。',
        home_l='Olive Young Global（公式サイト）', rel_h='あわせて読みたいガイド',
        rel=[('visit-busan-pass', '#calc', 'ビジット釜山パス計算機', 'あなたの予定でパスが得か確かめる'), ('luggage-storage', '', '荷物預け・コインロッカー', '買い物袋を預けて身軽に観光'), ('busan-esim', '', 'eSIM：AiraloかYesimか', '買い物中の地図・翻訳に使うデータ')],
        sub='海外配送のショッピングを始めたらメールでお知らせします。', ph='メールアドレス', go='通知を受け取る', ok='登録しました！', bad='メールアドレスを確認してください。',
        src='2026年12月に確認。営業時間と即時還付は店舗によって変わることがあります。'),
}

# 2026 Olive Young Awards picks shown on the page (checked 2026-12-22).
# Category and rank: Olive Young's official 2026 award list (AWARD_URL; cross-checked by GPT review on PR #56).
# Selection basis: CJ Olive Young newsroom (BASIS_URL): purchase data 2025-07-01 ~ 2026-06-30, about 190 million
# receipts incl. Olive Young Global, 38 categories (32 classic, 5 trend, 1 global), 158 products.
# Sizes are one main product, not the award gift set. No prices, images or affiliate links.
AWARD_URL = 'https://www.oliveyoung.co.kr/store/amusement/award.do?awardedYear=2026'
BASIS_URL = 'https://corp.oliveyoung.com/ko/newsroom/editorial/387'
# (korean name to copy, official product page, {lang: (display name, award, size)})
AWARDS = [
    ('메디힐 마데카소사이드 흔적 패드', 'https://www.oliveyoung.co.kr/store/goods/getGoodsDetail.do?goodsNo=A000001004450', {
        'ko': ('메디힐 마데카소사이드 흔적 패드', '패드 1위', '100매'),
        'en': ('Mediheal Madecassoside Blemish Pad', 'No. 1 in pads', '100 pads'),
        'zh-TW': ('Mediheal 積雪草舒緩去印棉片', '棉片類第 1 名', '100 片'),
        'ja': ('メディヒール マデカソサイド ブレミッシュパッド', 'パッド部門1位', '100枚')}),
    ('비플레인 녹두 약산성 클렌징폼', 'https://www.oliveyoung.co.kr/store/amusement/award.do?awardedYear=2026', {
        'ko': ('비플레인 녹두 약산성 클렌징폼', '클렌징 1위', '160ml'),
        'en': ('beplain Mung Bean pH-Balanced Cleansing Foam', 'No. 1 in cleansing', '160 ml'),
        'zh-TW': ('beplain 綠豆弱酸性洗面乳', '洗臉類第 1 名', '160 ml'),
        'ja': ('ビープレーン 緑豆弱酸性クレンジングフォーム', 'クレンジング部門1位', '160ml')}),
    ('달바 화이트 트러플 퍼스트 스프레이 세럼 펩타이드', 'https://www.oliveyoung.co.kr/store/goods/getGoodsDetail.do?goodsNo=A000001004341', {
        'ko': ('달바 화이트 트러플 퍼스트 스프레이 세럼 (펩타이드)', '토너/미스트 1위', '100ml'),
        'en': ("d'Alba White Truffle First Spray Serum (Peptide)", 'No. 1 in toners & mists', '100 ml'),
        'zh-TW': ("d'Alba 白松露噴霧精華（Peptide）", '化妝水/噴霧類第 1 名', '100 ml'),
        'ja': ("ダルバ ホワイトトリュフ ファーストスプレーセラム（ペプチド）", 'トナー/ミスト部門1位', '100ml')}),
    ('토리든 솔리드인 세라마이드 립 에센스', 'https://www.oliveyoung.co.kr/store/amusement/award.do?awardedYear=2026', {
        'ko': ('토리든 솔리드인 세라마이드 립 에센스', '립케어 1위', '11ml'),
        'en': ('Torriden Solid-in Ceramide Lip Essence', 'No. 1 in lip care', '11 ml'),
        'zh-TW': ('Torriden 神經醯胺護唇精華', '護唇類第 1 名', '11 ml'),
        'ja': ('トリデン ソリッドイン セラミド リップエッセンス', 'リップケア部門1位', '11ml')}),
    ('라네즈 립 슬리핑 마스크', 'https://www.oliveyoung.co.kr/store/amusement/award.do?awardedYear=2026', {
        'ko': ('라네즈 립 슬리핑 마스크', '립케어 3위', '20g'),
        'en': ('LANEIGE Lip Sleeping Mask', 'No. 3 in lip care', '20 g'),
        'zh-TW': ('LANEIGE 睡美人晚安唇膜', '護唇類第 3 名', '20 g'),
        'ja': ('ラネージュ リップスリーピングマスク', 'リップケア部門3位', '20g')}),
    ('달바 워터풀 톤업 선크림 퍼플', 'https://www.oliveyoung.co.kr/store/goods/getGoodsDetail.do?goodsNo=A000001004727', {
        'ko': ('달바 워터풀 톤업 선크림 (퍼플)', '선케어 2위', '50ml'),
        'en': ("d'Alba Waterfull Tone-up Sun Cream (Purple)", 'No. 2 in sun care', '50 ml'),
        'zh-TW': ("d'Alba 水潤提亮防曬霜（紫色）", '防曬類第 2 名', '50 ml'),
        'ja': ("ダルバ ウォーターフル トーンアップ サンクリーム（パープル）", 'サンケア部門2位', '50ml')}),
]

AW = {
    'ko': dict(h='2026 올리브영 어워즈 수상템', lead='올리브영 고객 구매 데이터(국내 매장·온라인·글로벌몰)로 뽑은 2026년 부문별 수상 제품 중 여행 중에 사기 좋은 것만 골랐어요. 한국인만의 순위는 아니에요. 매장에서 한글 이름을 보여주면 찾기 쉬워요. 재고는 매장마다 달라요.',
               copy='한글 이름 복사', copied='복사됐어요', fail='복사가 안 돼요. 위 한글 이름을 보여주세요', size='본품',
               src='부문·순위는 올리브영 공식 2026 어워즈 수상 목록 기준(2026년 12월 22일 확인). 2025년 7월~2026년 6월 구매 데이터 약 1.9억 건으로 38개 부문 158개 상품을 뽑았어요. 용량은 본품 1개 기준이고, 가격과 어워즈 한정 기획은 매장·시기마다 달라요.',
               l1='공식 수상 목록', l2='선정 기준'),
    'en': dict(h='2026 Olive Young Awards: picks worth finding', lead='A few of the 2026 category winners, picked from Olive Young\'s own customer purchase data (stores in Korea, online and Olive Young Global), that are easy to buy on a trip. It is not a Koreans-only ranking. Showing the Korean name in store makes them easier to find. Stock varies by store.',
               copy='Copy Korean name', copied='Copied', fail='Could not copy. Show the Korean name above', size='Single item',
               src='Categories and ranks are from Olive Young\'s official 2026 award list, checked 22 December 2026. The awards used about 190 million purchases from July 2025 to June 2026 to pick 158 products in 38 categories. Sizes are for one main item. Prices and award gift sets vary by store and week.',
               l1='Official award list', l2='How winners were chosen'),
    'zh-TW': dict(h='2026 Olive Young 年度大賞：值得找的得獎品', lead='從 Olive Young 自家顧客購買數據（韓國門市、線上與 Olive Young Global）選出的 2026 年各類得獎品中，挑了旅行時好買的幾樣。不是只看韓國人的排名。在門市出示韓文名稱比較好找，各門市庫存不同。',
                  copy='複製韓文名稱', copied='已複製', fail='無法複製，請出示上方的韓文名稱', size='單品',
                  src='類別與名次依 Olive Young 官方 2026 年度大賞得獎名單（2026 年 12 月 22 日確認）。大賞以 2025 年 7 月至 2026 年 6 月約 1.9 億筆購買數據，選出 38 個類別 158 項商品。容量為單一本品，價格與得獎限定組合依門市與時期而異。',
                  l1='官方得獎名單', l2='評選標準'),
    'ja': dict(h='2026 オリーブヤングアワード：探す価値のある受賞アイテム', lead='オリーブヤング自身の購買データ（韓国の店舗・オンライン・Olive Young Global）で選ばれた2026年の部門別受賞アイテムから、旅行中に買いやすいものを選びました。韓国人だけのランキングではありません。店頭で韓国語名を見せると探しやすいです。在庫は店舗によって異なります。',
               copy='韓国語名をコピー', copied='コピーしました', fail='コピーできません。上の韓国語名を見せてください', size='本品',
               src='部門・順位はオリーブヤング公式の2026アワード受賞リストより（2026年12月22日確認）。2025年7月〜2026年6月の購買データ約1.9億件から、38部門158商品を選出。容量は本品1個、価格とアワード限定セットは店舗・時期によって異なります。',
               l1='公式受賞リスト', l2='選定基準'),
}
