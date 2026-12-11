# 53. 乗用車 CAN メッセージの送信周期を示す公開資料の探索

- 調査日: 2026-12-11
- 論点: B-52。ブレーキ圧・要求減速度・TPMS・操舵角・ペダル等の送信周期を示す公開 DBC・公開ログ・文献を探し、信号ごとの周期表を作る。出典の種別（DBC 属性／実測／文献）を区別する。
- 既存調査との関係: 51 §3.2（opendbc 内で `GenMsgCycleTime` を持つのは Ford のみ、Ford ACCDATA 等 20 ms）と 03 のツール一覧は扱い済みとして再調査しない。opendbc 自体は対象外。
- ソース件数: 新規（本文確認）8件／新規（抜粋のみ）12件／既出の再掲 3件
- 確認方法: DBC 6件は raw.githubusercontent.com から curl で取得し、`BA_ "GenMsgCycleTime"` 行と `BO_` 行を grep で直接照合した（本文確認）。Model3CAN.dbc と Sygnal tpms.dbc は WebFetch 要約経由（本文確認だが周期は取れず）。論文・特許・スライドは検索抜粋のみ（arxiv.org・jstage・usenix 等は名前解決不可、ISSUES I-01）。
- 効く層: L0（取得周期の正規化・時間窓設計）

## 2. エグゼクティブサマリー

- 周期を DBC 属性で公開する乗用車系 DBC は、51 の Ford 以外では、Think City（EV）、Jeep WK/WH、Tesla Model 3（talas9 側に別 DBC の報告）等のコミュニティ製と、自動運転シャシ（Pix Moving、Apollo）に限られた。
- ブレーキ圧・操舵角・ペダルを 10 ms で載せる例は Think City（ESP_Command 390、ESP_SASSense 391、PCU_Torque 514）。ABS_Brake_1/2 は 14 ms で異例値である。
- 自動運転シャシ DBC では制御・フィードバックが 20 ms、タイヤ空気圧が 1000 ms（Pix Moving）。TPMS が遅い（秒オーダー）という目安は得られた。
- 旧型 Jeep では車速 50 ms・ブレーキスイッチ 100 ms で、450 ms 等の中途半端な値が多く、設計値でなくログ推定値と見られる【推察】。
- 公開ログの時刻列から ID 別周期を実測した表を載せた論文は、検索抜粋の範囲では見つからなかった。IDS 論文は周期性を前提に検知するが、ID 別 ms の表は抜粋に出ない。
- メーカー技報（トヨタ・ホンダ・デンソー・アドヴィックス）で ESC/ステア/ACC の周期 ms を明記したものは見つからなかった。日本語の公開 DBC・周期資料も見つからなかった。
- 結論: 量産乗用車の公式な信号別周期の公開は極めて乏しい。L0 は周期を実測で信号ごとに記録する前提を維持し、公開値は桁の目安にとどめる。

## 3. 主要知見

### 3.1 周期の表（事実。出典は DBC の `BA_ "GenMsgCycleTime"` 属性。実測ではない）

| 車両／DBC | メッセージ（ID） | 内容 | 周期 | 性格 |
|---|---|---|---|---|
| Think City EV | ESP_Command (390) | ブレーキ圧を含む | 10 ms | コミュニティ DBC |
| 同 | ESP_SASSense (391) | 操舵角 | 10 ms | 同 |
| 同 | ESP_Wheel (392) | 車輪速 | 10 ms | 同 |
| 同 | PCU_Torque (514) | アクセルペダル位置 | 10 ms | 同 |
| 同 | ABS_Brake_1 (528)・ABS_Brake_2 (1200) | ABS 系 | 14 ms | 同（異例値） |
| 同 | PCU_Information_2 (613)・_0 (611) | 車速表示・車速 | 100 ms・500 ms | 同 |
| Jeep WK/WH | EngineSpeed_VehSpeed (2) | 車速 | 50 ms | コミュニティ DBC |
| 同 | Pedals_Boost_Brake (704) | ブレーキスイッチ等 | 100 ms | 同 |
| 同 | Engine_Oil_Coolant_Pedal (44) | アクセル | 500 ms | 同 |
| Pix Moving シャシ | BrakeStaFb (1329)・BrakeCtrl (305) | ブレーキ踏力FB・要求 | 20 ms | 自動運転シャシ仕様 |
| 同 | SteerStaFb (1330)・DriveStaFb (1328) | 操舵角FB・車速等 | 20 ms | 同 |
| 同 | ChassisWheelTirePressFb (1344) | タイヤ空気圧 | 1000 ms | 同 |
| Apollo デモ | Brake_Command (257)・Brake_Report (1281)・WheelSpeed_Report (1286) | ブレーキ要求・報告・車輪速 | 20 ms | デモ DBC |
| Bosch dse.network | PedalStatus (500)・BrakeStatus (501) | サンプル | 10 ms | シミュレーション用 |
| Jaecoo J7 2026 | ESP_BRAKE (304)・EPS_STEERING (288)・ACC_CONTROL (512)・ACC_COMMAND (672) | | 20・10・20・10 ms | **PLACEHOLDER（ファイル内コメント）で根拠に使えない** |

