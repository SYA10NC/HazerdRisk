# 58. 日産リーフの年式別 OBD 可視性と回生信号の実ログ検証（B-54）

- 調査日: 2026-12-16
- 論点: 52 の Leaf 信号（回生トルク要求・回生実績・モータトルク指令/実績）が、年式別に OBD 端子から受動受信できるか、公開ログで単位・符号を検証できるか、DBC をコミットで固定できるか。
- 既存調査との関係: 52 §3.3（DBC の存在、wiki・CSS の概要）、40（OBD 可視性）は扱い済みとして再調査しない。本稿は年式別の可視性、固定コミット上の定義行、公開ログによる符号・スケール検証が新規。
- ソース件数: 新規（本文確認）3件／新規（抜粋のみ）14件／既出の再掲 4件
- 効く層: L0（信号取得・年式別の可視性）、L1（回生分離の符号・スケール）。
- 確認方法の注記: 本セッションでは GitHub（clone・raw）と WebSearch のみ利用可で、mynissanleaf.com・carhackingwiki・leaf-obd・OVMS 文書・CSS 等は WebFetch 不可（名前解決失敗）。これらは検索抜粋のみ。

## 2. エグゼクティブサマリー

- 事実（抜粋のみ）: ZE1（2018〜）は OBD 端子が CAN ゲートウェイで車両側から隔離され、OVMS は計器盤裏でゲートウェイへ向かう CAN をタップする専用ケーブルを要すると記す。ZE0・AZE0（〜2017）は OBD の 12・13 番から EV-CAN が見えるとされる。
- 事実（本文確認）: 回生要求（0x1CB）・回生実績（0x1D5）・ブレーキ圧（0x1CA）・摩擦ブレーキ圧（0x292）は CAR-can_AZE0.dbc にのみあり、ZE0・ZE1 の CAR-CAN は DBC 未整備。EV-CAN 側（0x1D4 指令・0x1DA 実績）は ZE0/AZE0/ZE1 の3ファイルにある。
- 事実（本文確認）: ZE0 の DBC は 0x1DA・0x1D4 を unsigned で定義するが AZE0/ZE1 は signed。ZE0 の DBC のまま使うと負トルク（回生）が巨大値になる。
- 事実（自前解析）: 公開生ログ LeafLogs（Gen1 ZE0）を ZE0 DBC で復号すると、0x1DA・0x1D4 とも負が回生で、機械出力と電気出力が約10%で一致した。公開された検証結果ではなく、サブエージェントによる自前の解析である。
- 見つからなかった点: AZE0・ZE1 の回生信号（0x1CB・0x1D5）の符号をログで検証した資料、日本語の一次情報、周期属性（DBC に GenMsgCycleTime なし。コメントに 10ms の記載のみ）。

## 3. 主要知見

### 3.1 年式別 OBD 可視性（すべて抜粋のみ。【推察】は推察）

| 世代 | 年式 | EV-CAN（OBD 12/13番） | CAR-CAN（6/14番） | 根拠 |
|---|---|---|---|---|
| ZE0 | 2010-2012 | 可（pre-2018 の記述） | 可 | OVMS 文書、CSS（既出）、leaf-obd |
| AZE0 | 2013-2017 | 同上 | 可 | 同上 |
| ZE1 | 2018- | ゲートウェイで隔離。IGN OFF で電源断 | 診断応答（ポーリング）のみ | OVMS 文書、OpenEnergyMonitor |

- 事実（抜粋のみ）: leaf-obd は EV-CAN を12・13番、標準 OBD-II ツールの CAR-CAN を6・14番と記し、Leaf は標準 PID 非対応とする。CAN-H/L の割り当てが資料間で食い違う。世代区分は Gen1 ZE0（2010-12）、Gen2 AZE0（2013-14）、Gen3 AZE0-2（2016-17）、Gen4 ZE1（2018-）。
- 事実（抜粋のみ）: Leaf Spy Pro は 2018 Leaf の暫定サポートを更新履歴に持つが、これは診断クエリ経由であり、周期フレームの受動受信可否は確認できない。
- 【推察】ZE1 では OBD 端子の受動受信を前提にできず、量産の後付け車載機には障壁が大きい。0x1D4 級の周期フレームの年式別な実ログ記述は今回見つからなかった。
- 日本語の一次情報は見つからなかった。日本仕様の年式区分が海外と同一かは未確認。

