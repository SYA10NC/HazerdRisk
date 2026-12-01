# 43. OEM 公式 API・テレマティクス・標準仕様が返す ADAS 項目 — Tesla Fleet Telemetry・Geotab OEM・High Mobility・COVESA VSS

- 調査日: 2026-12-01
- 論点: B-37。OEM 経路（クラウド API・標準仕様）で FCW・AEB 作動・先行車距離・車線逸脱などの ADAS 項目が取れるか。項目名・型（状態型／イベント型）・更新周期を確定する
- 既存調査との関係: 40 §3.3 [37]〜[41]（Geotab×Mobileye ブログ、Ford OEM collision risk、Tesla Available Data の走行距離系、Smartcar の ADAS 無し、High Mobility の FCW 状態フラグ）は除外し、その先を調べた
- ソース件数: 新規（本文確認）7件／新規（抜粋のみ）25件／既出の再掲 2件
- 確認方法: WebFetch は github.com のみ成功。developer.tesla.com・support.geotab.com・docs.high-mobility.com・source.android.com・docs.otonomo.io 等は名前解決失敗（I-01）。Tesla の proto は WebFetch が小型モデルで要約した結果で、原文全文ではない。特に enum 値と Field の対応は取得側の推定を含む
- 効く層: L0（入力の粒度下限）、L1、ラベル設計

## 2. エグゼクティブサマリー

- OEM API・標準仕様で ADAS 項目として確認できたのは、機能の有効状態（IsEnabled 系）、警報の有無、介入中フラグの bool／小 enum が中心である。
- Tesla の vehicle_data.proto（要約による確認）には FCW・車線逸脱回避・AEB 無効（bool 系）・AEB 状態（Unavailable/Standby/Enabled/Standstill）などがある。一方、先行車距離・相対速度・舵角・AEB の作動イベント・Autopilot 作動状態の Field は見つからなかった。
- Tesla は「値が変化したとき、かつ設定間隔以上」に送信する（README）。第三者実装の設定例の最短は 1 秒。【推察】秒オーダーの間引きでは、短時間の FCW・AEB イベントを取りこぼしうる。
- Geotab の Ford データ集合には事故イベント（2.6G 超かつ Ford のセンサ検知）や FCW 系の項目名が検索抜粋にあるが、Toyota・GM・Stellantis では ADAS 項目を確認できなかった（全て抜粋）。
- 標準では COVESA VSS のみが距離（ObstacleDetection.Distance、m）と TimeGap（ms）を定義する（本文確認）。ただし Front の Left/Center/Right 単位で、相対速度・FCW 段階・減速度要求は無い。
- Otonomo の emergency_brake_system__status は 0=off／1=warning／2=active で、直近 20 秒を要約した組合せコードもある（抜粋）。
- 【推察】OEM 経路は CAN 生信号より粒度・周期とも粗い。予兆の主入力は CAN 生信号とし、OEM API はラベル（警報・介入の発生）と参照信号に使う設計が妥当である。

## 3. 主要知見

凡例: 本文＝WebFetch で本文を読んだ。抜粋＝検索結果の抜粋のみ。

### 3.1 Tesla Fleet Telemetry（サブ論点 1）

[1] vehicle_data.proto — Tesla（teslamotors/fleet-telemetry）、継続更新、コード、https://github.com/teslamotors/fleet-telemetry/blob/main/protos/vehicle_data.proto （raw: https://raw.githubusercontent.com/teslamotors/fleet-telemetry/main/protos/vehicle_data.proto）（本文。小型モデル要約）
- 事実: Field 番号付きで ForwardCollisionWarning(130)、LaneDepartureAvoidance(131)、EmergencyLaneDepartureAvoidance(132)、AutomaticEmergencyBrakingOff(133)、AutomaticEmergencyBrakingState(274)、CruiseFollowDistance(126)、BrakePedal(13)、PedalPosition(12)、VehicleSpeed(4)、LongitudinalAcceleration(99)、LateralAcceleration(98) がある。AEB 状態の値は Unknown/Unavailable/Standby/Enabled/Standstill で、「作動中」を示す値は無い。ForwardCollisionSensitivity は Unknown/Off/Late/Average/Early。先行車距離・相対速度・舵角・Autopilot 作動状態の Field は見つからなかった。
- 示唆: 【推察】取れるのは設定・有効状態が中心で、警報発生や AEB 作動の瞬間は proto 上では追えない。FCW(130) の型は未確定。

