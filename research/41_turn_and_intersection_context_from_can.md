# 41. CANのみでの右左折・交差点コンテキスト検出と、ウインカー不使用による検出漏れ（B-21）

- 調査日: 2026-11-29
- 論点: B-21。ウインカー・操舵角・車速などの自車CAN信号だけで右左折・一時停止・交差点進入を検出した研究・実装の精度と地図/GPS要否、ウインカー不使用率の統計、公開データでの再現可能性
- 既存調査との関係: 19 の全ソース（交差点事故の予兆。CANのみの交差点判定は未発見）、03（公開データセット概要）、08 の Gupta ら IV2015（地図必須）、01・08 の追い越し検出（arXiv 2507.00593）は扱い済みとして再調査しない。本ファイルはその先（旋回検出そのもの、ウインカー不使用率、再現用データ）に限る
- ソース件数: 新規（本文確認）7件／新規（抜粋のみ）15件／既出の再掲 0件（`scripts/sources_index.py --check` で全件 NEW を確認）。本文確認の7件は GitHub のみで、一部は抜粋的な取得にとどまる
- 確認方法の注記: arxiv.org・pubmed・chalmers・trid・ieice・nhtsa.gov 等は WebFetch で名前解決に失敗した（ISSUES I-01 継続）。GitHub 以外は全て WebSearch の検索抜粋のみで、数値は原文未照合。URL は検索結果に実在したものだけを載せている

## 1. エグゼクティブサマリー
- 「自車CANのみで右左折・一時停止・交差点進入を検出し、F1・再現率を報告した」研究は、英日の検索（クエリは末尾）で見つからなかった。19 の結論は覆らない
- 最も近いのはトラックの追い越し検出（ウインカー2値・操舵角・車速。既出 2507.00593）で、動作開始の3/2/1秒前の認識率が 74.5%/93.5%/94.2% とされる（抜粋）。対象は右左折ではない
- 交差点ターン予測で数値が出ているもの（Gupta IV2015、1.6秒前に90%超）は車線レベル地図を使う（08 で既出）。ターンを扱う Hallac ら（2016）も運転者識別が目的で、ターン区間の抽出法は抜粋から不明
- ウインカー不使用は無視できない。米国の自然運転（108名）では交差点の左折25%・右折29%でウインカー不使用（抜粋）。日本の高速の車線変更は無点灯3%（JAF Mate、母数不明）。交差点右左折の日本の実測値は未発見
- 【推察】ウインカーを検出の必須条件にすると、交差点右左折の約25〜30%を取りこぼす（米国値の流用）。操舵角・ヨーレート・減速で補う設計が要る。日本値は未確認
- 公開データでは、旋回・交差点の公式ラベルを持つ CAN 付きデータは見つからなかった。nuScenes（CAN＋地図）で地図由来の疑似ラベルを作るのが最短（【推察】）
- 一時停止は、速度とブレーキだけでは停止標識の有無を区別できないとの整理が検索で得られた（出典は抜粋）。【推察】標識なしの停止（渋滞・信号）との分離には地図か信号情報が要る

## 2. 主要知見

### 2.1 CANのみの旋回・動作識別手法（サブ論点1）
**[1] Driver Identification Using Automobile Sensor Data from a Single Turn** — Hallac ら（Stanford）、2016、IEEE ITSC
- URL: https://arxiv.org/pdf/1708.04636 （抜粋のみ）
- 要点（事実）: 1サンプルは約8〜10秒。最頻の12個の交差点ターンを個別に解析。直進より旋回の方が運転者を区別しやすいとする。平均精度は2人で76.9%、5人で50.1%
- 示唆: 【推察】旋回区間は既知地点で選んだ可能性があり、旋回検出精度の根拠にならない

**[2] Deep Learning with Attention Mechanism for Predicting Driver Intention at Intersection**
- URL: https://ar5iv.labs.arxiv.org/html/2006.05918 （抜粋のみ。著者・年は未確認）
- 要点: 交差点での意図予測。入力がCANのみかは未確認
- 示唆: 【推察】交差点にいることを前提にした意図予測で、交差点検出自体は扱わない可能性が高い

**[3] Naturalistic Driver Intention and Path Prediction using Recurrent Neural Networks**
- URL: https://arxiv.org/pdf/1807.09995 （抜粋のみ。タイトルと URL のみ。Zyner らと推定だが未確認）
- 示唆: 【推察】自車位置・地図を使う可能性。CANのみ要件との適合は未確認

**[4] Liebner ら、交差点での運転者意図推定** — KIT、2013、ITSC
- URL: https://www.mrt.kit.edu/z/publ/download/2013/LiebnerRuhhammerKlannerStiller2013itsc.pdf （抜粋のみ。内容の数値は未確認）
- 示唆: 【推察】地図上の交差点位置を前提とするため、検出漏れの評価には使えない

