# CANデータのみによる有人運転の事故予防 — オープンソース調査 索引

- 調査日: 2026-11-01
- 目的: 有人運転車両で、CANバスから取得できるデータのみを用いて事故の予兆を検知・警告する。そのための論文・記事・公式発表・データセットを収集する
- 方法: テーマごとにサブエージェントを1体ずつ立て、ゴールプロンプト（ゴール・調査範囲・成果物構成・完了条件）に従って並列で調査した
- 共通ルール: すべてのソースにURLを付け、検索結果またはfetchで実在を確認したものだけを載せた。推察には「【推察】」を付けた

## ファイル一覧

1. [01_can_driving_behavior_detection.md](01_can_driving_behavior_detection.md) — CAN運転行動・危険運転検知（29件、うち論文21件）
2. [02_driver_state_estimation.md](02_driver_state_estimation.md) — ドライバー状態推定（眠気・注意散漫・飲酒・体調急変）（26件、うち論文14件）
3. [03_can_datasets_and_tools.md](03_can_datasets_and_tools.md) — 公開CANデータセット・DBC・ツール（参考文献48項目、うちデータセット20種、論文12本）
4. [04_adas_standards_official.md](04_adas_standards_official.md) — ADAS・規格・法規・公式発表・事故統計（36件）
5. [05_near_miss_and_crash_prediction.md](05_near_miss_and_crash_prediction.md) — ヒヤリハット検知・代理安全指標・事故予測（35件、うち論文26件）
6. [06_telematics_industry_cases.md](06_telematics_industry_cases.md) — テレマティクス保険・フリート管理などの産業事例（35件）

### 第2弾：未然防止アーキテクチャの深掘り（2026-11-02）

【訂正 2026-11-01】第2弾の日付は 2026-11-01 が正しい（各ファイルの調査日による。ISSUES I-06）

7. [07_safety_supervisor_architectures.md](07_safety_supervisor_architectures.md) — 安全監視・ガーディアン型のシステム全体構成（24件）
8. [08_risk_assessment_algorithms.md](08_risk_assessment_algorithms.md) — リスク評価・予測アルゴリズム（31件）
9. [09_ml_model_architectures.md](09_ml_model_architectures.md) — CAN時系列MLモデルの構成（27件）
10. [10_warning_intervention_and_validation.md](10_warning_intervention_and_validation.md) — 警報・介入の設計と検証手法（37件）
11. [11_deployment_architectures.md](11_deployment_architectures.md) — 実装・デプロイ構成（44件）
12. **[12_integrated_architecture.md](12_integrated_architecture.md) — 07〜11を統合した参照アーキテクチャと導入ロードマップ**

### 第3弾：自動調査ループ

13. [13_industry_safety_architectures.md](13_industry_safety_architectures.md) — 自動運転・ADAS企業／OSSの安全アーキテクチャ比較（28件。本文を読めたのはREADME等の一部で、多くは検索抜粋）
14. [14_can_only_multisecond_prediction.md](14_can_only_multisecond_prediction.md) — CANのみで数秒以上先の危険を予測した研究の探索（38件、全て検索抜粋）。CAN系の実車予測は0.5〜1.5秒止まりで、CANのみ・実車・2秒以上・偽警報率つきは未発見

16. [16_lead_vehicle_signals_by_vehicle.md](16_lead_vehicle_signals_by_vehicle.md) — 先行車情報（レーダ/ACC）が CAN に出る車種の整理（30件：新規本文24／抜粋6）。距離・相対速度の物理量は Toyota・GM・Mazda・Ford・Hyundai・Honda Nidec にあり、VW・Tesla は段階フラグ／ECU算出TTC中心。OBD での可視性を車種別に明記した資料は未発見。J1939 は ACC1（PGN 65135）に距離・速度・FCW

21. [21_cross_vehicle_adaptation_for_can.md](21_cross_vehicle_adaptation_for_can.md) — CAN信号の車種間ドメイン適応・転移学習（B-08。31件：新規本文0／抜粋のみ31）。事故予兆のCANのみ車種間転移は未発見。IDS中心。信号同定・パラメータ推定・時系列UDAを整理

