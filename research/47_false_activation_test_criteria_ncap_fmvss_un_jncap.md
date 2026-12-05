# 47. 誤警報・不要作動の評価基準 — Euro NCAP 2026・FMVSS 127・UN R152・JNCAP の一次確認

- 調査日: 2026-12-05
- 論点: B-42。各評価制度が「不要な警報・介入」を試験・減点する条項と閾値を、条項番号付きで確定できるか。CAN のみ方式の L6（誤警報 KPI）の目標値を外部基準から借りられるか
- 既存調査との関係: 04（Euro NCAP 2026 発表の概要・JNCAP 概要）、10 §7-5（Euro NCAP 誤警報基準は未確認）、15（FMVSS 127 概要・苦情データ）、46（DDAW/ADDW・SD 202 の DMS）は再要約しない。Driver Engagement v1.2 は 46 で既出
- ソース件数: 新規（本文確認）0件／新規（抜粋のみ）約31件（3章の表 33 行から既出の行18を除く。1行に複数URLの行あり）／既出の再掲 4件（7章）
- 確認方法: WebFetch は cdn.euroncap.com・www.mlit.go.jp・ecfr.gov・govinfo.gov・law.cornell.edu 等で名前解決に失敗した（I-01 継続）。全件 WebSearch の検索結果抜粋のみ。本文は 1 件も読んでいない
- 効く層: L5・L6（誤警報 KPI と運用点の外部基準）、L3（R1 の閾値の出典候補）

## 2. エグゼクティブサマリー

- Euro NCAP 2026 の公式プロトコルに、誤警報・不要作動の減点式は見つからなかった。2000 km 実路評価で ADAS の誤警報を「記録」する段階で、スコア化は 2029 年とする報道が複数ある（報道ベース。2026 年から減点とする記事もあり食い違う）。
- 規則側で不要作動を明示的に試験するのは FMVSS 127 S5.3（False activation）と UN R152 Annex 3 Appendix 2（False reaction）である。両者とも「無害な物体・停止車両2台の間の通過」が典型シナリオである（抜粋）。
- 判定の形が異なる。FMVSS 127 は手動ブレーキに加える追加減速度（NPRM では 0.25 g 超が不可）、R152 は警報・制動開始がないことのバイナリである（いずれも抜粋。最終値は未確認）。
- IIHS・NHTSA NCAP の FCW 評価は「脅威時に警報が十分早いか」（IIHS は衝突予測の2.1秒以上前）であり、不要警報の項目は抜粋に出ていない。
- JNCAP（予防安全）の配点に不要作動の項目があるかは未確認。自動車技術会論文（2021）に不要作動シナリオの実験的考察がある（抜粋）。
- 結論【推察】: 誤警報率の目標値は外部基準から借りられない。12 の L6 では、実路 km あたり・時間あたりの警報数という自前 KPI と、規則の2シナリオ（無害物・車両間通過）に相当する非脅威状況の再現を併用する。

## 3. 主要知見

全て検索抜粋のみ。本文は未読。

### 3.1 Euro NCAP 2026

