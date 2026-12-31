# 72 公開 DBC の無効値（Invalid/SNA/Unavail）定義の機械抽出（B-74）

- 調査日: 2026-12-30
- 論点: opendbc の DBC に、無効値・未提供値・故障状態がどの車種のどの信号に定義されているか。L1（入力健全性ゲート）の無効値表を作る材料を得る
- 既存調査との関係: 71（opendbc の受信側実装・E2E の知見）、51〜53（DBC の信号内容・周期）は扱い済みとして再調査しない。本稿は 71 末尾の「VAL_ の Invalid/SNA は未調査」を埋める
- ソース件数: 新規（本文確認）14件（opendbc 固定コミットの DBC ファイル。下記の個別 URL）／新規（抜粋のみ）0件／既出の再掲 1件（opendbc リポジトリ）。文献・仕様書は調べていない（WebFetch 不可ホストが多く、本稿は DBC 本文のみ）
- 確認方法: `git clone --depth 1` したコミット 992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac（コミット日 2026-12-30）の opendbc/dbc/*.dbc 58 ファイルを `scripts/extract_dbc_invalid.py` で機械抽出した。正規表現は VAL_ の説明文の invalid / sna / unavail / not avail に一致する行。counter・checksum の有無は信号名の一致による推定で、数え落とし・誤検出を含む
- 効く層: L0、L1（無効値ゲート）、L5（劣化動作）

## 2. エグゼクティブサマリー

- 58 DBC・3,916 メッセージのうち、無効値系の値定義を持つ DBC は 13 ファイル（467 行・418 信号）にとどまる。Toyota TSS 系・Honda Nidec・Hyundai・VW MQB・GM・Mazda・Chrysler の主要 ADAS DBC には、この正規表現に当たる定義がない
- 値定義を持つのは Tesla（4 ファイル、計 233 行）、Ford 共通 PT（155 行）、Rivian（44 行）、MG（18 行）など。Tesla は SNA を全信号共通の語として使い、DI_aebState に UNAVAILABLE（0）・FAULT（4）・SNA（7）を分けて持つ
- 【推察】Toyota・Honda 等で無効値の記述が無いのは「無効値が無い」ではなく「逆解析 DBC に書かれていない」可能性が高い。L1 のゲートは DBC 由来の表だけに頼れず、検証用ログでの実測が要る
- 先行車距離は、Toyota（tss2_adas）では LONG_DIST が 0〜300 m（15 bit、0.01 m 刻み）で別に VALID ビットを持つ。VW MQB の PCF_Time_to_collision は 255 を「物体状態 0 または TTC が最大値超え」と定義し、無効と範囲外が同じ値に畳まれる
- AEB/FCW 状態は Tesla・MG・Ford・Rivian で「不可用」「故障」「無効」を持つ。MG は FCW の故障状態を別信号（FCWSysFltSts）で持つ

## 3. 主要知見

### 3.1 抽出結果の全体（本文確認、全 58 DBC）

出典: opendbc 固定コミット（リポジトリ URL は既出: https://github.com/commaai/opendbc）。個別ファイルは下記 3.2 以降に URL を付ける。全ファイルの一覧表は付録に置く。

- 事実: 58 ファイル、3,916 メッセージ。無効値系の値定義がある DBC は 13 ファイル、467 行、418 信号（行は VAL_ の値ごと）
- 事実: 値定義が多いのは ford_lincoln_base_pt（155 行）、tesla_can（106）、tesla_model3_party（69）、rivian_primary_actuator（44）、tesla_powertrain（30）、tesla_model3_vehicle（28）
- 事実: 0 件の DBC に toyota_tss2_adas・toyota_adas・acura_ilx_2016_nidec・hyundai_2015_ccan・vw_mqb・vw_mqbevo・mazda_2017・chrysler_pacifica・gm_global_a_object・cadillac_ct6_object がある
- 示唆: 【推察】L1 の無効値表は「DBC に定義がある車種」と「ない車種」で作り方を分ける。後者は実走ログで最大値・ゼロ固定・凍結を調べる

### 3.2 Tesla（SNA を全信号共通の語として持つ）

- tesla_can: https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/tesla_can.dbc — 本文確認。DI_vehicleSpeed の 4095、StW_AnglSpd の 16383、DI_brakePedalState の 3（SNA）・2（INVALID）、DAS_locSpeed の 2047 などが SNA
- tesla_model3_party: https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/tesla_model3_party.dbc — 本文確認。DAS_longCollisionWarning は 15 が SNA（0 は NONE）、DAS_aebEvent は 2 が AEB_FAULT・3 が AEB_SNA、DAS_pmmRadarFaultReason に PMM_RADAR_INVALID_MIA、ESP_wheelSpeedsQF に ONE_OR_MORE_WSS_INVALID がある
- tesla_powertrain: https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/tesla_powertrain.dbc — 本文確認。DI_aebState は 0 UNAVAILABLE・4 FAULT・7 SNA・1 STANDBY・2 ENABLED・3 STANDSTILL
- tesla_model3_vehicle: https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/tesla_model3_vehicle.dbc — 本文確認。SCCM_steeringAngleValidity に 0 INVALID・3 SNA、DI_brakePedalState に 2 INVALID
- 示唆: 【推察】Tesla は「不可用（未提供）」「故障」「SNA（信号なし）」を値で分けているため、L1 は値だけで劣化度を 3 段に分けられる。他車種に同じ粒度を期待してはならない

### 3.3 Ford・MG・Rivian（ADAS 状態に不可用・故障がある）

- ford_lincoln_base_pt: https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/ford_lincoln_base_pt.dbc — 本文確認。FcwMsgTxt_D_Rq は 2 Unavailable・4 Unavailable_DueTo_LowSpeed、AccMsgTxt_D2_Rq は 1 ACC_Unavailable・6 IACC_Unavailable・8 TJA_Unavailable。GPS_Speed は 255、SteeringColumnTorque は 255 が Invalid
- mg: https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/mg.dbc — 本文確認。AEBMsgReqHSC2 は 3 が error mode・6 が Radar Error、FCWSysFltSts_RadarHSC2 は 1 Performance degradation・2 System temporary unvailable（原文の綴り）・3 Service required。車輪速・車速に有効ビット（V 付き信号、1 が Invalid）がある
- rivian_primary_actuator: https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/rivian_primary_actuator.dbc — 本文確認。ESP_AebAvailable の 0 が Not_Available、ESP_BrakeLightActive_Q の 0 が INVALID、TSR 速度の 255 が Invalid。ACM_AebRequest と ESP_AebFeedback に Counter・Checksum がある
- 示唆: 【推察】MG の 1 Performance degradation は、レーダ距離の「性能限界」を状態として出す例である。71 で「故障ビットでは拾えない」とした性能限界の一部が、車種によっては状態値で見える

### 3.4 先行車距離・相対速度・TTC の無効表現

- toyota_tss2_adas: https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/toyota_tss2_adas.dbc — 本文確認。LONG_DIST は 15 bit・0.01 m・範囲 [0|300]、REL_SPEED は 12 bit・0.025 m/s、別に VALID（1 bit）。VAL_ の無効値定義はない。35 メッセージ中 33 が counter 様、32 が checksum 様の信号を持つ
- acura_ilx_2016_nidec: https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/acura_ilx_2016_nidec.dbc — 本文確認。LONG_DIST は 12 bit・0.0625 m・範囲 [0|255.5]、REL_SPEED は 0.03125 m/s。VAL_ の無効値定義なし。counter・checksum 様の信号名は検出できず（信号名が異なる可能性）
- vw_mqb: https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/vw_mqb.dbc — 本文確認。PCF_Time_to_collision は 0.01 s 刻み・範囲 [0|2.5]。255 は「Objektstatus=0x0 または計算 TTC が最大値超え」（原文ドイツ語）。この行は正規表現に当たらないため 467 行には含まれない（機械抽出の取りこぼしの例）
- mazda_2017: https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/mazda_2017.dbc — 本文確認。RADAR_LEAD_RELATIVE_DISTANCE は 3 bit の粗い段階値（0〜5）、RADAR_HAS_LEAD は 1 bit。距離の連続値ではない
- chrysler_cusw: https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/chrysler_cusw.dbc — 本文確認。DISTANCE_TO_LEAD は 8 bit・1 刻み・範囲 [0|255]、単位記載なし。無効値定義なし
- 示唆: 【推察】先行車距離の「先行車なし」と「センサ無効」は、Toyota では VALID ビット、VW では 255 の値、Mazda では HAS_LEAD ビットと、車種ごとに別の方法で表される。L0 の車種別アダプタに「先行車なし」「無効」「範囲外」を別々の出力として持たせる必要がある

### 3.5 PCS/AEB 警報フラグ

- toyota_2017_ref_pt: https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/toyota_2017_ref_pt.dbc — 本文確認。PCSWAR・PCSALM・PCSOPR・PCSABK・PCSDIS は 1 bit、PCSDISP は 4 bit。VAL_ 定義なし、counter・checksum 様の信号なし（143 メッセージ中 0）。本ファイルは参照用と推定されるが、実車で同じ配置かは未確認
- hyundai_2015_ccan: https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/hyundai_2015_ccan.dbc — 本文確認。CF_Lkas_FcwSysState、CF_Lkas_FcwCollisionWarning など FCW 関連信号はあるが、無効値の値定義はない
- 示唆: 【推察】警報フラグが 1 bit の車種では、「警報なし」と「システム不可用」が同じ 0 になり得る。L1 で警報 0 を安全側に読むと、故障時の見逃しになる。別の ACC・PCS 状態信号と組み合わせて判定する

## 4. 統合アーキテクチャ（12）への反映点

- L0: 車種別アダプタの出力に valid（有効）・n/a（先行車なし）・out_of_range（範囲外）・sna/fault を別の列で持たせる
- L1: 無効値ゲートを「DBC に値定義がある車種は表で、無い車種は実走ログの統計（最大値固定・ゼロ固定・凍結）で」の 2 方式にする。機械抽出の再現は `scripts/extract_dbc_invalid.py`
- L5: Tesla DI_aebState・MG FCWSysFltSts のように不可用・故障を値で出す車種では、警告の抑制（ミュート）を状態遷移で制御できる
- 12 の本文は変更しない（更新履歴にも追記しない。理由: 設計変更ではなく材料の追加のため）

## 5. 課題・ギャップ

- 正規表現は invalid / sna / unavail / not avail のみ。VW の 255（ドイツ語説明）のように取りこぼしがある。fault・error・reserved は別集計にしていない
- counter・checksum の数は信号名一致の推定。Honda Nidec が 0 になったのは名前の違いの可能性が高い（未確認）
- DBC は逆解析の成果物で、記載のない無効値が実車に存在し得る。実車ログでの確認は未実施
- 値定義のない車種の無効値（Toyota の LONG_DIST が無効時に取る値）は本稿では分からない

## 6. 次のアクション提案

1. 正規表現を fault・error・reserved・Objektstatus 等に広げ、取りこぼしを数えて再抽出する（スクリプトの改修）
2. 公開ログ（comma2k19 等）が到達可能なら、Toyota・Honda の LONG_DIST の最大値・ゼロ固定の出現を実測する
3. 車種別アダプタの valid/n_a/out_of_range/sna の4列仕様を 12 の L0 に起案する
4. VALID ビットを持つ DBC（toyota_adas 系 18 信号）と、持たない DBC の一覧を作る

## 7. 参考文献リスト

- opendbc リポジトリ（既出）: https://github.com/commaai/opendbc
- https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/tesla_can.dbc
- https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/tesla_model3_party.dbc
- https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/tesla_powertrain.dbc
- https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/tesla_model3_vehicle.dbc
- https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/ford_lincoln_base_pt.dbc
- https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/mg.dbc
- https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/rivian_primary_actuator.dbc
- https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/toyota_tss2_adas.dbc
- https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/acura_ilx_2016_nidec.dbc
- https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/vw_mqb.dbc
- https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/mazda_2017.dbc
- https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/chrysler_cusw.dbc
- https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/toyota_2017_ref_pt.dbc
- https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/hyundai_2015_ccan.dbc

## 付録 全 DBC の抽出結果（固定コミット 992f4c6）

| DBC | メッセージ数 | counter様信号を持つMSG | checksum様信号を持つMSG | Invalid/SNA/Unavail 系の値定義（行/信号） |
|---|---|---|---|---|
| ESR.dbc | 80 | 68 | 0 | 1/1 |
| FORD_CADS.dbc | 81 | 2 | 2 | 0/0 |
| FORD_CADS_64.dbc | 81 | 2 | 2 | 0/0 |
| acura_ilx_2016_nidec.dbc | 36 | 0 | 0 | 0/0 |
| bmw_e9x_e8x.dbc | 326 | 22 | 17 | 3/3 |
| byd_atto3.dbc | 14 | 10 | 9 | 0/0 |
| cadillac_ct6_chassis.dbc | 6 | 4 | 4 | 0/0 |
| cadillac_ct6_object.dbc | 294 | 41 | 29 | 0/0 |
| cadillac_ct6_powertrain.dbc | 35 | 6 | 3 | 0/0 |
| chrysler_cusw.dbc | 26 | 14 | 14 | 0/0 |
| chrysler_pacifica_2017_hybrid_private_fusion.dbc | 31 | 20 | 19 | 0/0 |
| comma_body.dbc | 14 | 4 | 6 | 0/0 |
| fca_giorgio.dbc | 37 | 19 | 20 | 0/0 |
| ford_cgea1_2_bodycan_2011.dbc | 102 | 2 | 0 | 0/0 |
| ford_cgea1_2_ptcan_2011.dbc | 143 | 5 | 0 | 0/0 |
| ford_fusion_2018_adas.dbc | 64 | 0 | 0 | 0/0 |
| ford_fusion_2018_pt.dbc | 14 | 1 | 0 | 1/1 |
| ford_lincoln_base_pt.dbc | 331 | 1 | 1 | 155/139 |
| gm_global_a_chassis.dbc | 4 | 2 | 2 | 0/0 |
| gm_global_a_high_voltage_management.dbc | 12 | 0 | 0 | 0/0 |
| gm_global_a_lowspeed.dbc | 13 | 0 | 0 | 0/0 |
| gm_global_a_lowspeed_1818125.dbc | 367 | 5 | 4 | 0/0 |
| gm_global_a_object.dbc | 58 | 6 | 7 | 0/0 |
| gm_global_a_powertrain_expansion.dbc | 2 | 1 | 0 | 0/0 |
| gwm_haval_h6_phev_2024.dbc | 27 | 15 | 14 | 0/0 |
| hongqi_hs5.dbc | 16 | 10 | 10 | 0/0 |
| hyundai_2015_ccan.dbc | 113 | 19 | 21 | 0/0 |
| hyundai_2015_mcan.dbc | 171 | 2 | 0 | 0/0 |
| hyundai_i30_2014.dbc | 32 | 15 | 18 | 0/0 |
| hyundai_santafe_2007.dbc | 13 | 0 | 0 | 0/0 |
| luxgen_s5_2015.dbc | 21 | 0 | 0 | 0/0 |
| mazda_2017.dbc | 102 | 3 | 11 | 0/0 |
| mazda_3_2019.dbc | 59 | 0 | 6 | 0/0 |
| mazda_radar.dbc | 9 | 0 | 0 | 0/0 |
| mazda_rx8.dbc | 7 | 0 | 0 | 0/0 |
| mercedes_benz_e350_2010.dbc | 16 | 9 | 9 | 0/0 |
| mg.dbc | 18 | 0 | 0 | 18/18 |
| nissan_xterra_2011.dbc | 15 | 1 | 0 | 0/0 |
| opel_omega_2001.dbc | 11 | 0 | 0 | 0/0 |
| psa_aee2010_r3.dbc | 108 | 9 | 17 | 9/9 |
| rivian_park_assist_can.dbc | 2 | 1 | 1 | 0/0 |
| rivian_primary_actuator.dbc | 67 | 40 | 40 | 44/38 |
| tesla_can.dbc | 44 | 23 | 27 | 106/96 |
| tesla_model3_party.dbc | 23 | 21 | 20 | 69/55 |
| tesla_model3_vehicle.dbc | 11 | 5 | 6 | 28/27 |
| tesla_powertrain.dbc | 6 | 4 | 5 | 30/28 |
| toyota_2017_ref_pt.dbc | 143 | 0 | 0 | 0/0 |
| toyota_adas.dbc | 33 | 33 | 32 | 0/0 |
| toyota_iQ_2009_can.dbc | 26 | 0 | 1 | 0/0 |
| toyota_prius_2010_pt.dbc | 26 | 2 | 10 | 1/1 |
| toyota_radar_dsu_tssp.dbc | 19 | 0 | 0 | 0/0 |
| toyota_tss2_adas.dbc | 35 | 33 | 32 | 0/0 |
| volvo_v40_2017_pt.dbc | 51 | 2 | 1 | 0/0 |
| volvo_v60_2015_pt.dbc | 41 | 5 | 3 | 0/0 |
| vw_mlb.dbc | 145 | 18 | 16 | 0/0 |
| vw_mqb.dbc | 113 | 25 | 44 | 0/0 |
| vw_mqbevo.dbc | 136 | 22 | 44 | 0/0 |
| vw_pq.dbc | 86 | 14 | 27 | 2/2 |

【訂正 2027-01-01】§3.1 の「Toyota・Honda 等に無効値定義が無い」は invalid/sna/unavail 系の語についてのみ正しい。拡張抽出（73）で、toyota_tss2_adas / toyota_adas の RADAR_STATUS（3 fault）・acura_ilx_2016_nidec の RADAR_STATE（110 faulted）などレーダ故障の状態値が見つかった。詳細は 73。
