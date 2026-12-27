# 69 渋滞末尾・停止車両への接近（追突）と自車CANのみの予兆

- 調査日: 2026-12-27
- 論点: 渋滞末尾・停止車両への高速接近による追突について、自車CANのみ（速度・ブレーキ・アクセル）から何が見えるか。量産ADASが静止車両にどこまで効くか。
- 既存調査との関係: 05（ニアミス）、14（CANのみ数秒先予測）、15、16、19、47、68 は扱い済みとして再要約しない。本稿は「渋滞末尾」という場面の実態と、静止車両に対するADAS側の限界だけを扱う。
- ソース件数: 新規（本文確認）0件／新規（抜粋のみ）23件（S1〜S22 と S9b）／既出の再掲 0件。WebFetch が全ホストで名前解決に失敗した（ISSUES I-01 継続）ため、全て WebSearch の抜粋のみで確認した。数値は一次資料で再確認するまで暫定である。

## 2. エグゼクティブサマリー

- NEXCO中日本の注意喚起資料の抜粋では、管理路線の2025年の死亡事故21件のうち、本線上の停止車両や車外の人への後続車の追突が約5割とされる（S1、抜粋）。
- 高速の事故の約3割が渋滞時に発生し、渋滞末尾の事故は死傷に至る割合が約3倍との報道がある（S3、元統計の期間は未確認）。
- 停止車両への追突の実測（米国EDR、2000〜2009年のCDS事例）では、ブレーキ記録のある59件中12件（20%）が無制動、制動ありの47件で平均減速度は約0.52 g、制動開始時TTCは約1.1〜1.4 s（S11、抜粋）。
- 自車運動のみで「渋滞末尾接近」を検出・予測し、ホライズンと誤警報率を報告した研究は見つからなかった。最も近い先行例は SHRP2 の自車運動のみによる事故・ニアミス予測（1 s 先、約90%精度、クラス比不明、S10）。
- 量産ADASは静止車両への対応速度が車種で大きく異なる。ホンダは約100km/h以下（S17）、マツダ初期SCBSは約4〜30km/h（S18）、Volvo ACC は約70km/h超で停止車両を追従対象にしない旨の記述（S21、抜粋）。
- ADASの警報フラグ（FCW/AEB）は IIHS の要件で衝突予測の2.1 s 以上前に出す（S19）。これは予兆ではなく最終段階の信号である。
- 【推察】CANのみでは「遅れたブレーキ開始」「無制動での接近」を自車の速度・ペダル履歴から捉える設計が主になり、前方距離・相対速度がCANに流れる車種ではそれを使う方が早い。

## 3. 主要知見

### 3.1 日本の統計・実態（すべて抜粋のみ）

