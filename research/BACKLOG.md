# 調査バックログ

自動調査ループは「未着手」の先頭から1件ずつ処理する（上ほど優先）。テーマを足すときは、下の書式でゴールプロンプトごと追加する。

## テーマの書式（ゴールプロンプト）

各テーマは、サブエージェントにそのまま渡せる形で書く。共通部分（プロジェクト背景、成果物の形、共通の完了条件）は docs/LOOP.md 手順 1 の雛形にあるので、ここにはテーマ固有の部分だけを書く。

```
### B-xx 題名
- ゴール: 何を明らかにするか（1〜2文）
- サブ論点: サブエージェントに割り振る単位（2〜4個）
- 調べる範囲の例: 文献の種類・キーワード・機関
- 扱い済み（調べない）: 既存ファイルと節。COVERAGE.md の該当行
- テーマ固有の完了条件: 件数以外に満たすべき条件
- 効く層: 12 の L0〜L6 のどこに効くか（想定）
```

着手前に docs/LOOP.md 手順 1-1 の重複チェックを行う。扱い済みの範囲だけで終わるテーマは「重複のため見送り」として「完了」に移す。

## 未着手

### B-78 公開DBCでのESP/ABS作動・ヨーレート信号の有無の集計（B-77 の残り）
- 前提: opendbc を git clone できること（73 と同手法。I-01 の影響を受けない）
- ゴール: opendbc 58 DBC で ESP/VSC/ABS 作動フラグ・ヨーレート・横加速度・車輪速の信号名と値定義を集計し、ESC 作動を文脈フラグに使える車種を確定する
- サブ論点: (1) 信号名の機械抽出、(2) 車種別の有無表
- 扱い済み（調べない）: 51・52・72・73 の全ソース
- テーマ固有の完了条件: 固定コミットと抽出法を明記
- 効く層: L0、L3

### B-71 渋滞末尾追突の一次統計と減速開始の実測値（B-70 の残り）
- 前提: ISSUES I-01 解消後（c-nexco・e-nexco・mlit・express-highway・itarda の本文が要る）
- ゴール: 69 の S1・S3・S4・S5・S6・S7 を本文で確認し、渋滞末尾死亡事故の割合・定義、接近時の減速開始TTC・減速度・反応時間を確定する
- サブ論点: (1) NEXCO 資料と ITARDA 統計、(2) 国交省事故調査報告書、(3) 高速道路調査会 H28 報告
- 扱い済み（調べない）: 69 の全ソース以外の論点
- テーマ固有の完了条件: 新ファイルは作らず 69 へ追記・【訂正】で完了
- 効く層: L3、L6

### B-56 B-55 の再実行（ホスト許可後）
- 前提: ISSUES I-12 解消後（ROAD・HCRL のホストが許可されていること）
- ゴール: 54 §5 の未達分。公開生ログから ID 別の周期・ジッタ・欠損を実測し、DBC 公称値と比較する
- サブ論点: (1) ログの取得と形式確認、(2) 周期・ジッタ算出、(3) DBC 比較
- 扱い済み（調べない）: 54 の全ソース、53
- テーマ固有の完了条件: 取得元・件数・算出法を明記
- 効く層: L0

### B-20 R175（ACPE）原文と国交省改正の数値条件の確認
- 前提: ISSUES I-01 解消後
- ゴール: UN R175 00/01 シリーズと国交省2026年1月改正の原文で、速度・障害物距離・踏込み率・クリープ条件を条項番号付きで確定し、18 に追記する
- サブ論点: (1) R175 原文（unece.org）、(2) 国交省改正の別紙、(3) Euro NCAP 低速衝突プロトコルの試験条件
- 扱い済み（調べない）: 18 の全ソース
- テーマ固有の完了条件: 新しいファイルは作らず 18 への追記・【訂正】で完了
- 効く層: L3、L6


### B-15 13で本文未確認だった一次資料の再確認
- 元の題名: 13で本文未確認だった一次資料の再確認（Autoware fail-safe/診断グラフ、RSS式 arXiv 1708.06374、Tesla Safety Score版別定義、Apollo guardian実装の閾値、Wayve公式安全資料）
- 前提: ISSUES I-01（WebFetch 不可）が解消してから着手する。解消していなければ飛ばして次のテーマへ進む
- ゴール: 13 で【抜粋】としたソースを本文で確認し、数値・閾値を確定させるか、誤りがあれば 13 に【訂正】を追記する
- サブ論点: (1) Autoware 公式文書と Apollo の実装コード、(2) Waymo・Mobileye の論文本文（RSS 式は 07 [9] を起点）、(3) Tesla・Toyota の公式ページ、(4) Wayve の一次資料
- 扱い済み（調べない）: 新しい論点は足さない。13 のソースの再確認に限る
- テーマ固有の完了条件: 新しいファイルは作らず、13 への追記で完了とする（LOOP.md 手順 1-4 の例外）。ソースごとに【抜粋】→【本文】への更新か、確認不能の理由を書く
- 効く層: L1、L3（R1）、L5