28. [28_domain_generalization_and_few_shot_adaptation.md](28_domain_generalization_and_few_shot_adaptation.md) — 運転・CAN時系列のドメイン汎化・少数ショット適応（B-23。29件：新規本文0／抜粋のみ29）。CANのみ×未見車種DG／LODOの事故予兆研究は未発見。HAROOD型LODO評価、ドライバー単位MAML・クラスタ割当、テスト時更新、低ランク残差を整理

### 運用ファイル（重複調査の防止とタスク管理）

- [COVERAGE.md](COVERAGE.md) — 調査済み論点の網羅表。新しい調査の前に必ず読む
- [SOURCES.md](SOURCES.md) — 既出URLの索引（`python3 scripts/sources_index.py` で自動生成）
- [ISSUES.md](ISSUES.md) — 調査の問題点とタスク
- [BACKLOG.md](BACKLOG.md) — 未着手テーマ（テーマごとのゴールプロンプト付き）
- 注記（2026-11-01）: 各ファイルの件数表記は基準が統一されていない（ISSUES I-10）。今後は「新規（本文確認）／新規（抜粋のみ）／既出の再掲」の3区分で書く
- [64_e_power_mx30_e_boxer_honda_e_regen_signals.md](64_e_power_mx30_e_boxer_honda_e_regen_signals.md) — e-POWER・MX-30・e-BOXER・ホンダ e・Toyota HV の回生/モータトルク公開情報（B-63、全て抜粋のみ・PID 確定なし）

## テーマ横断の要点

### 1. 既存ADASとの棲み分け（04）
- 直前の衝突回避は、UN-R152 と FMVSS 127（2029年適用）によって既存のAEBが担う
- CAN型システムが担うのは、数秒〜数十秒前の予兆、10 km/h未満の低速域、踏み間違い、ドライバー状態の低下である【推察】

### 2. CANで取れる危険指標（01・05・06）
- 急加減速・急旋回は、加速度とヨーレートに閾値を当てる方式が業界標準である
  - 01の例: 急ブレーキ ≤−0.45g、急発進 ≥0.35g、急旋回 ≥0.50g
  - 06の例: Tesla は急ブレーキ0.3g・急旋回0.4g、Geotab は車格別に急ブレーキ −0.47〜−0.61g
- 産業界のリスク指標は「急加速・急ブレーキ・急旋回・速度超過・深夜走行・走行距離」の6つにほぼ集約される（06）
- TTC・THW・DRACは、レーダの前方車両情報がCANに流れていれば計算できる。PETは計算できない（05）

### 3. ドライバー状態（02・04）
- ステアリング主体の眠気検知は、2009〜10年から量産車に載っている（Mercedes、Bosch/VW。現在はマツダ・日産・ホンダも）
- EUのDDAW（2021/1341）は、車両信号ベースの眠気検知を認めている。評価基準はKSS≥8で感度40%超である。CANのみで満たせる可能性がある
- 脇見（ADDW、Euro NCAP 2026）は視線で定義されているため、CANのみでは対応が難しい

### 4. 精度と限界（01・02・05）
- 固定閾値のトリガは適合率が低い
  - SHRP2の最良トリガでも、本物のニアミスに当たる割合は22%
  - 100-Car では、無効:有効の比が2:1〜51:1
- 機械学習の報告値
  - 約1秒先のニアミス予測で精度90%超
  - ラベルなし手法GSSMで、予測の先行時間の中央値2.6秒
- 眠気推定の精度は、シミュレータで96%、実路で約78%と差が大きい
- 偽警報率の報告はほとんどない。一方、Euro NCAP 2026 は誤警報を問題視しているため、偽警報率を主要KPIにすべきである

