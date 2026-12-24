# 66. 回生トルク信号が無い車での間接推定（電池電力積分・エンジン発電分離・日本語実測）（B-64）

- 調査日: 2026-12-25
- 論点: 回生トルクを CAN で取れない日系 HEV/EV で、電池電圧×電流の符号付き積分やペダル・車速信号から回生量・減速度を推定した精度報告があるか。HEV でエンジン発電と回生をどう分離するか。日本語圏の実測報告はあるか。
- 既存調査との関係: 52・57・58・59・63・64 の全ソースは扱い済みとして再調査しない（Leaf EV-CAN の電力収支約10%一致は 59 の既知）。
- ソース件数: 新規（本文確認）0件／新規（抜粋のみ）28件／既出の再掲 0件。本調査では WebFetch が全ホストで名前解決に失敗し（I-01 継続）、すべて WebSearch の抜粋でのみ確認した。
- 効く層: L1（回生と摩擦ブレーキの分離）、L2（減速意図の特徴量）。12 の構成は変えない。

## 2. エグゼクティブサマリー

- 事実: 「電池電圧×電流の符号付き積分で回生量・回生減速度を推定し、その精度（誤差）を報告した」文献は、探した範囲では見つからなかった。誤差数値を確認できたソースは 0 件である。
- 事実（抜粋）: BMS 測定値から回生エネルギー回収量を機械学習で予測する MDPI 論文があり、制動区間のラベル（ペダル・トルク）が無い点を限界としている（[1]）。
- 事実（抜粋）: PHEV の OBD データから回生区間を運動学・地形・SOC で間接識別する事例研究がある（[2]）。OBD には速度・推定モータ出力・SOC 程度しか出ないとされる。精度値は抜粋に無い。
- 事実（抜粋）: 東京都環境科学研究所のポスターは EV の電力量回収率を測定し、停止を含まないパターンで約15%、下り勾配で約10〜20%上昇と記す（[3]）。EV 向けで、HEV ではない。
- 事実（抜粋）: 「Honda Clarity PHEV 約22%」の一次出典は確認できなかった。Mazda USA ページは DOE 推定として回収率を HEV 5〜9%・EV 22% と述べており（[4]）、22% は Clarity 固有の値ではなく EV 全般の値の可能性が高い。
- 【推察】電池電力の符号だけでは回生とエンジン発電は区別できない（Leeds の試験手順書は「エンジンによる電池充電」を符号規約で別扱いしている、[5]）。分離にはエンジン回転/トルク有無・MG 別トルク・減速度・ブレーキ/アクセル信号の併用が要る。
- 結論: 本テーマは「探して未発見」が主成果である。本文確認は未実施で、精度は全て未確定。

## 3. 主要知見（すべて抜粋のみ。本文未確認）