### B-16 B-01 のCAN系予測論文の本文確認と、2秒以上先の予測の自前検証設計
- ゴール: 14 で抜粋のみだった主要研究（[3][4][7][12][20][22]）の入力信号・ホライズン・偽警報率を本文で確定し、CANのみで1・2・3秒先の予測をどこまでできるか検証する手順を設計に落とす
- サブ論点: (1) 本文確認（I-01 解消が前提）、(2) J-STAGE・IEEE・TR-C・AAP の個別検索（braking intention、leave-one-driver-out、warning burden per 100 km）
- 扱い済み（調べない）: 14 の全ソース（URL）、05 §3.4、08 §3.6
- テーマ固有の完了条件: 前提 I-01 解消後に着手。ホライズン別の性能表を本文根拠で更新する
- 効く層: L3（R4）、L6

### B-19 SHRP2 Baseline Report のトリガ表（12行）と Perez 2017 の閾値別感度を本文で確認
- 前提: ISSUES I-01（WebFetch 不可）が解消してから着手する。解消していなければ飛ばす
- ゴール: 17 で未確認だった SHRP2 トリガ12種の「信号・閾値・継続・最低車速・表番号/ページ」と、Perez ら2017 の閾値別感度を本文で確定する
- サブ論点: (1) Baseline Report PDF（vtechworks 10919/70850）の表、(2) Perez 2017 本文、(3) SHRP2 DAS の加速度計・サンプリング仕様
- 扱い済み（調べない）: 05 §2・§3.1・§3.3、17 の全ソース
- テーマ固有の完了条件: 新しいファイルは作らず、05・17 への追記（【訂正】・追記節）で完了とする
- 効く層: L3（R1・R2）、L6




### B-26 国内ヒヤリハットDBの利用申請手順と信号一覧の一次確認
- 前提: ISSUES I-01 解消後
- ゴール: SMRC研究会・ITARDA ミクロデータ外部提供の申請手順・費用・収録信号（アクセル・操舵の有無）を公式ページ本文で確定する
- サブ論点: (1) SMRC 公式ページ本文、(2) ITARDA 事業報告・規約本文、(3) 約70%誤検出の出典論文
- 扱い済み（調べない）: 26 の全ソース
- テーマ固有の完了条件: 新しいファイルは作らず 26 への追記・【訂正】で完了
- 効く層: L6



### B-36 Toyota DLC3・CAN FD・DoIP と国内各社 SGW の読出し可否の一次確認
- 前提: ISSUES I-01 解消後（mlit.go.jp・manual.toyota.jp 等の本文が要る）
- ゴール: 国内メーカー（トヨタ・ホンダ・日産・スバル・マツダ）の診断コネクタ側ゲートウェイが、受信ブロードキャスト（読出し）を遮断するかを整備情報・国交省 OBD 検査技術資料で確定する
- サブ論点: (1) 国交省 OBD 検査技術資料（001761866.pdf・001269595.pdf）、(2) 各社整備書・外部診断機仕様、(3) UN R155 diagnostics 条項
- 扱い済み（調べない）: 40 の全ソース、16 §2.2、25
- テーマ固有の完了条件: 読出し／書込みの別を会社ごとに表にし、抜粋と本文を区別する
- 効く層: L0

### B-39 経産省トラックデータ標準 API ガイドライン ver2.0 の安全項目表の確定
- 前提: ISSUES I-01 解消後（meti.go.jp 本文が要る）
- ゴール: 標準 API の安全関連項目（急ブレーキ、車間距離、ADAS 作動の有無）と更新周期・イベント型を項目表で確定する
- サブ論点: (1) ver2.0 項目表、(2) 参加メーカーの実装状況（物流MaaS 資料）、(3) 総務省 001037448 の安全装置範囲
- 扱い済み（調べない）: 42 の全ソース
- テーマ固有の完了条件: 項目名・型・周期を表にする
- 効く層: L0、L6

### B-41 UN R182/R183 と国交省の DMS 保安基準改正の原文確認
- 前提: ISSUES I-01 解消後、または boe.es・unece.org が WebFetch 可能な場合
- ゴール: R182/R183 の発効日、警報時間、試験合格基準、国交省の適用範囲と代替基準を原文で確定する
- サブ論点: (1) UNECE WP.29/2026/39 と R183、(2) 国交省 002024951 本文、(3) boe.es の 2023/2590 Annex I Part 2
- 扱い済み（調べない）: 46 の全ソース
- テーマ固有の完了条件: 新しいファイルは作らず 46 への追記・【訂正】で完了
- 効く層: L3、L6