補足（事実）:
- Sygnal の Kia Niro `tpms.dbc` は BO_ 914 TPMS を持つが周期属性は無く、`BA_DEF_DEF_` の既定値 0 のみ（WebFetch 要約）。
- Tesla Model 3 の Kuksa DBC（322 KB）は先頭約 30 万字に周期属性が見つからず、末尾 約 2.2 万字は未読。ESP_status(0x145)、IBST_status(0x39D)、VCSEC_TPMSData(0x219) 等のメッセージの存在のみ確認した。
- Bosch ABS M4（モータースポーツ用）の付録でヨーレート・横加速度・前後加速度・車輪速が 10 ms（既出・51 側、manualslib）。

### 3.2 公開ログ・IDS 論文（全て抜粋のみ）

- [E1] Time-Based CAN Intrusion Detection Benchmark（2021、arXiv 2101.05781）: ROAD の実車データでメッセージ間時間の検知器を評価。ID 別周期値は抜粋に出ない。
- [E2] Pollicino ら, timing-based anomaly detectors の再現性研究（ACM TCPS 2024、arXiv 2307.04561）: 8 検知器を 2 データセットで比較。周期 ms は抜粋に出ない。
- [E3] Gay・松本, A Study of Message Arrival Timestamps on CAN（自動車技術会英文誌 13(1), 2022）: 周期メッセージの到着時刻の標準偏差は送信 ECU 固有でなくネットワーク状態を反映すると結論。
- [E4] Gay・松本, CAN Message Timestamp Fluctuations（同誌 15(1), 2024）: 揺らぎモデルを実車に適用しクロックスキュー推定精度が向上。
- [E5] SAE 11-01-01-0003（2018）: 受信周期の密度推定による IDS。実キャプチャで比較。
- [E6] Cho & Shin, CIDS（USENIX Security 2016）: 周期メッセージ間隔から ECU を指紋化。プロトタイプで ECU 間スキュー差 13.4 ppm と 27.2 ppm。
- [E7] Olufowobi ら, 周期推定の WIP 論文（2018）: CAN ログから周期をアルゴリズムで推定。
- [E8] IPSJ ARC19235003（名古屋大・AutoNetworks Technologies）: 受信タイミング揺らぎが制御安定性に影響するという問題意識。年は未確認。

### 3.3 文献・特許・講演（全て抜粋のみ）

- [L1] Davis ら, CAN schedulability analysis（2007）: BMW 7 Series 要件表で、シャシは 180 メッセージ・周期 10 ms〜1 s、パワトレは 10 ms〜10 s。個別メッセージの周期は無い。
- [L2] 講演スライド「CAN in Automotive Applications」: エンジン制御メッセージに 10 ms と 100 ms、変速機 50 ms。年代不明で古い例。
- [L3] US 9209942、[L4] JP7138083B2: 周期が CAN-ID／メッセージ種別ごとの設計属性であることの裏付けのみ。数値なし。

## 4. 統合アーキテクチャ（12）への反映点

- L0: 信号メタデータに「周期（実測）」「周期の出典種別（DBC 属性／実測／不明）」を持たせる。公開値は 10〜20 ms（操舵・ブレーキ・ペダル）、50〜100 ms（車速・スイッチ）、1000 ms（TPMS）の 3 段階の桁の目安に使う【推察】。
- L0: 到着間隔の揺らぎは送信 ECU 固有でなくバス状況を反映する（E3）。周期の特徴量化ではバス負荷を共変量にすべきである【推察】。
- L1: 時間窓は公称周期でなく実測周期で正規化する。14 ms のような異例周期があり得る。

