# 52. 回生協調車の回生トルク指令・実績信号の公開 DBC 調査（opendbc ＋ Nissan Leaf コミュニティ DBC）

- 調査日: 2026-12-10
- 論点: B-51。opendbc 全体と公開 DBC で、回生トルクの指令・実績、モータトルク、回生ブレーキ要求が見える車種を表にし、51 の「回生車は回生トルク指令・実績がある車種だけ分解」の対象を確定する。
- 既存調査との関係: 51 の表1（ブレーキ圧・要求減速度・TPMS）、40（OBD 可視性）、43、49 は扱い済みとして再調査しない。51 の回生列（GM EBCMRegen・RegenPaddle、VW MEB ESC_50 Regen_Braking、MQB EVO RegenBrakingMode、Honda Bosch REGEN_STAGE_SELECTION、Tesla DI_regenLight）は存在のみ再掲し新規に数えない。
- ソース件数: 新規（本文確認）21件／新規（抜粋のみ）10件／既出の再掲 1件
- 確認方法: opendbc をコミット 3846073c45e548167ffb62d1a85b8f4932c5966a（2026-12-09）で `git clone --depth 1` し、dbc/ 全体（generator 配下を含む）をサブエージェント3本と grep で直接読んだ（本文確認）。主要な行（Tesla DI_torque、Rivian VDM/ESP、Ford PrplWhlRgenMn、Toyota FDRVREAL/BRAKE_FORCE、Leaf の各信号）は統括側でも再確認した。WebFetch は I-01 のとおり arxiv.org 等で失敗し、Leaf 資料のうち github.com 以外は検索抜粋のみ。DBC は逆解析コミュニティの成果物であり、信号名・単位・符号の意味は推定を含む。「DBC にある」は「OBD 端子から見える」を意味しない（40）。
- 効く層: L0（信号取得）、L1（回生分離を含む減速度特徴）。

## 2. エグゼクティブサマリー

- 単位付き（Nm）で回生トルクの指令・実績に当たる信号が公開 DBC にあるのは、Tesla（Model 3/Y: DI_torqueCommand／DI_torqueActual、旧系: DI_torqueDriver／DI_torqueMotor）、Ford HEV/PHEV/BEV 系（PrplWhlRgenMn_Tq_Actl ほか）、Rivian（VDM_OutputTorque／DriverIntendedTorque、ESP の回生トルク下限）、Nissan Leaf のコミュニティ DBC（EV-CAN の TargetMotorTorque／MG_EffectiveTorque、AZE0 の CAR-CAN の TargetRegenBraking_TorqueRequest／AppliedRegenBraking_RegenTorque）の4系統である。
- Toyota・Honda・Nissan の opendbc 本体には、回生トルク指令・実績の専用信号は無い（探した語: regen, MG1, MG2, motor, inverter, hybrid, HV, battery, torque）。Toyota は駆動力総量 FDRVREAL（N、回生・エンジンブレーキ込みとコメント）と摩擦ブレーキ力 BRAKE_FORCE（N、ハイブリッドのみ）が別々に見え、回生分は差で推定するしかない【推察】。
- GM は回生量 EBCMRegen.Regen（10bit・単位なし）と液圧 FrictionBrakePressure が同居し、分解の候補だが単位校正が要る。GasRegenCmd（Nm）は ACC 用の指令でパドル回生とは別物である。
- Hyundai/Kia は CAN・CAN FD とも回生・モータトルク信号が無い（旧世代の hyundai_2015_mcan.dbc に推定モータトルク％のみ、openpilot 未使用）。Subaru・Mazda・BYD・MG 等も無いか意味不明の生値のみである。
- 日本向け HEV/EV で回生関連が公開されているのは日産リーフのコミュニティ DBC のみ。Toyota（Prius 等）は掲示板の言及のみで公開 DBC は未発見。ホンダ・三菱・マツダ・e-Power は未検索。
- 係数・単位の確からしさは Rivian（コメントと有効ビット付き）が最も高く、次いで Ford、Tesla の順と評価した【推察】。openpilot は回生トルク系を carstate で使っておらず、実走検証の裏付けは弱い。
- 51 の「回生分解の対象」は、トルク信号を持つ Tesla・Ford・Rivian・Leaf、および差分で推定できる Toyota HEV と GM に確定する。ただし OBD 端子から見えるかは別問題（Leaf の EV-CAN は OBD 12/13 番の記載が抜粋であるのみ）。

