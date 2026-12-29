# 71 CAN信号の完全性（入力健全性）: E2E・欠落・遅延・無効値の受信側判定（B-73）

- 調査日: 2026-12-30
- 論点: 受信専用（CANを読むだけ）の推論側が、信号の欠落・凍結・遅延・無効値をどう検知し、劣化動作に繋げるか
- 既存調査との関係: 53（CAN周期の公称値）、54（周期実測）、39（J1939 AEBS）、40（OBD可視性）、51〜52（DBCの信号内容）、13（Autoware診断グラフ概要）は扱い済みとして除外した。本稿は「受信側の有効/無効判定」に絞る。
- ソース件数: 新規（本文確認）4件／新規（抜粋のみ）22件／既出の再掲 3件。WebFetch は raw.githubusercontent.com のみ到達でき、他は名前解決失敗（ISSUES I-01・I-27）。本文確認の4件も WebFetch の要約経由で、コード原文の逐語確認ではない。
- 効く層: L0（入力・物理量化）、L1（入力健全性ゲート）、L5（劣化動作）、L6（ログ品質）

## 2. エグゼクティブサマリー

- 受信側の有効判定は4層に分けられる。(a) フレーム層（checksum・counter・鮮度）、(b) 信号層（予約値・Unavail/Fltビット）、(c) システム状態層（ACC_FAULTED 等）、(d) 性能限界層（SOTIF）。
- openpilot の opendbc は (a) を実装している。周期の10倍で stale、カウンタ不一致が連続5回で無効、can_valid は連続5評価で False（S1、本文）。panda 側は1秒超の遅れで制御を止める（S2、本文）。
- AUTOSAR E2E の判定結果（OK/REPEATED/WRONGSEQUENCE/NONEWDATA/WRONGCRC）は ECU 内部のもので、バスには出ない。受信専用側から見えるのはカウンタ・CRCフィールドと周期だけである（S9〜S16、抜粋）。
- 値そのものの無効値は規格が統一しておらず、J1939 は 0xFE/0xFF 予約、乗用車は信号別の Unavail/Flt ビットや状態列挙に依存する（S3〜S4、S17、S18）。
- 欠測の学習側対処（マスク＋最終更新からの経過時間、センサ張り付きの入力ドロップアウト）は文献があるが、乗用車CAN×事故予兆での評価は見つからなかった（S19〜S22）。
- ロガー・ドングルのタイムスタンプ精度の実測報告は見つからなかった。ベンダ資料の定性的記述のみ（S23〜S25）。

## 3. 主要知見

### 3.1 フレーム層（実装）
- **S1 opendbc/can/parser.py**（comma.ai、master、実装コード、本文（要約経由））https://raw.githubusercontent.com/commaai/opendbc/master/opendbc/can/parser.py
  - 事実: can_valid は `can_invalid_cnt < 5 and counters_valid`。カウンタ期待値は (prev+1)%(max+1)、不一致で counter_fail 加算（上限5）、一致で減算。counter_fail≥5 で無効。checksum 不一致のフレームは破棄される。メッセージが valid でない条件は、周期指定ありなら10周期超、未指定なら1Hz扱いで10秒。
  - 示唆: 【推察】L1 ゲートの初期パラメータ（10周期・連続5回）の参考値になる。乗用車の PCS/AEB 信号への適合は未検証。
- **S2 opendbc/safety/safety.h**（同、本文（要約経由））https://raw.githubusercontent.com/commaai/opendbc/master/opendbc/safety/safety.h
  - 事実: checksum・counter・quality flag を検証。最終受信から1秒超で lagging とし、無効があれば制御を止める。対象は10Hz以上を想定（コメント）。
  - 示唆: 【推察】認識側（10周期）と安全側（1秒）で粒度が違う。警告専用機能は安全側ほど厳しくせず、段階的に劣化させる設計が取れる。
- **S3 toyota/carstate.py**（同、本文（要約経由））https://raw.githubusercontent.com/commaai/opendbc/master/opendbc/car/toyota/carstate.py
  - 事実: WHEEL_SPEED_*_FAULT で vehicleSensorsInvalid、EPS_STATUS.LKA_STATE の一時/恒久故障コード、PCM_CRUISE_2.ACC_FAULTED、PCS_HUD.FCW/PRECOLLISION_ACTIVE を stockFcw/stockAeb へ。LKA_STATE の 0 は初期化中にも出るとのコメント。
  - 示唆: 【推察】警報フラグ自体に「値はあるが信頼できない」状態（初期化中）がありうる。L1 に起動後の猶予を持たせる。
