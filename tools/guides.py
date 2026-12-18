"""Practical guide pages (checked 2026-12-11). One entry per page, four languages each.

Sources are listed on each page. Only facts found in those sources are stated.
"""

S_METRO = ('Busan City: card payments at Busan Metro ticket machines (2026-11-18)', 'https://www.busan.go.kr/eng/bsnews01/1764153')
S_PAY = ('Cities Insider: Busan payment methods (2026)', 'https://citiesinsider.com/country/south-korea/busan/payment-methods/ko')
S_KAKAO = ('Seoul Start: Kakao T in English', 'https://seoulstart.com/guides/kakao-t-guide')
S_KRIDE = ('Korea Times: Kakao Mobility launches k.ride for foreigners', 'https://www.koreatimes.co.kr/business/companies/20240604/kakao-mobility-unveils-taxi-hailing-app-tailored-for-foreigners-in-south-korea')
S_LUG = ('Busan City: luggage storage in Busan', 'https://www.busan.go.kr/intobusan-BTS-BOF-en/checkroom')
S_LIMO = ('Busan City: airport limousine routes and fares from 2026-01-05', 'https://www.busan.go.kr/eng/bsnews01/1714674')
S_BGL = ('Creatrip: Gimhae Airport guide 2026', 'https://creatrip.com/en/blog/1435')
S_TAXI = ('Busan City: taxi fares from 2023-06-01 (base ₩4,800, night 20–30%)', 'https://www.busan.go.kr/nbtnewsBU/1565618')
S_R2R_AP = ('Rome2rio: Gimhae Airport to Haeundae and Busan Station (time and taxi estimates)', 'https://www.rome2rio.com/s/Gimhae-Airport-Int-l-Terminal/Haeundae-Beach-Station')
S_CRT_AP = ('Creatrip: Busan transport summary 2026 (taxi to Nampo)', 'https://creatrip.com/en/news/852')
S_CT = ('VisitKorea: CATCHTABLE GLOBAL', 'https://english.visitkorea.or.kr/svc/contents/contentsView.do?vcontsId=1590988')

LINK = {'en': 'Guides for getting around Busan', 'zh-TW': '釜山旅遊實用攻略', 'ja': '釜山旅行お役立ちガイド', 'ko': '부산 여행 실용 가이드'}
UPD = {'en': 'Checked December 2026. Rules and prices change, so check the sign on site.',
       'zh-TW': '2026 年 12 月確認。規定與價格可能變動，請以現場標示為準。',
       'ja': '2026年12月に確認。ルールや料金は変わることがあるので、現地の表示も確認してください。',
       'ko': '2026년 12월 확인. 규정과 요금은 바뀔 수 있으니 현장 안내도 확인하세요.'}
SRC = {'en': 'Sources', 'zh-TW': '資料來源', 'ja': '出典', 'ko': '출처'}

