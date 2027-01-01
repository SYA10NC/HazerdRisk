# 74 単独事故（道路逸脱・スピン・固定物衝突）の統計・ESC/LDW の効果・CAN のみの予兆研究（B-77）

- 調査日: 2027-01-02
- 論点: 単独事故の規模と典型シナリオ、ESC・LDW の事故低減効果、車両挙動（CAN）のみで逸脱・スピンの前兆をどこまで捉えられるか
- 既存調査との関係: 50（道路形状・カーブ）、60（降坂ブレーキ）、61（横加速度百分位・ESC 限界）の範囲は扱い済みとして除外。01・02・14・15・31 に載る既出URLは「既出」と注記して再要約を避けた
- ソース件数: 新規（本文確認）0件／新規（抜粋のみ）43件／既出の再掲 6件（iowa 2・stuttgart EUSIPCO・jsaem・NHTSA node/10191・arXiv 1702.01228）
- 確認方法: 本環境は I-01 のため WebFetch が全外部ホストで不可（arxiv・iihs・nhtsa・mlit・pubmed 等で名前解決失敗）。全件 WebSearch の検索結果要約（抜粋）のみで確認した。数値は要約モデルの文面由来であり、原典での再確認が必要
- 効く層: L0（ESP/ABS/ヨー信号）、L3（逸脱・スピン予兆）、L5（警報 ON/OFF 状態）、L6（評価）

## 2. エグゼクティブサマリー

- 事実: 日本では車両単独は人身事故の 4.2%、死亡事故の 28.3%、死亡事故率 6.1%（車両相互 0.4%）。単独死亡事故の 7 割近くが単路で、カーブ以外の単路が多い（パナソニック資料経由の ITARDA 統計、二次資料）
- 事実: 米国では死者の約 20% が固定物衝突、致死的単独事故の約 70% が道路逸脱（IIHS、NHTSA 2009 頃）。EU は道路死亡の約 3 分の 1 が単独事故。豪州は致死 ROR の 96% が単独
- 事実: ESC の効果は単独・横転に偏り、米国の致死的単独事故で乗用車 37.8%・LTV 55.9%（NHTSA 報告の要約）。ただし 1991〜2021 年の分析では単独事故への効果が検出されないとする要約もあり、幅を持たせて扱う
- 事実: LDW は単独・サイドスワイプ・正面衝突を全重症度で 11%、傷害事故で 21% 低減（IIHS 2018）。ドライバーが頻繁にオフにすることが効果を抑える要因とされる
- 事実: 操舵角のみ・ランダムフォレストで居眠り逸脱の約 6 秒前に予測できるとの主張があるが、シミュレータ研究で TLC（車線情報）を含む例もあり、CAN のみの実路性能（リードタイム・偽警報率）は今回見つからなかった
- 事実: ESC 作動フラグを事故予兆イベントとして使う研究は見つからなかった。公開 DBC の ESC 作動専用信号名も本稿では確認できていない
- 【推察】日本の単独死亡事故は直線単路の漫然・居眠り型の比重が高く、L3 はカーブ進入過速（50・60・61）に加え、操舵入力の消失やふらつきの検知が要る。道路基準の逸脱位置は CAN だけでは得られないため、「逸脱」ではなく「操舵挙動の劣化」を警告対象にするのが現実的

## 3. 主要知見

全件「抜粋のみ」。【推察】は私見。

### 3.1 統計（サブ論点1）

