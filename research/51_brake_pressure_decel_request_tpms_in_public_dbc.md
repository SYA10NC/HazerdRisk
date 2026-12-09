# 51. ブレーキ圧・要求減速度・TPMS の公開 DBC における信号実態（opendbc）と回生協調車での分解可否

- 調査日: 2026-12-09
- 論点: B-47。opendbc の公開 DBC で、TPMS（空気圧・警告）、ブレーキ圧（マスタシリンダ圧・各輪圧）、ADAS の要求減速度（AEB/ACC の decel 要求）が信号として存在するプラットフォームを表にし、49 の指標（BPPI 型・要求対実現の乖離）が作れる車種を確定する。更新周期と、回生ブレーキ車の減速度分解も扱う。
- 既存調査との関係: 40（OBD 可視性）、43（OEM API）、03（DBC・ツール一覧）、49（劣化推定の全ソース）は扱い済みとして再調査しない。本稿は 49 の「次のアクション」が求めた「CAN に要求減速度・ブレーキ圧がある車種の確定」に当たる。opendbc リポジトリ自体の URL は既出（03・40）のため、本稿では個別 DBC ファイルを新規ソースとして扱う。
- ソース件数: 新規（本文確認）23件（opendbc の DBC・コード 23 ファイル、後述）／新規（抜粋のみ）13件／既出の再掲 1件（opendbc リポジトリ）
- 確認方法: opendbc を `git clone --depth 1`（コミット 7ee5b97b6e8b6d456c2c257bf55ec481d99de42c、2026-12-04）して DBC を直接読み、信号名・ID・ビット幅・係数・単位をスクリプトで抽出した（本文確認）。WebFetch は ISSUES I-01 のとおり arxiv.org 等で名前解決に失敗するため、文献（13件）は WebSearch の抜粋のみ。DBC は逆解析コミュニティの成果物であり、信号名・単位は推定を含む。「DBC にある」は「その車で OBD 端子から受動的に見える」を意味しない（40 参照）。

## 2. エグゼクティブサマリー

- opendbc の DBC に、ブレーキ圧系の信号は 20 超のプラットフォーム（Toyota・GM・VW・Honda Nidec・Hyundai CAN FD・Subaru・Nissan・Mazda・Stellantis・PSA・Rivian ほか）で存在する。ただし単位が付くのは一部（Rivian の bar、PSA の bar、VW MEB の％など）で、Toyota・GM・Nissan・Mazda などは単位なしの整数値である。
- 要求減速度（m/s² で係数が付いたもの）が確認できたのは、Toyota（ACC_CONTROL の ACCEL_CMD、±20 m/s²）、Hyundai CAN（EMS19 の CF_Ems_DecelReq）、Ford（ACCDATA_2 の CmbbBrkDecel_A_Rq）、Rivian（ACM_DecelRequest と ESP_DecelFeedback）、PSA（MDD_DESIRED_DECELERATION）、VW MEB（AWV_03 の AEB_Target_Decel）である。Honda は ACC_CONTROL の BRAKE_REQUEST 等のフラグのみで、値の信号は見当たらない。
- 「要求値と実現値の両方」が DBC に載るのは Rivian（ACM_DecelRequest と ESP_DecelFeedback）に限られた。49 の「要求対実現の乖離」を CAN の信号だけで定義できる確実な例はこれ 1 系統である（他は実現側を IMU・車輪速微分で補う設計になる【推察】）。
- TPMS の圧力値（数値）を持つのは Hyundai CAN（TPMS11、各輪 8bit・単位なし）と Ford（Tire_Pressure_Data、psi または kPa）のみ。Toyota・Honda・Nissan・Subaru・GM の DBC には TPMS 信号が無かった。VW PQ・Mazda・Tesla は警告ランプ相当のビットのみ。
- 更新周期は、DBC に `GenMsgCycleTime` を持つのが Ford 系（ford_lincoln_base_pt.dbc ほか）だけで、他社の DBC には周期情報が無い。Ford では ACCDATA・ACCDATA_2・DesiredTorqBrk・BrakeSysFeatures が 20 ms、ACCDATA_3 が 200 ms だった。Tire_Pressure_Data には周期属性が見つからなかった。
- 回生協調車では、液圧信号だけから回生分と摩擦分を分けられることを示す論文は見つからなかった。特許・技報は前後輪の液圧を独立に制御し回生の変化を摩擦で補うと述べており【推察】1 系統の圧信号では分解できない。回生トルク指令・実績が CAN にある車種に限り分解できる。
- 本調査は L0（信号取得と周期の正規化）、L1（BPPI 型・要求対実現乖離の特徴量）に効く。