| # | ソース | 組織・年・種別 | 事実（抜粋） | URL |
|---|---|---|---|---|
| 1 | Protocol Safe Driving – Vehicle Assistance v1.2 | Euro NCAP、2026、プロトコル | 実路ルートは 2000 km・3〜5 か国。ASLI は典型走行の 80%以上で表示が必要。版名表記に v1.1.0 と v1.2 の混在あり | https://cdn.euroncap.com/cars/assets/Euro_NCAP_Protocol_Safe_Driving_Vehicle_Assistance_v1_2_b6fb486fa6.pdf |
| 2 | Protocol Assisted Driving – Highway & Interurban v1.2 | Euro NCAP、2026、プロトコル | 「penalty/rewards approach」を採用。DMS の長い注意散漫の警告閾値は 150% を超えて緩和不可 | https://cdn.euroncap.com/cars/assets/Euro_NCAP_Protocol_Assisted_Driving_v1_2_7150e4e41e.pdf |
| 3 | Overall Assessment Protocol v10.1 | Euro NCAP、2026、プロトコル | Safe Driving は Occupant Monitoring 30 点、Driver Engagement 30 点（DMS 25＋一般操作 5）。誤作動の配点は抜粋に出ない | https://cdn.euroncap.com/cars/assets/Euro_NCAP_Protocol_Overall_Assessment_v10_1_7da9b490b2.pdf |
| 4 | AEB C2C Test Protocol v4.3 | Euro NCAP、プロトコル（年未確認） | T FCW・T AEB（作動時刻）の規定。誤作動試験の記述は抜粋に出ない | https://cdn.euroncap.com/cars/assets/euro_ncap_aeb_c2c_test_protocol_v43_1e6ed06def.pdf |
| 5 | Euro NCAP Roadmap 2025 v4 | Euro NCAP（C2C-CC 掲載） | 技術ベースからシナリオベース評価へ。false positive の水準を損なわない趣旨（抜粋は一部文字化け） | https://www.car-2-car.org/fileadmin/documents/Publications/euroncap-roadmap-2025-v4.pdf |
| 6 | Euro NCAP and the New Era of Vehicle Safety Assessment | van Ratingen、Stapp、2024、講演 | 警告は関連場面のみ、介入は誤検知なし、という目標の表明。閾値なし | https://stapp.org/wp-content/uploads/69th-Stapp-Keynote-Presentation-Euro-NCAP.pdf |
| 7 | Euro NCAP Driver Monitoring Framework for 2029 | Palao、DDI 2026、2026-10-20、講演 | DMS の「false positive validation」が 2026 年のタイムラインにある | https://ddi2026.org/wp-content/uploads/2026/10/Keynote-1-Adriano-Palao.pdf |
| 8 | Why Euro NCAP Is Shifting the Rules of ADAS Testing | VBOX Automotive、業界記事 | 誤検知の考え方はまだプロトコルに無く、結論は 2029 年に近い | https://www.vboxautomotive.co.uk/en/why-euro-ncap-is-shifting-the-rules-of-adas-testing-expert-insights-from-wesley-hulshof |
| 9 | We must stop car driver assist tech being big turn-off | Auto Express、報道 | 2000 km 実路で ISA を採点、ADAS の誤警報を記録 | https://www.autoexpress.co.uk/features/370937/we-must-stop-car-driver-assist-tech-being-big-turn-drivers |
| 10 | Euro NCAP will mark down cars whose safety warnings drive you mad | Autonext、報道 | 誤警報の評価は 2029 年開始（約3年のデータ収集後） | https://www.autonext.co/news/euro-ncap-annoying-safety-warnings-2029 |
| 11 | Euro NCAP contradicts itself over the annoying safety systems | Drive.com.au、報道 | 過敏な DMS は減点との発言。警報・介入の滑らかさも評価 | https://www.drive.com.au/news/euro-ncap-declares-war-on-the-annoying-safety-systems-it-demanded/ |

- 既出（再掲）: Driver Engagement v1.2（02・46）、paultan.org 2025-11-28（news 2026-11）、Euro NCAP 2026 発表（04）。
- 食い違い: 実路距離は 2000 km（1・9・10）を採る。誤警報のスコア化は「2026 年から」（二次1件）対「2029 年」（8・10）で、公式本文での確認が必要。
- 【推察】3 の Driver Engagement 仕様（FCW/AEB 作動時刻を注意散漫時に 200 ms 以上早める、抜粋）により、CAN 上の FCW/AEB フラグ時刻はドライバ状態で変わる。警報時刻だけで誤警報を判定する特徴量は影響を受ける。

### 3.2 米国（FMVSS 127・NCAP・IIHS）