## 5. 課題・ギャップ

- 量産乗用車（特にトヨタ・ホンダ等）のブレーキ圧・要求減速度・TPMS の周期は、公式にも実測表としても未発見。
- 公開 DBC の周期はログ推定値の可能性が高く、設計値の裏付けにならない【推察】。
- 全ての論文系ソースは本文未確認（I-01）。ROAD・HCRL の CSV から自前で周期を実測する案は未実施。
- Tesla Model 3 Kuksa DBC の末尾、talas9/tesla-can-signal-db、ADAS-CAN.dbc（redzonedevelop）、MK60E5 の ABS DBC は未取得。

## 6. 次のアクション提案

1. ROAD・HCRL 等の公開ログ CSV を取得できる環境で、ID 別周期とジッタを自前実測する。
2. talas9/tesla-can-signal-db の Tesla DBC 周期属性を本文確認する。
3. arxiv.org・jstage・csselectronics.com を許可し、E1〜E4 の本文と CSS Electronics 解説を確認する（I-01）。
4. 周期メタデータ（実測周期・出典種別）の L0 スキーマを 12 に反映する。

## 7. 参考文献リスト

### 7.1 新規（本文確認）
- https://github.com/latonita/jeep-canbus （jeep-wk-wh-crd.dbc: https://raw.githubusercontent.com/latonita/jeep-canbus/master/jeep-wk-wh-crd.dbc ）
- https://raw.githubusercontent.com/pixmoving-moveit/vehicle_ros_driver_generator/main/config/pixmoving.dbc
- https://raw.githubusercontent.com/ApolloAuto/apollo/master/modules/tools/gen_vehicle_protocol/apollo_demo.dbc
- https://raw.githubusercontent.com/dalathegreat/EV-CANlogs/main/Think%20City/ThinkCity_modified6.dbc
- https://raw.githubusercontent.com/Dyotson/Jaecoo-J7-2026-1.6T-Openpilot/main/dbc/jaecoo_j7_2026.dbc
- https://raw.githubusercontent.com/boschglobal/dse.network/main/dse/network/examples/brake-by-wire/network/brake/brake.dbc
- https://raw.githubusercontent.com/eclipse-kuksa/kuksa-can-provider/main/Model3CAN.dbc （周期属性は読めた範囲に無し）
- https://raw.githubusercontent.com/polymathrobotics/sygnal/main/sygnal_dbc/cb_niro_dcan/tpms.dbc （周期属性なし）

### 7.2 新規（抜粋のみ）
- https://arxiv.org/abs/2101.05781
- https://arxiv.org/abs/2307.04561
- https://www.jstage.jst.go.jp/article/jsaeijae/13/1/13_20224077/_article
- https://www.jstage.jst.go.jp/article/jsaeijae/15/1/15_20244098/_article
- https://saemobilus.sae.org/content/11-01-01-0003
- https://www.usenix.org/conference/usenixsecurity16/technical-sessions/presentation/cho
- https://dipupo.github.io/pdf/olufowobi_work--progress_2018.pdf
- https://ipsj.ixsq.nii.ac.jp/record/195083/files/IPSJ-ARC19235003.pdf
- https://www.cse.chalmers.se/edu/course.2014/EDA421/Documents/Literature/Davis07.pdf
- https://www.slideshare.net/slideshow/can-in-automotive-applications-a-look-forward/12151253
- https://patents.google.com/patent/US9209942
- https://patents.google.com/patent/JP7138083B2/ja

### 7.3 既出の再掲
- https://www.engr.colostate.edu/~jdaily/tucrrc/ToyotaCAN.html （52。ステア 0x025・車輪速は 0.01 s だがロガー 100 Hz 固定の可能性）
- https://www.manualslib.com/manual/1384517/Bosch-Abs-M4.html?page=40 （51）
- https://csselectronics.com/pages/j1939-pgn-list （24, 39）

探したが見つからなかった点: 日本語の公開 DBC・周期資料、ホンダ・デンソー・アドヴィックス技報の周期明記（クエリ例:「車載LAN CAN 送信周期 10ms 20ms ブレーキ ステアリング 技報」、"CAN message cycle time brake ESC 10 ms"）。
