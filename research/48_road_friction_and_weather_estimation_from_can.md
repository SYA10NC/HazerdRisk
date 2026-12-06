# 48. 路面摩擦・降雨降雪などの環境条件のCAN推定と警報閾値補正

- 調査日: 2026-12-06
- 論点: B-44。CAN 信号（車輪速・ESC/ABS・ワイパー・外気温・横加速度・ヨーレート）だけで路面μ・雨雪・凍結を推定できるか。推定値で警報閾値（TTC・減速度余裕）を補正する設計・規格・研究はあるか
- 既存調査との関係: 05 §3.4・08 の路面言及、03 のワイパー・外気温信号の記載、21（車種間適応）、04 §2・10 §2・47（規格・警報タイミング・誤警報試験）は扱い済みとして除外。本ファイルはその先（μ推定・気象推定・閾値補正）のみ
- ソース件数: 新規（本文確認）0件／新規（抜粋のみ）29件／既出の再掲 2件（FMVSS 127 final rule、eur-lex 2024/2497）
- 確認方法の注意: WebFetch は全ホストで名前解決に失敗した（ISSUES I-01 継続）。以下は全て WebSearch の検索結果の抜粋のみで確認した。本文は未読。タイトル・年・著者が検索結果で取れなかったものは「未確認」と書く

## 2. エグゼクティブサマリー

- CAN 公開信号のみで路面状態を分類した実車研究は、arXiv 2606.02762（2026年6月）の1件が最も近い。雪氷対ドライ/ダンプの2値分類で、精度数値と信号の CAN 公開可否は抜粋では未確認
- 古典的なμ推定（Honda 2002、三菱電機 2010）は ESC/EPS 内部信号を前提としており、CAN 公開信号のみの評価ではない
- 巡航中などタイヤ力の励起が小さい状況では、車輪速ベースの推定が成立しにくいという記述が複数ある（論文・特許の抜粋）
- ワイパー・外気温・ABS/TCS 作動は、単独の摩擦測定ではなく補強証拠として使う例が一貫している（米国 DOT 資料、特許、INRIX 報道）。ワイパーは洗浄など降水以外の原因を含み、窓統計でのノイズ除去が前提
- 路面状態に応じた警報補正の研究は存在する（Hwang・Choi 2019、Chen 2019、Cheng 2026、Du 2024）が、ほぼカメラまたは制動時応答による推定で、CAN のみではない
- 規格は路面を補正せず固定する。UN R152 は乾燥路（PBC 0.9）を試験前提とし、Euro NCAP のプロトコル抜粋に濡れ路の試験要件は見つからなかった。μ推定に基づく閾値補正は規格外の OEM 独自設計と【推察】される
- 降水時の事故リスク増は定量例があるが（BAMS 2019 の孫引き）、路面状態別の相対リスクの一次データ（ITARDA 等）は見つからなかった

## 3. 主要知見

凡例: 全て「抜粋のみ」。【推察】は本プロジェクトへの示唆。

### 3.1 車両信号からの路面μ・路面状態の推定

1. **Binary Road Surface Classification Using Machine Learning on Production Vehicle Signals During Cruising** — Hariharan, Basiri, Singh、2026年6月、arXiv プレプリント — https://arxiv.org/abs/2606.02762
   - 事実: グリップ（ドライ/ダンプ）対スリップ（雪/氷）の2値分類。入力は短い窓の車輪速・車輪トルク・縦加速度・舵角・ヨーレート。データは雪氷約10時間・ドライ約20時間。ウェットは水膜厚の影響で除外。量産の車輪速センサではミクロスリップを捉えにくいと著者が述べる。精度・F1 の数値は抜粋になく未確認
   - 示唆: 【推察】巡航中でも使えるなら閾値補正入力の最有力。ウェット除外のため降雨は別手段（ワイパー等）が要る。CAN 公開信号のみか内部信号かは未確認
