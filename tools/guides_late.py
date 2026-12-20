"""Arriving late at Gimhae Airport (checked 2026-12-18): by what time to be on the airport light rail platform for each area, night taxi cost, cash.

Last trains at the transfer stations are from Busan Transportation Corp. timetables (2026-12-18). The light rail company publishes only
first/last trains, so the "be on the platform by" times are our conservative estimate: transfer-station last train minus about 6 min ride,
about 10 min for the long change at Sasang, and up to about 10 min waiting for a light rail. An independent route site (makka) lists the
last workable boardings as 23:14 (Busan Station) and 23:34 (Haeundae) with a 5-minute change, so ours are earlier on purpose.
Taxi prices are the destination-specific daytime estimates from the airport guide with the official night surcharge added.
"""

S_HUMT = ('Busan Transportation Corp.: station timetables (Sasang Line 2 last 23:45 Jangsan-bound, 00:02 Jeonpo-bound; Seomyeon Line 1 last southbound 00:00)', 'https://data.humetro.busan.kr/homepage/default/stationtime/page/list.do?menu_no=1001010301')
S_BGL = ('Busan-Gimhae Light Rail: first and last trains (airport → Sasang last 00:09)', 'https://www.bglrt.com/00014/00161/00364.web')
S_MAKKA = ('makka (independent): last workable boarding from Gimhae Airport station, 5-min change (Busan Station 23:14)', 'https://makka.co.kr/route/gimhae-airport-to-busan-station')
S_MAKKA2 = ('makka (independent): Gimhae Airport → Haeundae last workable boarding 23:34', 'https://makka.co.kr/route/gimhae-airport-to-haeundae')
S_LIMO_KO = ('Busan City: airport limousine timetable and fares (from 2026-01-05)', 'https://www.busan.go.kr/depart/khairportlm')
S_KAC = ('Korea Airports Corp.: Gimhae Airport bus lines (bus 307 last 23:20 from the domestic terminal, cabin-size bags only)', 'https://www.airport.co.kr/gimhae/ajaxf/frBusInfoSvc/busLineInfoList.do?BUS_LINE_CATE_IDX=&BUS_LINE_SITE_IDX=A1102&SITE_AIRPORT_CD=A1102&airport_code=PUS')
S_TAXI = ('Busan Taxi Association: fares and night surcharge', 'https://www.bstaxi.co.kr/index.php?mid=fee')
S_VENTI = ('Kakao Mobility FAQ: Venti/Black reservation areas', 'https://service.kakaomobility.com/cs/faqs/content/?category=182')
S_BNK = ('BNK Busan Bank: Gimhae Airport branch and exchange counter, 06:00–21:00 (may change)', 'https://www.busanbank.co.kr/ib20/mnu/BHPBSE041001001')
S_R2R_SEO = ('Rome2rio estimate: airport → Seomyeon (taxi)', 'https://www.rome2rio.com/s/Gimhae-Airport-Int-l-Terminal/Seomyeon-Station')
S_R2R_HAE = ('Rome2rio estimate: airport → Haeundae (taxi)', 'https://www.rome2rio.com/s/Gimhae-Airport-Int-l-Terminal/Haeundae-Beach-Station')
S_R2R_GWA = ('Rome2rio estimate: airport → Gwangalli (taxi)', 'https://www.rome2rio.com/s/Gimhae-Airport-Int-l-Terminal/Gwangalli-Beach')
S_R2R_BUS = ('Rome2rio estimate: airport → Busan Station (taxi)', 'https://www.rome2rio.com/s/Gimhae-Airport-Int-l-Terminal/Busan-Station')
S_CRT = ('Creatrip estimate: taxi to Nampo (2026-07)', 'https://creatrip.com/en/news/852')
S_BGLC = ('Creatrip: Gimhae Airport guide 2026 (not a 24-hour airport)', 'https://creatrip.com/en/blog/1435')

UPD = {'en': 'Checked 2026-12-18. Official: last trains at Sasang and Seomyeon (Busan Transportation Corp.), light rail first/last trains (Busan-Gimhae Light Rail), limousine times (Busan City), bus 307 (Korea Airports Corp.), exchange hours (BNK Busan Bank), taxi night surcharge (Busan Taxi Association). The "be on the platform by" times and taxi prices marked "about" are our estimates, not a guarantee.',
       'zh-TW': '2026-12-18 確認。官方：沙上・西面站末班車（釜山交通公社）、輕軌首末班（釜山金海輕軌）、機場巴士時刻（釜山市）、307 路公車（韓國機場公社）、換錢所時間（釜山銀行）、計程車夜間加成（釜山計程車協會）。「最晚到月台」時間與標「約」的計程車價格是我們的估計，不保證連得上。',
       'ja': '2026-12-18 確認。公式：沙上・西面駅の終電（釜山交通公社）、軽電鉄の始発・終電（釜山金海軽電鉄）、リムジン時刻（釜山市）、307番バス（韓国空港公社）、両替所の時間（釜山銀行）、タクシー深夜割増（釜山タクシー協会）。「ホームに着く目安」と「約」付きのタクシー料金は当サイトの目安で、乗り継ぎを保証するものではありません。',
       'ko': '2026-12-18 확인. 공식: 사상·서면역 막차(부산교통공사), 경전철 첫차·막차(부산김해경전철), 리무진 시간(부산시), 307번 버스(한국공항공사), 환전소 시간(부산은행), 택시 심야할증(부산택시조합). "승강장 도착 권장 시각"과 "약"이 붙은 택시 요금은 추정치이고 연결을 보장하지 않아요.'}

