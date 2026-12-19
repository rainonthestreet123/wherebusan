"""Day-trip guides (checked 2026-12-18): Gyeongju from Busan.

Timetable figures come from timetable pages built on Korail / intercity-bus data, read on 2026-12-18;
the lead repeats that date. Tour prices are Klook listings on the same day and change often.
"""

S_KTX = ('Busan Station → Gyeongju Station KTX timetable and fares (checked 2026-12-18)', 'https://train.asamaru.net/%EC%8B%9C%EA%B0%84%ED%91%9C/%EB%B6%80%EC%82%B0%EC%97%AD-%EA%B2%BD%EB%B6%80%EC%84%A0-%EA%B3%A0%EC%86%8D%EC%B2%A0%EB%8F%84/%EC%B6%9C%EB%B0%9C/%EC%8B%A0%EA%B2%BD%EC%A3%BC%EC%97%AD-%EA%B2%BD%EB%B6%80%EC%84%A0/%EB%8F%84%EC%B0%A9/')
S_DH = ('Bujeon → Gyeongju Station Donghae Line timetable and fares (checked 2026-12-18)', 'https://train.asamaru.net/%EC%8B%9C%EA%B0%84%ED%91%9C/%EB%B6%80%EC%A0%84%EC%97%AD-%EB%8F%99%ED%95%B4%EC%84%A0/%EC%B6%9C%EB%B0%9C/%EC%8B%A0%EA%B2%BD%EC%A3%BC%EC%97%AD-%EA%B2%BD%EB%B6%80%EC%84%A0/%EB%8F%84%EC%B0%A9/')
S_BUS = ('Busan Central (Nopo) → Gyeongju Intercity Bus Terminal timetable and fares (checked 2026-12-18)', 'https://transportation.asamaru.net/%EC%8B%9C%EC%99%B8%EB%B2%84%EC%8A%A4/%EC%8B%9C%EA%B0%84%ED%91%9C/%EB%B6%80%EC%82%B0%EC%A2%85%ED%95%A9%EB%B2%84%EC%8A%A4%ED%84%B0%EB%AF%B8%EB%84%90/%EC%B6%9C%EB%B0%9C/%EA%B2%BD%EC%A3%BC%EC%8B%9C%EC%99%B8%EB%B2%84%EC%8A%A4%ED%84%B0%EB%AF%B8%EB%84%90/%EB%8F%84%EC%B0%A9/')
S_TXBUS = ('T-money Intercity Bus (official): East Busan (Nopo) → Gyeongju, ₩8,400, 50 min (checked 2026-12-18)', 'https://txbuse.t-money.co.kr/')
S_KORAIL = ('Korail (official booking)', 'https://www.korail.com/global/eng/main')
S_KLOOK = ('Klook: Gyeongju day tours from Busan, package prices and routes (listing checked 2026-12-18)', 'https://www.klook.com/activity/74147-gyeongju-oneday-tour-gyeongju/')
S_BACK_BUS = ('Gyeongju → Busan Central (Nopo) bus timetable (updated 2026-12-09)', 'https://transportation.asamaru.net/%EC%8B%9C%EC%99%B8%EB%B2%84%EC%8A%A4/%EC%8B%9C%EA%B0%84%ED%91%9C/%EA%B2%BD%EC%A3%BC%EC%8B%9C%EC%99%B8%EB%B2%84%EC%8A%A4%ED%84%B0%EB%AF%B8%EB%84%90/%EC%B6%9C%EB%B0%9C/%EB%B6%80%EC%82%B0%EC%A2%85%ED%95%A9%EB%B2%84%EC%8A%A4%ED%84%B0%EB%AF%B8%EB%84%90/%EB%8F%84%EC%B0%A9/')
S_BACK_KTX = ('Gyeongju Station → Busan Station KTX timetable (updated 2026-12-15)', 'https://train.asamaru.net/%EC%8B%9C%EA%B0%84%ED%91%9C/%EC%8B%A0%EA%B2%BD%EC%A3%BC%EC%97%AD-%EA%B2%BD%EB%B6%80%EC%84%A0/%EC%B6%9C%EB%B0%9C/%EB%B6%80%EC%82%B0%EC%97%AD-%EA%B2%BD%EB%B6%80%EC%84%A0-%EA%B3%A0%EC%86%8D%EC%B2%A0%EB%8F%84/%EB%8F%84%EC%B0%A9/')
S_R2R = ('Rome2rio: Gyeongju city bus 700 travel times to Bulguksa (estimates)', 'https://www.rome2rio.com/s/Gyeongju-KTX-Station/Bulguksa')
S_GJBUS = ('Korea Experience: Bulguksa and Seokguram by bus (checked 2026-11-23)', 'https://koreaexperience.com/ko/blog/gyeongju-bulguksa-seokguram-without-a-car')