2. **路面摩擦係数推定ロジックの開発** — 金・霧生・矢野（本田技術研究所）、2002、Honda R&D Technical Review 14(2) — https://global.honda/jp/technical-review/papers/10003310/
   - 事実: 非線形タイヤ特性と車体スリップ角推定を組み合わせた推定。雪上・ウェット低μ・ドライ路の実車で妥当性を確認とされる。使用信号名・精度は未確認
   - 示唆: 【推察】VSA 内部の推定で、CAN 公開信号のみでの再現は難しい
3. **電動パワーステアリングのセンサ信号による路面摩擦係数推定**（題名未確認）— 三菱電機、2010、三菱電機技報 — https://www.giho.mitsubishielectric.co.jp/giho/pdf/2010/1009112.pdf
   - 事実: EPS 標準センサのみで追加センサ無しに推定。路面反力（セルフアライニング）トルクがμで変わる点を利用。実車精度は未確認。ファイル名からの推定で2011年版との区別は未確認
   - 示唆: 【推察】操舵トルクが CAN に出る車種では追加信号になるが、車種依存（21 と接続）
4. **Neural Network-based road friction estimation using road weather information** — Minges（Chalmers 修士論文）、2020 — https://odr.chalmers.se/bitstream/20.500.12380/300762/1/2020-05%20Florian%20Minges.pdf
   - 事実: 車載センサのみのモデルと道路気象情報を加えたモデルを比較。気象情報で高μ/低μの識別は改善するが低μ内の細分は難しい
   - 示唆: 【推察】CAN のみで現実的なのは「滑りやすいか否か」まで
5. **Road Friction Estimation for Connected Vehicles using Supervised Machine Learning** — Panahandeh, Ek, Mohammadiha（Zenuity・Chalmers）、2017、IEEE IV — https://arxiv.org/pdf/1709.05379
   - 事実: Volvo のコネクテッド車群（2015年11月〜2016年10月）を使用。入力は車両側推定の摩擦値と信頼度、ワイパー速度、外気温、時刻、道路区間 ID。NN が条件間で安定。予測は区間単位で0〜120分先。精度数値は未確認
   - 示唆: 【推察】車載推定値をクラウド集約して他車に配信する構成は、単独車の励起不足を補う
6. **Automated Road Friction Estimation using Car-sensor Suite: Machine Learning Approach** — Jonasson（Volvo Cars）ら、年未確認（2018年頃）、Chalmers 発表資料 — https://research.chalmers.se/en/publication/516423
   - 事実: スライド抜粋によれば摩擦推定精度が基準比 58% から 85%（画像ベースの路面分類は 92%）。感度の高い特徴量は気温・GPS・車速・路面種別。地域・タイヤへの汎化に懸念。評価条件は不明
   - 示唆: 【推察】気温・車速など低レート信号が効くため、外気温 CAN 信号との併用に意味がある。数値は条件不明のため参考止まり
7. **Estimation of Tire-Road Friction for Road Vehicles: a Time Delay Neural Network Approach** — Ribeiro ら、2020、J. Braz. Soc. Mech. Sci. Eng.（arXiv 1908.00452）— https://arxiv.org/pdf/1908.00452
   - 事実: 横力情報のみから TDNN でμを同定。R は約 0.94〜0.95。検証はシミュレーション
   - 示唆: 【推察】入力の横力は標準 CAN 信号ではなく、参考止まり
8. **多重モデルを用いた路面摩擦係数推定に関する研究** — 著者未確認、2008、日本ロボット学会誌 26(6) — https://www.jstage.jst.go.jp/article/jrsj1983/26/6/26_6_568/_article/-char/ja
   - 事実: IMM で摩擦に応じた10のモードを切替え、拡張カルマンフィルタで推定。実験データで有効性を示すとされる
   - 示唆: 【推察】モード確率を出せる点は、閾値側で不確実性を扱うのに向く

### 3.2 ワイパー・外気温・ABS による気象・路面状態の推定

9. **ITS KRS 記録 2022-l01108**（題名未確認）— US DOT ITS Knowledge Resources、年は検索要約で2020とされる — https://www.itskrs.its.dot.gov/2022-l01108
   - 事実: CAN バスの加速度・ABS・トラクション制御データを GPS と併せて送信。ワイパー・デフロスタ・温度の収集を推奨。CAN データ量が大きいため選択信号のみ送信が拡張しやすい
   - 示唆: 【推察】ワイパー・外気温・ABS/TCS を環境状態入力（L0/L1）とする根拠。精度数値なし
