# 40. OBD ポートで ADAS 信号（先行車距離・AEB/FCW 状態）が見えるか — 実測・ゲートウェイ方針・後付け機器事例

- 調査日: 2026-11-28
- 論点: B-18。16 §4-1 の空白（OBD 可視性の車種別一次資料）を、(1) 実測報告、(2) メーカー別ゲートウェイ方針（国内の OBD 検査制度を含む）、(3) 後付け車載器・OEM API の事例で埋める
- 既存調査との関係: 16 §2.2（Ford GWM、VW J533、FCA SGW の概要、Kia Carnival の ADAS ECU）、25（R155/R156 と後付け機器）、06（テレマティクス産業事例）は除外した。既出 URL（toyota-dsu-reroute-harness、commaai/opendbc、mlit.go.jp OBD_Inspection_System.html）は再掲のみ（件数外）
- ソース件数: 新規（本文確認）7件／新規（抜粋のみ）36件／既出の再掲 3件
- 確認方法: WebFetch は github.com のみ成功。arxiv.org・eur-lex・mlit.go.jp・csselectronics.com・geotab.com・smartcar.com・developer.tesla.com・hackaday.com・carloop.github.io・community.autopi.io・par.nsf.gov・dbcutility.com・klavkarr.com ほか多数が名前解決失敗（ISSUES I-01 継続）。本文確認は GitHub 上の 7 件のみで、それ以外は WebSearch の検索結果抜粋のみ
- 効く層: L0（入力・可用性）、L1

## 2. エグゼクティブサマリー

- 「OBD-II ポート（pin 6/14）で先行車距離・相対速度・AEB/FCW フラグが見えた／見えなかった」と車種を特定して直接報告した一次資料は、日英とも見つからなかった。16 §4-1 の空白は埋まっていない。
- 一方、間接証拠は一貫して「ADAS・レーダ系は OBD バスとは別のバスにある」方向を示す。Hyundai Kona EV（CAN FD）は ADAS ECU が OBD バス（bus 0）ではなく別バス（bus 1）で応答した（openpilot issue #32070、本文確認）。Toyota はレーダ/DSU 側ハーネスで取得する実装（openpilot wiki、本文確認）。
- Honda の Bosch レーダ車は、レーダが物体データを出力せずカメラ経由で指令を受けるとの記載があり（openpilot wiki、本文確認）、そもそも CAN に先行車距離が無い車種がある。
- ゲートウェイについては、FCA・日産・Honda・Mercedes・Toyota の SGW 解説があるが、遮断対象は主に書込み・診断要求（特殊機能・コーディング等）として記述され、受信ブロードキャストの可否を明記した公式資料は無い（全て抜粋のみ）。
- 国内の OBD 検査（特定 DTC）は診断データの読取りが対象で、常時接続の機器は検査時に外す前提と読める（国土交通省ページの抜粋）。
- 後付け機器では、ADAS 信号を得た公開事例はいずれも OBD 経由ではなく、ハーネス割込み（comma）、後付けセンサ（Geotab＋Mobileye）、OEM クラウド（Geotab×Ford、High Mobility の状態フラグ）だった。Smartcar の信号スキーマには ADAS グループが無い。
- 【推察】12 の L0 は「OBD 単独で ADAS 信号が取れる」を既定にせず、車種ごとの実車確認、または ADAS バスへの割込み（ハーネス）／OEM 連携を前提にすべきである。

## 3. 主要知見

凡例: 本文＝WebFetch で本文を読んだ。抜粋＝検索結果の抜粋のみ（本文未読）。

### 3.1 実測・コミュニティ報告（サブ論点 1）

[1] openpilot issue #32070「Dashcam Mode car unrecognized」— commaai コミュニティ、2024、GitHub issue、https://github.com/commaai/openpilot/issues/32070（本文）
- 事実: Hyundai Kona EV 第2世代（HDA2、CAN FD）で ECU ファームウェア照会を OBD バス（bus 0）と非 OBD バス（bus 1）で実行し、応答は bus 1 側だった。ADAS カメラはフロー制御フレームを待っている可能性が疑われた。どの ADAS 信号が OBD バスに出るかの一覧は無い。
- 示唆: 【推察】この車では ADAS 側の ECU に OBD バスとは別経路で到達する。直接証明ではない。