| # | ソース | 組織・年・種別 | 事実（抜粋） | URL |
|---|---|---|---|---|
| 12 | 49 CFR 571.127 (eCFR) | 連邦規則、現行 | S5.3 の見出しが「False activation」。steel trench plate の定義あり | https://www.ecfr.gov/current/title-49/subtitle-B/chapter-V/part-571/subpart-B/section-571.127 |
| 13 | 49 CFR 571.127 (LII) | Cornell LII | 同上（S5.3 見出し） | https://www.law.cornell.edu/cfr/text/49/571.127 |
| 14 | AEB 最終規則 89 FR 39686 | NHTSA、2024-05-09 | 不要作動は2シナリオ（steel trench plate、駐車車両2台の間の通過）。手動ブレーキの有無の両方で昼間に試験。完了は停止または通過 | https://www.federalregister.gov/documents/2024/05/09/2024-09054/federal-motor-vehicle-safety-standards-automatic-emergency-braking-systems-for-light-vehicles |
| 15 | AEB NPRM | NHTSA、2023-06-13 | 手動ブレーキに加え 0.25 g 超の制動をしてはならないと提案（最終規則で維持かは未確認） | https://www.federalregister.gov/documents/2023/06/13/2023-11863/federal-motor-vehicle-safety-standards-automatic-emergency-braking-systems-for-light-vehicles |
| 16 | NCAP Final Decision（ADAS） | NHTSA、2024-12-03、89 FR 95916 | ADAS を4種追加、既存の試験・基準を更新、10年ロードマップ。FCW の TTC 数値は抜粋に出ない | https://www.govinfo.gov/content/pkg/FR-2024-12-03/html/2024-27447.htm |
| 17 | NCAP Final Decision Notice（ADAS Roadmap） | NHTSA、2024-11-18 | AEB の false-positive 試験（80 km/h、減速度閾値）を維持。数値詳細は未確認 | https://www.nhtsa.gov/sites/nhtsa.gov/files/2024-11/NCAP-Final-Decision-Notice-Advanced-Driver-Assistance-Systems-Roadmap-11182024-web.pdf |
| 18 | NCAP 更新延期（2025-18285） | NHTSA、2025-09-22 | 2024 年の更新を MY2027 へ1年延期。MY2026 は既存 ADAS 推奨を継続 | 既出（news 2026-11） |
| 19 | FCW NCAP Test Procedure | NHTSA、2013-02-07、手順書 | 停止・減速・低速先行車の3シナリオ。TTC 閾値は抜粋に出ない | https://webarchive.library.unt.edu/web/20161101030520/http://www.safercar.gov/staticfiles/safercar/NCAP/FCW_NCAP_Test_Procedure_2-7-2013.pdf |
| 20 | NCAP 意見募集（2015） | NHTSA | 「FCW Effective TTC」「False Positive Test Scenarios」が論点。実装の有無は未確認 | https://www.nhtsa.gov/node/133776 |
| 21 | IIHS FCP 2.0 test protocol | IIHS、2025（Version II） | 警報は衝突予測の 2.1 秒以上前（報道・解説の抜粋）。配点は速度低減 2/3、警報 1/3 | https://iihs.org/ratings/about-our-tests/front-crash-prevention-vehicle-to-vehicle |
| 22 | FMVSS 127 遵守期限延長案 | NHTSA、2026-11-27、docket NHTSA-2026-2476（91 FR 76683） | 大手の期限を 2029-09-01 から 2031-09-01 へ2年延ばす提案。意見期限 2027-01-26 | 既出の 2026-24140（news）。報道: https://www.repairerdrivennews.com/2026/12/01/nhtsa-pushes-back-new-car-aeb-requirement-by-2-years/ 、https://www.recordinglaw.com/news/nhtsa-aeb-fmvss-127-compliance-delay-proposed/ |
| 23 | The Road Ahead for FMVSS 127 | Nelson Mullins、2026-04、法律事務所解説 | 控訴審の異議は停止中。提案が採択されなければ 2029 年 9 月が維持 | https://www.nelsonmullins.com/insights/blogs/driving-forward-developments-in-transportation-law-and-innovation/all/the-road-ahead-for-fmvss-127-whither-the-automatic-emergency-braking-mandate |

