# 61. 選択横加速度の百分位分布・ESC 規格条件・乾燥路限界の公表値

- 調査日: 2026-12-20
- 論点: B-61。60 で未取得だった、乾燥路限界・ESC 介入・実走（自然運転）での選択横加速度の百分位を出典付きで確定する
- 既存調査との関係: 50・60（UMTRI Rollover 1999、FR-2000-06-01、NHTSA 812444、jsheld 左折論文、Chalmers、shinshu-u 等）は扱い済みとして再要約しない
- ソース件数: 新規（本文確認）0件／新規（抜粋のみ）31件／既出の再掲 3件（SAE 2021-01-0889=60、jste 8_A_291=60、mlit saibet_012_00=55）
- 確認方法の注意: WebFetch は doaj.org・arxiv.org・nap.edu・vtti.vt.edu・cornell.edu・gpo.gov・nhtsa.gov・mlit.go.jp・nilim.go.jp・jstage 等で名前解決に失敗した（I-01 継続）。全ソースを WebSearch の抜粋のみで確認し、本文は未読。数値は抜粋に明記されたものだけを書く

## 2. エグゼクティブサマリー

- 目標だった「選択横加速度の95/99パーセンタイル」の数値は、出典付きでは確定できなかった（未発見ではなく本文未確認）。最も近いのは Xu ら2015（四川の高速道路12本、10/15/50/85/90パーセンタイルを報告。数値は抜粋に無く、95/99は無い）
- SHRP2 左折のプール後横加速度ピークは約0.315 g（SAE 2021-01-0889、抜粋）。百分位ではなくピーク値
- FMVSS 126 の合否基準はヨーレート減衰（SWD 終了1秒後に第1ピークの35%以下、1.75秒後に20%以下）と横変位であり、横加速度の上限値ではない（抜粋）。試験は0.3 g 時の操舵角を基準 A とし、0.5 g までランプする（CarSim 解説、抜粋）
- ESC 介入の横加速度・ヨーレート・スリップ角の閾値は公開出典が見つからなかった。特許は閾値が車種ごとのチューニング値であることを示唆する（数値なし）
- 乾燥路スキッドパッド値は乗用車で概ね0.93〜1.18 g、Sprinter バンで約0.6 g（雑誌系記事の抜粋）。公道の通常走行とは別物【推察】
- 日本語では道路構造令の f・R の式、国総研・J-STAGE の曲線部走行資料が候補だが、数値は未確認
- 自前で百分位を出す最有力は IEEE DataPort の SHRP2 Surface Accelerations Reference（CSVの中身は未確認）

## 3. 主要知見（全て抜粋のみ）