[2] fleet-telemetry README — Tesla、継続更新、https://github.com/teslamotors/fleet-telemetry（本文。要約）
- 事実: 全信号は「変化時に送信。ただし設定間隔より頻繁には送らない」。records に alerts／errors／connectivity の区分がある。ADAS 項目の記載は無い。
- 示唆: 送信は on-change＋最小間隔。内部の 500 ms 周期（公式ページ抜粋 [3]）とは別物と読める。

[3] Tesla Fleet Telemetry 公式ページ群 — Tesla、https://developer.tesla.com/docs/fleet-api/announcements （抜粋）。Available Data（https://developer.tesla.com/docs/fleet-api/fleet-telemetry/available-data）は 40 [39] で既出
- 事実: 検索抜粋に、車両データは 500 ms ごと、prefer_typed（fw 2024.38 以降）、MilesSinceReset／SelfDrivingMilesSinceReset（HW4、fw 2025.44.25.5 以降、2025-12-12 告知）とある。
- 示唆: FSD 作動の代替として走行距離の累積量が出るのみ。

[4] vehicle_alert.proto — Tesla、コード、https://raw.githubusercontent.com/teslamotors/fleet-telemetry/main/protos/vehicle_alert.proto（本文）
- 事実: VehicleAlert は name、audiences（Customer/Service/ServiceFix）、started_at、ended_at を持つ。ended_at が空なら継続中。
- 示唆: 開始・終了時刻付きのイベント型。【推察】アラート名一覧に FCW 等が含まれる可能性があるが、名称一覧は未確認。

[5] "feat: send the wider telemetry field set"（jonikanerva/telemetry PR #60）— 個人、2026年と推定、第三者実装、https://github.com/jonikanerva/telemetry/pull/60（本文）
- 事実: ADAS 系 Field の interval_seconds は 1、BrakePedal・PedalPosition は 5 秒、VehicleSpeed は 2 秒、加速度は 5 秒かつ minimum_delta=0.5 の設定例。AEB 状態は fw 2026.32.300 または 2026.38.6 以降が必要と記す。FCW 等を「event-type」と呼ぶが第三者の分類で、公式分類ではない。
- 示唆: 更新周期の根拠は設定例であり、車両の保証値ではない。

[6] TeslaMate Discussion #5070「FSD Stats」— コミュニティ、https://github.com/teslamate-org/teslamate/discussions/5070（本文）
- 事実: FSD は走行距離系のみで、vehicle_data エンドポイントは FSD 作動状態を出さない。

[7] Tesla-Fleet-Telemetry-HA — 個人実装、https://github.com/MicheleMercuri/Tesla-Fleet-Telemetry-HA（本文）
- 事実: 値の変化から約 1 秒後に送信。ADAS Field の購読は無い。アラート（エアバッグ・ブレーキ・運転支援）は MQTT の alerts/<name>/current と history に出る。

[8] Tesla 日本語オーナーズマニュアル（Model Y）— Tesla、https://www.tesla.com/OWNERSMANUAL/modely/ja_us/GUID-8EA7EF10-7D27-42AC-A31A-96BCE5BC0A85.html（抜粋）
- 事実: FCW、AEB（運転中に無効化可能）、LDW/LDA（64〜145 km/h、Off/警告/アシスト）の機能仕様。
[9] Tesla 日本語ブログ「More Advanced Safety for Tesla Owners」— Tesla、年不明、https://www.tesla.com/ja_jp/blog/more-advanced-safety-tesla-owners（抜粋）— LDA 新機能の紹介。