- 【推察】FMVSS 127 の判定は「追加減速度」なので、CAN の縦加速度・要求減速度（PCS ブレーキ要求値があれば）と同じ物理量で再現できる。0.25 g は NPRM 段階の値で、最終値は eCFR 本文で確認する。

### 3.3 UN R152

| # | ソース | 事実（抜粋） | URL |
|---|---|---|---|
| 24 | UN Regulation No. 152 (R152r2、UNECE、2024) | 5.1.6 は、差し迫った衝突の危険がない状況で警報と緊急ブレーキを最小化する設計を要求。Annex 3 Appendix 2「False Reaction scenarios」に、静止車両2台の間の中央通過があり、警報も制動開始もあってはならない（小さな操舵補正のみ可）。数値は未確認 | https://unece.org/sites/default/files/2024-04/R152r2E.pdf |
| 25 | False reaction test is required for UN R152（ATIC-TS、年不明、二次） | 題名のみ。条項の根拠には使えない | https://www.atic-ts.com/false-reaction-test-is-required-for-un-r152-aebs-system/ |

### 3.4 日本（JNCAP・保安基準・ASV）

| # | ソース | 組織・年・種別 | 事実（抜粋） | URL |
|---|---|---|---|---|
| 26 | 乗用車用衝突被害軽減ブレーキの不要作動を評価するためのシナリオに関する実験的考察 | 児島亨・波多野忠、自動車技術会論文集 52(2)、2021 | 取扱説明書等を参考に不要作動の評価シナリオを複数作り実車実験で検証。一般ドライバーの運転行動の結果も反映 | https://tech.jsae.or.jp/paperinfo/ja/content/jt202102.20/ |
| 27 | 自動車アセスメント 交差点（右直）試験の検討資料 | 国土交通省（JARI 作成資料の抜粋、年不明） | 「不要作動の可能性の検討結果」の項があり、右折車が対向車到達前に抜ける加速度（乗用車で約 0.3 G）を基準に場面を示す。対応資料の特定は未確認 | https://www.mlit.go.jp/jidosha/anzen/02assessment/data/r5_1_1_2_2.pdf |
| 28 | ペダル踏み間違い時加速抑制装置 試験方法・配点 | 国土交通省 JNCAP | ターゲットを 0.8〜1.0 m に置きアクセル全開。得点は種別・開始位置・速度変化率（0.3未満／0.3以上1.0未満／1.0以上）で決まる。不要作動の減点は抜粋に出ない。検討段階の資料に基づく部分あり | https://www.mlit.go.jp/jidosha/anzen/02assessment/data/r7_3_2.pdf |
| 29 | 細目告示 第145条の2（車線逸脱警報装置） | 国土交通省 | UN-R130 の規則5・6を採用。対象 M2/N2/M3/N3。誤警報を扱う条項は抜粋に出ない | https://www.mlit.go.jp/jidosha/content/S145-2.pdf |
| 30 | UN-R130 の国交省掲載版 | 国土交通省 | 逸脱速度は警報発出点での車線区分線への直角方向の接近速度 | https://www.mlit.go.jp/jidosha/un/UN_R130.pdf |
| 31 | 細目告示改正の方針（衝突被害軽減制動制御装置） | 国土交通省 | 誤作動防止要件の有無は抜粋から確認できず。アセスメントでは UN-R152-02 適合書類の提供で扱う旨の記述 | https://www.mlit.go.jp/common/000194113.pdf |
| 32 | ASV 推進計画 第5期報告書（付録・本編） | 国土交通省、2016 | 付録に「過信の発生を抑制する設計上の配慮事項」。誤作動の試験基準は抜粋に出ない | https://www.mlit.go.jp/jidosha/anzen/01asv/data/asv5report_appendix.pdf 、https://www.mlit.go.jp/jidosha/anzen/01asv/data/asv5report.pdf |
| 33 | 予防安全性能 試験方法（AEBS・LDWS） | 国土交通省／NASVA | 10〜60 km/h で模擬車両に接近、静止と 20 km/h の2種。LDWS は 60 km/h 基本、警報の時間遅れ 10 ms 以下。不要作動の試験は抜粋に出ない | https://www.mlit.go.jp/jidosha/anzen/02assessment/data/r5_1_1_3.pdf |