[2] openpilot wiki「Toyota-Lexus」（特定リビジョン）— コミュニティ、年不明、wiki、https://github.com/commaai/openpilot/wiki/Toyota-Lexus/8339029d22874b1556325a04a677125b5983dbfb（本文）
- 事実: Camry 2018〜20 ではレーダがアクセル・ブレーキを直接制御し、レーダを外すとレーダ点列と ACC が消える。25 mph 未満ではレーダメッセージが途切れる。TSS-P 車では DSU が AEB と縦制御を担う。
- 示唆: レーダ/AEB メッセージは CAN に存在するが、取得位置はレーダ/DSU ハーネスである。OBD ピンで見える根拠ではない。

[3] openpilot wiki「Honda-Acura」— コミュニティ、年不明、wiki、https://github.com/commaai/openpilot/wiki/Honda-Acura（本文）
- 事実: Bosch レーダ車では、レーダは前面カメラから指令と映像由来の入力を受け、Nidec と異なり物体データを出力しない。OBD への言及は無い。
- 示唆: 【推察】Bosch レーダ搭載の Honda では、取得位置にかかわらず先行車距離が CAN に出ていない可能性がある（「見えない」ケース）。

[4] openpilot wiki「Honda Bosch-C」— コミュニティ、年不明、wiki、https://github.com/commaai/openpilot/wiki/Honda-Bosch%E2%80%90C（本文）
- 事実: 約2023年以降の Honda（11代目 Accord など）は新しい harness が要る。harness は車両の Bosch-C コネクタと comma の間の信号に割り込む。OBD-C ケーブルは Comma 3X キットに付属するが必須ではなく、主な効果は電源挙動（停車中のスリープ・起動の速さ）である。
- 示唆: 【推察】Honda でも ADAS の入出力はカメラ側コネクタへの割込みで扱われ、OBD は電源・診断用途の位置づけである。

[5] openpilot wiki「Troubleshooting」— コミュニティ、年不明、wiki、https://github.com/commaai/openpilot/wiki/Troubleshooting（本文）
- 事実: 「radar error」はレーダが載るバスを受信できていない状態（多くは接続不良）とされる。
- 示唆: 弱い証拠。レーダ交通がハーネス経由のバスに載ることを示す程度。

[6] kostaszaf/can-gateway-sniffer — 個人、GitHub、https://github.com/kostaszaf/can-gateway-sniffer（本文）
- 事実: Audi Q3 F3（2019）の VW グループ J533 ゲートウェイは 5 本のバス（extended、convenience、drivetrain、diagnostic、infotainment）を持ち、標準 OBD PID は diagnostic バスから得られる。ADAS バスの記載は無い。
- 示唆: 16 §2.2（VW J533）の補強。ADAS は diagnostic バスに載らない構成である。

[7] Toyota の TSK/SecOC 解説（optskug/docs「Sword in Rock」）— コミュニティ、年不明、https://github.com/optskug/docs（本文。全 204,752 文字のうち先頭 100,000 文字のみ）
- 事実: TSK（ECU Security Key）と SecOC により STEERING_LKA が 5→8 バイトに拡大し、単純チェックサムが 4 バイトの認証コードに置換された。鍵は車両固有で、2022年以降は既存エクスプロイトを防ぐチップに更新された疑いが強いとある。OBD から見えるメッセージの一覧は読んだ範囲に無い。
- 示唆: 【推察】受信専用の予兆検知では、認証コードが付いても内容が読めなくなるわけではないと思われるが、本文では確認していない。