- S1 NEXCO中日本「交通死亡事故 2025年」注意喚起資料（2025〜26年、公式）https://www.c-nexco.co.jp/images/news/6633/e3effb3f5206ec684dd065cba688ca27.pdf — 死亡事故21件、停止車両・車外の人への追突が約5割、渋滞の中や最後尾付近で起きやすい。分母と定義は未確認。【推察】予兆検知の価値が高い類型。
- S2 NEXCO中日本 ドライバーズサイト 交通事故 https://www.c-nexco.co.jp/safety/safety_drive/traffic_accident/ — 検索結果に現れたのみで内容は未確認。S1と同系の注意喚起と思われる【推察】。
- S3 trafficnews「大型トラックが戦慄の行動…」（報道、年不明）https://trafficnews.jp/post/132195 — 事故の約3割が渋滞時、渋滞末尾は死傷割合が約3倍（NEXCO中日本の説明の引用）。引用前に一次確認が必要。
- S4 NEXCO東日本 定例会見資料（2014年の集計）https://www.e-nexco.co.jp/assets/pdf/pressroom/data_room/regular_mtg/h27/0128/02.pdf（関連 https://www.e-nexco.co.jp/assets/pdf/pressroom/data_room/regular_mtg/h25/0124/01.pdf）— 検索要約では死亡事故29件中9件が停止車両への追突。どのファイルの数値かは断定できない。古いデータ。
- S5 国交省 事業用自動車事故調査委員会（東名高速の多重追突）https://www.mlit.go.jp/report/press/content/001876640.pdf — 検索要約は、大型トラックが覚醒低下と推定される前方不注意で渋滞車列に追突とする。この PDF が該当報告書かは未確定。
- S6 国交省 事業用自動車事故調査委員会資料（トンネル内追突、危険認知速度91km/h）https://www.mlit.go.jp/common/001118953.pdf — 抜粋で確認できたのは危険認知速度のみ。
- S7 高速道路調査会「高速道路における適正な車両間隔に関する調査研究」（平成28年度）https://www.express-highway.or.jp/Portals/0/images/company/document/study/rpt_interval_h28.pdf — 目次レベルの抜粋のみ。人の反応時間と車両の減速度を扱う研究とされる。実測値は未確認で、本文取得の優先度が高い【推察】。
- S8 本田技術研究所「追突速度低減システムの開発」https://global.honda/jp/technical-review/papers/10003229/ — 日常運転での一瞬の不注意が追突の多くを占めるとの分析。作動タイミング・減速度の数値は抜粋になし。
- S9 計測自動制御学会論文集「視角変化率とブレーキタイミング」系 https://www.jstage.jst.go.jp/article/sicetr1965/44/2/44_199/_article/-char/en — 視角変化率（TTC逆数に相当）がブレーキタイミングと最も関係。被験者7名の屋外実験。【推察】自車速度と前方距離があればTTC逆数に近い量を作れる。
- S9b 国交省 中部運輸局 2026年講演資料 https://wwwtb.mlit.go.jp/chubu/gian/2026kouensiryou3.pdf — AEBSが付いていても必ず回避できるとは限らない。JNCAPの60km/h停止車両回避試験が令和6年度で終了との記載が抜粋にある。

### 3.2 英語の学術文献（すべて抜粋のみ）

- S10 Osman ら「Crash and Near-Crash Prediction from Vehicle Kinematics Data: A SHRP2 NDS」（TRB、年不明）https://trid.trb.org/View/1496022 — 速度・縦横加速度・ヨーレート・ペダルから1 s 先を約90%精度で予測（AdaBoost・カーネルSVM）。追突別の内訳・誤警報率・クラス比は抜粋になし。【推察】1 s は渋滞末尾警告には短い。
- S11 Kusano・Gabler 2011, SAE 2011-01-0576 https://www.sae.org/publications/technical-papers/content/2011-01-0576/ — 上記のとおり無制動20%、平均減速度約0.52 g、制動開始TTC約1.1〜1.4 s（抄録・一覧のみ、有償）。
- S12 Li・Chung・Cassidy 2013, TRR 2396 https://its.berkeley.edu/node/4061 — 衝突は待ち行列の末尾付近で起きやすく、上流で減速させる助言を提案。検出器・誤警報の数値なし。
- S13 Varotto ら 2021, TR-F https://repository.tudelft.nl/file/File_9a47738b-5e7b-4082-bced-5d89dd389b88 — 最大減速度は低速の先行車への接近・高速・短車間・渋滞開始付近で大きく、運転者間差がある。特徴量設計の参考（最大減速度、制動開始時速度、個人差）。
- S14 Energies 2019 の CAN によるブレーキ意図・強度予測（著者不明）https://doaj.org/article/205682d69ac94fa897d4e5d7d511bc5e — NARX で約1 s 先のブレーキ強度を予測。渋滞末尾とは無関係。著者・数値の確認が必要。
- S15 「Recognizing Driver Braking Intention with Vehicle Data Using Unsupervised Learning Methods」SAE 2017-01-0433 https://saemobilus.sae.org/papers/recognizing-driver-braking-intention-vehicle-data-using-unsupervised-learning-methods-2017-01-0433 — タイトル・一覧のみ。

### 3.3 ADAS側の限界（すべて抜粋のみ）