- 【推察】JNCAP の配点に不要作動の項目は無い可能性が高いが、本文未読のため断定しない。

## 4. 統合アーキテクチャ（12）への反映点

- L6（誤警報 KPI）【推察】: 外部の減点式は 2029 年以降で未確定のため、/h・PPV・/100 km の自前 KPI を維持する（12 の 2026-11-02 追記と整合）。Euro NCAP の 2000 km 実路評価を参考に、評価単位に「実路 2000 km あたりの警報数」を併記候補とする。
- L6 の再現シナリオ: FMVSS 127 の2シナリオ（路面の無害物の通過、停止車両2台の間の通過）に相当する非脅威状況を、車線内低速走行・渋滞・駐車列横通過として CAN ログから抽出し、警報が出ないことを確認する検証セットとする。
- L3（R1）: FMVSS 127 の判定量（手動ブレーキへの追加減速度、NPRM で 0.25 g）は、CAN の縦加速度・要求減速度と同じ物理量で、警報抑制の閾値の出典候補になる。最終値の確認が条件。
- L1/L2: 警報時刻はドライバ状態で 200 ms 以上動く（Driver Engagement v1.2 抜粋）ので、OEM の FCW/AEB フラグを教師ラベルにする場合は状態依存を特徴量に入れる。

## 5. 課題・ギャップ

- 全 33 件が検索抜粋のみ。S5.3 の最終減速度、S6.x の条項番号、R152 Appendix 2 の数値、NCAP の FCW TTC 閾値、Euro NCAP の penalty 式は未確定。
- Euro NCAP の誤警報スコア化の時期（2026 か 2029 か）が報道間で食い違う。公式本文で未確認。
- JNCAP の不要作動の扱い（配点・試験）は未確認。日本語の Euro NCAP 解説は 0 件。
- 規則の判定は車載 ADAS の作動の有無で、CAN のみ方式の警報には直接適用できない。対応づけは【推察】。

## 6. 次のアクション提案

1. cdn.euroncap.com・ecfr.gov・govinfo.gov・unece.org・www.mlit.go.jp が許可された後、Vehicle Assistance v1.2・Assisted Driving v1.2、571.127 S5.3/S6.x、R152 Annex 3 Appendix 2 を本文で確認し、条項番号と数値を確定する（B-43 として新設）。
2. 非脅威2シナリオ相当の抽出ルール（車速・横距離・相対速度条件）を、公開 CAN データで試作する【推察】。
3. 児島・波多野（2021）の本文でシナリオ一覧を確認し、誤警報の疑似ラベル設計に転用できるか検討する。
4. FMVSS 127 の期限延長案（意見期限 2027-01-26）の最終化を news で追う。

## 7. 参考文献リスト

3 章の表の URL を参照。既出: https://cdn.euroncap.com/cars/assets/Euro_NCAP_Protocol_Safe_Driving_Driver_Engagement_v1_2_ebce03a443.pdf ／ https://paultan.org/2025/11/28/euro-ncap-2026-protocol-targets-annoying-adas-warnings-interventions-physical-buttons-availability/ ／ https://www.federalregister.gov/documents/2025/09/22/2025-18285/new-car-assessment-program-ncap-notice-delay-of-program-updates ／ https://public-inspection.federalregister.gov/2026-24140.pdf
