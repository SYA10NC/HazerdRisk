# 50. 道路形状由来の事故予兆（勾配・カーブ進入・逆走）とCAN代理信号

- 調査日: 2026-12-08
- 論点: B-46。長い下り坂（勾配・ブレーキ過熱）、カーブ進入速度の逸脱、逆走・誤進入を、CAN のみ（勾配はトルク・加速度差で代理）でどこまで扱えるか。CAN のみで可能なものと地図・GNSS・カメラ・路側が要るものの区別
- 既存調査との関係: 41（路面・道路環境の扱い）、19、01 §3.1 は扱い済みとして除外。49 で既出の URL（research/49 の勾配・質量関連、rosap 等）は再掲しない。本ファイルはその先（勾配代理の妥当性、カーブ過速、逆走の車両側検知）
- ソース件数: 新規（本文確認）0件／新規（抜粋のみ）37件／既出の再掲 0件
- 確認方法の注意: WebFetch は arxiv.org・link.springer.com・odr.chalmers.se・mlit.go.jp・e-nexco.co.jp・image-ppubs.uspto.gov・jstage 等で名前解決に失敗した（ISSUES I-01 継続）。全ソースを WebSearch の検索結果抜粋のみで確認した。本文は未読で、著者・年が抜粋で取れないものは「未確認」とした。特許の存在は量産実装の証拠にならない

## 2. エグゼクティブサマリー

- 勾配: 駆動トルク−加速トルク−走行負荷トルクの差から勾配を推定する方式は 1997 年の和文論文からあり、ブレーキ介入区間をマスクして精度 ±20% とされる（抜粋）。CAN のトルク・車速・ブレーキ状態だけで原理的に成立するが、ブレーキ中・変速中は推定が途切れ、質量未知だと勾配と質量が分離しにくい
- 降坂フェード: ブレーキ温度を制動エネルギー積算から推定する修士論文（Chalmers/Volvo 2012・2019）が CAN 信号のみの代理指標の先行例である。乗用車・大型車とも、2023 年以降の査読付き実車 CAN 検証は見つからなかった
- カーブ: 「ヨーレートと車速のみで曲率を推定し、手前でカーブ過速を警告する」研究は見つからなかった。CAN のみで成立するのは、進行中の旋回の横加速度・ロール余裕（トラックでは約 0.15g まで低下で限界とする報告）の監視である。手前での警告は地図・GNSS・カメラ前提が大半
- 逆走: CAN のみで逆走そのものを検出する量産方式・性能評価は見つからなかった。量産例（トヨタ・日産/パイオニア・Bosch）は地図・GNSS・ナビ必須、Ford は標識認識＋ナビ。逆走者の 65 歳以上は 68%（NEXCO 東日本）で、運転者の認知低下との接続が示唆される
- 区別の結論【推察】: CAN のみ＝勾配の代理（ブレーキ非介入時）、制動エネルギー積算によるブレーキ過熱代理、進行中の横加速度余裕。地図要＝前方勾配先読み、カーブ手前警告、逆走判定

## 3. 主要知見

### 3.1 勾配推定・降坂ブレーキ過熱（サブ論点1。すべて抜粋のみ）

1. 走行中における道路勾配の推定計算法の検討 / 日本機械学会論文集C編 / 1997 / 論文 / https://www.jstage.jst.go.jp/article/kikaic1979/63/615/63_615_3892/_article/-char/en
   - 事実: 勾配抵抗トルク＝駆動トルク−加速トルク−走行負荷トルク。車速検出の改善とブレーキ介入区間のマスキングで勾配精度 ±20%、トルクセンサ不要（抜粋）
   - 示唆【推察】: CAN の駆動トルク・車速・ブレーキ状態による勾配代理の原理的根拠。ブレーキ中は推定が途切れ、フェード局面ほど推定不能になる
