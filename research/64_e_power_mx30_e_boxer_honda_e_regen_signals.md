# 64. e-POWER・MX-30・e-BOXER・ホンダ e・Toyota HV の回生/モータトルク信号の公開情報（B-63）

- 調査日: 2026-12-22
- 論点: 63 で未検索だった車種（日産 e-POWER、マツダ MX-30/CX-60 PHEV、スバル e-BOXER/ソルテラ、ホンダ e/e:HEV、Toyota/Lexus HV の MG トルク PID）について、公開 PID/DBC・整備資料・技報・個人解析から回生/モータトルク信号の外部可視性を確かめる。
- 既存調査との関係: 63・57・52・58・59 の全ソース（Leaf DBC、Honda IMA、priidash、Outlander ID287、iternio/ev-obd-pids、WiCAN、MUT-III 等）は扱い済みとして再調査しない。opendbc は 52 に既出だが、最新コミットでの再確認結果のみ §3.1 に記す。
- ソース件数: 新規（本文確認）0件／新規（抜粋のみ）25件／既出の再掲 1件（opendbc 最新コミットの本文確認）。
- 確認方法: WebFetch は全ホストで名前解決に失敗（I-01 継続）。opendbc は git clone で本文確認。その他は WebSearch の結果抜粋のみで、本文は未読。
- 効く層: L0（信号取得・欠測検知）、L1（回生分離）、L2。

## 2. エグゼクティブサマリー

- 対象車種のうち、回生トルク・モータトルクの PID/ID・単位・符号・周期を確定できる公開資料は1件も見つからなかった（探して未発見。それ自体が成果）。
- opendbc 最新版（コミット ce427b03、2026-12-21）では、Honda e の DBC に専用モータ信号は無く、回生関連は GEARBOX_AUTO（ID 419）の REGEN_STAGE_SELECTION（運転者が選んだ回生段、0〜7）のみである（本文確認）。トルク実績ではない。
- 日産 e-POWER は技報・公式解説で「アクセル開度と車速から回生強度を決め、不足分を油圧ブレーキが補う」構造が読めるが、CAN への露出を示す資料は無い。市販アダプタ（ブリッツ）は e-POWER 向け通信を持つが、項目は未確認である（抜粋のみ）。
- スバル ソルテラは回生制御が SOC・温度で制限され、ソフト更新で変わることが TSB から分かる（抜粋のみ）。
- Toyota Gen2/Gen3/PHV は診断要求（7E2・21C3 等）で MG2 トルクや回生実行トルクが読めるとの掲示板報告があるが、換算式がスレッド間で食い違う。Gen4 は未解明との投稿がある。
- 【推察】日本向け主力の HEV/EV では、受動 CAN から回生トルク実績を直接取れる前提は置けない。57・63 の方針（回生は任意チャネル、欠測時は補正無効）を維持し、電池電圧×電流の符号付き積分やペダル・制動力信号からの間接推定を代替とする。

## 3. 主要知見

### 3.1 公開 DBC の再確認（本文確認・既出 opendbc）
1. commaai/opendbc（2026-12-21 時点の clone）— https://github.com/commaai/opendbc — Honda e（honda_e_advance_2020_can.dbc）は共通 DBC の IMPORT のみ。GEARBOX_AUTO ID 419 に REGEN_STAGE_SELECTION（14|3、コメント「運転者が選んだ回生閾値」）と REGEN_MEMORY。Toyota HEV は FDRVREAL(295)・BRAKE_FORCE(166)・NEUTRAL_FORCE(466)、Subaru ハイブリッドは Throttle_Hybrid(360)・Brake_Hybrid(550) のペダル値のみ。Nissan は x_trail/leaf のみ、Mazda は MX-30/CX-60 の DBC 無し。docs/CARS.md ではソルテラは CAN セキュリティのため非対応との記載。【推察】52 の結論（回生トルク専用信号は公開 DBC に無い）は最新でも変わらない。