[8] Wang, Gunter, Nice, Work「Estimating adaptive cruise control model parameters from on-board radar units」— 2019、arXiv、https://arxiv.org/pdf/1911.06454（抜粋）
- 事実: 2019年式の ACC 搭載 SUV で、速度・車間・相対速度を車両 CAN 経由で工場出荷レーダから記録し、GPS との誤差（車間 0.70 m、速度 0.20 m/s）を報告している。接続位置（OBD か直接タップか）は抜粋に無い。
- 示唆: 先行車距離・相対速度が ACC 車の CAN 信号として存在する直接の根拠。到達経路は未確定。

[9] 同グループの高速道路コントローラ論文（題名・著者は未確認）— 年不明、par.nsf.gov、https://par.nsf.gov/servlets/purl/10385361（抜粋）
- 事実: comma の panda を OBD-II ポートともう2つの CAN 周辺に接続。標準 OBD-II ポートは特定センサのタイムリーな読取りに向かないとする記述がある。読取り専用試験の焦点は前方レーダで、先行車速度は後続車の CAN から再構成した。
- 示唆: 【推察】[8] と同じ研究グループとみられるが、レーダフレームが OBD コネクタに出たかは抜粋では決まらない。

[10] ACC データセット（Vanderbilt ほか）— 年不明、https://acc-dataset.github.io/datasets（抜粋）、openACC https://arxiv.org/pdf/2004.06342（抜粋）
- 事実: 後続車の CAN 経由で工場出荷レーダの速度・車間・相対速度を直接記録（2019年式 ACC 車）。openACC は異なるメーカー22台（記録方法は未確認）。
- 示唆: レーダ由来信号を含む CAN ログの入手先。OBD 到達性の証明ではない。

[11] Tesla サービスブルテン CD-20-17-001「Model 3/Y Third-Party CAN Bus Interface」R4 — Tesla、2024-08、https://service.tesla.com/docs/ServiceBulletins/External/CD/CD-20-17-001_Model_3Y_Third-Party_CAN_Bus_Interface_R4.pdf（抜粋）
- 事実: 欧州・アジア太平洋（韓国・台湾を除く）の Model 3/Y で pin 6/14 が 500 kbps のサードパーティ CAN インタフェースとして使える。Model 3 はファームウェア 2020.36 以降が必要で、Tesla はサードパーティ接続を保証しない。付録の信号表はタクシーメーター向けで、内容は未確認。
- 示唆: メーカー公式に OBD の CAN 開放を明示した例。ADAS 信号の有無は未確認。

[12] AutoPi コミュニティ「What to do if CAN Recorder doesn't return anything」— 年不明、フォーラム、https://community.autopi.io/t/what-to-do-if-can-recorder-doesnt-return-anything/761（抜粋）
- 事実: OBD ポートは診断用 D-CAN にのみ到達し、他は IGPM ゲートウェイの背後との記述。車種は未確認。
- 示唆: 【推察】IGPM の名称から Hyundai/Kia 車とみられる。逸話レベル。

[13] Carloop コミュニティ「When the main CAN bus is not on the OBD-II port」— 年不明、フォーラム、https://carloop.github.io/community/t/when-the-main-can-bus-is-not-on-the-obd-ii-port/116.html（抜粋）
- 事実: VW では米国向け輸出車のみ、OBD-II CAN を外部に出すゲートウェイ ECU があり、その範囲のメッセージのみがコネクタに開放される。ADAS の記載は無い。

[14] Hackaday「ESP32 used as wireless CAN bus reader」— 2023-11-22、記事、https://hackaday.com/2023/11/22/esp32-used-as-wireless-can-bus-reader（抜粋）
- 事実: 全ての CAN 車が OBD-II ポートに CAN を出すわけではなく、近年の車は主要ネットワークとポートの間にゲートウェイがある。車種は未特定。

[15] Home Assistant フォーラム「Decoding my Toyota's CAN bus from scratch…」— 年不明、フォーラム、https://community.home-assistant.io/t/project-decoding-my-toyotas-can-bus-from-scratch-to-rebuild-the-factory-app-read-only-in-ha/1020667（抜粋）
- 事実: ボディ系バス（室内灯・ワイパー等）は診断コネクタに配線されていない。ADAS の記載は無い。車種は不明の Toyota。

