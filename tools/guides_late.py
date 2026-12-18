"""Arriving late at Gimhae Airport (checked 2026-12-18): when the last train still works for each area, night taxi cost, cash.

Last trains are from the operators' own timetables on 2026-12-18. "Leave the airport by" times are our estimate:
last train at the transfer station minus about 12 min on the light rail and about 10 min for the long change at Sasang.
Taxi prices are daytime estimates (Rome2rio, Creatrip) with the official Busan night surcharge added.
"""

S_BGL = ('Busan-Gimhae Light Rail: first and last trains by station (airport → Sasang last 00:09)', 'https://www.bglrt.com/00014/00161/00364.web')
S_HUMT = ('Busan Transportation Corp.: station timetables (Sasang Line 2 last 23:45 Jangsan-bound, 00:02 Jeonpo-bound; Seomyeon Line 1 last 00:00 southbound)', 'https://data.humetro.busan.kr/homepage/default/stationtime/page/list.do?menu_no=1001010301')
S_LIMO_KO = ('Busan City: airport limousine timetable and fares (from 2026-01-05)', 'https://www.busan.go.kr/depart/khairportlm')
S_TAXI = ('Busan Taxi Association: fares and night surcharge', 'https://www.bstaxi.co.kr/index.php?mid=fee')
S_VENTI = ('Kakao Mobility FAQ: Venti/Black reservation areas', 'https://service.kakaomobility.com/cs/faqs/content/?category=182')
S_R2R = ('Rome2rio estimates: airport → Haeundae, Gwangalli, Seomyeon, Busan Station (taxi, light rail time)', 'https://www.rome2rio.com/s/Gimhae-Airport-Int-l-Terminal/Haeundae-Beach-Station')
S_CRT = ('Creatrip estimate: taxi to Nampo (2026-07)', 'https://creatrip.com/en/news/852')
S_FX = ('Glasswallet (Aug 2026), citing Visit Busan: Gimhae Airport exchange counter hours', 'https://glasswallet.com/blog/gimhae-airport-exchange-cost-guide')
S_BGLC = ('Creatrip: Gimhae Airport guide 2026 (not a 24-hour airport)', 'https://creatrip.com/en/blog/1435')

UPD = {'en': 'Checked 2026-12-18. Official: last trains (Busan Transportation Corp., Busan-Gimhae Light Rail), limousine times (Busan City), taxi night surcharge (Busan Taxi Association). "Leave the airport by" times and taxi prices marked "about" are our estimates.',
       'zh-TW': '2026-12-18 確認。官方資料：末班車（釜山交通公社、釜山金海輕軌）、機場巴士時刻（釜山市）、計程車夜間加成（釜山計程車協會）。「最晚從機場出發」時間和標「約」的計程車價格是我們的估計。',
       'ja': '2026-12-18 確認。公式：終電（釜山交通公社・釜山金海軽電鉄）、リムジン時刻（釜山市）、タクシー深夜割増（釜山タクシー協会）。「空港を出る目安」と「約」付きのタクシー料金は当サイトの目安です。',
       'ko': '2026-12-18 확인. 공식: 막차(부산교통공사·부산김해경전철), 리무진 시간(부산시), 택시 심야할증(부산택시조합). "공항 출발 마지노선"과 "약"이 붙은 택시 요금은 추정치예요.'}

