# 42. 国内デジタコの車両信号接続仕様と OEM クラウドが返す安全イベント

- 調査日: 2026-11-30
- 論点: B-35。国内デジタコ各社の車両信号入力仕様（パルス／CAN／OBD／FMS）と、OEM クラウド・テレマが ADAS イベント（PCS 作動等）を返すか。ボデー架装要領書の外部出力信号
- 既存調査との関係: 24 §3.2（デジタコ判定閾値は非公開）、39 の全ソース（AEBS PGN 未確定、国内4社の ADAS 信号公開の一次資料は未発見）は除外した。本稿はその先（デジタコ入力仕様、クラウド側の作動通知、標準 API 項目）のみを扱う
- ソース件数: 新規（本文確認）0件／新規（抜粋のみ）27件／既出の再掲 0件
- 確認方法: WebFetch は arxiv.org・meti.go.jp・soumu.go.jp・mlit.go.jp・exseli.com・logi-today.com・bestcarweb.jp・udtrucks.com 等で名前解決失敗または 403（I-01 継続）。全件 WebSearch の検索抜粋のみで、本文は未読。URL は検索結果に現れたもの
- 効く層: L0（入力・可用性）、L6（学習時ラベル）

## 2. エグゼクティブサマリー

- 国内デジタコの標準入力は速度パルス＋個別入力で、CAN 入力は機種により追加される。公開されている取得項目は運行管理系で、ADAS 警報フラグを入力として示す資料は見つからなかった。
- OEM クラウドでは、日野に「安全装置作動通知機能」、日野・三菱ふそうの docomap 連携に「安全装置の作動情報」の地図表示、日産法人向けに「運転支援システムの作動」通知の記載がある（全て抜粋）。作動種別（PCS／LDW 等）は不明。
- 経産省のトラックデータ標準 API ガイドラインの安全項目は「急ブレーキ（減速度 0.25G 以上等）」「車間距離」などで、AEB 作動フラグの項目は抜粋では確認できなかった。
- ボデー架装要領書の外部出力信号は、4社とも公開版を検索で発見できなかった（非公開寄り。断定はしない）。
- 【推察】CAN のみ方式の L0 は、デジタコやクラウドを ADAS 信号の供給源として期待せず、独自 CAN 取得を前提にする。クラウド由来の作動イベントは学習時ラベル・評価用の補助に留まる。

## 3. 主要知見

全て検索抜粋のみ（本文未読）。

### 3.1 デジタコ各社の車両信号入力

| # | ソース | 要点（事実） | 示唆 |
|---|---|---|---|
| D1 | DTG7 カタログ（エクセリ）https://www.exseli.com/pdf/uploaded/catalog_trn_426680760.pdf | デジタル入力最大5ch、アナログ4ch＋アクセル開度1ch。抜粋に CAN の記載なし | 【推察】個別配線が主 |
| D2 | DTG5 カタログ https://exseli.com/pdf/uploaded/catalog_trn_401122866.pdf | CAN 1ch・シリアル 1ch。取得信号はバック・ブレーキ・PTO・DPR 等 | 【推察】CAN があっても取得項目は運行管理寄り |
| D3 | DTG3α（ipros）https://www.ipros.com/product/detail/2000486703/ | 既存矢崎デジタコ利用のカード式。信号仕様の記載なし | 不明 |
| D4 | 国交省 機器メーカーアンケート概要 https://www.mlit.go.jp/common/001085171.pdf | CAN 取得の速度と速度パルスの精度差、CAN から取りたい他データ等を調査項目とする | 回答本文は未読 |
| D5 | 国交省 速度取得方式の検討資料 https://www.mlit.go.jp/common/001085172.pdf | 速度取得案: パルス分岐、専用ポート、車載 CAN（OBD・専用ポート等）、GPS。rFMS 方式は国内にも事例ありとされる | 【推察】CAN 取得は制度上検討段階で、ADAS 公開の誘因は低い |
| D6 | タイガー DTS-D2D 仕様 https://www.tiger-inc.co.jp/products/takon/dts_drvr/specification/ | 車速・回転センサ、アナログ4、汎用8、CAN 入力対応、パルス 2.0〜25.0 | 典型構成の例 |
| D7 | ソルブレイン DTS-G1D https://solve-brain.com/service/traffic_solution/tachograph/dts-g1d/ | CAN 入力とパルス範囲の記載 | CAN 項目は不明 |
| D8 | 特許 JP6018738B2 https://patents.google.com/patent/JP6018738B2/ja | 速度パルスは駆動軸1回転あたり 4・8・16・20・25 等と説明 | パルスは車速のみ |
| D9 | Will-Fleet OD420JP（logi-today）https://www.logi-today.com/894587 | OBDII 差し込み、API 連携。取得は走行距離・位置・燃料・速度・急加速等。注文受付 2026-04-27 | 【推察】標準 PID 範囲が中心 |
| D10 | ユピテル OBDⅡ適応表 https://www.yupiteru.co.jp/harness/obd2.pdf?2602031351 | 車種別適応表（11品番）。デジタコ仕様ではない | 不明 |
| D11 | Car Watch 2011 https://car.watch.impress.co.jp/docs/news/441044.html | OBD12-RD は車速検知と車両情報表示 | 古い民生品 |
| D12 | 富士通 TR-SaaS 関連（Cloud Watch）https://cloud.watch.impress.co.jp/docs/news/392892.html | 車載器 DTS-C1 はトランストロン開発、後継は法定3要素に限定（2010年前後の記事） | 【推察】信号仕様はトランストロン側 |
| D13 | パイオニア ビークルアシスト（logi-today 2018）https://www.logi-today.com/313089/amp | 通信ドラレコと連携、映像 API で危険挙動リスト取得 | デジタコ型の信号入力ではない |