## 3. 主要知見

基準 URL（DBC・コード）: `<base>` = https://github.com/commaai/opendbc/blob/3846073c45e548167ffb62d1a85b8f4932c5966a/opendbc/dbc/（opendbc コミット 3846073c…）。generator 配下のファイルは `<base>generator/...`。

### 3.1 車種 × 回生関連信号（本文確認。事実）

| 系統 | 信号（メッセージ ID） | 長さ・係数・単位 | 種別 | 根拠ファイル |
|---|---|---|---|---|
| Tesla Model 3/Y | DI_torqueCommand／DI_torqueActual（DI_torque 0x108） | 13bit 符号付き、2、範囲 ±7500、Nm。-4096 が SNA | 指令／実績 | tesla_model3_party.dbc |
| Tesla 旧系 | DI_torqueDriver／DI_torqueMotor（DI_torque1）、DI_torqueEstimate（DI_torque2） | 13bit・0.25／12bit・0.5、±750、Nm | 運転者要求／実績／推定 | tesla_can.dbc、tesla_powertrain.dbc |
| Ford（HEV/PHEV/BEV 共有 DBC） | PrplWhlRgenMn_Tq_Actl（0x167）、PrplWhlTot2_Tq_Actl、PrplWhlTot_Tq_Rq（0x200）、PrplWhlTot_Tq_RqMn（0x214）、RgenTqFalt_B_Actl、PrplTqMnRgen_B_Actl、MtrTrac2_Tq_Actl（FD1） | 13/16bit、係数4・offset -16380 または -131072、Nm ほか | 実績（回生側最小の車輪トルク）／指令／状態 | ford_lincoln_base_pt.dbc（コメントで Gas/Diesel では非送信） |
| Rivian | VDM_OutputTorqueFront／Rear、VDM_DriverIntendedTorque、ESP_Torque_Front／Rear_Min（コメントに regen torque limit per axle） | 11bit・1・offset -1023（Nm）、ESP 側 16bit・0.5 | 実績／指令／ESP 制限 | rivian_primary_actuator.dbc |
| Nissan Leaf（コミュニティ DBC） | EV-CAN 0x1D4 TargetMotorTorque（12bit、0.25 Nm）／0x1DA MG_EffectiveTorque（11bit、0.5 Nm、コメント「インバータが実際に出したトルク」）。AZE0 CAR-CAN 0x1CB TargetRegenBraking_TorqueRequest、0x1D5 AppliedRegenBraking_RegenTorque（各 Nm）、0x292 FrictionBrakePressure | 指令／実績の対 | leaf_can_bus_messages の EV-can_AZE0.dbc・CAR-can_AZE0.dbc（master を読んだ。コミット未記録） |
| Toyota HEV | GEAR_PACKET_HYBRID.FDRVREAL（0x127、25 N）、BRAKE.BRAKE_FORCE（0xA6、40 N、ハイブリッドのみ）、PCM_CRUISE.NEUTRAL_FORCE（2 N）、ACCEL_NET（m/s²） | 総駆動力と摩擦ブレーキ力が別信号 | 実績。回生専用信号は無し | generator/toyota/_toyota_2017.dbc、_toyota_adas_standard.dbc |
| GM Bolt/Volt | EBCMRegen.Regen（0x230、10bit・単位なし）、RegenPaddle（0xBD）、GasRegenCmd（0x2CB、0.125・Nm、ACC 用）、HVBatteryCurrent／Voltage（0x2C7、A／V） | 回生量は生値 | 実績。指令は ACC | gm_global_a_chassis.dbc、generator/gm/gm_global_a_powertrain.dbc |
| VW MQB EVO（HEV）/ MEB | Getriebe_Hybrid_01 の電動機トルク介入量（Nm）、Motor_11 MO_Mom_Schub（引きずり）、Motor_12 MO_Mom_neg_verfuegbar（利用可能な負トルク）、EM1_HYB_13（電流・HV 負荷トルク）。MEB の回生値信号は無し（フラグのみ） | Nm（VW 純正由来の単位表記） | 介入量・限界値 | vw_mqbevo.dbc、generator/volkswagen/_vw_meb_common.dbc、vw_meb.dbc |
| Honda Clarity/Insight/e | GAS_PEDAL_2 ENGINE_TORQUE_ESTIMATE／REQUEST（Nm、名称は ENGINE）、BRAKE_COMMAND の COMPUTER_BRAKE_HYBRID（ADAS→EBCM の指令）、EPB_STATUS.LONG_ACCEL（m/s²） | 回生量・モータトルクは無し | — | generator/honda/_honda_common.dbc、_nidec_common.dbc、_gearbox_common.dbc |
| Nissan Leaf（opendbc） | 回生・モータ・インバータ語は無し（ROUGH_ACCEL のみ） | — | — | generator/nissan/nissan_leaf_2018.dbc、_nissan_common.dbc |
| Hyundai/Kia | CAN・CAN FD とも無し（E_EMS11 のペダル開度等、単位なし）。旧 hyundai_2015_mcan.dbc の CR_Mcu_MotEstTqPc（10bit、0.2、offset -100、％）のみ | — | 実績（基準不明） | hyundai_can.dbc、hyundai_2015_mcan.dbc |
| Chrysler Pacifica Hybrid | ELECTRIC_MOTOR、ENERGY_GAIN_LOSS（単位なし。DBC 自身が意味不明と注記） | — | 不明 | generator/chrysler/chrysler_pacifica_2017_hybrid.dbc |
| Subaru・Mazda・BYD・GWM・MG・Hongqi・Volvo・BMW・PSA・FCA ほか | 回生トルク信号は無し（Subaru Hybrid はペダルのみ） | — | — | 各 DBC |