GUIDES = [
  {'slug': 'gimhae-late-arrival', 'area': 'gimhae-airport', 'mod': '2026-12-20', 'upd': UPD,
   'src': [S_HUMT, S_BGL, S_LIMO_KO, S_KAC, S_BNK, S_TAXI, S_VENTI, S_MAKKA, S_MAKKA2, S_R2R_SEO, S_R2R_HAE, S_R2R_GWA, S_R2R_BUS, S_CRT, S_BGLC],
   'aff': ['esim'], 'aff_at': {3: ['hotel'], 4: ['transfer']}, 'see': ['gimhae-airport-to-city', 'taxi', 'paying-by-card'], 'tx': {
    'en': dict(
      title='Landing late at Gimhae Airport (2026): last train by area, night taxi prices, cash — Wherebusan',
      desc='Late arrival at Busan Gimhae: last limousine 21:40. To still make the metro, be on the airport light rail platform by about 22:55 (Busan Station, Nampo), 23:15 (Haeundae, Gwangalli) or 23:35 (Seomyeon). Night taxis add 20–30%.',
      h1='Landing late at Gimhae Airport',
      lead='Short answer: find your area below. The times are when to be on the airport light rail platform, not when you land: allow about an hour from landing for immigration and bags. They are our safe estimates, not a guarantee, so check the last train in Naver Map or Kakao Map and take a taxi if you miss it.',
      secs=[('Be on the airport light rail platform by', [
              ('Busan Station or Nampo', 'about 22:55'),
              ('Haeundae or Gwangalli', 'about 23:15'),
              ('Seomyeon', 'about 23:35'),
              ('No won, no card balance?', 'The light rail can be hard to use, so a taxi paid by card is the fallback.')]),
            ('10-second pick', [
              ('Leaving the terminal before 21:30', 'Both limousines still run (last 21:30 to Seomyeon, 21:40 to Haeundae). Use the normal [[gimhae-airport-to-city|airport guide]].'),
              ('21:30 to 21:40', 'Only Limousine 1 to Haeundae is left (last at 21:40).'),
              ('After 21:40 until about 22:50', 'No limousine. Light rail + metro reaches all five areas for ₩1,600–1,800. With big bags, a taxi is easier.'),
              ('Be on the airport light rail platform by (about)', 'Busan Station · Nampo 22:55 (for the 23:27 Line 2 train at Sasang, which still meets the last Line 1 at Seomyeon, 00:00). Haeundae · Gwangalli 23:15 (last Jangsan-bound train at Sasang, 23:45). Seomyeon 23:35 (00:02 train via Seomyeon, terminating at Jeonpo).'),
              ('Later than that', 'The light rail runs to Sasang until 00:09, but the connection to your area may not work. Take a taxi from the rank, or a pickup booked ahead.'),
              ('Bus 307 to Haeundae', 'A city bus from the domestic terminal until 23:20 (stop 2 at both terminals, ₩1,550 by card). It takes much longer and carries only cabin-size bags (up to 20 kg, 50×40×20 cm), so it suits light travellers. Check the current schedule before you rely on it.')]),
            ('Night taxi cost per car', [
              ('Seomyeon', 'About ₩22,000–29,000 at 23–24 h and 02–04 h, about ₩23,000–31,000 at 00–02 h.'),
              ('Haeundae', 'About ₩40,000–48,000 at 23–24 h and 02–04 h, about ₩43,000–52,000 at 00–02 h.'),
              ('Gwangalli', 'About ₩36,000–43,000 at 23–24 h and 02–04 h, about ₩39,000–47,000 at 00–02 h.'),
              ('Busan Station · Nampo', 'About ₩24,000–30,000 at 23–24 h and 02–04 h, about ₩26,000–33,000 at 00–02 h.'),
              ('Split four ways', 'Even to Haeundae after midnight, four adults pay about ₩11,000–13,000 each, if the bags fit in one car.'),
              ('How we counted', 'Daytime taxi estimates for each area plus the official night surcharge (20% at 23–24 h and 02–04 h, 30% at 00–02 h), assuming the whole ride falls in one band. Crossing midnight, traffic and tolls change the total. The meter adds the surcharge automatically.')]),
            ('First night: which area to sleep in', [
              ('Cheapest taxi: Seomyeon or Busan Station', 'From the table above, a night taxi to Seomyeon is about ₩22,000–31,000 and to Busan Station · Nampo about ₩24,000–33,000 per car, much less than Haeundae (about ₩40,000–52,000). Gwangalli is about ₩36,000–47,000.'),
              ('Latest train: Seomyeon', 'Seomyeon also has the latest rail connection: be on the airport light rail platform by about 23:35, against 23:15 for Haeundae · Gwangalli and 22:55 for Busan Station · Nampo.'),
              ('Staying in Haeundae later in the trip', 'Compare the night taxi with one night near Seomyeon. Seomyeon and Haeundae are on the same Metro Line 2, so you can move the next day.'),
              ('Before you book', 'Check that the place accepts your late check-in time. We do not recommend a specific hotel.')]),
            ('No cash, big bags, kids', [
              ('No Korean cash', 'The Busan Bank branch and exchange counter at the airport are listed as open 06:00–21:00, and hours can change. Pay the taxi by card, or use an ATM that takes foreign cards, and exchange in town the next day.'),
              ('When to book a van pickup', 'When your bags will not fit in one taxi (a regular taxi usually takes 2–3 suitcases), when you are 5 or more, or when you need a child seat. Kakao T Venti (large van) bookings are not offered in Busan (checked 2026-12-18). Four people with light bags can share a regular taxi.'),
              ('With kids', 'Regular taxis usually have no child seat. If you need one, ask the pickup company when you book.'),
              ('Do not wait for the first train', 'Gimhae is not a 24-hour airport, so plan to leave the terminal rather than sleep there.')]),
            ('Details', [
              ('Light rail', 'The last light rail from the airport leaves at 00:09 toward Sasang and 23:47 toward Gimhae. The operator publishes only first and last trains.'),
              ('Metro at Sasang', 'Line 2 last trains: 23:45 to Jangsan (via Seomyeon, Gwangan, Haeundae) and 00:02 via Seomyeon, terminating at Jeonpo. Same on weekdays and weekends.'),
              ('Metro at Seomyeon', 'The last Line 1 train south (Busan Station, Nampo) leaves at 00:00. The 23:45 train from Sasang reaches Seomyeon too late for it.'),
              ('Taxi rank and apps', 'Use the official rank outside arrivals and check the meter is on. k.ride or Kakao T shows the route and takes cards; set it up before you fly. Black deluxe taxis cost more. The apps and the map check for the last train need data when you land: [[busan-esim|eSIM: Airalo vs Yesim]].'),
              ('Transport card top-up', 'Light rail stations have machines that top up a T-money card with Korean won cash.')])]),
    'zh-TW': dict(
      title='深夜抵達金海機場（2026）：各區末班車、深夜計程車價格、換錢｜Wherebusan',
      desc='晚上到釜山金海機場：機場巴士末班 21:40。想接上地鐵，請約 22:55（釜山站、南浦）、23:15（海雲台、廣安里）、23:35（西面）前到機場輕軌月台。深夜計程車加成 20~30%。',
      h1='深夜抵達金海機場',
      lead='先說結論：看下面你的區域。這些是要到機場輕軌月台的時間，不是落地時間：從落地到出機場（入境、領行李）請預留約一小時。這是我們保守估計的時間，不保證連得上，請先用 Naver Map 或 Kakao Map 查末班車，錯過了就搭計程車。',
      secs=[('最晚到機場輕軌月台的時間', [
              ('釜山站・南浦', '約 22:55'),
              ('海雲台・廣安里', '約 23:15'),
              ('西面', '約 23:35'),
              ('沒有韓元、交通卡也沒餘額？', '輕軌可能不好搭，刷卡搭計程車是備案。')]),
            ('10 秒決定', [
              ('21:30 以前離開航廈', '兩條機場巴士都還有（往西面末班 21:30、往海雲台 21:40）。照一般[[gimhae-airport-to-city|機場交通攻略]]。'),
              ('21:30 到 21:40', '只剩往海雲台的機場巴士 1 號（末班 21:40）。'),
              ('21:40 以後到約 22:50', '沒有機場巴士。輕軌 + 地鐵五個區域都到得了，1,600~1,800 韓元。行李大的話搭計程車比較輕鬆。'),
              ('最晚到機場輕軌月台（約）', '釜山站・南浦 22:55（接沙上站 23:27 的 2 號線，還能接上西面站 1 號線末班 00:00）。海雲台・廣安里 23:15（沙上站往萇山末班 23:45）。西面 23:35（00:02 經西面、開到田浦的班次）。'),
              ('比這更晚', '輕軌到沙上開到 00:09，但不一定接得上往你住處的地鐵。請在招呼站搭計程車，或搭事先預約的接送。'),
              ('307 路公車往海雲台', '國內線航廈出發到 23:20（兩個航廈的 2 號乘車處，刷卡 1,550 韓元）。車程久很多，只能帶登機箱大小的行李（20 公斤、50×40×20 公分以內），適合行李少的人。出發前請確認最新班次。')]),
            ('深夜計程車一台多少', [
              ('西面', '23~24 點和 02~04 點約 22,000~29,000 韓元，00~02 點約 23,000~31,000 韓元。'),
              ('海雲台', '23~24 點和 02~04 點約 40,000~48,000 韓元，00~02 點約 43,000~52,000 韓元。'),
              ('廣安里', '23~24 點和 02~04 點約 36,000~43,000 韓元，00~02 點約 39,000~47,000 韓元。'),
              ('釜山站・南浦', '23~24 點和 02~04 點約 24,000~30,000 韓元，00~02 點約 26,000~33,000 韓元。'),
              ('四個人分攤', '就算半夜去海雲台，4 位成人每人約 11,000~13,000 韓元，前提是行李一台車放得下。'),
              ('怎麼算的', '各區白天計程車估計價加上官方夜間加成（23~24 點和 02~04 點 20%，00~02 點 30%），假設整趟都在同一個時段。跨過午夜、塞車和過路費都會讓價格變動。跳表會自動加成。')]),
            ('第一晚住哪一區', [
              ('計程車最便宜：西面或釜山站', '照上面的表，深夜計程車到西面一台約 22,000~31,000 韓元，到釜山站・南浦約 24,000~33,000 韓元，比海雲台（約 40,000~52,000 韓元）便宜很多。廣安里約 36,000~47,000 韓元。'),
              ('鐵路最晚：西面', '西面的鐵路也接得最晚：約 23:35 前到機場輕軌月台就行，海雲台・廣安里是 23:15，釜山站・南浦是 22:55。'),
              ('之後要住海雲台的話', '把深夜計程車費和在西面附近住一晚比一比。西面和海雲台在同一條地鐵 2 號線上，隔天再移動就好。'),
              ('預訂前', '請確認住宿接受你的晚到入住時間。我們不推薦特定飯店。')]),
            ('沒現金、大行李、帶小孩', [
              ('沒有韓元', '機場的釜山銀行分行和換錢所標示 06:00~21:00，時間可能變動。計程車刷卡，或用接受海外卡的 ATM，隔天再到市區換錢。'),
              ('什麼時候預約廂型車', '行李一台計程車放不下（一般計程車通常放 2~3 個行李箱）、5 人以上，或需要兒童座椅時。Kakao T Venti（大型廂型車）預約在釜山不提供（2026-12-18 確認）。4 個人行李少，一般計程車就可以。'),
              ('帶小孩', '一般計程車通常沒有兒童座椅。需要的話，預約接送時向業者要。'),
              ('不要等首班車', '金海不是 24 小時機場，請打算離開航廈，不要在裡面過夜。')]),
            ('詳細資訊', [
              ('輕軌', '機場輕軌末班往沙上 00:09、往金海 23:47。營運公司只公布首末班。'),
              ('沙上站地鐵', '2 號線末班：23:45 往萇山（經西面、廣安、海雲台），00:02 經西面、開到田浦。平日和週末相同。'),
              ('西面站地鐵', '1 號線往南（釜山站、南浦）末班 00:00。沙上站 23:45 的班次到西面太晚，接不上。'),
              ('計程車招呼站與 App', '到入境大廳外的正規招呼站，確認有跳表。k.ride 或 Kakao T 可看路線、刷卡，出發前先設定好。黑色模範計程車比較貴。叫車 App 和查末班車的地圖，落地時都需要網路：[[busan-esim|eSIM：Airalo 還是 Yesim]]。'),
              ('交通卡儲值', '輕軌站有機器可以用韓元現金儲值 T-money。')])]),
    'ja': dict(
      title='金海空港に夜遅く着いたら（2026）：エリア別の終電、深夜タクシー料金、両替｜Wherebusan',
      desc='夜に釜山・金海空港に着く人へ。リムジン最終21:40。地下鉄に間に合わせるには空港の軽電鉄ホームに約22:55（釜山駅・南浦）、23:15（海雲台・広安里）、23:35（西面）までに。深夜タクシーは20〜30%増し。',
      h1='金海空港に夜遅く着いたら',
      lead='結論：下で自分のエリアを見てください。時刻は着陸ではなく空港の軽電鉄ホームに着く目安です。着陸から入国・荷物受け取りまで1時間ほど見ておきましょう。当サイトの安全側の目安で保証はできないので、Naver Map や Kakao Map で終電を確認し、乗り遅れたらタクシーへ。',
      secs=[('空港の軽電鉄ホームに着く目安', [
              ('釜山駅・南浦', '約22:55'),
              ('海雲台・広安里', '約23:15'),
              ('西面', '約23:35'),
              ('ウォンも交通カードの残高もない？', '軽電鉄に乗りにくいので、カード払いのタクシーが代わりになります。')]),
            ('10秒で決める', [
              ('21:30より前にターミナルを出る', 'リムジンは2路線ともまだあります（西面行き最終21:30、海雲台行き21:40）。通常の[[gimhae-airport-to-city|空港アクセスガイド]]どおりで大丈夫。'),
              ('21:30〜21:40', '残っているのは海雲台行きのリムジン1番だけ（最終21:40）。'),
              ('21:40以降〜22:50ごろ', 'リムジンはありません。軽電鉄＋地下鉄で5エリアすべてに行けて1,600〜1,800ウォン。大きな荷物ならタクシーが楽。'),
              ('空港の軽電鉄ホームに着く目安', '釜山駅・南浦は22:55（沙上駅23:27の2号線に乗れば西面駅1号線の最終00:00に間に合う）。海雲台・広安里は23:15（沙上駅の萇山行き最終23:45）。西面は23:35（00:02の西面経由・田浦止まり）。'),
              ('それより遅い', '軽電鉄は沙上まで00:09まで動きますが、宿の方面への乗り継ぎはできないかもしれません。乗り場からタクシー、または事前予約の送迎へ。'),
              ('307番バスで海雲台へ', '国内線ターミナル発23:20まで（両ターミナルの2番乗り場、カード1,550ウォン）。かなり時間がかかり、機内持ち込みサイズ（20kg・50×40×20cm以内）の荷物しか載せられないので、荷物の少ない人向け。利用前に最新の時刻を確認を。')]),
            ('深夜タクシー1台の料金', [
              ('西面', '23〜24時と2〜4時は約22,000〜29,000ウォン、0〜2時は約23,000〜31,000ウォン。'),
              ('海雲台', '23〜24時と2〜4時は約40,000〜48,000ウォン、0〜2時は約43,000〜52,000ウォン。'),
              ('広安里', '23〜24時と2〜4時は約36,000〜43,000ウォン、0〜2時は約39,000〜47,000ウォン。'),
              ('釜山駅・南浦', '23〜24時と2〜4時は約24,000〜30,000ウォン、0〜2時は約26,000〜33,000ウォン。'),
              ('4人で割ると', '深夜0時過ぎの海雲台でも、大人4人なら1人約11,000〜13,000ウォン。荷物が1台に載れば。'),
              ('計算方法', 'エリア別の昼間のタクシー目安に公式の深夜割増（23〜24時と2〜4時は20%、0〜2時は30%）を足し、乗車中ずっと同じ時間帯と仮定。0時をまたぐ、渋滞、通行料で変わります。割増はメーターが自動で加算します。')]),
            ('初日の宿はどのエリアに', [
              ('タクシーが安いのは西面か釜山駅', '上の表のとおり、深夜タクシーは西面まで1台約22,000〜31,000ウォン、釜山駅・南浦まで約24,000〜33,000ウォンで、海雲台（約40,000〜52,000ウォン）よりかなり安くなります。広安里は約36,000〜47,000ウォン。'),
              ('電車がいちばん遅くまで使えるのは西面', '西面は鉄道の乗り継ぎもいちばん遅くまで間に合います。空港の軽電鉄ホームに約23:35まで（海雲台・広安里は23:15、釜山駅・南浦は22:55）。'),
              ('旅の後半は海雲台に泊まるなら', '深夜タクシー代と、西面周辺で1泊する場合を比べてみてください。西面と海雲台は同じ地下鉄2号線なので、翌日移動できます。'),
              ('予約の前に', '到着時刻に合わせた遅いチェックインができるか確認を。特定のホテルはおすすめしていません。')]),
            ('現金なし・大きな荷物・子連れ', [
              ('ウォンがない', '空港の釜山銀行支店・両替所は06:00〜21:00と案内されており、変わることもあります。タクシーはカード払い、または海外カード対応ATMを使い、両替は翌日市内で。'),
              ('バン送迎を予約すべきとき', '荷物がタクシー1台に載らない（普通のタクシーは2〜3個ほど）、5人以上、チャイルドシートが必要なとき。Kakao T Venti（大型バン）の予約は釜山では使えません（2026-12-18確認）。荷物の少ない4人なら普通のタクシーで大丈夫。'),
              ('子連れ', '普通のタクシーには通常チャイルドシートがありません。必要なら送迎の予約時に頼みましょう。'),
              ('始発を待たない', '金海は24時間空港ではないので、ターミナルで夜を明かす前提にしないでください。')]),
            ('詳しく', [
              ('軽電鉄', '空港発の最終は沙上方面00:09、金海方面23:47。運営会社は始発・終電だけを公表しています。'),
              ('沙上駅の地下鉄', '2号線の最終：23:45 萇山行き（西面・広安・海雲台経由）、00:02 西面経由・田浦止まり。平日・週末とも同じ。'),
              ('西面駅の地下鉄', '1号線の南行き（釜山駅・南浦）最終は00:00。沙上23:45発では西面到着が遅く、間に合いません。'),
              ('タクシー乗り場とアプリ', '到着ロビーを出た正規の乗り場から乗り、メーターを確認。k.ride や Kakao T ならルートが見えてカード払いもできます。黒い模範タクシーは高め。アプリも終電を調べる地図も、着いた時点でデータが必要です：[[busan-esim|eSIM：AiraloかYesimか]]。'),
              ('交通カードのチャージ', '軽電鉄の駅には、ウォン現金でT-moneyにチャージできる機械があります。')])]),
    'ko': dict(
      title='김해공항 밤늦게 도착했을 때 (2026): 동네별 막차, 심야 택시 요금, 환전 — Wherebusan',
      desc='밤에 김해공항 도착: 리무진 막차 21:40. 지하철까지 이어 타려면 공항 경전철 승강장에 약 22:55(부산역·남포), 23:15(해운대·광안리), 23:35(서면)까지 도착하세요. 심야 택시는 20~30% 할증.',
      h1='김해공항 밤늦게 도착했을 때',
      lead='결론: 아래에서 숙소 지역을 보세요. 착륙 시각이 아니라 공항 경전철 승강장에 도착해야 하는 시각이에요. 착륙 후 입국·짐 찾는 데 1시간쯤 잡으세요. 넉넉하게 잡은 추정치라 연결을 보장하진 않으니, 네이버지도·카카오맵으로 막차를 확인하고 놓치면 택시로 가세요.',
      secs=[('공항 경전철 승강장 도착 마지노선', [
              ('부산역·남포', '약 22:55'),
              ('해운대·광안리', '약 23:15'),
              ('서면', '약 23:35'),
              ('원화도 교통카드 잔액도 없으면?', '경전철 타기가 어려울 수 있으니 카드 되는 택시가 대안이에요.')]),
            ('10초 만에 고르기', [
              ('21:30 전에 터미널을 나오면', '리무진 두 노선 다 있어요(서면 막차 21:30, 해운대 21:40). 일반 [[gimhae-airport-to-city|공항 가이드]]대로 가면 돼요.'),
              ('21:30~21:40', '해운대행 리무진 1번만 남아요(막차 21:40).'),
              ('21:40 이후~22:50쯤', '리무진은 끝. 경전철 + 지하철로 다섯 동네 다 갈 수 있고 1,600~1,800원. 짐이 크면 택시가 편해요.'),
              ('공항 경전철 승강장 도착 권장 시각(약)', '부산역·남포 22:55(사상역 23:27 2호선을 타야 서면역 1호선 막차 00:00에 맞아요). 해운대·광안리 23:15(사상역 장산행 막차 23:45). 서면 23:35(00:02 서면 경유 전포행).'),
              ('그보다 늦으면', '경전철은 사상까지 00:09까지 다니지만 숙소 방향 연결이 어려울 수 있어요. 승강장에서 택시를 타거나 미리 예약한 픽업으로 가세요.'),
              ('307번 버스로 해운대', '국내선 청사 출발 23:20까지(두 청사 2번 승차장, 카드 1,550원). 훨씬 오래 걸리고 기내용 크기 캐리어(20kg, 50×40×20cm 이하)만 실을 수 있어 짐이 적을 때 맞아요. 타기 전에 최신 시간을 확인하세요.')]),
            ('심야 택시 한 대 요금', [
              ('서면', '23~24시·2~4시 약 22,000~29,000원, 0~2시 약 23,000~31,000원.'),
              ('해운대', '23~24시·2~4시 약 40,000~48,000원, 0~2시 약 43,000~52,000원.'),
              ('광안리', '23~24시·2~4시 약 36,000~43,000원, 0~2시 약 39,000~47,000원.'),
              ('부산역·남포', '23~24시·2~4시 약 24,000~30,000원, 0~2시 약 26,000~33,000원.'),
              ('넷이 나누면', '자정 넘어 해운대여도 성인 4명이면 1인 약 11,000~13,000원. 짐이 한 대에 다 실린다면요.'),
              ('계산 기준', '동네별 낮 택시 추정치에 공식 심야할증(23~24시·2~4시 20%, 0~2시 30%)을 더했고, 타는 내내 같은 시간대라고 가정했어요. 자정을 넘기거나 막히거나 통행료가 붙으면 달라져요. 할증은 미터기가 알아서 붙여요.')]),
            ('첫날 숙소 동네 고르기', [
              ('택시비가 적은 곳: 서면·부산역', '위 표 기준으로 심야 택시는 서면까지 한 대 약 22,000~31,000원, 부산역·남포까지 약 24,000~33,000원으로 해운대(약 40,000~52,000원)보다 훨씬 적어요. 광안리는 약 36,000~47,000원.'),
              ('철도가 제일 늦게까지 되는 곳: 서면', '서면은 철도 연결도 제일 늦게까지 돼요. 공항 경전철 승강장에 약 23:35까지(해운대·광안리 23:15, 부산역·남포 22:55).'),
              ('여행 중에 해운대에 묵는다면', '심야 택시비와 서면 근처 1박을 비교해 보세요. 서면과 해운대는 같은 지하철 2호선이라 다음 날 옮기면 돼요.'),
              ('예약 전에', '도착 시각에 맞춰 늦은 체크인이 되는지 확인하세요. 특정 호텔을 추천하진 않아요.')]),
            ('현금 없음·큰 짐·아이', [
              ('원화가 없으면', '공항 부산은행 지점·환전소는 06:00~21:00로 안내돼 있고 사정에 따라 바뀔 수 있어요. 택시는 카드로 내거나 해외카드 되는 ATM을 쓰고, 환전은 다음 날 시내에서.'),
              ('밴 픽업이 맞는 경우', '짐이 택시 한 대에 안 들어갈 때(일반 택시는 보통 캐리어 2~3개), 5명 이상일 때, 카시트가 필요할 때. 카카오T 벤티(대형 밴) 예약은 부산에서 안 돼요(2026-12-18 확인). 짐 적은 4명은 일반 택시로 충분해요.'),
              ('아이와 함께', '일반 택시엔 보통 카시트가 없어요. 필요하면 픽업 예약할 때 요청하세요.'),
              ('첫차 기다리지 마세요', '김해는 24시간 공항이 아니라 터미널에서 밤을 새울 생각은 안 하는 게 좋아요.')]),
            ('자세히', [
              ('경전철', '공항역 막차는 사상 방면 00:09, 김해 방면 23:47. 운영사는 첫차·막차만 공개해요.'),
              ('사상역 지하철', '2호선 막차: 23:45 장산행(서면·광안·해운대 경유), 00:02 서면 경유 전포행. 평일·주말 같아요.'),
              ('서면역 지하철', '1호선 남쪽(부산역·남포) 막차 00:00. 사상역 23:45 열차는 서면에 늦게 도착해서 못 이어 타요.'),
              ('택시 승강장과 앱', '입국장 밖 정식 승강장에서 타고 미터기를 확인하세요. k.ride나 카카오T는 경로가 보이고 카드로 낼 수 있어요. 검은 모범택시는 더 비싸요. 앱도, 막차 확인할 지도도 내리자마자 데이터가 필요해요: [[busan-esim|eSIM: Airalo vs Yesim]].'),
              ('교통카드 충전', '경전철역에 원화 현금으로 티머니를 충전하는 기계가 있어요.')])]),
  }},
]

