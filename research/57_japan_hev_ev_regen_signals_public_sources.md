# 57. 日本向け HEV/EV（Honda・三菱・マツダ・トヨタ アクア/ヤリス・日産 e-POWER）の回生・モータトルク信号の公開資料探索

- 調査日: 2026-12-15
- 論点: B-53。52 で未検索だった日本向け HEV/EV について、回生トルク・モータトルクを載せた公開 DBC・解析・技報・特許・診断資料の有無を確定する。「未検索」と「探して見つからず」を区別する。
- 既存調査との関係: 52（全ソース・opendbc 内の Tesla/Ford/Rivian/Leaf/Toyota/GM/Hyundai/Honda/Subaru/Mazda の整理）、51、40、43、56 は扱い済みとして再調査しない。Leaf の dalathegreat/leaf_can_bus_messages・oguchi-rd の Gen2 PID・Aisin 28号は既出で新規に数えない。
- ソース件数: 新規（本文確認）9件／新規（抜粋のみ）約30件（サブエージェント間の重複を除いた概数。URL 別の厳密な集計は未実施）／既出の再掲 3件
- 確認方法: GitHub は raw.githubusercontent.com 経由で本文確認（github.com 通常ページは不可）。それ以外（J-STAGE・メーカー技報・特許・フォーラム）は WebFetch が名前解決不可（I-01）のため WebSearch 抜粋のみ。本文確認9件のうち toyota-can-bus-multitool と howroyd/ELEVATE の2件は既出照合を省いた（要確認）。
- 効く層: L0（信号取得）、L1（回生分離を含む減速度特徴）

## 2. エグゼクティブサマリー

- 対象車種（Honda e:HEV・N-VAN e:・Honda e、アウトランダーPHEV、eKクロスEV、MX-30、アクア・ヤリス HEV、e-POWER）で、回生/モータトルクを定義した公開 DBC は見つからなかった。iDoka の CAN DB リンク集にも掲載がない（本文確認）。
- 唯一の手がかりは三菱アウトランダーPHEV のフォーラム投稿（CAN ID 287 に前後モータ・発電機の要求トルク Nm の式。投稿者は検証中と述べる）で、抜粋のみ・未検証である。
- トヨタ HEV はコミュニティの Mode 21/22 拡張 PID（Gen2 Prius の MG2 トルク、回生ブレーキ実行トルク）と Techstream のデータリスト名（Regenerative Brake Torq、Rqst Regen Brake Torq）が根拠。アクア/Prius c は HV-ECU とモータ制御器の通信が同期シリアルと CAN の混成で、公開 DBC の対象になりにくい（ToyotaSniffer README）。
- OVMS3 の i-MiEV 実装は RPM・ペダル・速度までで、トルク・回生の復号はない。Leaf のみモータトルク（符号付き、係数は推測コメント付き）がコードにある。
- 日本語の技報（マツダ・ホンダ・アイシン・日産）は回生協調制御の概念を述べるが、CAN 信号の記載は抜粋になかった。
- 結論: 日本向け車種では回生トルクを「あれば取る任意チャネル」とする 52 の方針を維持し、欠測時は補正を無効化する設計が妥当である【推察】。

## 3. 主要知見

