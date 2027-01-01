"""Practical guide pages (checked 2026-12-11). One entry per page, four languages each.

Sources are listed on each page. Only facts found in those sources are stated.
"""

S_METRO = ('Busan City: card payments at Busan Metro ticket machines (2026-11-18)', 'https://www.busan.go.kr/eng/bsnews01/1764153')
S_CASHLESS = ('Busan Seo-gu: cashless city buses from 2027-01-01, 146 routes except 2000 (posted 2026-12-21, checked 2026-12-30)', 'https://www.bsseogu.go.kr/board/view.bsseogu?boardId=BBS_0000039&contentsSid=1&dataSid=278720&menuCd=DOM_000000103001012000&paging=ok&startPage=1')
S_PAY = ('Cities Insider: Busan payment methods (2026)', 'https://citiesinsider.com/country/south-korea/busan/payment-methods/ko')
S_KAKAO = ('Seoul Start: Kakao T in English', 'https://seoulstart.com/guides/kakao-t-guide')
S_KRIDE = ('Korea Times: Kakao Mobility launches k.ride for foreigners', 'https://www.koreatimes.co.kr/business/companies/20240604/kakao-mobility-unveils-taxi-hailing-app-tailored-for-foreigners-in-south-korea')
S_LUG = ('Busan City: luggage storage in Busan', 'https://www.busan.go.kr/intobusan-BTS-BOF-en/checkroom')
S_LIMO = ('Busan City: airport limousine routes and fares from 2026-01-05', 'https://www.busan.go.kr/eng/bsnews01/1714674')
S_BGL = ('Creatrip: Gimhae Airport guide 2026', 'https://creatrip.com/en/blog/1435')
S_TAXI = ('Busan Taxi Association: fares (base ₩4,800, night 20–30%)', 'https://www.bstaxi.co.kr/index.php?mid=fee')
S_LIMO_KO = ('Busan City: airport limousine timetable, stops and fares (from 2026-01-05)', 'https://www.busan.go.kr/depart/khairportlm')
S_HUM = ('Busan Transportation Corp.: light rail ↔ metro transfer fares (after 2025-09-19)', 'https://data.humetro.busan.kr/homepage/default/page/subLocation.do?menu_no=100101050301')
S_CHILD = ('Busan City: free transit for children 6–12 (foreigners included)', 'https://www.busan.go.kr/depart/childtransport')
S_VENTI = ('Kakao Mobility FAQ: Venti/Black reservation areas', 'https://service.kakaomobility.com/cs/faqs/content/?category=182')
S_R2R_HAE = ('Rome2rio estimate: airport → Haeundae (taxi)', 'https://www.rome2rio.com/s/Gimhae-Airport-Int-l-Terminal/Haeundae-Beach-Station')
S_R2R_GWA = ('Rome2rio estimate: airport → Gwangalli (taxi, rail)', 'https://www.rome2rio.com/s/Gimhae-Airport-Int-l-Terminal/Gwangalli-Beach')
S_R2R_SEO = ('Rome2rio estimate: airport → Seomyeon (taxi)', 'https://www.rome2rio.com/s/Gimhae-Airport-Int-l-Terminal/Seomyeon-Station')
S_R2R_BUS = ('Rome2rio estimate: airport → Busan Station (taxi, rail)', 'https://www.rome2rio.com/s/Gimhae-Airport-Int-l-Terminal/Busan-Station')
S_CRT_AP = ('Creatrip estimate: taxi to Nampo (2026-07)', 'https://creatrip.com/en/news/852')
S_UBER = ('Uber: a taxi usually holds 2–3 suitcases', 'https://www.uber.com/global/en/r/airports/pus/taxi')
S_RDT = ('r/KoreaTravelHelp: three large suitcases may not fit a normal taxi', 'https://www.reddit.com/r/KoreaTravelHelp/comments/1j5liwr/getting_from_busan_to_incheon')
S_CT = ('VisitKorea: CATCHTABLE GLOBAL', 'https://english.visitkorea.or.kr/svc/contents/contentsView.do?vcontsId=1590988')
S_CT_IOS = ('App Store: CATCHTABLE: Book Restaurants (WAD corp), checked 2026-12-24', 'https://apps.apple.com/app/id1639046576')
S_RAD = ('Radical Storage: Busan storage spots, from ₩5,100 per bag per day (checked 2026-12-24)', 'https://radicalstorage.com/storage-list/busan')
URL_CT_IOS = 'https://apps.apple.com/app/id1639046576'
URL_CT_AND = 'https://play.google.com/store/apps/details?id=kr.co.catchtable.global.catchtable_global'  # Play link as given by VisitKorea

LINK = {'en': 'Guides for getting around Busan', 'zh-TW': '釜山旅遊實用攻略', 'ja': '釜山旅行お役立ちガイド', 'ko': '부산 여행 실용 가이드'}
UPD = {'en': 'Checked December 2026. Rules and prices change, so check the sign on site.',
       'zh-TW': '2026 年 12 月確認。規定與價格可能變動，請以現場標示為準。',
       'ja': '2026年12月に確認。ルールや料金は変わることがあるので、現地の表示も確認してください。',
       'ko': '2026년 12월 확인. 규정과 요금은 바뀔 수 있으니 현장 안내도 확인하세요.'}
SRC = {'en': 'Sources', 'zh-TW': '資料來源', 'ja': '出典', 'ko': '출처'}