10. **US 9984564** 道路状態データの収集処理 — 特許 — https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9984564
    - 事実: ABS 作動・ワイパー・TCS・気温と路側機データを併用。積雪が無いのに ABS が働くなら油など別原因とする例
    - 示唆: 【推察】低摩擦イベントを降水・気温と照合して原因を分ける規則に使える。特許で評価は無い
11. **US 8180518** 車外微小環境条件の判定 — 特許 — https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8180518
    - 事実: 氷点下・速度低下・TCS 作動・ワイパー作動の組合せで凍結・積雪を示すルールベース
    - 示唆: 【推察】CAN のみで再実装できる規則ベース基準線。妥当性は未検証
12. **US 11639177** Road friction estimation techniques — 特許 — https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11639177
    - 事実: ワイパー速度設定と減速時の ABS 作動で摩擦範囲を絞る
    - 示唆: 【推察】ワイパー段と ABS 作動を事前情報として摩擦範囲を狭め、TTC 補正に使える
13. **US DOT / BTS ROSA dot_32155**（題名未確認）— 米国 DOT 報告書 — https://rosap.ntl.bts.gov/view/dot/32155/dot_32155_DS1.pdf
    - 事実: 駆動輪と非駆動輪の回転差が路面状態を示すかを検証。ABS・横滑り防止が交絡しうると指摘
    - 示唆: 【推察】車輪速差特徴は ABS/ESC 介入と分離しないと交絡する
14. **US 12179768** 路面状態推定装置 — 特許出願 — https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12179768
    - 事実: 車載センサのモデル推定は誤差が累積し、有意なタイヤスリップが生じて初めて成立すると述べる
    - 示唆: 【推察】スリップ無しの走行中は直接推定できず、環境代理量と保守的な事前値が現実的
15. **Weather Applications and Products Enabled Through VII, section 5** — FHWA、年未確認 — https://ops.fhwa.dot.gov/publications/viirpt/sec5.htm
    - 事実: ワイパー設定は降水を間接的に示すが、洗浄・水はねなど他の原因もあり統計処理でノイズを除去できる。ABS・横滑り防止は路面状態に関係するが実現性には相当な研究が必要とされる
    - 示唆: 【推察】ワイパーは瞬時値でなく窓内の作動時間割合で使う
16. **a driving app that crowdsources the weather** — IEEE Spectrum、年未確認 — https://spectrum.ieee.org/a-driving-app-that-crowdsources-the-weather-
    - 事実: 検索要約によれば INRIX Road Weather がワイパー切替・外気温・自動ブレーキ等から降雨を推定
    - 示唆: 【推察】同種信号による気象推定の実用例。精度は未確認

### 3.3 気象・路面と事故リスク

17. **Weather 11: which weather conditions are most common in crashes and how dangerous are they** — SWOV、年未確認 — https://swov.nl/en/fact/weather-11-which-weather-conditions-are-most-common-crashes-and-how-dangerous-are-they
    - 事実: 検索要約によれば、フィンランドの1万件超の事故研究で、雪時のリスクは平均の2倍超、みぞれは約1.5倍、雨ではほぼ増えない（原典・年は未確認）
    - 示唆: 【推察】補正は雨より雪・みぞれに大きく置く論拠。孫引きのため一次確認が要る
18. **How Much Does Precipitation Increase the Risk of Car Crashes?** — AIP Inside Science（BAMS 2019 の研究を紹介）— https://www.aip.org/inside-science/how-much-does-precipitation-increase-the-risk-of-car-crashes
    - 事実: 致死事故リスクが弱い降水で約26%、強い降水で約146%増とされる。先行研究の相対リスク範囲は1.10〜1.76。降水後の濡れ・凍結路面は対象外
    - 示唆: 【推察】降水強度（ワイパー段）との対応づけは未検証。路面状態別の相対リスクではない