[16] DBC Utility「OBD-II port pinout, buses and secure gateways」— ベンダーブログ、年不明、https://dbcutility.com/blog/obd2-port-pinout-buses-secure-gateway/（抜粋）
- 事実: ポートは診断のみを転送するゲートウェイの背後にあることが多く、OBD-II 要求に応答しない静かなポートはゲートウェイ背後の可能性が高い、との一般論（ベンダー資料）。

### 3.2 メーカー別ゲートウェイ方針・国内 OBD 検査（サブ論点 2、全て抜粋）

[17] 国土交通省「OBD検査 利用者向け案内」— 2024〜25年頃、公的ページ、https://www.mlit.go.jp/jidosha/jidosha_OBD_user.html（抜粋）
- 事実: 対象は令和3年10月1日以降のフルモデルチェンジ車（輸入車は令和4年10月1日以降）。検査用スキャンツールをデータリンクコネクタに接続して特定 DTC の有無を確認する。ドライブレコーダー等のコネクタ接続機器は事前に外す必要がある。
- 示唆: 【推察】公式に OBD で流通する情報は特定 DTC（診断）であり、ブロードキャスト利用は想定外。常時接続の後付け機器は検査時に外す運用になる。

[18] 国土交通省「特定DTC照会アプリ資料」— 2023〜25年頃、PDF、https://www.mlit.go.jp/jidosha/content/001707701.pdf（抜粋）
- 事実: 「OBD検査」と「OBD確認」の2モードがある。指定工場が OBD 検査を行うと保安基準適合証を交付でき、認証工場が OBD 確認を行うと原則として車検場での OBD 検査が省略される。SGW の認証方式には触れていない。

[19] 国土交通省 OBD検査 関連通達（A02）— 2023〜24年、PDF、https://www.mlit.go.jp/jidosha/content/OBDkensa-regulations_A02.pdf（抜粋）
- 事実: 2023年9月にプレ運用が通知され、2024年10月から本格開始とされている。技術要件は未確認。

[20] 国土交通省 OBD 検査関連資料 — 2020年代、PDF、https://www.mlit.go.jp/common/001234175.pdf（抜粋）
- 事実: OBD は ECU 内の故障診断で、記録された DTC をスキャンツールで読む。2021年10月以降の新型乗用車を対象に特定 DTC による検査を検討中との記載。信号可視性ではなく DTC の資料。

[21] 日産 FAQ（OBD検査）— 日産自動車、2024〜25年頃、https://faq2.nissan.co.jp/faq/show/81880（抜粋）
- 事実: 2024年10月1日から車検時に特別な診断機を使う OBD 検査が始まり、輸入車は2025年10月1日から。SGW の仕様はここからは読み取れない。

[22] Autel 日本語資料（日産 SGW）— Autel（診断機メーカー）、2023-11、PDF、https://www.autel.com/jp/u/cms/wwwjp/202311/06065940lqnv.pdf（抜粋）
- 事実: 日産の SGW はサイバー攻撃から車両ネットワークを守る機能で、セキュリティモード中は特殊機能・アクティブテスト・コーディング・プログラミング等のコマンドがブロックされ応答しない。アクセス権の取得は有料（18.8米ドルとの記載、2023年11月時点）。
- 示唆: 【推察】遮断されるのは能動要求（診断コマンド）で、受信ブロードキャストの扱いは記載無し。

[23] Autel の日産 Central Gateway 認可ニュース — moomoo 転載、年次未確認、https://moomoo.com/news/post/38507331/autel-approved-for-nissan-central-gateway-access（抜粋）
- 事実: 日産も SGW を実装。対象は北米の Sentra（2020〜）・Pathfinder（2022〜）・Rogue（2021〜）等と記載。国内車種への適用は不明。