### B-43 Euro NCAP・FMVSS 127 S5.3・UN R152 の不要作動条項の本文確認
- 前提: ISSUES I-01 解消後（cdn.euroncap.com・ecfr.gov・unece.org・mlit.go.jp の本文が要る）
- ゴール: 47 で抜粋のみだった不要作動の試験シナリオ・判定量・閾値（S5.3、R152 Annex 3 Appendix 2、Euro NCAP penalty 式）を条項番号付きで確定する
- サブ論点: (1) Euro NCAP Vehicle Assistance・Assisted Driving v1.2、(2) 571.127 S5.3/S6.x と 2024-09054 前文、(3) R152 Annex 3 App.2 と児島・波多野 2021
- 扱い済み（調べない）: 47 の全ソースの範囲。新しい論点は足さない
- テーマ固有の完了条件: 新しいファイルは作らず 47 への追記・【訂正】で完了
- 効く層: L3、L5、L6

### B-60 降坂ブレーキ過熱の走行時対流係数・ディスク諸元と GSRS 係数の本文確認
- 前提: ISSUES I-01 解消後（saemobilus・wyoming DOT・mlit の本文が要る）
- ゴール: 60 で抜粋のみだった式（Limpert h、GSRS K1/K2 の指数符号、Ampadu 2023 の K2）と乗用車ディスク諸元を本文で確定し、60 §4 の試算を出典付きに置き換える
- サブ論点: (1) Limpert・GSRS・Ampadu の本文、(2) 小山町事故報告書の本文（勾配・速度・温度・変速段）、(3) 乗用車・大型車のディスク質量・表面積
- 扱い済み（調べない）: 60 の全ソース、50
- テーマ固有の完了条件: 60 へ追記で完了（新ファイルは作らない）
- 効く層: L1、L3

### B-62 道路構造令の横すべり摩擦係数 f と設計横加速度の対応
- 前提: ISSUES I-01 解消後（mlit.go.jp の本文が要る）
- ゴール: 設計速度別の f・片勾配・最小半径から設計横加速度を換算し、実走の百分位と比較する
- サブ論点: (1) 道路構造令解説、(2) 国総研資料、(3) 換算表
- 扱い済み（調べない）: 61 の全ソース
- テーマ固有の完了条件: 表に設計速度・f・換算横加速度・出典URL
- 効く層: L3、L5

### B-65 ブリッツ・Racelogic 等の車種別 CAN/OBD 項目表の本文確認
- 前提: ISSUES I-01 解消後（blitz.co.jp・racelogic.co.uk の本文が要る）
- ゴール: ブリッツ適合表（日産・マツダ・スバル）と Racelogic Note E12 の信号表で、e-POWER 等の表示項目・ID を確定する
- サブ論点: (1) ブリッツ適合表 PDF、(2) Racelogic 車種別 CAN PDF
- 扱い済み（調べない）: 64 の全ソース
- テーマ固有の完了条件: 新しいファイルは作らず 64 への追記で完了
- 効く層: L0

### B-69 サポカー2.0・L4 報告・FR 2026-24140 の本文確認（68 の抜粋解消）
- 前提: ISSUES I-01 解消後（mlit.go.jp・transportation.gov の本文が要る）
- ゴール: 68 で抜粋のみだった報告対象の定義、サポカー2.0 の8技術の一覧、AEB 故障検知手順の条文を本文で確定する
- サブ論点: (1) mlit 002049114・002049102、(2) サポカー2.0 コンセプト資料、(3) FR 2026-24140 本文
- 扱い済み（調べない）: 68 以外の論点
- テーマ固有の完了条件: 新ファイルは作らず 68 へ追記・【訂正】で完了
- 効く層: L0、L1、L6

### B-76 公開ログでの無効時の値の実測（B-75 の残り）
- 前提: ISSUES I-12 解消後（Hugging Face・Academic Torrents 等の公開ログのホストが許可されていること）
- ゴール: Toyota・Honda の LONG_DIST・RADAR_STATUS の無効時の値（最大値・ゼロ固定・凍結）を公開ログで実測する
- サブ論点: (1) ログの取得、(2) 出現頻度の算出
- 扱い済み（調べない）: 72・73 の全ソース
- テーマ固有の完了条件: 取得元・件数・算出法を明記
- 効く層: L0、L1

## 完了