2. Heavy Road Vehicle Platoon Control Considering Brake Fade With Adaptive Mass and Road Gradient Estimation / Devika, Rohith, Subramanian / 2022 / IEEE Access 10 / https://ore.exeter.ac.uk/repository/handle/10871/134485
   - 事実: 温度影響とフェードを含むブレーキモデルに、質量・勾配の適応推定を併用。質量・勾配の平均絶対誤差 2% 未満（要約記載）
   - 示唆【推察】: フェード係数が勾配・質量に依存するため、勾配代理はフェード予兆の前提。シミュレーション主体と思われ実車 CAN 検証は未確認
3. Brake system model for downhill driving of fuel cell heavy trucks（章題は抜粋で未確認）/ 著者未確認 / 2024 / Springer 書籍章 / https://link.springer.com/chapter/10.1007/978-3-031-70392-8_102
   - 事実: 実走データからリターダ油温・ディスク温度式を含む降坂用ブレーキモデルを構築。ブレーキ限界予測で約 99% 精度と抄録にある（指標定義は未確認）
   - 示唆【推察】: FC/EV 大型車の CAN 信号でブレーキ限界予測に近づける可能性
4. Vehicle brake system temperature estimation（修士論文 2019:11）/ Chalmers・Volvo Group Truck Technology / 2019 / 修士論文 / https://odr.chalmers.se/server/api/core/bitstreams/4dcc267f-14c4-4320-8536-63f4d02cfbd5/content
   - 事実: 制動イベントごとの総制動エネルギーからディスク温度を推定し、フェードによるブレーキゲイン変化の推定器を構築（抜粋）
   - 示唆【推察】: 制動エネルギーは車速・減速度・質量から算出でき、CAN のみのフェード代理になりうる
5. In-Vehicle Brake System Temperature Model / Chalmers 修士論文（Volvo Car 関連）/ 2012 / https://odr.chalmers.se/items/6a50fd08-8578-41a7-8b9d-e3fe44f0af3a/full
   - 事実: CAN 上の信号でブレーキ温度を推定し、液ベーパライゼーション危険を検出。減速度を使うフィードバック型が油圧ベースのフィードフォワード型より良好（抜粋）
   - 示唆【推察】: 乗用車対象のため大型車は係数再同定が必要
6. Comparison of Established Heavy Brake Heating/Cooling Models with HVE Brake Designer in a Real Mountain Accident / SAE / 2006 / https://saemobilus.sae.org/content/2006-01-3556
   - 事実: NHTSA の Grade Severity Rating System、ミシガン大モデル、Limpert モデルを実際の山岳事故で比較（抜粋）
7. THE TRUCK DOWNGRADE BRAKING MODEL / 米国運輸省 / 年は大まか（1980 年代と推定、未確認）/ 政府報告 / https://rosap.ntl.bts.gov/view/dot/30251/dot_30251_DS1.pdf
   - 事実: ブレーキ温度式、フェード影響、勾配別最大安全速度、野外試験での検証を含む（抜粋）
8. Methods and apparatus for automated speed selection and retarder application in downhill driving of an autonomous tractor trailer / 特許 / 出願人・年未確認 / https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11565699
   - 事実: 積載重量、勾配区間の長さ・急峻さ、ブレーキ種別・温度に基づき速度とリターダ使用を選ぶ（抜粋）。地図・勾配情報を要する
9. 車両状態推定方法とその方法を用いた補助ブレーキ制御装置 / 特許 / 出願人・年未確認 / https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6249735
   - 事実: 商用車の積載変動で下り坂のエンジンブレーキが不足する問題を指摘し、状態推定で補助ブレーキを制御（抜粋）
   - 示唆【推察】: 積載量変動が勾配推定・降坂リスクの主要な交絡要因
10. Kidambi ほか（Penn State）質量・勾配推定手法の比較 / https://lsvr.psu.edu/files/2020/08/Kidambi_methods_vehicle_mass_road_grade_estimation.pdf
   - 事実: RLS・EKF・動的勾配を比較。変速・制動・大きなヨー/ロール中は推定が中断しうる（抜粋）
11. Michigan 質量・時変勾配の同時推定 / https://websites.umich.edu/~annastef/papers/massandtimevaryinggradeestimation.pdf
   - 事実: CAN のエンジントルクと車速を使用（抜粋）

### 3.2 カーブ進入速度の逸脱（サブ論点2。すべて抜粋のみ）

