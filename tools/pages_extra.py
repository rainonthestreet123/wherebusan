"""Contact and privacy page copy, footer links (checked 2026-12-11)."""

FOOT = {
    'en': ('Contact', 'Privacy', 'Toilet data: Busan City open data (data.go.kr). Map © OpenStreetMap contributors, OpenMapTiles, OpenFreeMap.'),
    'zh-TW': ('聯絡我們', '隱私權', '廁所資料：釜山市公開資料（data.go.kr）。地圖 © OpenStreetMap 貢獻者、OpenMapTiles、OpenFreeMap。'),
    'ja': ('お問い合わせ', 'プライバシー', 'トイレのデータ：釜山市公開データ（data.go.kr）。地図 © OpenStreetMap 貢献者、OpenMapTiles、OpenFreeMap。'),
    'ko': ('문의하기', '개인정보 안내', '화장실 데이터: 부산시 공공데이터(data.go.kr). 지도 © OpenStreetMap 기여자, OpenMapTiles, OpenFreeMap.'),
}

CONTACT = {
    'en': dict(title='Contact Wherebusan', desc='Send a question, a wrong place or an idea to Wherebusan.', h1='Contact us',
               lead='A toilet that is closed, a place that is wrong, or an idea for the site: tell us here. We read every message.',
               msg='Your message', reply='Email or LINE ID if you want an answer (optional)', send='Send',
               ok='Thank you! Your message has been sent.', short='Please write a little more.', limit='You have sent several messages today. Please try again tomorrow.', fail="Couldn't send. Please try again in a moment."),
    'zh-TW': dict(title='聯絡 Wherebusan', desc='向 Wherebusan 提問、回報錯誤地點或提供建議。', h1='聯絡我們',
               lead='廁所沒開、地點有錯，或對網站有想法，都可以在這裡告訴我們。每則訊息我們都會看。',
               msg='你的訊息', reply='想收到回覆的話，留下 Email 或 LINE ID（可不填）', send='送出',
               ok='謝謝！訊息已送出。', short='請再多寫一點。', limit='今天已經送出好幾則訊息了，請明天再試。', fail='傳送失敗，請稍後再試。'),
    'ja': dict(title='Wherebusan へのお問い合わせ', desc='Wherebusan への質問、場所の間違い、アイデアはこちらから。', h1='お問い合わせ',
               lead='トイレが閉まっていた、場所が違う、サイトへのアイデアなど、ここから送ってください。すべて読んでいます。',
               msg='メッセージ', reply='返信がほしい場合はメールか LINE ID（任意）', send='送信',
               ok='ありがとうございます！送信しました。', short='もう少し詳しく書いてください。', limit='今日はたくさん送っていただきました。また明日お願いします。', fail='送信できませんでした。少ししてからもう一度お試しください。'),
    'ko': dict(title='Wherebusan 문의하기', desc='Wherebusan에 질문, 잘못된 장소, 아이디어를 보내 주세요.', h1='문의하기',
               lead='화장실이 닫혀 있었거나, 위치가 틀렸거나, 사이트에 바라는 점이 있으면 여기로 보내 주세요. 모두 읽어요.',
               msg='문의 내용', reply='답장을 받고 싶으면 이메일이나 카카오톡·LINE ID (선택)', send='보내기',
               ok='고마워요! 문의가 전송됐어요.', short='조금만 더 자세히 적어 주세요.', limit='오늘은 문의를 여러 번 보내셨어요. 내일 다시 부탁해요.', fail='전송에 실패했어요. 잠시 후 다시 해 주세요.'),
}

