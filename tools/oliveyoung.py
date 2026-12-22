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
        sub='海外配送のショッピングを始めたらメールでお知らせします。', ph='メールアドレス', go='通知を受け取る', ok='登録しました！', bad='メールアドレスを確認してください。',
        src='2026年12月に確認。営業時間と即時還付は店舗によって変わることがあります。'),
}

# 2026 Olive Young Awards picks shown on the page (checked 2026-12-22).
# Evidence: the award tag in each product's title on Olive Young's own store listings during the 2026 awards event
# (e.g. "[2026 어워즈/3년 연속 1위]", "[클렌징1위]", "[1위 미스트]"). Awards basis: purchase data 2025-07-01 ~ 2026-06-30,
# about 190 million records, 38 categories, 158 products (Olive Young award page; CJ Olive Young press, 2026-11-29).
# No prices: award sets and sale prices change by store and week. No affiliate links.
# (korean name to copy, size, {lang: (display name, award tag)})
AWARDS = [
    ('메디힐 더마 토너패드', '100매', {
        'ko': ('메디힐 더마 토너패드', '3년 연속 1위'),
        'en': ('Mediheal Derma Toner Pads', 'No. 1, three years running'),
        'zh-TW': ('Mediheal 化妝棉片（Derma Toner Pad）', '連續 3 年第 1 名'),
        'ja': ('メディヒール ダーマトナーパッド', '3年連続1位')}),
    ('비플레인 녹두 약산성 클렌징폼', '160ml', {
        'ko': ('비플레인 녹두 약산성 클렌징폼', '클렌징 1위'),
        'en': ('beplain Mung Bean pH-Balanced Cleansing Foam', 'No. 1 cleanser'),
        'zh-TW': ('beplain 綠豆弱酸性洗面乳', '洗臉類第 1 名'),
        'ja': ('ビープレーン 緑豆弱酸性クレンジングフォーム', 'クレンジング1位')}),
    ('달바 퍼스트 스프레이 세럼', '100ml', {
        'ko': ('달바 퍼스트 스프레이 세럼', '미스트 1위'),
        'en': ("d'Alba First Spray Serum", 'No. 1 mist'),
        'zh-TW': ("d'Alba 噴霧精華（First Spray Serum）", '噴霧類第 1 名'),
        'ja': ("ダルバ ファーストスプレーセラム", 'ミスト1位')}),
    ('토리든 솔리드인 세라마이드 립 에센스', '11ml', {
        'ko': ('토리든 솔리드인 세라마이드 립 에센스', '1위'),
        'en': ('Torriden Solid-in Ceramide Lip Essence', 'No. 1'),
        'zh-TW': ('Torriden 神經醯胺護唇精華', '第 1 名'),
        'ja': ('トリデン ソリッドイン セラミド リップエッセンス', '1位')}),
    ('라네즈 립 슬리핑 마스크', '20g', {
        'ko': ('라네즈 립 슬리핑 마스크', '2026 수상'),
        'en': ('LANEIGE Lip Sleeping Mask', '2026 winner'),
        'zh-TW': ('LANEIGE 睡美人晚安唇膜', '2026 得獎'),
        'ja': ('ラネージュ リップスリーピングマスク', '2026受賞')}),
    ('달바 퍼플 톤업 선크림', '50ml', {
        'ko': ('달바 퍼플 톤업 선크림', '2년 연속 수상'),
        'en': ("d'Alba Purple Tone-up Sun Cream", 'Winner, two years running'),
        'zh-TW': ("d'Alba 紫色提亮防曬霜", '連續 2 年得獎'),
        'ja': ("ダルバ パープルトーンアップ日焼け止め", '2年連続受賞')}),
]

AW = {
    'ko': dict(h='2026 올리브영 어워즈 수상템', lead='한국 손님 구매 데이터로 뽑은 올해 수상 제품 중 여행 중에 사기 좋은 것만 골랐어요. 직원에게 한글 이름을 보여주면 바로 찾아줘요.',
               copy='한글 이름 복사', copied='복사됐어요', size='용량',
               src='올리브영 공식몰 2026 어워즈 상품명 표기 기준(2026년 12월 22일 확인). 어워즈는 2025년 7월~2026년 6월 구매 데이터 약 1.9억 건으로 38개 부문 158개 상품을 뽑았어요. 가격과 어워즈 한정 기획은 매장·시기마다 달라요.'),
    'en': dict(h='2026 Olive Young Awards: picks worth finding', lead='A few of this year\'s winners, chosen from Olive Young\'s own sales data, that are easy to buy on a trip. Show the Korean name to staff and they can find it for you.',
               copy='Copy Korean name', copied='Copied', size='Size',
               src='Based on the award tags in Olive Young\'s own store listings, checked 22 December 2026. The awards used about 190 million purchases from July 2025 to June 2026 to pick 158 products in 38 categories. Prices and award gift sets vary by store and week.'),
    'zh-TW': dict(h='2026 Olive Young 年度大賞：值得找的得獎品', lead='從 Olive Young 自己的銷售數據選出的今年得獎品中，挑了旅行時好買的幾樣。把韓文名稱給店員看，就能幫你找到。',
                  copy='複製韓文名稱', copied='已複製', size='容量',
                  src='依 Olive Young 官方商城商品名稱上的 2026 年度大賞標示整理（2026 年 12 月 22 日確認）。大賞以 2025 年 7 月至 2026 年 6 月約 1.9 億筆購買數據，選出 38 個類別 158 項商品。價格與得獎限定組合依門市與時期而異。'),
    'ja': dict(h='2026 オリーブヤングアワード：探す価値のある受賞アイテム', lead='オリーブヤング自身の販売データで選ばれた今年の受賞アイテムから、旅行中に買いやすいものを選びました。店員さんに韓国語名を見せれば探してもらえます。',
               copy='韓国語名をコピー', copied='コピーしました', size='容量',
               src='オリーブヤング公式通販の商品名にある2026アワード表記をもとに整理（2026年12月22日確認）。アワードは2025年7月〜2026年6月の購買データ約1.9億件から、38部門158商品を選出。価格とアワード限定セットは店舗・時期によって異なります。'),
}