## 3. 主要知見

### 3.1 opendbc の信号調査（本文確認）

方法: 全 DBC（61 ファイル＋generator 配下）から、信号名が圧力・TPMS・decel・AEB・regen 系の語に一致するものを抽出し、メッセージ ID・長さ・係数・単位を読んだ。基準 URL は `https://github.com/commaai/opendbc/blob/7ee5b97b6e8b6d456c2c257bf55ec481d99de42c/opendbc/dbc/`（以下 `<base>`）。

#### 表1 プラットフォーム × 信号（事実。ID は 16 進、単位は DBC の記載）

| プラットフォーム（DBC） | ブレーキ圧 | 要求減速度・減速要求 | TPMS | 回生関連 |
|---|---|---|---|---|
| Toyota TNGA-K・nodsu・Prius 2010（BRAKE_MODULE 0x226） | BRAKE_PRESSURE 9bit、0〜511、単位なし | ACC_CONTROL(0x343) ACCEL_CMD 16bit、0.001、±20 m/s² | 無し | 無し |
| Toyota new_mc（0x224） | BRAKE_PRESSURE 12bit、単位なし | 同上 | 無し | 無し |
| Toyota SecOC（BRAKE_MODULE 0x101） | BRAKE_PRESSURE_1 8bit・_2 6bit、単位なし | ACC_CONTROL_2(0x183) ACCEL_CMD | 無し | 無し |
| Hyundai/Kia CAN | 無し（EPB11 の EPB_DBF_DECEL、単位 g、0.01） | EMS19(0x492) CF_Ems_DecelReq 12bit、0.001、offset -4.094、m/s²。SCC12(0x421) に AEB_CmdAct・PreFill | TPMS11(0x593) PRESSURE_FL/FR/RL/RR 8bit、単位なし。TPMS_W_LAMP・STATUS_TPMS | 無し |
| Hyundai CAN FD | ESP_STATUS(0x60) BRAKE_PRESSURE 10bit | 無し（AEB_SETTING 等の設定のみ） | 無し | 無し |
| Ford（ford_lincoln_base_pt） | 無し | ACCDATA_2(0x187) CmbbBrkDecel_A_Rq 13bit、0.0039、offset -20、m/s²。ACCDATA(0x186) AccBrkDecel_B_Rq | Tire_Pressure_Data_FD1(0x3b5) 各輪 16bit、kPa | 無し |
| Ford CGEA 1.2（2011） | 無し | ACCDATA_2_CG1(0x189) CmbbBrkDecel_A_Rq ほか | Tire_Pressure_Data(0x3b5) 各輪 8bit、psi。Tire_Pressure_Status(0x3b4) | 無し |
| GM Global A | UserBrakePressure(0x214) 9bit。chassis DBC に FrictionBrakePressure(0x170) 16bit | AEBCmd(0x320)、FrictionBrakeCmd(0x315) 12bit（単位なし） | 無し | EBCMRegen(0x230) Regen 10bit、RegenPaddle(0xbd) |
| VW MEB | ESC_51(0xfc) Brake_Pressure 9bit、0.195、単位 Unit_Percent。各輪 HL/HR/VL/VR_Brake_Pressure | AWV_03(0xdb) AEB_Target_Decel、AEB_Active | 無し | ESC_50(0x102) Regen_Braking |
| VW MQB EVO | ESP_NEW_3(0x139) BRAKE_PRESSURE 10bit、単位なし | 無し（Prefill のみ） | 無し | EV_Gearshift の RegenBrakingMode |
| VW PQ・MQB | 無し（Prefill のみ） | 無し | PQ に Reifendruck・RDK 警告のビットのみ | 無し |
| Honda Nidec | BRAKE_PRESSURE(0x1e7) BRAKE_PRESSURE1/2 10bit、0.015625、offset -103（単位なし） | BRAKE_COMMAND(0x1fa) の COMPUTER_BRAKE_REQUEST・AEB_REQ_1/2・FCW（フラグ） | 無し | 無し |
| Honda Bosch | BRAKE_PRESSED のみ | ACC_CONTROL(0x1df) の BRAKE_REQUEST・AEB_STATUS・AEB_BRAKING（フラグ） | 無し | GEARBOX_AUTO の REGEN_STAGE_SELECTION |
| Subaru Global | ES_Brake(0x220) Brake_Pressure 16bit（AEB_Status と併存） | 無し | 無し | 無し |
| Nissan 共通 | PROPILOT_BRAKE(0x1c3) BRAKE_PRESSURE 9bit | 無し | 無し | 無し |
| Mazda 2017 | BRAKE(0x78) BRAKE_PRESSURE 8bit | CRZ_INFO(0x21b)・CRZ_EVENTS(0x21f) ACCEL_CMD | TRACTION の TPMS_WARNING_DOUBLE_BLINK（ランプ） | 無し |
| Stellantis（Chrysler 系） | ESP_8(0x11c) BRK_PRESSURE。Pacifica 系 BRAKE_MODULE(0x28d) BRAKE_PRESSURE | DAS_3(0x1f4) ACC_DECEL・ACC_DECEL_REQ。DAS_4 に FCW・AEB 系 | 無し | 無し |
| PSA AEE2010 | Dyn2_FRE(0x3cd) BRAKE_PRESSURE 12bit。AUTO_BRAKING_PRESSURE(0x2cd) 0.2、bar | HS2_DYN1_MDD_ETAT(0x2b6) MDD_DESIRED_DECELERATION 8bit、0.05、offset -10.65、m/s² | 無し | 無し |
| Rivian | ESP_Brake_Pressure(0x20c) 各輪 bar。ESP_MasterCyl_Pressure 10bit、0.25、bar | ACM_AebRequest(0x101) ACM_DecelRequest 12bit、0.004885、m/s²。ESP_AebFb(0x102) ESP_DecelFeedback（実現側）、VDM_AdasDecelLimit | 無し | 無し |
| Tesla Model 3 | 無し（brakePressed のみ） | 無し（DI_aebState・DAS_aebEvent のイベント） | VCFRONT_tpmsLVRequest のみ（電源要求） | DI_regenLight（表示）、DI_ah_vehicleNoGradeDecelMax 0.04（9bit） |
| MG・GWM・Hongqi・FCA Giorgio・Volvo・BMW E9x | 各社に BRAKE_PRESSURE 系（MG は AEB の応答に ChAEBDclReqRespHSC2、BMW は StatusDSC_KCAN(0x19e) BrakePressure 8bit 等） | MG の AEB 応答信号のみ | 無し | 無し |