### 3.2 係数・単位の確からしさ

- 事実: Rivian はコメントで「電動機が出力しているトルク」「ESP の回生トルク下限」と明記し、信号ごとに有効ビット（Q）があり、11bit×1−1023 の範囲欄が計算と一致する。openpilot の carstate はペダルとギアのみ使い、トルク系は未使用。
- 事実: Ford は命名規則（Prpl=推進、Whl=車輪、Rgen=回生、Mn=最小）が明確で、「Gas & Diesel では送信されない」などのコメントがある。範囲欄はビット幅で表せる全範囲（±131072 Nm 等）で、実用域は DBC から分からない。
- 事実: Tesla Model 3 の DI_torque は 2 Nm 刻み・13bit で範囲 ±7500 Nm。旧系は 0.25 Nm 刻み・±750 Nm。同名メッセージの ID が tesla_can.dbc と tesla_powertrain.dbc で異なる（264 と 262 など）。
- 事実: Leaf の MG_EffectiveTorque のコメントは "Note that value is 2S!"（2の補数）。TargetRegenBraking_TorqueRequest は「充電レベル等で修飾される前の目標回生と思われる」とコメントされ、CAR-CAN の 0x1CB・0x1D5・0x245 には送信元ノード名が無い。FrictionBrakePressure のコメントは「1刻みが回生モータ電流 55A 相当の制動力」である。
- 【推察】Tesla DI_torque の ±7500 Nm は車軸換算、旧系 ±750 Nm はモータ軸換算と読めるが、DBC に説明は無い。符号（負が回生）も DBC では確認できない。
- 【推察】opendbc に回生トルク系を carstate で使う実装が無いため、実走ログでの検証（加減速度との相関、速度ゼロでのゼロ点、SNA の扱い、符号）が使用前に必要である。

### 3.3 日本向け HEV/EV（B-51 サブ論点3）