| # | タイトル / 組織 / 年 | URL | 要点（事実） | 示唆 |
|---|---|---|---|---|
| 1 | パナソニック 交通事故統計資料（ITARDA 統計引用、令和6年統計と推定） | https://panasonic.co.jp/pisj/useful/car/data/tasuke2602.pdf | 単独 4.2%／死亡事故の 28.3%。死亡事故率 単独 6.1%・人対車両 2.4%・相互 0.4%。衝突対象は工作物が多い | 【推察】件数は少ないが致死率が高く、警告の費用対効果が高い。二次資料 |
| 2 | 宮城県警 死亡事故リスク資料 | https://www.police.pref.miyagi.jp/kikaku/pdf/sibo_jusyorisk2.pdf | 単独は死傷者数が少なく死亡・重傷化率が高い（定性的） | 1 と整合。地域データ |
| 3 | IIHS Fatality Facts: Collisions with fixed objects and animals（2024 データ） | https://www.iihs.org/topics/fatality-statistics/detail/collisions-with-fixed-objects-and-animals | 死者の約 20% が固定物衝突。死亡運転者の 42% が BAC 0.08 以上。約半数が夜間 | 【推察】CAN は飲酒を直接見られず、蛇行・操舵の粗さで代理する |
| 4 | NHTSA 単独道路逸脱事故の分析（FARS、2009 頃と推定、番号 811232 は推定） | https://crashstats.nhtsa.dot.gov/Api/Public/ViewPublication/811232 | 致死的単独事故の約 70% が ROR。有意因子は居眠り・飲酒・カーブ・速度超過・地方道・悪天候 | 題名・年は未確認 |
| 5 | BTS Technical Report（FARS 2004–2008） | https://www.bts.gov/archive/publications/bts_technical_report/september_2010/entire | 単独が致死事故の 58.5% | 古い基準値 |
| 6 | FHWA 水平曲線安全ガイド（2020 版と推定） | https://safety.fhwa.dot.gov/roadway_dept/horicurves/fhwasa15084rev011720_508_FINAL.pdf | 致死事故の 25% 超が水平曲線関連、曲線の事故率は他区間の約 3 倍 | 曲線幾何は 50 と重なる |
| 7 | FHWA Roadway Departure Crashes | https://highways.dot.gov/safety/other/roadway-departure-crashes | 道路逸脱は米国の交通死亡の半数超 | 日本は曲線以外の単路が多く構成が違う |
| 8 | 欧州委員会 Facts and Figures: Single vehicle crashes（2023 年 2 月付） | https://road-safety.transport.ec.europa.eu/system/files/2023-03/ff_single_vehicle_crashes_20230221.pdf | EU 道路死亡の約 3 分の 1（36%・6,621 人、対象年未確認）。地方道 60% 超。週末夜の死亡の 15% | 【推察】時刻・道路種別は文脈特徴になる |
| 9 | ETSC PIN Flash 32 | https://etsc.eu/wp-content/uploads/PIN_FLASH32-FINAL.pdf | 単独事故の国別割合（南・西欧で高い） | 対象年は要確認 |
| 10 | SWOV Reducing deaths in single-vehicle collisions | https://www.swov.nl/publicatie/reducing-deaths-single-vehicle-collisions | オランダ詳細調査で人的要因は注意散漫が最多、次いで速度・飲酒・疲労 | 【推察】DMS なしの注意散漫検知が課題 |
| 11 | BITRE Information Sheet 112 ROR 2016–2020（2022） | https://www.bitre.gov.au/sites/default/files/documents/is_112_run-off-road-crashes-australia-2016-2020.pdf | ROR は全事故の 20%・致死の 39%、致死 ROR の 96% が単独、年平均 458 人、地方部が約 3 分の 2 | 分母の定義が資料により異なる（Data Hub は 22%） |

- 確認できなかった点: 警察庁原表から全国の単独死者数・類型別構成率は得られなかった。ITARDA 原典（イタルダ・インフォメーション No.80、2009）は二次資料経由のみで原典URL不明のため表に載せない。夜間・速度超過の日本の数値は未確認

### 3.2 ESC・LDW の効果と CAN 信号（サブ論点2）

