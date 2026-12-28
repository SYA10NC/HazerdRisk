# 70. 割込み（cut-in）・先行車ターゲット切替とCANのみの予兆

- 調査日: 2026-12-29
- 論点: B-72。隣接車線からの割込みで自車CANに現れる量（先行車距離の不連続、ACCターゲット切替、ブレーキ反応）と、割込みの危険度・反応時間の数値
- 既存調査との関係: 先行車信号の車種別表（16）、渋滞末尾（69）、代理指標（05・08）、FCW誤警報（15・47）は扱い済みとして除外した。
- ソース件数: 新規（本文確認）0件／新規（抜粋のみ）26件／既出の再掲 1件（EUR-Lex 2021/389）。WebFetch は全ホストで名前解決に失敗（ISSUES I-01）したため、全て検索抜粋のみ。著者・年が抜粋に無いものは「不明」と書く。

## 2. エグゼクティブサマリー

- 割込み時の反応時間・ブレーキ強度・発生頻度の数値は、今回の検索では得られなかった（探したクエリは §5）。
- 試験条件は得られた。Euro NCAP 系は TTC 0.0／1.5 s 等、NHTSA ESV 論文は割込み開始 TTC 4 s・完了後2 s の設定（いずれも抜粋）。
- SHRP2 の割込みニアクラッシュ38件の分析があり、割込み時のブレーキ強度は追突ほど研究されていないとされる（抜粋）。
- CANのみで割込みを予測する査読論文は未発見。特許（US 12703356）にバス上のターゲット信号の時系列から予測する構想がある。性能数値は抜粋に無い。
- センシング遅延が危険を増やすという報告（arXiv 2411.13456）があり、遅延 0.3 s の例で衝突が示される（論文内の例）。
- 【推察】CANのみで取れる手がかりは、先行車距離の不連続とターゲット切替の瞬間が中心。ターゲット側の横位置がCANに無い車両では、割込み完了前の予兆はほぼ取れない。

## 3. 主要知見

### 3.1 試験条件・規格（全て抜粋のみ）
- S1 NHTSA ESV 27 論文（27ESV-000329、著者・年不明）。割込み開始 TTC 4 s、完了後に衝突まで 2 s。https://www-nrd.nhtsa.dot.gov/pdf/ESV/Proceedings/27/27ESV-000329.pdf 【推察】完了後の余裕が短く、新ターゲット確定後の制動時間は短い。
- S2 NHTSA ESV 26 論文（26ESV-000078、著者・年不明）。回避行動を誘発するため割込み距離を 7.5 m から 3 m に短縮。https://www-esv.nhtsa.dot.gov/Proceedings/26/26ESV-000078.pdf
- S3 Euro NCAP Assisted Driving v1.0。ACC は AEB 試験の拡張で試験、高速道路支援では cut-in/cut-out が難所。https://euroncap.com/media/85831/euro-ncap-protocol-assisted-driving-v10.pdf
- S4 Euro NCAP Safe Driving Vehicle Assistance v1.0。https://euroncap.com/media/85818/euro-ncap-protocol-safe-driving-vehicle-assistance-v10.pdf
- S5 同 v1.1（2025）。ACC 作動の定義は、フィルタ後加速度が −1.5 m/s² を下回る最初の点。https://www.euroncap.com/media/91705/euro-ncap-protocol-safe-driving-vehicle-assistance-v11.pdf
- S6 Euro NCAP CA 004 v1.5。採点コードに CCRcut-in（ACC のみで試験）。https://cdn.euroncap.com/cars/assets/CA_004_Data_Acquisition_and_Assessment_Criteria_Calculation_v1_5_a549f25071.pdf
- S7 Humanetics による Euro NCAP シナリオ概要（2020）。cut-in は TTC 0.00 s と 1.50 s。https://www.humaneticsgroup.com/sites/default/files/2020-10/euro-ncap-scenario-overview.pdf
- S8 Euro NCAP「2018 Automated Driving Tests」ページ。https://www.euroncap.com/33613 。なお 2018 年頃の設定として TTC −1.5 s（自車50・対象10 km/h）、TTC 0.5 s（130・80 km/h）の記述が検索要約にあったが、出典ページへの紐付けができていない（要再確認）。
- S9 UN R157 改正（2023、marklines 転載）。基準ドライバモデルは THW・TTC・位置を使う。https://www.marklines.com/statics/unece/pdf_202311/R157am4e.pdf
- S10 arXiv 2409.01117v2（2024、著者不明）。R157 は cut-in・cut-out・先行車減速の3種で、結果はパラメータ化に依存。https://arxiv.org/html/2409.01117v2
- S11 NHTSA DOT HS 809 447。運転シミュレータの最終ブレーキは実車より急で余裕大（割込みではなく最終ブレーキの研究）。https://www.nhtsa.gov/sites/nhtsa.gov/files/documents/dot_hs_809_447.pdf 【推察】シミュレータ由来の反応時間は保守的に出うる。
- 既出（再掲）: EUR-Lex 2021/389 https://eur-lex.europa.eu/eli/reg/2021/389/oj/eng