### 3.2 Geotab OEM・フリート各社・国内（サブ論点 2）

[10] Data Set for Geotab Integrated Solution for Ford Vehicles — Geotab、年不明、データ表、https://support.geotab.com/oem-integration/doc/ford-data-set（抜粋）
- 事実: 事故イベントは「加速度 2.6G 超」かつ「Ford のセンサ検知」で報告（イベント型）。英語版に Predictive Collision Risk Score。ドイツ語版に前方衝突警告・前方衝突検知・低速衝突軽減の項目名。脚注に「5 秒ごと」（対象の米加車）、テスト版サイトは「30 秒」、「イベント基準」「イグニッション ON/OFF のみ」。脚注と項目の対応は未確認。
- 示唆: 【推察】Ford の FCW 系は状態型で 5〜30 秒周期の可能性があるが未確認。警報発生か機能有効かも不明。

[11] Ford Harsh ABC Events — Geotab、https://support.geotab.com/product-updates/ford-harsh-abc-events（抜粋。題名と URL のみ、内容は未読）
[12] Data Set for Geotab Integrated Solution for GM Vehicles — Geotab、https://support.geotab.com/oem-integration/doc/gm-data-set （GSA 掲載の写し: https://www.gsa.gov/system/files/Copy_of_Data_Set_-_Geotab_Integrated_Solution_for_GM_%5BPUBLIC%5D.pdf）（抜粋）
- 事実: イグニッション・GPS・走行距離・タイヤ圧・エンジン情報など。抜粋に ADAS 項目は無い。
[13] Stellantis/Mobilisights データ集合（北米・欧州）— Geotab、https://support.geotab.com/oem-integration/doc/stellanis-na-data ／ https://support.geotab.com/oem-integration/doc/stellanis-eu-data（抜粋）
- 事実: 北米は GPS 1 秒、イグニッションはイベント型。欧州は車種により最大 60 秒。ADAS 項目は抜粋に無い。
[14] Geotab × Mobilisights プレスリリース — Geotab、2024-04、https://www.geotab.com/uk/press-release/geotab-mobilisights/（抜粋）— 近リアルタイム、一部信号は最大 1 秒。
[15] Samsara OEM Telematics ほか — Samsara、https://www.samsara.com/fleet/oem-telematics（抜粋）
- 事実: Ford は 2018 年以降の対象車で GPS・診断・運転行動、Stellantis は Mobilisights 経由で位置・速度・エンジン診断など。ADAS 項目の記載は無い。
[16] Samsara「Forward Collision Warning (Beta)」— Samsara、https://samsara1675703105.zendesk.com/hc/en-us/articles/20336577082509-Forward-Collision-Warning-Beta（抜粋）
- 事実: FCW はダッシュカム物体検出で、25 mph 超のみ、夜間は無効。安全イベント API で配信（イベント型）。
[17] Motive「Forward Collision Warning FAQs」— Motive、https://helpcenter.gomotive.com/hc/en-us/articles/19957747635741-Forward-Collision-Warning-FAQs（抜粋）
- 事実: カメラ方式で、推定応答時間 2.2 秒未満で警告、自車線の車両のみ。
- 示唆（[15]〜[17]）: 【推察】フリート各社の FCW はカメラ由来で、OEM の CAN 由来ではない。
[18] トヨタ「データ活用の取り組み」・T-Connect データポリシー — トヨタ、https://global.toyota/jp/sustainability/privacy/data-utilizing-initiatives/ ／ https://toyota.jp/pages/contents/tconnectservice/contents/pdf/toyota_datapolicy.pdf（抜粋）
- 事実: 走行状態データ（エンジン回転・アクセル・ブレーキ操作・車速・加速度・シフト・走行距離・位置）と車両状態データ（警告灯表示・診断情報）に分かれる。PCS 作動や先行車距離は抜粋に名指しされていない。周期の記載も無い。
[19] SmartDrive Fleet — スマートドライブ、https://smartdrive.co.jp（抜粋）— 急ブレーキ・急カーブの自動記録。後付けデバイス・スマホ由来で、OEM 連携や FCW は見つからず。

