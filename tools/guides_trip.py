"""Day-trip guides (checked 2026-12-18): Gyeongju from Busan.

Timetable figures come from timetable pages built on Korail / intercity-bus data, read on 2026-12-18;
the lead repeats that date. Tour prices are Klook listings on the same day and change often.
"""

S_KTX = ('Busan Station → Gyeongju Station KTX timetable and fares (checked 2026-12-18)', 'https://train.asamaru.net/%EC%8B%9C%EA%B0%84%ED%91%9C/%EB%B6%80%EC%82%B0%EC%97%AD-%EA%B2%BD%EB%B6%80%EC%84%A0-%EA%B3%A0%EC%86%8D%EC%B2%A0%EB%8F%84/%EC%B6%9C%EB%B0%9C/%EC%8B%A0%EA%B2%BD%EC%A3%BC%EC%97%AD-%EA%B2%BD%EB%B6%80%EC%84%A0/%EB%8F%84%EC%B0%A9/')
S_DH = ('Bujeon → Gyeongju Station Donghae Line timetable and fares (checked 2026-12-18)', 'https://train.asamaru.net/%EC%8B%9C%EA%B0%84%ED%91%9C/%EB%B6%80%EC%A0%84%EC%97%AD-%EB%8F%99%ED%95%B4%EC%84%A0/%EC%B6%9C%EB%B0%9C/%EC%8B%A0%EA%B2%BD%EC%A3%BC%EC%97%AD-%EA%B2%BD%EB%B6%80%EC%84%A0/%EB%8F%84%EC%B0%A9/')
S_BUS = ('Busan Central (Nopo) → Gyeongju Intercity Bus Terminal timetable and fares (checked 2026-12-18)', 'https://transportation.asamaru.net/%EC%8B%9C%EC%99%B8%EB%B2%84%EC%8A%A4/%EC%8B%9C%EA%B0%84%ED%91%9C/%EB%B6%80%EC%82%B0%EC%A2%85%ED%95%A9%EB%B2%84%EC%8A%A4%ED%84%B0%EB%AF%B8%EB%84%90/%EC%B6%9C%EB%B0%9C/%EA%B2%BD%EC%A3%BC%EC%8B%9C%EC%99%B8%EB%B2%84%EC%8A%A4%ED%84%B0%EB%AF%B8%EB%84%90/%EB%8F%84%EC%B0%A9/')
S_TXBUS = ('T-money Intercity Bus (official): East Busan (Nopo) → Gyeongju, ₩8,400, 50 min (checked 2026-12-18)', 'https://txbuse.t-money.co.kr/')
S_KORAIL = ('Korail (official booking)', 'https://www.korail.com/global/eng/main')
S_GJBUS = ('Korea Experience: Bulguksa and Seokguram by bus (checked 2026-11-23)', 'https://koreaexperience.com/ko/blog/gyeongju-bulguksa-seokguram-without-a-car')

