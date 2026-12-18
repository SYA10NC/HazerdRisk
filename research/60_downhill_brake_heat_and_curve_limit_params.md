# 60. 降坂ブレーキ過熱の試算式と和文事故資料、カーブ限界横加速度の公表値

- 調査日: 2026-12-18
- 論点: B-50。50 の式（制動エネルギー積算・横加速度余裕）を出典付きパラメータで試算し、降坂事故・フェードの和文資料と、車種別の限界横加速度を探す
- 既存調査との関係: 50（37件。Chalmers 2012/2019、DOT Truck Downgrade、SAE 2006-01-3556、PMC8378712、Hamid 2010 等）と 49 は扱い済みとして再要約しない。本ファイルはその先（パラメータ値、和文の事故調査報告、車種別しきい値）のみ
- ソース件数: 新規（本文確認）0件／新規（抜粋のみ）32件／既出の再掲 1件（bestcarweb 426995 は 50 の No.20 と同一記事の別URL形）
- 確認方法の注意: WebFetch は www.mlit.go.jp・wwwtb.mlit.go.jp・iieta.org・chalmers・comt.ca・nhtsa.gov 等で名前解決に失敗した（ISSUES I-01 継続）。全ソースを WebSearch の検索結果抜粋のみで確認した。本文は未読

## 2. エグゼクティブサマリー

- 和文の公的資料では、降坂事故の機序は一貫して「高い変速段＋フットブレーキ反復→過熱→フェード、駐車ブレーキも同系統で効かない」と記される（小山町2022事故、熱海2003、箱根2015）。小山町は平均約11%の下り勾配
- 事業用自動車事故調査委員会の資料は、再発防止を運転者への指導教育に置く。車載での検知・警告は報告書では扱われておらず、CAN 側の入口は空白である
- 温度式は集中定数（入熱＝制動パワー×流入割合、熱質量 ρcV、対流冷却）と、大型車ドラム用の GSRS 式（Myers 1981）の2系統。降坂（長時間・低出力）は冷却支配になるため対流係数が要るが、走行時の h の出典付き値は取れなかった
- 自前試算（【推察】、前提を §4 に明記）: 1500kg・勾配8%・60km/h・補助ブレーキ無しで前輪1枚あたり約1 K/s の断熱上昇。冷却込みでも5km（300s）で約260℃に達する。フェード域の文献目安（約315〜370℃）に近づくが、前提値の不確かさが大きい
- カーブ: 積載大型トラックの静的横転しきい値は多くが 0.5g 未満、乗用車は 1g 超（UMTRI 1999、抜粋）。乗用車・バスの乾燥路限界、ESC 介入、選択横加速度の百分位分布は出典付きの値を得られなかった
- 区別: CAN のみで作れるのは、変速段・車速・ブレーキ操作量の積算による過熱指標と、踏力に対する減速度の低下検知【推察】。勾配・区間長は地図、車種別しきい値は諸元が要る

## 3. 主要知見

### 3.1 降坂事故・フェードの和文資料（全て抜粋のみ）

1. 小山町 大型貸切バス横転事故 調査報告書 / 国土交通省 事業用自動車事故調査委員会 / 2024 / 報告書公表資料 / https://www.mlit.go.jp/report/press/content/001842252.pdf
   - 事実: 2022-10-13、ふじあざみラインで貸切バス（乗客34名）が横転、死亡1・重傷9・軽傷18。平均約11%の下り急勾配。高い変速段でフットブレーキを繰り返し、フェードが発生したと推定。駐車ブレーキも同系統で効かなかったとみられる。再発防止は下り坂の運転方法の指導教育
   - 示唆【推察】: 変速段・車速・ブレーキ操作の積算が過熱リスク指標の入力になる。フェード後は踏力に対し減速度が出ない
2. 連続する下り坂における事故の防止について / 国土交通省 / 2003 / 報道発表 / https://www.mlit.go.jp/kisha/kisha03/09/090131_.html
   - 事実: 2003-01-29 熱海市の県道で貸切バスが転落・横転。前年にも同じ下り坂で死亡事故。原因はフットブレーキ連続使用によるフェードとされる
   - 示唆【推察】: 地点依存の再発。CAN のみでは走行履歴の積算で代替し、区間情報は別