12. カーブ進入速度の予測モデル（高橋・赤松）/ 自動車技術会論文集 / 2010 / https://www.jstage.jst.go.jp/article/jsaeronbun/41/5/41_5_981/_article/-char/en
   - 事実: 77 カーブの走行実験から、曲率半径とカーブ前後の速度傾向で進入速度の中央値を予測
   - 示唆【推察】: 半径入力は地図が必要な可能性（本文未確認）
13. S字カーブの走行挙動分析（赤羽根ほか）/ 交通工学論文集 / 2022 / https://www.jstage.jst.go.jp/article/jste/8/2/8_A_291/_article/-char/en
   - 事実: 事故多発の高速道路 S 字カーブで、操舵角が増えても横加速度が増えない現象を確認し、アンダーステア傾向と推定
   - 示唆【推察】: 操舵角と横加速度の乖離は、CAN のみで取れるグリップ限界接近の指標になりうる
14. 山間部の単独事故分析（長野県事例）/ 自動車技術会 / 2019 / https://www.jstage.jst.go.jp/article/jsaeijae/10/4/10_20194118/_article/-char/ja
   - 事実: 勾配とカーブのある道路で、車線逸脱による単独事故・正面衝突が多い傾向、事故再現シミュレーション
   - 示唆【推察】: 単独事故は勾配と曲率の複合要因
15. ETC2.0 プローブデータによるカーブ進入速度・急減速の分析 / 国土交通省 / 2023 / https://www.mlit.go.jp/road/ir/ir-council/keizai_senryaku/pdf/r4_88.pdf
   - 事実: カーブ進入速度と急減速を分析し要対策カーブを抽出
   - 示唆【推察】: 位置情報が要るため CAN のみではなく、地点別の事前確率としての利用
16. Research on the speed thresholds of trucks in a sharp turn based on dynamic rollover risk levels / 著者・年未確認 / PMC / https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8378712/
   - 事実: 積載条件によらずロール余裕が約 0.15g まで減ると限界的な横転リスク。旋回半径 250 m 未満の速度しきい値を算出（抜粋）
17. Method and apparatus for vision based lateral acceleration prediction / 特許 US 11400929 / https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11400929
   - 事実: 低精度カメラで GPS/地図に依存せず横加速度を予測（抜粋）。推論時カメラ不使用の前提には反するが、学習時のみの教師候補にはなりうる【推察】
18. Curve speed model for driver assistance based on driving style classification / TU Delft / 2017 / https://repository.tudelft.nl/record/uuid:964f797c-b8b4-41b8-a160-67426306444b
   - 事実: 運転スタイル・車両・道路要因を考慮したカーブ速度モデル（メタデータのみ）
   - 示唆【推察】: 運転者別の許容横加速度の個人適応（30 番）と接続可能
19. An Intelligent Predictive Algorithm for the Anti-Rollover Prevention of Heavy Vehicles for Off-Road Applications / MDPI Machines 10(10):835 / 2022 / https://www.mdpi.com/2075-1702/10/10/835/htm
   - 事実: 測定可能量から横荷重移動比（LTR）を再帰型 NN で推定し、限界到達までの時間を予測（抜粋）。オフロード用途で一般道転用は要検証
20. 横転限界速度検知システム（東京海洋大学・渡邉教授）/ 記事（bestcarweb）/ 年未確認 / https://bestcarweb.jp/?p=426995
   - 事実: 三次元重心検知理論でトラックの横転限界を検知する技術として紹介。CAN 以外の入力が要るかは不明
21. Mimmo & Zanzi（arXiv:2302.06265）/ 2023 / https://arxiv.org/abs/2302.06265
   - 事実: IMU と GNSS を EKF で融合したリーン角推定。CAN のみではない
22. Further Validation of Equations for Motorcycle Lean on a Curve / SAE / 2018 / https://saemobilus.sae.org/content/2018-01-0529
   - 事実: 実ライダーのリーン角は同一横加速度でもばらつき、ほぼ常に理論値より大きい
