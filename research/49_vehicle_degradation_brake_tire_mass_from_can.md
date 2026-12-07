# 49. ブレーキ・タイヤ・積載質量など車両側劣化・状態変動のCAN推定と警報閾値補正

- 調査日: 2026-12-07
- 論点: B-45。ブレーキ性能低下（フェード・摩耗）、タイヤ状態（空気圧・摩耗）、積載量・質量の変動を CAN 信号から推定できるか。推定値を警報閾値（TTC・必要減速度余裕）へ反映した先行例はあるか
- 既存調査との関係: 24（商用車 J1939）、21 §質量推定の言及（MERL TR2021-060、openpilot paramsd）、48（路面μ推定。Hwang & Choi 2019 は 48 の既出）は扱い済みとして除外。本ファイルはその先（ブレーキ・タイヤ・質量の推定と閾値反映）のみ
- ソース件数: 新規（本文確認）0件／新規（抜粋のみ）約50件／既出の再掲 3件（rosap 34015＝10 既出、Hwang & Choi 2019＝48 既出、eur-lex 2025/1329＝39 既出）
- 確認方法の注意: WebFetch は arxiv.org・patents.google.com・ncbi 等で名前解決に失敗（ISSUES I-01 継続）。以下は全て WebSearch の検索結果の抜粋のみで確認した。本文は未読。特許は出願人・年が抜粋で取れないものが多く、「未確認」と書く。特許の存在は量産実装の証拠ではない

## 2. エグゼクティブサマリー

- ブレーキ劣化の推定（ブレーキ圧またはペダル量に対する減速度の関係）は特許・ORNL 報告・SAE 論文に存在する。劣化の推定値を TTC・減速度余裕へ反映した論文・量産例は確認できなかった
- 閾値補正に最も近いのは Ford の特許 2 件。US8788176 は荷重・制動・操舵モニタのオフセットを衝突時間の閾値へ加える構成、US10166980 は質量に応じて衝突警報距離を調整する請求項を含む（いずれも抜粋のみ・特許のみ）
- 質量推定は車両縦動力学の RLS（Vahidi ら 2003 以降）が基本で、J1939 のエンジントルク・回転数を使う。持続励起が無いと破綻する旨が複数ある。学習系（kNN・FFNN・LSTM）は疎データに強いとされる
- タイヤ状態は間接式 TPMS（車輪速の半径比・共振周波数）が確立。ただし急制動・急操舵・雪道では精度が落ちる旨が Honda 取扱説明書の抜粋にある。空気圧を警報閾値に反映した例は未発見。摩耗を衝突回避の閾値に反映する特許は 1 件（US12275396、タイヤ側センサ前提の可能性）
- 路面μへの適応（AEB 閾値）は実証例が多い（MDPI 2022 で警告 0.2 秒・最大制動 0.5 秒早い）が、ブレーキ劣化・タイヤ空気圧・質量の補正を実車で評価した例は確認できなかった
- 日本語の学術文献で、車両データからの制動性能推定と警報反映を扱うものは確認できなかった（国交省資料・特許要約のみ）

## 3. 主要知見

凡例: 全て「抜粋のみ」。【推察】は本プロジェクトへの示唆。

### 3.1 ブレーキ性能の推定

1. **Method and system for determining the effectiveness of a brake system（US10427664B2）** — 特許、出願人・年未確認 — https://patents.google.com/patent/US10427664
   - 事実: マスタシリンダ圧から求めたモデル減速度と実測減速度を比べ、BPPI＝(モデル減速度−実測減速度)/モデル減速度を算出。差が閾値を超えると通知する。通知先は運転者で、警報閾値の補正は抜粋に無い
   - 示唆: 【推察】CAN 上のブレーキ圧と減速度（車輪速微分）で同様の指数を作れる。L1 の特徴量
2. **Method and apparatus for estimating vehicle braking system effectiveness（US5299452A）** — 特許、1990年代 — https://patents.google.com/patent/US5299452
   - 事実: 積載量・ブレーキペダル圧・車両減速度から制動効果を推定。積載量はエンジントルクと加速度から算出、減速度は車輪速の微分。範囲外なら無効信号
   - 示唆: 質量補正が前提。21 の質量推定と接続できる【推察】