GUIDES = [
  {'slug': 'gyeongju-day-trip', 'area': 'busan-station', 'src': [S_TXBUS, S_BUS, S_KTX, S_DH, S_KORAIL, S_GJBUS], 'mod': '2026-12-18',
   'aff': ['gjtour'], 'see': ['transit-card', 'luggage-storage'], 'tx': {
    'en': dict(
      title='Busan to Gyeongju day trip (2026): bus, KTX or a tour? Times, fares and how to choose — Wherebusan',
      desc='Busan to Gyeongju by intercity bus (about 50 min, ₩8,400), KTX from Busan Station (about 30 min, ₩10,100) or a guided day tour. How to choose, and how to reach Bulguksa and Seokguram.',
      h1='Busan to Gyeongju: bus, KTX or a tour?',
      lead='Short answer: the bus from Nopo is cheapest and drops you in central Gyeongju; KTX from Busan Station is fastest but stops outside town; a tour is easiest if you want Bulguksa, Seokguram and the night sights in one day. Times and fares were read from timetable pages on 18 December 2026; book or check on the official sites before you go.',
      secs=[('Option 1: intercity bus from Nopo', [
              ('Where', 'Busan Central Bus Terminal at Nopo, the last stop of Metro Line 1 (north end). It arrives at Gyeongju Intercity Bus Terminal, next to Hwangnidan-gil and the royal tombs, so you can walk from there.'),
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
            ('Option 3: a guided day tour', [
              ('What you get', 'Pick-up in Busan, a guide and a fixed route, usually Bulguksa, Daereungwon tombs and Woljeonggyo Bridge; some packages add Seokguram or a night stop.'),
              ('Price', 'Join-in day tours from Busan were listed at about US$36–42 on Klook on 18 December 2026. Prices change often.'),
              ('Check before booking', 'Whether entry fees and lunch are included differs from package to package, so read the inclusions of the exact option you pick.')]),
            ('Which one to pick', [
              ('Cheapest', 'Bus from Nopo, then walk and use city buses.'),
              ('Fastest from Busan Station', 'KTX, then bus 700 or a taxi.'),
              ('Least planning', 'A tour, especially in winter when days are short and you want Seokguram too.')])]),
    'zh-TW': dict(
      title='釜山到慶州一日遊（2026）：巴士、KTX 還是跟團？時間、票價與怎麼選｜Wherebusan',
      desc='釜山到慶州：老圃市外巴士約 50 分鐘、8,400 韓元；釜山站 KTX 約 30 分鐘、10,100 韓元；或一日遊團。教你怎麼選，以及怎麼去佛國寺、石窟庵。',
      h1='釜山到慶州：巴士、KTX 還是跟團？',
      lead='先說結論：老圃出發的巴士最便宜，直接到慶州市中心；釜山站的 KTX 最快，但車站在市區外；想一天走完佛國寺、石窟庵和夜景，跟團最輕鬆。時間與票價是 2026 年 12 月 18 日從時刻表網站查到的，出發前請在官方網站確認或訂票。',
      secs=[('方法 1：老圃市外巴士', [
              ('在哪搭', '老圃的釜山綜合巴士客運站，地鐵 1 號線北端終點站。抵達慶州市外巴士客運站，旁邊就是皇理團路和大陵苑，下車就能用走的。'),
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
            ('方法 3：跟一日遊團', [
              ('內容', '釜山接送、導遊、固定路線，通常是佛國寺、大陵苑、月精橋；有些方案加石窟庵或夜景。'),
              ('價格', '2026 年 12 月 18 日 Klook 上釜山出發的併團一日遊約 36～42 美元。價格常變動。'),
              ('訂之前確認', '門票、午餐有沒有含，每個方案都不一樣，請看清楚你選的方案的包含項目。')]),
            ('怎麼選', [
              ('最便宜', '老圃搭巴士，到了用走的加市區公車。'),
              ('從釜山站最快', 'KTX，再轉 700 號或計程車。'),
              ('最不用規劃', '跟團，特別是冬天白天短、又想去石窟庵的時候。')])]),
    'ja': dict(
      title='釜山から慶州日帰り（2026）：バス・KTX・ツアーどれがいい？時間・料金・選び方｜Wherebusan',
      desc='釜山→慶州は老圃の市外バスで約50分・8,400ウォン、釜山駅のKTXで約30分・10,100ウォン、または日帰りツアー。選び方と、仏国寺・石窟庵への行き方。',
      h1='釜山から慶州へ：バス・KTX・ツアー、どれにする？',
      lead='結論：老圃からのバスがいちばん安く、慶州の中心部に着きます。釜山駅のKTXは最速ですが駅が郊外です。仏国寺・石窟庵・夜景を1日で回るならツアーがいちばん楽です。時間と料金は2026年12月18日に時刻表サイトで確認したものです。出発前に公式サイトで確認・予約してください。',
      secs=[('方法1：老圃から市外バス', [
              ('乗り場', '老圃の釜山総合バスターミナル。地下鉄1号線の北の終点です。慶州市外バスターミナルに着き、皇理団キルや大陵苑は歩いてすぐです。'),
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
            ('方法3：日帰りツアー', [
              ('内容', '釜山での送迎・ガイド・決まったルート。たいてい仏国寺・大陵苑・月精橋で、石窟庵や夜景を加えるプランもあります。'),
              ('料金', '2026年12月18日時点、Klookの釜山発の混載日帰りツアーは約36〜42米ドル。料金はよく変わります。'),
              ('予約前に確認', '入場料・昼食が含まれるかはプランごとに違うので、選んだプランの「含まれるもの」を必ず確認してください。')]),
            ('どれを選ぶ？', [
              ('いちばん安く', '老圃からバス、あとは徒歩と市内バス。'),
              ('釜山駅からいちばん速く', 'KTX、そのあと700番かタクシー。'),
              ('計画いらず', 'ツアー。冬は日が短いので、石窟庵まで行きたいなら特に。')])]),
    'ko': dict(
      title='부산에서 경주 당일치기 (2026): 버스·KTX·투어 뭐가 나을까? 시간·요금·고르는 법 — Wherebusan',
      desc='부산→경주 노포 시외버스 약 50분·8,400원, 부산역 KTX 약 30분·10,100원, 또는 당일 투어. 고르는 법과 불국사·석굴암 가는 법.',
      h1='부산에서 경주: 버스, KTX, 투어 중에 뭐?',
      lead='결론: 노포에서 가는 버스가 제일 싸고 경주 시내 한가운데 내려줘요. 부산역 KTX가 제일 빠르지만 역이 시내 밖이에요. 불국사·석굴암·야경을 하루에 다 보려면 투어가 제일 편해요. 시간·요금은 2026년 12월 18일에 시간표 사이트에서 확인했어요. 가기 전에 공식 사이트에서 다시 확인하거나 예매하세요.',
      secs=[('방법 1: 노포 시외버스', [
              ('타는 곳', '노포 부산종합버스터미널, 지하철 1호선 북쪽 종점이에요. 경주시외버스터미널에 내리는데 바로 옆이 황리단길·대릉원이라 걸어서 다닐 수 있어요.'),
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
            ('방법 3: 당일 투어', [
              ('내용', '부산 픽업, 가이드, 정해진 코스. 보통 불국사·대릉원·월정교이고, 석굴암이나 야경을 더한 상품도 있어요.'),
              ('가격', '2026년 12월 18일 기준 Klook 부산 출발 조인 투어가 약 36~42달러. 가격은 자주 바뀌어요.'),
              ('예약 전에 확인', '입장료·점심 포함 여부는 상품마다 달라요. 고른 옵션의 포함 사항을 꼭 확인하세요.')]),
            ('뭘 고를까', [
              ('제일 싸게', '노포에서 버스, 그다음 걷기와 시내버스.'),
              ('부산역에서 제일 빠르게', 'KTX 타고 700번이나 택시.'),
              ('계획 없이 편하게', '투어. 해가 짧은 겨울에 석굴암까지 보고 싶으면 특히.')])]),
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