GUIDES = [
  # ------------------------------------------------------------------ transit card
  {'slug': 'transit-card', 'area': 'seomyeon', 'src': [S_METRO, S_PAY], 'pass': True, 'tx': {
    'en': dict(
      title='Busan metro tickets and transport cards for tourists (2026): card payment, T-money, WOWPASS — Wherebusan',
      desc='How to ride the Busan Metro as a tourist: single tickets now take Visa, Mastercard, JCB and Apple Pay, plus T-money, Cashbee and WOWPASS for buses.',
      h1='Busan metro tickets and transport cards',
      lead='Short answer: for a few metro rides, buy single tickets with your foreign card. If you will also take buses, get a T-money or WOWPASS card.',
      secs=[('Single tickets', [
              ('Pay by card at the machine', 'Since October 21, 2026, ticket machines in Busan Metro stations accept credit cards for single rides: Visa, Mastercard and JCB cards issued abroad, plus Apple Pay, WeChat Pay and Alipay.'),
              ('Not everywhere yet', 'The Line 1 section between Dongmae and Dadaepo Beach and trips across Line 4 are not included yet. Busan Metro plans to add them from December once the payment modules are installed.')]),
            ('Transport cards', [
              ('T-money, Cashbee, ezL', 'T-money works nationwide, and Cashbee and ezL are common in Busan. Buy a physical card and top it up with cash.'),
              ('iPhone users', 'Mobile T-money needs a Korean bank account on iPhone, so most tourists use a physical card.'),
              ('Tourist cards', 'WOWPASS costs ₩5,000 to issue. NAMANE costs ₩7,000 and can carry your photo.'),
              ('Buses', 'Cashless buses are being rolled out, so have a transport card ready before you board.')])]),
    'zh-TW': dict(
      title='釜山地鐵車票與交通卡攻略（2026）：刷卡買票、T-money、WOWPASS｜Wherebusan',
      desc='觀光客怎麼搭釜山地鐵：單程票現在可以用 Visa、Mastercard、JCB、Apple Pay 購買，搭公車則準備 T-money、Cashbee 或 WOWPASS。',
      h1='釜山地鐵車票與交通卡',
      lead='先說結論：只搭幾次地鐵，用海外信用卡買單程票就好；如果也要搭公車，準備一張 T-money 或 WOWPASS。',
      secs=[('單程票', [
              ('售票機可以刷卡', '2026 年 10 月 21 日起，釜山地鐵各站的自動售票機可以用信用卡買單程票：海外發行的 Visa、Mastercard、JCB，以及 Apple Pay、微信支付、支付寶。'),
              ('還有部分區間不行', '1 號線東梅站到多大浦海水浴場站區間，以及 4 號線暫時不適用，預計 12 月完成支付模組安裝後開通。')]),
            ('交通卡', [
              ('T-money、Cashbee、ezL', 'T-money 全國通用，Cashbee 和 ezL 在釜山也很常見。購買實體卡後用現金儲值。'),
              ('iPhone 使用者', 'iPhone 的行動 T-money 需要韓國銀行帳戶，所以大多數旅客用實體卡。'),
              ('觀光客專用卡', 'WOWPASS 發卡費 5,000 韓元；NAMANE 7,000 韓元，可以印上自己的照片。'),
              ('公車', '釜山正在推行不收現金的公車，上車前請先準備好交通卡。')])]),
    'ja': dict(
      title='釜山地下鉄のきっぷと交通カード（2026）：カードで買う方法、T-money、WOWPASS｜Wherebusan',
      desc='旅行者向け釜山地下鉄の乗り方。1回券は Visa・Mastercard・JCB・Apple Pay で買えるようになりました。バスには T-money・Cashbee・WOWPASS を。',
      h1='釜山地下鉄のきっぷと交通カード',
      lead='結論：地下鉄に数回乗るだけなら、海外カードで1回券を買えばOK。バスにも乗るなら T-money か WOWPASS を用意しましょう。',
      secs=[('1回券', [
              ('券売機でカード払い', '2026年10月21日から、釜山地下鉄の券売機で1回券をクレジットカードで買えるようになりました。海外発行の Visa・Mastercard・JCB と、Apple Pay・WeChat Pay・Alipay が使えます。'),
              ('まだ使えない区間', '1号線の東梅〜多大浦海水浴場の区間と4号線はまだ対象外です。決済機器の設置が終わる12月から対応予定です。')]),
            ('交通カード', [
              ('T-money・Cashbee・ezL', 'T-money は全国で使え、釜山では Cashbee と ezL もよく見かけます。実物のカードを買って現金でチャージします。'),
              ('iPhone の人', 'iPhone のモバイル T-money は韓国の銀行口座が必要なので、旅行者はほとんど実物カードを使います。'),
              ('旅行者向けカード', 'WOWPASS は発行費 5,000ウォン、NAMANE は 7,000ウォンで自分の写真を入れられます。'),
              ('バス', '現金が使えないバスが増えているので、乗る前に交通カードを用意してください。')])]),
    'ko': dict(
      title='부산 지하철 승차권·교통카드 외국인 안내 (2026): 카드 결제, 티머니, WOWPASS | Wherebusan',
      desc='외국인 관광객 부산 지하철 타는 법. 1회권은 해외 Visa·Mastercard·JCB·애플페이로 살 수 있고, 버스는 티머니·캐시비·WOWPASS를 준비하세요.',
      h1='부산 지하철 승차권과 교통카드',
      lead='결론부터: 지하철 몇 번만 탈 거면 해외카드로 1회권을 사면 돼요. 버스도 탈 거면 티머니나 WOWPASS를 준비하세요.',
      secs=[('1회권', [
              ('발매기에서 카드 결제', '2026년 10월 21일부터 부산 지하철 역 발매기에서 1회권을 신용카드로 살 수 있어요. 해외 발급 Visa·Mastercard·JCB, 애플페이·위챗페이·알리페이가 돼요.'),
              ('아직 안 되는 구간', '1호선 동매~다대포해수욕장 구간과 4호선은 아직 제외예요. 결제 모듈 설치가 끝나는 12월부터 될 예정이에요.')]),
            ('교통카드', [
              ('티머니·캐시비·이즐', '티머니는 전국에서 쓰고, 부산에선 캐시비·이즐도 흔해요. 실물 카드를 사서 현금으로 충전해요.'),
              ('아이폰 사용자', '아이폰 모바일 티머니는 한국 은행 계좌가 있어야 해서 관광객은 대부분 실물 카드를 써요.'),
              ('관광객용 카드', 'WOWPASS 발급비 5,000원, NAMANE 7,000원(카드에 사진 넣기 가능).'),
              ('버스', '현금 안 받는 버스가 늘고 있으니 타기 전에 교통카드를 준비하세요.')])])}},
  # ------------------------------------------------------------------ taxi
  {'slug': 'taxi', 'area': 'haeundae', 'src': [S_KAKAO, S_KRIDE], 'aff': ['transfer', 'esim', 'yesim'], 'tx': {
    'en': dict(
      title='How to get a taxi in Busan as a tourist (2026): Kakao T, k.ride, paying by card — Wherebusan',
      desc='Calling a taxi in Busan without a Korean phone number: k.ride for foreigners, Kakao T with a foreign card, or flag one down and pay the driver by card.',
      h1='Taxis in Busan',
      lead='Short answer: install k.ride before you land. If an app will not take your card, flag a taxi on the street and pay the driver with your card at the end.',
      secs=[('Apps', [
              ('k.ride (for foreigners)', 'Kakao Mobility\'s app for visitors. You can sign in with Google, Apple or email and register a card issued abroad.'),
              ('Kakao T', 'Korea\'s main taxi app. Kakao lists foreign Visa, Mastercard, JCB and AMEX cards as accepted for regular taxi rides. Sign-up needs phone verification, which often fails with a non-Korean number.')]),
            ('Without an app', [
              ('Flag one down', 'Taxis stop on the street in Busan. Show the driver your destination\'s Korean name or address on your phone.'),
              ('Pay the driver', 'At the end, pay at the card terminal in the taxi. Tolls are added to the meter fare.')])]),
    'zh-TW': dict(
      title='釜山叫計程車攻略（2026）：Kakao T、k.ride、刷卡付款｜Wherebusan',
      desc='沒有韓國門號也能在釜山叫車：外國人專用 k.ride、Kakao T 綁海外信用卡，或路邊攔車下車時刷卡。',
      h1='釜山計程車',
      lead='先說結論：出發前先裝好 k.ride。App 綁不了卡的話，就在路邊攔車，下車時直接刷海外信用卡。',
      secs=[('App', [
              ('k.ride（外國人專用）', 'Kakao Mobility 推出的旅客版 App，可以用 Google、Apple 或 email 登入，並綁定海外發行的信用卡。'),
              ('Kakao T', '韓國最主要的叫車 App。Kakao 官方列出一般計程車可用海外 Visa、Mastercard、JCB、AMEX。註冊需要手機驗證，用非韓國門號常常會失敗。')]),
            ('不用 App', [
              ('路邊攔車', '釜山可以直接在路邊攔計程車。把目的地的韓文名稱或地址秀給司機看。'),
              ('下車付款', '到了以後用車上的刷卡機付款。過路費會加在跳表金額上。')])]),
    'ja': dict(
      title='釜山でタクシーに乗る方法（2026）：Kakao T・k.ride・カード払い｜Wherebusan',
      desc='韓国の電話番号なしで釜山のタクシーを呼ぶ方法。外国人向け k.ride、海外カードを登録した Kakao T、または流しのタクシーで降車時にカード払い。',
      h1='釜山のタクシー',
      lead='結論：出発前に k.ride を入れておきましょう。アプリでカードが通らなければ、道でタクシーを拾って降りるときにカードで払えばOKです。',
      secs=[('アプリ', [
              ('k.ride（外国人向け）', 'Kakao Mobility の旅行者向けアプリ。Google・Apple・メールでログインでき、海外発行のカードを登録できます。'),
              ('Kakao T', '韓国の代表的な配車アプリ。一般タクシーでは海外の Visa・Mastercard・JCB・AMEX が使えると案内されています。登録時の電話番号認証は、韓国以外の番号だと失敗することがよくあります。')]),
            ('アプリなしで', [
              ('流しのタクシー', '釜山では道でタクシーを拾えます。行き先の韓国語名か住所をスマホで見せましょう。'),
              ('降車時に支払い', '着いたら車内のカード端末で払います。有料道路の料金はメーター料金に加算されます。')])]),
    'ko': dict(
      title='외국인 부산 택시 타는 법 (2026): 카카오T, k.ride, 카드 결제 | Wherebusan',
      desc='한국 번호 없이 부산에서 택시 부르기: 외국인용 k.ride, 해외카드 등록한 카카오T, 또는 길에서 잡고 내릴 때 카드 결제.',
      h1='부산 택시',
      lead='결론부터: 오기 전에 k.ride를 깔아두세요. 앱에서 카드 등록이 안 되면 길에서 택시를 잡고 내릴 때 카드로 내면 돼요.',
      secs=[('앱', [
              ('k.ride (외국인용)', '카카오모빌리티의 외국인 전용 앱이에요. 구글·애플·이메일로 가입하고 해외 발급 카드를 등록할 수 있어요.'),
              ('카카오T', '한국 대표 택시 앱이에요. 일반 택시는 해외 Visa·Mastercard·JCB·AMEX가 된다고 안내돼 있어요. 가입할 때 휴대폰 인증이 한국 번호가 아니면 자주 실패해요.')]),
            ('앱 없이', [
              ('길에서 잡기', '부산은 길에서 택시를 잡을 수 있어요. 목적지 한글 이름이나 주소를 폰으로 보여주세요.'),
              ('내릴 때 결제', '도착하면 택시 안 카드 단말기로 결제해요. 통행료는 미터 요금에 더해져요.')])])}},
  # ------------------------------------------------------------------ luggage
  {'slug': 'luggage-storage', 'area': 'busan-station', 'src': [S_LUG], 'aff': ['storage', 'hotel'], 'tx': {
    'en': dict(
      title='Luggage storage in Busan (2026): Busan Station, Gimhae Airport, metro lockers and prices — Wherebusan',
      desc='Where to leave your bags in Busan: Zim Carry at Busan Station and Gimhae Airport, metro station lockers from ₩2,000, and other storage spots.',
      h1='Luggage storage in Busan',
      lead='Short answer: arriving by KTX, use Zim Carry inside Exit 5 of Busan Station. Heading out sightseeing, use the lockers in any metro station on Lines 1–4.',
      secs=[('Staffed storage', [
              ('Busan Station (Zim Carry)', 'Inside Exit 5 of Busan KTX Station, 1st floor, and Room 107, B-dong, Busan Eurasia Platform. Storage and delivery. Tel 1544-8215.'),
              ('Gimhae Airport (Zim Carry)', 'Domestic terminal 2nd floor and international terminal 3rd floor. Storage and delivery. Tel 1544-8215.'),
              ('Gwangalli Tourist Information Center', '219 Gwanganhaebyeon-ro, Suyeong-gu. Tel 051-610-4848.'),
              ('Seomyeon (Little Planet)', '20 Seomyeon-ro 68beon-gil, in the alley between the buildings. Tel 0507-1410-2817.')]),
            ('Metro lockers (basic rate)', [
              ('Line 1', 'Small ₩2,000 · Medium ₩3,000 · Large ₩4,000 · Extra large ₩6,000.'),
              ('Line 2', 'Small ₩2,500 · Large ₩4,500 · Extra large ₩6,000 on weekdays (weekends: ₩2,750 · ₩4,950 · ₩6,600).'),
              ('Lines 3 and 4', 'Small ₩2,000 · Large ₩3,000 · Extra large ₩5,000.'),
              ('After midnight', 'A new day\'s fee is added from midnight. A small locker used at 23:50 costs an extra ₩2,000 after 24:00.')])]),
    'zh-TW': dict(
      title='釜山寄放行李攻略（2026）：釜山站、金海機場、地鐵置物櫃價格｜Wherebusan',
      desc='在釜山哪裡寄行李：釜山站與金海機場的 Zim Carry、地鐵站置物櫃 2,000 韓元起，以及其他寄放點。',
      h1='釜山寄放行李',
      lead='先說結論：搭 KTX 抵達的話，用釜山站 5 號出口裡面的 Zim Carry；出去觀光的話，1~4 號線每個地鐵站都有置物櫃。',
      secs=[('人工寄放', [
              ('釜山站（Zim Carry）', '釜山 KTX 站 5 號出口內 1 樓，以及釜山歐亞平台 B 棟 107 號。可寄放也可配送。電話 1544-8215。'),
              ('金海機場（Zim Carry）', '國內線航廈 2 樓、國際線航廈 3 樓。可寄放也可配送。電話 1544-8215。'),
              ('廣安里旅遊服務中心', '水營區廣安海邊路 219。電話 051-610-4848。'),
              ('西面（Little Planet）', '西面路 68 號街 20，建築物之間的巷子裡。電話 0507-1410-2817。')]),
            ('地鐵置物櫃（基本費用）', [
              ('1 號線', '小 2,000 · 中 3,000 · 大 4,000 · 特大 6,000 韓元。'),
              ('2 號線', '平日 小 2,500 · 大 4,500 · 特大 6,000 韓元（週末 2,750 · 4,950 · 6,600）。'),
              ('3、4 號線', '小 2,000 · 大 3,000 · 特大 5,000 韓元。'),
              ('過了午夜', '從午夜 12 點起加收一天的費用。例如 23:50 用小櫃，過了 24:00 要再加 2,000 韓元。')])]),
    'ja': dict(
      title='釜山の荷物預け（2026）：釜山駅・金海空港・地下鉄コインロッカーの料金｜Wherebusan',
      desc='釜山で荷物を預ける場所。釜山駅と金海空港の Zim Carry、地下鉄駅のロッカーは 2,000ウォンから、そのほかの預け先。',
      h1='釜山の荷物預け',
      lead='結論：KTXで着いたら釜山駅5番出口内の Zim Carry へ。観光に出るなら1〜4号線どの駅にもロッカーがあります。',
      secs=[('有人の預かり所', [
              ('釜山駅（Zim Carry）', '釜山KTX駅5番出口内の1階と、釜山ユーラシアプラットフォームB棟107号。預かりと配送。電話 1544-8215。'),
              ('金海空港（Zim Carry）', '国内線ターミナル2階、国際線ターミナル3階。預かりと配送。電話 1544-8215。'),
              ('広安里観光案内所', '水営区広安海辺路219。電話 051-610-4848。'),
              ('西面（Little Planet）', '西面路68番キル20、建物の間の路地の中。電話 0507-1410-2817。')]),
            ('地下鉄ロッカー（基本料金）', [
              ('1号線', '小 2,000・中 3,000・大 4,000・特大 6,000ウォン。'),
              ('2号線', '平日 小 2,500・大 4,500・特大 6,000ウォン（週末 2,750・4,950・6,600）。'),
              ('3・4号線', '小 2,000・大 3,000・特大 5,000ウォン。'),
              ('深夜0時を過ぎると', '0時から1日分が加算されます。23:50に小型を使うと、24時以降に2,000ウォン追加です。')])]),
    'ko': dict(
      title='부산 짐보관 (2026): 부산역·김해공항·지하철 물품보관함 위치와 요금 | Wherebusan',
      desc='부산에서 짐 맡기는 곳: 부산역·김해공항 짐캐리, 지하철 물품보관함 2,000원부터, 그 밖의 보관소.',
      h1='부산 짐보관',
      lead='결론부터: KTX로 도착하면 부산역 5번 출구 안 짐캐리, 관광 나갈 땐 1~4호선 아무 역 물품보관함을 쓰면 돼요.',
      secs=[('유인 보관소', [
              ('부산역 (짐캐리)', 'KTX 부산역 5번 출구 안쪽 1층, 부산유라시아플랫폼 B동 107호. 보관·배송. 1544-8215.'),
              ('김해공항 (짐캐리)', '국내선 청사 2층, 국제선 청사 3층. 보관·배송. 1544-8215.'),
              ('광안리 관광안내소', '수영구 광안해변로 219. 051-610-4848.'),
              ('서면 (Little Planet)', '서면로68번길 20 건물 사이 골목 안. 0507-1410-2817.')]),
            ('지하철 물품보관함 (기본요금)', [
              ('1호선', '소 2,000 · 중 3,000 · 대 4,000 · 특대 6,000원.'),
              ('2호선', '평일 소 2,500 · 대 4,500 · 특대 6,000원 (주말 2,750 · 4,950 · 6,600원).'),
              ('3·4호선', '소 2,000 · 대 3,000 · 특대 5,000원.'),
              ('자정 넘으면', '자정부터 하루치 요금이 더 붙어요. 23:50에 소형을 쓰면 24시 이후 2,000원 추가예요.')])])}},
  # ------------------------------------------------------------------ payment
  {'slug': 'paying-by-card', 'area': 'nampo', 'src': [S_METRO, S_PAY, S_KAKAO], 'aff': ['esim', 'yesim'], 'tx': {
    'en': dict(
      title='Paying in Busan with a foreign card or Apple Pay (2026): what works, what needs cash — Wherebusan',
      desc='Where your Visa, Mastercard, JCB or Apple Pay works in Busan and where you still need cash: metro, buses, taxis, shops and traditional markets.',
      h1='Paying in Busan with a foreign card',
      lead='Short answer: cards work almost everywhere, now including metro ticket machines. Carry some cash for traditional markets and for topping up a transport card.',
      secs=[('Where cards work', [
              ('Metro tickets', 'Since October 21, 2026, Busan Metro ticket machines take foreign Visa, Mastercard and JCB cards, Apple Pay, WeChat Pay and Alipay for single rides (a few sections join in December).'),
              ('Taxis', 'Pay at the card terminal in the taxi. Kakao T also accepts foreign Visa, Mastercard, JCB and AMEX for regular taxis.'),
              ('Shops and restaurants', 'Card payment is accepted almost everywhere.')]),
            ('Where you need cash', [
              ('Traditional markets', 'Many stalls still want cash.'),
              ('Transport card top-ups', 'Physical T-money, Cashbee and ezL cards are topped up with cash.')])]),
    'zh-TW': dict(
      title='在釜山用海外信用卡、Apple Pay 付款（2026）：哪裡能刷、哪裡要現金｜Wherebusan',
      desc='在釜山哪裡可以用 Visa、Mastercard、JCB、Apple Pay，哪裡還需要現金：地鐵、公車、計程車、商店、傳統市場。',
      h1='在釜山用海外信用卡付款',
      lead='先說結論：幾乎到處都能刷卡，現在連地鐵售票機也可以。傳統市場和交通卡儲值還是要準備一些現金。',
      secs=[('可以刷卡', [
              ('地鐵車票', '2026 年 10 月 21 日起，釜山地鐵售票機可用海外 Visa、Mastercard、JCB、Apple Pay、微信支付、支付寶買單程票（部分區間 12 月開通）。'),
              ('計程車', '下車時用車上的刷卡機付款。Kakao T 一般計程車也接受海外 Visa、Mastercard、JCB、AMEX。'),
              ('商店與餐廳', '幾乎到處都能刷卡。')]),
            ('需要現金', [
              ('傳統市場', '很多攤位還是只收現金。'),
              ('交通卡儲值', 'T-money、Cashbee、ezL 實體卡用現金儲值。')])]),
    'ja': dict(
      title='釜山で海外カード・Apple Pay は使える？（2026）：使える場所と現金が必要な場所｜Wherebusan',
      desc='釜山で Visa・Mastercard・JCB・Apple Pay が使える場所と、まだ現金が必要な場所：地下鉄、バス、タクシー、お店、伝統市場。',
      h1='釜山で海外カードを使う',
      lead='結論：ほとんどの場所でカードが使え、地下鉄の券売機も対応しました。伝統市場と交通カードのチャージ用に少し現金を持っておきましょう。',
      secs=[('カードが使える', [
              ('地下鉄のきっぷ', '2026年10月21日から、釜山地下鉄の券売機で海外の Visa・Mastercard・JCB、Apple Pay・WeChat Pay・Alipay で1回券が買えます（一部区間は12月から）。'),
              ('タクシー', '降りるときに車内のカード端末で払えます。Kakao T でも一般タクシーは海外の Visa・Mastercard・JCB・AMEX が使えます。'),
              ('お店・飲食店', 'ほとんどの場所でカードが使えます。')]),
            ('現金が必要', [
              ('伝統市場', '現金のみの屋台がまだ多いです。'),
              ('交通カードのチャージ', 'T-money・Cashbee・ezL の実物カードは現金でチャージします。')])]),
    'ko': dict(
      title='부산에서 해외카드·애플페이 결제 (2026): 되는 곳과 현금 필요한 곳 | Wherebusan',
      desc='부산에서 Visa·Mastercard·JCB·애플페이가 되는 곳과 아직 현금이 필요한 곳: 지하철, 버스, 택시, 가게, 전통시장.',
      h1='부산에서 해외카드로 결제하기',
      lead='결론부터: 거의 모든 곳에서 카드가 되고, 이제 지하철 발매기도 돼요. 전통시장과 교통카드 충전용으로 현금은 조금 챙기세요.',
      secs=[('카드 되는 곳', [
              ('지하철 승차권', '2026년 10월 21일부터 부산 지하철 발매기에서 해외 Visa·Mastercard·JCB, 애플페이·위챗페이·알리페이로 1회권을 살 수 있어요(일부 구간은 12월부터).'),
              ('택시', '내릴 때 택시 안 카드 단말기로 결제해요. 카카오T 일반 택시도 해외 Visa·Mastercard·JCB·AMEX가 돼요.'),
              ('가게·식당', '거의 모든 곳에서 카드가 돼요.')]),
            ('현금 필요한 곳', [
              ('전통시장', '현금만 받는 가게가 아직 많아요.'),
              ('교통카드 충전', '티머니·캐시비·이즐 실물 카드는 현금으로 충전해요.')])])}},
  # ------------------------------------------------------------------ reservations
  {'slug': 'restaurant-reservation', 'area': 'seomyeon', 'src': [S_CT], 'tx': {
    'en': dict(
      title='Booking Busan restaurants without a Korean phone number (2026): CATCHTABLE GLOBAL — Wherebusan',
      desc='How tourists book restaurants and join waitlists in Busan without a Korean number: CATCHTABLE GLOBAL sign-up, foreign card deposits, remote waitlists.',
      h1='Restaurant bookings without a Korean phone number',
      lead='Short answer: use CATCHTABLE GLOBAL. You sign up with Google, Apple or email and pay deposits with your own card.',
      secs=[('CATCHTABLE GLOBAL', [
              ('Why it works', 'Many Korean reservation and waitlist apps need a Korean phone number or will not take foreign cards. CATCHTABLE GLOBAL is the international version of CATCHTABLE, built for visitors.'),
              ('Sign up', 'Use a Google, Apple or email login. No Korean phone number needed.'),
              ('Deposits', 'Some restaurants ask for a deposit, which you can pay with a card issued abroad.'),
              ('Waitlists', 'Join a waitlist on site or remotely, so you do not have to stand in line.')])]),
    'zh-TW': dict(
      title='沒有韓國門號也能訂釜山餐廳（2026）：CATCHTABLE GLOBAL｜Wherebusan',
      desc='觀光客在釜山訂位、排隊候位不用韓國門號：CATCHTABLE GLOBAL 註冊方法、海外信用卡付訂金、遠端候位。',
      h1='沒有韓國門號也能訂餐廳',
      lead='先說結論：用 CATCHTABLE GLOBAL。用 Google、Apple 或 email 註冊，訂金用自己的信用卡付。',
      secs=[('CATCHTABLE GLOBAL', [
              ('為什麼用它', '很多韓國訂位、候位 App 需要韓國門號或不收海外信用卡。CATCHTABLE GLOBAL 是 CATCHTABLE 為旅客推出的國際版。'),
              ('註冊', '用 Google、Apple 或 email 登入，不需要韓國門號。'),
              ('訂金', '部分餐廳需要付訂金，可以用海外發行的信用卡支付。'),
              ('候位', '可以現場候位，也可以遠端候位，不用一直在門口排隊。')])]),
    'ja': dict(
      title='韓国の電話番号なしで釜山のお店を予約（2026）：CATCHTABLE GLOBAL｜Wherebusan',
      desc='旅行者が韓国の番号なしで釜山の飲食店を予約・ウェイティングする方法：CATCHTABLE GLOBAL の登録、海外カードでのデポジット、リモートウェイティング。',
      h1='韓国の番号なしでお店を予約する',
      lead='結論：CATCHTABLE GLOBAL を使いましょう。Google・Apple・メールで登録でき、デポジットは自分のカードで払えます。',
      secs=[('CATCHTABLE GLOBAL', [
              ('なぜこれ？', '韓国の予約・ウェイティングアプリの多くは韓国の電話番号が必要だったり、海外カードが使えなかったりします。CATCHTABLE GLOBAL は旅行者向けの国際版です。'),
              ('登録', 'Google・Apple・メールでログイン。韓国の電話番号は不要です。'),
              ('デポジット', '一部のお店はデポジットが必要ですが、海外発行のカードで払えます。'),
              ('ウェイティング', 'その場でもリモートでも順番待ちに登録できるので、ずっと並ぶ必要がありません。')])]),
    'ko': dict(
      title='한국 번호 없이 부산 맛집 예약·웨이팅 (2026): 캐치테이블 글로벌 | Wherebusan',
      desc='외국인 관광객이 한국 번호 없이 부산 식당 예약·웨이팅 거는 법: 캐치테이블 글로벌 가입, 해외카드 예약금, 원격 웨이팅.',
      h1='한국 번호 없이 맛집 예약하기',
      lead='결론부터: 캐치테이블 글로벌을 쓰세요. 구글·애플·이메일로 가입하고 예약금은 내 카드로 내면 돼요.',
      secs=[('캐치테이블 글로벌', [
              ('왜 이거냐면', '한국 예약·웨이팅 앱 대부분은 한국 번호가 필요하거나 해외카드를 안 받아요. 캐치테이블 글로벌은 외국인 여행자용 해외 버전이에요.'),
              ('가입', '구글·애플·이메일 로그인. 한국 휴대폰 번호 필요 없어요.'),
              ('예약금', '예약금을 받는 식당도 있는데 해외 발급 카드로 낼 수 있어요.'),
              ('웨이팅', '현장이나 원격으로 줄을 걸어둘 수 있어서 계속 서 있지 않아도 돼요.')])])}},
  # ------------------------------------------------------------------ airport arrival
  {'slug': 'gimhae-airport-to-city', 'area': 'gimhae-airport', 'mod': '2026-12-18', 'src': [S_LIMO, S_TAXI, S_R2R_AP, S_CRT_AP, S_BGL, S_LUG], 'aff': ['transfer', 'esim', 'yesim', 'hotel'], 'tx': {
    'en': dict(
      title='Gimhae Airport to Busan (2026): light rail vs limousine vs taxi to Haeundae, Seomyeon, Busan Station — Wherebusan',
      desc='Time and cost from Gimhae Airport (PUS) to Seomyeon, Haeundae and Busan Station: light rail from ₩1,600, limousine ₩6,000–9,500 (Haeundae takes 1 h 40 min), taxi about ₩20,000–40,000.',
      h1='Gimhae Airport to the city',
      lead='Short answer: Seomyeon, take the light rail. Haeundae, take Limousine 1 if you have time (about 1 h 40 min, ₩9,500) or a taxi if you do not (about 30 min, roughly ₩33,000–40,000).',
      secs=[('Pick by where you stay', [
              ('Seomyeon', 'Light rail + Line 2: about 40 min, from ₩1,600. Limousine 2: about 50 min, ₩6,000, but it leaves only every 60–80 min. Taxi: about 20–30 min, roughly ₩20,000.'),
              ('Haeundae', 'Limousine 1: about 1 h 40 min to Haeundae Beach, ₩9,500. Light rail + Line 2: about 70 min, from ₩1,600, with a long change at Sasang. Taxi: about 25–40 min, roughly ₩33,000–40,000.'),
              ('Busan Station · Nampo', 'No limousine goes here. Light rail + metro: about 55–65 min. Taxi: about 20–30 min, roughly ₩20,000–25,000.'),
              ('Three of you going to Haeundae', 'Three limousine tickets cost ₩28,500. One taxi costs roughly ₩33,000–40,000 and gets you there about an hour sooner.'),
              ('Take a taxi or pickup when', 'You land after 21:30, you have more than two bags each (limousines allow two bags, 30 kg in total), or you are tired. From 23:00 taxis add 20%, and 30% from 00:00 to 02:00.')]),
            ('Light rail + metro', [
              ('Cheapest', 'Take the Busan–Gimhae Light Rail from the airport station and change to Metro Line 2 at Sasang or Line 3 at Daejeo. The base fare from the airport is ₩1,600.'),
              ('Best for Seomyeon', 'One change gets you to Seomyeon. Haeundae takes more changes, and Sasang Station has long walks and stairs with a big suitcase.')]),
            ('Airport limousine buses', [
              ('Limousine 2: Seomyeon · Bujeon', '₩6,000, about 50 minutes. Stops at Jurye Station, Dong-Eui University Station, Seomyeon Station (Lotte Department Store), Bujeon Market and Bujeon Station. From the airport 07:20 to 21:30, every 60–80 minutes, so check the next departure first.'),
              ('Limousine 1: Haeundae · Gijang', '₩9,500. It stops at Shinsegae Centum City and BEXCO first, so Haeundae Beach is about 1 h 40 min from the airport. Also Hanwha Resort and Jangsan Station. From the airport 07:10 to 21:40.'),
              ('Paying', 'No cash. Pay by card or transport card if seats are left, buy at the kiosk on the airport 1st floor by Gate 4, or book in the Bustago app. Two bags per person, 30 kg in total.')]),
            ('Bags', [
              ('Send your suitcase to the hotel', 'Zim Carry at the airport (domestic terminal 2nd floor, international terminal 3rd floor) stores bags and delivers them. Tel 1544-8215.')])]),
    'zh-TW': dict(
      title='金海機場到釜山市區（2026）：輕軌、機場巴士、計程車到海雲台・西面・釜山站比較｜Wherebusan',
      desc='金海機場（PUS）到西面、海雲台、釜山站的時間與花費：輕軌 1,600 韓元起、機場巴士 6,000~9,500 韓元（到海雲台約 1 小時 40 分）、計程車約 2~4 萬韓元。',
      h1='金海機場到市區',
      lead='先說結論：住西面搭輕軌。住海雲台，時間充裕就搭機場巴士 1 號（約 1 小時 40 分、9,500 韓元），趕時間就搭計程車（約 30 分、約 33,000~40,000 韓元）。',
      secs=[('依住宿地點選', [
              ('西面', '輕軌 + 2 號線：約 40 分，1,600 韓元起。機場巴士 2 號：約 50 分、6,000 韓元，但每 60~80 分鐘才一班。計程車：約 20~30 分，約 20,000 韓元。'),
              ('海雲台', '機場巴士 1 號：到海雲台海水浴場約 1 小時 40 分、9,500 韓元。輕軌 + 2 號線：約 70 分，1,600 韓元起，沙上站轉乘要走很遠。計程車：約 25~40 分，約 33,000~40,000 韓元。'),
              ('釜山站・南浦', '沒有機場巴士。輕軌 + 地鐵：約 55~65 分。計程車：約 20~30 分，約 20,000~25,000 韓元。'),
              ('三個人去海雲台', '機場巴士三張票 28,500 韓元。計程車一台約 33,000~40,000 韓元，大約早一個小時到。'),
              ('這些情況搭計程車或包車', '21:30 以後才落地、每人超過兩件行李（機場巴士每人限兩件、合計 30 公斤），或是很累的時候。23:00 起計程車加成 20%，00:00~02:00 加成 30%。')]),
            ('輕軌 + 地鐵', [
              ('最便宜', '在機場站搭釜山金海輕軌，到沙上站轉地鐵 2 號線，或到大渚站轉 3 號線。從機場出發的基本票價 1,600 韓元。'),
              ('最適合西面', '轉一次車就到西面。去海雲台要轉比較多次，而且沙上站轉乘要走很遠、有樓梯，拖大行李箱很辛苦。')]),
            ('機場巴士', [
              ('2 號：西面・釜田', '6,000 韓元，約 50 分鐘。停靠周禮站、東義大站、西面站（樂天百貨）、釜田市場、釜田站。機場發車 07:20~21:30，每 60~80 分鐘一班，先確認下一班時間。'),
              ('1 號：海雲台・機張', '9,500 韓元。先停新世界 Centum City 和 BEXCO，所以從機場到海雲台海水浴場約 1 小時 40 分。也停韓華度假村、萇山站。機場發車 07:10~21:40。'),
              ('付款', '不收現金。有空位時可刷信用卡或交通卡，也可以在機場 1 樓 4 號門旁的售票機購買，或用 Bustago App 預約。每人限兩件行李，合計 30 公斤。')]),
            ('行李', [
              ('行李直送飯店', '機場的 Zim Carry（國內線航廈 2 樓、國際線航廈 3 樓）可以寄放也可以配送。電話 1544-8215。')])]),
    'ja': dict(
      title='金海空港から釜山市内へ（2026）：軽電鉄・リムジン・タクシーを海雲台・西面・釜山駅で比較｜Wherebusan',
      desc='金海空港（PUS）から西面・海雲台・釜山駅までの時間と費用：軽電鉄 1,600ウォンから、リムジン 6,000〜9,500ウォン（海雲台まで約1時間40分）、タクシー約2〜4万ウォン。',
      h1='金海空港から市内へ',
      lead='結論：西面泊なら軽電鉄。海雲台泊は、時間があればリムジン1番（約1時間40分、9,500ウォン）、急ぐならタクシー（約30分、約33,000〜40,000ウォン）。',
      secs=[('泊まる場所で選ぶ', [
              ('西面', '軽電鉄＋2号線：約40分、1,600ウォンから。リムジン2番：約50分、6,000ウォン、ただし60〜80分に1本。タクシー：約20〜30分、約20,000ウォン。'),
              ('海雲台', 'リムジン1番：海雲台海水浴場まで約1時間40分、9,500ウォン。軽電鉄＋2号線：約70分、1,600ウォンから、沙上駅の乗り換えが長い。タクシー：約25〜40分、約33,000〜40,000ウォン。'),
              ('釜山駅・南浦', 'リムジンはありません。軽電鉄＋地下鉄：約55〜65分。タクシー：約20〜30分、約20,000〜25,000ウォン。'),
              ('3人で海雲台へ', 'リムジン3人分は28,500ウォン。タクシー1台は約33,000〜40,000ウォンで、1時間ほど早く着きます。'),
              ('タクシーか送迎にすべきとき', '21:30以降に着く、1人2個より荷物が多い（リムジンは1人2個・合計30kgまで）、疲れているとき。23:00から運賃が20%、00:00〜02:00は30%増しです。')]),
            ('軽電鉄＋地下鉄', [
              ('いちばん安い', '空港駅から釜山金海軽電鉄に乗り、沙上駅で地下鉄2号線、大渚駅で3号線に乗り換えます。空港からの基本運賃は 1,600ウォンです。'),
              ('西面ならこれ', '乗り換え1回で西面に着きます。海雲台は乗り換えが多く、沙上駅の乗り換えは歩く距離と階段が多いので大きなスーツケースだと大変です。')]),
            ('空港リムジンバス', [
              ('2番：西面・釜田', '6,000ウォン、約50分。周礼駅、東義大駅、西面駅（ロッテ百貨店）、釜田市場、釜田駅に停まります。空港発 07:20〜21:30、60〜80分に1本なので次の便を先に確認を。'),
              ('1番：海雲台・機張', '9,500ウォン。先に新世界センタムシティとBEXCOに停まるため、空港から海雲台海水浴場まで約1時間40分。ハンファリゾート、萇山駅にも停まります。空港発 07:10〜21:40。'),
              ('支払い', '現金は使えません。空席があればカードか交通カードで払えるほか、空港1階4番ゲート横のキオスクで買うか、Bustago アプリで予約できます。荷物は1人2個、合計30kgまで。')]),
            ('荷物', [
              ('スーツケースをホテルへ送る', '空港の Zim Carry（国内線ターミナル2階、国際線ターミナル3階）で預かり・配送ができます。電話 1544-8215。')])]),
    'ko': dict(
      title='김해공항에서 부산 시내 가는 법 (2026): 해운대·서면·부산역 경전철 vs 리무진 vs 택시 비교 | Wherebusan',
      desc='김해공항(PUS)에서 서면·해운대·부산역까지 시간과 비용: 경전철 1,600원부터, 공항리무진 6,000~9,500원(해운대 약 1시간 40분), 택시 약 2~4만 원.',
      h1='김해공항에서 시내로',
      lead='결론부터: 서면이면 경전철. 해운대는 시간 여유가 있으면 공항리무진 1번(약 1시간 40분, 9,500원), 급하면 택시(약 30분, 약 33,000~40,000원).',
      secs=[('숙소 위치로 고르기', [
              ('서면', '경전철 + 2호선: 약 40분, 1,600원부터. 리무진 2번: 약 50분, 6,000원인데 60~80분에 한 대예요. 택시: 약 20~30분, 약 20,000원.'),
              ('해운대', '리무진 1번: 해운대해수욕장까지 약 1시간 40분, 9,500원. 경전철 + 2호선: 약 70분, 1,600원부터, 사상역 환승이 길어요. 택시: 약 25~40분, 약 33,000~40,000원.'),
              ('부산역·남포', '리무진이 없어요. 경전철 + 지하철: 약 55~65분. 택시: 약 20~30분, 약 20,000~25,000원.'),
              ('셋이서 해운대 가면', '리무진 3명은 28,500원. 택시 한 대는 약 33,000~40,000원이고 한 시간쯤 빨리 도착해요.'),
              ('택시나 픽업이 나은 경우', '21:30 이후 도착, 1인당 짐 2개 초과(리무진은 1인 2개·합계 30kg까지), 피곤할 때. 23시부터 택시 20%, 0~2시는 30% 할증이에요.')]),
            ('경전철 + 지하철', [
              ('제일 싸요', '공항역에서 부산김해경전철을 타고 사상역에서 2호선, 대저역에서 3호선으로 갈아타요. 공항 출발 기본요금은 1,600원이에요.'),
              ('서면이면 이거', '한 번만 갈아타면 서면이에요. 해운대는 환승이 많고, 사상역 환승은 걷는 거리와 계단이 많아 큰 캐리어로는 힘들어요.')]),
            ('공항리무진', [
              ('2번: 서면·부전', '6,000원, 약 50분. 주례역, 동의대역, 서면역(롯데백화점), 부전시장, 부전역 정차. 공항 출발 07:20~21:30, 60~80분 간격이라 다음 차 시간부터 확인하세요.'),
              ('1번: 해운대·기장', '9,500원. 센텀시티·벡스코를 먼저 들러서 공항에서 해운대해수욕장까지 약 1시간 40분 걸려요. 한화리조트, 장산역도 정차. 공항 출발 07:10~21:40.'),
              ('결제', '현금은 안 돼요. 빈자리가 있으면 카드나 교통카드로 내거나, 공항 1층 4번 게이트 옆 키오스크에서 사거나, 버스타고 앱으로 예약해요. 짐은 1인 2개, 합계 30kg까지예요.')]),
            ('짐', [
              ('캐리어는 호텔로 보내기', '공항 짐캐리(국내선 청사 2층, 국제선 청사 3층)에서 보관·배송을 해요. 1544-8215.')])])}},
]