3. **Real-Time Dynamic Brake Assessment for Heavy Commercial Vehicle Safety（SAE 2020-01-1646）** — Siekmann, Franzese, Lascurain（ORNL）、2020、SAE 論文 — https://saemobilus.sae.org/content/2020-01-1646
   - 事実: 定圧制動ごとにモデル係数を算出し、減速度と停止距離を計算できる。用途は整備のための性能追跡と隊列走行の順序決め
   - 示唆: 停止距離推定まで踏み込む点で最も近いが警報には使っていない。商用車領域は 24 と近い
4. **ORNL 2011 概念実証報告（Pub33488 / OSTI 1028762）** — ORNL、2011 — https://info.ornl.gov/sites/publications/files/Pub33488.pdf
   - 事実: GVW 一定ならブレーキ圧と減速度は強い線形関係。ブレーキ事象が短いため 10Hz サンプリングが必要。劣化が関係をどう変えるかは今後の課題
   - 示唆: 【推察】CAN のブレーキ圧信号の周期確認に 10Hz 要件を使える。劣化の実測検証は無く閾値設計の根拠にならない
5. **Methods and apparatus to determine brake system health（US12325396）** — 特許 — https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12325396
   - 事実: ペダル行程などからブレーキ線圧を推定し、予測と実測の制動効果を複数回（例: 直近5回）比較する
   - 示唆: 【推察】圧力信号が CAN に無い車両でもペダル由来で代替できる可能性
6. **System and method for detecting brake fading（US11654877）／Brake fade and brake capacity gauge（US10328921）** — 特許2件 — https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11654877 ／ https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10328921
   - 事実: 11654877 は複数指標の重み付けでフェードレベルを求める。10328921 は減速度の上昇量に応じて積算するカウンタ方式で、ブレーキ温度モデルも併用。どちらも警報閾値の補正には触れていない（要約）
   - 示唆: 【推察】フェードレベルは TTC 余裕の縮小係数へ写像できるが、その例は確認できていない
7. **Brake wear / 学習モデル系の特許（US12565182、US11841058）** — 特許 — https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12565182 ／ https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11841058
   - 事実（検索要約）: 保存した減速度データへ学習モデルを適用して摩耗を推定、要求減速度と実現減速度の乖離を指標にする記述がある。2件と各記述の対応は特定できていない
   - 示唆: 【推察】ADAS の要求減速度が CAN に流れていれば「要求対実現の乖離」を直接使える
8. **Brake Pad Life Monitoring System Using Machine Learning（SAE 2024-26-0032）** — 2024、SAE 会議論文 — https://saemobilus.sae.org/content/2024-26-0032
   - 事実: 検証精度 94.8% と報告（検索要約）。リグ試験データ中心で実車検証は限定的。目的は寿命予測（整備）
9. **Estimating Brake Pad Life in Regenerative Braking Intensive Vehicle Applications（SAE 2022-01-1161）** — 2022 — https://saemobilus.sae.org/content/2022-01-1161
   - 事実: 回生ブレーキが多い車両のパッド寿命推定が課題
   - 示唆: 【推察】HEV/BEV では回生分を差し引かないと減速度対ブレーキ圧の関係が崩れる
10. **Brake controller（US7988243）** — 特許 — https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7988243
    - 事実: 油圧ブレーキ減速度の推定でエンジンブレーキ・転がり抵抗・勾配による減速度を差し引く
    - 示唆: 外乱補正項の実例【推察】
11. **Braking capacity decrease determining device（US11603083）** — 特許 — https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11603083
    - 事実: 題名の範囲のみ確認。日本語検索の要約には、マスタシリンダ圧と減速度からフェード状態を判定する特許があり、一時的な減速不足が課題とされる旨があるが、特許番号は特定できなかった
12. **国土交通省 ブレーキ液沸点低下とベーパーロックに関する資料** — 国交省、年未確認 — https://www.mlit.go.jp/common/001021365.pdf
    - 事実: 回収したブレーキ液で、新品交換後2年で沸点が183℃まで低下した例。ベーパーロックによる制動力低下の可能性を再現実験で示す
    - 示唆: 【推察】ブレーキ液劣化は CAN から直接見えない可能性が高い