読み取りの要点（事実）:
1. ブレーキ圧の 49 型指標（マスタシリンダ圧から求めるモデル減速度と実測減速度の比）に必要な「圧」は上表の多くに存在する。ただし単位付きで物理量に換算できるのは Rivian（bar）、PSA（bar）、VW MEB（％）に限られ、Toyota・GM・Nissan・Mazda・Subaru・Hyundai CAN FD は単位なしの生値である。
2. 要求減速度の値信号は Toyota・Hyundai CAN・Ford・PSA・VW MEB・Rivian にあり、Honda・Subaru・GM・Nissan は DBC 上フラグまたは単位なしコマンドだった。
3. Rivian だけが、要求（ACM_DecelRequest）と実現側（ESP_DecelFeedback）、マスタシリンダ圧と各輪圧を同一 DBC に持つ。

#### 3.1.1 注意点（事実と推察）

- 事実: DBC のメッセージ送信元はノード欄に `XXX` が多く、どの ECU が送るかは未記載である。ACCEL_CMD のように「ADAS ECU からブレーキ ECU への指令」は、運転支援側のバスにあり OBD 端子から見えない場合がある（40 の結論）。
- 事実: openpilot 側のコード（carstate.py・carcontroller.py）を検索したところ、ブレーキ圧・TPMS・要求減速度の信号を読んで利用しているのは、GM の RegenPaddle と Subaru の ES_Brake Brake_Pressure（AEB 判定）程度で、他は定義のみだった。したがって DBC に信号があることは、その値が実車で妥当に取れることの証拠にはならない。
- 【推察】Toyota の ACCEL_CMD は、コードが `frame % 3` で送信しており（toyota/carcontroller.py）、制御ループ 100 Hz とすれば約 33 Hz となる。ループ周波数はこの調査では確認していない。