### 3.3 High Mobility・標準仕様（サブ論点 3）

[20] COVESA Vehicle Signal Specification（spec/ADAS/ADAS.vspec、master、コミット 89671291、2026-12-01 取得）— COVESA、仕様、https://github.com/COVESA/vehicle_signal_specification（本文。shallow clone で全文確認）
- 事実: ABS・TCS・ESC・EBD・EBA は IsEnabled／IsError／IsEngaged。CruiseControl は IsEnabled／IsActive／SpeedSet／AdaptiveDistanceSet（m）／State ほか。LaneDepartureDetection は IsEnabled／IsWarning／IsError。ObstacleDetection は Front/Rear × Left/Center/Right の instance で、IsEnabled／IsWarning／IsError／Distance（float、m）／TimeGap（uint32、ms）／WarningType（UNDEFINED、CROSS_TRAFFIC、BLIND_SPOT）。ESC に RoadFriction 推定。更新周期の記載は無い（実装側の責務）。
- 示唆: 【推察】CAN のみ予兆検知の前方距離・TTC に対応する標準名は ObstacleDetection だけだが、FCW の段階・相対速度・減速度要求は標準に無い。EBA/ABS/ESC の IsEngaged は回避動作発生のラベルに使える。

[21] VSS ADAS ミラー（Eclipse Leda）— https://eclipse-leda.github.io/leda/docs/vss/vehicle/adas/obstacledetection（抜粋。[20] と整合）
[22] High Mobility「Auto API Level 13」— https://www.high-mobility.com/blog/introducing-auto-api-level-13（抜粋）— 運転者注意度、死角警告、FCW システム状態（active/inactive）、LDW を追加。LKA は「有効か」と「ステア介入中」を別項目にする。
[23] High Mobility streaming schema V2 ADAS — https://docs.high-mobility.com/api-references/data/streaming-schema-v2/adas（抜粋）— snake_case キー（例 blind_spot_warning_state）。FCW キー名は未確認。Node SDK リファレンスは 40 [41] で既出（https://docs.high-mobility.com/api-references/code-references/node-js/auto-api/adas、availability に更新レート区分と 64 Hz 上限の例）。
[24] High Mobility Toyota & Lexus Fleets — https://docs.high-mobility.com/guides/platform/toyota-fleets（抜粋）— EEA・英国向け。車種別の項目は Airtable 表で未確認。
[25] Android Automotive VHAL「ADAS vehicle properties」— Google、Android 14 追加分、https://source.android.com/docs/automotive/vhal/adas-properties?hl=ja（抜粋）— FCW・LDW・AEB の ENABLED と STATE（Int32 enum）。change mode は未確認。
[26] Otonomo「Attributes: Fleet Points Data Set」— https://docs.otonomo.io/docs/attributes-fleet-points-data-set（抜粋）— vehicle__emergency_brake_system__status は 0=off／1=warning／2=active。直近 20 秒を要約する組合せコードもある。
[27] Otonomo「Attributes: Events Data Set」— https://docs.otonomo.io/docs/attributes-events-data-set（抜粋）— metadata__event__type（センサ起因のイベント種別）。harsh braking の値の有無は未確認。
[28] Purdue（Wejo 由来）データセット — https://purr.purdue.edu/publications/3655（抜粋）— ハードブレーキを加速度計 2.67 m/s² 超の減速と定義。
[29] ISO 17978-3:2026（SOVD API）— ISO、https://www.iso.org/standard/86587.html（抜粋）— REST/JSON でフォルト・環境データ・measurements。ADAS 固有項目は未確認。
[30] AUTOSAR AP Automotive API — AUTOSAR、R24-11、https://www.autosar.org/fileadmin/standards/R24-11/AP/AUTOSAR_AP_EXP_AutomotiveAPI.pdf（抜粋）— VSS を ARXML に取り込み VISSv2 で公開する仕様。
[31] AUTOSAR VSS Representation — AUTOSAR、R25-11、https://www.autosar.org/fileadmin/standards/R25-11/AP/AUTOSAR_AP_TR_VSSRepresentation.pdf（抜粋）
[32] ISO 20078 ExVe（Part 1）— https://webstore.ansi.org/standards/iso/iso200782019（抜粋）— アクセス方式と資源カテゴリを定める。個別 ADAS 項目は定義しない。

