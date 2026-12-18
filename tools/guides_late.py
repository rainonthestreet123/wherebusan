"""Arriving late at Gimhae Airport (checked 2026-12-18): last trains and buses, taxi night surcharge, cash.

Times are from the operators' own pages on 2026-12-18 except where a source line says otherwise.
"""

S_BGL = ('Busan-Gimhae Light Rail: first and last trains by station (page updated 2026-12-09)', 'https://www.bglrt.com/00014/00161/00364.web')
S_LIMO = ('Busan City: airport limousine routes and fares from 2026-01-05', 'https://www.busan.go.kr/eng/bsnews01/1714674')
S_TAXI = ('Busan City (13 May 2023): taxi fares and night surcharge from 1 June 2023', 'https://www.busan.go.kr/nbtnewsBU/1565618')
S_VB = ('Visit Busan: travel information (metro hours)', 'https://www.visitbusan.net/index.do?menuCd=DOM_000000204014000000&lang_cd=ko')
S_FX = ('Glasswallet (Aug 2026), citing Visit Busan: Gimhae Airport exchange counter hours', 'https://glasswallet.com/blog/gimhae-airport-exchange-cost-guide')
S_BGLC = ('Creatrip: Gimhae Airport guide 2026 (not a 24-hour airport)', 'https://creatrip.com/en/blog/1435')