### 3.2 更新周期（事実）

- opendbc の DBC のうち `GenMsgCycleTime` 属性を持つのは ford_lincoln_base_pt.dbc（160 件）、FORD_CADS.dbc・FORD_CADS_64.dbc（各72件）だけだった。他社の DBC には周期情報が無い。
- Ford（ford_lincoln_base_pt.dbc）: ACCDATA(0x186)・ACCDATA_2(0x187)・DesiredTorqBrk(0x213)・BrakeSysFeatures(0x415) は 20 ms、PowertrainData_1(0x421) は 100 ms、ACCDATA_3(0x18a) は 200 ms。Tire_Pressure_Data(0x3b5) には周期属性が見つからなかった。
- 文献（抜粋のみ）: Bosch Motorsport ABS M4 の CAN 表で車輪速・加速度・ブレーキ圧が 10 ms（競技用、[S11]）。J1939 の EBC1 が 20 ms（大型車、[S12]）。社外 TPMS 受信機のデータフレームは最小間隔 20 ms、ステータスは毎秒（[S13]）。
- 【推察】周期が公開されている乗用車 DBC は少ないため、12 の L0 層では「実測した周期を信号ごとに記録し、時間窓を周期に合わせて正規化する」処理が要る。

### 3.3 回生ブレーキ車の減速度分解（全て抜粋のみ）

- [S1] US 7311163 は運転者が発生する液圧から要求減速度を推定する方式を記載（抜粋）。【推察】マスタシリンダ圧は「ドライバ要求」の代理量で、実減速度との差に回生分が入る。
- [S2] US 8651586 は合計制動トルクを一定に保つよう回生の変化を液圧で相殺する。US 9016804 は要求が発電能力を超えると摩擦を上乗せし、回生が低下すると摩擦を漸増する（抜粋）。【推察】ブレンド中は要求が一定でも車輪液圧が動くため、液圧単独では回生分を分けられない。
- [S3] US 9150109 は回生トルク指令を CAN でモータ制御装置へ、摩擦トルク指令をブレーキ制御装置へ送る構成を記載（抜粋。周期の数値は無い）。【推察】回生トルク指令・実績が公開される車種なら摩擦分＝要求−回生の分解が可能。
- [S4] US 9260093 はブレーキ ECU が所定周期で目標減速度と目標油圧を演算する構成（抜粋）。【推察】要求対実現の乖離を測るには CAN に目標値が公開されることが鍵になる。
- [S5] アイシン技術レビュー28号は前後輪の油圧を独立に制御する回生協調ブレーキを説明（抜粋）。【推察】1 系統の圧信号では総摩擦力を代表できない。
- [S6] Honda 技術レビュー Vol.18-2 は回生と油圧の協調で総制動力を運転者要求に合わせる（抜粋）。
- [S7] モノイストの解説は、回生と摩擦の応答差で切替時に制動が抜けるように感じると述べる（抜粋）。【推察】切替の過渡は要求対実現の乖離にノイズを生むため、除外窓が要る。
- [S8] Toyota Hybrid Braking System の整備資料は URL の存在のみ確認、内容は未確認。
- [S9] Gen 2 Prius の PID 一覧は、回生ブレーキトルク・回生トルク要求・マスタシリンダトルクが診断経由で取得できるとする（抜粋）。【推察】診断要求で得る値であり、受動的な放送フレームではない可能性がある。
- [S10] techtips.ie の Prius 解説は、ブレーキ系が回生と摩擦の比率を高速 CAN でやり取りすると述べる（抜粋）。公開放送信号かは未確認。