**[5] CANデータによる動作状況識別（FIT2017 M-025）** — 電子情報通信学会、2017、国内予稿
- URL: https://www.ieice.org/publications/conference-FIT-DVDs/FIT2017/data/pdf/M-025.pdf （抜粋のみ）
- 要点: 追加部品なしで取れるCANから車両の動作モードを定義し、機械学習で分類。実車で可能性を確認したとある。精度数値は抜粋になし
- 示唆: 国内で最も近い。動作モードに右左折・停止が含まれるかは未確認。本文確認を最優先

**[6] 日本大学 生産工学部 講演会資料 No.54（2-39）**
- URL: https://www.cit.nihon-u.ac.jp/laboratorydata/kenkyu/kouennkai/reference/No.54/pdf/2-39.pdf （抜粋のみ。右左折・交差点検出の検索に出現。内容は未確認）

**参考（既出・再掲として数えない）**: 追い越し検出 2507.00593 の入力はウインカー2値・操舵角ヒストグラム・車速の最小/平均/最大（01・08 既出）。openpilot/comma2k19 から右左折ラベルを作った研究・実装は見つからなかった。

### 2.2 ウインカー使用・不使用の統計（サブ論点2）
**[7] Characteristics of turn signal use at intersections in baseline naturalistic driving** — Sullivan, Bao ら（UMTRI系と推定。著者名未検証）、2015、Accident Analysis & Prevention
- URL: https://pubmed.ncbi.nlm.nih.gov/25463938/ （抜粋のみ）
- 要点: 米国108名、一般道の交差点。左折の25%・右折の29%でウインカー不使用。道路種別・旋回方向・前方車の有無が影響し、年齢・性別は影響せず。著者は「ウインカーだけでは進路予測に不十分」と結論
- 示唆: 【推察】米国値であり日本へ直接適用できない。生活道路ほど不使用が増える可能性

**[8] Turn Signal Usage Rate Results: A Field Study of 12,000 Observed Turning Vehicles** — SAE 2012-01-0261、2012
- URL: https://trid.trb.org/View/1825534 （抜粋のみ。不使用率の数値は取得できず。検索要約は、提唱者による論文で慎重に扱うよう注記）

**[9] Jokhio ら、Gothenburg 高速道路の車線変更とウインカー（ベイズ階層モデル）** — Chalmers、2023/2024
- URL: https://research.chalmers.se/publication/538682/file/538682_Fulltext.pdf （抜粋のみ）
- 要点: 開始前に点灯が約60%、開始後に点灯が33%、全く点灯なしが7%

**[10] Lin & Bao: Effect of Turn Signal Onset on Lateral Performance Measures When Overtaking a Lead Vehicle** — UMTRI、2019、Driving Assessment Conference
- URL: https://pubs.lib.uiowa.edu/driving/article/id/28351 （抜粋のみ）
- 要点: Safety Pilot（約130台）。車線変更の約70%でウインカー使用、うち約半数は開始後に点灯。【推察】無点灯約30%は逆算で、抄録の明記ではない

**[11] Fitch ら、Analysis of Lane-Change Crashes and Near-Crashes（100-Car）** — VTTI/NHTSA、2009、DOT HS 811 147
- URL: https://www.nhtsa.gov/sites/nhtsa.gov/files/811147.pdf （抜粋のみ。報告書自体の数値は未取得。二次引用で「右車線変更25名中18名が使用、うち8名が開始前点灯」の記述があったが孫引き）

**[12] JAF 交通マナーアンケート（2016年6月）** — JAF、2016、アンケート（体感）
- URL（二次報道）: https://matome.response.jp/articles/475 、https://trafficnews.jp/post/101727 （抜粋のみ）
- 要点: 全国64,677人。「ウインカーを出さない車が多い」に「とても思う」29.4%＋「やや思う」47.7%（計77.1%）。体感であり実測の不使用率ではない。2016年以降は同調査を実施していないとの記載

**[13] JAF Mate 車線変更の観察調査（東名高速）** — JAF Mate 編集部、実施年不明
- URL（二次報道）: https://bestcarweb.jp/?p=1279027 （抜粋のみ）
- 要点: 全く出さないのが3%、3秒以上前から点灯が1.5%、完了まで点灯が4%。母数・条件の対応は未確認

**[14] JAF Mate 交差点観察「ウインカーを先に出さないクルマ」** — 2025-05-05
- URL: https://jafmate.jp/car/surveyteam_20250505.html （抜粋のみ）
- 要点: 都内の市街地交差点で2時間観察。100台中25台がウインカーより先にブレーキを踏んだ。ウインカー無しの割合は示されていない
- 示唆: 【推察】ブレーキ先行・ウインカー遅れが多く、ウインカーの時間的先行性は弱い

**[15] ホンダ交通安全情報 SJ（ITARDA『交通統計 平成21年版』引用）**
- URL: https://global.honda/jp/safetyinfo/sj/11-02/pdf/SJ1102-p05.pdf （抜粋のみ。交差点付近の右左折事故でウインカー点灯開始タイミングを距離別に集計した図があるが、数値は未取得）