NAMES = {  # short link labels for the hub list
  'transit-card': {'en': 'Metro tickets & transport cards', 'zh-TW': '地鐵車票與交通卡', 'ja': '地下鉄のきっぷと交通カード', 'ko': '지하철 승차권·교통카드'},
  'taxi': {'en': 'Taxis: k.ride, Kakao T, paying by card', 'zh-TW': '計程車：k.ride、Kakao T、刷卡', 'ja': 'タクシー：k.ride・Kakao T・カード払い', 'ko': '택시: k.ride·카카오T·카드 결제'},
  'luggage-storage': {'en': 'Luggage storage & lockers', 'zh-TW': '寄放行李與置物櫃', 'ja': '荷物預け・コインロッカー', 'ko': '짐보관·물품보관함'},
  'paying-by-card': {'en': 'Paying with a foreign card or Apple Pay', 'zh-TW': '海外信用卡・Apple Pay 付款', 'ja': '海外カード・Apple Pay で払う', 'ko': '해외카드·애플페이 결제'},
  'gimhae-airport-to-city': {'en': 'Gimhae Airport to the city', 'zh-TW': '金海機場到市區', 'ja': '金海空港から市内へ', 'ko': '김해공항에서 시내 가는 법'},
  'restaurant-reservation': {'en': 'Restaurant bookings without a Korean number', 'zh-TW': '沒有韓國門號也能訂餐廳', 'ja': '韓国の番号なしでお店を予約', 'ko': '한국 번호 없이 맛집 예약'},
}
PASS = {'en': ('Visit Busan Pass', 'Transport and attractions in one pass, sold on Klook.'),
        'zh-TW': ('Visit Busan Pass', '交通加景點的通票，可在 KKday 購買。'),
        'ja': ('Visit Busan Pass', '交通と観光地がセットのパス。Klook で買えます。'),
        'ko': ('비짓부산패스', '교통과 관광지를 묶은 패스. Klook에서 살 수 있어요.')}