### 3.2 固定コミット上の信号定義（本文確認）

固定: dalathegreat/leaf_can_bus_messages `6eca0f8d2f2103412b160f241f7e14e9181fecad`（2026-07-06、全 DBC の最終更新がこのコミット。clone 内で確認。SHA 固定 URL の HTTP 実在確認は未実施）。

| 信号 | ファイル | ID | 定義 | 備考 |
|---|---|---|---|---|
| TargetRegenBraking_TorqueRequest | CAR-can_AZE0 | 0x1CB | 7\|11@0+ (1,0) "Nm" | コメント: 充電量による制限前の目標回生らしい |
| AppliedRegenBraking_RegenTorque | CAR-can_AZE0 | 0x1D5 | 7\|11@0+ (1,0) "Nm" | 符号未確定（unsigned） |
| FrictionBrakePressure | CAR-can_AZE0 | 0x292 | 48\|8@1+ (1,0) | コメント: 回生モータ 55A 相当の制動力が1刻み（根拠は転記元不明） |
| BrakePressure1〜4 | CAR-can_AZE0 | 0x1CA | 各8bit | MY2013 には無い |
| MG_EffectiveTorque（実績） | EV-can_ZE0 / AZE0 / ZE1 | 0x1DA | 18\|11@0 (0.5) "Nm"。ZE0 は + 、AZE0・ZE1 は − | 周期は BO コメントに 10ms |
| 指令トルク | EV-can_ZE0 / AZE0 / ZE1 | 0x1D4 | 23\|12@0 (0.25) "Nm"。ZE0 は +、他は − | 同 10ms |

- 事実（本文確認）: GenMsgCycleTime 属性は全 DBC に無い。開発履歴では 0x1D4・0x1DA のコメントが 2020-04-11 のコミットで「推測」から「指令」「実績」へ更新された（検証方法はコミットメッセージに無い）。
- 事実（本文確認）: OVMS3 の vehicle_nissanleaf.cpp（コミット 230e2de…）の 0x1DA 復号（d[2]下位3bit＋d[3]、符号拡張、/2）は AZE0/ZE1 の signed DBC と一致する。0x180・0x292 の復号も DBC とバイト位置が一致し、0x292 は OVMS が /1.39 の換算を加える。0x1CB・0x1D5・0x1CA のハンドラは OVMS3 に無く、回生トルクの他実装での裏取りは得られなかった。OVMS のコメントは 0x180/0x292 が ZE1 で RX フィルタされる旨を示す。
- 事実: opendbc に Leaf 用 DBC は無い（52 の結論を再確認）。

### 3.3 公開ログによる検証

- 事実（本文確認＋自前解析）: damienmaguire/LeafLogs（Gen1 ZE0 の GVRET ログ、2021年追加の 2018 Gen3 ログあり）。全開加速ログで 0x1DA のトルクが −46.5〜+284.5 Nm、0x1D4 が −45〜+280 Nm、ピークで 2817 rpm・+275.5 Nm から 81.3 kW、0x1DB から −90.4 kW（電気）。回生区間は 0x1DA −36 Nm・0x1D4 −36 Nm。結論: 負＝回生、スケールは DBC と整合。0x1DB の電流符号は「走行中負・回生中正」で通常の慣習と逆。0x1CA・0x1CB は未検証。
- 事実（本文確認）: dalathegreat/EV-CANlogs の Nissan LEAF フォルダ（24kWh ZE0/AZE0、30kWh、40kWh e-NV200、62kWh の加速ログ等）。多くは起動・充電のキャプチャで、復号はしていない。
- 事実（抜粋のみ）: MyNissanLeaf「1da torque reading」は 0x1DA のトルク×回転数と電池電圧×電流の比較を試みた投稿（結論は未確認）。Univ. of Malta（Mechatronika 2024）は 2017 Leaf AZE0 30kWh の CAN から下り坂回生を解析するが、抄録のみで信号・符号の扱いは不明。
- 事実（抜粋のみ）: 旧来のコミュニティ表（Google Sheets）は 0x1DA の単位を現行 DBC と異なる記載にしており、信頼度は低い。