### 5. データ入手性（03）
- 公開CANデータの多くは侵入検知（IDS）用で、ラベルは攻撃のみ。事故・ニアミスのラベルはない
- 試作の第一候補は comma2k19（33時間、MITライセンス）と opendbc の組み合わせ
- 事故・ニアミスのラベルがあるのは SHRP2（衝突1,549件／ニアミス2,705件）と 100-Car に限られる。どちらも10Hzに加工済みの変数で、利用には申請が要る
- ラベル不足には、正常運転を学習して逸脱を検出する方式（OCSVM、自己符号化器）が現実的である（01）

### 6. 差別化の余地（06）
- CAN単独でリアルタイムに予兆を検知する公開事例は見当たらない
- 公表されている事故削減効果（トヨタ×あいおいニッセイ同和損保 約3割減、Samsara −73% など）は、自社分析や、カメラ・コーチング込みの数値が多い

## 確認しきれなかった点（各ファイルに詳細あり）
- 一部のソースは、PDFを取得・抽出できなかったため、検索結果の抜粋をもとに記述している（01・05・06）
- 有償規格（ISO 15623 / 22839 / 17361）の数値要件は未確認（04）
- 警察庁の事故類型別の数値は、原典の表（e-Stat）を取得していない（04）
- DDAW・ADDWの適用時期は「要確認」（02）
- 一部データセットのライセンスと、東京農工大・JARIのヒヤリハットDBの公開条件は未確認（03）
- Progressive と Allstate の閾値は、一次情報と二次情報で値が食い違う（06）


### 7. 企業・OSSの安全アーキテクチャ（13）
- Apollo・Autoware・openpilotは「入力監視→健全性集約→判断→縮退→最終ゲート」の層構成を公開している。CANのみ構成では、L1の健全性DAG、警告の単調エスカレート／ラッチ、推論ハートビート監視、受信専用の担保が転用候補である【推察】
- 最終縮退が停止である自動運転と異なり、本構成の縮退は「警告の縮退と警告不能の通知」である【推察】
15. [15_adas_false_alarm_field_data.md](15_adas_false_alarm_field_data.md) — 量産ADASの誤警報・不要作動の実測と偽警報率の定義比較（B-02。新規31件、全て検索抜粋）。分母つきの誤警報率は未発見で、苦情件数・無効化率・PP100が中心
17. [17_shrp2_triggers_and_can_reproduction.md](17_shrp2_triggers_and_can_reproduction.md) — SHRP2 運動学トリガと CAN での再現（B-04。新規抜粋21件、既出再掲3件。12行のトリガ表は一次未確認。微分ノイズ・車輪スリップ・取付軸ずれなど再現上の注意を整理）
18. [18_pedal_misapplication_low_speed.md](18_pedal_misapplication_low_speed.md) — 低速域・ペダル踏み間違いの規制（UN R175・国交省2026年1月改正）と、アクセル開度・操作速度・車速・シフトによるセンサ無し型検知（B-05。新規抜粋24件、全て検索抜粋。数値条件は原文未確認）
19. [19_intersection_precursors_can_only.md](19_intersection_precursors_can_only.md) — 交差点・出会い頭・右左折事故の予兆を自車CANで捉える研究（B-06。新規抜粋18件、全て検索抜粋）。CANのみで交差点を判定した研究は未発見。SHRP2 系は地図・アノテーション前提
20. [20_world_model_and_distillation_for_can_only.md](20_world_model_and_distillation_for_can_only.md) — E2E・ワールドモデル技術のCANのみ予兆検知への転用（B-07。新規抜粋34件。映像→CANの蒸留で運転リスクを扱う直接研究は未発見。COMODO型蒸留・予測誤差=危険度・ego動力学残差が転用候補）
22. [22_survival_hazard_models_for_driving.md](22_survival_hazard_models_for_driving.md) — 生存分析・ハザードモデルの運転データ応用（B-09。新規抜粋27件、既出1件、全て検索抜粋）。CANのみ×深層生存×事故予兆は未発見。秒スケールのニューラルハザードは映像＋位置入力（NTT系）のみ。離散時間ハザードと校正指標を L3/L6 の候補とした
23. [23_older_and_novice_drivers_can_detection.md](23_older_and_novice_drivers_can_detection.md) — 高齢・初心者の運転特性とCANでの検出（B-10。新規抜粋のみ34件。CANのみで年齢層を推定した研究は未発見）
24. [24_commercial_vehicle_j1939_and_fleet_safety.md](24_commercial_vehicle_j1939_and_fleet_safety.md) — 商用車 J1939 の安全関連 PGN/SPN、国内デジタコの法定要件、事業用事故統計（B-11。新規抜粋のみ29件。AEBS1/2 の PGN は未確定、デジタコ閾値は非公開のまま）