19. **凍結路面事故の経済損失分析** — ウェザーニュース、2026年11月 — https://weathernews.jp/news/202611/240141/
    - 事実: 2021〜2025年の全国で凍結路面の人身事故12,465件、損失約225億円と報じる（データ源・手法は未確認）
    - 示唆: 件数であり相対リスクには使えない。問題規模の把握のみ

### 3.4 路面状態に応じた警報タイミング補正

20. **友好的な衝突回避（摩擦推定に基づく適応衝突回避）** — Hwang, Choi（KAIST）、2019、IEEE T-ITS（題名は検索要約の記述、正確な題名未確認）— https://acl.kaist.ac.kr/wp-content/uploads/2021/10/2019ITS_HYH.pdf
    - 事実: 予備警報ブレーキ時の縦方向ダイナミクスでμを推定し、脅威判定と作動時刻を補正。濡れ路では乾燥路より早く作動させるべきとする
    - 示唆: 【推察】ブレーキ・減速度は CAN 上にあり同種の構成は可能。ただし推定にはブレーキ操作が要り、初回警報には遅い
21. **Vehicle Forward Collision Warning Algorithm Based on Road Friction** — Chen ら、2019、Transportation Research Part D（検索要約）— https://digitalcommons.usf.edu/cutr_facpub/114
    - 事実: 制動減速度と路面摩擦から警報距離を計算し、複数の先行車シナリオで減速度をモデル化
    - 示唆: 【推察】μ依存の警報距離の式の雛形。式とパラメータは未確認
22. **Road Slippery State-Aware Adaptive Collision Warning Method for IVs** — Cheng, Zhang, Cai, Luo、2026、Electronics (MDPI) 15(4):829 — https://pure.bit.edu.cn/zh/publications/road-slippery-state-aware-adaptive-collision-warning-method-for-i/
    - 事実: 路面の滑りやすさをリアルタイム認識し、YOLOv8 で先行車を検出。摩擦感応の安全距離・TTC モデルで閾値を較正。著者主張の実車評価で、静的閾値に対し警報精度 +8.76%、側方・早期誤警報 -7.29%
    - 示唆: μ補正 TTC の直接例だがカメラ前提。【推察】TTC の形は CAN 由来μで流用でき、学習時のみカメラを使う設計の参考
23. **Slippery road recognition and collision warning** — Du, Wang, Cai、2024、PLOS ONE — https://pmc.ncbi.nlm.nih.gov/articles/PMC11554202
    - 事実: 改良 ResNet50 で濡れ・雪路を分類し警報領域を路面・走行条件別に設定。従来警報比で警報精度 +6.72%（著者報告）
    - 示唆: 【推察】連続μでなく離散の路面クラス（乾・濡・雪）ごとに閾値を持つ設計の根拠
24. **EP3842307A1** 検出した摩擦に基づく臨界安全距離・速度の警報 — 特許出願 — https://data.epo.org/gpi/EP3842307A1
    - 事実: 検出摩擦から臨界安全距離・速度を計算。ライダー・カメラ・クラウド由来の予測摩擦も扱う
    - 示唆: 【推察】クラウド・予報由来μ入力の先行技術。範囲は未確認
25. **US 11124193** 滑りやすい路面での安全距離・速度警報 — 特許 — https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11124193
    - 事実: 題名のみ確認。請求項は未読
    - 示唆: 【推察】μ依存の車間警報への商業的関心を示す
26. **UN Regulation No. 152（2020年版）** — UNECE — https://www.marklines.com/statics/unece/pdf_202006/R152e.pdf
    - 事実: 乾燥路を公称ピーク制動係数（PBC）0.9 と定義。要求性能は路面付着・天候を含む全条件では達成できないと述べる
    - 示唆: 【推察】規格は乾燥高μを試験前提とし、低μ補正の義務も方法もない。補正は OEM 独自設計
27. **Euro NCAP AEB Car-to-Car Test Protocol v4.3** — Euro NCAP — https://cdn.euroncap.com/media/79864/euro-ncap-aeb-c2c-test-protocol-v43.pdf
    - 事実: PBC を転動タイヤの最大減速度による摩擦指標と定義。抜粋は目次のみで、濡れ路の試験要件は見つからなかった
    - 示唆: 【推察】試験は乾燥高μ路が前提で R152 と整合する。路面条項の本文は未読