[24] Hunter Engineering「Secure Gateway ハンドアウト」Rev A 2026-07、PDF、https://globalassets.hunter.com/download/assets/AH08640-00_SecureGateway-Handout_%28RevA_07-26%29.pdf/cfce70107aeb11f1b2450a4934c9f094（抜粋）
- 事実: Honda 2022年以降は AutoAuth が必要。遮断範囲は不明。

[25] Honda TechInfo（診断ツール情報）— American Honda、https://techinfo.honda.com/Rjanisis/pubs/web/RJAAI001_TOOLS_INFO.htm（抜粋）
- 事実: i-HDS は PC と Honda のスキャンツールでのみ動作すると案内。日本の整備情報とは別系統。SGW の記述は抜粋に無い。

[26] Bosch Diagnostics「Secure Gateway」— Bosch、年次未確認、https://boschdiagnostics.com/node/69（抜粋。題名と URL のみ確認、本文内容は不明）

[27] Astemo HDM-350 機能表（トヨタ）— Astemo、2026-05-19版、PDF、https://www.aftermarket.astemo.com/japan/ja/automotive/assets/docs/HDM-350_2026-05-19.pdf（抜粋）
- 事実: トヨタ車の一部は CAN FD ECU が対象外。Phase6 表記の車両は故障コードの読取・消去までの対応。
- 示唆: 【推察】CAN FD 化した新世代トヨタ車は市販診断機から見えにくい。DLC3 経由の DoIP・SGW は未確認。

[28] Toyota Technical Review Vol.71 — トヨタ、年次未確認、https://global.toyota/pages/global_toyota/mobility/technology/toyota-technical-review/TTR_Vol71_J.pdf（抜粋）
- 事実: 車両データを使った診断技術の特集。DLC3・認証の詳細は含まれない。本テーマへの寄与は小さい。

[29] ISO 13400-2:2025（DoIP 輸送層）— ISO、2025-06、https://www.iso.org/standard/13400-2（抜粋）
- 事実: オプションとして DoIP entity の状態監視・TLS・ファイアウォール機能がある。
- 示唆: 【推察】DoIP は診断用のポイントツーポイント通信で、ブロードキャスト流通の仕組みではない。

[30] US 特許 10,404,709（OBD ポート用セキュリティゲートウェイモジュール）— 2019年付与、https://uspto.report/patent/grant/10404709（抜粋）
- 事実: OBD 側 CAN と車内 CAN の間に直列に入り、OBD 側メッセージを許可 CAN ID の辞書と照合してから通す。方向は OBD から車内への書込み制限で、車内から OBD への流出は不明。

[31] Mercedes hacking docs（コミュニティ）— Xplatforms、非公式、https://uithub.com/Xplatforms/mercedes-hacking-docs（抜粋）
- 事実: OBD-II ポートは EIZ か SAM でフィルタされるが、全 CAN の読出しは可能で書込みが制限される、という記述。
- 示唆: 【推察】Mercedes では ADAS 関連ブロードキャストが OBD に流れる可能性があるが、非公式で年式・車種不明。裏取り前の採用は避ける。

[32] 「XENTRY and OBD II Go Deep」— 技術記事、2018、https://automotivetechinfo.com/wp-content/uploads/2019/01/XENTRY-and-OBD-II-Go-Deep.pdf（抜粋）
- 事実: 市販 OBD-II スキャンツールは、どのメーカーでもエンジン・変速機系ネットワークへのアクセスが限定的、という趣旨。

[33] Klavkarr「Understanding the Secure Gateway」— 診断機販売業者ブログ、年次未確認、https://www.klavkarr.com/blog/56-understanding-secure-gateway（抜粋）
- 事実: SGW は OBD ポートと ECU の間のフィルタ。Mercedes は Xentry Lock と Seed & Key、Toyota は Techstream 認証で保護されるとの二次情報。実装によってはメーカーサーバが許可を判断する。