3. 小山町事故に関する通知 / 国交省 北陸信越運輸局 石川運輸支局 / 2024 / 通知 / https://wwwtb.mlit.go.jp/hokushin/ishikawa/press/2024/R6.11.26zikotyousa.pdf
   - 事実: フットブレーキ反復→過熱→フェードという同趣旨の記載（同一事案かは抜粋から判別できず）
4. エアブレーキ車の「バタ踏み」・下り坂でのエンジンブレーキ活用の注意喚起 / 国交省（メーカー4社連名との記載）/ 年不明 / https://www.mlit.go.jp/common/001002140.pdf
   - 事実: 過熱でフェード・ベーパーロック。エアブレーキ車は踏み離しの短時間反復で空気圧が低下し制動力が落ちる
   - 示唆【推察】: ブレーキ操作の頻度（踏み・離しの回数）を特徴量化できる。空気圧が CAN に出る車種かは未確認
5. 兵庫県警 加古川警察署 交通ニュース 2023-11 / 兵庫県警 / 2023 / 広報紙 / https://www.police.pref.hyogo.lg.jp/ps/30kakogawa/data/koutsunews202311.pdf
   - 事実: 排気ブレーキ・リターダ装着車は活用、フェード時はエンジンブレーキで減速し停車して冷却。数値の記載なし
   - 示唆【推察】: 警告文言（冷却停車の促し）の参考
6. 箱根町 トラクタ・コンテナセミトレーラ転落事故 調査報告書概要 / 国交省 事業用自動車事故調査委員会 / 年不明 / https://wwwtb.mlit.go.jp/kanto/content/000288062.pdf
   - 事実: 連続下り坂では運行管理者が点呼で道路の特徴を指示することが重要（検索要約。どのURLがどの事案かは未確定）
7. 2015年箱根の事故の記載 / 国交省 / 年不明 / https://www.mlit.go.jp/common/001155172.pdf
   - 事実: 下り坂でエンジンブレーキ・補助ブレーキを使わずフットブレーキを多用し、フェードで制動が得られなかった可能性が指摘された（4 と同じ検索結果で出た。どちらの資料の記載かは未判別）
   - 示唆【推察】: 補助ブレーキの作動状態が CAN から取れれば「未使用での降坂」を直接検出できる

### 3.2 ブレーキ温度の式とパラメータ（全て抜粋のみ）

8. Cooling Analysis of Disc Brake Rotors / Limpert / 1975 / SAE 751014 / https://saemobilus.sae.org/content/751014
   - 事実: 中実・ベンチレーテッドディスクの対流熱伝達係数の式を与える。姉妹論文 SAE 750873（https://saemobilus.sae.org/content/750873）は連続制動での評価指標を提案。式の本体は未確認
9. ディスクブレーキ表面温度式を載せた論文 / 著者・誌名未確認 / IIETA / https://iieta.org/download/file/fid/78861
   - 事実: Limpert 型。熱流束と対流係数で決まる平衡温度へ、熱質量に応じた指数関数で近づく形
10. Temperature and thermal stresses of vehicles gray cast iron brake discs / Belhocine & Bouchetara / 2013 / 論文 / https://www.elsevier.es/en-revista-journal-applied-research-technology-jart-81-articulo-temperature-thermal-stresses-vehicles-gray-S166564231371575X
   - 事実: ねずみ鋳鉄ディスクの FE 解析。発生熱はすべてディスクが吸収すると仮定。物性表は未確認
11. Brake fade and brake capacity gauge / 特許 US10328921 / 出願人・年未確認 / https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10328921
   - 事実: ΔT ＝ [ディスク流入割合×前後配分×½m(v1²−v2²)]／(ρ·c·V)。流入割合の目安は約80%。停止間の冷却は無視し累積推定は最悪側
12. GSRS 温度式（Myers 1981、FHWA-RD-79-116 を Wyoming DOT 報告 RS08220 経由で引用）/ 政府報告 / https://dot.state.wy.us/files/live/sites/wydot/files/shared/Planning/Research/RS08220%20GSRS%20Phase%202.pdf
   - 事実: K1＝1.23＋0.0256V（V は mph、単位 1/hr）、K2＝(0.100＋0.00208V)^-1（°F/hp）、既定値 T∞＝90°F、To＝150°F、HPeng＝73hp。抜粋では指数の符号が欠落しており、原典で要確認