| # | タイトル / 組織 / 年 | URL | 要点（事実） | 示唆 |
|---|---|---|---|---|
| 12 | NHTSA Updated Estimates of Fatality Reduction by ESC（Kahane、2014、報告番号 812020 は推定） | https://crashstats.nhtsa.dot.gov/Api/Public/ViewPublication/812020 | 致死的単独事故で ESC 有効率 乗用車 37.8%・LTV 55.9% | 【推察】ESC 作動は逸脱寸前を示す |
| 13 | NHTSA Research Note 12980（2011–2015 の ESC 救命数） | https://www.nhtsa.gov/sites/nhtsa.gov/files/documents/12980-rn-est_lives_saved_esc_2011-2015_032917_v2_tag_0.pdf | 2014 年に乗用車乗員 1,580 人を救ったと推計 | ESC 普及後の残余リスクが予兆の対象 |
| 14 | Effectiveness of ESC on single-vehicle accidents（PubMed） | https://pubmed.ncbi.nlm.nih.gov/25133455/ | タイトルのみ確認。効果値は未取得 | 本文確認が最優先 |
| 15 | ESC in reducing real-life crashes（スウェーデン、PubMed） | https://pubmed.ncbi.nlm.nih.gov/16484031/ | 濡れた路面の LOC 事故 56.2±23.5%、氷雪 49.2±30.2%、重傷致死 21.6±12.8% | 【推察】路面で層別して評価する |
| 16 | ESC 文献レビュー（Traffic Injury Prevention、2007 と推定） | https://pubmed.ncbi.nlm.nih.gov/17994485/ | 致死的横転が約 70〜90% 低下、多重衝突はほぼ効果なし | 効果が単独・横転に偏る |
| 17 | ITS KRS 2008 掲載の ITARDA データによる ESC 評価要約 | https://www.itskrs.its.dot.gov/2008-b00578 | 単独・正面衝突の発生率が約 36% 低下（要約の記述） | ITARDA 原典は未発見のため出典には弱い |
| 18 | 国交省 車両安全対策の事後評価（令和7年度） | https://www.mlit.go.jp/policy/shingikai/content/001378577.pdf | ESC・LDW が評価対象、ITARDA データ（平成22・27年）を使用（資料の特定は未確定） | 削減率は本文で要確認 |
| 19 | Cranfield: The effects of ESC on fatal crash rates in the US | https://dspace.lib.cranfield.ac.uk/handle/1826/20957 | 単独事故への効果は検出されず、横転は従来推計の最大 2/3 との要約（1991〜2021 年研究との同一性は未確認） | 【推察】Kahane と食い違うため効果量は幅で扱う |
| 20 | IIHS Cicchino: Effects of LDW on police-reported crash rates（2018） | https://iihs.org/topics/bibliography/ref/2142 | 単独・サイドスワイプ・正面衝突が全重症度 11%、傷害 21% 低い。頻繁にオフにされることが要因の一つ | 【推察】L5 に LDW の ON/OFF 状態が要る |
| 21 | IIHS Drivers who drift from lane and crash often dozing or ill | https://www.iihs.org/news/detail/drivers-who-drift-from-lane-and-crash-often-dozing-or-ill | 逸脱事故 631 件の約 1/3 が意識喪失（眠り・急病・飲酒薬物） | 【推察】無操舵のふらつきが CAN 上の兆候になり得る |
| 22 | 国交省 自動車アセスメント 予防安全評価（LDW 点数、平成25年度） | https://www.mlit.go.jp/jidosha/anzen/02assessment/data/h25_3_4_2.pdf | 60 km/h 作動の LDW は 8.0 点、70 km/h は 2.5 点。試験速度は 72 から 60 km/h へ | 事前試算で実績値ではない |
| 23 | Euro NCAP/ESV 25 ELK 試験開発 | https://cdn.euroncap.com/media/53194/25esv-000289.pdf | 潜在便益の推計値（豪州の ELK・LKA で致死逸脱を 22% 低減等）が要約に出たが由来は未特定 | 実績と混同しない |
| 24 | NHTSA 811382（近接事故を代替指標に使う妥当性、年・著者未確認） | https://www.nhtsa.gov/sites/nhtsa.gov/files/documents/dot_hs_811_382.pdf | ESC 作動を予兆に使う直接研究ではない（近接文献） | ギャップ |
| 25 | MSU/Ford 急制動・急旋回を代替指標とする白書 | https://innovationcenter.msu.edu/wp-content/uploads/2022/03/SafetyInsights_w4.pdf | コネクテッドカーの挙動イベントを代替指標に使う | 近接文献 |