25. [25_aftermarket_devices_and_unr155_r156.md](25_aftermarket_devices_and_unr155_r156.md) — 受信専用の後付けCAN機器と UN R155/R156・21434・OBDアクセス規制・日本の保安基準（B-12。新規抜粋のみ26項目、既出2件）。後付け機器を直接扱う条項・公式解釈は未発見。部品承認は構想段階。受信専用の担保はCAN TX遮断が候補【推察】
26. [26_japan_near_miss_db_and_dashcam_data.md](26_japan_near_miss_db_and_dashcam_data.md) — 日本のヒヤリハットDB・ドラレコ・事故データの入手条件と収録信号（B-13。新規抜粋35件、既出1件、全て抜粋のみ。公開DLは未確認、入手は共同研究・会員制・審査付き。アクセル・操舵・ADASフラグは未確認）
27. [27_japanese_driving_foundation_and_distillation.md](27_japanese_driving_foundation_and_distillation.md) — 日本語文献・国内各社資料による運転操作列の基盤モデル・蒸留・世界モデル（B-22。CANのみの国内資料は未発見、国内各社は映像中心。全16件抜粋のみ）
28a. [29_hazard_calibration_and_alert_threshold_design.md](29_hazard_calibration_and_alert_threshold_design.md) — 離散時間ハザードの校正評価と警告閾値の運用設計（B-24。新規抜粋のみ24件。固定警報率運用・NNE・Elkan/DCA・Learn then Test・重み付き共形を整理。走行時間あたり警報率の上限保証つき閾値選択の直接研究は未発見）
30. [30_driver_specific_adaptation_evaluation_design.md](30_driver_specific_adaptation_evaluation_design.md) — ドライバー別少数ショット適応の評価設計と同一車両・複数ドライバーのCAN付き公開データ（B-28。新規ソース14件・全て抜粋のみ）
31. [31_health_incapacitation_can_precursors.md](31_health_incapacitation_can_precursors.md) — 健康起因の操作途絶のCAN上の予兆と運転者異常時対応システムの入力信号（B-25。新規抜粋のみ21件）。CANのみで完全な操作途絶を定量評価した論文は未発見。規制・特許・量産は「無入力→警告→停止」構造で、時間閾値は未確認。トヨタは LTA 制御中ゲート、国内バスは手動ボタン中心
32. [32_japanese_brake_intent_and_deceleration_prediction.md](32_japanese_brake_intent_and_deceleration_prediction.md) — 日本語・国内研究による車両信号のみのブレーキ意図・減速予測（B-27。CANのみ・1.5秒超の文献は未発見、全18件抜粋のみ）
33. [33_japanese_alarm_fatigue_and_threshold_literature.md](33_japanese_alarm_fatigue_and_threshold_literature.md) — 日本語の警報疲労・アラーム閾値・誤報率の文献（B-29。新規抜粋のみ27件、既出1件。感度・PPV・誤報率を直接報告した日本語文献は未発見。医療は件数内訳のみ、プラントは EEMUA 191 系と正常データ閾値、車載は国内OFF率が未発見。全て抜粋のみ）
34. [34_alarm_refractory_period_and_rewarning_suppression.md](34_alarm_refractory_period_and_rewarning_suppression.md) — 警報の再発報抑制（不応期・遅延・ラッチ）と警報率の関係（B-30。新規抜粋のみ29件、既出2件。運転の時間尺度での直接研究は未発見。医療は遅延で無効アラーム51〜67%減（孫引き）、段階上昇時のみ再発報を許す階層ルールの先例。FCW/LDW の再警報秒数は未発見。全て抜粋のみ）