13. **Adjustable threshold for forward collision warning system（US8788176B1）** — 特許、Ford 譲渡と検索結果にある、年未確認 — https://patents.google.com/patent/US8788176
    - 事実: 衝突時間の閾値に公称値を持ち、荷重・制動・操舵モニタが、実測の車両性能が期待値と異なるときのオフセットを加える。調整後の閾値は警告・ACC 減速・制動に使える。制動モニタの算出方法は抜粋に無い
    - 示唆: 制動性能低下を警報閾値へ反映する構成として最も近い。実装・効果検証は未確認
14. **Development of an Adaptive Algorithm for the AEB System（SAE 10-10-01-0008）** — SAE 論文 — https://saemobilus.sae.org/articles/development-adaptive-algorithm-automatic-emergency-braking-system-10-10-01-0008
    - 事実: 乾燥・湿潤・雪路で試験し、非適応より衝突回避が改善（特に低μ）。誤作動の増加は多くなかったとされる
15. **Maximum Tire-Road Friction Coefficient Estimation 関連（書籍抜粋）** — 著者不明 — https://austria-forum.org/web-books/en/tireroad00en2015isds/000038
    - 事実: 摩擦適応 AEB の推定は車両質量と勾配に依存する
    - 示唆: 質量・勾配推定が閾値適応の前提になる点はブレーキ劣化にも共通【推察】
16. **Accuracy requirements of road friction coefficient estimation of a friction-adaptive AEB（SAE 10-10-02-0016）** — SAE 論文 — https://saemobilus.sae.org/articles/accuracy-requirements-road-friction-coefficient-estimation-of-a-friction-adaptive-automatic-emergency-braking-system-a-software-solution-integrated-chassis-control-systems-10-10-02-0016
    - 事実: μの過大推定は真値の約30%以内に収める必要がある（ISO 26262 S1 を満たすため）とされる
    - 示唆: 【推察】制動性能の過大推定が危険側になる点は同じで、補正は保守側（性能を低めに見る）が望ましい
17. **Adaptive AEB strategy（MDPI Machines 10(10):895）** — 2022（巻号から推定） — https://www.mdpi.com/2075-1702/10/10/895
    - 事実: 全荷重・低μの極端条件で、適応方式は固定閾値方式より警告が0.2秒、最大制動が0.5秒早い（検索要約）
    - 示唆: 閾値適応の効果量の目安。ブレーキ劣化での値ではない
18. **（既出の再掲）Forward Collision Warning Requirements Project Final Report Task 1** — NHTSA/CAMP — https://rosap.ntl.bts.gov/view/dot/34015/dot_34015_DS1.pdf（10 既出）
    - 事実（今回の観点）: ブレーキ系の遅れを固定の時間成分として扱い、劣化は扱わない（抜粋）

### 3.2 タイヤ状態の推定と閾値反映

19. **US9527352 Indirect TPMS using multidimensional resonance frequency analysis** — 特許 — https://patents.google.com/patent/US9527352
    - 事実: ABS 由来の車輪速データから複数の共振周波数を解析し推定空気圧を求める
    - 示唆: 【推察】CAN 上の車輪速の時間分解能が低いと周波数解析は使えない可能性
20. **US9145034B2／US8573045B2 Indirect TPMS** — 特許 — https://patents.google.com/patent/US9145034 ／ https://patents.google.com/patent/US8573045
    - 事実: 4輪の車輪速を比較する半径解析と FFT・高調波の周波数解析を記述。推定が実際と異なり誤警報が起こりうる旨も要約にある
21. **US9757999 Monitoring tire pressure using speed section** — 特許 — https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9757999
    - 事実: 間接式の共振周波数は車速に依存して精度が悪化し、車速区間ごとに蓄積・平均して対処
22. **US10350950 Monitoring tire pressure according to tire characteristic** — 特許 — https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10350950
    - 事実: 低圧時の周波数基準値がタイヤ特性で変わるため、装着タイヤの識別が必要
    - 示唆: 【推察】タイヤ交換は推定の主要なドリフト要因