見つからなかった点（探したクエリ）: "regenerative brake blending hydraulic brake pressure estimate decomposition"、"brake-by-wire driver requested deceleration regenerative torque estimate"、「回生協調ブレーキ 要求減速度 液圧 J-STAGE」。査読論文・SAE 論文で、CAN のブレーキ圧とペダル信号だけから回生分と摩擦分に分解できると示したものは見つからなかった。J-STAGE の自動車技術会・メーカー技報では該当が検索に出なかった。OEM 乗用車の公式な送信周期を示す公開資料も見つからなかった。

## 4. 統合アーキテクチャ（12）への反映点

- L0: 信号ごとに「実測周期・単位の有無・係数の確からしさ」をメタデータとして持たせる。単位なしのブレーキ圧は車種ごとのスケール校正が前提（校正なしのモデル減速度は使わない）。
- L1: 49 の BPPI 型は「単位付き圧（Rivian・PSA・VW MEB）」から先に実装する。「要求対実現の乖離」は Rivian 型（要求と実現が両方ある）を基準にし、他車は実現側を IMU・車輪速微分で代替する。回生車は、回生トルク指令・実績がある車種だけ分解し、無い車種は回生中の区間を指標から除外する【推察】。
- L5/L6: 本調査から閾値補正の数値は得られていない。圧・TPMS の信号が無い車種では補正を無効にし、「補正なし」を既定値とする【推察】。

## 5. 課題・ギャップ

- DBC は逆解析で単位・係数が推定を含む。実車ログでの妥当性確認は未実施。
- 周期は Ford 以外で未確認。
- 各信号が OBD 端子から見えるか（40 の可視性）は、車種ごとに別の確認が要る。
- 回生車の分解は文献が見つからず、特許・技報の抜粋のみ。
- 本調査は opendbc の収録車種に限る。国内市場の車種（日本向け）の網羅性は未確認。
- WebFetch 不可（I-01）。文献は全て抜粋のみ。

## 6. 次のアクション提案

1. Rivian・Ford・Hyundai CAN の公開ログ（comma 系ルート等）があれば、BPPI 型指数と要求対実現乖離の分布を試算する（B-48 の計算設計に接続）。
2. Toyota・Hyundai の ACCEL_CMD／CF_Ems_DecelReq と IMU 減速度の差を、実ログで測る検証手順を 30 の評価設計に足す。
3. opendbc 以外（CSS Electronics、各社の公開 DBC、オープンデータ）で周期情報を持つ DBC を探す。
4. 回生協調車の回生トルク信号の有無を、Toyota・Honda・GM の DBC 全体（回生・モータ系）で追加調査する。
5. 本稿の表を 40 の可視性表と突き合わせ、「信号が存在し、かつ OBD から見える」車種を確定する（B-36 と組合せ）。

## 7. 参考文献リスト