PRIVACY = {
    'en': ('Privacy', [
        ('Your location', 'Finding toilets near you happens on your phone. Your location is only sent to us when you report a place, and then only that spot\'s coordinates.'),
        ('Reports', 'A report stores the place type, its coordinates, the photo you took and the time. Photos are used only to check reports and are not shown publicly. Each report appears on the map only after we check it.'),
        ('Abuse limits', 'We do not store your IP address. Instead we keep pseudonymous codes made with a secret key on our server: one to limit spam, different for each feature and each day, which we clear every day once it is 48 hours old; and one per place, so the same person can\'t rate a place twice, which we keep as long as that rating stays. Without the key the codes can\'t be turned back into an IP address, and ratings of different places can\'t be linked to each other. People on the same Wi-Fi may be treated as one person.'),
        ('Messages', 'Contact messages are stored with the reply address you choose to give, and used only to answer you.'),
        ('No accounts', 'There is no sign-up. Your language choice is kept in your own browser. The map loads from OpenFreeMap. Booking links (Klook, KKday) go through our affiliate partner Travelpayouts, which tells the shop the visit came from us.'),
        ('Visit counts', 'We count page views by day, page and country, where a visit came from (only the kind of site, such as a search engine or an AI assistant, never the full address), and how often each booking link is clicked and on which page. No cookies are set and no IP address is stored. Cloudflare Web Analytics measures page speed and visits the same cookie-free way.'),
        ('Alerts', 'If you sign up for an alert, we store only your email and language, and use them only to send that alert.'), ('Retention', 'Report photos are deleted automatically after 90 days, and location and device data (EXIF) is stripped on your phone before upload. Messages and alert sign-ups are deleted once they have served their purpose.'), ('Transfers abroad', 'The site and its data are stored on servers of Cloudflare, a US company. Send privacy questions through the contact form and the operator will reply.'), ('Delete', 'Want something removed? Send us a message from the contact page.')]),
    'zh-TW': ('隱私權', [
        ('你的位置', '找附近廁所的計算在你的手機上完成。只有在你回報地點時，才會把該地點的座標傳給我們。'),
        ('回報', '回報會儲存地點種類、座標、你拍的照片和時間。照片只用來確認回報，不會公開顯示。每則回報經過確認後才會出現在地圖上。'),
        ('防止濫用', '我們不保存 IP 位址，而是用伺服器上的密鑰產生化名代碼：一種用來限制垃圾訊息，每個功能、每天都不同，超過 48 小時的代碼每天清除；另一種每個地點都不同，用來防止同一人重複評價同一地點，在該評價存在期間保存。沒有密鑰就無法把代碼還原成 IP 位址，不同地點的評價也無法互相連結。使用同一個 Wi-Fi 的人可能會被視為同一人。'),
        ('訊息', '聯絡訊息會和你自願留下的回覆方式一起儲存，只用來回覆你。'),
        ('不用註冊', '不需要註冊。語言設定只存在你的瀏覽器裡。地圖由 OpenFreeMap 載入。訂購連結（Klook、KKday）會經過合作夥伴 Travelpayouts，讓商家知道你是從本站過去的。'),
        ('瀏覽統計', '我們只依日期、頁面和國家統計瀏覽次數、從哪類網站進來（只記搜尋引擎或 AI 助理等類別，不記完整網址），以及每個訂購連結在哪個頁面被點擊了幾次。不使用 Cookie，也不保存 IP 位址。Cloudflare Web Analytics 也以同樣不用 Cookie 的方式統計速度與造訪。'),
        ('通知登記', '登記通知時只會儲存你的 email 和語言，只用來寄送那則通知。'), ('保存期間', '回報照片 90 天後自動刪除，照片中的位置與裝置資訊（EXIF）會在上傳前於手機端移除。詢問與通知登記在用途完成後刪除。'), ('境外傳輸', '網站與資料存放在 Cloudflare（美國公司）的伺服器。個資相關問題請透過聯絡我們詢問，由營運者回覆。'), ('刪除', '想刪除資料嗎？請從聯絡頁面告訴我們。')]),
    'ja': ('プライバシー', [
        ('現在地', '近くのトイレを探す計算はスマホの中で行います。現在地が送られるのは、場所を報告したときのその地点の座標だけです。'),
        ('報告', '報告では、種類・座標・撮った写真・時刻を保存します。写真は報告の確認だけに使い、公開しません。報告は確認してから地図に表示します。'),
        ('不正防止', 'IP アドレスは保存しません。代わりにサーバー上の秘密鍵で作った仮名コードを使います。スパム対策用のコードは機能ごと・日ごとに異なり、48時間を過ぎたものを毎日消去します。同じ人が同じ場所を二度評価しないためのコードは場所ごとに異なり、その評価が残っている間だけ保存します。鍵がなければコードを IP アドレスに戻せず、別の場所の評価どうしを結びつけることもできません。同じ Wi-Fi を使う人は同じ人として扱われることがあります。'),
        ('お問い合わせ', 'お問い合わせは、任意で書いていただいた返信先と一緒に保存し、返信のためだけに使います。'),
        ('登録なし', '登録は不要です。言語の設定はお使いのブラウザにだけ保存します。地図は OpenFreeMap から読み込みます。予約リンク（Klook・KKday）はアフィリエイト提携先 Travelpayouts を通り、当サイトから来たことがお店に伝わります。'),
        ('アクセス集計', 'ページの表示回数を日付・ページ・国ごとに、どこから来たか（検索エンジンやAIアシスタントなどサイトの種類だけで、URLは記録しません）、予約リンクがどのページで何回クリックされたかと合わせて数えています。Cookie は使わず、IP アドレスも保存しません。Cloudflare Web Analytics も同じく Cookie なしで表示速度と訪問を計測します。'),
        ('通知の登録', '通知を登録すると、メールアドレスと言語だけを保存し、その通知を送るときだけ使います。'), ('保存期間', '投稿写真は90日後に自動で削除し、写真の位置・端末情報（EXIF）はアップロード前にスマホ側で削除します。お問い合わせと通知登録は目的を終えたら削除します。'), ('国外移転', 'サイトとデータは Cloudflare（米国法人）のサーバーに保存されます。個人情報に関するお問い合わせは、お問い合わせフォームから運営者が対応します。'), ('削除', '削除してほしいものがあれば、お問い合わせページから連絡してください。')]),
    'ko': ('개인정보 안내', [
        ('내 위치', '주변 화장실 계산은 내 폰 안에서 해요. 위치가 우리에게 오는 건 제보할 때 그 장소의 좌표뿐이에요.'),
        ('제보', '제보에는 장소 종류, 좌표, 찍은 사진, 시간이 저장돼요. 사진은 제보 확인에만 쓰고 공개하지 않아요. 제보는 확인한 뒤에 지도에 올라가요.'),
        ('도배 방지', 'IP 주소는 저장하지 않아요. 대신 서버 비밀키로 만든 가명 코드를 써요. 도배 방지용 코드는 기능마다·날마다 다르고, 48시간이 지난 건 매일 지워요. 같은 사람이 같은 장소를 두 번 평가하지 못하게 하는 코드는 장소마다 다르고, 그 평가가 남아 있는 동안만 보관해요. 비밀키 없이는 코드를 IP 주소로 되돌릴 수 없고, 다른 장소의 평가끼리 이을 수도 없어요. 같은 와이파이를 쓰는 사람은 한 사람으로 처리될 수 있어요.'),
        ('문의', '문의는 직접 적어 주신 답장 주소와 함께 저장하고, 답장할 때만 써요.'),
        ('가입 없음', '가입이 필요 없어요. 언어 설정은 내 브라우저에만 저장돼요. 지도는 OpenFreeMap에서 불러와요. 예약 링크(Klook·KKday)는 제휴사 Travelpayouts를 거쳐서, 우리 사이트에서 왔다는 게 판매처에 전달돼요.'),
        ('방문 집계', '페이지 조회 수를 날짜·페이지·국가별로, 어디서 들어왔는지(검색엔진·AI 비서 같은 사이트 종류만, 전체 주소는 안 남김), 예약 링크가 어느 페이지에서 몇 번 눌렸는지와 함께 세요. 쿠키는 쓰지 않고 IP 주소도 저장하지 않아요. Cloudflare Web Analytics도 같은 방식으로 쿠키 없이 속도와 방문을 재요.'),
        ('알림 신청', '알림을 신청하면 이메일 주소와 언어만 저장하고, 그 알림을 보낼 때만 써요.'), ('보관 기간', '제보 사진은 90일 뒤 자동으로 지우고, 사진의 위치·기기 정보(EXIF)는 올리기 전에 폰에서 지워요. 문의와 알림 신청은 목적을 다하면 지워요.'), ('국외 이전', '사이트와 데이터는 Cloudflare(미국 법인) 서버에 저장돼요. 개인정보 문의는 문의하기로 보내 주시면 운영자가 답해요.'), ('삭제 요청', '지우고 싶은 게 있으면 문의하기로 알려 주세요.')]),
}