NEAR = {'en': 'Toilets near {a}', 'zh-TW': '{a}附近的廁所', 'ja': '{a}周辺のトイレ', 'ko': '{a} 근처 화장실'}

AFFS = {
  'transfer': ('https://klook.tpx.lt/H1Y0fSYj', {
     'en': ('Private airport transfer (Klook)', 'A driver meets you at arrivals and takes you to your hotel. Easiest with big bags or a late flight.'),
     'zh-TW': ('機場包車接送（Klook）', '司機在入境大廳接你，直接送到飯店。行李多或深夜抵達時最方便。'),
     'ja': ('空港送迎（Klook）', 'ドライバーが到着ロビーで出迎え、ホテルまで送ってくれます。荷物が多いときや遅い便に便利です。'),
     'ko': ('공항 픽업 (Klook)', '기사가 입국장에서 기다렸다가 호텔까지 데려다줘요. 짐이 많거나 늦은 비행기일 때 편해요.')}),
  'storage': ('https://radicalstorage.tpx.lt/nn2f1WvT', {
     'en': ('Book a storage spot online (Radical Storage)', 'Shops and hotels around Busan that keep bags by the day. Book ahead when lockers are full.'),
     'zh-TW': ('線上預約寄放點（Radical Storage）', '釜山各地按天寄放行李的商店與飯店。置物櫃滿了可以先預約。'),
     'ja': ('預け先をネットで予約（Radical Storage）', '釜山各地のお店やホテルで1日単位で荷物を預かってくれます。ロッカーが満杯のときに。'),
     'ko': ('보관 장소 온라인 예약 (Radical Storage)', '부산 곳곳의 가게·호텔이 하루 단위로 짐을 맡아줘요. 보관함이 꽉 찼을 때 미리 예약하세요.')}),
  'esim': ('https://airalo.tpx.lt/AEWnvfuB', {
     'en': ('Unlimited data before you land (Airalo eSIM)', 'Taxi apps, maps and translation need data. A South Korea eSIM installs on your phone before you fly.'),
     'zh-TW': ('落地前先準備吃到飽網路（Airalo eSIM）', '叫車 App、地圖、翻譯都需要網路。韓國 eSIM 可以出發前先裝好。'),
     'ja': ('着く前に無制限データを（Airalo eSIM）', 'タクシーアプリ・地図・翻訳にはデータが必要です。韓国用 eSIM は出発前にスマホに入れておけます。'),
     'ko': ('도착 전에 무제한 데이터 (Airalo eSIM)', '택시 앱·지도·번역은 데이터가 필요해요. 한국 eSIM은 출국 전에 폰에 깔아둘 수 있어요.')}),
  'yesim': ('https://yesim.tpx.lt/X3bNYSlq', {
     'en': ('Data by the GB (Yesim eSIM)', 'Pay for the data you use instead of unlimited. Plans start at 1 GB, all valid for 30 days.'),
     'zh-TW': ('按流量買網路（Yesim eSIM）', '用多少買多少，不必買吃到飽。從 1GB 起，有效期都是 30 天。'),
     'ja': ('データ量で選ぶ（Yesim eSIM）', '無制限ではなく使う分だけ買えます。1GB から、どれも有効期間30日です。'),
     'ko': ('용량만큼 사는 데이터 (Yesim eSIM)', '무제한 대신 쓸 만큼만 사요. 1GB부터 있고 기간은 모두 30일이에요.')}),
  'hotel': ({'en': 'https://klook.tpx.lt/zdn3eHQb', 'zh-TW': 'https://klook.tpx.lt/U8weix6R', 'ja': 'https://klook.tpx.lt/oqRJd7CO', 'ko': 'https://klook.tpx.lt/CtWNDbRb'}, {
     'en': ('Find a place to stay in Busan (Klook)', 'Compare Busan hotels by price and area. Haeundae, Seomyeon and Busan Station have the most choice.'),
     'zh-TW': ('找釜山住宿（Klook）', '依價格和區域比較釜山飯店。海雲臺、西面、釜山站一帶選擇最多。'),
     'ja': ('釜山の宿を探す（Klook）', '料金とエリアで釜山のホテルを比べられます。海雲台・西面・釜山駅周辺が選択肢が多いです。'),
     'ko': ('부산 숙소 찾기 (Klook)', '가격·지역별로 부산 호텔을 비교해요. 해운대·서면·부산역 근처가 선택지가 제일 많아요.')}),
}