デンソーのデジタコ入力仕様は検索で資料が見つからなかった。

### 3.2 OEM クラウド・標準 API・架装

| # | ソース | 要点（事実） | 示唆 |
|---|---|---|---|
| C1 | 経産省 トラックデータ標準 API ガイドライン ver2.0 https://www.meti.go.jp/policy/mono_info_service/mono/automobile/pdf/apiguideline2.0.pdf | 章立て「データ項目・仕様」「API 項目定義」「認証認可」。UDトラックスが参加メーカーとして挙がるとの要約 | 項目表は未読 |
| C2 | 同 ver1.0 https://www.meti.go.jp/policy/mono_info_service/mono/automobile/pdf/apiguideline1.0.pdf | 標準項目に「急ブレーキ（減速度0.25G以上等）」、車間距離、速度等 | 【推察】減速度由来で ADAS フラグではない可能性 |
| C3 | 同 ver0.5 https://www.meti.go.jp/policy/mono_info_service/mono/automobile/apiguideline0.5.pdf | 9項目をまとめた「ヒヤリハット」と急ブレーキ単独 API の案を比較 | 安全事象を束ねる発想 |
| C4 | 総務省資料（HINO CONNECT）https://www.soumu.go.jp/main_content/001037448.pdf | 機能に「安全装置作動通知機能」「車両状態通知機能」。資料名・日付は未確認 | 作動種別は不明 |
| C5 | ベストカーWeb docomap（日野）https://bestcarweb.jp/?p=624530 | 走行ルート上で安全装置が作動した場所を確認（プレミアムプラン）。日野プロフィア・レンジャー 2017年5月以降等 | 【推察】クラウドへ作動情報が上がっている。PCS 限定の記載は未確認 |
| C6 | ベストカーWeb docomap×Truckonnect https://bestcarweb.jp/?p=670535 、https://bestcarweb.jp/?p=968417 | Truckonnect/BusConnect と連携。2024年8月 docomapPLUS 発表。休息・連続運転の注意喚起 | 位置・労務系が中心 |
| C7 | traevo と Truckonnect 連携（2025年7月）https://bestcarweb.jp/?p=1276332 | 連携は主に位置情報 | ADAS 系は見当たらない |
| C8 | GATEX（LNEWS 2022-10）https://www.lnews.jp/2022/10/o1005502.html 、https://bestcarweb.jp/news/537569 | FMS が急ブレーキ等の運転操作・位置・燃費を把握し、荷主等の基幹システムと連携前提 | PCS 作動項目は未確認 |
| C9 | 物流MaaS 豊田通商資料 https://www.meti.go.jp/policy/mono_info_service/mono/automobile/pdf/bmaas2402_02toyotsu.pdf | 標準 API の実装状況が書かれている可能性（内容未確認） | 本文取得が優先 |
| C10 | 日産 安全運転診断 https://www3.nissan.co.jp/nissan_biz_connect/service/safe_driving_diagnosis.html | 急加減速や運転支援システム作動のヒヤリハットを検知し管理者へ通知 | 作動対象に AEB が含まれるかは未確認 |
| C11 | 日産 警告灯通知 https://www3.nissan.co.jp/nissan_biz_connect/service/warning_light_notification.html | ブレーキ警告灯等。CAN 連携できる車両に限る | 【推察】CAN 由来ランプ状態をクラウドへ上げる構造 |
| C12 | トヨタ TransLog Pro（logi-today 2026-04）https://www.logi-today.com/934415 | AI が居眠り・脇見を検知し通知 | 専用ドラレコ由来で CAN のみ前提と異なる |
| C13 | Honda Drive Data Service https://www.honda.co.jp/HDDS/topics/20240723/ 、Honda FLEET MANAGEMENT https://global.honda/jp/news/2020/2200924.html | FLEET MANAGEMENT は2020年開始の二輪向け、通知は地点接近・到着中心。HDDS は減速データで危険度判定 | 四輪法人向けの ADAS 返却は未発見 |
| C14 | 国交省 ITS 資料 https://www.mlit.go.jp/road/ITS/j-html/etc2/pdf/06.pdf | 急ブレーキ −0.42G、急ハンドル 0.05G の表記が事例図に見える（題名抜粋） | G 閾値型が例示 |