[34] FenderBender「How ADAS calibration can be hampered by secured gateways」— 業界誌、年次未確認、https://www.fenderbender.com/home/article/33035698/how-adas-calibration-can-be-hampered-by-secured-gateways（抜粋）
- 事実: Chrysler（FCA）は OBD2 コネクタの前段にゲートウェイを置いた最初期の OEM の一つで、ファイアウォールとして働く。SGW があると社外ツールは「No Communication」等になることがある。Toyota/Honda は記事から確認できない。
- 示唆: 【推察】FCA 系は後付け機器の対象外にすべき。

### 3.3 後付け車載器・テレマティクス・OEM API（サブ論点 3、全て抜粋）

[35] comma blog「Our hardware future」— comma.ai、年不明、https://blog.comma.ai/our-hardware-future/（抜粋）
- 事実: 車載ハーネスは既存 ADAS カメラと車両側の間に入り既定ではパススルー。OBD-C から OBD-II ポートの CAN にもアクセスできる、との抜粋。
- 示唆: 【推察】OBD-II の CAN と ADAS カメラ側の CAN は別経路で、ハーネスは両方に入るために作られている。

[36] CSS Electronics「Log OBD2 data」（CANedge）— 製品ドキュメント、https://canlogger.csselectronics.com/canedge-getting-started/ce2/record-data/obd2-data（抜粋）
- 事実: OBD2 は on-request 方式で生 CAN と対照的。CANedge を OBD2 ポートに挿すと多くの車で生 CAN を記録し始めるが、古い車は非対応のことがあり、新しい車ではゲートウェイ等で CAN アクセスがブロックされる例がある。ADAS の明示は無い。

[37] Geotab ブログ（Mobileye 連携の衝突警告、GO7＋IOX-CAN）— Geotab、https://www.geotab.com/blog/self-driving-car-technology-impacts-safety/（抜粋、ベンダー主張）
- 事実: GO7 が別途接続した Mobileye 機器から前方衝突警告等を取得する。OBD 経由ではない。

[38] Geotab「Ford OEM collision risk」— Geotab、https://support.geotab.com/product-updates/ford-oem-collision-risk（抜粋）
- 事実: OEM パートナーの ADAS データを安全スコアの補助として取り込む。Ford は後付けデバイス無しで必要なデータ標準を満たした最初の OEM とされる。
- 示唆: 【推察】ADAS イベントは OBD 差し込み型ではなく OEM クラウド経由で取得されている。

[39] Tesla Fleet Telemetry「Available Data」— Tesla、https://developer.tesla.com/docs/fleet-api/fleet-telemetry/available-data（抜粋）
- 事実: 車両状態を約 500 ms 周期で配信。検索で確認できた ADAS 関連項目は走行距離系のみ。FCW・AEB・先行車距離の項目名は未確認（proto ファイル未読）。

[40] Smartcar「Signals schema」— Smartcar、https://smartcar.com/docs/api-reference/signals/schema（抜粋）
- 事実: 信号グループは Closure、Diagnostics、Motion、Odometer、Surveillance ほか17種で、ADAS（衝突警告・AEB）のグループは無い。

[41] High Mobility「Auto API ADAS」— High Mobility、https://docs.high-mobility.com/api-references/code-references/node-js/auto-api/adas（抜粋）
- 事実: forwardCollisionWarningSystem は active/inactive の状態フラグで、作動イベントではない。
- 示唆: 【推察】OEM API の粒度は on/off 状態にとどまり、予兆検知の入力には不足。

[42] ドコモ通信型 OBD 端末（モノイスト）— 2015、https://monoist.itmedia.co.jp/mn/articles/1505/18/news025.html（抜粋）
- 事実: 取得予定項目は GPS、3軸加速度、バッテリー電圧、車速、冷却水温、瞬間燃費等で、ADAS 項目は無い。補足として ZMP CarTomoUP PRO カタログ（2020、https://www.zmp.co.jp/__/download/5e842c67a968180dd31fde36/Catalog-CarTomoUP-PRO-200327.pdf、抜粋のみ・件数外）は「OBDII 情報と流れる全 CAN 情報」を取得できると記す。
- 示唆: 【推察】国内の OBD 型端末は公開仕様上 ADAS を取得項目に挙げない。「全 CAN 情報」の範囲は車種依存で実測が必要。