23. **JP2010023673A タイヤ空気圧低下検出装置および方法、ならびにプログラム** — 日本特許公開 — https://patents.google.com/patent/JP2010023673
    - 事実: 各輪の回転速度情報から周波数特性を推定し、共振ピークで空気圧低下を判定。ABS 用車輪速信号に前後方向の連成共振の情報が含まれるとする
24. **JP3055293B2 タイヤ空気圧検知装置** — 日本特許 — https://patents.google.com/patent/JP3055293B2/ja
    - 事実: 車輪回転次数成分のノイズを除去してから共振周波数成分を抽出。ノイズ混入が精度の課題で、バネ下共振周波数の信頼性は低いとの記述がある
25. **JPH08127207A タイヤ空気圧検知装置** — 日本特許公開 — https://patents.google.com/patent/JPH08127207A/ja
    - 事実: 車輪速信号の共振周波数から空気圧を予測し低下時に警報。タイヤ交換時の更新スイッチで限界空気圧を再設定。ここでの閾値は TPMS 警報用で衝突警報の閾値ではない
26. **JPS62149503A 車輪の空気圧検出装置** — 日本特許公開 — https://patents.google.com/patent/JPS62149503A/ja
    - 事実: 4輪の回転速度比較方式を従来技術として挙げる
27. **US8868290 Wheel speed sensor with support for indirect TPMS** — 特許 — https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8868290
    - 事実: 磁界センサで共振パラメータを検出し ECU へ送る構成
    - 示唆: 【推察】共振情報がセンサ側計算なら、CAN の車輪速から再現できるとは限らない
28. **Honda 間接式 TPMS（Honda Information Center／Tire Review／取扱説明書）** — メーカー解説・業界誌 — https://www.hondainfocenter.com/Terms-and-Technologies/_content/Terms-and-Technologies/Indirect-Tire-Pressure-Monitoring-System-TPMS-Select-Vehicles ／ https://www.tirereview.com/honda-tpms-what-you-need-to-know/ ／ https://techinfo.honda.com/rjanisis/pubs/om/ah/a30b2323iom/enu/details/131245047-31524.html
    - 事実: ABS 車輪速センサで推定。校正に約20分・30〜60 mph の走行が目安（Tire Review）。低速では監視されず、急加減速・急操舵・雪道では警告が遅れる、または出ないことがある（取扱説明書）
    - 示唆: 【推察】衝突直前の局面ほど信頼度が下がるため、連続値より事前の状態フラグとして入れる方が合う
29. **FMVSS No.138（49 CFR 571.138）と 2005 年最終規則** — NHTSA、2005 — https://www.law.cornell.edu/cfr/text/49/571.138 ／ https://www.federalregister.gov/documents/2005/04/08/05-6741/federal-motor-vehicle-safety-standards-tire-pressure-monitoring-systems-controls-and-displays
    - 事実: 最大4輪が推奨冷間空気圧の25%低下以下になってから20分以内に警告灯を点灯。GVWR 4,536 kg 以下が対象
    - 示唆: 【推察】法規の要件は警告灯1ビット中心で、CAN から得られるのは警告フラグと（直接式なら）圧力値が多い
30. **UN R64 の TPMS 要件（WP.29 2009 提案）と UN R141** — UNECE — https://digitallibrary.un.org/record/665531/files/%5BE_%5DECE_TRANS_WP.29_2009_129-EN.pdf ／ https://eur-lex.europa.eu/eli/reg/2021/1463/oj/eng
    - 事実: 2009 提案は圧力20%低下または150 kPa で警告。EUR-Lex の別テキストでは累積走行10分以内。型式承認は UN R141 に分かれる。R64 附則の現行有効性・R141 の閾値は未確認