- **S4 hyundai/carstate.py**（同、本文（要約経由））https://raw.githubusercontent.com/commaai/opendbc/master/opendbc/car/hyundai/carstate.py
  - 事実: MDPS12 の CF_Mdps_ToiUnavail/ToiFlt、MDPS_LkaFailSta 等の明示的な Unavail/Flt ビットを使う。取得範囲に SCC の距離無効値センチネルは無かった（別ファイルは未確認）。
  - 示唆: 無効値の調査は値域より先に付随ビットを探す。
- S5 opendbc README（構成確認のみ。本文）https://raw.githubusercontent.com/commaai/opendbc/master/README.md — counter/valid の記述は無く、価値は低い。件数には数えない。

### 3.2 E2E 保護（受信側から見える範囲）
すべて抜粋のみ。AUTOSAR 原文は取得できていない。
- **S6 AUTOSAR PRS E2EProtocol R24-11**（AUTOSAR、2024、仕様）https://autosar.org/fileadmin/standards/R24-11/FO/AUTOSAR_FO_PRS_E2EProtocol.pdf — 通信故障を repetition・loss・delay 等に分け、各プロファイルに Counter・Data ID・CRC・Timeout の節がある（目次）。示唆: 【推察】遅延はカウンタ検査と別に周期タイムアウトで持つ。
- **S7 同 R22-11（旧版）**https://www.autosar.org/fileadmin/standards/R22-11/FO/AUTOSAR_PRS_E2EProtocol.pdf — Check は CRC→Data ID nibble→カウンタの順。Sequence Counter は増分を、Alive Counter は変化のみを見る（要約）。
- **S8 AUTOSAR SWS E2ELibrary R4.2.2**（AUTOSAR、仕様）https://www.autosar.org/fileadmin/standards/R4.2.2/CP/AUTOSAR_SWS_E2ELibrary.pdf — R4.2.2 で E2E_P_NONEWDATA 追加、Profile 4/5/6 と状態機械は R4.2.1 で導入（履歴）。
- **S9 NVIDIA DriveOS E2EP04.h**（NVIDIA、7.2.5、実装ドキュメント）https://developer.nvidia.com/docs/drive/drive-os/7.2.5/public/drive-os-linux-sdk-api-ref-ea/E2EP04_8h_source.html — ステータスに OK/OKSOMELOST/NONEWDATA/WRONGSEQUENCE/REPEATED。MaxDeltaCounter は連続2受信間の許容差。
- **S10 SAE 2011-01-0999 E2E CRC の故障検出能力**（SAE、論文、2011と推定）https://saemobilus.sae.org/downloads/papers/2011-01-0999/Full%20Text%20PDF — Profile 1/2 の検出能力は仕様だけでは情報が限られるとの指摘。
- **S11 CNR IRIS freshness counter 論文**（著者・年不明）https://iris.cnr.it/retrieve/35bb1128-c5e4-4912-9a97-f7c1722f78ac/prod_474038-doc_193294.pdf — カウンタ方式で重複・欠落・挿入・順序違い・阻害を検出できる。Profile 1 は4bitカウンタ・8bit CRC。
- **S12 US 11526458**（特許）https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11526458 — 4bitカウンタが14→0で15を飛ばす記述。Profile 1C は両カウンタが同一。
- **S13 Ducal Blog: CAN Message E2E**（個人、2024）https://lexma1412.github.io/2024/06/06/CANMessage_E2E.html — カウンタ不変＝凍結または重複、非連続増分＝タイミング異常。個人ブログのため裏取り要。
- **S14 US 12108254**（特許）https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12108254 — alive counter の固定・過速周回を信号群異常と判定。
- 【推察】受信専用側の判定は、凍結（カウンタ不変の連続）、欠落（増分>1）、遅延（周期タイムアウト）の3つに限られ、CRC・Data ID は信号定義が非公開だと検証できない。周回範囲（0–14か0–15）はメッセージ別に推定が要る。

### 3.3 信号層・システム状態層・規制
- **S15 J1939 の 0xFE/0xFF（二次）**: Scania FMS 仕様は既出（39）。補助 https://www.csselectronics.com/pages/j1939-explained-simple-intro-tutorial （抜粋のみ）。1バイトで 0xFF=not available、0xFE=error。2ビットは 11=NA、10=error。FB〜FD の意味は未確認。
- **S16 UN R152（M1/N1 AEBS）**（UNECE、2022改正案）https://www.marklines.com/statics/unece/pdf_202207/R152r1am2e.pdf （抜粋のみ）— Self-Check（作動中の継続故障検査）の定義。非電気的故障（センサのブラインド等）でも警報灯を要求する改正案。
- **S17 EU 347/2012（商用車 AEBS）**（欧州委員会、2012）https://www.legislation.gov.uk/eur/2012/347/data.html （抜粋のみ）— 故障時は黄色常時点灯の警報。
- **S18 UN R79 Rev.3 Am.2**（UNECE）https://www.marklines.com/statics/unece/pdf_201901/R079r3am2e.pdf （抜粋のみ）— 5.1.6.2.7 に故障の光学警報。手動無効化時は表示を抑制できる。
- **S19 ISO 21448:2022 プレビュー**（ISO）https://webstore.ansi.org/preview-pages/ISO/preview_ISO+21448-2022.pdf （抜粋のみ）— 仕様不備と性能限界を区別。
- 【推察】故障フラグが立たない性能限界（レーダ距離の劣化）は SNA・故障ビットでは拾えない。物理整合性（先行車距離の連続性、距離微分と相対速度の一致）との併用が要る。警告灯信号がCANに出るかは車種依存で未確認。