### 3.1 電池電力による回生量推定
1. Machine Learning Prediction of Regenerative Braking Energy Recovery from Battery Measurement Data（MDPI、著者・年は抜粋に無し）— https://www.mdpi.com/2624-8921/8/11/271 （同題 ResearchGate: https://www.researchgate.net/publication/416643887_Machine_Learning_Prediction_of_Regenerative_Braking_Energy_Recovery_from_Battery_Measurement_Data ）。要点: 電池側データから回収量を予測。制動区間を確認できないことを限界とする旨の要約。示唆【推察】: 電池側だけの推定の限界を示す。
2. 回生制動区間の OBD 間接識別の事例研究（MDPI、題名・著者は未確認）— https://www.mdpi.com/2624-8921/7/4/165 。要点: 運動学・地形関係で識別、短い市街地 EV モード走行を k-means で分解、一般化は主張しない。示唆【推察】: エンジン停止区間に限れば「SOC 増加かつ減速」で切り出せる。
3. 各種走行パターンにおける電気自動車の回生電力量について（東京都環境科学研究所、令和7年度ポスター）— https://www.tokyokankyo.jp/kankyoken/wp-content/uploads/sites/5/2026/02/5_R7_hama_posuta-.pdf 。要点: シャシダイナモで回生量と放電量を測り回収率を算出。上記の約15%・勾配で約10〜20%上昇（別の要約では30%前後との記載もあり、報告間で不一致。本文確認が必要）。示唆【推察】: 回収率は走行パターン・勾配依存が大きい。
4. Mazda USA「What Is Regenerative Braking?」— https://www.mazdausa.com/resource-center/what-is-regenerative-braking 。要点: DOE 推定として HEV 5〜9%、EV 22%。示唆: Clarity の22%との混同に注意。
5. Regenerative Braking Experimental Tests and Results for Formula Student Car（ResearchGate）— https://www.researchgate.net/publication/348744010_Regenerative_Braking_Experimental_Tests_and_Results_for_Formula_Student_Car 。要点: 正味電池電力を積分して回生エネルギーを求め、トルク・速度は CAN で取得。示唆【推察】: トルク有り車で電池積分と突き合わせる検証設計の参考（競技車）。
6. Characterizing Regenerative Braking of the Tesla Model 3 Using Chassis Dynamometer Testing（SAE 2026-01-0453）— https://saemobilus.sae.org/papers/characterizing-regenerative-braking-tesla-model-3-using-chassis-dynamometer-testing-2026-01-0453 。要点: CAN タップと高分解能パワーアナライザ併用。誤差数値は抜粋に無し。
7. 電気学会論文誌C（EDLC 回生、PI 制御で目標減速度追従）— https://www.jstage.jst.go.jp/article/ieejeiss/142/11/142_1180/_article/-char/ja 。要点: 回生回路電流で減速度を制御、回生効率約11.3%。実験装置で量産車ではない。
8. ガソリン車・EV・HEV の電力消費の深層学習分析（alphaXiv 日本語版）— https://www.alphaxiv.org/ja/abs/2508.08034 。要点: 速度・加速度・トルク・回転数から電力を推定。トルク無し車には直接使えない【推察】。

### 3.2 エンジン発電と回生の分離
9. 筑波大学 博士論文「ハイブリッド自動車の充放電収支の補正…」（森田賢治、2024）— https://tsukuba.repo.nii.ac.jp/record/2013841/files/DA11444.pdf 。要点: 目次に実路・シャシダイナモ上の回生エネルギー差の補正が含まれる。精度未確認。本テーマに最も近い。優先して本文確認すべき【推察】。
10. Leeds 大学 Testing Method（Prius の OBD/CAN 計測手順）— https://archive.researchdata.leeds.ac.uk/57/2/Testing_Method.pdf 。要点: 電力符号はモータリング正・エンジン充電負。
11. ANL/ES/RP-67317（Argonne、Gen3 Prius 試験報告、2010）— https://publications.anl.gov/anlpubs/2010/06/67317.pdf 。要点: 回生とエンジン充電の分離値は検索で確認できず。
12. Measuring GenIII Prius energy (power) flow with OBD（PriusChat）— https://priuschat.com/goto/post?id=1650629 。要点: MG1・MG2・電池の PID から電力フローを導く議論。MG1 トルクの符号反転報告あり（未検証）。示唆【推察】: トルク PID は符号の整合チェック（車速・ペダル）が要る。
13. In-Situ Mapping and Analysis of the Toyota Prius HEV Engine（Argonne、SAE 2000-01-3096）— https://saemobilus.sae.org/content/2000-01-3096 。要点: トルクセンサ実装で運転戦略を示す。
14. Integration of AI and ML in regenerative braking for EVs: a review（PMC）— https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12507741/ 。要点: 制御側中心。CAN 観測からの事後分離はほぼ未開拓と見られる【推察】。
15. JRC142907（欧州委員会 JRC、PHEV の摩擦/回生比）— https://publications.jrc.ec.europa.eu/repository/handle/JRC142907 。要点: 比率はシャシダイナモで決定可と記載。具体比率は抜粋に無し。
16. Politecnico di Torino 学位論文（回生ブレーキ論理の逆解析）— https://webthesis.biblio.polito.it/24354/1/tesi.pdf 。
17. World Electric Vehicle Journal 17(2) 64（MDPI）— https://www.mdpi.com/2032-6653/17/2/64 。検索ヒットのみ。内容未確認。
18. 電力量回収率に関する InsideEVs フォーラム（Clarity）— https://www.insideevsforum.com/community/index.php?threads/regen-braking-questions-for-the-knowledgeable-clarity-drivers.3311/ 。要点: PHEV は電池が小さく満充電で回生が制限。示唆【推察】: SOC は説明変数になる。

