# 73 公開 DBC の故障・予約・初期化系の値定義への拡張抽出（B-75）

- 調査日: 2027-01-01
- 論点: 72 の正規表現（invalid / sna / unavail）が取りこぼした fault・error・reserved・unknown・ドイツ語説明を再抽出し、L1 の無効値表に何が足されるかを示す。公開実走ログでの実測は到達性を確認する。
- 既存調査との関係: 72 の全ソース・全結論は扱い済み。本稿は 72 §5 の取りこぼし（拡張抽出）と §6-1 のみを扱う。71 は再調査しない。
- ソース件数: 新規（本文確認）7件（下記 DBC 個別ファイル）／新規（抜粋のみ）0件／既出の再掲 1件（opendbc リポジトリ）。文献・仕様書は調べていない。
- 確認方法: opendbc を `git clone --depth 1` したコミット 992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac（コミット日 2026-12-30）の dbc/*.dbc 58 ファイルを `scripts/extract_dbc_invalid_ext.py` で機械抽出した（VAL_ の説明文を正規表現で 5 区分に分類。1 値定義は先に当たった 1 区分にのみ数える）。
- 効く層: L0、L1（無効値ゲート）、L5

## 2. エグゼクティブサマリー

- 事実: 拡張すると、値定義を持つ DBC は 13 → 24 ファイル（58 中）に増えた。区分別の行数は core（72 と同じ）467、fault 系 1,219、reserved 系 300、unknown/init 系 324
- 事実: 72 で「定義なし」とした Toyota・Honda にも故障定義がある。toyota_tss2_adas / toyota_adas は RADAR_STATUS（0 no points・1 ok・3 fault）と RADAR_PRE_FAULT（0 ok・3 fault）、acura_ilx_2016_nidec は RADAR_STATE（121 ok・110 faulted・105 wrong_config）
- 事実: 72 §3.1 の「Toyota・Honda 等に無効値定義が無い」は、無効値（invalid 系）についてのみ正しく、レーダ故障の状態値は存在する。72 に【訂正】を追記した
- 事実: Hyundai 2015 ccan と toyota_2017_ref_pt（PCS 警報フラグ）は拡張しても 0 件のまま
- 事実: 抽出行数の大半は少数の DBC に集中する（ford_lincoln_base_pt の fault 429 行、vw_mlb の fault 157 行 等）。車種数ではなく信号数で見ると偏りが大きい
- 【推察】Toyota の RADAR_STATUS の「no points」は、先行車なしとセンサ無効を分ける材料になる。L1 は LONG_DIST の VALID ビットに加え、この状態値をゲートに使える
- 公開ログ（comma2k19 の GitHub・Hugging Face・Academic Torrents）の到達性: GitHub は到達可、Hugging Face と Academic Torrents は本環境のネットワーク設定で拒否（HTTP 403）。実測は未実施

## 3. 主要知見

### 3.1 区分別の抽出結果（本文確認、全 58 DBC）

出典: opendbc 固定コミット（既出: https://github.com/commaai/opendbc）。

- 事実: 区分ごとの該当 DBC 数は core 13、fault 22、unknown/init 15、reserved 11。何らかの該当は 24 ファイル
- 事実: fault 系の多い DBC は ford_lincoln_base_pt（429 行）、vw_mlb（157）、FORD_CADS（138、64 bit 版も同数）、tesla_model3_party（75）、rivian_primary_actuator（72）
- 事実: unknown/init 系の例は Tesla ESP_stabilityControlSts の 5（INIT）、PSA ACC_STATUS の 0（Initialization）、Hongqi LKAS_STATUS の 1（INITIALIZING）
- 事実: reserved 系の例は MG LKAReqToqStsHSC2 の 3（reserved）、Rivian ACM_FaultSupervisorState の 7（Reserved）、vw_mlb CHA_Systemstatus の 1（reserviert）
- 示唆: 【推察】reserved の値が受信側で現れたら「想定外値」として扱う規則が要る。L1 の値域検査に「DBC の値定義にない値」「reserved 値」を加えるのが自然

### 3.2 Toyota・Honda のレーダ故障状態（72 の訂正点）

- toyota_tss2_adas: https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/toyota_tss2_adas.dbc — 本文確認。RADAR_STATUS は 0 "no points"・1 "ok"・3 "fault"、RADAR_PRE_FAULT は 0 "ok"・3 "fault"（メッセージ 291）
- toyota_adas: https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/toyota_adas.dbc — 本文確認。上と同じ値定義
- acura_ilx_2016_nidec: https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/acura_ilx_2016_nidec.dbc — 本文確認。RADAR_STATE は 121 "ok"・110 "faulted"・105 "wrong_config"。同ファイルのコメントに「need to find out more diagnostic values」とあり、診断値は網羅されていない
- 示唆: 【推察】Toyota・Honda でもレーダ故障は状態信号として流れている。ただし DBC は逆解析で、これらがどの条件で出るか（性能限界での劣化を含むか）は分からない

### 3.3 ドイツ語・その他の説明（VW）

- vw_mqb: https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/vw_mqb.dbc — 本文確認。EPS_AWA_Status に AWA_Anf_nicht_ausfuehrbar（要求を実行できない）・Kom_AWA_gestoert（通信の障害）などドイツ語の状態がある。ドイツ語語幹（gestoert・nicht_ausfuehrbar 等）を正規表現に加えると fault 系・unknown 系の拾いが増える
- vw_mlb: https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/vw_mlb.dbc — 本文確認。unknown/init 71 行・fault 157 行・reserved 23 行
- 示唆: 【推察】VW 系は英語語幹だけでは拾えず、72 の「定義が少ない」は抽出の限界を含む。ただしドイツ語の語幹網羅は本稿でも不完全（「抜けは残る」）

### 3.4 その他の車種の例

- tesla_can: https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/tesla_can.dbc — 本文確認。fault 46 行・unknown/init 20 行・reserved 2 行
- mg: https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/mg.dbc — 本文確認。fault 21 行・unknown 7 行・reserved 46 行

## 4. 統合アーキテクチャ（12）への反映点

- L0: 車種別アダプタに「レーダ状態」列（ok / no_target / fault / degraded）を足す案。Toyota・Honda は上記の状態信号で埋められる
- L1: 値域検査を「無効値表」「故障状態表」「DBC 外の値・reserved 値」の 3 表にする。表は `scripts/extract_dbc_invalid_ext.py` で車種別に生成できる
- L5: レーダ故障・不可用の状態を警告の抑制条件として使う（72 の提案を Toyota・Honda に拡張）
- 12 の本文は変更しない（材料の追加のため）

## 5. 課題・ギャップ

- 正規表現による分類で、語の取りこぼしと誤分類（例: fault を含む正常状態名）が残る。人手で全件確認していない
- 1 値定義を 1 区分にしか数えないため、複数語を含む説明は先に当たった区分に偏る
- DBC は逆解析の成果物で、実車の状態値の発生条件は不明
- 公開ログ（comma2k19 等）は本環境から取得できず、LONG_DIST の無効時の値は実測できていない（B-75 サブ論点 2 は未達）

## 6. 次のアクション提案

1. ホスト許可（Hugging Face・Academic Torrents）後に comma2k19 から Toyota の LONG_DIST・RADAR_STATUS の同時出現を実測する（B-75 の残り）
2. 抽出結果から車種別の「故障状態表」を CSV で生成し、L1 の叩き台にする
3. ドイツ語語幹を拡張した再抽出（VW 系）を行い、人手で 100 件程度の分類精度を確認する

## 7. 参考文献リスト

- opendbc リポジトリ（既出）: https://github.com/commaai/opendbc
- https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/toyota_tss2_adas.dbc
- https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/toyota_adas.dbc
- https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/acura_ilx_2016_nidec.dbc
- https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/vw_mqb.dbc
- https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/vw_mlb.dbc
- https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/tesla_can.dbc
- https://github.com/commaai/opendbc/blob/992f4c6c641f5d0ccb9e2de442d2e2436fbd59ac/opendbc/dbc/mg.dbc