### 3.1 公開 DBC・コード（本文確認）
1. OVMS3 vehicle_mitsubishi（i-MiEV/C-Zero/iOn）— https://raw.githubusercontent.com/openvehicles/Open-Vehicle-Monitoring-System-3/master/vehicle/OVMS.V3/components/vehicle_mitsubishi/src/vehicle_mitsubishi.cpp — 復号は 0x208 ブレーキペダル、0x210 アクセル、0x215 車速、0x231 ブレーキ SW、0x236 ステア、0x298 モータ温度・RPM、0x373/0x374 電池など。モータトルク・回生トルクの復号はなく、回生はブレーキランプ設定の記述のみ。
2. plaes/i-miev-obd2 README — https://github.com/plaes/i-miev-obd2 — 周期 ID 一覧（10ms: 236/285/288/373、20ms: 119/149/156/200/208/210 ほか）。詳細解説は 208・231・236・412 のみ。【推察】10〜20ms の未解読 ID にパワートレイン信号があるはずだが未解読。
3. OVMS3 vehicle_nissanleaf — https://raw.githubusercontent.com/openvehicles/Open-Vehicle-Monitoring-System-3/master/vehicle/OVMS.V3/components/vehicle_nissanleaf/src/vehicle_nissanleaf.cpp — 0x1DA から符号付きモータトルクを復号（コメントは「guess based on rpm」）。回生電力上限の metric もある。52 の Leaf DBC を補強する別実装。
4. iDoka/awesome-automotive-can-id — https://github.com/iDoka/awesome-automotive-can-id — Honda は Civic 8世代のみ、Mazda は SkyActiv/RX-8 系、Mitsubishi は Lancer と i-MiEV のみ、Toyota は Prius gen2・2010・Yaris・Tacoma、Lexus RX。対象の日本向け HEV/EV 専用 DBC の掲載はない。
5. majbthrd/MazdaCANbus — https://github.com/majbthrd/MazdaCANbus — README は SkyActiv と RX-8 の既知 CAN のみ。MX-30 への言及なし（KCD 本体は未読）。
6. evbuilder/ToyotaSniffer — https://github.com/evbuilder/ToyotaSniffer — Aqua・Prius c の HV-ECU とモータ制御器の通信は同期シリアルと CAN レベルの混成（4信号、200Hz で 120バイト超）。デコード済み DBC はなく、ログは公開予定とある。
7. gerdbremer/Prius-gen2-torque-PIDs — https://github.com/gerdbremer/Prius-gen2-torque-PIDs — Prius NHW20 向け Torque PID（2015年、README のみ確認）。診断 PID であり放送 CAN の DBC ではない。
8. cydia2020/toyota-can-bus-multitool — https://github.com/cydia2020/toyota-can-bus-multitool — 回生・トルクの記述なし（ネガティブ確認）。
9. howroyd/ELEVATE — https://github.com/howroyd/ELEVATE — 紹介のみで DBC なし。

### 3.2 トヨタの診断系（抜粋のみ）
- NHTSA 提出資料 https://static.nhtsa.gov/odi/inv/2022/INRD-PE22008-14158P1.pdf — 2010 Prius の Techstream データリストに Regenerative Brake Torq（Nm）、Rqst Regen Brake Torq、MG2 Trq Exec Val の項目名がある。要求・実績の対が ECU 内に存在する根拠。
- PriusChat https://priuschat.com/posts/3582276 ほか — Gen2 の MG2 トルク（Mode 21、21C3、ヘッダ 07E2）と回生ブレーキ実行トルク（01C3、0〜160 Nm）のコミュニティ PID。Gen4 は Mode 22 になるとの報告。Corolla TS スレッドは別項目の取得例で、トルク PID は確認できず。
- 特許 US 20160325738 系 https://uspto.report/patent/app/20160325738 — ハイブリッド ECU とブレーキ ECU が総目標制動力のため通信し、通信異常時は回生を漸減してブレーキ ECU が補う。

### 3.3 三菱（抜粋のみ）
- https://myoutlanderphev.com/threads/identifying-canbus-parameters.3281 — ID 287 から発電機・前後モータの要求トルク（Nm）を復号する式（オフセット10000、1/10）。投稿者は検証中と述べる。別スレッド（extracting-useful-data-from-your-obdii-port）で前後値の約150ms のずれの報告。
- https://myimiev.com/threads/decyphering-imiev-and-ion-car-can-message-data.763/page-6 — 0x1D4 がトルク指令候補、0x252 に回生電力上限、696 のバイトが回生電流かもしれないとの推測。スプレッドシートは古く対応は不確実と明記。
- Car Watch（回生 B0〜B5 の6段階、https://car.watch.impress.co.jp/docs/special/20140919_666541.html）。【推察】ドライバ設定で回生量が変わるため、信号がない場合の補正要因になる。

### 3.4 マツダ・日産・ホンダ（抜粋のみ）
- マツダ技報 2022 https://origin.wwwmazdacom.mazda.com/globalassets/en/assets/innovation/technology/gihou/2022/files/2022_no012.pdf、2021 https://www.mazda.com/globalassets/ja/assets/innovation/technology/gihou/2021/files/2021_no004.pdf — 回生トルクが変動しても摩擦ブレーキで総制動トルクを一定に保つ協調制御、MX-30 のブレーキ・バイ・ワイヤ協調回生。信号公開の記載は抜粋になし。
- MX-30 の OBD は ABRP 要望チケット https://abrp.upvoty.com/b/obd-requests/mazda-mx30 に、必要コマンドが未取得で Enode 経由とある。部分 PID（22D914）は電池 SOC ブロックで、トルク・回生ではない。
- Honda 技術レビュー https://global.honda/jp/technical-review/PDF/025-1/025-1_47.pdf、https://global.honda/jp/technical-review/papers/10002513/ — 電動サーボブレーキによる回生協調。回生電力46%向上は検索要約のみ。
- 日産: 乗りものニュース https://trafficnews.jp/post/80183 — e-POWER Drive の回生は最大0.15G でフットブレーキとの協調制御は行わない（抜粋）。モーターファン https://motor-fan.jp/article/782453/ — 液圧側が回生側へ分担可能量を問い合わせる。アイシン 26号 https://www.aisin.com/jp/technology/technicalreview/26/pdf/05.pdf — 回生制動力はモータ回転数とバッテリ充電量に依存。Leaf の PID は機種差あり（https://leaf-obd.readthedocs.io/en/latest/pid/index.html）。