ORDER = {'ko': ['gimhae-airport-to-city', 'gimhae-late-arrival', 'visit-busan-pass', 'gyeongju-day-trip', 'busan-esim', 'transit-card', 'luggage-storage', 'paying-by-card', 'taxi', 'restaurant-reservation'],
         'zh-TW': ['visit-busan-pass', 'gyeongju-day-trip', 'transit-card', 'busan-esim', 'paying-by-card', 'taxi', 'gimhae-airport-to-city', 'gimhae-late-arrival', 'luggage-storage', 'restaurant-reservation'],
         'ja': ['gimhae-late-arrival', 'restaurant-reservation', 'visit-busan-pass', 'transit-card', 'busan-esim', 'gyeongju-day-trip', 'paying-by-card', 'gimhae-airport-to-city', 'luggage-storage', 'taxi'],
         'en': ['gimhae-airport-to-city', 'gyeongju-day-trip', 'gimhae-late-arrival', 'busan-esim', 'visit-busan-pass', 'luggage-storage', 'paying-by-card', 'taxi', 'transit-card', 'restaurant-reservation']}
SEE_H = {'en': 'Related guides', 'zh-TW': '相關攻略', 'ja': '関連ガイド', 'ko': '같이 보면 좋은 가이드'}

import guides_buy as _gb  # noqa: E402  buying-decision guides live in their own file
GUIDES += _gb.GUIDES
NAMES.update(_gb.NAMES)
import guides_trip as _gt  # noqa: E402  day trips
GUIDES += _gt.GUIDES
NAMES.update(_gt.NAMES)
AFFS.update(_gt.AFFS)
import guides_late as _gl  # noqa: E402  late arrival
GUIDES += _gl.GUIDES
NAMES.update(_gl.NAMES)
for _g in GUIDES:  # link the existing guides to the new ones
    if _g['slug'] == 'gimhae-airport-to-city':
        _g.setdefault('see', []).append('busan-esim')
        _g['see'].append('gimhae-late-arrival')
    if _g['slug'] == 'transit-card':
        _g.setdefault('see', []).append('visit-busan-pass')