GUIDES = [
  {'slug': 'gimhae-late-arrival', 'area': 'gimhae-airport', 'mod': '2026-12-18', 'upd': UPD,
   'src': [S_HUMT, S_BGL, S_LIMO_KO, S_TAXI, S_VENTI, S_R2R, S_CRT, S_FX, S_BGLC],
   'aff': ['esim'], 'aff_at': {2: ['transfer']}, 'see': ['gimhae-airport-to-city', 'taxi', 'paying-by-card'], 'tx': {
    'en': dict(
      title='Landing late at Gimhae Airport (2026): last train by area, night taxi prices, cash — Wherebusan',
      desc='Late arrival at Busan Gimhae: last limousine 21:40, last rail from the airport about 23:05 (Nampo), 23:20 (Haeundae), 23:40 (Seomyeon); night taxis add 20–30%.',
      h1='Landing late at Gimhae Airport',
      lead='Short answer: you can still take the train if you leave the airport by about 23:05 for Busan Station or Nampo, 23:20 for Haeundae or Gwangalli, and 23:40 for Seomyeon. After that, take a taxi (20–30% night surcharge) or a pickup. Allow about an hour from landing for immigration and bags.',
      secs=[('10-second pick', [
              ('Leaving before 21:30', 'Everything still runs, including the airport limousines (last 21:30 to Seomyeon, 21:40 to Haeundae). Use the normal airport guide.'),
              ('Leaving 21:40 to about 23:00', 'No limousine. Light rail + metro reaches all five areas for ₩1,600–1,800. With big bags, a taxi is easier.'),
              ('Last train from the airport (about)', 'Busan Station · Nampo about 23:05. Haeundae · Gwangalli about 23:20. Seomyeon about 23:40. These connect to the last metro at Sasang (23:27 / 23:45 / 00:02) and Seomyeon Line 1 (00:00).'),
              ('Later than that', 'Taxi from the rank, or a pickup booked ahead if you have big bags or more than three people. The light rail still runs to Sasang until 00:09, but the metro has stopped.')]),
            ('Night taxi cost per car', [
              ('Seomyeon', 'About ₩22,000–29,000 from 23:00, about ₩23,000–31,000 from 00:00 to 02:00.'),
              ('Haeundae', 'About ₩40,000–48,000 from 23:00, about ₩43,000–52,000 from 00:00 to 02:00.'),
              ('Gwangalli', 'About ₩36,000–43,000 from 23:00, about ₩39,000–47,000 from 00:00 to 02:00.'),
              ('Busan Station · Nampo', 'About ₩24,000–30,000 from 23:00, about ₩26,000–33,000 from 00:00 to 02:00.'),
              ('Split four ways', 'Even to Haeundae after midnight, four adults pay about ₩11,000–13,000 each, if the bags fit.'),
              ('How we counted', 'Daytime taxi estimates plus the official night surcharge: 20% from 23:00 to 24:00 and 02:00 to 04:00, 30% from 00:00 to 02:00. The meter adds it automatically.')]),
            ('No cash, big bags, kids', [
              ('No Korean cash', 'The airport exchange counters are listed as closing around 21:00. Pay the taxi by card, or use an ATM that takes foreign cards, and exchange in town the next day.'),
              ('Big bags or 4 people', 'A regular taxi usually takes 2–3 suitcases, and Kakao T Venti (large van) bookings are not offered in Busan (checked 2026-12-18). Book a van pickup before you fly.'),
              ('With kids', 'Late at night a pickup can bring a child seat if you ask when booking; regular taxis usually do not have one.'),
              ('Do not wait for the first train', 'Gimhae is not a 24-hour airport, so plan to leave the terminal rather than sleep there.')]),
            ('Details', [
              ('Light rail', 'The last light rail from the airport toward Sasang leaves at 00:09; toward Gimhae at 23:47.'),
              ('Metro at Sasang', 'Line 2 last trains: 23:45 to Jangsan (via Seomyeon, Gwangan, Haeundae) and 00:02 to Jeonpo (via Seomyeon only). Same on weekdays and weekends.'),
              ('Metro at Seomyeon', 'Line 1 last train south (Busan Station, Nampo) leaves at 00:00.'),
              ('Taxi rank and apps', 'Use the official rank outside arrivals and check the meter is on. k.ride or Kakao T shows the route and takes cards; set it up before you fly. Black deluxe taxis cost more.'),
              ('Transport card top-up', 'Light rail stations have machines that top up a T-money card with Korean won cash.')])]),
    'zh-TW': dict(
      title='深夜抵達金海機場（2026）：各區末班車、深夜計程車價格、換錢｜Wherebusan',
      desc='晚上到釜山金海機場：機場巴士末班 21:40，搭鐵路最晚約 23:05（南浦）、23:20（海雲台）、23:40（西面）從機場出發；深夜計程車加成 20~30%。',
      h1='深夜抵達金海機場',
      lead='先說結論：去釜山站・南浦約 23:05、去海雲台・廣安里約 23:20、去西面約 23:40 以前從機場出發，還搭得上鐵路。再晚就搭計程車（深夜加成 20~30%）或接送。從落地到出機場請預留約一小時入境和領行李。',
      secs=[('10 秒決定', [
              ('21:30 以前出發', '機場巴士都還有（往西面末班 21:30、往海雲台 21:40）。照一般的機場交通攻略走。'),
              ('21:40 到約 23:00 出發', '沒有機場巴士了。輕軌 + 地鐵五個區域都到得了，1,600~1,800 韓元。行李大的話搭計程車比較輕鬆。'),
              ('機場最晚的鐵路（約）', '釜山站・南浦約 23:05。海雲台・廣安里約 23:20。西面約 23:40。這是為了接上沙上站地鐵末班（23:27 / 23:45 / 00:02）和西面站 1 號線末班（00:00）。'),
              ('比這更晚', '在招呼站搭計程車；行李大或超過三人就先預約接送。輕軌到沙上開到 00:09，但地鐵已經停了。')]),
            ('深夜計程車一台多少', [
              ('西面', '23:00 起約 22,000~29,000 韓元，00:00~02:00 約 23,000~31,000 韓元。'),
              ('海雲台', '23:00 起約 40,000~48,000 韓元，00:00~02:00 約 43,000~52,000 韓元。'),
              ('廣安里', '23:00 起約 36,000~43,000 韓元，00:00~02:00 約 39,000~47,000 韓元。'),
              ('釜山站・南浦', '23:00 起約 24,000~30,000 韓元，00:00~02:00 約 26,000~33,000 韓元。'),
              ('四個人分攤', '就算半夜去海雲台，4 位成人每人約 11,000~13,000 韓元，前提是行李放得下。'),
              ('怎麼算的', '白天計程車估計價加上官方夜間加成：23:00~24:00 和 02:00~04:00 加 20%，00:00~02:00 加 30%。跳表會自動計算。')]),
            ('沒現金、大行李、帶小孩', [
              ('沒有韓元', '機場換錢所標示約 21:00 關門。計程車刷卡，或用接受海外卡的 ATM，隔天再到市區換錢。'),
              ('大行李或 4 個人', '一般計程車通常放 2~3 個行李箱，而 Kakao T Venti（大型廂型車）預約在釜山不提供（2026-12-18 確認）。出發前先預約廂型車接送。'),
              ('帶小孩', '深夜的接送預約時可以要求兒童座椅；一般計程車通常沒有。'),
              ('不要等首班車', '金海不是 24 小時機場，請打算離開航廈，不要在裡面過夜。')]),
            ('詳細資訊', [
              ('輕軌', '機場往沙上的末班 00:09，往金海 23:47。'),
              ('沙上站地鐵', '2 號線末班：23:45 往萇山（經西面、廣安、海雲台），00:02 往田浦（只到西面）。平日和週末相同。'),
              ('西面站地鐵', '1 號線往南（釜山站、南浦）末班 00:00。'),
              ('計程車招呼站與 App', '到入境大廳外的正規招呼站，確認有跳表。k.ride 或 Kakao T 可看路線、刷卡，出發前先設定好。黑色模範計程車比較貴。'),
              ('交通卡儲值', '輕軌站有機器可以用韓元現金儲值 T-money。')])]),
    'ja': dict(
      title='金海空港に夜遅く着いたら（2026）：エリア別の終電、深夜タクシー料金、両替｜Wherebusan',
      desc='夜に釜山・金海空港に着く人へ。リムジン最終21:40、鉄道は空港を約23:05（南浦）、23:20（海雲台）、23:40（西面）までに出れば間に合う。深夜タクシーは20〜30%増し。',
      h1='金海空港に夜遅く着いたら',
      lead='結論：釜山駅・南浦は約23:05、海雲台・広安里は約23:20、西面は約23:40までに空港を出れば、まだ電車で行けます。それより遅ければタクシー（深夜20〜30%増し）か送迎。着陸から入国・荷物受け取りまで1時間ほど見ておきましょう。',
      secs=[('10秒で決める', [
              ('21:30より前に出る', 'リムジンもまだあります（西面行き最終21:30、海雲台行き21:40）。通常の空港アクセスガイドどおりで大丈夫。'),
              ('21:40〜23:00ごろに出る', 'リムジンはもうありません。軽電鉄＋地下鉄なら5エリアすべてに行けて1,600〜1,800ウォン。大きな荷物ならタクシーが楽。'),
              ('空港発の鉄道の目安', '釜山駅・南浦は約23:05。海雲台・広安里は約23:20。西面は約23:40。沙上駅の地下鉄最終（23:27 / 23:45 / 00:02）と西面駅1号線の最終（00:00）につながる時刻です。'),
              ('それより遅い', '乗り場からタクシー、または大きな荷物や4人以上なら事前予約の送迎。軽電鉄は沙上まで00:09まで動きますが、地下鉄はもう終わっています。')]),
            ('深夜タクシー1台の料金', [
              ('西面', '23時から約22,000〜29,000ウォン、0〜2時は約23,000〜31,000ウォン。'),
              ('海雲台', '23時から約40,000〜48,000ウォン、0〜2時は約43,000〜52,000ウォン。'),
              ('広安里', '23時から約36,000〜43,000ウォン、0〜2時は約39,000〜47,000ウォン。'),
              ('釜山駅・南浦', '23時から約24,000〜30,000ウォン、0〜2時は約26,000〜33,000ウォン。'),
              ('4人で割ると', '深夜0時過ぎの海雲台でも、大人4人なら1人約11,000〜13,000ウォン。荷物が載れば。'),
              ('計算方法', '昼間のタクシー目安に公式の深夜割増を加算：23〜24時と2〜4時は20%、0〜2時は30%。メーターが自動で加算します。')]),
            ('現金なし・大きな荷物・子連れ', [
              ('ウォンがない', '空港の両替所は21時ごろまでと案内されています。タクシーはカード払い、または海外カード対応ATMを使い、両替は翌日市内で。'),
              ('大きな荷物や4人', '普通のタクシーは2〜3個ほど。Kakao T Venti（大型バン）の予約は釜山では使えません（2026-12-18確認）。出発前にバンの送迎を予約しましょう。'),
              ('子連れ', '夜の送迎は予約時に頼めばチャイルドシートを用意してもらえることがあります。普通のタクシーには通常ありません。'),
              ('始発を待たない', '金海は24時間空港ではないので、ターミナルで夜を明かす前提にしないでください。')]),
            ('詳しく', [
              ('軽電鉄', '空港発の最終は沙上方面00:09、金海方面23:47。'),
              ('沙上駅の地下鉄', '2号線の最終：23:45 萇山行き（西面・広安・海雲台経由）、00:02 田浦行き（西面まで）。平日・週末とも同じ。'),
              ('西面駅の地下鉄', '1号線の南行き（釜山駅・南浦）最終は00:00。'),
              ('タクシー乗り場とアプリ', '到着ロビーを出た正規の乗り場から乗り、メーターを確認。k.ride や Kakao T ならルートが見えてカード払いもできます。黒い模範タクシーは高め。'),
              ('交通カードのチャージ', '軽電鉄の駅には、ウォン現金でT-moneyにチャージできる機械があります。')])]),
    'ko': dict(
      title='김해공항 밤늦게 도착했을 때 (2026): 동네별 막차, 심야 택시 요금, 환전 — Wherebusan',
      desc='밤에 김해공항 도착: 리무진 막차 21:40, 철도는 공항에서 약 23:05(남포)·23:20(해운대)·23:40(서면)까지 출발하면 돼요. 심야 택시는 20~30% 할증.',
      h1='김해공항 밤늦게 도착했을 때',
      lead='결론: 부산역·남포는 약 23:05, 해운대·광안리는 약 23:20, 서면은 약 23:40까지 공항에서 출발하면 아직 지하철로 갈 수 있어요. 그보다 늦으면 택시(심야 20~30% 할증)나 픽업. 착륙 후 입국·짐 찾는 데 1시간쯤 잡으세요.',
      secs=[('10초 만에 고르기', [
              ('21:30 전에 출발', '리무진까지 다 다녀요(서면 막차 21:30, 해운대 21:40). 일반 공항 가이드대로 가면 돼요.'),
              ('21:40~23:00쯤 출발', '리무진은 끝. 경전철 + 지하철로 다섯 동네 다 갈 수 있고 1,600~1,800원. 짐이 크면 택시가 편해요.'),
              ('공항 출발 철도 마지노선(약)', '부산역·남포 약 23:05. 해운대·광안리 약 23:20. 서면 약 23:40. 사상역 지하철 막차(23:27 / 23:45 / 00:02)와 서면역 1호선 막차(00:00)에 맞춘 시간이에요.'),
              ('그보다 늦으면', '승강장에서 택시, 짐이 크거나 4명 이상이면 미리 예약한 픽업. 경전철은 사상까지 00:09까지 다니지만 지하철은 끊겨요.')]),
            ('심야 택시 한 대 요금', [
              ('서면', '23시부터 약 22,000~29,000원, 0~2시 약 23,000~31,000원.'),
              ('해운대', '23시부터 약 40,000~48,000원, 0~2시 약 43,000~52,000원.'),
              ('광안리', '23시부터 약 36,000~43,000원, 0~2시 약 39,000~47,000원.'),
              ('부산역·남포', '23시부터 약 24,000~30,000원, 0~2시 약 26,000~33,000원.'),
              ('넷이 나누면', '자정 넘어 해운대여도 성인 4명이면 1인 약 11,000~13,000원. 짐이 다 실린다면요.'),
              ('계산 기준', '낮 택시 추정치에 공식 심야할증을 더했어요: 23~24시·2~4시 20%, 0~2시 30%. 미터기가 알아서 계산해요.')]),
            ('현금 없음·큰 짐·아이', [
              ('원화가 없으면', '공항 환전소는 21시쯤까지로 안내돼 있어요. 택시는 카드로 내거나 해외카드 되는 ATM을 쓰고, 환전은 다음 날 시내에서.'),
              ('큰 짐이나 4명', '일반 택시는 보통 캐리어 2~3개고, 카카오T 벤티(대형 밴) 예약은 부산에서 안 돼요(2026-12-18 확인). 출국 전에 밴 픽업을 예약하세요.'),
              ('아이와 함께', '밤 픽업은 예약할 때 요청하면 카시트를 준비해 주는 곳이 있어요. 일반 택시엔 보통 없어요.'),
              ('첫차 기다리지 마세요', '김해는 24시간 공항이 아니라 터미널에서 밤을 새울 생각은 안 하는 게 좋아요.')]),
            ('자세히', [
              ('경전철', '공항역 막차는 사상 방면 00:09, 김해 방면 23:47.'),
              ('사상역 지하철', '2호선 막차: 23:45 장산행(서면·광안·해운대 경유), 00:02 전포행(서면까지). 평일·주말 같아요.'),
              ('서면역 지하철', '1호선 남쪽(부산역·남포) 막차 00:00.'),
              ('택시 승강장과 앱', '입국장 밖 정식 승강장에서 타고 미터기를 확인하세요. k.ride나 카카오T는 경로가 보이고 카드로 낼 수 있어요. 검은 모범택시는 더 비싸요.'),
              ('교통카드 충전', '경전철역에 원화 현금으로 티머니를 충전하는 기계가 있어요.')])]),
  }},
]

NAMES = {
  'gimhae-late-arrival': {'en': 'Landing late at Gimhae Airport', 'zh-TW': '深夜抵達金海機場', 'ja': '金海空港に夜遅く着いたら', 'ko': '김해공항 밤늦게 도착했을 때'},
}