GUIDES = [
  # ------------------------------------------------------------------ transit card
  {'slug': 'transit-card', 'area': 'seomyeon', 'src': [S_METRO, S_CASHLESS, S_PAY], 'pass': True, 'tx': {
    'en': dict(
      title='Busan metro tickets and transport cards for tourists (2027): cashless buses, card payment, T-money, WOWPASS — Wherebusan',
      desc='From January 1, 2027 Busan city buses take no cash: top up T-money, Cashbee or WOWPASS first. Metro single tickets take Visa, Mastercard, JCB and Apple Pay.',
      h1='Busan metro tickets and transport cards',
      lead='Short answer: for a few metro rides, buy single tickets with your foreign card. If you will also take buses, get a T-money or WOWPASS card.',
      secs=[('Single tickets', [
              ('Pay by card at the machine', 'Since October 21, 2026, ticket machines in Busan Metro stations accept credit cards for single rides: Visa, Mastercard and JCB cards issued abroad, plus Apple Pay, WeChat Pay and Alipay.'),
              ('Not everywhere yet', 'The Line 1 section between Dongmae and Dadaepo Beach and trips across Line 4 are not included yet. Busan Metro plans to add them from December once the payment modules are installed.')]),
            ('Transport cards', [
              ('T-money, Cashbee, ezL', 'T-money works nationwide, and Cashbee and ezL are common in Busan. Buy a physical card and top it up with cash.'),
              ('iPhone users', 'Mobile T-money needs a Korean bank account on iPhone, so most tourists use a physical card.'),
              ('Tourist cards', 'WOWPASS costs ₩5,000 to issue. NAMANE costs ₩7,000 and can carry your photo.'),
              ('Buses', 'From January 1, 2027, Busan city buses on 146 routes (all except route 2000) no longer take cash, so top up a transport card before you board. Without a card you can still get on: the driver gives you a fare payment notice.'),
              ('Visiting attractions too?', 'The Visit Busan Pass physical card also works as a top-up transport card (fares extra). Check in the [[visit-busan-pass#calc|pass calculator]] whether it pays off for your plan.')])]),
    'zh-TW': dict(
      title='釜山地鐵車票與交通卡攻略（2027）：公車不收現金、刷卡買票、T-money、WOWPASS｜Wherebusan',
      desc='2027 年 1 月 1 日起釜山市區公車不收現金，上車前先儲值 T-money、Cashbee 或 WOWPASS。地鐵單程票可用 Visa、Mastercard、JCB、Apple Pay 購買。',
      h1='釜山地鐵車票與交通卡',
      lead='先說結論：只搭幾次地鐵，用海外信用卡買單程票就好；如果也要搭公車，準備一張 T-money 或 WOWPASS。',
      secs=[('單程票', [
              ('售票機可以刷卡', '2026 年 10 月 21 日起，釜山地鐵各站的自動售票機可以用信用卡買單程票：海外發行的 Visa、Mastercard、JCB，以及 Apple Pay、微信支付、支付寶。'),
              ('還有部分區間不行', '1 號線東梅站到多大浦海水浴場站區間，以及 4 號線暫時不適用，預計 12 月完成支付模組安裝後開通。')]),
            ('交通卡', [
              ('T-money、Cashbee、ezL', 'T-money 全國通用，Cashbee 和 ezL 在釜山也很常見。購買實體卡後用現金儲值。'),
              ('iPhone 使用者', 'iPhone 的行動 T-money 需要韓國銀行帳戶，所以大多數旅客用實體卡。'),
              ('觀光客專用卡', 'WOWPASS 發卡費 5,000 韓元；NAMANE 7,000 韓元，可以印上自己的照片。'),
              ('公車', '2027 年 1 月 1 日起，釜山市區公車 146 條路線（2000 路除外）不再收現金，上車前請先把交通卡儲值好。沒有卡也能先上車，司機會給你一張車資繳納說明。'),
              ('也要去景點？', 'Visit Busan Pass 的實體卡也能當儲值交通卡用（車資另付）。用[[visit-busan-pass#calc|通票計算機]]算算你的行程划不划算。')])]),
    'ja': dict(
      title='釜山地下鉄のきっぷと交通カード（2027）：バスは現金不可、カードで買う方法、T-money、WOWPASS｜Wherebusan',
      desc='2027年1月1日から釜山の市内バスは現金が使えません。乗る前に T-money・Cashbee・WOWPASS をチャージ。地下鉄の1回券は Visa・Mastercard・JCB・Apple Pay で買えます。',
      h1='釜山地下鉄のきっぷと交通カード',
      lead='結論：地下鉄に数回乗るだけなら、海外カードで1回券を買えばOK。バスにも乗るなら T-money か WOWPASS を用意しましょう。',
      secs=[('1回券', [
              ('券売機でカード払い', '2026年10月21日から、釜山地下鉄の券売機で1回券をクレジットカードで買えるようになりました。海外発行の Visa・Mastercard・JCB と、Apple Pay・WeChat Pay・Alipay が使えます。'),
              ('まだ使えない区間', '1号線の東梅〜多大浦海水浴場の区間と4号線はまだ対象外です。決済機器の設置が終わる12月から対応予定です。')]),
            ('交通カード', [
              ('T-money・Cashbee・ezL', 'T-money は全国で使え、釜山では Cashbee と ezL もよく見かけます。実物のカードを買って現金でチャージします。'),
              ('iPhone の人', 'iPhone のモバイル T-money は韓国の銀行口座が必要なので、旅行者はほとんど実物カードを使います。'),
              ('旅行者向けカード', 'WOWPASS は発行費 5,000ウォン、NAMANE は 7,000ウォンで自分の写真を入れられます。'),
              ('バス', '2027年1月1日から、釜山の市内バス146路線（2000番を除く）で現金が使えなくなります。乗る前に交通カードをチャージしておきましょう。カードがなくても先に乗れて、運転手から運賃納付の案内書を受け取れます。'),
              ('観光施設にも行く？', 'ビジット釜山パスの実物カードはチャージ式の交通カードとしても使えます（運賃は別）。[[visit-busan-pass#calc|パスの計算機]]で予定に合うか確かめましょう。')])]),
    'ko': dict(
      title='부산 지하철 승차권·교통카드 외국인 안내 (2027): 현금 없는 버스, 카드 결제, 티머니, WOWPASS | Wherebusan',
      desc='2027년 1월 1일부터 부산 시내버스는 현금을 안 받아요. 타기 전에 티머니·캐시비·WOWPASS를 충전하세요. 지하철 1회권은 해외 Visa·Mastercard·JCB·애플페이로 살 수 있어요.',
      h1='부산 지하철 승차권과 교통카드',
      lead='결론부터: 지하철 몇 번만 탈 거면 해외카드로 1회권을 사면 돼요. 버스도 탈 거면 티머니나 WOWPASS를 준비하세요.',
      secs=[('1회권', [
              ('발매기에서 카드 결제', '2026년 10월 21일부터 부산 지하철 역 발매기에서 1회권을 신용카드로 살 수 있어요. 해외 발급 Visa·Mastercard·JCB, 애플페이·위챗페이·알리페이가 돼요.'),
              ('아직 안 되는 구간', '1호선 동매~다대포해수욕장 구간과 4호선은 아직 제외예요. 결제 모듈 설치가 끝나는 12월부터 될 예정이에요.')]),
            ('교통카드', [
              ('티머니·캐시비·이즐', '티머니는 전국에서 쓰고, 부산에선 캐시비·이즐도 흔해요. 실물 카드를 사서 현금으로 충전해요.'),
              ('아이폰 사용자', '아이폰 모바일 티머니는 한국 은행 계좌가 있어야 해서 관광객은 대부분 실물 카드를 써요.'),
              ('관광객용 카드', 'WOWPASS 발급비 5,000원, NAMANE 7,000원(카드에 사진 넣기 가능).'),
              ('버스', '2027년 1월 1일부터 부산 시내버스 146개 노선(2000번 제외)은 현금을 받지 않아요. 타기 전에 교통카드를 충전해 두세요. 카드가 없어도 먼저 탈 수 있고, 기사에게 요금 납부 안내서를 받아요.'),
              ('관광지도 갈 거면', '외국인 여행객용 비짓부산패스는 실물 카드를 충전식 교통카드로도 쓸 수 있어요(교통비 별도). [[visit-busan-pass#calc|패스 본전 계산기]]로 내 일정에 이득인지 확인해 보세요.')])])}},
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
  {'slug': 'luggage-storage', 'area': 'busan-station', 'mod': '2026-12-27', 'src': [S_LUG, S_RAD], 'aff': ['storage', 'hotel'], 'tx': {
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
  {'slug': 'restaurant-reservation', 'area': 'seomyeon', 'mod': '2026-12-24', 'src': [S_CT, S_CT_IOS],
   # Official app store links (not affiliate). Which app: the global one, not the Korean-only listing 캐치테이블 (id1485193566).
   'ext': [(URL_CT_IOS, {'en': ('Get CATCHTABLE GLOBAL (App Store)', 'iPhone: "CATCHTABLE: Book Restaurants" by WAD corp. Not the Korean app called 캐치테이블.'),
                         'zh-TW': ('下載 CATCHTABLE GLOBAL（App Store）', 'iPhone：WAD corp 的「CATCHTABLE: Book Restaurants」。不是名為「캐치테이블」的韓文版 App。'),
                         'ja': ('CATCHTABLE GLOBAL を入れる（App Store）', 'iPhone：WAD corp の「CATCHTABLE: Book Restaurants」。「캐치테이블」という韓国語版アプリとは別です。'),
                         'ko': ('캐치테이블 글로벌 받기 (App Store)', '아이폰: WAD corp의 "CATCHTABLE: Book Restaurants". 한국어 앱 "캐치테이블"과는 다른 앱이에요.')}),
           (URL_CT_AND, {'en': ('Get CATCHTABLE GLOBAL (Google Play)', 'Android: the global app, as linked by VisitKorea.'),
                         'zh-TW': ('下載 CATCHTABLE GLOBAL（Google Play）', 'Android：韓國觀光公社 VisitKorea 介紹的國際版 App。'),
                         'ja': ('CATCHTABLE GLOBAL を入れる（Google Play）', 'Android：VisitKorea が案内しているグローバル版アプリ。'),
                         'ko': ('캐치테이블 글로벌 받기 (Google Play)', '안드로이드: VisitKorea가 안내하는 글로벌 앱이에요.')})],
   'tx': {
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
  {'slug': 'gimhae-airport-to-city', 'area': 'gimhae-airport', 'mod': '2026-12-20', 'src': [S_LIMO_KO, S_LIMO, S_HUM, S_CHILD, S_TAXI, S_VENTI, S_R2R_HAE, S_R2R_GWA, S_R2R_SEO, S_R2R_BUS, S_CRT_AP, S_UBER, S_RDT, S_BGL, S_LUG], 'aff': ['esim', 'yesim', 'hotel'], 'aff_at': {2: ['transfer']},
   'upd': {'en': 'Checked 2026-12-18. Official: limousine timetable, stops, fares and bag rules (Busan City), rail and transfer fares (Busan Transportation Corp.), free child fares (Busan City), taxi tariff (Busan Taxi Association). Prices and times marked "about" are estimates.',
           'zh-TW': '2026-12-18 確認。官方資料：機場巴士時刻、站點、票價、行李規定（釜山市），鐵路與轉乘票價（釜山交通公社），兒童免費（釜山市），計程車費率（釜山計程車協會）。標「約」的價格與時間是估計。',
           'ja': '2026-12-18 確認。公式：リムジンの時刻・停留所・運賃・荷物（釜山市）、鉄道と乗り換え運賃（釜山交通公社）、子ども無料（釜山市）、タクシー運賃（釜山タクシー協会）。「約」は目安です。',
           'ko': '2026-12-18 확인. 공식: 리무진 시간표·정류장·요금·짐(부산시), 철도·환승 요금(부산교통공사), 어린이 무료(부산시), 택시 요금(부산택시조합). "약"이 붙은 값은 추정치예요.'}, 'tx': {
    'en': dict(
      title='Gimhae Airport to Busan (2026): light rail vs limousine vs taxi to Haeundae, Gwangalli, Seomyeon, Nampo — Wherebusan',
      desc='Time and cost from Gimhae Airport (PUS) to Seomyeon, Haeundae and Busan Station: light rail ₩1,600–1,800, limousine ₩6,000–9,500, taxi about ₩18,000–40,000 per car.',
      h1='Gimhae Airport to the city',
      lead='Short answer: Seomyeon, take the light rail (₩1,600). Haeundae, the light rail is cheapest and about as fast as the limousine; take Limousine 1 to skip the change with bags, or a taxi if 3–4 of you share.',
      secs=[('10-second pick', [
              ('Seomyeon', 'Light rail + Line 2: 1 change, about 40 min, ₩1,600. Limousine 2: no change, about 50 min, ₩6,000, but only every 60–80 min. Taxi: about 15–25 min, about ₩18,000–24,000.'),
              ('Haeundae', 'Cheapest: light rail + Line 2, 1 change, about 70 min, ₩1,800. No change with bags: Limousine 1, ₩9,500, about 1–1.5 h if the bus times suit you. Fastest for 3–4 people: taxi, about 25–40 min, about ₩33,000–40,000 for the car.'),
              ('Gwangalli', 'Light rail + Line 2 to Gwangan: 1 change, about 40 min, ₩1,800. Limousine 1 stops in Namcheon-dong (The Beach Prugio Summit), a short walk or ride from the beach, ₩9,500. Taxi: about 20–30 min, about ₩30,000–36,000.'),
              ('Busan Station · Nampo', 'No limousine. Light rail + Line 2 + Line 1: 2 changes, about 55–65 min, ₩1,800. A taxi is easier with bags, not cheaper: about 20–30 min, about ₩20,000–25,000.')]),
            ('Total cost for 1, 2 and 4 adults', [
              ('Haeundae', 'Rail ₩1,800 / ₩3,600 / ₩7,200. Limousine ₩9,500 / ₩19,000 / ₩38,000. Taxi about ₩33,000–40,000 for the car. With 4 adults the taxi costs about the same as the limousine and is faster, if your bags fit.'),
              ('Seomyeon', 'Rail ₩1,600 / ₩3,200 / ₩6,400. Limousine ₩6,000 / ₩12,000 / ₩24,000. Taxi about ₩18,000–24,000 for the car, so with 4 adults it can cost less than the limousine. Rail is still cheapest.'),
              ('Gwangalli', 'Rail ₩1,800 / ₩3,600 / ₩7,200. Limousine ₩9,500 / ₩19,000 / ₩38,000. Taxi about ₩30,000–36,000 for the car.'),
              ('Busan Station · Nampo', 'Rail ₩1,800 / ₩3,600 / ₩7,200. Taxi about ₩20,000–25,000 for the car. You pay more for the taxi; you save the two changes.'),
              ('How we counted', 'Rail fares are the official transport-card fares with the free light rail ↔ metro transfer (change within 30 minutes, same card); a single-journey ticket costs more and gets no transfer. Limousine is per person. Taxi is one car, a daytime estimate without traffic jams.')]),
            ('Bags, kids, late arrival', [
              ('Three or more big suitcases', 'A regular taxi usually takes 2–3 suitcases, and Kakao T Venti (large van) bookings are not offered in Busan (checked 2026-12-18). Four people with four big suitcases: book a van pickup ahead.'),
              ('With kids', 'Children 6–12, foreigners included, ride buses and the metro free with a transport card registered with their birth date (ask at a convenience store such as CU, GS25, 7-Eleven or emart24 whether they can register yours). Single tickets are not free. Limousine: ₩4,800 (Line 1) or ₩3,000 (Line 2); one preschooler per paying adult rides free on a lap. Taxis usually have no child seat, so ask the pickup company.'),
              ('Landing late', 'Last limousines leave the airport at 21:30 (Line 2) and 21:40 (Line 1). The light rail runs until about midnight, but the last Line 2 trains from Sasang can leave earlier, so check the last train in Naver Map or Kakao Map (you need data on arrival: [[busan-esim|eSIM: Airalo vs Yesim]]) and allow about an hour for immigration and bags. Taxis add 20% 23:00–24:00 and 02:00–04:00, and 30% 00:00–02:00. Last train by area and night taxi prices: [[gimhae-late-arrival|Landing late at Gimhae Airport]].'),
              ('Black taxis at the rank', 'Black deluxe taxis cost more than regular taxis. Take a regular one unless you want the extra space.')]),
            ('Light rail + metro', [
              ('Cheapest', 'Take the Busan–Gimhae Light Rail from the airport station and change to Metro Line 2 at Sasang or Line 3 at Daejeo. The base fare from the airport is ₩1,600.'),
              ('Best for Seomyeon', 'One change gets you to Seomyeon. Haeundae is on the same Line 2 but about 70 minutes, and Sasang Station has long walks and stairs with a big suitcase.')]),
            ('Airport limousine buses', [
              ('Limousine 2: Seomyeon · Bujeon', '₩6,000, about 50 minutes. Stops at Jurye Station, Dong-Eui University Station, Seomyeon Station (Lotte Department Store), Bujeon Market and Bujeon Station. From the airport 07:20 to 21:30, every 60–80 minutes, so check the next departure first.'),
              ('Limousine 1: Haeundae · Gijang', '₩9,500. First stop is The Beach Prugio Summit in Namcheon-dong (near Gwangalli), then Centum City, BEXCO and Haeundae Beach. Buses ending at Jangsan leave the airport 07:10–16:50, buses to Gijang 10:10–21:40. The whole line takes 90–110 min.'),
              ('Paying', 'No cash. Pay by card or transport card if seats are left, buy at the kiosk on the airport 1st floor by Gate 4, or book in the Bustago app. Two bags per person, under 30 kg in total.')]),
            ('Bags', [
              ('Send your suitcase to the hotel', 'Zim Carry at the airport (domestic terminal 2nd floor, international terminal 3rd floor) stores bags and delivers them. Tel 1544-8215.')])]),
    'zh-TW': dict(
      title='金海機場到釜山市區（2026）：輕軌、機場巴士、計程車到海雲台・廣安里・西面・南浦比較｜Wherebusan',
      desc='金海機場（PUS）到西面、海雲台、釜山站的時間與花費：輕軌 1,600~1,800 韓元、機場巴士 6,000~9,500 韓元、計程車一台約 18,000~40,000 韓元。',
      h1='金海機場到市區',
      lead='先說結論：住西面搭輕軌（1,600 韓元）。住海雲台，輕軌最便宜、時間和機場巴士差不多；帶行李不想轉車就搭機場巴士 1 號，3~4 人分攤就搭計程車。',
      secs=[('10 秒決定', [
              ('西面', '輕軌 + 2 號線：轉 1 次、約 40 分、1,600 韓元。機場巴士 2 號：不用轉、約 50 分、6,000 韓元，但每 60~80 分鐘一班。計程車：約 15~25 分，約 18,000~24,000 韓元。'),
              ('海雲台', '最便宜：輕軌 + 2 號線，轉 1 次、約 70 分、1,800 韓元。帶行李不想轉車：機場巴士 1 號，9,500 韓元，班次時間合適的話約 1~1.5 小時。3~4 人最快：計程車約 25~40 分，一台約 33,000~40,000 韓元。'),
              ('廣安里', '輕軌 + 2 號線到廣安站：轉 1 次、約 40 分、1,800 韓元。機場巴士 1 號停南川洞（The Beach Prugio Summit），走一小段或短程車到海邊，9,500 韓元。計程車：約 20~30 分，約 30,000~36,000 韓元。'),
              ('釜山站・南浦', '沒有機場巴士。輕軌 + 2 號線 + 1 號線：轉 2 次、約 55~65 分、1,800 韓元。帶行李搭計程車比較輕鬆但不會更便宜：約 20~30 分，約 20,000~25,000 韓元。')]),
            ('1、2、4 位成人總花費', [
              ('海雲台', '鐵路 1,800 / 3,600 / 7,200 韓元。機場巴士 9,500 / 19,000 / 38,000 韓元。計程車一台約 33,000~40,000 韓元。4 位成人時計程車和機場巴士差不多錢又比較快，前提是行李放得下。'),
              ('西面', '鐵路 1,600 / 3,200 / 6,400 韓元。機場巴士 6,000 / 12,000 / 24,000 韓元。計程車一台約 18,000~24,000 韓元，4 位成人時可能比機場巴士便宜，但鐵路還是最便宜。'),
              ('廣安里', '鐵路 1,800 / 3,600 / 7,200 韓元。機場巴士 9,500 / 19,000 / 38,000 韓元。計程車一台約 30,000~36,000 韓元。'),
              ('釜山站・南浦', '鐵路 1,800 / 3,600 / 7,200 韓元。計程車一台約 20,000~25,000 韓元。計程車比較貴，換來的是省掉兩次轉車。'),
              ('怎麼算的', '鐵路是官方交通卡票價，輕軌↔地鐵轉乘免費（下車後 30 分鐘內、同一張卡）；單程票比較貴也沒有轉乘優惠。機場巴士按人算。計程車是一台車、白天不塞車的估計。')]),
            ('行李、小孩、晚到', [
              ('三件以上大行李箱', '一般計程車通常放 2~3 個行李箱，而 Kakao T Venti（大型廂型車）預約在釜山不提供（2026-12-18 確認）。4 個人 4 個大行李箱，請先預約廂型車接送。'),
              ('帶小孩', '6~12 歲兒童（含外國人）用登記生日的交通卡搭公車和地鐵免費（可在 CU、GS25、7-Eleven、emart24 等便利商店詢問能否幫你登記）。單程票不免費。機場巴士：1 號 4,800 韓元、2 號 3,000 韓元；每位付費大人可帶 1 名學齡前兒童抱著免費。計程車通常沒有兒童座椅，請向接送公司要。'),
              ('晚到', '機場巴士末班 21:30（2 號）和 21:40（1 號）。輕軌開到半夜 12 點左右，但沙上站的 2 號線末班車可能更早開走，請先用 Naver Map 或 Kakao Map 查末班車（落地就要有網路：[[busan-esim|eSIM：Airalo 還是 Yesim]]），並預留約一小時入境和領行李。計程車 23:00~24:00 和 02:00~04:00 加成 20%，00:00~02:00 加成 30%。各區末班車與深夜計程車價格：[[gimhae-late-arrival|深夜抵達金海機場]]。'),
              ('排班的黑色計程車', '黑色模範計程車比一般計程車貴。除非需要大空間，搭一般的就好。')]),
            ('輕軌 + 地鐵', [
              ('最便宜', '在機場站搭釜山金海輕軌，到沙上站轉地鐵 2 號線，或到大渚站轉 3 號線。從機場出發的基本票價 1,600 韓元。'),
              ('最適合西面', '轉一次車就到西面。海雲台也在同一條 2 號線上，但要坐約 70 分鐘，而且沙上站轉乘要走很遠、有樓梯，拖大行李箱很辛苦。')]),
            ('機場巴士', [
              ('2 號：西面・釜田', '6,000 韓元，約 50 分鐘。停靠周禮站、東義大站、西面站（樂天百貨）、釜田市場、釜田站。機場發車 07:20~21:30，每 60~80 分鐘一班，先確認下一班時間。'),
              ('1 號：海雲台・機張', '9,500 韓元。第一站是南川洞 The Beach Prugio Summit（靠近廣安里），接著 Centum City、BEXCO、海雲台海水浴場。到萇山的班次機場發車 07:10~16:50，到機張的 10:10~21:40。全程 90~110 分。'),
              ('付款', '不收現金。有空位時可刷信用卡或交通卡，也可以在機場 1 樓 4 號門旁的售票機購買，或用 Bustago App 預約。每人限兩件行李，合計未滿 30 公斤。')]),
            ('行李', [
              ('行李直送飯店', '機場的 Zim Carry（國內線航廈 2 樓、國際線航廈 3 樓）可以寄放也可以配送。電話 1544-8215。')])]),
    'ja': dict(
      title='金海空港から釜山市内へ（2026）：軽電鉄・リムジン・タクシーを海雲台・広安里・西面・南浦で比較｜Wherebusan',
      desc='金海空港（PUS）から西面・海雲台・釜山駅までの時間と費用：軽電鉄 1,600〜1,800ウォン、リムジン 6,000〜9,500ウォン、タクシー1台約18,000〜40,000ウォン。',
      h1='金海空港から市内へ',
      lead='結論：西面泊なら軽電鉄（1,600ウォン）。海雲台泊は軽電鉄がいちばん安く、所要時間もリムジンと同じくらい。荷物があって乗り換えたくなければリムジン1番、3〜4人ならタクシー。',
      secs=[('10秒で決める', [
              ('西面', '軽電鉄＋2号線：乗り換え1回、約40分、1,600ウォン。リムジン2番：乗り換えなし、約50分、6,000ウォン、ただし60〜80分に1本。タクシー：約15〜25分、約18,000〜24,000ウォン。'),
              ('海雲台', 'いちばん安い：軽電鉄＋2号線、乗り換え1回、約70分、1,800ウォン。荷物があって乗り換えたくない：リムジン1番、9,500ウォン、便の時刻が合えば約1〜1.5時間。3〜4人で速さ重視：タクシー約25〜40分、1台約33,000〜40,000ウォン。'),
              ('広安里', '軽電鉄＋2号線で広安駅へ：乗り換え1回、約40分、1,800ウォン。リムジン1番は南川洞（ザ・ビーチ・プルジオ・サミット）に停まり、浜辺までは歩くか短距離の移動、9,500ウォン。タクシー：約20〜30分、約30,000〜36,000ウォン。'),
              ('釜山駅・南浦', 'リムジンはありません。軽電鉄＋2号線＋1号線：乗り換え2回、約55〜65分、1,800ウォン。荷物があればタクシーが楽ですが安くはありません：約20〜30分、約20,000〜25,000ウォン。')]),
            ('大人1人・2人・4人の合計', [
              ('海雲台', '鉄道 1,800 / 3,600 / 7,200ウォン。リムジン 9,500 / 19,000 / 38,000ウォン。タクシー1台 約33,000〜40,000ウォン。大人4人ならタクシーはリムジンとほぼ同額で速い。荷物が載れば。'),
              ('西面', '鉄道 1,600 / 3,200 / 6,400ウォン。リムジン 6,000 / 12,000 / 24,000ウォン。タクシー1台 約18,000〜24,000ウォンで、大人4人ならリムジンより安いことも。いちばん安いのは鉄道です。'),
              ('広安里', '鉄道 1,800 / 3,600 / 7,200ウォン。リムジン 9,500 / 19,000 / 38,000ウォン。タクシー1台 約30,000〜36,000ウォン。'),
              ('釜山駅・南浦', '鉄道 1,800 / 3,600 / 7,200ウォン。タクシー1台 約20,000〜25,000ウォン。タクシーは高くなる分、乗り換え2回がなくなります。'),
              ('計算方法', '鉄道は公式の交通カード運賃で、軽電鉄↔地下鉄の乗り換えは無料（降りてから30分以内・同じカード）。1回券は高く乗り換え割引もありません。リムジンは1人ずつ。タクシーは1台・昼間・渋滞なしの目安です。')]),
            ('荷物・子連れ・夜着', [
              ('大きなスーツケースが3個以上', '普通のタクシーは2〜3個ほど。Kakao T Venti（大型バン）の予約は釜山では使えません（2026-12-18確認）。4人で大きなスーツケース4個なら、バンの送迎を予約しておきましょう。'),
              ('子連れ', '6〜12歳（外国人も対象）は生年月日を登録した交通カードならバス・地下鉄が無料（CU、GS25、セブン-イレブン、emart24 などのコンビニで登録できるか確認を）。1回券は無料になりません。リムジンは1番4,800ウォン、2番3,000ウォン、大人1人につき未就学児1人までひざの上なら無料。タクシーには普通チャイルドシートがないので、送迎会社に頼みましょう。'),
              ('夜遅く着く', 'リムジンの最終は空港発21:30（2番）と21:40（1番）。軽電鉄は夜12時ごろまでですが、沙上駅の2号線最終はそれより早いことがあるので Naver Map や Kakao Map で最終を確認し（着いた時点でデータが必要：[[busan-esim|eSIM：AiraloかYesimか]]）、入国と荷物受け取りに1時間ほど見ておきましょう。タクシーは23〜24時と2〜4時が20%、0〜2時が30%増し。エリア別の終電と深夜タクシー料金は[[gimhae-late-arrival|金海空港に夜遅く着いたら]]へ。'),
              ('乗り場の黒いタクシー', '黒い模範タクシーは普通のタクシーより高めです。広さが必要でなければ普通のタクシーで十分。')]),
            ('軽電鉄＋地下鉄', [
              ('いちばん安い', '空港駅から釜山金海軽電鉄に乗り、沙上駅で地下鉄2号線、大渚駅で3号線に乗り換えます。空港からの基本運賃は 1,600ウォンです。'),
              ('西面ならこれ', '乗り換え1回で西面に着きます。海雲台も同じ2号線ですが約70分かかり、沙上駅の乗り換えは歩く距離と階段が多いので大きなスーツケースだと大変です。')]),
            ('空港リムジンバス', [
              ('2番：西面・釜田', '6,000ウォン、約50分。周礼駅、東義大駅、西面駅（ロッテ百貨店）、釜田市場、釜田駅に停まります。空港発 07:20〜21:30、60〜80分に1本なので次の便を先に確認を。'),
              ('1番：海雲台・機張', '9,500ウォン。最初の停留所は南川洞のザ・ビーチ・プルジオ・サミット（広安里の近く）、続いてセンタムシティ、BEXCO、海雲台海水浴場。萇山行きは空港発 07:10〜16:50、機張行きは 10:10〜21:40。全線 90〜110分。'),
              ('支払い', '現金は使えません。空席があればカードか交通カードで払えるほか、空港1階4番ゲート横のキオスクで買うか、Bustago アプリで予約できます。荷物は1人2個、合計30kg未満。')]),
            ('荷物', [
              ('スーツケースをホテルへ送る', '空港の Zim Carry（国内線ターミナル2階、国際線ターミナル3階）で預かり・配送ができます。電話 1544-8215。')])]),
    'ko': dict(
      title='김해공항에서 부산 시내 가는 법 (2026): 해운대·광안리·서면·남포 경전철 vs 리무진 vs 택시 비교 | Wherebusan',
      desc='김해공항(PUS)에서 서면·해운대·부산역까지 시간과 비용: 경전철 1,600~1,800원, 공항리무진 6,000~9,500원, 택시 한 대 약 18,000~40,000원.',
      h1='김해공항에서 시내로',
      lead='결론부터: 서면이면 경전철(1,600원). 해운대는 경전철이 제일 싸고 리무진과 시간도 비슷해요. 짐이 많아 환승이 싫으면 리무진 1번, 3~4명이면 택시.',
      secs=[('10초 만에 고르기', [
              ('서면', '경전철 + 2호선: 환승 1번, 약 40분, 1,600원. 리무진 2번: 환승 없음, 약 50분, 6,000원인데 60~80분에 한 대. 택시: 약 15~25분, 약 18,000~24,000원.'),
              ('해운대', '제일 싸게: 경전철 + 2호선, 환승 1번, 약 70분, 1,800원. 짐 많고 환승 싫으면: 리무진 1번, 9,500원, 시간이 맞으면 약 1~1.5시간. 3~4명이 빨리: 택시 약 25~40분, 한 대 약 33,000~40,000원.'),
              ('광안리', '경전철 + 2호선 광안역: 환승 1번, 약 40분, 1,800원. 리무진 1번은 남천동(더비치푸르지오써밋)에 서요. 해변까진 걷거나 잠깐 타면 되고 9,500원. 택시: 약 20~30분, 약 30,000~36,000원.'),
              ('부산역·남포', '리무진이 없어요. 경전철 + 2호선 + 1호선: 환승 2번, 약 55~65분, 1,800원. 짐이 있으면 택시가 편하지만 싸진 않아요: 약 20~30분, 약 20,000~25,000원.')]),
            ('성인 1명·2명·4명 총비용', [
              ('해운대', '철도 1,800 / 3,600 / 7,200원. 리무진 9,500 / 19,000 / 38,000원. 택시 한 대 약 33,000~40,000원. 성인 4명이면 택시가 리무진과 비슷한 값에 더 빨라요. 짐이 다 실린다면요.'),
              ('서면', '철도 1,600 / 3,200 / 6,400원. 리무진 6,000 / 12,000 / 24,000원. 택시 한 대 약 18,000~24,000원이라 성인 4명이면 리무진보다 쌀 수 있어요. 제일 싼 건 여전히 철도예요.'),
              ('광안리', '철도 1,800 / 3,600 / 7,200원. 리무진 9,500 / 19,000 / 38,000원. 택시 한 대 약 30,000~36,000원.'),
              ('부산역·남포', '철도 1,800 / 3,600 / 7,200원. 택시 한 대 약 20,000~25,000원. 택시는 더 비싼 대신 환승 2번이 없어져요.'),
              ('계산 기준', '철도는 공식 교통카드 요금이고 경전철↔지하철 환승은 무료예요(하차 후 30분 안, 같은 카드). 1회용 승차권은 더 비싸고 환승 할인이 없어요. 리무진은 1인 요금, 택시는 한 대 요금으로 낮·안 막힐 때 추정치예요.')]),
            ('짐·아이·늦은 도착', [
              ('큰 캐리어 3개 이상', '일반 택시는 보통 캐리어 2~3개고, 카카오T 벤티(대형 밴) 예약은 부산에서 안 돼요(2026-12-18 확인). 4명에 큰 캐리어 4개면 밴 픽업을 미리 예약하세요.'),
              ('아이와 함께', '만 6~12세는 외국인도 생년월일을 등록한 교통카드면 버스·지하철이 무료예요(CU·GS25·세븐일레븐·이마트24 같은 편의점에서 등록되는지 물어보세요). 1회용 승차권은 무료가 아니에요. 리무진은 1번 4,800원, 2번 3,000원, 어른 1명당 미취학 아동 1명은 무릎에 앉히면 무료. 택시엔 보통 카시트가 없어서 픽업 업체에 요청하세요.'),
              ('늦게 도착하면', '리무진 공항 막차는 21:30(2번), 21:40(1번). 경전철은 자정 무렵까지 다니지만 사상역 2호선 막차는 그보다 먼저 끊길 수 있어요. 네이버지도·카카오맵에서 막차를 확인하고(내리자마자 데이터가 필요해요: [[busan-esim|eSIM: Airalo vs Yesim]]), 입국·짐 찾는 데 1시간쯤 잡으세요. 택시는 23~24시와 2~4시 20%, 0~2시 30% 할증이에요. 동네별 막차와 심야 택시 요금은 [[gimhae-late-arrival|김해공항 밤늦게 도착했을 때]]를 보세요.'),
              ('승강장의 검은 택시', '검은색 모범택시는 일반 택시보다 비싸요. 넓은 차가 필요한 게 아니면 일반 택시를 타세요.')]),
            ('경전철 + 지하철', [
              ('제일 싸요', '공항역에서 부산김해경전철을 타고 사상역에서 2호선, 대저역에서 3호선으로 갈아타요. 공항 출발 기본요금은 1,600원이에요.'),
              ('서면이면 이거', '한 번만 갈아타면 서면이에요. 해운대도 같은 2호선이지만 약 70분 걸리고, 사상역 환승은 걷는 거리와 계단이 많아 큰 캐리어로는 힘들어요.')]),
            ('공항리무진', [
              ('2번: 서면·부전', '6,000원, 약 50분. 주례역, 동의대역, 서면역(롯데백화점), 부전시장, 부전역 정차. 공항 출발 07:20~21:30, 60~80분 간격이라 다음 차 시간부터 확인하세요.'),
              ('1번: 해운대·기장', '9,500원. 첫 정류장은 남천동 상수도남부사업소(더비치푸르지오써밋, 광안리 근처), 이어서 센텀시티·벡스코·해운대해수욕장. 장산행은 공항 출발 07:10~16:50, 기장행은 10:10~21:40. 전 구간 90~110분.'),
              ('결제', '현금은 안 돼요. 빈자리가 있으면 카드나 교통카드로 내거나, 공항 1층 4번 게이트 옆 키오스크에서 사거나, 버스타고 앱으로 예약해요. 짐은 1인 2개, 합계 30kg 미만이에요.')]),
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
PASS = {'en': ('Visit Busan Pass', 'Attraction pass for foreign visitors, not for Korean passport holders. Only the physical card works as a top-up transport card (fares extra); the mobile pass has no transport function. Sold on Klook.'),
        'zh-TW': ('Visit Busan Pass', '給外國旅客的景點通票，韓國護照持有人不能購買。只有實體卡可當儲值交通卡（車資另付），手機版沒有交通卡功能。可在 KKday 購買。'),
        'ja': ('Visit Busan Pass', '外国人旅行者向けの観光パス（韓国パスポート所持者は購入不可）。交通カードとして使えるのは実物カードだけ（チャージ式、運賃は別）。モバイルパスに交通機能はありません。Klook で買えます。'),
        'ko': ('비짓부산패스', '외국인 여행객용 관광 패스(한국 여권 소지자는 구매 불가). 실물 카드만 충전식 교통카드로 쓸 수 있고(교통비 별도), 모바일 패스엔 교통 기능이 없어요.')}
# Short buy row right under the pass guide's quick pick (#50): (affiliate title, text, official-site title, text). Same links as PASS/PASS_OFF.
PASS_DECIDED = {
  'en': ('Decided? Buy the Visit Busan Pass on Klook', 'Choose 24H, 48H, BIG3 or BIG5 when you buy. Not sure which? Use the calculator just below.', '', ''),
  'zh-TW': ('決定好了？在 KKday 買 Visit Busan Pass', '購買時選 24H、48H、BIG3 或 BIG5。還不確定選哪個？用下面的計算機算算看。', '', ''),
  'ja': ('決めたら：Klook でビジット釜山パスを買う', '購入時に 24H・48H・BIG3・BIG5 から選びます。迷ったらすぐ下の計算機で確認を。', '', ''),
  'ko': ('', '', '정했다면: 비짓부산패스 공식 사이트 (외국인 여행객용)', '살 때 24H·48H·BIG3·BIG5 중에서 고르세요. 한국 여권 소지자는 살 수 없어요(클룩 판매 조건). 아직 모르겠으면 바로 아래 계산기로 확인하세요.'),
}
# Pass link that is not an affiliate link (used where Klook does not sell the pass): official site.
PASS_OFF = {'en': ('Visit Busan Pass official site', 'Buy or check current terms on the official site.'), 'zh-TW': ('Visit Busan Pass 官方網站', '在官方網站購買或確認最新條款。'),
            'ja': ('Visit Busan Pass 公式サイト', '公式サイトで購入・最新の条件を確認。'), 'ko': ('비짓부산패스 공식 사이트 (외국인 여행객용)', '한국 여권 소지자는 살 수 없어요(클룩 판매 조건). 공식 사이트는 해외 발급 카드로만 결제돼요. 외국인 일행에게 안내할 때 쓰세요.')}
NEAR = {'en': 'Toilets near {a}', 'zh-TW': '{a}附近的廁所', 'ja': '{a}周辺のトイレ', 'ko': '{a} 근처 화장실'}

AFFS = {
  'transfer': ('https://klook.tpx.lt/H1Y0fSYj', {
     'en': ('Private airport transfer (Klook)', 'A driver meets you at arrivals and takes you to your hotel. Easiest with big bags or a late flight.'),
     'zh-TW': ('機場包車接送（Klook）', '司機在入境大廳接你，直接送到飯店。行李多或深夜抵達時最方便。'),
     'ja': ('空港送迎（Klook）', 'ドライバーが到着ロビーで出迎え、ホテルまで送ってくれます。荷物が多いときや遅い便に便利です。'),
     'ko': ('공항 픽업 (Klook)', '기사가 입국장에서 기다렸다가 호텔까지 데려다줘요. 짐이 많거나 늦은 비행기일 때 편해요.')}),
  # Beauty Lab Busan personal colour analysis (KKday product 610279). Facts from the product page, 2026-12-25:
  # BASIC about 40 min, colour + product advice, no makeup application; free cancellation up to 5 days before;
  # consultation in English, Mandarin or Korean (no Japanese, so the ja page shows no row). Price not shown here: KKday
  # displays it in the visitor's currency, check it on the booking page.
  # No 'ja' key: only used on the Olive Young page (gated by lang). Do not add 'beauty' to a guide's aff/aff_at list.
  'beauty': ('https://kkday.tpx.lt/cjE1eGeV', {
     'en': ('Find your colours before you shop: personal colour analysis (KKday)', 'Beauty Lab in Centum City, near Shinsegae and Olive Young. Basic takes about 40 minutes (colour and product advice, no makeup applied); free cancellation up to 5 days before. In English, Mandarin or Korean. See the price on the booking page.'),
     'zh-TW': ('買之前先做個人色彩診斷（KKday）', '位於 Centum City 的 Beauty Lab，靠近新世界百貨與 Olive Young。基本方案約 40 分鐘（色彩與產品建議，不含上妝）；5 天前可免費取消。可用中文、英文或韓文。價格請看預訂頁。'),
     'ko': ('쇼핑 전에 퍼스널컬러 진단 (KKday)', '센텀시티 Beauty Lab(신세계·올리브영 근처). 기본은 약 40분(컬러·제품 추천, 메이크업은 안 해줘요), 5일 전까지 무료 취소. 영어·중국어·한국어 상담. 가격은 예약 화면에서 확인하세요.')}),
  'storage': ('https://radicalstorage.tpx.lt/nn2f1WvT', {
     'en': ('Book a storage spot online (Radical Storage)', 'Shops and hotels around Busan that keep bags by the day. Listed from ₩5,100 per bag per day (checked 2026-12-24). The checkout total can add a protection fee, so check it and the pickup hours before you pay.'),
     'zh-TW': ('線上預約寄放點（Radical Storage）', '釜山各地按天寄放行李的商店與飯店。網站標示每件行李每天 5,100 韓元起（2026-12-24 確認）。結帳總額可能另含保障費，付款前請確認總額與取件時間。'),
     'ja': ('預け先をネットで予約（Radical Storage）', '釜山各地のお店やホテルで1日単位で荷物を預かってくれます。サイト表示は荷物1個1日5,100ウォンから（2026-12-24確認）。合計額に補償料が加わることがあるので、支払い前に合計額と受け取り時間を確認してください。'),
     'ko': ('보관 장소 온라인 예약 (Radical Storage)', '부산 곳곳의 가게·호텔이 하루 단위로 짐을 맡아줘요. 사이트 표시 가방 1개당 하루 5,100원부터(2026-12-24 확인). 결제 총액에 보호료가 붙을 수 있으니 결제 전에 총액과 찾는 시간을 확인하세요.')}),
  'esim': ('https://airalo.tpx.lt/AEWnvfuB', {
     'en': ('Data before you land (Airalo eSIM)', 'Taxi apps, maps and translation need data. Unlimited or fixed-GB South Korea plans install before you fly; check when the days start.'),
     'zh-TW': ('落地前先準備網路（Airalo eSIM）', '叫車 App、地圖、翻譯都需要網路。韓國吃到飽或流量方案都能出發前先裝好，請先確認天數何時開始算。'),
     'ja': ('着く前にデータを（Airalo eSIM）', 'タクシーアプリ・地図・翻訳にはデータが必要です。韓国の無制限・GBプランは出発前に入れておけます。日数がいつ始まるか確認を。'),
     'ko': ('도착 전에 데이터 준비 (Airalo eSIM)', '택시 앱·지도·번역은 데이터가 필요해요. 한국 무제한·용량제 모두 출국 전에 깔아둘 수 있어요. 일수가 언제 시작되는지 확인하세요.')}),
  'yesim': ('https://yesim.tpx.lt/X3bNYSlq', {
     'en': ('30-day GB or unlimited (Yesim eSIM)', 'Fixed GB plans from 1 GB, all valid 30 days, or unlimited listed at 5–10 Mbps. Check the current price at checkout.'),
     'zh-TW': ('30 天流量或吃到飽（Yesim eSIM）', '固定流量從 1GB 起、效期都是 30 天，或官方標示 5～10Mbps 的吃到飽。結帳時請確認目前價格。'),
     'ja': ('30日GBか無制限（Yesim eSIM）', 'GBプランは1GBから、どれも30日有効。公式表示5〜10Mbpsの無制限もあります。購入時に今の料金を確認してください。'),
     'ko': ('30일 용량제 또는 무제한 (Yesim eSIM)', '용량제는 1GB부터, 모두 30일. 공식 표기 5~10Mbps 무제한도 있어요. 결제할 때 현재 가격을 확인하세요.')}),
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

FAQ_H = {'en': 'Common questions', 'zh-TW': '常見問題', 'ja': 'よくある質問', 'ko': '자주 묻는 질문'}
# Question-style FAQ for the airport guide (#29). Answers reuse only numbers already on this guide or the late-arrival guide (checked 2026-12-18).
AIRPORT_FAQ = {
  'en': [
    ('What time is the last limousine from Gimhae Airport?', 'Limousine 2 (Seomyeon · Bujeon) leaves the airport at 21:30 at the latest and Limousine 1 (Haeundae · Gijang) at 21:40. After that, take the light rail and metro or a taxi.'),
    ('I land late. Until what time can I still go by train?', 'It depends on your area: be on the airport light rail platform by about 22:55 for Busan Station or Nampo, 23:15 for Haeundae or Gwangalli, and 23:35 for Seomyeon. These are our safe estimates; see [[gimhae-late-arrival|Landing late at Gimhae Airport]] for how we counted.'),
    ('How much is a taxi from Gimhae Airport to Haeundae or Seomyeon?', 'In the daytime without traffic, about ₩33,000–40,000 per car to Haeundae and about ₩18,000–24,000 to Seomyeon. At night the meter adds 20% (23:00–24:00 and 02:00–04:00) or 30% (00:00–02:00).'),
    ('I have no Korean cash. How do I get into the city?', 'The limousine takes no cash: pay by card or transport card, or buy at the kiosk by Gate 4 on the 1st floor or in the Bustago app. Taxis take cards. On the light rail, a transport card gives the official fare and the free transfer to the metro; machines at light rail stations top up T-money with won cash. Single-journey tickets also exist (higher fare, no transfer), so check at the station how to pay for one.')],
  'zh-TW': [
    ('金海機場的機場巴士末班車是幾點？', '機場巴士 2 號（西面・釜田）最晚 21:30、1 號（海雲台・機張）最晚 21:40 從機場發車。之後請搭輕軌 + 地鐵或計程車。'),
    ('晚上才到，最晚幾點還能搭鐵路？', '看你住哪一區：釜山站・南浦約 22:55、海雲台・廣安里約 23:15、西面約 23:35 前到機場輕軌月台。這是我們保守估計的時間，怎麼算的請看[[gimhae-late-arrival|深夜抵達金海機場]]。'),
    ('從金海機場搭計程車到海雲台、西面要多少錢？', '白天不塞車時一台車到海雲台約 33,000~40,000 韓元、到西面約 18,000~24,000 韓元。晚上跳表會加成 20%（23:00~24:00 和 02:00~04:00）或 30%（00:00~02:00）。'),
    ('沒有韓元現金，怎麼進市區？', '機場巴士不收現金：刷信用卡或交通卡，或在 1 樓 4 號門旁的售票機、Bustago App 購買。計程車可以刷卡。搭輕軌用交通卡是官方票價、也有免費轉乘地鐵；輕軌站的機器可以用韓元現金儲值 T-money。也有單程票（比較貴、不能轉乘），怎麼付款請在車站確認。')],
  'ja': [
    ('金海空港のリムジン最終は何時？', 'リムジン2番（西面・釜田）は空港発21:30、1番（海雲台・機張）は21:40が最終です。それ以降は軽電鉄＋地下鉄かタクシーで。'),
    ('夜遅く着いたら、何時まで電車で行ける？', 'エリアによります。空港の軽電鉄ホームに約22:55（釜山駅・南浦）、23:15（海雲台・広安里）、23:35（西面）まで。当サイトの安全側の目安で、計算方法は[[gimhae-late-arrival|金海空港に夜遅く着いたら]]にあります。'),
    ('金海空港から海雲台・西面までタクシーはいくら？', '昼間・渋滞なしで1台あたり海雲台まで約33,000〜40,000ウォン、西面まで約18,000〜24,000ウォン。夜はメーターが20%（23〜24時と2〜4時）または30%（0〜2時）増しになります。'),
    ('ウォンの現金がない。どうやって市内へ？', 'リムジンは現金不可：カードか交通カードで払うか、1階4番ゲート横のキオスクや Bustago アプリで買います。タクシーはカード払いOK。軽電鉄は交通カードなら公式運賃で地下鉄への乗り換えも無料。軽電鉄の駅の機械でウォン現金でT-moneyにチャージできます。1回券もあります（割高・乗り換えなし）が、支払い方法は駅で確認してください。')],
  'ko': [
    ('김해공항 리무진 막차는 몇 시예요?', '리무진 2번(서면·부전)은 21:30, 1번(해운대·기장)은 21:40이 공항 막차예요. 그 뒤엔 경전철+지하철이나 택시를 타세요.'),
    ('늦게 도착하면 몇 시까지 철도로 갈 수 있어요?', '동네마다 달라요. 공항 경전철 승강장에 약 22:55(부산역·남포), 23:15(해운대·광안리), 23:35(서면)까지 가세요. 넉넉하게 잡은 추정치이고, 계산 방법은 [[gimhae-late-arrival|김해공항 밤늦게 도착했을 때]]에 있어요.'),
    ('김해공항에서 해운대·서면까지 택시는 얼마예요?', '낮에 안 막히면 한 대에 해운대 약 33,000~40,000원, 서면 약 18,000~24,000원. 밤엔 미터기가 20%(23~24시·2~4시) 또는 30%(0~2시) 할증을 붙여요.'),
    ('원화 현금이 없으면 시내까지 어떻게 가요?', '리무진은 현금이 안 돼요. 카드나 교통카드로 내거나 1층 4번 게이트 옆 키오스크·버스타고 앱에서 사세요. 택시는 카드 돼요. 경전철은 교통카드로 타야 공식 요금에 지하철 환승이 무료고, 경전철역 기계에서 원화 현금으로 티머니를 충전할 수 있어요. 1회용 승차권도 있지만(더 비싸고 환승 없음) 결제 방법은 역에서 확인하세요.')],
}

import guides_buy as _gb  # noqa: E402  buying-decision guides live in their own file
GUIDES += _gb.GUIDES
NAMES.update(_gb.NAMES)
CALC_ITEMS, CALC_TX, CALC_BUY = _gb.CALC_ITEMS, _gb.CALC_TX, _gb.CALC_BUY
import guides_trip as _gt  # noqa: E402  day trips
GUIDES += _gt.GUIDES
NAMES.update(_gt.NAMES)
AFFS.update(_gt.AFFS)
AFF_ALT = dict(_gt.AFF_ALT)
AFF_ALT.update(_gb.AFF_ALT)
import winter as _wi
AFF_ALT.update({('hotel', k): v for k, v in _wi.HOTEL_ALT.items()})
import guides_late as _gl  # noqa: E402  late arrival
GUIDES += _gl.GUIDES
NAMES.update(_gl.NAMES)
for _g in GUIDES:  # link the existing guides to the new ones
    if _g['slug'] == 'gimhae-airport-to-city':
        for _l, _f in AIRPORT_FAQ.items():
            _g['tx'][_l]['faq'] = _f
        _g.setdefault('see', []).append('busan-esim')
        _g['see'].append('gimhae-late-arrival')
    if _g['slug'] == 'transit-card':
        _g.setdefault('see', []).append('visit-busan-pass')
        _g['src'] = _g['src'] + [_gb.S_VBPW]  # the pass card doubles as a top-up transport card (row added for #50)
        _g['mod'] = '2027-01-01'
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
  'gamcheon': ['taxi', 'transit-card', 'visit-busan-pass'],
  'huinnyeoul': ['taxi', 'transit-card', 'visit-busan-pass'],
  'songdo': ['visit-busan-pass', 'transit-card'],
  'taejongdae': ['taxi', 'transit-card', 'visit-busan-pass'],
  'centum': ['paying-by-card', 'transit-card'],
  'songjeong': ['taxi', 'transit-card'],
  'haedong-yonggungsa': ['visit-busan-pass', 'taxi'],
  'gimhae-airport': ['gimhae-airport-to-city', 'gimhae-late-arrival', 'busan-esim'],
}
# Sightseeing areas where the pass link opens the calculator with an optional-use note (#50, GPT 12/27):
# worded as "if you plan several paid attractions", never implying the area itself is covered by the pass.
AREA_PASS_CALC = {'gamcheon', 'huinnyeoul', 'taejongdae'}
AREA_PASS_NOTE = {'en': 'Visiting several paid attractions on the same trip? Check whether a pass pays off for your plan.',
                  'zh-TW': '同一趟要去好幾個收費景點嗎？算算通票對你的行程划不划算。',
                  'ja': '同じ旅行で有料の観光施設をいくつか回るなら、パスが得になるか計算してみましょう。',
                  'ko': '이번 여행에 유료 관광지를 여러 곳 갈 계획이면, 패스가 내 일정에 이득인지 계산해 보세요.'}