# Denser cross-links between guides (#15): each pair below links both ways where it helps a reader.
SEE_MORE = {'gyeongju-day-trip': ['visit-busan-pass'], 'visit-busan-pass': ['gyeongju-day-trip'],
            'gimhae-late-arrival': ['busan-esim'], 'busan-esim': ['gimhae-late-arrival'],
            'taxi': ['gimhae-late-arrival'], 'luggage-storage': ['gyeongju-day-trip'],
            'paying-by-card': ['gimhae-late-arrival']}
for _g in GUIDES:
    for _s in SEE_MORE.get(_g['slug'], []):
        if _s not in _g.setdefault('see', []):
            _g['see'].append(_s)
# Guides shown on each area page right under the toilet list (#15). Picked by what the guide covers there.
AREA_GUIDES = {
  'haeundae': ['visit-busan-pass', 'taxi', 'busan-esim'],
  'gwangalli': ['taxi', 'transit-card'],
  'seomyeon': ['transit-card', 'restaurant-reservation', 'paying-by-card'],
  'busan-station': ['gyeongju-day-trip', 'luggage-storage', 'transit-card'],
  'nampo': ['visit-busan-pass', 'paying-by-card'],
  'jagalchi': ['paying-by-card', 'restaurant-reservation'],
  'gamcheon': ['taxi', 'transit-card'],
  'huinnyeoul': ['taxi', 'transit-card'],
  'songdo': ['visit-busan-pass', 'transit-card'],
  'taejongdae': ['taxi', 'transit-card'],
  'centum': ['paying-by-card', 'transit-card'],
  'songjeong': ['taxi', 'transit-card'],
  'haedong-yonggungsa': ['visit-busan-pass', 'taxi'],
  'gimhae-airport': ['gimhae-airport-to-city', 'gimhae-late-arrival', 'busan-esim'],
}