13. Comparing Grade Severity Rating System Models for Trucks Fitted with Drum Brakes versus Disc Brakes / Ampadu, Haq, Ksaibati / 2023 / SAE Int. J. Commercial Vehicles / https://saemobilus.sae.org/content/09-11-01-0005/
   - 事実: 実車試験で K2 の式を導出し 2016 年試験と比較。K2 の数値は抜粋になし
14. Truck brake failure: differences between failure modes for drum and disc brakes / SAE 2018-01-0528 / 2018 / https://saemobilus.sae.org/papers/truck-brake-failure-differences-failure-modes-drum-disc-brakes-2018-01-0528
   - 事実: 長い下り勾配でのブレーキ温度上昇をシミュレーション。数値は抜粋になし
15. Combined Hill Descent Braking Strategy for Heavy Truck in the Featured-Slope / SAE 2017-01-2535 / 2017 / https://saemobilus.sae.org/content/2017-01-2535
   - 事実: エンジンブレーキと油圧リターダの併用戦略を、車両動力学とドラム温度上昇モデルで解析
   - 示唆【推察】: リターダ・排気ブレーキの作動状態が CAN で取れれば、フットブレーキへの入熱から差し引く入力になる（L1〜L2）
16. Heat transfer in braking / Fleet Maintenance（業界記事）/ 年未確認 / https://www.fleetmaintenance.com/equipment/brakes-tire-and-wheel/article/20859016/heat-transfer-in-braking
   - 事実: 通常動作はおよそ500°F、制動中の短時間のみドラム600°F超が許容範囲とされる（業界記事、一次未確認）
17. Brake Fade (Pads Overheat) / Brake & Front End（業界記事）/ 年未確認 / https://www.brakeandfrontend.com/brake-fade/
   - 事実: 一般的な摩擦材のフェード関連温度域は約600〜700°F（約315〜370℃）
18. NAO 摩擦材の摩擦係数の温度依存 / Bellini ほか / 2023 / Materials / https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10779514/
   - 事実: 摩擦係数は100〜180℃で約0.4→0.6に上昇し、350℃に向けて低下（試験材。実車パッドへの一般化は不可）
19. ディスク熱応答の整理 / Wits 大学 学位論文 / 年未確認 / https://wiredspace.wits.ac.za/bitstreams/70742a90-f8e2-4ee4-8962-490d528b9ce2/download
   - 事実: 低出力・高速・長時間では冷却能力が温度応答を支配。回転試験での対流熱伝達係数は 3〜5 W/(m²K)（静止ディスクとみられ走行時の値ではない可能性）
20. 熱流体連成解析によるディスクブレーキ熱解析 / 日本機械学会 計算力学講演会 / 2013 / https://www.jstage.jst.go.jp/article/jsmecmd/2013.26/0/2013.26__2521-1_/_article/-char/ja
   - 事実: 制動入熱を熱流束として熱流体連成計算に入力する手法。方法論が中心で代表値は抜粋になし
21. ベンチレーテッドディスクの通風路流速の実験 / 実験力学 / 年未確認 / https://www.jstage.jst.go.jp/article/jjsem/13/1/13_27/_article/-char/ja
   - 事実: 熱線流速計で通風路周囲の速度場を測定。数値は抜粋になし
22. 長い下り坂でのフェード注意喚起 / 神戸市 / 2023 / https://www.city.kobe.lg.jp/documents/6714/info20230720.pdf
   - 事実: フットブレーキの使い過ぎでフェード、排気ブレーキ・リターダの活用。数値なし

### 3.3 カーブ限界・選択横加速度（全て抜粋のみ）

23. Rollover of Heavy Commercial Vehicles / UMTRI / 1999 / 報告書 / https://comt.ca/english/programs/trucking/Stability/UMTRI%20Rollover%20of%20Heavy%20Commercial%20Vehicles%201999.pdf
   - 事実: 乗用車級の静的横転しきい値は 1g を十分超える。積載した大型トラックはしばしば 0.5g を下回り、米国の積載5軸連結車でも約 0.5g
24. SAE J2180（傾斜台法）/ SAE / 2011 / 規格 / https://saemobilus.sae.org/content/J2180_201105
   - 事実: 大型トラックの静的横転しきい値を傾斜台で測る。精度が保証されるのは 0.5g 未満