### 3.4 補助情報（件数外・誤警報関連の新規候補）

- Chalmers 修士論文（都市バスの AEB 誤作動検出、2026年とされるが日付不明）https://odr.chalmers.se/bitstreams/11261616-225a-4e68-9d5b-89b47245a7e2/download（抜粋）。オランダ下院文書 2026D53459（TNO R11852、誤ブレーキのレビュー）https://www.tweedekamer.nl/downloads/document?id=2026D53459（抜粋、内容未確認）。いずれも B-18 の直接ソースではないため件数に含めない。

## 4. 統合アーキテクチャ（12）への反映点

- L0（入力・可用性）: 取得経路を「OBD 直結」「ADAS バス割込み（ハーネス）」「OEM 連携（クラウド／車載 API）」の3経路に分けて設計し、車種ごとに可視性を実車で記録する工程（バス別ログ）を前提条件にする【推察】。OBD 単独を既定にしない。
- L0: Honda Bosch レーダ型のように物体データが CAN に出ない車種があるため、先行車距離が無い場合のフォールバック（自車の縦挙動のみの特徴量）を L1 に用意する【推察】。
- L1: 信号の有無を車種別の「利用可能信号表」として管理し、欠測を明示的に扱う（欠測フラグ入力）【推察】。
- L6（法規・運用）: 国内 OBD 検査では、常時接続機器は検査時に取り外す前提と読めるため、取り外し運用と受信専用の担保（25 の CAN TX 遮断案）を併記する【推察】。

## 5. 課題・ギャップ

1. 車種を特定して「OBD pin 6/14 で ADAS 信号が見えた／見えない」と測った一次報告は未発見（日英とも）。
2. 本文を読めたのは GitHub 上の 7 件のみ。メーカー・国交省・フォーラムは全て抜粋で、遮断範囲（書込みのみか、読出しも含むか）が確認できていない。
3. Toyota DLC3 の CAN FD/DoIP、Subaru、Mazda、UN R155 の diagnostics 条項は未調査。
4. Tesla の vehicle_data.proto（ADAS 項目）、Geotab の Ford データ項目は未確認。
5. 日本語の実測ブログ・フォーラム報告は見つからなかった（公式資料のみ）。
6. [26] Bosch Diagnostics は題名と URL のみ確認。[23][24] は北米仕様・ベンダー資料で国内車種への適用が不明。

## 6. 次のアクション提案

1. 実車2台（Hyundai/Kia の CAN 車と Toyota TSS2 など）で、OBD ポートと ADAS バスを同時記録し、先行車距離・FCW/AEB 状態の可視性を表にする（16 §5 と連動、設計タスク）。
2. WebFetch の許可ホスト（csselectronics.com、carloop.github.io、community.autopi.io、par.nsf.gov、hackaday.com、mlit.go.jp、developer.tesla.com ほか）を追加し、[8]〜[16][36]〜[41] の本文を確認する（I-01）。
3. opendbc の車種別 DBC・car interface から、各車種のレーダ/ADAS バス割当（bus 0/1/2）を表にする。
4. 国交省の OBD 検査技術資料（001761866.pdf・001269595.pdf）の本文で、外部機器接続と SGW の扱いを確認する。
5. Tesla vehicle_data.proto と Geotab Ford データ項目を読み、OEM 経路で得られる ADAS 項目を確定する。

## 7. 参考文献リスト

3 章の各項目に URL を付記した（[1]〜[42]）。再掲のみ（既出）: https://github.com/cydia2020/toyota-dsu-reroute-harness（16）、https://github.com/commaai/opendbc（03・11・13）、mlit.go.jp OBD_Inspection_System.html（25）。