35. [35_accelerator_release_and_coasting_onset_prediction.md](35_accelerator_release_and_coasting_onset_prediction.md) — アクセル戻し・惰行開始の予測（エコドライブ系・日本語中心）（22件、全て抜粋のみ。CANのみでのホライズン別性能は未発見）

36. [36_predictive_maintenance_false_alarm_and_threshold_literature.md](36_predictive_maintenance_false_alarm_and_threshold_literature.md) — 鉄道・製造の予知保全における誤警報率・ARL・閾値設計の文献（B-32。新規抜粋のみ21件URL）。日本語文献で誤警報率・ARLの数値は未発見。数値は構造振動AE（偽陽性5%・検出80%超）、MEWMA橋梁（ARL0=370.4）、EWMA製品文書のみ。ARL0を先に決め閾値を逆算する手順をL4候補とする【推察】
37. [37_japan_warning_off_rate_and_annoyance_surveys.md](37_japan_warning_off_rate_and_annoyance_surveys.md) — 国内の車載警報 OFF 率・煩わしさ調査（B-33。新規抜粋25件、既出1件、全て抜粋のみ。国内一般ドライバーの OFF 率数値は未発見。OFF/感度切替は取説で確認）

38. [38_arl_design_and_autocorrelated_control_charts.md](38_arl_design_and_autocorrelated_control_charts.md) — 管理図・ARL 設計と自己相関時系列での補正（B-34。新規抜粋のみ16件。日本語で φ ごとの ARL0 数値は未発見。限界の経験分布での再校正・エピソード単位計数・推定誤差の安全率を L4/L6 候補とする。既知パラメータの定常 AR(1) では超過率は名目のまま、エピソード間隔が伸びる【自前計算】）

39. [39_j1939_aebs_signals_and_japan_heavy_truck_adas_signal_access.md](39_j1939_aebs_signals_and_japan_heavy_truck_adas_signal_access.md) — J1939 の AEBS 信号と国内大型車・FMS の予防安全信号の公開状況（B-17。新規本文0／抜粋のみ30／既出2）。AEBS1/2 の PGN は未確定。SPN 5676〜5683 が AEBS 関連。国内4社・FMS とも ADAS 警報の外部公開を示す一次資料は未発見

40. [40_obd_port_adas_signal_visibility.md](40_obd_port_adas_signal_visibility.md) — OBD ポートで ADAS 信号（先行車距離・AEB/FCW）が見えるかの実測・SGW 方針・後付け機器事例（B-18。新規本文7／抜粋36／既出3）。車種特定の直接実測は未発見。ADAS/レーダは OBD と別バスにある間接証拠が一貫、Honda Bosch レーダ車は物体データ自体が CAN に無い。後付け事例は全てハーネス割込み・後付けセンサ・OEM クラウド経由

41. [41_turn_and_intersection_context_from_can.md](41_turn_and_intersection_context_from_can.md) — CANのみでの右左折・交差点コンテキスト検出とウインカー不使用率（B-21。新規本文7／抜粋15。CANのみの旋回検出の精度報告は未発見。米国で交差点右左折の25〜29%がウインカー無し）

42. [42_japan_digital_tachograph_and_oem_cloud_safety_events.md](42_japan_digital_tachograph_and_oem_cloud_safety_events.md) — 国内デジタコの車両信号入力と OEM クラウドの安全イベント（B-35。新規本文0／抜粋のみ27／既出0）。デジタコは速度パルス＋個別入力が標準で ADAS 警報の入力公開は未発見。日野・ふそう(docomap)・日産に「安全装置／運転支援作動」の通知表示があるが種別不明。標準 API の安全項目は急ブレーキ(0.25G等)中心

43. [43_oem_api_adas_items_tesla_geotab_vss.md](43_oem_api_adas_items_tesla_geotab_vss.md) — OEM 公式 API・テレマティクス・VSS の ADAS 項目（B-37）。Tesla proto に先行車距離・AEB 作動イベントは無く、距離・TimeGap を定義する標準は VSS のみ。OEM 経路はラベル・参照用途に限られる（本文7／抜粋25）