S_FREE = ('Korea Experience: Bulguksa and Seokguram by bus, free entry and 09:00 opening (checked 2026-12-19)', 'https://koreaexperience.com/ko/blog/gyeongju-bulguksa-seokguram-without-a-car')
S_KIDS = ('Gyeongju City: free city buses for ages 6–18 with a registered transport card, from April 2026 (Kukinews, 2026-03-19)', 'https://www.kukinews.com/article/view/kuk202603190063')
S_TAXI_GJ = ('Gyeongju City: taxi fares and the out-of-town surcharge notice (Transport Administration, 2026-10-28)', 'https://www.gyeongju.go.kr/open_content/ko/page.do?mnu_uid=1599')

GUIDES = [
  {'slug': 'gyeongju-day-trip', 'area': 'busan-station', 'src': [S_TXBUS, S_BUS, S_KTX, S_DH, S_BACK_BUS, S_BACK_KTX, S_KORAIL, S_GJBUS, S_FREE, S_KIDS, S_TAXI_GJ, S_R2R, S_KLOOK], 'mod': '2026-12-19',
   'upd': {'en': 'Checked 2026-12-19. Bus fare from T-money Intercity Bus (official); train and bus times from timetable pages (2026-12-18); entry and opening time from Korea Experience; tour prices from Klook (change often). Book or re-check on the official sites.',
           'zh-TW': '2026-12-19 確認。巴士票價來自 T-money 市外巴士（官方），列車與巴士時刻來自時刻表網站（2026-12-18），入場與開門時間來自 Korea Experience，跟團價格來自 Klook（常變動）。請在官方網站訂票或再確認。',
           'ja': '2026-12-19 確認。バス運賃は T-money 市外バス（公式）、列車・バスの時刻は時刻表サイト（2026-12-18）、入場と開門時刻は Korea Experience、ツアー料金は Klook（よく変わります）。公式サイトで予約・再確認してください。',
           'ko': '2026-12-19 확인. 버스 요금은 티머니 시외버스(공식), 열차·버스 시간은 시간표 사이트(2026-12-18), 입장·개문 시간은 Korea Experience, 투어 가격은 Klook(자주 바뀜). 공식 사이트에서 예매하거나 다시 확인하세요.'},
   'aff': ['gjtour'], 'aff_at': {8: ['gjtour']}, 'see': ['transit-card', 'luggage-storage'], 'tx': {
    'en': dict(
      title='Busan to Gyeongju day trip (2026): bus, KTX or a tour? Times, fares and how to choose — Wherebusan',
      desc='Busan to Gyeongju by intercity bus (about 50 min, ₩8,400), KTX from Busan Station (about 30 min, ₩10,100) or a guided day tour. How to choose, and how to reach Bulguksa and Seokguram.',
      h1='Busan to Gyeongju: bus, KTX or a tour?',
      lead='Short answer: the bus from Nopo is cheapest and drops you in central Gyeongju; KTX from Busan Station is fastest but stops outside town; a tour is easiest if you want Bulguksa, Seokguram and the night sights in one day. Times and fares were read from timetable pages on 18 December 2026; book or check on the official sites before you go.',
      secs=[('10-second pick', [
              ('Staying in Seomyeon, Dongnae or on Line 1', 'Bus from Nopo: about 50 min, ₩8,400, drops you in central Gyeongju. Cheapest, and the old town is walkable from the terminal.'),
              ('Staying near Busan Station or Nampo', 'KTX: about 30 min, ₩10,100. The station is outside town, so add bus 700 or a taxi.'),
              ('Want Bulguksa, Seokguram and the old town in one winter day', 'A tour from Busan (about US$36–42 per person on Klook). No transfers on the mountain road, where buses are infrequent.'),
              ('Staying in Haeundae', 'Trains from Bujeon to Gyeongju Station (KTX-Eum, ITX-Maum); some also stop at Centum or Sinhaeundae, so check the timetable. Then bus 700 or a taxi.')]),
            ('Total cost for 1, 2 and 4 adults (round trip)', [
              ('Bus from Nopo', '₩16,800 / ₩33,600 / ₩67,200. The last bus back (22:40) costs ₩10,100, so add ₩1,700 per person if you take it.'),
              ('KTX from Busan Station', '₩20,200 / ₩40,400 / ₩80,800 in standard seats, plus city buses in Gyeongju.'),
              ('Join-in tour', 'About US$36–42 / 72–84 / 144–168 on Klook (18 Dec). Check whether entry fees and lunch are included before comparing.'),
              ('Entry fees', 'Bulguksa and Seokguram are free to enter, so the transport is most of the cost.'),
              ('Taxis in Gyeongju', 'The KTX station, Bulguksa and Bomun are outside the city fare zone, so a surcharge is added (Gyeongju City taxi notice). For 3–4 people a taxi between Bulguksa and the centre can still beat waiting an hour for a bus.')]),
            ('Kids, winter, last connections', [
              ('With kids', 'Since April 2026, ages 6–18 ride Gyeongju city buses free with a transport card registered with their birth date (cash fares still apply). Intercity buses and KTX charge child fares as usual.'),
              ('Winter days are short', 'Bulguksa and Seokguram open at 09:00. Do the mountain first, in the morning, and the old town and Woljeonggyo after dark.'),
              ('Last connection to Busan', 'Bus from the Gyeongju terminal at 22:40; KTX from Gyeongju Station at 23:46. City buses stop earlier, so be at the terminal or station before your last city bus, or keep money for a taxi.')]),
            ('Option 1: intercity bus from Nopo', [
              ('Where', 'Busan Central Bus Terminal at Nopo, the last stop of Metro Line 1 (north end). It arrives at Gyeongju Intercity Bus Terminal in the city centre; Hwangnidan-gil and the royal tombs are about a 10–15 minute walk.'),
              ('Time and fare', 'About 50 minutes. ₩8,400 for most departures (₩10,100 for the late-night one), every 10–20 minutes or so, from about 06:20 to 22:00. Book on T-money Intercity Bus (English site available).'),
              ('Good for', 'Staying in Seomyeon, Dongnae or anywhere on Line 1, and spending the day in central Gyeongju.')]),
            ('Option 2: KTX from Busan Station', [
              ('Where', 'Busan Station to Gyeongju Station (the KTX station, formerly Singyeongju). It is outside the city centre, so you still need a city bus or taxi.'),
              ('Time and fare', 'About 27–35 minutes. ₩10,100 adult in a standard seat, 35–44 trains a day.'),
              ('From Seomyeon side', 'Donghae Line trains leave Bujeon Station for the same Gyeongju Station: KTX-Eum about 1 hour 5 minutes (₩12,500) or ITX-Maum about 1 hour 30 minutes (₩10,100).'),
              ('Good for', 'Staying near Busan Station or Nampo, or going straight to Bulguksa.')]),
            ('Getting around Gyeongju by bus', [
              ('To Bulguksa', 'Buses 10 and 11 run from the bus terminal (and Hwangnidan-gil parking lot) to Bulguksa. From the KTX station, take bus 700.'),
              ('To Seokguram', 'Bus 12 runs between Bulguksa and Seokguram. From the Seokguram parking stop it is about a 10-minute walk to the grotto.'),
              ('Check the return first', 'Mountain buses are infrequent. Look up the bus back before you go up to Seokguram, and keep a taxi as plan B.')]),
            ('Getting back to Busan', [
              ('Last bus', 'From Gyeongju Intercity Bus Terminal to Nopo the last bus leaves at 22:40 (₩10,100); earlier buses are ₩8,400.'),
              ('Last KTX', 'From Gyeongju Station to Busan Station the last KTX leaves at 23:46 and arrives at 00:13.'),
              ('Watch the city bus', 'City buses inside Gyeongju stop earlier than the intercity bus or KTX. Get to the terminal or station before your last connection, or budget a taxi.')]),
            ('Door to door: Busan to Bulguksa (rough)', [
              ('Bus', 'Nopo → Gyeongju terminal about 50 min (₩8,400), then bus 10 or 11 to Bulguksa. Good if you also want the city centre.'),
              ('KTX', 'Busan Station → Gyeongju Station about 30 min (₩10,100), then bus 700 to Bulguksa, which takes about an hour and runs roughly hourly. A taxi from the station is about 30 minutes.'),
              ('Tour', 'No transfers. Pick-up in Busan and the guide sets the order of stops.')]),
            ('Option 3: a guided day tour', [
              ('What you get', 'Pick-up in Busan, a guide and a fixed route, usually Bulguksa, Daereungwon tombs and Woljeonggyo Bridge; some packages add Seokguram or a night stop.'),
              ('Price', 'Join-in day tours from Busan were listed at about US$36–42 on Klook on 18 December 2026. Prices change often.'),
              ('Check before booking', 'Whether entry fees and lunch are included differs from package to package, so read the inclusions of the exact option you pick.')]),]),
    'zh-TW': dict(
      title='釜山到慶州一日遊（2026）：巴士、KTX 還是跟團？時間、票價與怎麼選｜Wherebusan',
      desc='釜山到慶州：老圃市外巴士約 50 分鐘、8,400 韓元；釜山站 KTX 約 30 分鐘、10,100 韓元；或一日遊團。教你怎麼選，以及怎麼去佛國寺、石窟庵。',
      h1='釜山到慶州：巴士、KTX 還是跟團？',
      lead='先說結論：老圃出發的巴士最便宜，直接到慶州市中心；釜山站的 KTX 最快，但車站在市區外；想一天走完佛國寺、石窟庵和夜景，跟團最輕鬆。時間與票價是 2026 年 12 月 18 日從時刻表網站查到的，出發前請在官方網站確認或訂票。',
      secs=[('10 秒決定', [
              ('住西面、東萊或 1 號線沿線', '老圃搭巴士：約 50 分鐘、8,400 韓元，直接到慶州市中心。最便宜，下車走路就能逛舊城區。'),
              ('住釜山站、南浦附近', 'KTX：約 30 分鐘、10,100 韓元。車站在市區外，要再轉 700 號或計程車。'),
              ('冬天想一天走完佛國寺、石窟庵和市區', '跟釜山出發的團（Klook 約每人 36～42 美元）。山路公車班次少，跟團不用轉車。'),
              ('住海雲台', '從釜田搭往慶州站的列車（KTX-Eum、ITX-Maum），部分班次也停 Centum 或新海雲台，請查時刻表。再轉 700 號或計程車。')]),
            ('1、2、4 位成人總花費（來回）', [
              ('老圃巴士', '16,800 / 33,600 / 67,200 韓元。回程末班（22:40）是 10,100 韓元，搭末班每人多 1,700 韓元。'),
              ('釜山站 KTX', '一般座位 20,200 / 40,400 / 80,800 韓元，另加慶州市內公車。'),
              ('併團一日遊', 'Klook 約 36～42 / 72～84 / 144～168 美元（12/18）。比較前先看有沒有含門票和午餐。'),
              ('門票', '佛國寺和石窟庵免費入場，所以主要花費是交通。'),
              ('慶州的計程車', 'KTX 慶州站、佛國寺、普門在市區費率區外，會加收附加費（慶州市計程車公告）。3～4 人的話，佛國寺到市區搭計程車，可能比等一小時公車划算。')]),
            ('小孩、冬天、末班車', [
              ('帶小孩', '2026 年 4 月起，6～18 歲用登記生日的交通卡搭慶州市內公車免費（付現仍要收費）。市外巴士和 KTX 照常收兒童票。'),
              ('冬天白天短', '佛國寺、石窟庵 09:00 開門。上午先上山，天黑後再逛市區和月精橋。'),
              ('回釜山的末班', '慶州客運站巴士 22:40，慶州站 KTX 23:46。市內公車更早收班，請在末班公車前回到客運站或車站，或預留計程車費。')]),
            ('方法 1：老圃市外巴士', [
              ('在哪搭', '老圃的釜山綜合巴士客運站，地鐵 1 號線北端終點站。抵達市中心的慶州市外巴士客運站，走到皇理團路和大陵苑約 10～15 分鐘。'),
              ('時間與票價', '約 50 分鐘。大部分班次 8,400 韓元（深夜班 10,100 韓元），大約 06:20 到 22:00，約 10～20 分鐘一班。可在 T-money 市外巴士網站訂票（有英文版）。'),
              ('適合', '住西面、東萊或 1 號線沿線，想在慶州市區逛一天的人。')]),
            ('方法 2：釜山站搭 KTX', [
              ('在哪搭', '釜山站到慶州站（KTX 站，舊名新慶州）。車站在市區外，下車還要轉公車或計程車。'),
              ('時間與票價', '約 27～35 分鐘。成人一般座位 10,100 韓元，一天 35～44 班。'),
              ('從西面那邊出發', '東海線列車從釜田站開往同一個慶州站：KTX-Eum 約 1 小時 5 分（12,500 韓元），ITX-Maum 約 1 小時 30 分（10,100 韓元）。'),
              ('適合', '住釜山站、南浦附近，或想直接去佛國寺的人。')]),
            ('在慶州怎麼搭公車', [
              ('去佛國寺', '10、11 號從巴士客運站（和皇理團路公營停車場）開往佛國寺。從 KTX 慶州站搭 700 號。'),
              ('去石窟庵', '12 號往返佛國寺和石窟庵。石窟庵停車場站走到石窟約 10 分鐘。'),
              ('先查回程', '山上的公車班次少。上石窟庵之前先查好回程公車，計程車當備案。')]),
            ('回釜山', [
              ('末班巴士', '慶州市外巴士客運站往老圃的末班 22:40（10,100 韓元），之前的班次 8,400 韓元。'),
              ('末班 KTX', '慶州站往釜山站的末班 KTX 23:46 出發，00:13 抵達。'),
              ('注意市區公車', '慶州市內公車比市外巴士和 KTX 更早收班。請在末班車前回到客運站或車站，或預留計程車費。')]),
            ('從釜山到佛國寺的總時間（大約）', [
              ('巴士', '老圃 → 慶州客運站約 50 分鐘（8,400 韓元），再轉 10 或 11 號到佛國寺。也想逛市區的話很適合。'),
              ('KTX', '釜山站 → 慶州站約 30 分鐘（10,100 韓元），再轉 700 號到佛國寺，車程約 1 小時，大約一小時一班。從車站搭計程車約 30 分鐘。'),
              ('跟團', '不用轉車。釜山接送，景點順序由導遊安排。')]),
            ('方法 3：跟一日遊團', [
              ('內容', '釜山接送、導遊、固定路線，通常是佛國寺、大陵苑、月精橋；有些方案加石窟庵或夜景。'),
              ('價格', '2026 年 12 月 18 日 Klook 上釜山出發的併團一日遊約 36～42 美元。價格常變動。'),
              ('訂之前確認', '門票、午餐有沒有含，每個方案都不一樣，請看清楚你選的方案的包含項目。')]),]),
    'ja': dict(
      title='釜山から慶州日帰り（2026）：バス・KTX・ツアーどれがいい？時間・料金・選び方｜Wherebusan',
      desc='釜山→慶州は老圃の市外バスで約50分・8,400ウォン、釜山駅のKTXで約30分・10,100ウォン、または日帰りツアー。選び方と、仏国寺・石窟庵への行き方。',
      h1='釜山から慶州へ：バス・KTX・ツアー、どれにする？',
      lead='結論：老圃からのバスがいちばん安く、慶州の中心部に着きます。釜山駅のKTXは最速ですが駅が郊外です。仏国寺・石窟庵・夜景を1日で回るならツアーがいちばん楽です。時間と料金は2026年12月18日に時刻表サイトで確認したものです。出発前に公式サイトで確認・予約してください。',
      secs=[('10秒で決める', [
              ('西面・東萊・1号線沿いに泊まる', '老圃からバス：約50分・8,400ウォン、慶州の中心部に着きます。いちばん安く、ターミナルから旧市街は歩けます。'),
              ('釜山駅・南浦の近くに泊まる', 'KTX：約30分・10,100ウォン。駅は市街地の外なので、700番バスかタクシーを足します。'),
              ('冬に仏国寺・石窟庵・市内を1日で', '釜山発のツアー（Klookで1人約36〜42米ドル）。本数の少ない山道のバスを乗り継がずに済みます。'),
              ('海雲台に泊まる', '釜田から慶州駅行きの列車（KTX-イウム、ITX-マウム）。センタム・新海雲台に停まる便もあるので時刻表で確認を。そこから700番かタクシー。')]),
            ('大人1・2・4人の合計（往復）', [
              ('老圃からバス', '16,800 / 33,600 / 67,200ウォン。帰りの最終（22:40）は10,100ウォンなので、乗るなら1人1,700ウォン増し。'),
              ('釜山駅からKTX', '一般席 20,200 / 40,400 / 80,800ウォン、別に慶州の市内バス代。'),
              ('混載ツアー', 'Klookで約36〜42 / 72〜84 / 144〜168米ドル（12/18）。比べる前に入場料・昼食込みか確認を。'),
              ('入場料', '仏国寺と石窟庵は入場無料なので、費用のほとんどは交通費です。'),
              ('慶州のタクシー', 'KTX慶州駅・仏国寺・普門は市内料金区域の外で、割増が付きます（慶州市のタクシー案内）。3〜4人なら、仏国寺〜市内はバスを1時間待つよりタクシーが得なこともあります。')]),
            ('子ども・冬・最終の乗り継ぎ', [
              ('子ども連れ', '2026年4月から、6〜18歳は生年月日を登録した交通カードで慶州の市内バスが無料（現金は有料）。市外バスとKTXは通常の子ども料金です。'),
              ('冬は日が短い', '仏国寺・石窟庵は09:00開門。午前に山側を先に回り、暗くなってから市内と月精橋へ。'),
              ('釜山への最終', '慶州ターミナルのバス22:40、慶州駅のKTX 23:46。市内バスはもっと早く終わるので、最終の市内バスまでにターミナルか駅へ戻るか、タクシー代を見込んでおきましょう。')]),
            ('方法1：老圃から市外バス', [
              ('乗り場', '老圃の釜山総合バスターミナル。地下鉄1号線の北の終点です。市の中心にある慶州市外バスターミナルに着き、皇理団キルや大陵苑までは歩いて10〜15分ほどです。'),
              ('時間と料金', '約50分。ほとんどの便が8,400ウォン（深夜便は10,100ウォン）。だいたい06:20〜22:00、10〜20分おき。T-money市外バスのサイトで予約できます（英語版あり）。'),
              ('向いている人', '西面・東萊など1号線沿いに泊まっていて、慶州の中心部を回りたい人。')]),
            ('方法2：釜山駅からKTX', [
              ('乗り場', '釜山駅→慶州駅（KTXの駅、旧・新慶州駅）。市街地の外にあるので、着いてから市内バスかタクシーが必要です。'),
              ('時間と料金', '約27〜35分。大人の一般席10,100ウォン、1日35〜44本。'),
              ('西面側から', '東海線は釜田駅から同じ慶州駅へ。KTX-イウムで約1時間5分（12,500ウォン）、ITX-マウムで約1時間30分（10,100ウォン）。'),
              ('向いている人', '釜山駅・南浦の近くに泊まっている人、仏国寺へ直行したい人。')]),
            ('慶州の中でのバス移動', [
              ('仏国寺へ', 'バスターミナル（と皇理団キル公営駐車場）から10番・11番。KTX慶州駅からは700番。'),
              ('石窟庵へ', '12番が仏国寺と石窟庵を結びます。石窟庵駐車場のバス停から石窟まで歩いて約10分。'),
              ('帰りの便を先に確認', '山のバスは本数が少ないです。石窟庵へ上がる前に帰りのバスを調べ、タクシーを代案にしておきましょう。')]),
            ('釜山への帰り', [
              ('最終バス', '慶州市外バスターミナル発・老圃行きの最終は22:40（10,100ウォン）。それより前は8,400ウォン。'),
              ('最終KTX', '慶州駅発・釜山駅行きの最終KTXは23:46発、00:13着。'),
              ('市内バスに注意', '慶州の市内バスは市外バスやKTXより早く終わります。最終の乗り継ぎに間に合うようにターミナルか駅へ戻るか、タクシー代を見込んでおきましょう。')]),
            ('釜山から仏国寺まで（目安）', [
              ('バス', '老圃 → 慶州ターミナル約50分（8,400ウォン）、そこから10番か11番で仏国寺へ。市内も回るならこちら。'),
              ('KTX', '釜山駅 → 慶州駅約30分（10,100ウォン）、そこから700番で仏国寺まで約1時間、ほぼ1時間に1本。駅からタクシーなら約30分。'),
              ('ツアー', '乗り換えなし。釜山で送迎があり、回る順番はガイドが決めます。')]),
            ('方法3：日帰りツアー', [
              ('内容', '釜山での送迎・ガイド・決まったルート。たいてい仏国寺・大陵苑・月精橋で、石窟庵や夜景を加えるプランもあります。'),
              ('料金', '2026年12月18日時点、Klookの釜山発の混載日帰りツアーは約36〜42米ドル。料金はよく変わります。'),
              ('予約前に確認', '入場料・昼食が含まれるかはプランごとに違うので、選んだプランの「含まれるもの」を必ず確認してください。')]),]),
    'ko': dict(
      title='부산에서 경주 당일치기 (2026): 버스·KTX·투어 뭐가 나을까? 시간·요금·고르는 법 — Wherebusan',
      desc='부산→경주 노포 시외버스 약 50분·8,400원, 부산역 KTX 약 30분·10,100원, 또는 당일 투어. 고르는 법과 불국사·석굴암 가는 법.',
      h1='부산에서 경주: 버스, KTX, 투어 중에 뭐?',
      lead='결론: 노포에서 가는 버스가 제일 싸고 경주 시내 한가운데 내려줘요. 부산역 KTX가 제일 빠르지만 역이 시내 밖이에요. 불국사·석굴암·야경을 하루에 다 보려면 투어가 제일 편해요. 시간·요금은 2026년 12월 18일에 시간표 사이트에서 확인했어요. 가기 전에 공식 사이트에서 다시 확인하거나 예매하세요.',
      secs=[('10초 만에 고르기', [
              ('서면·동래·1호선 근처 숙소', '노포에서 버스: 약 50분·8,400원, 경주 시내 한가운데 내려요. 제일 싸고, 터미널에서 구시가지는 걸어 다닐 수 있어요.'),
              ('부산역·남포 근처 숙소', 'KTX: 약 30분·10,100원. 역이 시내 밖이라 700번 버스나 택시를 더해야 해요.'),
              ('겨울에 불국사·석굴암·시내를 하루에', '부산 출발 투어(Klook 1인 약 36~42달러). 배차가 긴 산길 버스를 갈아탈 필요가 없어요.'),
              ('해운대 숙소', '부전에서 경주역 가는 열차(KTX-이음·ITX-마음). 센텀·신해운대에 서는 편도 있으니 시간표 확인. 거기서 700번이나 택시.')]),
            ('어른 1·2·4명 총비용 (왕복)', [
              ('노포 버스', '16,800 / 33,600 / 67,200원. 돌아오는 막차(22:40)는 10,100원이라 막차를 타면 1인 1,700원 더.'),
              ('부산역 KTX', '일반실 20,200 / 40,400 / 80,800원, 경주 시내버스비 별도.'),
              ('조인 투어', 'Klook 약 36~42 / 72~84 / 144~168달러(12/18). 비교 전에 입장료·점심 포함인지 확인하세요.'),
              ('입장료', '불국사·석굴암은 무료 입장이라 비용 대부분이 교통비예요.'),
              ('경주 택시', 'KTX 경주역·불국사·보문은 시내 요금 구역 밖이라 할증이 붙어요(경주시 택시 안내). 3~4명이면 불국사↔시내는 버스를 1시간 기다리는 것보다 택시가 나을 수 있어요.')]),
            ('아이·겨울·막차', [
              ('아이와 함께', '2026년 4월부터 만 6~18세는 생년월일 등록한 교통카드로 경주 시내버스가 무료예요(현금은 유료). 시외버스·KTX는 평소처럼 어린이 요금.'),
              ('겨울은 해가 짧아요', '불국사·석굴암은 09:00에 열어요. 오전에 산 쪽부터 보고, 해 진 뒤 시내와 월정교.'),
              ('부산 가는 마지노선', '경주터미널 버스 22:40, 경주역 KTX 23:46. 시내버스는 더 일찍 끊기니 막차 시내버스 전에 터미널·역으로 오거나 택시비를 잡아두세요.')]),
            ('방법 1: 노포 시외버스', [
              ('타는 곳', '노포 부산종합버스터미널, 지하철 1호선 북쪽 종점이에요. 시내 한가운데 있는 경주시외버스터미널에 내려요. 황리단길·대릉원까지 걸어서 10~15분이에요.'),
              ('시간·요금', '약 50분. 대부분 8,400원(심야 1편은 10,100원), 대략 06:20~22:00 사이 10~20분 간격. 티머니 시외버스 사이트에서 예매(영문 지원).'),
              ('이런 사람', '서면·동래 등 1호선 근처에 묵고, 경주 시내를 둘러볼 사람.')]),
            ('방법 2: 부산역 KTX', [
              ('타는 곳', '부산역 → 경주역(KTX역, 예전 신경주역). 시내 밖이라 내려서 시내버스나 택시를 한 번 더 타야 해요.'),
              ('시간·요금', '약 27~35분. 어른 일반실 10,100원, 하루 35~44편.'),
              ('서면 쪽에서', '동해선이 부전역에서 같은 경주역까지 가요. KTX-이음 약 1시간 5분(12,500원), ITX-마음 약 1시간 30분(10,100원).'),
              ('이런 사람', '부산역·남포 근처에 묵거나 불국사로 바로 갈 사람.')]),
            ('경주 안에서 버스 타기', [
              ('불국사', '버스터미널(황리단길 공영주차장)에서 10번·11번. KTX 경주역에서는 700번.'),
              ('석굴암', '12번이 불국사와 석굴암을 오가요. 석굴암주차장 정류장에서 석굴까지 걸어서 약 10분.'),
              ('돌아오는 편부터 확인', '산 쪽 버스는 배차가 길어요. 석굴암 올라가기 전에 내려오는 버스를 먼저 확인하고, 택시를 플랜 B로 두세요.')]),
            ('부산으로 돌아오기', [
              ('막차 버스', '경주시외버스터미널 → 노포 막차는 22:40(10,100원), 그 전 편은 8,400원.'),
              ('막차 KTX', '경주역 → 부산역 막차 KTX는 23:46 출발, 00:13 도착.'),
              ('시내버스 주의', '경주 시내버스는 시외버스·KTX보다 먼저 끊겨요. 막차 전에 터미널이나 역으로 돌아오거나 택시비를 잡아두세요.')]),
            ('부산에서 불국사까지 총시간 (대략)', [
              ('버스', '노포 → 경주터미널 약 50분(8,400원), 거기서 10번·11번으로 불국사. 시내도 둘러볼 거면 이쪽.'),
              ('KTX', '부산역 → 경주역 약 30분(10,100원), 거기서 700번으로 불국사까지 약 1시간, 대략 1시간에 1대. 역에서 택시는 약 30분.'),
              ('투어', '갈아탈 필요 없음. 부산 픽업, 순서는 가이드가 정해요.')]),
            ('방법 3: 당일 투어', [
              ('내용', '부산 픽업, 가이드, 정해진 코스. 보통 불국사·대릉원·월정교이고, 석굴암이나 야경을 더한 상품도 있어요.'),
              ('가격', '2026년 12월 18일 기준 Klook 부산 출발 조인 투어가 약 36~42달러. 가격은 자주 바뀌어요.'),
              ('예약 전에 확인', '입장료·점심 포함 여부는 상품마다 달라요. 고른 옵션의 포함 사항을 꼭 확인하세요.')]),]),
  }},
]

NAMES = {
  'gyeongju-day-trip': {'en': 'Gyeongju day trip: bus, KTX or tour', 'zh-TW': '慶州一日遊：巴士、KTX 還是跟團', 'ja': '慶州日帰り：バス・KTX・ツアー', 'ko': '경주 당일치기: 버스·KTX·투어'},
}

AFFS = {
  'gjtour': ('https://klook.tpx.lt/WyGfQ6Ef', {
     'en': ('Gyeongju day tour from Busan (Klook)', 'Pick-up in Busan and a guide. Check which entry fees and meals your package includes.'),
     'zh-TW': ('釜山出發慶州一日遊（Klook）', '釜山接送加導遊。門票、餐點有沒有含，請看你選的方案。'),
     'ja': ('釜山発・慶州日帰りツアー（Klook）', '釜山での送迎とガイド付き。入場料・食事が含まれるかはプランごとに確認を。'),
     'ko': ('부산 출발 경주 당일 투어 (Klook)', '부산 픽업과 가이드 포함. 입장료·식사 포함 여부는 옵션마다 확인하세요.')}),
}