23. Hamid ほか ACC 2010 / https://hal.archives-ouvertes.fr/hal-00515560/file/ACC2010_Hamid_Version_Final_Final_Final.pdf
   - 事実: カーブの安全速度は横加速度基準が一般的で、快適・安全の範囲は約 0.2〜0.3g と記載（抜粋）
   - 示唆【推察】: CAN のみ警報しきい値の初期値候補だが文献上の目安にとどまる
24. Minnesota DOT 2018（mndot-2018-34）/ https://cts-d10resmod-prd.oit.umn.edu/pdf/mndot-2018-34.pdf
   - 事実: カーブ警報は標準的なデジタル地図が必要（抜粋）。地図要の例
25. Road departure warning performance guidelines / 米 DOT / 年は 1999 と推定（要確認）/ https://rosap.ntl.bts.gov/view/dot/40071/dot_40071_DS1.pdf
   - 事実: 車線ドリフト警報とカーブ速度警報の性能ガイドライン（抜粋）

### 3.3 逆走・誤進入（サブ論点3。すべて抜粋のみ）

26. 高速道路における逆走の発生状況 / NEXCO 東日本 / 2024〜25 / https://www.e-nexco.co.jp/pt/activity/reverse/status.html
   - 事実: 逆走は毎年約 200 件、2024 年は 220 件で約 2 割が事故化。運転者は 65 歳以上が 68%、うち 75 歳以上が 49%。死亡事故化率は高速の事故全体比で約 38 倍
27. 逆走事案の発生状況 / NEXCO 中日本 / 年不明 / https://www.c-nexco.co.jp/nl/safety/gyakusouboushi/status.html
   - 事実: 65 歳以上 68%、うち 75 歳以上 49%。動機別は故意約 2 割・過失約 4 割（2015〜2023）
   - 示唆【推察】: 故意（U ターン等）と認識なしで車両挙動が異なる可能性。検証データは未確認
28. 逆走対策に関する有識者委員会資料（第9回 資料3）/ 国土交通省 道路局 / 年未確認 / https://www.mlit.go.jp/road/ir/ir-council/reverse_run/pdf09/03.pdf
   - 事実: 開始位置は分合流部・出入口部が最多、次いで料金所前後、単路部。標識認識＋ナビ注意喚起が一部実用化、準ミリ波レーダー・カメラ等が公募技術（抜粋）
29. トピックス 高速道路での逆走に対する取組（交通安全白書 平成28年版）/ 内閣府 / 2016 / https://www8.cao.go.jp/koutu/taisaku/h28kou_haku/gaiyo/topics/topic01.html
   - 事実: 対策済み 33 箇所（平成26年度）で逆走事案が約 8 割減。対策は標識・ラバーポール等の道路側
30. 特集 高齢化の進展と警察活動（令和2年版警察白書）/ 警察庁 / 2020 / https://www.npa.go.jp/hakusyo/r02/honbun/html/wf113000.html
   - 事実: 逆走等の違反をした 75 歳以上への臨時認知機能検査（抜粋の要約文による。同ページ記載と断定できない）
31. トヨタ、カーナビに高速道路での逆走注意喚起機能 / Car Watch / 2011 / https://car.watch.impress.co.jp/docs/news/448561.html
   - 事実: 販売店装着ナビ 2 機種に逆走時の音声・画面注意喚起。地図・測位依存（別抜粋）
32. パイオニアが逆走検知ナビ発売、日産からの技術供与で / MONOist / 2018 / https://monoist.itmedia.co.jp/mn/spv/1810/11/news035.html
   - 事実: GPS 位置・地図・車速から逆走を判定。分合流部の判定エリア通過後の再進入で逆走とみなす。NEXCO 西日本と共同開発
33. Bosch saves us from wrong-way driving / IEEE Spectrum / 年未確認 / https://spectrum.ieee.org/bosch-saves-us-from-wrongway-driving
   - 事実: 進行方向を Web ベースの道路 DB と照合（要約文経由）
34. New tech for all-new Ford Focus（Wrong Way Alert）/ Ford Europe / 2018 / https://media.ford.com/content/fordmedia/feu/en/news/2018/08/06/new-tech-for-all-new-ford-focus-could-help-prevent-the-nightmare.html
   - 事実: カメラで進入禁止標識を認識しナビ位置と組み合わせて警告。推論時カメラ不使用の前提では対象外