44. [44_japan_turn_signal_nonuse_measurements.md](44_japan_turn_signal_nonuse_measurements.md) — 日本の交差点右左折でのウインカー不使用・点灯遅れの実測（B-38）。無点灯率の母数つき実測は未発見。Honda 観察で30m以上手前の点灯13.3%・0〜10m 35.2%、JAF Mate 高速車線変更で3秒以上前1.5%。全て抜粋のみ。

45. [45_tesla_alert_names_and_granularity.md](45_tesla_alert_names_and_granularity.md) — Tesla vehicle_alert の ADAS アラート名と粒度（B-40）。alert_dictionary.csv は公式リポジトリに存在せず。AEB(APP_w050)・FCW(APP_w260)・LDW エスカレーション(APP_w073) 等の名称は非公式統計サイトの抜粋のみ。

46. [46_ddaw_addw_application_dates_and_test_procedures.md](46_ddaw_addw_application_dates_and_test_procedures.md) — DDAW/ADDW の適用時期と試験法（B-14）。適用日は二次で一致（DDAW 2022-07-06/2024-07-07、ADDW 2024-07-07/2026-07-07）、DDAW 試験は10名・KSS7以上で真陽性。UN R182/R183 採択と国内 DMS 義務化（新型車2031-09）は二次のみ。全件抜粋のみ。

47. [47_false_activation_test_criteria_ncap_fmvss_un_jncap.md](47_false_activation_test_criteria_ncap_fmvss_un_jncap.md) — 誤警報・不要作動の評価基準（B-42）。Euro NCAP 2026 に誤警報の減点式は未発見（2000 km 実路で記録、スコア化は 2029 年とする報道、食い違いあり）。不要作動の試験は FMVSS 127 S5.3 と UN R152 Annex 3 App.2（停止車両2台の間の通過など）。IIHS FCW は衝突予測2.1秒前の警報。全件抜粋のみ。

48. [48_road_friction_and_weather_estimation_from_can.md](48_road_friction_and_weather_estimation_from_can.md) — 路面μ・気象のCAN推定と警報閾値補正（B-44）。CAN公開信号のみで路面状態を分類した実車研究は arXiv 2606.02762（雪氷対ドライ、精度未確認）が最も近い。補正研究はカメラ前提、UN R152 は乾燥路（PBC 0.9）固定。ワイパー・外気温・ABS は補強証拠として使う例が一貫。全件抜粋のみ。

49. [49_vehicle_degradation_brake_tire_mass_from_can.md](49_vehicle_degradation_brake_tire_mass_from_can.md) — ブレーキ劣化・タイヤ状態・積載質量のCAN推定と警報閾値補正（約49件、全て抜粋のみ）。推定手法は特許・SAE にあるが、推定値を閾値へ反映した例は Ford 特許等のみで実車評価は未発見

50. [50_road_geometry_grade_curve_wrongway_from_can.md](50_road_geometry_grade_curve_wrongway_from_can.md) — 勾配・カーブ進入・逆走のCAN代理信号（B-46、37件、全て抜粋のみ）。CAN のみで可能なのはブレーキ非介入時の勾配代理（±20%、1997年和文）、制動エネルギー積算によるブレーキ過熱代理、進行中の横加速度余裕。カーブ手前警告・逆走判定は地図/GNSS/カメラ必須で、CAN のみの逆走検出は未発見

51. [51_brake_pressure_decel_request_tpms_in_public_dbc.md](51_brake_pressure_decel_request_tpms_in_public_dbc.md) — ブレーキ圧・要求減速度・TPMS の公開 DBC 実態（B-47、opendbc を直接読んだ本文確認23件＋抜粋13件）。要求と実現の両方が見えるのは Rivian のみ、TPMS 圧力値は Hyundai CAN・Ford のみ、周期属性は Ford のみ。