28. **ISO 15623:2013** — ISO — https://www.iso.org/standard/56655.html
    - 事実: 曲率半径125 m超が適用範囲。Annex A に警報距離の計算例。有償で Annex A は未読
    - 示唆: 路面の前提は未確認。【推察】公称乾燥路の固定減速度の可能性
29. **自動車技術会論文集 56(4) ほか（路面摩擦推定・予見）** — JSAE、2024〜2025 — https://www.jstage.jst.go.jp/article/jsaeronbun/56/4/56_20254364/_article/-char/en
    - 事実: 2025年: LiDAR・カメラの反射強度が摩擦係数と相関し、前方の摩擦を環境情報から推定しうる。2024年（55巻6号）: 雪氷路のμ-スリップ特性は動的に変化
    - 示唆: 日本語ではμの測定・推定が中心で、警報補正を扱う論文は見つからなかった。【推察】非 CAN 情報を学習時の教師ラベルとする案

既出の再掲: FMVSS 127 final rule（https://www.govinfo.gov/content/pkg/FR-2024-05-09/pdf/2024-09054.pdf、15・47）。濡れ路の試験要件は抜粋で見えなかった。eur-lex 2024/2497（04）。

補足（数えない）: 北海道警察のスリップ事故統計 https://www.police.pref.hokkaido.lg.jp/statis/jiko/jiko-surippu/jiko-surippu.pdf（未精査）。TTC 閾値を乾燥μ0.85と濡れμ0.60で比較した数値例が特許検索の要約にあったが、どの特許か特定できなかったため値は載せない。

## 4. 統合アーキテクチャ（12）への反映点

- **L0/L1**: ワイパー段・外気温・ABS/TCS/ESC 作動・車輪速差から「環境コンテキスト」特徴を作る。ワイパーは作動時間割合などの窓統計にし、ABS/ESC 作動中は車輪速差特徴の信頼度を下げる（13・17 と整合）【推察】
- **L2**: 路面状態は連続μでなく「良／不明／低μ疑い」の離散クラス＋信頼度を出す。励起不足時は「不明」を返し、保守側の事前値に倒す【推察】
- **L3/L4**: TTC・THW・減速度余裕の閾値を路面クラスでスケーリングする。雨より雪・みぞれを大きく補正する（SWOV 抜粋）【推察】
- **L6**: 路面クラス別に警報率・PPV を層別評価する。回帰監視の層別軸に追加
- 12 の本文は変更せず、更新履歴に追記する（全て抜粋ベース）

## 5. 課題・ギャップ

- CAN 公開信号のみ（ESC 内部変数なし）で路面状態を実車評価し、精度を報告した査読論文は未発見。2606.02762 が最も近いが数値未確認
- ウェットとドライの区別が難しい（2606.02762 は除外）。降雨はワイパー等に頼る
- 路面状態別の事故相対リスクの一次データ（ITARDA 等）は未発見。降水の相対リスクは孫引き
- OEM（トヨタ・ホンダ・Bosch・Continental）のμ補正閾値の技術資料は未発見
- J-STAGE での「衝突警報 路面摩擦 警報タイミング」系の個別検索は未実施
- 本文確認は全件未実施（I-01）

## 6. 次のアクション提案

1. I-01 解消後、arXiv 2606.02762 の本文で入力信号名・精度・CAN 公開可否を確認する
2. 自前データで、ワイパー作動割合・外気温・ABS 作動による路面クラス規則（11 の規則ベース）を基準線として評価する設計を作る（B-30 系の警報率評価と接続）
3. ITARDA・警察庁の路面状態別事故統計（e-Stat）で相対リスクの一次値を取る
4. SWOV・BAMS の原典を確認し、雨と雪の補正係数の根拠を固める
5. B-45（車両劣化）・B-46（勾配・カーブ）で、制動余裕に効く他の要因と合わせて閾値補正の因子を整理する

## 7. 参考文献リスト

3章の各項目の URL を参照（29件＋既出2件）。