- 事実: ESC 作動フラグを予兆イベントとして使う研究は、"ESC activation surrogate safety indicator near-crash naturalistic" 等のクエリで見つからなかった
- CAN 信号: 公開 DBC の本文は本稿では読めていない（サブエージェントの raw 取得は 404）。ヨーレート・車輪速・ABS 作動の例は Bosch ABS M4 資料の検索要約（https://www.manualslib.com/manual/1384517/Bosch-Abs-M4.html?page=40）に出たのみで抜粋。ESC 作動専用信号名は未確認。opendbc の ESP 系確認は B-78 で行う（73 の clone 手法が使える）

### 3.3 CAN・車両挙動のみでの逸脱・スピン予兆（サブ論点3）

| # | タイトル / 組織 / 年 | URL | 要点（事実） | 示唆 |
|---|---|---|---|---|
| 26 | NHTSA 居眠り逸脱検出（Iowa シミュレータ研究の要約） | https://www.nhtsa.gov/node/9006 | ベイズネット・RF が居眠り逸脱の 6 秒前に検出。入力は TLC と操舵挙動 | TLC はカメラ由来で CAN のみではない |
| 27 | Sensors 2017 実路 14.68 時間の操舵角による疲労オンライン検出 | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5375781/ | 近似エントロピーで 2 段階の疲労を分類。感度等は抜粋に無い | 逸脱リードタイムではなく状態分類 |
| 28 | 眠気検出の総説表（PMC） | https://pmc.ncbi.nlm.nih.gov/articles/PMC8914892 | 操舵ベース分類器の精度が研究により約 78〜98% | 各研究固有の条件で統一比較ではない |
| 29 | Chalmers 学位論文（操舵・ヨーレート・車線位置と眠気） | https://odr.chalmers.se/bitstreams/f8a0850c-e10d-40da-9ce2-0dec9cfa17f0/download | 操舵角・操舵角速度・ヨーレート・車線位置が KSS と強く相関（係数は抜粋に無い） | 車線位置を除いた場合の劣化は要確認 |
| 30 | 近藤ら リアルタイム・ステアリングエントロピ法（2015、自動車技術会論文集） | https://trid.trb.org/view/1500085 | 操舵エントロピの実時間化。実路の検出率・誤検出率は抜粋に無い | 操舵角のみで計算可。日本語 |
| 31 | Friedrichs ら 約200特徴の導出（2011） | https://www.iss.uni-stuttgart.de/forschung/publikationen/friedrichs-ddi2011-published.pdf | 操舵角・ヨーレート・車速から約 200 特徴を導出 | 実路性能は博士論文（elib.uni-stuttgart.de）を要確認 |
| 32 | 愛知県立大 ドラレコ眠気推定の学位論文（3 件） | https://aichi-pu.repo.nii.ac.jp/record/4454/files/r1_m14motoi.pdf ほか https://aichi-pu.repo.nii.ac.jp/record/3653/files/29_13kaneko.pdf、https://aichi-pu.repo.nii.ac.jp/record/4871/files/k93_oishi_honbun.pdf | 白線検知のふらつきから推定。入力が映像由来 | CAN のみの条件外。日本語の関連文献 |
| 33 | 車線逸脱防止の米国特許 3 件 | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8812192 、/7509211 、/6061610（同ホスト） | 車速・ヨーレート一定で軌跡を外挿。ヨー角誤差時の警報頻発を抑える | 【推察】道路位置が無ければ逸脱は判定できない |
| 34 | IEEE Open J. ITS 2024 スリップ角 NN | https://doaj.org/article/e827c1b082244b95bec7b388d73f4f2a | 横加速度・操舵角等からスリップ角を推定する 2 種の NN | 推定精度中心で警告性能の報告なし |
| 35 | Giuliacci ら 量産センサのみの RNN スリップ角推定 | https://iris.unina.it/retrieve/c67acf22-4351-47dc-93ff-475506f7dd8a/applsci-14-01036-v3.pdf | 標準センサのみで動作 | 同上 |
| 36 | TU Delft 学位論文 不確かさ付き NN + カルマン | https://repository.tudelft.nl/file/File_2b35df7f-e5e1-4d73-8310-eec4053728a5 | 学習を |ay|<5 m/s² に限定 | 高スリップ域のデータ不足を模擬 |
| 37 | スリップ角推定の総説（arXiv 2303.05665） | https://arxiv.org/pdf/2303.05665 | 時間遅れ NN・LSTM+EKF/UKF の構成 | 検知率・偽警報率は無い |
| 38 | SHRP2 S08D 農村カーブ逸脱解析（Iowa State） | https://cwims.intrans.iastate.edu/wp-content/uploads/2018/03/SHRP2_S2-S08D-RW-1.pdf | 横位置が 0.1 m 内側で内側逸脱のオッズ 1.5 倍（要約） | 車線位置を使うため CAN のみではない |
| 39 | NHTSA Road Departure Crash Warning FOT（関連ノード） | https://www.nhtsa.gov/node/10196 | カーブ速度警報で行動変化の確証なし（抜粋）。既出 node/10191 と同系 | 警告効果の限界 |
| 40 | NIST NISTIR 7288 | https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir7288.pdf | 逸脱警報の標準統計に偽警報率を含むと定義 | 評価指標の参考 |
| 41 | NAP 報告 22317 | https://www.nap.edu/read/22317 | ヨーレートの方が横加速度より実用的（ロール・取付位置の影響が小さい） | 【推察】L0 はヨーレート優先 |