### 3.1 実走・自然運転での横加速度
1. Xu ら, "An Experimental Study on Lateral Acceleration of Cars in Different Environments in Sichuan" (2015, DDNS). 12本の高速道路で実測、道路種別ごとに10/15/50/85/90%値と曲率回帰。数値は抜粋に無い。https://doaj.org/article/f29bb483ae04463790aaaa6ed8a49853 【推察】95/99は外挿が必要
2. 西南交通大学学報 2014 "Field Measurement of Automobiles' Lateral Accelerations". 2車線道路の最大横加速度が 8 m/s² 超との記述。最大値で百分位ではない。https://xnjdxb.swjtu.edu.cn/en/article/doi/10.3969/j.issn.0258-2724.2014.03.026
3. SAE 2024-01-2472（Flynn ら, 2024）SHRP2 右折の加速度プロファイル。13交差点、停止あり/なし別。数値は抜粋に無い。https://saemobilus.sae.org/content/2024-01-2472/
4. IEEE DataPort "Surface Accelerations Reference (SHRP2-NDS)". 縦加減速・横（左右）加速度プロファイルのCSV4本と変数辞書。https://ieee-dataport.org/documents/surface-accelerations-reference 【推察】百分位を自前集計できる可能性。CSVの中身（プロファイルか百分位か）は未確認
5. arXiv 2507.16839 "Summarizing Normative Driving Behavior From Large-Scale NDS Datasets"（2025）. 百分位が載るかは未確認。https://arxiv.org/html/2507.16839v1
6. Hallmark ら SHRP2 S2-S08D-RW-1（2015）農村2車線カーブの NDS 分析。https://cwims.intrans.iastate.edu/wp-content/uploads/2018/03/SHRP2_S2-S08D-RW-1.pdf 横加速度分布は抜粋に無い
7. NAP 22848 ch.11。攻撃的運転を、道路種別ごとの加速度閾値の超過時間割合で定義（閾値は農村2車線の加速度プール分布から設定）。https://www.nap.edu/read/22848/chapter/11 【推察】運転者別の超過率という枠組みは L3 に使える
8. Haselberger ら（2025, TR-F）62名の農村道路実験。自己申告の運転スタイルは加速度・ジャーク指標と相関し、個人差が大きい。統制実験で自然運転ではない。https://arxiv.org/abs/2402.13104v2
9. 高橋・赤松ら HQL 運転行動DB研究群（約2300トリップ、42カーブ等）。横加速度の百分位の数値は抜粋に無い。https://www.vtti.vt.edu/PDFs/ndrs-2012-abstracts/NDRS2012_Takahashi.pdf、https://ipsj.ixsq.nii.ac.jp/record/205423/files/IPSJ-Z82-5E-02.pdf、https://ipsj.ixsq.nii.ac.jp/record/215159/files/IPSJ-Z83-6T-07.pdf
10. 自動車技術会論文（2007）加加速度による減速〜旋回の解釈。数値なし。https://cir.nii.ac.jp/crid/1520853832932453760?lang=en
11. 特許 US12384244 系。自動速度制御の上限横加速度は主道路0.3 G、連絡路0.2 G（設計上限であり実測分布ではない）。https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12384244
- 既出の再掲: SAE 2021-01-0889（SHRP2 左折、プール後ピーク約0.315 g。60 既出）、jste 8_A_291（60 既出）

### 3.2 ESC 規格と限界値
12. 49 CFR 571.126（FMVSS 126）。S5.2.1 SWD 1秒後ヨーレート≤第1ピークの35%、S5.2.2 1.75秒後≤20%。GVWR 4,536 kg 以下が対象。https://www.law.cornell.edu/cfr/text/49/571.126
13. CarSim "FMVSS 126" 解説。80 km/h、操舵13.5 deg/s で0.5 g まで増加、基準操舵角 A は0.3 g 時、SWD は0.7 Hz＋500 ms ドウェル。https://carsim.com/downloads/pdf/fmvss_126.pdf 注意: 0.5 g は試験のランプ終了点で限界値ではない
14. NHTSA 最終規則 72 FR 17236（2007-04-06）。発効2007-06-05。https://www.govinfo.gov/content/pkg/FR-2007-04-06/pdf/07-1649.pdf
15. NHTSA Report 811633。SWD 等を乾燥アスファルトと低μ面で実施。https://www.nhtsa.gov/sites/nhtsa.gov/files/811633.pdf
16. Transport Canada TSD 126 Rev.3（2025）。https://tc.canada.ca/sites/default/files/2025-08/126_TSD_%20rev%20_3_CCV.pdf
17. UN R140／Regulation (EU) 2018/1592。試験条件の数値は抜粋に無い。https://eur-lex.europa.eu/eli/reg/2018/1592/oj/eng
18. 国交省 ESC・BAS 義務化方針（2010）。閾値なし。https://www.mlit.go.jp/report/press/jidosha07_hh_000070.html
19. Dang, DOT HS 810 794。単独事故の死亡事故が乗用車36%・LTV 63%減（抜粋）。https://crashstats.nhtsa.dot.gov/Api/Public/ViewPublication/810794
20. Euro NCAP Safety Assist v6.0（2013）に ESC 装着要件の節。https://cdn.euroncap.com/media/1572/euro-ncap-assessment-protocol-sa-v60.pdf
21. arXiv 2608.17779（自動運転レース向け ESC）。作動は基準ヨーレート・横滑り角との偏差が車速依存の閾値を超えたとき。量産車の閾値ではない。https://arxiv.org/pdf/2608.17779
22. 特許 US9014921。アンダーステア制御は時変デッドバンド外で作動、誤介入回避のため閾値は高めが通例。https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9014921
- 既出の再掲: mlit saibet_012_00（55 既出。ヨーレート定義のみ、試験値は未確認）