- 事実（本文確認）: 日産リーフは、コミュニティ DBC（dalathegreat/leaf_can_bus_messages、ZE0・ZE1・AZE0 の EV-CAN と AZE0 の CAR-CAN）に、上表のモータトルク指令・実績と AZE0 の回生トルク要求・実績・摩擦ブレーキ圧がある。opendbc 側の Leaf（nissan_leaf_2018）には無い。
- 事実（抜粋のみ）: Nissan Leaf CAN wiki は EV-CAN が OBD の 12・13 番ピンに出ると記す。CSS Electronics は Leaf の DBC 例を提供し、年式で OBD に生 CAN が出るかが異なると記す。MyNissanLeaf 掲示板は摩擦ブレーキ作動後に回生が減ること、回生信号が 0 になった後も回生が続くことがあると述べる。
- 事実（抜粋のみ）: Prius 2008 の掲示板は、スキッドコントロール ECU がハイブリッド ECU と回生協調のため CAN で通信すると述べるが、そのメッセージが解読済みかは不明とする。トヨタ車の学術的な CAN 解析（Colorado State の Camry 2010）はハイブリッドでなく回生の記載も無い。
- 見つからなかった点: トヨタ Prius・アクア・ヤリス、ホンダ e:HEV、三菱、マツダ MX-30、e-Power の回生信号を載せた公開 DBC・解析。ただしホンダ・三菱・マツダ・アクア/ヤリス・e-Power は検索自体を行っていない（「未検索」であり「存在しない」ではない）。日本語の学術・技報での検索も今回は 4 クエリ（英日各 2）に留まった。

### 3.4 回生分解の対象車種（確定）

| 区分 | 車種 | 方法 |
|---|---|---|
| 直接（Nm の指令・実績あり） | Tesla、Ford HEV/PHEV/BEV、Rivian、Leaf（コミュニティ DBC） | 実績トルクの負側＝回生分（符号は要確認）。指令と実績の差を ESP 介入の検知に使える可能性【推察】 |
| 差分推定 | Toyota HEV（FDRVREAL と BRAKE_FORCE、運転者のブレーキ要求総量が別途必要）、GM（Regen と FrictionBrakePressure、校正要） | 【推察】直接信号ではない |
| 不可 | Hyundai/Kia、Honda、Subaru、Mazda、Nissan（opendbc）ほか | 液圧・加速度のみで回生分は分離できない |

## 4. 統合アーキテクチャ（12）への反映点

- L0: 回生トルク（指令・実績）を「あれば取る」任意チャネルにし、車種ごとに有無・単位・符号を持つ信号カタログに登録する。単位なし生値（GM Regen）は校正前は特徴に使わない。
- L1: 51 の BPPI 型指標（圧→モデル減速度と実測減速度の比）を、回生車では「（摩擦分＋回生分）→モデル減速度」に拡張する候補。回生トルクが無い車種では指標を無効とし、欠測を明示する【推察】。指令対実績の乖離（Tesla・Rivian）は ESP 介入や制限の検知特徴の候補。
- L5/L6: 回生トルク欠測車では制動余裕の補正を保守側に倒さず、補正自体を無効にして誤補正（過大推定）を避ける【推察】。

## 5. 課題・ギャップ

- 符号・軸換算の確認、実走ログでの単位・係数の検証は未了。
- Leaf の CAN 信号は DBC 作者が掲示板の成果から集めたもので、年式別の OBD 可視性は未確認。DBC を読んだコミットも未記録。
- ホンダ・三菱・マツダ・アクア/ヤリス・e-Power、日本語の技報・予稿は未検索。
- Ford Mach-E は opendbc の車種表に無く、F-150 Lightning のみ（共有 DBC）。
- 全ての外部文献（Leaf 資料のうち GitHub 以外、Prius 資料、SAE）は抜粋のみで、WebFetch 不可（I-01）。

## 6. 次のアクション提案

1. Leaf コミュニティ DBC のコミットを記録して再取得し、EV-CAN／CAR-CAN の各年式での OBD 可視性（pin 12/13）を CSS Electronics と突き合わせる。
2. 公開走行ログ（comma 系など）があれば、Tesla・Ford・Rivian のトルク信号と加減速度の相関・符号・ゼロ点を検証する。
3. ホンダ（e:HEV・N-VAN e:）、三菱、マツダ MX-30、トヨタ アクア/ヤリス、e-Power の公開解析を検索して確定する（B-53 候補）。
4. 51 の回生分解の特徴設計に、GM・Toyota の差分推定が成立する条件（運転者のブレーキ要求総量が見えるか）を調べる（B-48 の質量補正と併せて検討）。