31. **NHTSA 衝突データ分析（DOT HS 811 617）／TPMS 特別研究（DOT HS 811 681）** — NHTSA、2012前後 — https://crashstats.nhtsa.dot.gov/Api/Public/Publication/811617 ／ https://crashstats.nhtsa.dot.gov/Api/Public/ViewPublication/811681
    - 事実（検索要約・報道経由）: 2005〜2007年の事故データで推奨より約25%低圧のタイヤのタイヤ関連事故は約3倍。相関で因果の証明ではない。規則制定文書では便益推定が2データセットで割れ、1999年に低圧が寄与した死者は247人（全体32,061人の0.8%）
    - 示唆: 【推察】事故全体に占める割合は小さく、補正の費用対効果は路面μより低い可能性
32. **What Car? 低圧テスト** — 自動車メディア、2025（検索要約） — https://www.whatcar.com/news/incorrectly-inflated-tyres-could-cost-you-150-a-year/n27980
    - 事実: 低圧タイヤは湿潤路 50 mph からの制動距離が約1.3 m 延び、約5 mph 手前でグリップを失った。1車種の単発テストで一般化できない
33. **US12275396 Device and method for automatically determining wear of tires** — 特許 — https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12275396
    - 事実（検索要約）: 摩耗の判定に基づき衝突回避システムが予防制動・操舵介入を早める。摩耗の判定はタイヤ側センサを使う構成と読める
    - 示唆: タイヤ状態を衝突回避の閾値に反映する記述として最も近い。CAN のみで成立するか、実装・検証の有無は未確認
34. **SAE 2011-01-0991 ABS Performance through On-Board Estimation of the Tires' Response by Means of Smart Tires** — SAE、2011 — https://saemobilus.sae.org/content/2011-01-0991
    - 事実（検索要約）: タイヤの縦力と縦スリップの関係を評価し ABS 性能向上につなげる。スマートタイヤ（タイヤ内センサ）を使う
    - 示唆: 【推察】推論時の CAN 外信号になる可能性
35. **US7203579 Method and apparatus for estimating road surface state and tire running state, ABS and vehicle control using the same** — 特許 — https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7203579
    - 事実: 題名の範囲のみ確認

### 3.3 積載量・質量の推定と閾値反映

36. **Recursive least squares with forgetting for online estimation of vehicle mass and road grade（IMECE2003-42807）** — Vahidi, Stefanopoulou, Peng、2003 — https://public.websites.umich.edu/~annastef/papers_Long_ctrl/IMECE2003_42807.pdf
    - 事実: 縦動力学へ RLS を適用し、エンジントルク・回転数を CAN（J1939）から得る。実走行では持続励起が不足しがち
    - 示唆: 【推察】質量推定の更新を励起条件でゲートする根拠
37. **Vahidi ら Vehicle System Dynamics 2004 版／原稿** — 2004 — https://cecas.clemson.edu/~avahidi/wp-content/uploads/2016/11/vsd2004vahidi.pdf ／ https://public.websites.umich.edu/~annastef/papers_Long_ctrl/JournalPaperMassGrade_Final.pdf
    - 事実: 質量と勾配を異なる忘却係数で分離。内容は 36 と同系統（1系統として数える）
38. **SAE 2015-01-2742 Vehicle Mass Estimation for Heavy Duty Vehicle** — 2015 — https://saemobilus.sae.org/papers/vehicle-mass-estimation-heavy-duty-vehicle-2015-01-2742
    - 事実: バス向け2段 RLS（加速時に総質量、制動時に重心位置）。検証は MATLAB/Simulink と TruckSim の共シミュレーションで実車検証は抜粋に無い
39. **SAE 2025-01-8209 Comparative Analysis of Mass Estimation Methods for Heavy-Duty Vehicles under Varying Payload Conditions** — 2025 — https://saemobilus.sae.org/papers/comparative-analysis-mass-estimation-methods-heavy-duty-vehicles-varying-payload-conditions-2025-01-8209
    - 事実: kNN・道路負荷モデル・ニューラルネットを CAN データで比較。kNN と FFNN は疎データで頑健、RLS は連続データが必要。kNN は推論が重い
    - 示唆: 【推察】RLS を基本に、励起不足時は学習系で補う設計
40. **LSTM-Based Virtual Load Sensor for Heavy-Duty Vehicles（Sensors）** — 2023〜2024 と推定 — https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10781386/
    - 事実: 入力は車速・縦加速度・エンジン回転・エンジントルク・アクセル。荷重幅約4トンの範囲で商用荷重センサ並みと予備結果。数値誤差は抜粋に無い