# Question-style FAQ (#29). Answers reuse only the numbers above (checked 2026-12-18).
FAQ = {
  'en': [
    ('What time is the last limousine from Gimhae Airport?', 'Limousine 2 to Seomyeon leaves at 21:30 at the latest and Limousine 1 to Haeundae at 21:40. After 21:40 there is no limousine.'),
    ('By what time must I be at the airport light rail to still reach my area by train?', 'Be on the airport light rail station platform (not just landed) by about 22:55 for Busan Station or Nampo, 23:15 for Haeundae or Gwangalli, and 23:35 for Seomyeon. These are our safe estimates and do not guarantee the connection, so check the last train in Naver Map or Kakao Map, and allow about an hour from landing for immigration and bags.'),
    ('How much is a night taxi from Gimhae Airport to Haeundae or Seomyeon?', 'Per car, Haeundae is about ₩40,000–48,000 at 23–24 h and 02–04 h, and about ₩43,000–52,000 at 00–02 h. Seomyeon is about ₩22,000–29,000 and about ₩23,000–31,000. The meter adds the night surcharge automatically.'),
    ('I have no Korean cash. What do I do?', 'The Busan Bank exchange counter at the airport is listed as open 06:00–21:00, and hours can change. Pay the taxi by card, or use an ATM that takes foreign cards, and exchange in town the next day.'),
    ('Can I wait in the airport for the first train?', 'Gimhae is not a 24-hour airport, so plan to leave the terminal rather than sleep there.')],
  'zh-TW': [
    ('金海機場的機場巴士末班車是幾點？', '往西面的機場巴士 2 號最晚 21:30、往海雲台的 1 號最晚 21:40 發車。21:40 以後就沒有機場巴士。'),
    ('最晚幾點要到機場輕軌，才能搭鐵路到住的地方？', '這是要「到達機場輕軌站月台」的時間，不是落地時間：釜山站・南浦約 22:55、海雲台・廣安里約 23:15、西面約 23:35。這是我們保守估計的時間，不保證連得上，請用 Naver Map 或 Kakao Map 確認末班車，並從落地起預留約一小時入境和領行李。'),
    ('從金海機場搭深夜計程車到海雲台、西面要多少錢？', '一台車：海雲台 23~24 點和 02~04 點約 40,000~48,000 韓元，00~02 點約 43,000~52,000 韓元。西面約 22,000~29,000 韓元和約 23,000~31,000 韓元。跳表會自動加上夜間加成。'),
    ('沒有韓元現金怎麼辦？', '機場的釜山銀行換錢所標示 06:00~21:00，時間可能變動。計程車刷卡，或用接受海外卡的 ATM，隔天再到市區換錢。'),
    ('可以在機場等首班車嗎？', '金海不是 24 小時機場，請打算離開航廈，不要在裡面過夜。')],
  'ja': [
    ('金海空港のリムジン最終は何時？', '西面行きのリムジン2番は21:30、海雲台行きの1番は21:40が最終です。21:40以降はリムジンがありません。'),
    ('電車で宿まで行くには、空港の軽電鉄に何時までに着けばいい？', '着陸時刻ではなく「空港の軽電鉄駅のホームに着く」目安です：釜山駅・南浦は約22:55、海雲台・広安里は約23:15、西面は約23:35。当サイトの安全側の目安で乗り継ぎは保証できないので Naver Map や Kakao Map で終電を確認し、着陸から入国・荷物受け取りまで1時間ほど見ておきましょう。'),
    ('金海空港から海雲台・西面まで深夜タクシーはいくら？', '1台あたり、海雲台は23〜24時と2〜4時が約40,000〜48,000ウォン、0〜2時が約43,000〜52,000ウォン。西面は約22,000〜29,000ウォンと約23,000〜31,000ウォン。深夜割増はメーターが自動で加算します。'),
    ('ウォンの現金がないときは？', '空港の釜山銀行の両替所は06:00〜21:00と案内されており、変わることもあります。タクシーはカード払い、または海外カード対応ATMを使い、両替は翌日市内で。'),
    ('空港で始発まで待てる？', '金海は24時間空港ではないので、ターミナルで夜を明かす前提にしないでください。')],
  'ko': [
    ('김해공항 리무진 막차는 몇 시예요?', '서면행 리무진 2번은 21:30, 해운대행 1번은 21:40이 공항 막차예요. 21:40 이후엔 리무진이 없어요.'),
    ('철도로 숙소까지 가려면 공항 경전철에 몇 시까지 가야 해요?', '착륙 시각이 아니라 공항 경전철역 승강장에 도착해야 하는 시각이에요: 부산역·남포 약 22:55, 해운대·광안리 약 23:15, 서면 약 23:35. 넉넉하게 잡은 추정치라 연결을 보장하진 않으니 당일 네이버지도·카카오맵으로 막차를 확인하고, 착륙 후 입국·짐 찾는 데 1시간쯤 잡으세요.'),
    ('김해공항에서 해운대·서면까지 심야 택시는 얼마예요?', '한 대 기준 해운대는 23~24시·2~4시 약 40,000~48,000원, 0~2시 약 43,000~52,000원. 서면은 약 22,000~29,000원, 약 23,000~31,000원이에요. 심야할증은 미터기가 알아서 붙여요.'),
    ('원화 현금이 없으면 어떻게 해요?', '공항 부산은행 환전소는 06:00~21:00로 안내돼 있고 바뀔 수 있어요. 택시는 카드로 내거나 해외카드 되는 ATM을 쓰고, 환전은 다음 날 시내에서.'),
    ('공항에서 첫차까지 기다려도 돼요?', '김해는 24시간 공항이 아니라 터미널에서 밤을 새울 생각은 안 하는 게 좋아요.')],
}
for _l, _f in FAQ.items():
    GUIDES[0]['tx'][_l]['faq'] = _f

NAMES = {
  'gimhae-late-arrival': {'en': 'Landing late at Gimhae Airport', 'zh-TW': '深夜抵達金海機場', 'ja': '金海空港に夜遅く着いたら', 'ko': '김해공항 밤늦게 도착했을 때'},
}
