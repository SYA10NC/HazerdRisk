# 56 日本語文献・特許による質量/制動力推定と AEB 閾値補正の再検索（B-49）

調査日: 2026-12-14
論点: 日本語の技報・学会文献・特許に、質量（積載量）・制動力の推定と AEB/衝突警報の閾値補正を結びつけたものがあるか。49 は日本語学術文献ゼロだった。

既存調査との関係: 49・39・42・55 の全ソースは除外。49 の「日本語学術文献ゼロ」の再確認が目的。
ソース件数: 新規（本文確認）0件／新規（抜粋のみ）29件／既出の再掲 4件。全て検索結果の抜粋のみ。arxiv.org・www.jstage.jst.go.jp・www.nilim.go.jp・www.mlit.go.jp・patents.google.com 等は WebFetch で名前解決不可（ISSUES I-01 継続）。

## 2. エグゼクティブサマリー
- 質量・積載量推定と AEB/警報閾値の補正を直接結ぶ日本語の学術文献・技報は、9＋6＋11クエリ（3系統）で見つからなかった。49 の結論は覆らない。ただし「存在しない」ではなく「検索エンジン経由で出なかった」にとどまる（日野・いすゞ・ふそう・UD の技報は検索に出ず、J-PlatPat・CiNii は直接検索できていない）。
- 特許側には構造が合うものがある（いずれも抜粋のみ）。US20140244120A1 はトルク差から質量を算出して衝突警報距離を調整するとされる。US7983828B2（Hino 関連とされる）は軸荷重から制動制御パターンを選ぶとされる。US20150158471A1 は液温によるブレーキ昇圧遅れを作動タイミングに反映するとされる。WO2017076436A1 はホイールスリップから制動力能力を推定して AEB 戦略を適応するとされる。日本の出願人と確認できたのは Hino 系のみ。
- 日本語の周辺文献は路面μ推定（機械学会交通・物流部門大会、三菱電機技報）と、取締り用途の車両重量推定（国総研）に偏る。
- 国交省の AEB 資料は規定の試験条件の記述が中心で、実走行の質量変動を補正する記述は抜粋では確認できなかった。

## 3. 主要知見（全て抜粋のみ。要点は検索結果の記述）
### 3.1 学術・公的資料
1. 交通・物流部門大会講演論文集 2021 PS2-16、制動時の摩擦係数データベースとタイヤ荷重率による車両状態把握（シミュレーション）。https://www.jstage.jst.go.jp/article/jsmetld/2021.30/0/2021.30_PS2-16/_article/-char/ja 示唆: 【推察】質量でなくμ側の知見。
2. 同 2022 PS2-15、制動で路面μを推定し非線形コントローラで衝突回避。路面の不確かさが性能に影響とされる。https://www.jstage.jst.go.jp/article/jsmetld/2022.31/0/2022.31_PS2-15/_article/-char/ja 示唆: 【推察】推定誤差を閾値余裕に織り込む必要性の傍証。
3. 同 2008 No.107（内容未確認）。https://www.jstage.jst.go.jp/article/jsmetld/2008.17/0/2008.17_107/_article/-char/ja
4. 同 2011 No.95、積載条件を変えた大型トラックの急制動試験とされる（隊列走行用）。減速度推定や AEB 補正の有無は抄録から不明。https://www.jstage.jst.go.jp/article/jsmetld/2011.20/0/2011.20_95/_article/-char/ja 示唆: 【推察】積載による制動性能変動の実測データの可能性。本文確認が要る。
5. 高知工科大 岡研（2009頃）、通常走行域の駆動力とスリップ率の傾きから摩擦係数を推定。https://www.lab.kochi-tech.ac.jp/oka-lab/society/ron_pdf/okalab20090803_119.pdf
6. IATSS Review 33-4（2008）、衝突被害軽減ブレーキの評価。走行速度に応じて作動タイミングを変える検討。質量・劣化推定は含まれない。https://www.iatss.or.jp/entry_img/33-4-06.pdf
7. 国交省資料（静止車両50km/hから衝突速度20km/h以下などの要件の記述）。https://www.mlit.go.jp/jidosha/content/001875311.pdf ほか https://www.mlit.go.jp/jidosha/content/001875070.pdf 、https://www.mlit.go.jp/jidosha/content/001875240.pdf 、https://www.mlit.go.jp/jidosha/content/B113.pdf 、https://www.mlit.go.jp/report/press/content/001487786.pdf 、試験方法（TTC 定義等）https://www.mlit.go.jp/jidosha/anzen/02assessment/data/h27_sankou3_10.pdf 、UN-R13 邦訳 https://www.mlit.go.jp/jidosha/un/UN_R013_07.pdf（内容未確認）。示唆: 【推察】試験は規定条件で、実走行の質量変動は規格の外と読める。
8. 三菱ふそう 2023 講演資料（国交省掲載）、ABA6 はミリ波レーダー＋カメラ、質量推定の記載は確認できない。https://www.mlit.go.jp/jidosha/anzen/02assessment/data/r5_2_2_2.pdf
9. 広島大・福山通運（JST、2024）、大型トラック AEBS は居眠り運転では効果が限定的と報告とされる。https://scienceportal.jst.go.jp/newsflash/20241029_n01/
10. Applied Sciences 2026、多軸大型トラックの軸重計測と AI による制動距離予測（日本発でない）。https://www.mdpi.com/2076-3417/16/3/1547