25. ISO 16333:2011 / ISO / 規格（有料）/ https://www.iso.org/standard/57252.html
   - 事実: 単体トラック・セミトレーラ・連節バス等の横転しきい値に関する規格。数値は抜粋になし
26. NCAP 横転抵抗の消費者情報 / NHTSA / 2000 / 官報 / https://www.govinfo.gov/content/pkg/FR-2000-06-01/html/00-13443.htm
   - 事実: SSF ＝ トレッド T ÷ (2×重心高 H)。剛体モデルでは SSF が横転開始の持続横加速度 [g] に対応
27. 横転抵抗に関する NAP/TRB 報告 SR265 / 全米アカデミーズ / https://www.nationalacademies.org/read/10308/chapter/7
   - 事実: 星1つは単独事故での横転リスク40%以上、星5つは10%未満に対応
28. SSF の推移 / NHTSA（DOT HS 812 444）/ 2017 / https://crashstats.nhtsa.dot.gov/Api/Public/ViewPublication/812444
   - 事実: SUV の SSF 平均は 1.17 から 1.21、ピックアップは 1.21 から 1.18（抜粋）
29. Lateral and Tangential Accelerations of Left Turning Vehicles from Naturalistic Observations / Carter, Beier, Cordero / 2019 / SAE / https://jsheld.com/uploads/PDFs/Lateral-and-Tangential-Accelerations-of-Left-Turning-Vehicles-from-Naturalistic-Observations.pdf
   - 事実: 左折時のピーク横加速度を解析。先行研究の引用として中央値約 0.18g→0.12g（抜粋が途切れ、原典未確認）
30. SHRP2 左折解析 / Flynn ほか / 2021 / SAE 2021-01-0889 / https://saemobilus.sae.org/content/2021-01-0889
   - 事実: 横加速度のピーク平均 0.315g。百分位分布ではない
31. カーブでのトラックの安全速度 / bestcarweb（50 の No.20 と同一記事の別URL形。既出の再掲）/ https://bestcarweb.jp/feature/column/426995?prd=2
   - 事実: ドラレコの急カーブ判定は一般に 0.3G（設定可）。筆者は 0.17G 以下が望ましいとする私見（公的基準ではない）
32. 二輪の横G / Cycle World 1978 と SAE 2015-01-1422 / https://magazine.cycleworld.com/article/1978/1/1/may-the-force-work-with-you 、https://saemobilus.sae.org/content/2015-01-1422
   - 事実: 横G＝tan(バンク角)。0.5〜0.75g は快適な旋回加速度と記述。実走のバンク角は理論値より大きい
33. 軽井沢バス事故の力学解析 / 柳沢直徳（信州大）/ 2017 / https://www.shinshu-u.ac.jp/faculty/engineering/department/civil/essay/28D_46yanagisawa.pdf
   - 事実: 横すべり限界速度 90.0km/h、横転限界速度 77.2km/h、事故車 96km/h（半径が抜粋になく g 換算不可）
   - 示唆【推察】: バスでは横転が横すべりより先に起きる例
34. 最高速度規制の検討資料 s4-10 / 内閣府 / 年未確認 / https://www8.cao.go.jp/koutu/taisaku/max-speed/chukan/pdf/s4-10.pdf
   - 事実: 障害物回避に必要な横加速度の区分に「0.15G: 容易に回避できる」
35. Side Friction and Speed as Controls for Horizontal Curve Design / Bonneson / 1999 / J. Transp. Eng. / https://ascelibrary.com/doi/10.1061/%28ASCE%290733-947X%281999%29125%3A6%28473%29
   - 事実: 運転者は高速ほど低い横摩擦を選び、急曲線では多少高い横摩擦を許容する（数値は抜粋になし）
   - 示唆【推察】: 選択横加速度は速度・曲率依存で、一定しきい値では表せない

| 車種 | 項目 | 値 | 出典No. |
|---|---|---|---|
| 乗用車級 | 静的横転しきい値 | 1g 超 | 23 |
| 積載大型トラック | 静的横転しきい値 | 多くは 0.5g 未満（5軸連結で約 0.5g） | 23, 24 |
| SUV | SSF 平均 | 1.21（ピックアップ 1.18） | 28 |
| 乗用車・SUV・バン・バス | 乾燥路限界、ESC 介入の横加速度 | 未取得 | — |
| 運転者の選択 | 左折ピーク平均 | 0.315g（SHRP2） | 30 |