41. **İşbitirici ら Vehicles 2024（LSTM 教師付き RLS）と Bologna 大学博士論文** — 2024 — https://amsdottorato.unibo.it/id/eprint/11739/1/Thesis_AMS_AI.pdf
    - 事実: 制動距離は現在質量から導出できるという動機の記述のみで、試験ではない
42. **Ford US10166980B2 Vehicle mass computation** — 特許、出願 2014 — https://patents.google.com/patent/US10166980
    - 事実: 定速時と加速時の駆動トルク差から質量を算出。請求項に「質量に応じて衝突警報距離を調整する」が含まれる（抜粋）。補正式は抜粋に無く、特許の存続も未確認
    - 示唆: 質量補正の直接例（特許のみ）。L5 の警告閾値層に対応【推察】
43. **US11685326B2 Vehicle mass measurement for automated braking** — 特許、2021〜2023 頃 — https://patents.google.com/patent/US11685326
    - 事実: 質量に基づき衝突回避の閾値制動距離を調整する特許群。トレーラ・貨物が頻繁に変わるため適応閾値が必要とする記述。質量の測定方法は未確認
44. **US6167357 Recursive vehicle mass estimation** — Cummins（他特許の引用情報より）、1998〜2000年頃 — https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6167357
    - 事実: 速度・力データの区間を「適格」判定してから RLS を適用
    - 示唆: 【推察】質量更新ゲートの先例
45. **UN R131 AEBS ほか（BASt 資料、豪州 ADR 97/00）** — UNECE ほか — https://fnc.itu.int/wp-content/uploads/2021/12/Seiniger-Patrick.pdf ／ https://legislation.gov.au/F2022L00211/asmade/2022-03-01/text/original/pdf
    - 事実: R131 は M2/M3/N2/N3 に適用。積載・空車の定義は確認できたが、質量適応を要求する条項は抜粋に無い。ADR 97/00 は軽積載・最大積載の両試験質量を要求（抜粋）。eur-lex 2025/1329 は 39 で既出
    - 示唆: 【推察】質量を考慮した閾値は規制要件ではなく付加価値
46. **空気ばね圧→軸重の特許群（US6803530、US9421839、US20230134660、US8267485）** — 特許 — https://patents.google.com/patent/US6803530 ／ https://patents.google.com/patent/US9421839 ／ https://patents.justia.com/patent/20230134660 ／ https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8267485
    - 事実: 空気ばね圧を伝達関数で軸重へ変換し、昇降でヒステリシスの異なる曲線を使う。軸重は J1939 に載るのが一般的とされる。誤差要因はハイトコントロール弁の不感帯（約900 lb 変化）や路面衝撃。連結車両では成立しにくい
    - 示唆: 【推察】軸重は RLS 推定の基準・リセットに使える。可用性は車種依存。PGN/SPN は未確認
47. **JP2021092431A 車両の質量推定装置** — 日本特許公開、2021 — https://patents.google.com/patent/JP2021092431A/ja
    - 事実: 走行中の加速度と駆動力のデータセットから回帰直線の傾きで質量を推定。積載量による質量変化の制御反映が課題。警報・ブレーキ閾値への反映は抜粋に無し
48. **国土技術政策総合研究所 研究資料（大型車の固有振動数から重量推定）** — NILIM — https://www.nilim.go.jp/lab/bcg/siryou/tnn/tnn0873pdf/ks087306.pdf
    - 事実: 大型車の上下振動の固有振動数から車両重量・積載重量を推定し、重量超過車両の特定を目指す
    - 示唆: 路側計測で CAN ではない。本プロジェクトの層設計には使えない【推察】
49. **日野自動車 Development of AEBS for Trucks and Buses（JSAE）** — 2022（URL から推定） — https://tech.jsae.or.jp/paperinfo/en/content/p202201.245/
    - 事実: 大型・中型トラック・バスの AEBS 改良を FOT データで述べる。質量推定・荷重補正は抜粋に見えない