### 3.2 報道
11. 日野 PCS の沿革（2003年実用化、2010年大型標準装備等とされる）。https://car.watch.impress.co.jp/docs/news/654483.html 、https://bestcarweb.jp/fullload/1628465
12. UDトラックス トラフィックアイブレーキ（ミリ波、積載推定の記載なし）。https://www.logi-today.com/28600
13. 日本通運・アドヴィックス・スマートドライブが車両挙動から実重量を推定する実証とされる。https://bestcarweb.jp/?p=1481154

### 3.3 特許（抜粋のみ。出願人・年は多くが未確認）
14. US7983828B2 Automatic brake control device（Hino 関連とされる）。軸荷重で重量を取得し制御パターンを選ぶ。https://patents.google.com/patent/US7983828B2/en
15. US20150158471A1 / EP2860076A4 Automatic braking control device（Hino 系とされる）。液温が低いほど昇圧が遅いことを踏まえ、衝突予測時間の閾値以下での昇圧開始タイミングを制御。https://patents.google.com/patent/US20150158471 、https://patents.google.com/patent/EP2860076A4/en
16. US20140244120A1 Vehicle Mass Computation（出願人不明）。トルク差から質量を算出し衝突警報距離を調整。https://patents.google.com/patent/US20140244120
17. WO2013150600A1 / JP6156364B2 Collision avoidance support（段階的な警報ブレーキ→本ブレーキ。質量・制動力の記載は抜粋になし）。https://patents.google.com/patent/WO2013150600A1/en 、https://patents.google.com/patent/JP6156364B2/en
18. JP7512883B2 先行車の減速可能性で警報時期を変える追突警報。https://eureka.patsnap.com/patent/JP7512883B2
19. WO2017076436A1 ホイールスリップから制動力能力を推定し AEB を適応（日本企業ではない可能性が高い）。https://patents.google.com/patent/WO2017076436A1/en
20. 米国特許 12466371（牽引質量に応じた AEB 調整、5000kg の閾値例とされる）。https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12466371
21. 米国特許 10618507（制動時平均減速度を環境条件で補正する監視とされる）。https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10618507

### 3.4 既出の再掲（49・48・21）
国総研 tnn0873（路側連携の重量推定。https://www.nilim.go.jp/lab/bcg/siryou/tnn/tnn0873pdf/ks087306.pdf ）、JP2021092431A（https://patents.google.com/patent/JP2021092431A/ja ）、三菱電機技報 2010（https://www.giho.mitsubishielectric.co.jp/giho/pdf/2010/1009112.pdf ）、自動車技術会論文集 41-6（https://www.jstage.jst.go.jp/article/jsaeronbun/41/6/41_6_1231/_article/-char/ja ）。

## 4. 統合アーキテクチャ（12）への反映点
- L1: 質量・μ・ブレーキ状態の推定は日本語文献でもμが主で、質量は取締り用途が中心。【推察】L1 で質量・μを推定して信頼度付きで L3 に渡す設計は、閾値補正まで踏み込んだ公開根拠が特許（抜粋）にしかない。
- L5（警報閾値）: 特許 16・19 の構造（質量→警報距離、制動力→AEB 戦略）が設計の先行例になり得る【推察】。実車評価は未発見。
- L3/L6: 推定誤差の閾値への織り込み（2）が必要【推察】。

## 5. 課題・ギャップ
- J-PlatPat・CiNii・各社技報バックナンバーを直接検索できていない（動的サイト、ホスト拒否）。
- 特許の出願人・年・請求項を未確認。日本の出願人と確認できたのは Hino 系のみ。
- 本文確認ゼロ。12件以上の目安は満たすが全て抜粋のみ。

## 6. 次のアクション提案
1. www.jstage.jst.go.jp・www.nilim.go.jp・www.mlit.go.jp・patents.google.com・cir.nii.ac.jp を許可し、4・14〜16 を本文確認する。
2. J-PlatPat で「車両質量 推定 衝突被害軽減」を人手検索し、出願人別に整理する。
3. 日野・いすゞ・ふそう・UD の技報バックナンバー一覧を各社サイトで確認する。
4. 16 の出願人・年・請求項を確認し、12 の L5 に先行例として引く。

## 7. 参考文献リスト
上記 3 節の URL（全て WebSearch 結果で実在を確認。WebFetch は不可）。