### 3.3 乾燥路限界（スキッドパッド）
23. Car and Driver 系記事: Corvette Grand Sport 1.18 g、E-Ray 1.01 g、スポーツセダン0.95〜0.99 g、GTI 0.95 g、Altima AWD 0.93 g。https://www.carscoops.com/2337661/corvette-skidpad-grip-c7-vs-c8/ 、Sprinter 約0.6 g は ISDA の引用 https://isdacenter.org/understanding-vehicle-capability-and-its-role-in-protective-driving/ 専用試験路・高性能タイヤの値で、一般道の標準タイヤより高い

### 3.4 日本の道路設計・曲線部（候補。数値未確認）
24. 国交省 道路構造令解説 kouzourei_3-4。最小半径は遠心力が摩擦で支えられることと乗り心地で定まり、式に f・i・R が現れる。f の値は未確認。https://www.mlit.go.jp/road/sign/pdf/kouzourei_3-4.pdf
25. 国総研 土木研究所資料 ks087308、ks066706。内容未確認。https://www.nilim.go.jp/lab/bcg/siryou/tnn/tnn0873pdf/ks087308.pdf 、https://www.nilim.go.jp/lab/bcg/siryou/tnn/tnn0667pdf/ks066706.pdf
26. J-STAGE EASTS Vol.11（11_1857）。事故多発S字カーブで操舵角が増えても横加速度が増えずアンダーステアと推定、との抜粋（URLとの対応は未確認）。https://www.jstage.jst.go.jp/article/easts/11/0/11_1857/_article/-char/ja
27. 国交省 ドラレコ映像指導マニュアル（案）。横加速度基準の記載は確認できず。https://www.mlit.go.jp/jidosha/anzen/03driverec/resourse/data/dora-houkoku2.pdf
28. IPSJ-Z80-6ZE-06。バス走行加速度から乗り心地の悪化を分析し運転手に通知。数値未確認。https://ipsj.ixsq.nii.ac.jp/record/189169/files/IPSJ-Z80-6ZE-06.pdf

## 4. 統合アーキテクチャ（12）への反映点【推察】
- L1: 横加速度・ヨーレート・操舵角から、ESC 規格の基準点（0.3 g、0.5 g）を相対指標の目安にできる
- L2/L3: 車種で乾燥路限界が0.6 g（バン）〜1 g 超と開くため、絶対閾値でなく車種別限界に対する比率で正規化する。比率の分母は諸元か、ESC/TCS 介入フラグが CAN にあればその介入点を限界ラベルとして使う
- L3: NAP 22848 型の「運転者別の閾値超過時間割合」を個人ベースラインに使える
- L5: 閾値は 61 で確定できないため、未確定として扱う

## 5. 課題・ギャップ
- 95/99パーセンタイルは未確定。本文・CSV 未確認
- ESC 介入の横加速度・ヨーレート偏差・スリップ角の閾値は公開出典なし。UN R140 の試験条件数値、JNCAP の ESC 評価、日本の細目告示の試験値は未確認
- 日本語の曲線部横加速度実測は候補のみ
- 検索未実施: J-STAGE・CiNii・JSAE の個別検索、SAE 本文、TRR、AAP

## 6. 次のアクション提案
1. ホスト許可後（I-01）に項目1・5・6・7・12・13 の本文を確認し、百分位・試験条件を表にする
2. 項目4の IEEE DataPort CSV を取得して、横加速度の95/99%を自前集計する
3. 実走 CAN ログ（公開）で、ESC/TCS 介入フラグ点灯時の横加速度分布を測る設計を作る
4. 道路構造令の f（設計速度別）を本文で確認し、設計横加速度との比較表を作る（B-62 として追加）

## 7. 参考文献リスト
3.1〜3.4 の URL（各項目に記載）を参照。探したクエリは WebSearch のみ（英語・日本語、SHRP2 lateral acceleration percentile、FMVSS 126 SWD、UN R140、ESC activation threshold、skidpad、曲線部 横加速度 等）。