- 2026-12-30 B-74 完了 → research/72_public_dbc_invalid_value_definitions.md（opendbc 58 DBC の無効値定義抽出。全て DBC 本文確認）

- 2026-12-30 B-73（バックログ外・I-01 前提のテーマが全て飛ばしのため追加実施）完了 → research/71_can_signal_integrity_e2e_freshness_and_invalid_values.md（E2E・欠落・無効値。opendbc 実装4件は本文要約、他は抜粋のみ）

- 2026-12-27 B-70（バックログ外・I-01 前提のテーマが全て飛ばしのため追加実施）完了 → research/69_queue_tail_and_stationary_vehicle_approach_can_only.md（渋滞末尾・停止車両接近。CANのみの検出研究は未発見。全23件抜粋のみ）

- 2026-12-22 B-63 完了 → research/64_e_power_mx30_e_boxer_honda_e_regen_signals.md（日系 HEV/EV の回生トルク PID/ID は確定できず。opendbc 最新で Honda e は回生段選択のみ。新規25件は全て抜粋のみ。B-56 は I-12、B-15/16/19/20/26/36/39/41/43/60/62 は I-01 のため見送り）
- 2026-12-22 B-58 完了 → research/63_japan_hev_ev_diag_data_monitor_regen_items.md（診断機項目名は三菱 MUT-III の Motor torque/Regeneration limitation のみ抜粋で確認。Honda IMA 0x115 は負＝回生（逆解析資料）、Leaf AZE0 0x1CB/0x1D5/0x260 の DBC 定義。ev-obd-pids・WiCAN の日系に回生 PID なし。本文7／抜粋16。B-56 は I-12、B-15/16/19/20/26/36/39/41/43/60/62 は I-01 のため見送り）
- 2026-12-22 B-17 重複のため見送り（参照: 39）

- 2026-12-20 B-61 完了 → research/61_lateral_accel_percentiles_and_esc_limits.md（95/99パーセンタイルは未確定。SHRP2 左折ピーク約0.315 g、FMVSS 126 はヨーレート減衰基準、スキッドパッド0.93〜1.18 g。ESC 介入閾値は公開出典なし。全31件抜粋のみ。IEEE DataPort の CSV 自前集計が候補。B-56 は I-12、B-15/16/19/20/26/36/39/41/43/60 は I-01 のため見送り）元のB-61定義: SHRP2 参照データ等による選択横加速度の百分位分布と車種別限界値（サブ論点: SHRP2、ESC 規格、国内和文）

- 2026-12-18 B-50 完了 → research/60_downhill_brake_heat_and_curve_limit_params.md（降坂事故は高変速段＋フットブレーキ反復→フェード、小山町は約11%下り。自前試算で補助ブレーキ無し5kmで約260℃【推察】。乾燥路限界・ESC介入横加速度は未取得。全32件抜粋のみ。B-56 は I-12、B-15/16/19/20/26/36/39/41/43 は I-01 のため見送り。B-60・B-61 を追加）

- 2026-12-17 B-58（EV-CANlogs 版）完了 → research/59_leaf_ev_canlogs_regen_power_balance_verification.md（ZE1・AZE0 の 0x1DA 負=回生、機械/電気収支0.91。CAR-CAN の 0x1CB/0x1D5 は公開ログ無しで未検証。B-56 は I-12、B-15/16/19/20/26/36/39/41/43 は I-01 のため見送り）

- 2026-12-16 B-54 完了 → research/58_leaf_obd_visibility_and_regen_log_verification.md（ZE1 は OBD 隔離、回生信号は CAR-can_AZE0 のみ、LeafLogs で負=回生を自前確認。コミット固定 6eca0f8）。元のB-54定義は 58 の構成と同じ

- 2026-12-15 B-53 完了 → research/57_japan_hev_ev_regen_signals_public_sources.md（日本向け HEV/EV の回生・モータトルク DBC は未発見。三菱 PHEV の ID 287 は未検証の式のみ、トヨタは診断 PID、アクア/Prius c は HV-ECU 内部がシリアル混成。本文9／抜粋約30。B-56 は I-12、B-15/16/19/20/26/36/39/41/43 は I-01 のため見送り。B-58 を追加）

- 2026-12-13 B-48 完了 → research/55_mass_brake_correction_stopping_distance_calc.md（減速度−10/−20/−30%で制動距離+11/+25/+43%、100km/h の試算でTTC相当0.19/0.43/0.74s。定員乗車+7〜16%・バン500kg+19〜36%・摩耗タイヤ+6〜25%は報道抜粋のみ。反応時間差が補正より大きい。新規抜粋22／既出3。B-15/16/19/20/26/36/39/41/43/56 は I-01 のため見送り）