### 2.3 公開データでの再現可能性（サブ論点3）
**[16] nuScenes devkit** — Motional
- URL: https://github.com/nutonomy/nuscenes-devkit （本文確認）
- 要点: map expansion（11の意味レイヤ、横断歩道・停止線など）と CAN bus expansion（IMU・操舵角・車輪速など）を含む。地域は Boston と Singapore
- 示唆: CAN と地図が同一シーンで揃う数少ない公開データ。【推察】地図の交差点領域を正解に、CAN由来の検出を評価できる。ただしシーンは約20秒

**[17] nuScenes map_api.py** — URL: https://github.com/nutonomy/nuscenes-devkit/blob/master/python-sdk/nuscenes/map_expansion/map_api.py （本文確認、ただし抜粋的）
- 要点: レイヤに ped_crossing・stop_line・lane_connector 等、点クエリ API あり。専用の intersection レイヤは抜粋内に見当たらない。【推察】lane_connector 上を旋回/交差点通過の弱ラベルにできるが精度は未検証

**[18] nuScenes schema** — URL: https://github.com/nutonomy/nuscenes-devkit/blob/master/docs/schema_nuscenes.md （本文確認）
- 要点: ego_pose は lidar 地図ベースの位置推定。ego の旋回・停止の操縦アノテーションの記載なし。【推察】ラベルは軌跡から幾何的に作る必要があり、学習時のみ補助センサを使う位置づけになる

**[19] Ford AV Dataset** — URL: https://github.com/Ford/AVData （本文確認、部分的）
- 要点: 記載は lidar・キャリブレーション・点群地図・ground-truth pose。CAN信号・ラベルの記載なし。【推察】CANのみ検出の評価には不向き

**[20] Waymo Open Dataset** — URL: https://github.com/waymo-research/waymo-open-dataset （本文確認、docs の一部は404）
- 要点: Motion は103,354シーンの軌跡と3D地図。自車CANの記載なし。非商用ライセンス。【推察】CANモデルの学習には使えない

**[21] openpilot tools** — URL: https://github.com/commaai/openpilot/tree/master/tools （本文確認、ディレクトリ一覧のみ）
- 要点: cabana・replay・plotjuggler・ログ読取ライブラリ。logreader.py と cereal/log.capnp は404

**[22] opendbc car.capnp** — URL: https://github.com/commaai/opendbc/blob/master/opendbc/car/car.capnp （本文確認）
- 要点: CarState に leftBlinker・rightBlinker・steeringAngleDeg・vEgo・standstill・yawRate・wheelSpeeds・gasPressed・brakePressed。【推察】旋回検出に必要な最小信号が共通スキーマで揃う

## 3. 統合アーキテクチャ（12）への反映点
- L2（DRV）: 旋回・交差点コンテキストは「ウインカー必須」にしない。ウインカー無し右左折が米国値で25〜29%あり、日本値は未確認。操舵角（またはヨーレート）＋減速＋低速で補う二系統の検出にする【推察】
- L3（R3 交差点系リスク）: ウインカー点灯の遅れ（開始後点灯が車線変更で3割強、抜粋）を前提に、点灯を予兆ではなく確認用の補助信号として扱う【推察】
- L6（検証）: 検出器の評価は、地図/GNSS 由来の疑似ラベル（学習・評価時のみ）で行い、推論はCANのみとする。nuScenes（地図あり）で試作し、comma2k19 で自前ラベルを作る【推察】
- 12 の本文は変更しない。更新履歴への追記は不要と判断した

## 4. 課題・ギャップ
- CANのみの旋回・交差点検出の F1・再現率の報告は未発見
- 日本の交差点右左折でのウインカー不使用の実測値は未発見（J-STAGE/CiNii/ITARDA 未検索）
- FIT2017 M-025・2006.05918・Hallac の本文未確認（I-01）
- 一時停止検出の評価研究は未発見。停止標識の有無は地図なしでは区別困難との整理のみ（出典は抜粋）
- 未確認: UAH-DriveSet（CAN無しと推察）、Honda HDD の旋回ラベル、Ford/Waymo の論文本文

## 5. 次のアクション提案
1. arxiv.org・ieice.org・pubmed を許可し、FIT2017 M-025 と [1][2][7][9][10] を本文確認する
2. J-STAGE/CiNii/ITARDA で日本の交差点ウインカー不使用の実測を探す
3. nuScenes で、地図由来の交差点ラベルに対するウインカー有無別・操舵角のみの旋回検出を自前で試す設計を作る
4. comma2k19 の steering・blinker・vEgo から旋回区間を GNSS で後付けラベル化し、ウインカー無し旋回の再現率を測る
5. 一時停止は地図なしでは困難との整理を、本文で再確認する（別テーマ化を検討）

## 6. 参考文献リスト
本文 2 節の URL を参照（[1]〜[22]）。検索クエリ（抜粋）: driving maneuver recognition CAN bus only turn left right; CAN バス のみ 右左折 検出 ウインカー 操舵角; comma2k19 openpilot turn detection; 車両CANデータ 交差点 右折 左折 検出 一時停止; turn signal usage rate intersection naturalistic; JAF ウインカー 合図 実施率。