### 3.2 実データ・学術（全て抜粋のみ）
- S12 arXiv 2406.09493（SHRP2 の割込みニアクラッシュ38件、著者・年は不明/2024頃）。ブレーキ強度は追突ほど研究されていない。あるモデルは人より遅く制動し3件で衝突。https://arxiv.org/pdf/2406.09493
- S13 arXiv 2402.08289（highD の cut-in と他の車線変更の比較、2024）。ギャップ規則で cut-in をラベル、2つの時点で有意差（数値は抜粋に無し）。https://www.arxiv.org/pdf/2402.08289
- S14 highD データセット論文 arXiv 1810.05642（2018）。5,600 の車線変更から右側からの cut-in 850 件を抽出（抜粋）。【推察】約15%だが定義依存。https://arxiv.org/pdf/1810.05642
- S15 ConScenD arXiv 2103.09772（2021）。highD から R157 に沿って340超のシナリオ。開始時の距離・THW の分布を図示。https://arxiv.org/abs/2103.09772
- S16 arXiv 2411.13456「Why Anticipatory Sensing Matters in Commercial ACC under Cut-In」（2024）。遅延 0.3 s の例で約5 s に衝突、0.6 s の先読み項で回避（論文内の例で実測遅延ではない）。https://arxiv.org/pdf/2411.13456
- S17 arXiv 2409.16942（ACC の cut-in、年不明）。2 s の予測ホライズンで攻撃的な cut-in でも安全確保と報告。https://www.arxiv.org/pdf/2409.16942
- S18 arXiv 2503.12637（高リスク場面の認知・意思決定、シミュレータ）。急な割込みで、ステアより直接ブレーキを選ぶ傾向。高速では約10%がステア。https://arxiv.org/pdf/2503.12637 【推察】回避はまずブレーキとしてCANに出やすい。

### 3.3 特許・日本語（全て抜粋のみ）
- S19 US 12703356 cut-in/車線変更予測。CAN/FlexRay 上のレーダ・カメラ・融合データの時間変化パターンと相関で予測。性能数値なし。https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12703356
- S20 US 11769413 Cut in maneuver alert ほか。自車ヨーレート・ステア・横オフセットで経路予測とターゲット選択、低速ではヨーレートが不正確。https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11769413 【推察】自車ヨー等は先行車選択の誤りの説明変数で、割込み自体の予兆ではない。
- S21 澤田ほか 2008 IATSS Review 33(4)。衝突被害軽減ブレーキの作動タイミングを TTC で規定。割込み特化ではない。https://www.iatss.or.jp/entry_img/33-4-06.pdf
- S22 ベストカー ACC 記事。割込み時の挙動はメーカー・車種で異なる。https://bestcarweb.jp/feature/column/758037?prd=2
- S23 くるまのニュース。隣車線からの割込みで ACC がブレーキ作動する例が多い。https://kuruma-news.jp/post/883932/2
- S24 Honda フリード取扱説明書（2025）。車線変更や急な加減速が多い状況では ACC を使わない注意。https://www.honda.co.jp/ownersmanual/webom/jpn/freed/2025/details/323456789003674.html
- S25 東大 山下研 合流部の論文（年不明）。割込み位置の推定が目的。https://www.robot.t.u-tokyo.ac.jp/~yamashita/paper/E/E384Final.pdf 外部センサ前提の可能性が高い。
- S26 JAF Mate（2026-12-05）。車間が十分でも隣車線からの割込みで余裕はほぼ無くなる、道交法26条の2。定性的記述のみ。https://jafmate.jp/safety/kantei_20261205.html
- S27 国総研 論文 R6（2024）。ニアミス検出指標。車両間の割込み値は無し。https://www.nilim.go.jp/lab/geg/ronbunzenbun/R6/2024_4.pdf

## 4. 統合アーキテクチャ（12）への反映点
- L0/L1: 先行車距離の不連続（Δd が車速に対して物理的にありえない跳び）と、ターゲットID・フラグ切替を「割込みイベント」特徴として定義する候補【推察】。信号があるのは車種依存（16）。
- L3: 割込み後は THW が突然縮むため、既存の TTC 系指標を割込み直後は別扱いにする（直前のTHWを引き継がない）【推察】。
- L5/L6: 割込み直後の ACC 減速・FCW は妥当作動と不要作動の境界になるため、誤警報KPIでは割込みイベントを層別する【推察】。
- 試験条件（TTC 0〜1.5 s、完了後2 s 等）は L6 のシナリオ再現の入力に使える。

## 5. 課題・ギャップ
- 割込み時のブレーキ反応時間、THW/TTC の実測分布、発生頻度（/km）は未取得。検索: "cut-in events highD ... TTC deceleration"、"SHRP2 cut-in near-crash braking reaction time"、"割り込み 発生頻度 JARI 高速道路 TTC" 等。
- ITARDA・JARI・NEXCO の割込みデータ、ISO 15622 のターゲット切替遅れ試験は未発見。
- CANのみの割込み予測の査読論文は未発見。
- 全件抜粋のみ。S8 の数値は紐付け不明。

## 6. 次のアクション提案
1. I-01 解消後、S12・S13・S14・S15 の本文で割込み時の距離・THW・TTC・減速度を確定する。
2. SHRP2 の38件（S12）が入手可能なら、CAN相当（速度・ブレーキ）だけで割込み後の制動遅れを再計算する。
3. opendbc で先行車距離・ターゲットIDの有無を車種別に確認し、割込みイベント特徴の可否表を作る（16 の拡張）。
4. J-STAGE・ITARDA で「割込み」「車間距離」の和文を再検索する。

## 7. 参考文献リスト
上記 S1〜S27 の URL（各項に記載）。