- 2026-12-09 B-47 完了 → research/51_brake_pressure_decel_request_tpms_in_public_dbc.md（opendbc の DBC を直接読み、ブレーキ圧は20超のプラットフォームに存在するが単位付きは Rivian・PSA・VW MEB 等のみ。要求と実現の両方があるのは Rivian のみ。TPMS 圧力値は Hyundai CAN と Ford のみ。周期属性は Ford のみ。回生分解の論文は未発見。本文23／抜粋13。B-15/16/19/20/26/36/39/41/43 は I-01 のため見送り）

- 2026-12-08 B-46 完了 → research/50_road_geometry_grade_curve_wrongway_from_can.md（勾配代理は1997年の和文等、CAN のみで可能なのはブレーキ非介入時の勾配代理・制動エネルギー積算・進行中の横加速度余裕。カーブ手前警告・逆走判定は地図/GNSS/カメラ必須で、CAN のみの逆走検出は未発見。全37件抜粋のみ。B-15/16/19/20/26/36/39/41/43 は I-01 のため見送り）

- 2026-12-07 B-45 完了 → research/49_vehicle_degradation_brake_tire_mass_from_can.md（ブレーキ劣化・タイヤ・質量のCAN推定は特許・SAE中心。推定値を警報閾値へ反映した例は Ford 特許（US8788176・US10166980）等のみで、実車評価は未発見。全件抜粋のみ。B-15/16/19/20/26/36/39/41/43 は I-01 のため見送り）

- 2026-12-06 B-44 完了 → research/48_road_friction_and_weather_estimation_from_can.md（CAN公開信号のみの路面状態推定の精度報告は未発見。補正研究はカメラ前提、規格は乾燥路固定。全29件抜粋のみ。I-01 のため B-15/16/19/20/26/36/39/41/43 は見送り）

- 2026-12-05 B-42 完了 → research/47_false_activation_test_criteria_ncap_fmvss_un_jncap.md（誤警報・不要作動の評価基準。全件抜粋のみ。B-17 は 39 と重複のため見送り（参照: 39）、他は I-01 のため見送り）

- 2026-12-04 B-14 完了 → research/46_ddaw_addw_application_dates_and_test_procedures.md（全27件抜粋のみ。適用日は二次で一致、原文は I-01 のため未確認。UN R182/R183 は二次のみ。B-15/16/19/20/26/36/39 は見送り）

- 2026-12-03 B-40 完了 → research/45_tesla_alert_names_and_granularity.md（alert_dictionary.csv は公式リポジトリに存在せず＝前提が誤り。ADAS アラート名は Tessie 等の非公式サイトの抜粋のみ。B-14/15/16/19/20/26/36/39 は I-01 のため見送り）

- 2026-12-02 B-38 完了 → research/44_japan_turn_signal_nonuse_measurements.md（日本の交差点右左折の無点灯率は未発見。Honda 観察で30m以上手前の点灯13.3%・0〜10mが35.2%、JAF Mate 高速車線変更で3秒以上前1.5%、全て抜粋のみ。B-14/15/16/19/20/26/36/39 は I-01 のため見送り）
- 2026-11-30 B-35 完了 → research/42_japan_digital_tachograph_and_oem_cloud_safety_events.md（デジタコの ADAS 入力公開は未発見。日野・ふそう(docomap)・日産にクラウド側の作動通知表示（種別不明）。標準APIは急ブレーキ中心。全27件抜粋のみ。B-14/15/16/19/20/26/36 は I-01 のため見送り）
- 2026-11-29 B-21 完了 → research/41_turn_and_intersection_context_from_can.md（CANのみの旋回・交差点検出の精度報告は未発見。米国で交差点右左折の25〜29%がウインカー不使用（抜粋）。CAN＋地図の公開データは nuScenes のみ。本文7（GitHub）／抜粋15。B-14/15/16/19/20/26 は I-01 のため見送り）
- 2026-11-28 B-18 完了 → research/40_obd_port_adas_signal_visibility.md（車種特定の OBD 実測は未発見。ADAS/レーダは別バスの間接証拠、Honda Bosch は物体データ非出力。本文7／抜粋36。B-14/15/16/19/20/26 は I-01 のため見送り）
- 2026-11-27 B-17 完了 → research/39_j1939_aebs_signals_and_japan_heavy_truck_adas_signal_access.md（AEBS1/2 の PGN は未確定、SPN 5676〜5683 は抜粋。国内4社・FMS の ADAS 信号公開は一次資料未発見。全30件抜粋のみ。B-14/15/16/19/20/26 は I-01 のため見送り）