### 3.2 日産 e-POWER・Leaf 系（抜粋のみ）
2. NISSAN e-POWER: 100% Electric Drive and Its Powertrain Control — 日産（Yoshimoto, Hanyu）— 2021 — 学会誌 — https://www.jstage.jst.go.jp/article/ieejjia/10/4/10_20013024/_article — リーフ由来のモータ制御を改良、100%電動の減速モードがあるとの抄録。信号構造は未確認。
3. e-Pedal Step — 日産 — 技術解説 — https://www.nissan-global.com/EN/INNOVATION/TECHNOLOGY/ARCHIVE/E_PEDAL_STEP — 回生強度はアクセル開度と車速から設定、インバータの回生電流で減速度を決め、回生不足時は油圧ブレーキが引き継ぐ。
4. e-POWER 制御技術 — 日産 — 技術解説 — https://www.nissan-global.com/JP/INNOVATION/TECHNOLOGY/ARCHIVE/E_POWER_CONTROL/ — モータがアクセル入力に追従し、トルクをゆっくり増やすと振動は減るが加速が遅れるとの記述。【推察】トルク指令にレート制限があり、指令と実トルクにずれが出得る。
5. 日産技報 No.87 特集2（英語版）— 日産 — 2021 — https://www.nissan-global.com/EN/TECHNICALREVIEW/pdf/topic/NISSAN_TECHINICAL_REVIEW_87_En_SP2.pdf — e-POWER の歴史・課題。エンジンと駆動モータは機械的に分離。信号名は確認できず。
6. 日産技報 No.80 — 日産 — https://www.nissan-global.com/JP/TECHNICALREVIEW/PDF/NISSAN_TECHINICAL_REVIEW_80.pdf — ワンペダル制御の説明（アクセルのみで速度調整）。信号名は未確認。
7. New Growth: The Nissan LEAF — Automotive Tech Info — 2012 — https://automotivetechinfo.com/wp-content/uploads/2012/08/New-Growth-The-Nissan-LEAF.pdf — VCM が目標駆動力とモータトルク要求から制御し、ABS・VDC が VCM にトルクダウン信号を送る。リーフの記述で e-POWER への適用は未確認。
8. e-POWER 整備モード ガイド — Astemo — 2025-09 版 — https://www.aftermarket.astemo.com/japan/ja/automotive/assets/docs/GUIDE_10000_NISSAN_MAINTENANCEMODE_25-09-12.pdf — 強電バッテリー状態によりアイドリングしない場合があり、診断時は整備モードが要る。【推察】診断経由の常時取得は難しい。
9. ブリッツ OBD2-BR2A 発売ニュース — carview! — https://carview.yahoo.co.jp/news/detail/9131f2b50c2c97cc1183a2ed1d600ac136100993/?mode=top — e-POWER 車への対応通信が追加、車速・回転数・燃費等を表示。回生・モータ項目は不明。
10. ブリッツ OBD2 アダプタ 日産車 適合表 — BLITZ — https://www.blitz.co.jp/new-product/tl_obdadapter_nissan.pdf — 検索結果に表の中身は出ず、項目別の可否は未確認。
11. 価格.com「ハイブリッドモニターで発見した現象」 — 個人投稿 2017 — https://bbs.kakaku.com/bbs/K0000920632/SortID=20687070/ — ノート e-POWER で停車中に電池電流がマイナス表示との報告。原因は投稿者の推測で確定していない。
12. Nissan Note (E12) 2013-2019 CAN 信号表 — Racelogic — https://www.racelogic.co.uk/_downloads/vbox/Vehicles/Other/Docs/Nissan-Note%20(E12)%202013-2019.pdf — OBD コネクタの CAN（pin6/14）から取れるとの説明。信号リストは未確認、E12 に e-POWER が含まれるかも不明。

### 3.3 マツダ・スバル・ホンダ（抜粋のみ）
13. マツダ技報 2021（MX-30 関連）— マツダ — 2021 — https://www2.mazda.com/ja/technology/gihou/2021/wbbook/pageindices/index39.html — ブレーキ・バイ・ワイヤユニットにより摩擦ブレーキなしの回生減速が可能との記述（検索要約経由）。【推察】ブレーキ ECU とモータ ECU 間に回生要求信号がある。
14. ABRP「obd support for mazda mx30」— ABRP コミュニティ — https://abrp.featurebase.app/p/obd-support-for-mazda-mx30-2 — SoC 用コマンドとして 22D914 の記載。電流・回生 PID は無し。
15. Mazdas247 フォーラム（CX-60 の Torque Pro）— https://mazdas247.com/forum/goto/post?id=6743725 — 新型マツダは独自 PID の第三者対応が乏しく、標準 PID すら返らない例があるとの報告。
16. Subaru TSB 07-239-25（2023 Solterra 回生制御の再プログラム）— Subaru — 2025-11-20 — https://static.nhtsa.gov/odi/tsbs/2025/MC-11025792-0001.pdf — 回生は高 SOC・低温で制限され、更新で作動条件が広がる。CAN 信号の記載は無し。
17. 同 TSB の解説 — Mitchell 1 / Vehicle Service Pros — 2025 — https://www.vehicleservicepros.com/tsbs/article/55409815/mitchell-1-subaru-solterra-2023-reprogramming-files-enhance-regenerative-braking — 16 の第三者要約。【推察】回生量は SOC・温度・ECU ソフト版に依存し、学習データにはソフト版の注記が要る。
18. Subaru CAN IDs — RomRaider フォーラム — https://mailserver.romraider.com/forum/viewtopic.php?p=170835 — トルク低減・要求トルク制限のメッセージの記載。e-BOXER 固有かは不明。
19. Car Scanner Data Recording — InsideEVs Forum（Honda Clarity PHEV）— https://www.insideevsforum.com/community/threads/car-scanner-data-recording.12011/ — 電池電流が読め、積分で回生量を推定した報告（約22%、EV モード前提）。Honda e への適用は未確認。
20. ELM CarScanner Instructions — clarity-phev.github.io — https://clarity-phev.github.io/Battery-Capacity-Read/ELM_CarScanner_Instructions.pdf — Car Scanner に Honda 向け専用 PID プロファイルがある実例。
21. HV 電圧・電流データストリーム — Mach-E Forum — https://www.macheforum.com/site/threads/how-to-see-capture-actual-hv-voltage-current-datastream-to-calculate-power-in-kw.5806/ — kW を直接出す PID は無く、電圧×電流を自前計算する。日系車ではなく手法の参考。