### 3.4 欠測・遅延への学習側対処とログ品質（抜粋のみ）
- **S20 GRU-D**（Che ら、2016/2018）https://arxiv.org/abs/1606.01865 — 欠測マスクと最終観測からの経過時間を入力し、減衰項で反映。臨床データで評価。【推察】可用性マスク＋age の入力設計の根拠。CANでは欠測の意味が逆になりうる。
- **S21 arXiv 1804.05544**（Bosch、2018、タイトルは抜粋で未取得）https://ar5iv.arxiv.org/html/1804.05544 — 入力ドロップアウトでセンサ故障（0張り付き）に備える。内容との対応は未確認。
- **S22 Ghatak（ACSAC ICSS 2023/学位論文）**https://mountainscholar.org/items/8e4caa89-a412-47e8-ac6e-cc4539906a6d/full — J1939 実車データで欠損センサ値をML予測。【推察】ECU間冗長性による再構成は劣化動作の候補。
- **S23 Ripper ら（2025）**https://arxiv.org/abs/2509.12375 — CANデータへの拡散モデル補完（学習データ修復）。推論時の低遅延判定への適合は不明。
- **S24 Luckinger・Sauter（TU Wien、2022）**https://repositum.tuwien.at/handle/20.500.12708/144285 — ソフトウェアのみのCANタイムスタンプで50 µs より良い精度との報告。論文との対応は未確認。
- **S25 PEAK-System ケーススタディ**https://www.peak-system.com/know-how/case-studies/multi-channel-logging-for-eol-test/ — PCベースロガーはCAN FDで欠落・非決定的タイムスタンプが起こりうる（ベンダ資料）。
- **S26 CSS Electronics CAN FD ロガー**https://www.csselectronics.com/pages/can-fd-data-logger — 欠落ゼロ・50 µs RTC をうたう（ベンダ主張、実測ではない）。
- **S27 MONOist 車載ネットワークのエラー処理**（2008頃と推定）https://monoist.itmedia.co.jp/mn/spv/0808/07/news129_2.html — 日本語。エラー時も動作維持が必要との趣旨のみ。寄与は限定的。
- 既出の再掲: Gay & Matsumoto 2022・2024（jstage、53 参照。タイムスタンプ揺らぎはバス状態を反映）、Scania FMS 仕様（39）。

## 4. 統合アーキテクチャ（12）への反映点
- L0/L1: 信号ごとに4つの可用性指標（鮮度＝周期の10倍、カウンタ連続異常、予約値/Unavail/Fltビット、状態列挙の故障値）を持ち、連続N回のデバウンスで無効化する。N=5・10周期は openpilot の値で、初期値として使い、自前ログで調整する【推察】。
- L1: 起動直後の初期化中（0値）を猶予して扱う。
- L3: 学習時にフォールト注入（凍結・0張り付き・欠落）を行い、入力に可用性マスクと最終更新からの経過時間を加える【推察】。
- L5: 無効化した信号に依存する警報を段階的に落とす（opendbc の安全側1秒との差を設計に使う）。
- L6: ログに受信時刻・カウンタ・欠落数・エラーフレーム有無を残し、タイムスタンプ品質を評価に反映する。

## 5. 課題・ギャップ
- AUTOSAR E2E・J1939-71・R152/R79 現行版の条文は未読（I-01・I-27）。
- 市販ドングルのタイムスタンプ精度、CAN FD のバス負荷と欠落率の実測は未発見。
- 乗用車CANの欠測×事故予兆の研究、日本語の一次資料（JASPAR 等）は未発見。
- opendbc の DBC 内の無効値定義（VAL_ の Invalid/SNA）は未調査。raw.githubusercontent.com は到達可能だった。

## 6. 次のアクション提案
1. opendbc の DBC から Invalid/SNA/Unavail 系の VAL_ を機械抽出し、車種別の無効値表を作る（B-74）。
2. 公開CANログでカウンタ付きメッセージの欠落・凍結の発生頻度を自前集計する（B-56 と連携）。
3. I-01 解消後、AUTOSAR E2E 状態定義・J1939-71 を本文確認する。
4. 可用性マスク入力のアブレーションを公開データで設計する。

## 7. 参考文献リスト
本文中の URL（S1〜S27）を参照。