- 2026-11-26 B-34 完了 → research/38_arl_design_and_autocorrelated_control_charts.md（日本語で自己相関下の実ARL0数値は未発見、名目370.4のみ。補正は残差化・EWMAST・ブートストラップ限界・モデル誤差見込み。全16件抜粋のみ。B-14/15/16/19/20/26 は I-01 のため見送り）
- 2026-11-25 B-33 完了 → research/37_japan_warning_off_rate_and_annoyance_surveys.md（国内一般ドライバーの警報OFF率・煩わしい割合は未発見。理解度・利用意向・OFF/感度切替仕様のみ。全25件抜粋のみ。B-14/15/16/19/20/26 は I-01 のため見送り）
- 2026-11-23 B-32 完了 → research/36_predictive_maintenance_false_alarm_and_threshold_literature.md（日本語の鉄道・製造文献で誤警報率・ARLの数値は未発見。数値は構造振動AEの偽陽性5%、橋梁MEWMAのARL0=370.4など。全21件URL抜粋のみ。B-14/15/16/19/20/26 は I-01 のため見送り）
- 2026-11-22 B-31 完了 → research/35_accelerator_release_and_coasting_onset_prediction.md（CANのみのアクセルオフ予測のホライズン別性能は未発見。国内は地図・信号・ITS 前提。全22件抜粋のみ。B-14/15/16/19/20/26 は I-01 のため見送り）
- 2026-11-21 B-30 完了 → research/34_alarm_refractory_period_and_rewarning_suppression.md（運転の時間尺度での不応期と警報率の関係は未発見。医療の遅延14〜19秒で無効アラーム51〜67%減（孫引き）、NICU RCT 90秒遅延で5.2→1.6件/時。FCW/LDW の再警報秒数は未発見。全29件抜粋のみ。B-14/15/16/19/20/26 は I-01 のため見送り）
- 2026-11-20 B-29 完了 → research/33_japanese_alarm_fatigue_and_threshold_literature.md（日本語で感度・PPV・誤報率を直接報告した文献は未発見。医療モニタの内訳比率、プラントの EEMUA 191 系・正常データ閾値、車載の国内不要作動資料を整理。全27件抜粋のみ。B-14/15/16/19/20/26 は I-01 のため見送り）
- 2026-11-19 B-27 完了 → research/32_japanese_brake_intent_and_deceleration_prediction.md（CANのみ・1.5秒超のブレーキ意図予測の日本語文献は未発見。全18件抜粋のみ。追加検索「アクセル戻し・惰行開始」は B-31 へ）
- 2026-11-18 B-25 完了 → research/31_health_incapacitation_can_precursors.md（CANのみで完全な操作途絶を定量評価した論文は未発見。規制・特許・量産は「無入力→警告→停止」構造、閾値は抜粋になし。全21件抜粋のみ。B-14/15/16/19/20/26 は I-01 のため見送り）
- 2026-11-17 B-28 完了 → research/30_driver_specific_adaptation_evaluation_design.md（CANのみ×同一車両×多人数×事故予兆の公開評価は未発見。DriveDNA のドライバー非重複＋少数ショット枠を雛形に評価手順案。全新規14件抜粋のみ。B-14/15/16/19/20 は I-01 のため見送り）
- 2026-11-16 B-24 完了 → research/29_hazard_calibration_and_alert_threshold_design.md（離散時間ハザード→走行時間あたり警報率の上限保証つき閾値選択の直接研究は未発見。校正評価・固定警報率運用・LTT/共形を整理。全24件抜粋のみ。B-14/15/16/19/20/26 は I-01 のため見送り）
- 2026-11-15 B-23 完了 → research/28_domain_generalization_and_few_shot_adaptation.md（CANのみ×未見車種DG/LODOの事故予兆研究は未発見。HAROOD等のLODO評価、MetaFollower等の少数ショット適応を整理。全29件抜粋のみ。B-14・15・16・19・20・26 は I-01 のため見送り）
- 2026-11-14 B-22 完了 → research/27_japanese_driving_foundation_and_distillation.md（CANのみの操作列基盤モデル・蒸留・世界モデルの日本語資料は未発見。国内各社は映像中心。全16件抜粋のみ。B-14・B-15・B-16・B-19・B-20・B-26 は I-01 のため見送り）
- 2026-11-13 B-13 完了 → research/26_japan_near_miss_db_and_dashcam_data.md（公開DLは未確認。入手は共同研究・会員制・審査付き。全抜粋のみ。B-20 は I-01 のため見送り）。元のB-13定義（サブ論点: 東京農工大DB、JARI・ITARDA、保険・タクシーのドラレコ研究利用）は 26 の構成と同じ
- 2026-11-12 B-12 完了 → research/25_aftermarket_devices_and_unr155_r156.md（後付け機器を直接扱う条項は未発見。全ソース抜粋のみ。原文確認は I-01 解消後。B-20 は I-01 のため見送り）
- 2026-11-11 B-11 完了 → research/24_commercial_vehicle_j1939_and_fleet_safety.md（AEBS1/2 の PGN は未確定、EBC1/CCVS1/EBC5 のみ。国内デジタコ閾値は非公開のまま。全29件抜粋のみ。B-20 は I-01 のため見送り）。元のB-11定義は 24 の構成と同じ
- 2026-11-10 B-10 完了 → research/23_older_and_novice_drivers_can_detection.md（CANのみで年齢層・熟練度を推定した研究は未発見。近い例は警報データでの高齢者判別、MCI判別、操作量による熟練度分類。全34件抜粋のみ。B-20 は I-01 のため見送り）
- 2026-11-09 B-09 完了 → research/22_survival_hazard_models_for_driving.md（CANのみ×深層生存×事故予兆は未発見。秒スケールは映像入力のNTT系のみ。全27件抜粋のみ）。元のB-09定義（ゴール: 運転データへの生存分析・ハザードモデル適用研究の収集と秒単位予兆検知への適否評価。サブ論点: ドライバー単位、秒〜分の事象時間、他分野の多変量時系列ハザード）は 22 の構成と同じ
- 2026-11-01 第1弾 01〜06（CAN運転行動、ドライバー状態、データセット、ADAS規格、ヒヤリハット、産業事例）
- 2026-11-02 第2弾 07〜12（安全監視アーキテクチャ、リスク評価、MLモデル、警報と検証、デプロイ、統合アーキテクチャ）
  - 【訂正 2026-11-01】日付は 2026-11-01 が正しい（各ファイルの調査日による。ISSUES I-06）