## 4. 自前試算【推察】（式と前提）

- 式: 入熱 P＝(m g sinθ − 走行抵抗)·v。ディスクへは P×前輪配分×流入割合（11）。集中定数 m_d c dT/dt ＝ P_in − hA(T−T∞)
- 前提（私の仮置き。出典付きは流入割合約0.8（11）と比熱約500（Mathematica 事例 ほか、表は未確認）のみ）: m＝1500kg、勾配8%、60km/h、前輪配分0.6、流入割合0.8、前輪2枚、ディスク質量7kg/枚、c＝500J/(kg·K)、転がり係数0.015、空力 CdA＝0.3×2.2m²、hA＝40W/m²K×0.12m²（仮置き）、T∞＝25℃
- 結果: 総制動パワー約19.6kW、走行抵抗約5.5kW を引くと約14kW。断熱では約 0.96K/s、300s（60km/hで5km）で約290K 上昇。冷却を入れると時定数約730s、300s 後は約260℃（平衡は約730℃）
- 解釈: 補助ブレーキ無しの連続降坂は5km程度で文献上のフェード域（17: 約315〜370℃）に近づく。ただし hA・ディスク質量は仮置きで、結論は桁の目安に限る。試算の再現コードはリポジトリに置いていない

## 5. 統合アーキテクチャ（12）への反映点【推察】

- L1: 変速段（またはエンジン回転/車速比）、ブレーキ信号、リターダ・排気ブレーキ状態から、フットブレーキ入熱の積算（式11の形）と冷却項を持つ過熱指標を追加。踏み・離し回数（バタ踏み）も特徴
- L2: 質量推定（49）・勾配代理（50）の不確かさを入熱の区間推定に伝播させる
- L3: 過熱指標が閾値に近い、かつ踏力あたり減速度が低下した場合を「フェード進行」とし警告。地図・区間長が無い場合は履歴積算のみで動作。しきい値（約315℃等）は業界記事・試験材由来で要校正
- L3/L5: カーブの余裕警報は車種クラス別に別体系（乗用車と積載トラックで静的しきい値が約2倍異なる）。バスは諸元が要る

## 6. 課題・ギャップ

- 全ソース抜粋のみ。ホストが許可されれば 1・2・13・23・28 の本文確認が最優先
- 走行時の対流係数 h、ディスク質量・表面積、GSRS 係数の乗用車/ディスク車への適用性は出典付きで未取得
- 乾燥路の限界横加速度、ESC 介入横加速度、選択横加速度の百分位分布（SHRP2 参照データの自前集計が候補）、JNCAP 値は未取得
- 降坂事故の件数・統計（警察庁・NASVA・全ト協・J-STAGE）は検索で出なかった（未検索の一次: 警察庁統計、NEXCO 降坂資料、自動車技術会論文集）

## 7. 次のアクション提案

1. ホスト許可後に 1・2・13・8・28 の本文を確認し、表の値を格上げする
2. SHRP2 の横加速度参照データ（ieee-dataport）から選択横加速度の95パーセンタイルを自前集計する設計を作る
3. 公開商用車 CAN ログがあれば、変速段・車速・ブレーキ信号から過熱指標を計算するスクリプトを作る（B-56 と同じホスト許可が前提）
4. バス・トラックのリターダ・排気ブレーキ作動の CAN 可視性（J1939 の関連 PGN）を B-17 で確認する

## 8. 参考文献リスト

3.1〜3.3 の URL（1〜35）を参照。いずれも WebSearch 抜粋のみで確認した。探したクエリ: 降坂ブレーキ温度・熱容量・フェード、大型トラック長い下り坂ドラム温度（J-STAGE）、小山町事故報告書、熱海の事故、NASVA・下り坂・フェード、日自工・メーカー取扱説明書、全日本トラック協会、静的横転しきい値、SSF、選択横加速度（naturalistic）、ESC 介入横加速度、二輪最大横G。NASVA・全ト協・JAF・メーカーの一次資料と J-STAGE の降坂温度和文論文は検索結果に出なかった