### 3.4 項目表（確認できた範囲）

| 経路 | 項目 | 型 | 周期 | 確度 |
|---|---|---|---|---|
| Tesla | ForwardCollisionWarning(130) | 未確定 | 設定例 1 秒 | 要約・第三者設定 |
| Tesla | AutomaticEmergencyBrakingState(274) | enum（作動中の値なし） | 設定例 1 秒 | 要約・第三者設定 |
| Tesla | 先行車距離・相対速度・舵角 | 無し | — | 要約 |
| Geotab×Ford | 事故イベント／FCW 系項目名 | イベント／不明 | 5〜30 秒（脚注） | 抜粋 |
| High Mobility | FCW システム状態 | 状態 enum | 上限 64 Hz（区分） | 抜粋 |
| Otonomo | emergency_brake_system__status | 3 値 | 20 秒要約あり | 抜粋 |
| VSS | ObstacleDetection.Distance／TimeGap | float／uint32 | 定義なし | 本文 |

## 4. 統合アーキテクチャ（12）への反映点

- L0: OEM 経路の ADAS 項目は「有効状態・警報有無・介入中」の粒度で、距離・相対速度は VSS 以外の経路で確認できていない。OEM API を主入力にせず、車種別の利用可能信号表に「OEM 経路」の列を足す（40 §4 の3経路に具体項目を対応づける）。
- L1: ADAS 信号が欠測または粗い周期の場合の欠測フラグ入力を維持する。VSS の ObstacleDetection 名を信号の論理名の候補にする【推察】。
- ラベル設計（L6 の評価）: EBA/ABS/ESC の IsEngaged、Tesla AEB 状態、Otonomo の警報／作動値は、回避動作・警報発生のラベル候補。時刻精度は秒〜20 秒で、予兆学習のラベルには粗い【推察】。

## 5. 課題・ギャップ

1. Tesla の型・enum 対応は小型モデルの要約で、原文での再確認が要る（Available Data 本文も未読）。vehicle_alert の名称一覧（alert_dictionary.csv）は未確認。
2. Geotab 各 OEM データ集合は全て抜粋で、脚注と項目の対応、Toyota/Lexus の項目、Mobilisights の ADAS 項目は未確認。
3. High Mobility の ADAS・Driver Behaviour の全項目、Toyota 車の実供給は未確認。国内の OEM クラウド（トヨタ等）の ADAS 項目名・周期は公開資料に見つからなかった。
4. 先行車距離・相対速度を返す OEM 公式 API は、VSS の仕様名以外に見つからなかった。VSS を実装している OEM があるかは未確認。
5. 日本語の技術解説記事（Tesla Fleet Telemetry など）は見つからなかった。

## 6. 次のアクション提案

1. developer.tesla.com・support.geotab.com・docs.high-mobility.com・docs.otonomo.io・source.android.com を許可ホストに追加し、[1][3][10]〜[13][22]〜[27] を本文で確認する（ISSUES I-01）。
2. Tesla alert_dictionary.csv を読み、FCW・AEB・LDW のアラート名と開始／終了イベントの粒度を確定する。
3. VSS ObstacleDetection を実装している OEM／ミドルウェア（Leda、AGL 等）を調べ、距離・TimeGap の実供給例を探す。
4. 12 の L0 の利用可能信号表に「OEM 経路」列を足し、40 と本ファイルの項目を転記する。
5. B-39（経産省トラックデータ標準 API）と並べ、国内 API の安全項目と本表を比較する。

## 7. 参考文献リスト

3 章の各項目に URL を付記した（[1]〜[32]）。