### 3.3 社別の公開／非公開／不明

| 社 | ADAS 作動のクラウド表示・通知 | 外部 API・連携 | 架装要領書の外部出力 |
|---|---|---|---|
| 日野 | 公開（C4、C5）。種別不明 | docomap 連携あり。ADAS 項目の API 仕様は不明 | 不明（公開版未発見） |
| いすゞ | 急ブレーキ等は FMS で把握（C8）。PCS 作動は不明 | GATEX・FMS 連携前提 | 不明 |
| 三菱ふそう | 安全装置作動は docomap 画面（C5、C6 の記事経由）。種別不明 | docomap・traevo 連携 | 不明 |
| UDトラックス | 不明 | 標準 API で名前が挙がる（C1）。実装不明 | 不明 |
| トヨタ | AI ドラレコ由来（C12）。ADAS フラグ由来は不明 | 不明 | 対象外 |
| 日産 | 公開（C10）。AEB 明記は未確認 | 不明 | 対象外 |
| ホンダ | 四輪法人向けは未発見 | 不明 | 対象外 |

「不明」は検索で見つからなかったの意であり、非公開の断定ではない。

## 4. 統合アーキテクチャ（12）への反映点

- L0: 国内商用車の可用性ベクトルは「ADAS 警報フラグなし」を既定に維持する【推察】。デジタコ・OBDII 型は速度・位置・急加減速など運行管理系の補助入力と位置づける。
- L6（学習時ラベル）: クラウド側の「安全装置作動」「急ブレーキ（0.25G 等）」は、学習・評価用のイベントラベル候補。推論時入力には使わない【推察】。
- L2/L3: 標準 API の急ブレーキ閾値（減速度ベース）は、CAN のみで再現できるルールベース基準線の候補【推察】。

## 5. 課題・ギャップ

1. 全て抜粋のみ。標準 API ガイドライン ver2.0 の項目表、総務省資料の「安全装置」の範囲、docomap プレミアムの仕様は未確認（I-01）。
2. デンソー・富士通単独・パイオニア・ユピテルのデジタコ信号仕様は資料なし。
3. 架装要領書は会員制の可能性が高く、公開版は未発見。
4. 年が不明なソース（カタログ・国交省会議資料）が多い。

## 6. 次のアクション提案

1. I-01 解消後、meti.go.jp の標準 API ガイドライン ver2.0 項目表を本文確認し、安全項目に ADAS 作動があるかを確定する。
2. 総務省 001037448 と docomap プレミアムの仕様で、「安全装置」の作動種別を確認する。
3. 国交省 001085171（メーカーアンケート）の回答本文で、CAN から取りたいデータの社別回答を確認する。
4. 運行管理の高度化に資する機器の一覧（mlit r8_unkoukanrinokoudoka.pdf、r6hosei_kiki-ichiran.pdf。検索に出たのみで内容未確認）から機種別の接続方式を整理する。

## 7. 参考文献リスト

3.1 の D1〜D13、3.2 の C1〜C14 に記載の URL（全て検索抜粋のみで確認）。
