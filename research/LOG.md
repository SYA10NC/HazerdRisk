# 調査ログ

書式: `- YYYY-MM-DD | ファイル | ソース件数 | news件数 | メモ`

- 2026-11-01 | 01〜06 | 約190件 | - | 第1弾。ローカルの Claude Code セッションで、サブエージェント6体で並列調査
- 2026-11-02 | 07〜12 | 163件 | - | 第2弾。未然防止アーキテクチャを5論点に分解して調査し、12で統合（【訂正 2026-11-01】日付は 2026-11-01 が正しい）
- 2026-11-01 | 13_industry_safety_architectures.md | ソース28件（本文確認は一部、多くは検索抜粋） | news 4件 | WebFetchが多くのホストで不可。OSS3者の層構成を比較
- 2026-11-01 | ISSUES.md・COVERAGE.md・SOURCES.md 新設 | - | - | 調査の棚卸し。問題点を I-01〜I-11 にタスク化、BACKLOG をゴールプロンプト形式に改め、重複チェック手順（scripts/sources_index.py）を LOOP に追加。既出URL 424件、ファイル間重複 29件
- 2026-11-01 | 14_can_only_multisecond_prediction.md | ソース38件（0/38/0＝新規本文/新規抜粋/既出。全て検索抜粋） | news 3件 | B-01。CANのみ・実車・2秒以上先・偽警報率つきの研究は未発見。CAN系は0.5〜1.5秒、横は約1秒（誤警報約3.1%）止まり
- 2026-11-02 | 15_adas_false_alarm_field_data.md | ソース34件（0/31/3＝新規本文/新規抜粋/既出） | news 4件 | B-02。誤警報率の公的実測は未発見。無効化率はLDWが最大。WebFetch不可(I-01)で本文確認0
- 2026-11-03 | 16_lead_vehicle_signals_by_vehicle.md | ソース30件（24/6/0＝新規本文/新規抜粋/既出） | news 2件 | B-03。距離・相対速度の物理量は Toyota/GM/Mazda/Ford/Hyundai/Honda Nidec。OBD 可視性の車種別一次資料は未発見。J1939 ACC1=PGN 65135
- 2026-11-04 | 17_shrp2_triggers_and_can_reproduction.md | ソース24件（0/21/3＝新規本文/新規抜粋/既出再掲） | news 4件 | B-04。12行のトリガ表は一次未確認。CAN再現の注意5点（微分ノイズ・車輪スリップ・取付軸ずれ・記録周期・段差誤検知）
- 2026-11-05 | 18_pedal_misapplication_low_speed.md | ソース24件（0/24/0＝新規本文/新規抜粋/既出） | news 2件 | B-05。R175 ACPE と国交省2026-01改正を追加。判定入力はアクセル開度・操作速度・車速・シフトに収束。閾値の数値は原文未確認
- 2026-11-06 | 19_intersection_precursors_can_only.md | ソース18件（0/18/0＝新規本文/新規抜粋/既出） | news 4件 | B-06。CANのみで交差点を判定した研究は未発見。SHRP2 衝突時速度は低め（抜粋）。全て抜粋のみ(I-17)
- 2026-11-07 | 20_world_model_and_distillation_for_can_only.md | ソース34件（0/34/0＝新規本文/新規抜粋/既出） | news 3件 | B-07。映像→CAN蒸留で運転リスクを扱う直接研究は未発見。COMODO型蒸留・予測誤差=危険度・ego動力学残差が転用候補。全て抜粋のみ(I-19)
- 2026-11-08 | 21_cross_vehicle_adaptation_for_can.md | ソース31件（0/31/0＝新規本文/新規抜粋/既出） | news 4件 | B-08。事故予兆のCANのみ車種間転移は未発見。IDS中心。ゼロショット困難との2026プレプリント、物理量化・信号同定・時系列UDAを整理。全て抜粋のみ(I-20)
- 2026-11-09 | 22_survival_hazard_models_for_driving.md | ソース28件（0/27/1＝新規本文/新規抜粋/既出） | news 3件 | B-09。CANのみ×深層生存×事故予兆は未発見。秒スケールはNTT系の映像入力のみ。日〜年はCox/Weibull。全て抜粋のみ(I-22)
- 2026-11-10 | 23_older_and_novice_drivers_can_detection.md | ソース36件（0/34/2＝新規本文/新規抜粋/既出） | news 2件 | B-10。CANのみで年齢層・熟練度を推定した研究は未発見。警報データでの高齢者判別・MCI判別・操作量熟練度分類が近い例。全て抜粋のみ(I-24)
- 2026-11-11 | 24_commercial_vehicle_j1939_and_fleet_safety.md | ソース29件（0/29/0＝新規本文/新規抜粋/既出） | news 3件 | B-11。AEBS1/2 の PGN は未確定（EBC1/CCVS1/EBC5・AEBS2 SPN のみ）。国内デジタコ閾値は非公開のまま。全て抜粋のみ(I-01)
- 2026-11-12 | 25_aftermarket_devices_and_unr155_r156.md | ソース28件（0/26/2＝新規本文/新規抜粋/既出） | news 3件 | B-12。後付け機器を直接扱う R155/保安基準の条項は未発見。部品承認は構想段階。全て抜粋のみ(I-01)
- 2026-11-13 | 26_japan_near_miss_db_and_dashcam_data.md | ソース36件（0/35/1＝新規本文/新規抜粋/既出） | news 3件 | B-13。公開DLの国内ヒヤリハットDBは未確認。SMRC・ITARDAとも共同研究/審査型。誤検出約70%の記述あり。全て抜粋のみ(I-01)。B-20 は I-01 のため見送り
- 2026-11-14 | 27_japanese_driving_foundation_and_distillation.md | ソース16件（0/16/0＝新規本文/新規抜粋/既出） | news 5件 | B-22。CANのみの国内資料は未発見。国内各社は映像中心。全て抜粋のみ(I-01)。I-01 のため B-14/15/16/19/20/26 は見送り
- 2026-11-15 | 28_domain_generalization_and_few_shot_adaptation.md | ソース29件（0/29/0＝新規本文/新規抜粋/既出） | news 4件 | B-23。CANのみ×未見車種DG/LODOの事故予兆研究は未発見。HAROOD等のLODO評価、MetaFollower等の少数ショット適応を整理。全て抜粋のみ(I-01)。I-01 のため B-14/15/16/19/20/26 は見送り
- 2026-11-16 | 29_hazard_calibration_and_alert_threshold_design.md | ソース24件（0/24/0＝新規本文/新規抜粋/既出） | news 2件 | B-24。ハザード確率→警報率上限つき閾値の直接研究は未発見。校正は事後補正（Platt/CSD）＋校正曲線、閾値は固定警報率・コスト比・LTT。全て抜粋のみ(I-01)。B-14/15/16/19/20/26 は I-01 のため見送り
- 2026-11-17 | 30_driver_specific_adaptation_evaluation_design.md | ソース20件（0/14/6＝新規本文/新規抜粋/既出再掲） | news 0件 | B-28。CANのみ×同一車両×多人数×事故予兆の公開評価は未発見。DriveDNA の少数ショット利得は約+0.8%と小さい。100-DrivingStyle（100人）が人数面で最有力。全て抜粋のみ(I-01)。B-14/15/16/19/20/26 は I-01 のため見送り
- 2026-11-18 | 31_health_incapacitation_can_precursors.md | ソース21件（0/21/0＝新規本文/新規抜粋/既出） | news 0件 | B-25。CANのみの操作途絶検知の定量評価は未発見。無入力→警告→停止が共通構造、閾値は未確認。全て抜粋のみ(I-01)。B-14/15/16/19/20/26 は I-01 のため見送り
- 2026-11-19 | 32_japanese_brake_intent_and_deceleration_prediction.md | ソース19件（0/18/1＝新規本文/新規抜粋/既出） | news 2件 | B-27。CANのみで1.5秒超のブレーキ意図予測の日本語文献は未発見。ペダル動特性は数百ms級、介入が早すぎると再加速（約1/4）。全て抜粋のみ(I-01)。B-14/15/16/19/20/26 は I-01 のため見送り
- 2026-11-20 | 33_japanese_alarm_fatigue_and_threshold_literature.md | ソース28件（0/27/1＝新規本文/新規抜粋/既出） | news 2件 | B-29。日本語で感度・PPV・誤報率を直接報告した文献は未発見。医療は内訳比率、プラントは EEMUA 191 系、車載は国内不要作動資料。全て抜粋のみ(I-01)。B-14/15/16/19/20/26 は I-01 のため見送り
- 2026-11-21 | 34_alarm_refractory_period_and_rewarning_suppression.md | ソース31件（0/29/2＝新規本文/新規抜粋/既出） | news 0件 | B-30。運転の時間尺度での不応期と警報率の直接研究は未発見。医療は遅延で無効アラーム51〜67%減（孫引き）、階層ルールの先例。全て抜粋のみ(I-01)。B-14/15/16/19/20/26 は I-01 のため見送り
- 2026-11-22 | 35_accelerator_release_and_coasting_onset_prediction.md | ソース22件（0/22/0＝新規本文/新規抜粋/既出） | news 2件 | B-31。CANのみのアクセルオフ予測性能は未発見。国内は地図・信号前提。全て抜粋のみ(I-01)。B-14/15/16/19/20/26 は I-01 のため見送り
- 2026-11-23 | 36_predictive_maintenance_false_alarm_and_threshold_literature.md | ソース21件（0/21/0＝新規本文/新規抜粋/既出） | news 2件 | B-32。日本語の鉄道・製造文献で誤警報率・ARLの数値は未発見。数値は構造振動AEの偽陽性5%・橋梁MEWMAのARL0=370.4など。全て抜粋のみ(I-01)。B-14/15/16/19/20/26 は I-01 のため見送り
- 2026-11-25 | 37_japan_warning_off_rate_and_annoyance_surveys.md | ソース26件（0/25/1＝新規本文/新規抜粋/既出） | news 2件 | B-33。国内一般ドライバーの警報OFF率・煩わしい割合の数値は未発見。理解度・利用意向・OFF/感度切替の仕様のみ。全て抜粋のみ(I-01)。B-14/15/16/19/20/26 は I-01 のため見送り
- 2026-11-26 | 38_arl_design_and_autocorrelated_control_charts.md | ソース16件（0/16/0＝新規本文/新規抜粋/既出） | news 2件 | B-34。日本語で自己相関下の実ARL0数値は未発見（名目370.4のみ）。補正は残差化・EWMAST・ブートストラップ限界・モデル誤差見込み。自前AR(1)計算で超過率は名目のまま。全て抜粋のみ(I-01)。B-14/15/16/19/20/26 は I-01 のため見送り
- 2026-11-27 | 39_j1939_aebs_signals_and_japan_heavy_truck_adas_signal_access.md | ソース32件（0/30/2＝新規本文/新規抜粋/既出再掲） | news 2件 | B-17。AEBS1/2 の PGN は未確定、SPN 5676〜5683 を抜粋で確認。国内4社・FMS の ADAS 信号公開の一次資料は未発見。全て抜粋のみ(I-01)。B-14/15/16/19/20/26 は I-01 のため見送り
- 2026-11-28 | 40_obd_port_adas_signal_visibility.md | ソース46件（7/36/3＝新規本文/新規抜粋/既出再掲） | news 2件 | B-18。車種特定の OBD pin 6/14 実測は未発見。ADAS/レーダは OBD と別バスの間接証拠が一貫、Honda Bosch は物体データ非出力。後付け事例は全てハーネス・後付けセンサ・OEM クラウド。本文は GitHub のみ(I-01)。B-14/15/16/19/20/26 は I-01 のため見送り
- 2026-11-29 | 41_turn_and_intersection_context_from_can.md | ソース22件（7/15/0＝新規本文/新規抜粋/既出） | news 0件 | B-21。CANのみの旋回・交差点検出の精度報告は未発見。米国で交差点右左折の25〜29%がウインカー不使用（抜粋）。CAN＋地図は nuScenes のみ。B-14/15/16/19/20/26 は I-01 のため見送り
- 2026-11-30 | 42_japan_digital_tachograph_and_oem_cloud_safety_events.md | ソース27件（0/27/0＝新規本文/新規抜粋/既出） | news 0件 | B-35。デジタコの ADAS 入力公開は未発見。日野・ふそう(docomap)・日産にクラウド側の作動通知表示（種別不明）。標準APIは急ブレーキ中心。全て抜粋のみ(I-01)。B-14/15/16/19/20/26/36 は I-01 のため見送り
- 2026-12-01 | 43_oem_api_adas_items_tesla_geotab_vss.md | ソース34件（7/25/2＝新規本文/新規抜粋/既出） | news 0件 | B-37。Tesla proto に先行車距離・AEB作動イベントなし、VSS のみ Distance/TimeGap を定義。Geotab Ford に FCW 系項目名（抜粋）。B-14/15/16/19/20/26/36/39 は I-01 のため見送り
- 2026-12-02 | 44_japan_turn_signal_nonuse_measurements.md | ソース20件（0/15/5＝新規本文/新規抜粋/既出再掲） | news 0件 | B-38。日本の交差点右左折の無点灯率は未発見。Honda 観察で30m以上手前の点灯13.3%・0〜10m 35.2%、JAF Mate で車線変更3秒以上前1.5%。取締り件数は年数百件で代理にならない。全て抜粋のみ(I-01)。B-14/15/16/19/20/26/36/39 は I-01 のため見送り
- 2026-12-03 | 45_tesla_alert_names_and_granularity.md | ソース17件（4/10/3＝新規本文/新規抜粋/既出再掲） | news 1件 | B-40。alert_dictionary.csv は公式リポジトリに無し。AEB/FCW/LDW のアラート名は非公式 Tessie の抜粋のみ。tessie.com・tesla.com は I-01 で不可。B-14/15/16/19/20/26/36/39 は見送り
- 2026-12-04 | 46_ddaw_addw_application_dates_and_test_procedures.md | ソース28件（0/27/1＝新規本文/新規抜粋/既出再掲） | news 2件 | B-14。DDAW/ADDW 適用日は二次3〜6件で一致（原文未確認）。DDAW 試験は10名・KSS7以上で真陽性、感度要件の表現に食い違い。UN R182/R183 採択とする二次情報あり。B-15/16/19/20/26/36/39 は I-01 のため見送り
- 2026-12-05 | 47_false_activation_test_criteria_ncap_fmvss_un_jncap.md | ソース約35件（0/31/4＝新規本文/新規抜粋/既出再掲） | news 2件 | B-42。Euro NCAP 2026 に誤警報の減点式は未発見（スコア化2029年の報道）。不要作動は FMVSS 127 S5.3・R152 Annex 3 App.2 が試験（抜粋）。B-17 は 39 と重複で見送り、他は I-01 のため見送り
- 2026-12-06 | 48_road_friction_and_weather_estimation_from_can.md | ソース31件（0/29/2＝新規本文/新規抜粋/既出再掲） | news 2件 | B-44。CAN公開信号のみの路面状態推定の精度報告は未発見（2606.02762 が最も近い）。補正研究はカメラ前提、規格は乾燥路固定（R152 PBC0.9）。B-15/16/19/20/26/36/39/41/43 は I-01 のため見送り
- 2026-12-07 | 49_vehicle_degradation_brake_tire_mass_from_can.md | ソース約49件（0/約49/3＝新規本文/新規抜粋/既出再掲） | news 0件 | B-45。推定値を警報閾値へ反映した例は Ford 特許（US8788176・US10166980）等のみ、実車評価は未発見。全て抜粋のみ(I-01)。B-15/16/19/20/26/36/39/41/43 は I-01 のため見送り
- 2026-12-08 | 50_road_geometry_grade_curve_wrongway_from_can.md | ソース37件（0/37/0＝新規本文/新規抜粋/既出） | news 1件 | B-46。勾配代理・制動エネルギー積算・横加速度余裕は CAN のみで可、カーブ手前警告と逆走判定は地図等が必須（CAN のみの逆走検出は未発見）。全て抜粋のみ(I-01)。B-15/16/19/20/26/36/39/41/43 は I-01 のため見送り
- 2026-12-09 | 51_brake_pressure_decel_request_tpms_in_public_dbc.md | ソース37件（23/13/1＝新規本文/新規抜粋/既出再掲） | news 0件 | B-47。opendbc を clone して DBC を直接確認。要求対実現の両方は Rivian のみ、TPMS 圧力値は Hyundai CAN・Ford のみ、周期属性は Ford のみ。回生分解の論文は未発見。B-15/16/19/20/26/36/39/41/43 は I-01 のため見送り