50. **A-TTC: personalized truck FCW via dynamic threshold calibration（Accident Analysis & Prevention、2026）** — 大学の掲載ページ経由 — https://msd.unimelb.edu.au/thus/publications/httpswww.sciencedirect.com/sciencearticlepiiS0001457526002447via3Dihub
    - 事実: 569台の大型トラックの FCW 作動 3,519 件を映像で検証。動的閾値補正で不要警報割合 13.74%、脅威イベント再現率 89.25%。質量・荷重を閾値に含むかは抜粋に無い
    - 示唆: 【推察】個人別の学習閾値が荷重の影響を暗黙に吸収している可能性（未確認）

## 4. 統合アーキテクチャ（12）への反映点【推察】

- L0〜L1: 「ブレーキ圧（またはペダル由来の推定圧）と減速度の整合指数」（BPPI 型）、「要求減速度と実現減速度の乖離」、「4輪車輪速の半径比」を特徴量に加える。減速度の算出は勾配・エンジンブレーキ・回生・質量で補正してから使う
- L1: 質量は RLS（励起条件でゲート）を基本、疎データでは学習系で補い、可能なら J1939 軸重で基準化。タイヤ交換・積載変更で推定がドリフトするため、再校正を状態遷移として扱う
- L2: 車両状態コンテキスト（低圧フラグ・ブレーキ劣化指数・質量）を可用性ベクトルとして持つ。間接式 TPMS は急制動時に信頼度が下がるため、直前の定常走行区間の値を使う
- L5（警告閾値）: 制動性能の低下は TTC 余裕の縮小係数として保守側に反映する設計を検討（効果量の目安は路面μ適応の MDPI 2022 の0.2秒・0.5秒）。ただしブレーキ劣化・空気圧・質量での実車評価例は無いため、まず離散的な前倒し（定性）に限る
- L6: 補正あり／なしで警報率・PPV を比較する評価条件（空車／積載、新品／摩耗ブレーキ）を足す

## 5. 課題・ギャップ

- 推定した車両状態を警報閾値へ反映した査読論文・量産例が確認できない（特許 Ford 2件・US12275396 のみ）
- ブレーキ劣化量と制動距離増加の定量関係の公開データが無い（ORNL 2011 も未検証と明記）
- 乗用車の CAN のみで完結する実車検証が無い。間接式 TPMS が CAN に出す信号の実態（警告フラグか推定圧か）は未調査
- 日本語の学術文献・国内メーカーの量産仕様（トヨタ・日産・ブリヂストン等）を確認できていない
- 全て抜粋のみ。特許の請求項・実施例の本文は未確認（patents.google.com・arxiv.org の許可が必要。I-01）

## 6. 次のアクション提案

1. patents.google.com が許可されたら US8788176・US10166980・US10427664・US5299452 の請求項本文を確認し、補正式の有無を確定する（B-15 系の本文確認と合わせる）
2. 公開走行データ（質量・ブレーキ圧・減速度を含むもの、24 の商用車データ）で BPPI 型指数の分布とドリフトを自前検証する設計を 30 の評価設計に足す
3. 間接式 TPMS がバスに流す信号（警告フラグ・推定圧）を車種別に確認する（40・43 の OBD・OEM API 調査の延長）
4. 日本語検索（自動車技術会・J-STAGE・国内メーカー）で、質量・ブレーキ劣化の推定と AEB 閾値補正を再検索する
5. L5 の補正係数を保守側に置く設計案を 29 の閾値設計へ追記する

## 7. 参考文献リスト

上記 3 章の各ソースの URL を参照（番号 1〜50）。実行したクエリ（要約）: brake performance degradation estimation CAN deceleration brake pressure、brake pad wear/fade detection、ブレーキ性能低下 推定 減速度、indirect TPMS wheel speed resonance、間接式 タイヤ空気圧 車輪速 特許、FMVSS 138 / UN R64 TPMS、underinflated tires braking distance NHTSA、vehicle mass estimation RLS heavy-duty CAN、大型車 車両質量 推定 特許 積載量、UN R131 laden unladen、air suspension axle load J1939、Ford patent collision warning distance mass。