### 3.3 日本語圏
19. 東京都環境科学研究所年報（2022）電費計測— https://www.tokyokankyo.jp/kankyoken/wp-content/uploads/sites/5/2022/12/2-1.pdf 。回生量の数値は抜粋に無し。
20. EV のエネルギー消費推定（FIT2024 M-011、回生/消費を分けた回帰）— https://www.ieice.org/publications/conference-FIT-DVDs/FIT2024/data/html/program/pdf/M-011.pdf 。精度未確認。
21. DEIM2016 EV エネルギー消費ログ DB（吉本ほか）— https://db-event.jpn.org/deim2016/papers/294.pdf 。題名のみ確認。
22. DEIM2022 EV エネルギーマップ（大橋ほか）— https://proceedings-of-deim.github.io/DEIM2022/papers/A41-3.pdf 。CAN 由来消費と ECOLOG 推定値の概形一致。
23. DEIM2023 道路データスキーマ（七里ほか）— https://proceedings-of-deim.github.io/DEIM2023/5c-9-2.pdf 。240トリップで空調等を除き区間ごとにおおむね一致。補機電力の分離が要る【推察】。
24. 通常走行時の走行抵抗計測（交通・物流部門大会 2016）— https://www.jstage.jst.go.jp/article/jsmetld/2016.25/0/2016.25_1125/_article/-char/ja 。
25. シリーズ式 HV と並列式 HV の比較（日本機械学会 2024）— https://www.jstage.jst.go.jp/article/jsmemecj/2024/0/2024_J112-02/_article/-char/ja 。回生効率の直接推定は扱わない。
26. NISSAN TECHNICAL REVIEW No.92— https://www.nissan-global.com/JP/TECHNICALREVIEW/PDF/TOPIC/NISSAN_TECHINICAL_REVIEW_92_Ja_SP2.pdf 。検索ヒットのみ。回生記述の有無は未確認。
27. くるまのニュース 新型リーフの電費テスト— https://kuruma-news.jp/post/93788 。強い減速で回生失効。示唆【推察】: 減速度と回生の関係は非線形。
28. みんカラ TNP 講座（CT200h、SOC/バッテリ電流）— https://minkara.carview.co.jp/summary/368/3058/ （類似 /369/3097/ との区別は未確認）。OBD で SOC・電流が見られるとの記述。

## 4. 統合アーキテクチャ（12）への反映点
- L1: 回生トルクが取れない車では、電池電力積分を「回生量の粗い代理」とするのは、エンジン停止（EV 走行）区間に限る。HEV 一般では分離前の値を減速度の代理に使わない【推察】。
- L2: 減速意図の特徴量は、ブレーキ/アクセル信号・車速微分を主とし、電池電力は補助とする【推察】。
- 満充電・低温・回生失効（強減速）で回生が弱まるため、SOC・温度を条件変数に入れる【推察】。

## 5. 課題・ギャップ
- 誤差値を持つ一次ソースが 0 件。全て抜粋のみ。
- ソース [3] は報告間で回収率が異なり（約15%／30%前後）、本文確認が必要。
- Clarity PHEV の約22%の一次出典は未発見。DOE/INL/Argonne 報告は未検索。
- CiNii・JSAE 論文 DB・JARI/NTSEL は未探索。

## 6. 次のアクション提案
1. ホスト許可後に [9]（筑波大博士論文）・[3]・[20] の本文を確認し、精度値を取る（I-01 解消後）。
2. 自前検証: 59 の Leaf ログで、電池電力積分から減速度への回帰を作る（B-66 と合流）。
3. 「Clarity 22%」の一次出典（INL/Argonne の PHEV 試験）を探す。
4. Toyota HV の MG2 トルク PID と SOC 差分による回生判定の再現性を、公開ログで確認する。

## 7. 参考文献
上記 3 の各 URL（すべて WebSearch の結果で実在を確認、本文は未読）。