- S16 BASt F 84（ドイツ語）https://bast.opus.hbz-nrw.de/opus45-bast/files/347/BASt_F_84_barrierefrei_und_Internet.pdf — 警告なしの渋滞末尾接近が最も安全性が低い、との要約。【推察】車両側の渋滞末尾警報は自車CANだけでは難しく外部情報が要る可能性。
- S17 Honda フィット e:HEV 2023 取扱説明書 https://www.honda.co.jp/ownersmanual/webom/jpn/fitehev/2023/details/136232090-71279.html — 停止車両には自車約100km/h以下で衝突のおそれがあるとき作動。
- S18 Mazda 技術報告 No.31 https://www.mazda.com/contentassets/871b8796d7d242a69bc4a224ff4cad59/files/2012_no031.pdf — 約4〜30km/hで作動する低速域型。
- S19 IIHS V2V Front Crash Prevention 2.0 試験プロトコル https://www.iihs.org/media/59f40278-9db9-4e93-a23e-4e42ffceee9f/uEf_jA/Ratings/Protocols/current/FCP_2.0_test_protocol.pdf — 静止目標に50/60/70 km/h、FCWは衝突予測の2.1 s以上前、配点は減速2/3・警報1/3。
- S20 AAA Research Report 2022 AEB Evaluation https://newsroom.aaa.com/wp-content/uploads/2022/09/Research-Report-2022-AEB-Evaluation-FINAL-9-26-22.pdf — 検索結果に現れたのみ。数値は使えない。
- S21 Volvo EX30 ACC の条件と制限 https://volvocars.com/hk/support/car/ex30/article/54f1934e3fd57300c0a8b0c1194a56be-720254745a0328cbc0a8b09745a5b04d-8664b2fa77a7e089c0a8296870d1a409 — 70km/h未満では停止車両の後ろで止まるが、超では追従対象にしない旨（検索要約）。【推察】ACC作動中でも目標ロストが「停止車両を見ていない」手がかりになりうる。
- S22 Transport Canada: Adaptive cruise control https://tc.canada.ca/en/road-transportation/driver-assistance-technologies/adaptive-cruise-control — 前方車の急ブレーキ等で運転者のブレーキが必要になることがあると助言。数値なし。

## 4. 統合アーキテクチャ（12）への反映点

- L0/L1: 前方距離・相対速度・ACC目標有無の信号がある車種では、渋滞末尾接近は「自車速度÷距離」から直接TTC逆数を作る方が早い（16・40 と整合）。信号がない車種は自車履歴のみの縮退モードとする【推察】。
- L2/L3（R4）: 自車のみの設計では、高速走行の持続（速度分散小）と、その後の無制動・遅れた制動開始（TTC約1.1〜1.4 s が実測の中心）を「予兆」とみなす候補特徴を置く【推察】。最大減速度・制動開始時速度・個人差は S13 を参考に運転者別正規化する。
- L5: ADAS の FCW/AEB フラグは最終段階の信号（S19）。本システムの警告はそれより前に出す必要があり、フラグは重複抑制（34）と整合させる。ACC 目標ロスト（S21）は信頼度低下の入力にできる【推察】。
- L6: 渋滞末尾シナリオ（停止車両接近）を評価セットに別立てし、無制動率・制動開始TTCを報告する。

## 5. 課題・ギャップ

- 自車CANのみで渋滞末尾接近を検出・予測し、ホライズンと誤警報率を報告した研究は未発見。
- 日本語の一次統計（ITARDA・警察庁）と、接近時の減速開始TTC・減速度の実測値は未取得。
- S1・S3・S4 の数値は定義・分母・期間が未確認。S2・S15・S20 は内容を読めていない。
- JNCAP・Euro NCAP・UN R152 の静止目標の試験速度は未取得（04・47 の既出情報を参照）。
- 全て抜粋のみで、I-01（および c-nexco・e-nexco・mlit・express-highway 等の WebFetch 不可）が解消するまで本文確認ができない。

## 6. 次のアクション提案

1. I-01 解消後に S1・S7・S5/S6 の本文を取得し、渋滞末尾の死亡事故割合と減速度・反応時間の実測を確定する（B-71）。
2. S10・S13・S14 の本文で入力信号・ホライズン・クラス比を確認する。
3. 公開CANログ（SHRP2 系・Leaf 等）で「高速走行→無制動」の自前集計が可能かを設計する。
4. ACC目標ロスト・FCWビットの周期と車種別の有無を 16・40 の表に追記する。

## 7. 参考文献リスト

S1〜S22 の URL は上記 3 節に記載（全て検索抜粋で実在を確認。本文は未読）。