GUIDES = [
  {'slug': 'gimhae-late-arrival', 'area': 'gimhae-airport', 'src': [S_BGL, S_LIMO, S_TAXI, S_VB, S_FX, S_BGLC], 'mod': '2026-12-18',
   'aff': ['transfer', 'esim'], 'see': ['gimhae-airport-to-city', 'taxi', 'paying-by-card'], 'tx': {
    'en': dict(
      title='Landing late at Gimhae Airport (2026): last train, last bus, night taxi and cash — Wherebusan',
      desc='Arriving at Busan Gimhae Airport at night: limousines stop around 21:30, the light rail runs to about midnight, taxis add 20–30% after 23:00, and exchange counters close around 21:00.',
      h1='Landing late at Gimhae Airport',
      lead='Short answer: after about 21:30 the airport limousines are gone, so it is the light rail plus metro (until about midnight) or a taxi. Exchange counters are listed as closing around 21:00, so arrive with a card that works or some won. Checked on 18 December 2026.',
      secs=[('What is still running', [
              ('Airport limousine', 'Last bus from the airport about 21:30 (Line 2, Seomyeon) and 21:40 (Line 1, Haeundae).'),
              ('Light rail', 'The Busan–Gimhae Light Rail runs until about midnight. The last train toward Sasang leaves around 00:09.'),
              ('Metro connection', 'Busan Metro runs until about midnight, but the last connecting train at Sasang (Line 2) or Daejeo (Line 3) can leave before your light rail arrives. After about 22:30, check the last metro in a transit app before you set off.'),
              ('The airport closes at night', 'Gimhae is not a 24-hour airport, so plan to leave the terminal rather than wait there for the first train.')]),
            ('Taxi at night', [
              ('Night surcharge', 'Under the fare table Busan introduced in June 2023, taxis add 20% from 23:00 to 04:00 and 30% between midnight and 02:00. The meter adds it automatically.'),
              ('Where', 'Use the official taxi rank outside arrivals and check the meter is on. Card payment is accepted in most taxis.'),
              ('Easier with an app', 'k.ride or Kakao T shows the route and lets you pay by card. Set it up before you fly.')]),
            ('Cash and transport cards', [
              ('Exchange counters', 'The bank exchange counters at Gimhae are listed as closing around 21:00. Do not count on finding one open after a late flight.'),
              ('What to do instead', 'Pay the taxi by card, or use an ATM that accepts foreign cards. Exchange money in town the next day.'),
              ('Transport card top-up', 'Light rail stations have machines that top up a T-money card with Korean won cash.')]),
            ('Best plan by arrival time', [
              ('Before 21:00', 'Limousine or light rail as usual, and exchange a little cash at the airport.'),
              ('21:00–22:30', 'Light rail plus metro still works. Have a card ready because exchange may be closed.'),
              ('After 22:30', 'Taxi or a pre-booked private transfer, especially with big bags or children.')])]),
    'zh-TW': dict(
      title='深夜抵達金海機場（2026）：末班輕軌、末班巴士、深夜計程車與換錢｜Wherebusan',
      desc='晚上到釜山金海機場：機場巴士約 21:30 收班、輕軌開到午夜左右、23:00 後計程車加成 20～30%、換錢所約 21:00 關門。',
      h1='深夜抵達金海機場',
      lead='先說結論：約 21:30 以後機場巴士就沒了，只剩輕軌接地鐵（到午夜左右）或計程車。換錢所約 21:00 關門，請準備能用的信用卡或一點韓元。2026 年 12 月 18 日確認。',
      secs=[('還有哪些交通', [
              ('機場巴士', '機場出發末班約 21:30（2 號線，西面）、21:40（1 號線，海雲臺）。'),
              ('輕軌', '釜山－金海輕軌開到午夜左右，往沙上的末班約 00:09。'),
              ('轉乘地鐵', '釜山地鐵開到午夜左右，但沙上（2 號線）或大渚（3 號線）的末班可能在輕軌到站前就開走了。22:30 以後出發，先用交通 App 查好末班地鐵。'),
              ('機場晚上會關', '金海不是 24 小時機場，不要打算在航廈裡等首班車。')]),
            ('深夜計程車', [
              ('深夜加成', '依釜山 2023 年 6 月起實施的費率，23:00～04:00 加收 20%，午夜到 02:00 加收 30%。跳表會自動計算。'),
              ('在哪搭', '到入境大廳外的正規計程車招呼站，確認有跳表。大部分計程車可刷卡。'),
              ('用 App 比較方便', 'k.ride 或 Kakao T 可以看路線、用卡付款。出發前先設定好。')]),
            ('現金與交通卡', [
              ('換錢所', '金海機場的銀行換錢所標示約 21:00 關門。晚班機抵達時，別指望還有換錢所開著。'),
              ('替代方法', '計程車刷卡，或用接受海外卡的 ATM。隔天再到市區換錢。'),
              ('交通卡儲值', '輕軌站有機器可以用韓元現金儲值 T-money。')]),
            ('依抵達時間怎麼走', [
              ('21:00 以前', '照常搭機場巴士或輕軌，在機場先換一點錢。'),
              ('21:00～22:30', '輕軌接地鐵還來得及。換錢所可能已關，先準備好信用卡。'),
              ('22:30 以後', '搭計程車或預約包車接送，行李多或帶小孩時更推薦。')])]),
    'ja': dict(
      title='金海空港に夜遅く着いたら（2026）：終電・最終バス・深夜タクシー・両替｜Wherebusan',
      desc='夜に釜山・金海空港に着く人へ。リムジンは21:30ごろ終了、軽電鉄は0時ごろまで、23時以降タクシーは20〜30%割増、両替所は21時ごろ閉店。',
      h1='金海空港に夜遅く着いたら',
      lead='結論：21:30ごろを過ぎると空港リムジンはもうなく、軽電鉄＋地下鉄（0時ごろまで）かタクシーになります。両替所は21時ごろに閉まるので、使えるカードか少しのウォンを用意しておきましょう。2026年12月18日に確認しました。',
      secs=[('まだ動いている交通', [
              ('空港リムジン', '空港発の最終は2番線（西面）が21:30ごろ、1番線（海雲台）が21:40ごろ。'),
              ('軽電鉄', '釜山－金海軽電鉄は0時ごろまで。沙上方面の最終は00:09ごろ。'),
              ('地下鉄への乗り換え', '釜山の地下鉄は0時ごろまでですが、沙上（2号線）や大渚（3号線）の最終は軽電鉄が着く前に出てしまうことがあります。22:30以降は、出発前に乗換アプリで最終電車を確認してください。'),
              ('空港は夜閉まる', '金海は24時間空港ではないので、ターミナルで始発を待つのはやめましょう。')]),
            ('深夜のタクシー', [
              ('深夜割増', '釜山で2023年6月から使われている料金表では、23:00〜04:00が20%増し、0時〜2時は30%増し。メーターが自動で加算します。'),
              ('乗り場', '到着ロビーを出た正規のタクシー乗り場から乗り、メーターが動いているか確認を。ほとんどのタクシーでカードが使えます。'),
              ('アプリが楽', 'k.ride や Kakao T ならルートが見えてカード払いもできます。出発前に設定しておきましょう。')]),
            ('現金と交通カード', [
              ('両替所', '金海空港の銀行の両替所は21時ごろまでと案内されています。遅い便では開いている前提にしないでください。'),
              ('代わりに', 'タクシーはカード払い、または海外カード対応のATMを使い、両替は翌日に市内で。'),
              ('交通カードのチャージ', '軽電鉄の駅には、ウォン現金でT-moneyにチャージできる機械があります。')]),
            ('到着時刻別のおすすめ', [
              ('21時前', 'いつも通りリムジンか軽電鉄。空港で少し両替を。'),
              ('21時〜22時半', '軽電鉄＋地下鉄でまだ間に合います。両替所が閉まっていることもあるので、カードを準備。'),
              ('22時半以降', 'タクシーか、予約制の空港送迎。荷物が多いときや子ども連れなら特に。')])]),
    'ko': dict(
      title='김해공항 밤늦게 도착했을 때 (2026): 막차·막버스·심야 택시·환전 — Wherebusan',
      desc='밤에 김해공항 도착: 공항 리무진은 21:30쯤 끝, 경전철은 자정 무렵까지, 23시부터 택시 20~30% 할증, 환전소는 21시쯤 닫아요.',
      h1='김해공항 밤늦게 도착했을 때',
      lead='결론: 21:30쯤 지나면 공항 리무진은 끝나고, 경전철+지하철(자정 무렵까지)이나 택시만 남아요. 환전소가 21시쯤 닫으니 되는 카드나 원화를 조금 챙기세요. 2026년 12월 18일에 확인했어요.',
      secs=[('아직 다니는 교통', [
              ('공항 리무진', '공항 출발 막차가 2번(서면) 21:30쯤, 1번(해운대) 21:40쯤.'),
              ('경전철', '부산김해경전철은 자정 무렵까지 다녀요. 사상 방면 막차는 00:09쯤.'),
              ('지하철 환승', '부산 지하철은 자정 무렵까지지만, 사상(2호선)·대저(3호선) 환승 막차가 경전철 도착 전에 끊길 수 있어요. 22:30 넘어서 출발하면 길찾기 앱으로 막차부터 확인하세요.'),
              ('공항은 밤에 닫아요', '김해는 24시간 공항이 아니라, 터미널에서 첫차를 기다리는 건 안 돼요.')]),
            ('심야 택시', [
              ('심야 할증', '2023년 6월부터 쓰는 부산 요금표 기준으로 23:00~04:00에 20%, 자정~02:00에는 30% 할증이 붙어요. 미터기가 알아서 계산해요.'),
              ('타는 곳', '입국장 밖 정식 택시 승강장에서 타고 미터기가 켜졌는지 확인하세요. 대부분 카드 결제가 돼요.'),
              ('앱이 편해요', 'k.ride나 카카오T는 경로가 보이고 카드로 낼 수 있어요. 출국 전에 깔아두세요.')]),
            ('현금과 교통카드', [
              ('환전소', '김해공항 은행 환전소는 21시쯤까지로 안내돼 있어요. 늦은 비행기면 열려 있을 거라고 기대하지 마세요.'),
              ('대신 이렇게', '택시는 카드로 내거나 해외카드 되는 ATM을 쓰고, 환전은 다음 날 시내에서.'),
              ('교통카드 충전', '경전철역에 원화 현금으로 티머니를 충전하는 기계가 있어요.')]),
            ('도착 시간별 추천', [
              ('21시 전', '평소처럼 리무진이나 경전철. 공항에서 조금 환전.'),
              ('21시~22시 30분', '경전철+지하철로 아직 갈 수 있어요. 환전소가 닫혔을 수 있으니 카드 준비.'),
              ('22시 30분 이후', '택시나 미리 예약한 공항 픽업. 짐이 많거나 아이가 있으면 특히.')])]),
  }},
]

NAMES = {
  'gimhae-late-arrival': {'en': 'Landing late at Gimhae Airport', 'zh-TW': '深夜抵達金海機場', 'ja': '金海空港に夜遅く着いたら', 'ko': '김해공항 밤늦게 도착했을 때'},
}