### 3.5 特許（抜粋のみ、通信手段が CAN とは限らない）
- Nissan US6813553 https://patents.google.com/patent/US6813553 — 総制動トルク指令を回生指令と油圧指令に配分。
- US7136737 https://patents.google.com/patent/US7136737 — 協調ブレーキコントローラが回生制動トルク指令をモータ側へ送り、許容最大回生制動トルクを共有バッファから読む（出願人は抜粋になし）。
- 他に US8616660、US8738260（出願人不明）、EP1327556B1、WO2013002168A1、JP2006197756A（Nissan）、US6021365（Honda）を抜粋で確認。いずれも CAN と明記した記載は抜粋にない。

## 4. 統合アーキテクチャ（12）への反映点
- L0: 信号カタログに車種別の「回生/モータトルク: 有（単位・符号の確認度）／無／不明」を持たせる。日本向け対象車種は現時点で全て「無または不明」。三菱 PHEV（ID 287）とトヨタ Gen2/Gen4 の診断 PID は要実車検証の候補。
- L1: 回生信号がない車種は、車速・アクセル・ブレーキ圧から減速度を作り、回生レベル設定（B0〜B5 等）と SOC・車速依存を別特徴として扱う【推察】。
- L5/L6: 回生量を推定できない場合は質量・制動余裕の補正を無効化する（52・55 と同じ方針）。診断 PID 前提の特徴は、DLC3・SGW 経由で読める保証がなく（40）、必須入力にしない。

## 5. 課題・ギャップ
- 全体で本文確認は GitHub 9件のみ。技報・特許・フォーラムは抜粋のみ。
- 未検索: Honda HDS・三菱 MUT-III・日産 Consult のデータモニタ項目一覧、整備書解説、J-PlatPat、CiNii、JSAE 予稿集の直接検索、Qiita/Zenn/note の個別検索、iternio/ev-obd-pids の車種別 JSON、CSS Electronics の DBC 一覧。
- 未到達: Google スプレッドシート（Nissan 各車の CAN マップ。抜粋に Regenerative torque command などの名称があるとされるが本文未読、車種不明）、CSS Electronics、ABRP、myoutlanderphev の本文。
- 「見つからず」と言えるのは探した範囲（上記クエリ）のみで、「存在しない」とは言えない。

## 6. 次のアクション提案
1. ホスト許可後（I-01・I-12）に Google スプレッドシートと myoutlanderphev の本文を確認し、ID 287 の式を実ログで検証する。
2. Toyota Mode 22 の Gen4 以降の PID を、aqua/yaris 実車ログで確認する手順を作る（診断要求は読出し専用に限る）。
3. 日産 e-POWER・Honda e:HEV は整備資料のデータモニタ項目名で再検索する（B-58 に追加）。
4. 回生信号欠測時の補正無効化ルールを、12 の L5 設計に明文化する。

## 7. 参考文献リスト
本文 3 の各 URL を参照。サブ論点別の探索クエリ（WebSearch のみ）: 「回生協調ブレーキ 回生トルク CAN」「プリウス OBD2 モータートルク」「マツダ技報 MX-30 回生協調」「Honda e:HEV 電動サーボブレーキ」「Outlander PHEV CAN regen torque」「MX-30 EV CAN DBC」「Nissan e-POWER CAN モータトルク」「Toyota Aqua Yaris MG2 トルク」「Honda/Toyota/Nissan/Mazda/Mitsubishi patent regenerative CAN」ほか。他に参照した既出: oguchi-rd Gen2 PID（51）、leaf_can_bus_messages（52）、Wikipedia OBD-II PIDs（03）。