35. Systems, methods and vehicles for determining wrong direction driving / 特許 US11548521 / https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11548521
   - 事実: 地図データなしでリアルタイム判定する方式の必要性を述べ、車両バスは CAN でありうるとする抜粋がある一方、GNSS・IMU・地図を用いるとの別抜粋もあり、使用信号は未確認
36. Method and control device … entry into a traffic lane opposite a driving direction / 特許 US9638615 / https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9638615
   - 事実: 慣性センサ（加速度・ヨーレート）と操舵角を車両状態の判定に使う（抜粋）
   - 示唆【推察】: 逆車線進入時の旋回挙動は CAN で原理的に取れるが、「逆方向」の判定には基準となる進行方向情報が要る
37. Wrong-way-travel warning device and wrong-way-travel warning method / 特許 US8421648 / https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8421648
   - 事実: 車速センサ・ジャイロに加え地図 DB・GPS 受信機を備え、旋回角を閾値と比較して低速時の誤警報を回避（抜粋）

### 3.4 CAN のみ／地図要の区別【推察】

| 対象 | CAN のみで可能 | 地図・外部が必要 |
|---|---|---|
| 勾配 | ブレーキ非介入時のトルク・加速度差による代理（±20% 程度、1） | 前方勾配の先読み、降坂区間長に応じた事前速度（8）、勾配地図 |
| 降坂ブレーキ過熱 | 制動エネルギー積算による温度・フェード代理（4, 5）、リターダ使用の検知 | 区間情報に基づく事前の速度設計 |
| カーブ | 進行中の横加速度・ロール余裕、操舵角と横加速度の乖離（13, 16） | カーブ手前の曲率・進入速度警告（12, 24） |
| 逆走 | 確認できた方式なし。逆車線進入時の旋回挙動は原理的可能性のみ（36） | 判定そのもの（31, 32, 33, 37）、標識認識（34） |

## 4. 統合アーキテクチャ（12）への反映点【推察】

- L0/L1: 駆動トルク・加速度・車速・ブレーキ状態から勾配代理特徴（ブレーキ介入時はマスクし欠測フラグを付与）、制動エネルギー積算（温度代理）、リターダ/エンジンブレーキ使用フラグ、操舵角対横加速度の乖離を候補に追加
- L2: 勾配推定は質量推定（49）と同時推定にし、励起条件のゲートを共有する
- L3: 進行中の横加速度余裕（0.15g や 0.2〜0.3g は文献上の目安で、車種ごとに要校正）を限界接近リスクの特徴とする。地図依存の手前警告・逆走判定は L3 の対象外とし、外部入力がある場合の任意オプションにとどめる

## 5. 課題・ギャップ

- 本文未読のため、各研究の入力信号（地図要否）の多くは抜粋に基づく推定
- ヨーレート・車速のみでカーブ過速を予測した研究、乗用車の純 CAN 実車での降坂フェード予兆検知（2023 年以降）、逆走の CAN のみ検出は未発見
- NASVA・国交省の下り坂事故資料、J-STAGE の降坂ブレーキ過熱和文論文、UN 規則の逆走関連条項、ホンダの逆走警告は未調査または未確認
- 二輪の CAN のみ過速検知は未発見

## 6. 次のアクション提案

1. 公開 CAN ログ（コネクテッドトラック・商用車）で、ブレーキ非介入区間の勾配代理を GNSS 標高と比較する検証設計を作る
2. 制動エネルギー積算によるブレーキ温度代理を、4・5 の式で自前計算して降坂シナリオで試算する（B-48 と統合）
3. 進行中の横加速度余裕による限界接近警報の、誤警報率を既存データセットで見積もる設計を作る
4. I-01 解消後に 1・4・5・13・16 の本文を確認する
5. NASVA・国交省の降坂事故資料と J-STAGE の和文を別途検索する

## 7. 参考文献リスト

上記 3.1〜3.3 の URL（1〜37）を参照。いずれも WebSearch 抜粋のみで確認した。