## 4. 統合アーキテクチャ（12）への反映点
- L0: 車両プロファイルに「世代×バス（EV-CAN/CAR-CAN）×OBD 可視性」の三つ組を持たせる。ZE1 は OBD 非対応（タップ必須）とする。ZE0 の 0x1DA/0x1D4 は DBC を signed に補正して使う（【推察】）。
- L1: 回生分離は 0x1DA（負側）を直接使えるが、回生トルク要求・実績（0x1CB・0x1D5）の符号は AZE0 でも未検証。検証前は 0x1DA の負側を主とし、52 の分類を維持する。

## 5. 課題・ギャップ
- AZE0・ZE1 での 0x1CB・0x1D5・0x1CA の実ログ検証、周期の実測、ZE1 の受動受信可否の一次確認。
- 抜粋のみのソースの本文確認（I-01 依存）。日本語の一次情報。

## 6. 次のアクション提案
1. EV-CANlogs の AZE0・ZE1 62kWh 走行ログを復号し、同じ電力収支チェックで符号を確認する。
2. ZE0 DBC の unsigned 定義について、DBC リポジトリへ補正の可否を確認する材料にする（本リポジトリでは変更しない）。
3. Univ. of Malta の論文を入手し、使用信号・符号を確認する。
4. I-01 解消後、mynissanleaf・OVMS ML の ZE1 関連投稿を本文確認する。

## 7. 参考文献リスト
### 7.1 新規（本文確認）
1. https://github.com/damienmaguire/LeafLogs — 生ログ。サブエージェントの自前復号
2. https://github.com/dalathegreat/EV-CANlogs — ファイル一覧のみ確認、未復号
3. https://github.com/openvehicles/Open-Vehicle-Monitoring-System-3 — vehicle_nissanleaf.cpp（コミット 230e2de…）
### 7.2 新規（抜粋のみ）
4. https://docs.openvehicles.com/en/latest/components/vehicle_nissanleaf/docs/index.html
5. https://nissanleaf.carhackingwiki.com/index.php/CAN_Gateway
6. https://leaf-obd.readthedocs.io/en/latest/diagnostic-connector.html
7. https://leaf-obd.readthedocs.io/en/latest/tutorial/elm327.html
8. https://community.openenergymonitor.org/t/ovms-ze1-40kwh-64kwh-2018-nissan-leaf-can-tap-cable-available/29798
9. https://mynissanleaf.com/threads/ze1-and-ovms.33701/ （タイトルのみ）
10. https://www.openvehicles.com/node/2492 （タイトルのみ）
11. https://mynissanleaf.com/threads/leaf-spy-and-leaf-spy-pro.14285/page-83
12. https://cris.unibo.it/retrieve/d638f26b-7214-4d8e-8e4c-8a1ffb426078/Aguiari-Monitoring_Electric_Vehicles_on_The_Go.pdf （タイトルのみ）
13. https://www.csselectronics.com/pages/electric-vehicle-charging-data-ev-soc
14. https://mynissanleaf.com/threads/1da-torque-reading.34558/
15. https://www.um.edu.mt/library/oar/handle/123456789/132939
16. https://saemobilus.sae.org/papers/reverse-engineering-controller-area-network-electric-vehicle-2026-26-0150 （方法論のみ）
17. https://www.csselectronics.com/pages/ev-data-pack-electric-vehicles
### 7.3 既出の再掲
- https://github.com/dalathegreat/leaf_can_bus_messages （固定 SHA は本稿で追加）
- https://github.com/commaai/opendbc
- https://csselectronics.com/pages/nissan-leaf-can-bus-obd2-soc-state-of-charge
- https://nissanleaf.carhackingwiki.com/index.php/EV-CAN