### 7.1 新規（本文確認）— opendbc（コミット 7ee5b97、`<base>` = https://github.com/commaai/opendbc/blob/7ee5b97b6e8b6d456c2c257bf55ec481d99de42c/opendbc/dbc/）
D1. `<base>generator/toyota/toyota_tnga_k_pt.dbc`
D2. `<base>generator/toyota/toyota_new_mc_pt.dbc`
D3. `<base>generator/toyota/toyota_secoc_pt.dbc`
D4. `<base>generator/toyota/_toyota_2017.dbc`
D5. `<base>generator/hyundai/hyundai_can.dbc`
D6. `<base>generator/hyundai/hyundai_canfd.dbc`
D7. `<base>ford_lincoln_base_pt.dbc`
D8. `<base>ford_cgea1_2_ptcan_2011.dbc`
D9. `<base>generator/gm/gm_global_a_powertrain.dbc`
D10. `<base>gm_global_a_chassis.dbc`
D11. `<base>generator/volkswagen/vw_meb.dbc`
D12. `<base>vw_mqbevo.dbc`
D13. `<base>rivian_primary_actuator.dbc`
D14. `<base>generator/honda/_nidec_common.dbc`
D15. `<base>generator/honda/_bosch_radar_acc.dbc`
D16. `<base>generator/subaru/_subaru_global.dbc`
D17. `<base>generator/nissan/_nissan_common.dbc`
D18. `<base>mazda_2017.dbc`
D19. `<base>generator/chrysler/_stellantis_common.dbc`
D20. `<base>psa_aee2010_r3.dbc`
D21. `<base>tesla_model3_party.dbc`
D22. `<base>mg.dbc`
D23. https://github.com/commaai/opendbc/blob/7ee5b97b6e8b6d456c2c257bf55ec481d99de42c/opendbc/car/toyota/carcontroller.py

（`<base>` は上の URL に連結した完全な URL として読む。例: https://github.com/commaai/opendbc/blob/7ee5b97b6e8b6d456c2c257bf55ec481d99de42c/opendbc/dbc/ford_lincoln_base_pt.dbc ）

### 7.2 既出の再掲
- https://github.com/commaai/opendbc （03・40 に既出）

### 7.3 新規（抜粋のみ）
S1. US 7311163 — https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7311163 （関連: US 7647997 — https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7647997）
S2. US 8651586 — https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8651586 （関連: US 9016804 — https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9016804）
S3. US 9150109 — https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9150109
S4. US 9260093 — https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9260093
S5. アイシン技術レビュー28号 — https://www.aisin.com/jp/technology/technicalreview/28/pdf/14.pdf
S6. Honda 技術レビュー Vol.18-2 — https://global.honda/jp/technical-review/PDF/018-2/18-2_60.pdf
S7. モノイスト「回生ブレーキ…違和感の解消」— https://monoist.itmedia.co.jp/mn/spv/2103/02/news018_3.html
S8. Understanding the Toyota Hybrid Braking System（存在のみ確認）— https://automotivetechinfo.com/wp-content/uploads/2022/04/Understanding-the-Toyota-Hybrid-Braking-System.pdf
S9. Toyota Gen 2 Prius PIDs — https://oguchi-rd.com/Accomplishment/Automobile/07%20Toyota%20Prius/Parameter%20IDs/Toyota%20Gen%202%20Prius%20PIDs.pdf
S10. Toyota Prius hybrid regenerative braking（techtips.ie）— https://www.techtips.ie/Blue-Print/toyota-prius-hybrid-regenerative-braking-1.pdf
S11. Bosch Motorsport ABS M4 マニュアル — https://www.manualslib.com/manual/1384517/Bosch-Abs-M4.html?page=40
S12. Sensors 24(4889) の J1939 表 — https://pmc.ncbi.nlm.nih.gov/articles/PMC11314882/table/sensors-24-04889-t001
S13. TPMS-CR-A Spec v01（社外 TPMS 受信機）— https://cdn.shopify.com/s/files/1/0798/0249/files/TPMS-CR-A_-_Spec_v01.pdf