- 2026-11-01 第3弾（自動ループ）13_industry_safety_architectures.md（企業・OSSの安全アーキテクチャ比較）
- 2026-11-01 B-01 完了 → research/14_can_only_multisecond_prediction.md（CANのみ・実車・2秒以上・偽警報率つきは未発見。全ソース抜粋のみ）。元のB-01定義（サブ論点: 縦・横・ドライバー状態・評価方法）は上記ファイルの構成と同じ
- 2026-11-02 B-02 完了 → research/15_adas_false_alarm_field_data.md（分母つき誤警報率は未発見。全ソース抜粋。FMVSS 127 の数値と ODI resume は I-01 解消後に再確認）
- 2026-11-03 B-03 完了 → research/16_lead_vehicle_signals_by_vehicle.md（車種×信号の表。OBD 可視性の車種別一次資料は未発見。本文確認24件）。元のB-03定義（ゴール: opendbc 等の radar/ACC/PCS 信号を持つ車種の整理とOBD可視性。サブ論点: opendbc、ゲートウェイ、J1939/CAN-FD）は 16 の構成と同じ
- 2026-11-05 B-05 完了 → research/18_pedal_misapplication_low_speed.md（UN R175 ACPE と国交省2026年1月改正、センサ無し型の判定入力は アクセル開度・操作速度・車速・シフトに収束。全24件抜粋のみ。R175・国交省の数値条件は原文未確認で、I-01 解消後に再確認）。元のB-05定義は 18 の構成と同じ
- 2026-11-04 B-04 完了 → research/17_shrp2_triggers_and_can_reproduction.md（12行のトリガ表は一次未確認。全ソース抜粋のみ。CAN 再現の注意5点を整理）。元のB-04定義（ゴール: SHRP2 の運動学トリガの種類・閾値・後処理を一次資料で確定し CAN での再現可否を整理。サブ論点: トリガ仕様、トリガ別有効率、CAN 信号との対応）は 17 の構成と同じ。残りは B-19
- 2026-11-06 B-06 完了 → research/19_intersection_precursors_can_only.md（CANのみで交差点を判定した研究は未発見。SHRP2 系は地図・アノテーション由来。全18件抜粋のみ）。元のB-06定義（ゴール: 交差点・出会い頭・右左折事故について自車CANだけで観測できる予兆を扱った研究を集める。サブ論点: 交差点進入速度プロファイル、右左折操作と事故、一時停止違反検知。扱い済み: 07 §6、08 §3.4）は 19 の構成と同じ
- 2026-11-07 B-07 完了 → research/20_world_model_and_distillation_for_can_only.md（映像→CAN蒸留で運転リスクを扱う研究は未発見。全34件抜粋のみ。B-20 は I-01 のため見送り）
- 2026-11-08 B-08 完了 → research/21_cross_vehicle_adaptation_for_can.md（事故予兆のCANのみ車種間転移は未発見。IDS中心。全31件抜粋のみ。B-20 は I-01 のため見送り）。元のB-08定義は 21 の構成と同じ
- 2026-12-01 B-37 完了 → research/43_oem_api_adas_items_tesla_geotab_vss.md（Tesla proto・Geotab OEM・High Mobility・VSS。Geotab/High Mobility/Tesla 公式本文は I-01 のため抜粋のみ）