52. [52_regen_torque_signals_in_public_dbc.md](52_regen_torque_signals_in_public_dbc.md) — 回生トルク指令・実績の公開 DBC 実態（B-51、本文確認21件＋抜粋10件）。Nm 付きで見えるのは Tesla・Ford・Rivian・Nissan Leaf（コミュニティ DBC）。Toyota は駆動力総量と摩擦ブレーキ力の差で推定、GM は単位なし生値。Hyundai/Kia・Honda・Subaru・Mazda は無し。ホンダ・三菱・マツダ・e-Power は未検索
- 53_can_message_cycle_times_public_sources.md — 乗用車CANメッセージの送信周期の公開資料（B-52）。公開DBCの周期属性は車載コミュニティ/シャシ系のみ、量産車の公式値は未発見（2026-12-11）

54. [54_can_log_cycle_time_measurement_attempt.md](54_can_log_cycle_time_measurement_attempt.md) — 公開 CAN ログからの ID 別周期実測の試行（B-55）。ROAD/HCRL 等はホスト拒否で取得不可、取得できた BMW の CSV は束ね出力（行間隔は 100 ms で頭打ち）。ID 別実測表は未作成（2026-12-12）
55. [55_mass_brake_correction_stopping_distance_calc.md](55_mass_brake_correction_stopping_distance_calc.md) — 質量・ブレーキ劣化補正が制動距離・警報タイミングに与える大きさの自前試算（B-48）。減速度−10/−20/−30%で制動距離+11/+25/+43%（式）。実測幅は報道抜粋のみ（2026-12-13）