## 7. 参考文献リスト

### 7.1 新規（本文確認）— opendbc（<base> = https://github.com/commaai/opendbc/blob/3846073c45e548167ffb62d1a85b8f4932c5966a/opendbc/dbc/）
1. <base>tesla_model3_party.dbc
2. <base>tesla_can.dbc
3. <base>tesla_powertrain.dbc
4. <base>ford_lincoln_base_pt.dbc
5. <base>rivian_primary_actuator.dbc
6. <base>vw_mqbevo.dbc
7. <base>generator/volkswagen/_vw_meb_common.dbc
8. <base>vw_meb.dbc
9. <base>hyundai_can.dbc（generator/hyundai 配下）
10. <base>hyundai_2015_mcan.dbc
11. <base>generator/toyota/_toyota_2017.dbc
12. <base>generator/toyota/_toyota_adas_standard.dbc
13. <base>gm_global_a_chassis.dbc
14. <base>generator/gm/gm_global_a_powertrain.dbc
15. <base>generator/honda/_honda_common.dbc
16. <base>generator/honda/_nidec_common.dbc
17. <base>generator/honda/_gearbox_common.dbc
18. <base>generator/nissan/nissan_leaf_2018.dbc
19. <base>generator/chrysler/chrysler_pacifica_2017_hybrid.dbc

注: 7.1 の 1〜19 の URL はすべて `https://github.com/commaai/opendbc/blob/3846073c45e548167ffb62d1a85b8f4932c5966a/opendbc/dbc/` に上記のパスを付けたもの。ディレクトリ構成上 generator 配下か直下かが一部で異なる（9・10 は generator/hyundai 配下を含む）。

### 7.2 新規（本文確認）— Leaf コミュニティ
20. https://github.com/dalathegreat/leaf_can_bus_messages — EV-can_ZE0／ZE1／AZE0、CAR-can_AZE0 の DBC（raw を取得して grep。master、コミット未記録）
21. https://github.com/NJbubo/leaf_can_bus_messages — 上記のフォーク。ページ本文（ファイル一覧・診断 ID・受動受信用の記載）

### 7.3 新規（抜粋のみ）
22. https://nissanleaf.carhackingwiki.com/index.php/EV-CAN — Leaf CAN wiki
23. https://mynissanleaf.com/viewtopic.php?p=580121 — LEAF CANbus decoding 掲示板
24. https://mynissanleaf.com/threads/leaf-canbus-decoding-open-discussion.4131/page-20 — 同スレッド
25. https://mynissanleaf.com/threads/regen-reduced-when-friction-brakes-are-engaged.6702/page-2 — 摩擦ブレーキ作動時の回生低下
26. https://csselectronics.com/pages/nissan-leaf-can-bus-obd2-soc-state-of-charge — CSS Electronics Leaf
27. https://docs.google.com/spreadsheets/d/1EHa4R85BttuY4JZ-EnssH4YZddpsDVu6rUFm0P7ouwg/export?format=pdf — Leaf CAN メッセージ表（古い情報と注記）
28. https://www.priuschat.com/goto/post?id=2963914 — Prius 2008 CAN 解析（回生協調の言及）
29. https://attachments.priuschat.com/attachment-files/2017/04/122809_Communication_with_a_Toyota_Prius.pdf — Prius CAN 通信報告
30. https://www.engr.colostate.edu/~jdaily/tucrrc/ToyotaCAN.html — 2010 Camry の CAN 解析（非ハイブリッド）
31. https://saemobilus.sae.org/papers/simple-complexity-reverse-engineering-a-vehicle-bus-2026-01-0070 — 2024 Toyota Grand Highlander の CAN 逆解析（抄録のみ、回生の記載なし）

### 7.4 既出の再掲
- https://github.com/commaai/opendbc（03・40 に既出）

【追記 2026-12-16】Leaf の固定コミット上の定義行、年式別 OBD 可視性、公開ログ（LeafLogs）での符号検証は 58 を参照。ZE0 の DBC は 0x1DA・0x1D4 が unsigned 定義で、AZE0/ZE1 の signed 定義と異なる。