- 2026-12-10 | 52_regen_torque_signals_in_public_dbc.md | ソース32件（21/10/1＝新規本文/新規抜粋/既出再掲） | news 2件 | B-51。Nm 付き回生トルクは Tesla・Ford・Rivian・Leaf(コミュニティDBC)。Toyota は差分推定、GM は生値、Hyundai/Honda/Subaru/Mazda は無し。ホンダ等は未検索。B-15/16/19/20/26/36/39/41/43 は I-01 のため見送り
- 2026-12-11 | 53_can_message_cycle_times_public_sources.md | ソース23件（8/12/3＝新規本文/新規抜粋/既出再掲） | news 1件 | B-52。周期属性を持つ公開DBCは Think City・Jeep・Pix Moving・Apollo 等のコミュニティ/自動運転シャシのみで量産乗用車の公式値は未発見。ブレーキ圧・操舵角・ペダル10ms（Think City）、TPMS 1000ms（Pix Moving）。日本語資料なし。B-15/16/19/20/26/36/39/41/43 は I-01 のため見送り
- 2026-12-12 | 54_can_log_cycle_time_measurement_attempt.md | ソース16件（3/11/2＝新規本文/新規抜粋/既出再掲） | news 0件 | B-55。zenodo/ieee-dataport/HCRL/kaggle/drive は 403 で生ログ不可、ID 別実測表は未達。BMW CSV の行間隔は中央値85.8ms・最大100ms。B-15/16/19/20/26/36/39/41/43 は I-01 のため見送り