56. [56_japanese_mass_brake_estimation_and_aeb_threshold_literature.md](56_japanese_mass_brake_estimation_and_aeb_threshold_literature.md) — 日本語文献・特許による質量/制動力推定と AEB 閾値補正の再検索（B-49、新規抜粋29件）。日本語学術文献・技報は今回も未発見。特許に構造が合う例（質量→警報距離、制動力→AEB 戦略）が抜粋であるが日本の出願人は Hino 系のみ確認（2026-12-14）
57. [57_japan_hev_ev_regen_signals_public_sources.md](57_japan_hev_ev_regen_signals_public_sources.md) — 日本向け HEV/EV の回生・モータトルク信号の公開資料探索（B-53、新規本文9／抜粋約30）。公開 DBC は対象車種で未発見。手がかりは三菱 PHEV の CAN ID 287（未検証）とトヨタの診断 PID。技報は協調制御の概念のみ（2026-12-15）
58. [58_leaf_obd_visibility_and_regen_log_verification.md](58_leaf_obd_visibility_and_regen_log_verification.md) — Leaf の年式別 OBD 可視性と回生信号の実ログ検証（B-54、本文3件＋抜粋14件）。ZE1 は OBD 隔離、ZE0 DBC の符号定義差、LeafLogs で負=回生を自前確認。
59. [59_leaf_ev_canlogs_regen_power_balance_verification.md](59_leaf_ev_canlogs_regen_power_balance_verification.md) — EV-CANlogs の Leaf ZE1・AZE0 走行ログによる回生信号の符号検証（B-58、本文確認2件）。0x1DA 負=回生、機械/電気の収支約0.91、10ms 周期を確認。CAR-CAN の 0x1CB/0x1D5 は公開ログ無しで未検証（2026-12-17）
60. [60_downhill_brake_heat_and_curve_limit_params.md](60_downhill_brake_heat_and_curve_limit_params.md) — 降坂ブレーキ過熱の試算式・和文降坂事故資料・車種別カーブ限界横加速度（B-50、新規抜粋32件）。小山町事故は平均約11%下りで高変速段＋フットブレーキ反復→フェード。自前試算（【推察】）で補助ブレーキ無し5kmで約260℃。乾燥路限界・ESC介入横加速度は未取得
61. [61_lateral_accel_percentiles_and_esc_limits.md](61_lateral_accel_percentiles_and_esc_limits.md) — 選択横加速度の百分位・ESC 規格条件・乾燥路限界の公表値（B-61、新規抜粋31件）。95/99%は未確定、SHRP2 左折ピーク約0.315 g、FMVSS 126 はヨーレート減衰基準、ESC 介入閾値は公開出典なし
62. [62_passenger_car_mass_ratio_and_dry_decel_values.md](62_passenger_car_mass_ratio_and_dry_decel_values.md) — 乗用車の定員乗車質量比（約1.16〜1.29）と乾燥路制動の換算減速度（約8.7〜12 m/s²）の公表値（B-57、新規抜粋27件）
- 63 日本向け HEV/EV の診断データモニタ・公開 PID の回生/トルク項目（B-58, 2026-12-22）: research/63_japan_hev_ev_diag_data_monitor_regen_items.md
65. [65_leaf_car_can_azae0_brake_regen_ids_verification.md](65_leaf_car_can_azae0_brake_regen_ids_verification.md) — Leaf AZE0 の CAR-CAN 0x1D5/0x1CB/0x292 を公開ログ（danjulio 2015）で自前復号（B-59、新規本文8件・抜粋13件）。回生関連は非負、0x1CA は AZE0 に無し、単位は未確認
66. [66_battery_power_regen_estimation_and_engine_charge_separation.md](66_battery_power_regen_estimation_and_engine_charge_separation.md) — 回生信号が無い車の電池電力積分・エンジン発電分離・日本語実測（B-64、新規抜粋28件）。誤差付き精度報告は未発見、Clarity 約22%は DOE の EV 値の混同の可能性、全て抜粋のみ
67. [67_leaf_azae0_full_log_decel_regression_by_mode.md](67_leaf_azae0_full_log_decel_regression_by_mode.md) — AZE0 全105ログの再解析（B-66）。走行ログは9本のみ。D モード制動で 0x1D5 と減速度の R² 0.47〜0.67 だが傾きは2〜4倍ずれ、B モードは 0x1D5 ほぼ 0。
68. [68_japan_support_car_2_0_l4_reporting_and_aeb_deadline_can_implications.md](68_japan_support_car_2_0_l4_reporting_and_aeb_deadline_can_implications.md) — サポカー2.0・レベル4事故報告・FMVSS 127 期限延長案と CAN 信号・ヒヤリハット定義（16件、全て抜粋のみ）
69. [69_queue_tail_and_stationary_vehicle_approach_can_only.md](69_queue_tail_and_stationary_vehicle_approach_can_only.md) — 渋滞末尾・停止車両への接近追突と自車CANのみの予兆、静止車両へのADAS限界（23件、全て抜粋のみ）
70. [70_cut_in_and_lead_target_switch_can_only.md](70_cut_in_and_lead_target_switch_can_only.md) — 割込み（cut-in）・先行車ターゲット切替とCANのみの予兆（B-72、新規抜粋26件、全て抜粋のみ）。反応時間・頻度の実測値は未取得
71. [71_can_signal_integrity_e2e_freshness_and_invalid_values.md](71_can_signal_integrity_e2e_freshness_and_invalid_values.md) — CAN信号の完全性（E2E・欠落・遅延・無効値、B-73）。opendbc の stale/counter 判定を本文確認、他は抜粋
72. [72_public_dbc_invalid_value_definitions.md](72_public_dbc_invalid_value_definitions.md) — 公開DBC（opendbc 58ファイル）の無効値定義の機械抽出（B-74）。無効値系の値定義を持つのは13ファイルのみ。Tesla は不可用・故障・SNA を値で分ける。Toyota・Honda・Hyundai・VW 等は定義なし
73. [73_dbc_fault_reserved_extended_extraction.md](73_dbc_fault_reserved_extended_extraction.md) — 公開DBCの故障・予約・初期化系の値定義への拡張抽出（B-75）。値定義を持つDBCは13→24/58。Toyota・Hondaにもレーダ故障状態あり（72を訂正）。新規本文7/抜粋0
74. [74_single_vehicle_road_departure_can_precursors.md](74_single_vehicle_road_departure_can_precursors.md) — 単独事故（道路逸脱・スピン）の統計、ESC/LDW の効果量、CANのみ予兆研究（B-77）。日本は単独死亡事故の7割近くが単路（二次資料）。CANのみの実路性能は未発見。全件抜粋のみ