（B-14 の元の定義。2026-12-04 に 46 で処理）

### B-14 DDAW/ADDW（EU 2021/1341 ほか）の適用時期と試験法の原文確認
- ゴール: DDAW（EU 2021/1341）・ADDW（EU 2023/2590）の適用時期と試験手順（KSS 基準、感度要件）を原文で確定し、CAN のみ方式で満たせる要件を整理する
- サブ論点: (1) 適用時期（新型車・全新車）、(2) DDAW 附属書の試験手順、(3) ADDW の要件と CAN のみ方式の限界
- 調べる範囲の例: EUR-Lex、UNECE、Euro NCAP の DSM プロトコル
- 扱い済み（調べない）: 02 R1・R2（概要と KSS≥8・感度40%超）、04（法規一覧）。eur-lex の 2021/1341・2023/2590 は既出URL
- テーマ固有の完了条件: 条項番号付きで書く。02 の「適用時期は要確認」を確定させ、必要なら 02 に【訂正】を追記する
- 効く層: L3（R5）、L6
- B-51 回生協調車の回生トルク指令・実績信号の公開 DBC 調査（2026-12-10、research/52_regen_torque_signals_in_public_dbc.md）
- B-52 乗用車 CAN 送信周期の公開資料探索（2026-12-11、research/53_can_message_cycle_times_public_sources.md）
- B-55 公開 CAN ログ ID 別周期の自前実測（2026-12-12、research/54_can_log_cycle_time_measurement_attempt.md）。ホスト拒否で生ログ不可のため部分達成。再実行は ISSUES I-12 解消後
- B-49 完了 2026-12-14: 56_japanese_mass_brake_estimation_and_aeb_threshold_literature.md（全て抜粋のみ。本文確認は I-13 解消後）
- 2026-12-21 B-57 完了 → research/62_passenger_car_mass_ratio_and_dry_decel_values.md（定員乗車の質量比は軽いほど大きい。乾燥路の換算減速度は約8.7〜10 m/s²。全て抜粋のみ）
- 2026-12-23 B-59 完了 → research/65_leaf_car_can_azae0_brake_regen_ids_verification.md（AZE0 実ログの自前復号で 0x1D5/0x1CB/0x292 は非負と確認、0x1CA は AZE0 に無し。単位は未確認）。B-66 を追加

- 2026-12-25 B-64 完了 → research/66_battery_power_regen_estimation_and_engine_charge_separation.md（電池電力積分の回生推定の誤差付き報告は未発見。Clarity 約22%は出典未確認。全28件抜粋のみ）
- 2026-12-25 B-66 完了 → research/67_leaf_azae0_full_log_decel_regression_by_mode.md（走行ログは105本中9本。D モード制動で 0x1D5 の R² 0.47〜0.67、傾きは走行ごとに2〜4倍ずれ、B モードは 0x1D5 ほぼ 0）。元の B-66 定義は 65 の構成と同じ
- 2026-12-26 B-59 重複のため見送り（参照: 65・67。12-23 に完了済みで未着手欄に残っていたため削除）
- 2026-12-26 B-68（バックログ外・I-01 前提のテーマが全て飛ばしになったため追加実施）完了 → research/68_japan_support_car_2_0_l4_reporting_and_aeb_deadline_can_implications.md（サポカー2.0 区分・L4 報告のヒヤリハット定義・FR 2026-24140 の故障検知手順。全て抜粋のみ）

- 2026-12-29 B-72（バックログ外・I-01 前提のテーマが全て飛ばしのため追加実施）完了 → research/70_cut_in_and_lead_target_switch_can_only.md（割込み。全26件抜粋のみ）
- 2027-01-01 B-75 一部完了（サブ論点1）→ research/73_dbc_fault_reserved_extended_extraction.md。サブ論点2（ログ実測）は B-76 へ
- 2027-01-02 B-77（バックログ外・I-01 前提のテーマが全て飛ばしのため追加実施）完了 → research/74_single_vehicle_road_departure_can_precursors.md（単独事故の統計・ESC/LDW 効果・CAN のみ予兆。全43件抜粋のみ。CANのみ×実路×リードタイム・偽警報率の研究は未発見）。B-78 を追加