- 既出（再掲、再要約しない）: Iowa RF 論文・Iowa 操舵角 6 秒前（01・02・14）、Friedrichs EUSIPCO 2010（02）、AEM 学会誌 2023（31）、NHTSA node/10191（15）、arXiv 1702.01228（14）
- 事実: CAN のみ・実路・単独事故を警告リードタイムと偽警報率付きで評価した研究は見つからなかった。クエリ例: road departure prediction vehicle dynamics yaw rate steering SHRP2、steering entropy drowsiness lane departure CAN only、vehicle sideslip oversteer detection machine learning、単独事故 道路逸脱 ヨーレート 操舵角 予兆

## 4. 統合アーキテクチャ（12）への反映点

- L0: ヨーレートは横加速度より実用的（41）。ESP/ABS 作動フラグ・車輪速差が取れる車種かを 40・51 の一覧に追加して確認する（B-78）
- L3: 単独事故向けに「操舵入力の長時間ほぼゼロ＋緩やかなふらつき」「操舵エントロピー上昇」の特徴を候補に追加。目標は道路基準の逸脱ではなく操舵挙動の劣化
- L5: LDW・LKA の ON/OFF 状態を警告抑制・効果見積りの条件に入れる（20）。ESC 作動を低μ路の文脈フラグに使う案は未検証
- L6: 層別評価軸に夜間・地方道・低μ路・曲線／直線単路を追加（3・8・15）。ESC の効果量は 37.8% 等の単一値でなく幅で扱う（12・19）

## 5. 課題・ギャップ

- 全 43 件が抜粋のみ。数値は原典で再確認が必要（特に 4・12・15・20）
- 警察庁・ITARDA 原典の日本の単独事故の類型別・夜間・速度の数値が未取得
- 6 秒前予測（26）は TLC 入力を含み、CAN のみの性能は不明。偽警報率はどの研究も未報告
- ESC 作動を予兆に使う研究・作動頻度（件/km）・公開 DBC の ESC 作動信号名が未確認
- 1・3・4 のうち題名・年・番号は推定を含む

## 6. 次のアクション提案

1. opendbc を clone し、ESP/VSC/ABS 作動・ヨーレート信号の有無を DBC 別に集計する（B-78 として追加）
2. I-01 解消後、26・27・30・15・20 の本文で入力信号・データ種別・リードタイム・偽警報率を確定する
3. 警察庁・ITARDA 原表から単独事故の夜間・曲線・路面別構成を確定する
4. 実路 CAN ログ（B-76 と同じ公開ログ）で操舵エントロピー・無操舵区間長の分布を測る設計を起こす

## 7. 参考文献リスト

3.1〜3.3 の表の URL がすべて（全件抜粋のみ）。補足: https://www.manualslib.com/manual/1384517/Bosch-Abs-M4.html?page=40、https://github.com/commaai/opendbc（既出）。