### 3.4 Toyota HV の PID（抜粋のみ）
22. PHV Custom PIDs for Torque — PriusChat — https://priuschat.com/goto/post?id=1492690 — Regen Brake Execution Torque が PID 01C3、0〜160 Nm。
23. Gen2 Prius Custom PIDs with formulas — PriusChat — https://priuschat.com/goto/post?id=1364239 — MG2 torque はヘッダ 7E2、要求 21C3、−400〜400 Nm。換算式が資料間で食い違い、ブレーキパッドトルク式は停止時に −3 lb-ft が出て不完全との報告。【推察】実車ログでの検証が必須。
24. GenIII Prius Custom PIDs — PriusChat — https://priuschat.com/goto/post?id=2160072 — MG1/MG2 torque 等の一覧、派生 PID Regen Operating Force（約 0〜720 Nm）。換算方法は未回答。
25. Gen IV Prius スレッド — PriusChat — https://priuschat.com/posts/3173380 — Gen IV の MG1/MG2 情報の取得法は未解明との投稿。
26. NHTSA INRD PE22008 — NHTSA — 2022 — https://static.nhtsa.gov/odi/inv/2022/INRD-PE22008-13937P1.pdf — 診断機画面に Available Regen Torque 等の項目（他社プラットフォーム）。【推察】項目名は汎用的だが日系車に当てはまるとは言えない。

## 4. 統合アーキテクチャ（12）への反映点

- L0: 日系 HEV/EV の回生トルク実績は「取れない前提」を既定にし、取得可否を車種・年式ごとの能力フラグで持つ。診断要求ベースの PID（Toyota の 21C3 等）は常時受動受信と別扱いにする。
- L1: 回生分離は、ペダル・制動力信号（Toyota FDRVREAL/BRAKE_FORCE、Honda USER_BRAKE）と、取れる場合の電池電圧×電流の符号付き積分で代替する。エンジン発電が混ざる HEV では分離が要る【推察】。
- L2: 回生量は SOC・温度・ECU ソフト版で変わる（ソルテラ TSB）。これらを補正の条件特徴量にする。

## 5. 課題・ギャップ

- 本文を読めた新規ソースは0件。ブリッツ適合表、Racelogic の信号リスト、日産・マツダ・スバル技報の本文は未読。
- 診断機（Consult・HDS・IDS・SSM4・Techstream bZ4X）のデータモニタ項目名は未発見または未検索。
- Toyota PID の換算式の食い違いは未検証。e-POWER の Car Scanner プロファイル、OpenInverter、RetroPilot 系フォーク、YouTube・同人誌は未検索。

## 6. 次のアクション提案

1. I-01 解消後、ブリッツ適合表 3 種と Racelogic Note E12 PDF の本文から項目・信号一覧を取る。
2. 日産技報 No.87/90、マツダ技報 2021、スバル技報 num49/51 の本文で回生協調の信号構造を確認する。
3. Toyota Gen2 の 21C3 換算式を、公開ログまたは実車で検証する。
4. 車種別の「回生信号の外部可視性」能力表を 12 の L0 設計に追加する。

## 7. 参考文献リスト

§3 の各 URL（1〜26）。1 の commaai/opendbc は既出。上記はすべて今回の WebSearch または git clone で実在を確認した。
