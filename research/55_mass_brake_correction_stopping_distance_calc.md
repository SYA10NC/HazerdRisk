# 55. 質量・ブレーキ状態補正が制動距離と警報タイミングに与える影響の自前計算設計

- 調査日: 2026-12-13
- 論点: B-48。質量増加・ブレーキ劣化・タイヤ状態による減速度低下が、停止距離と TTC 余裕をどれだけ変えるか。補正の優先度をどう決めるか
- 既存調査との関係: 49（CAN 推定・特許・Ford 2 件・MDPI 0.2/0.5 秒・What Car 低圧 +1.3 m・FMVSS138）、29（閾値設計）、48（μ過大推定 30% 許容）は扱い済みとして除外。本ファイルは「補正量の大きさ」の試算と、実測の補正幅の出典集めのみ
- ソース件数: 新規（本文確認）0件／新規（抜粋のみ）22件／既出の再掲 3件（rosap 34015＝10・49、R152 marklines＝48、FMVSS127 govinfo＝15）
- 確認方法の注意: WebFetch は dime.jp・rosap・mlit.go.jp・fmcsa.dot.gov・webharvest.gov・arxiv.org 等で名前解決に失敗した（ISSUES I-01 継続）。全ソースは WebSearch の検索抜粋のみで、数値は本文未確認

## 2. エグゼクティブサマリー

- 【推察】停止距離の制動部 v²/(2a) は減速度に反比例するため、減速度が x% 低下すると制動距離は 1/(1−x) 倍になる。10% 低下で +11%、20% で +25%、30% で +43%（式による計算）
- 自前試算（100 km/h、公称 a=8 m/s²、反応 1.0 s の仮定）: 減速度 −10% で制動距離 +5.4 m（TTC 相当 0.19 s）、−20% で +12.1 m（0.43 s）、−30% で +20.7 m（0.74 s）。比較して、反応時間 0.7 s から 1.5 s の差だけで 100 km/h では約 22 m（Green 2000 の区間値による）
- 実測の目安（全て抜粋のみ）: 定員乗車で制動距離 +7〜16%（JAF 系記事、60 km/h）、バンの 500 kg 積載で +19〜36% 前後（VW 系報道、報道間で食い違い）、摩耗タイヤの湿潤制動で +6〜25%（DEKRA・Continental・Consumer Reports）、大型ドラム車のフェード後に初期比 +67%（二次引用）
- 【推察】補正の優先度は、小型商用の積載質量 ＞ 摩耗・湿潤路 ＞ 乗用車の乗員質量 ＞ 低圧。反応時間の個人差・状況差が最大の不確実性で、質量補正はそれより小さい
- 過大推定（実際より制動できると見積もる）は警報が遅れる危険側。補正は保守側（性能を低めに見る）が妥当【推察】。出典付きの定量論は見つからなかった

## 3. 主要知見

凡例: 全て「抜粋のみ」。【推察】は本プロジェクトへの示唆。

### 3.1 式と規格・FCW の前提（サブ論点1）

1. **CAMP FCW 報告（Required Deceleration Model、DOT HS 809 925 系と推定）** — NHTSA/CAMP、2000年代前半、政府報告書 — https://rosap.ntl.bts.gov/view/dot/3661/dot_3661_DS1.pdf （報告番号との対応は未確認）
   - 事実: 0.39g の減速度レベルが最良と記され、FCW タイミングは運転者のブレーキ反応時間とブレーキ強度の2パラメータで構成されるという記述が抜粋にある
   - 示唆: 【推察】a_req=v_rel²/(2d) を 0.4g 前後の閾値と比べる設計の根拠。a が下がると同じ閾値でも余裕が減る
2. **UN R13-H（乗用車制動）日本語版・UNECE 版** — UNECE／国土交通省 — https://www.mlit.go.jp/jidosha/un/UN_R013H.pdf ／ https://unece.org/fileadmin/DAM/trans/main/wp29/wp29regs/2015/R13hr3e_.pdf
   - 事実（抜粋）: Type-0 試験は 100 km/h で停止距離 ≤ 0.1v+0.0060v²（m）かつ平均完全発達減速度 ≥ 6.43 m/s²。空車・積車の両方で適用。故障モードは 0.1v+0.0100v² かつ 3.86 m/s² 以上
   - 示唆: 【推察】6.43 m/s² は劣化の下限の目安、3.86 m/s² は故障時の下限シナリオ。100 km/h では 70 m（0.1·100+0.006·100²）で、公称 8 m/s² より厳しい側の規格値
3. **国交省 細目告示（制動装置）** — 国土交通省 — https://www.mlit.go.jp/jidosha/kijyun/saimokukokuji/saikoku_093_00.pdf ／ https://www.mlit.go.jp/jidosha/kijyun/saimokubetten/saibet_012_00.pdf
   - 事実（検索整理）: 保安基準第12条は独立 2 系統以上を要求し、細目告示は協定規則第13号等への適合で規定する。日本固有の数値は未取得
4. **UN R152（既出再掲）** — https://www.marklines.com/statics/unece/pdf_202006/R152e.pdf （48 既出）
   - 事実（抜粋）: 空車＝運行状態質量（運転者75 kg 含む）＋最大125 kg、積車＝最大質量まで。質量を空車〜最大質量で扱う規格上の根拠【推察】
5. **Green (2000) "How Long Does It Take to Stop?"** — Marc Green、2000、レビュー論文 — https://drivingresearch.pages.dev/catalog/green-2000-how-long-does-it-take-to-stop/ ／ https://visualexpert.com/Resources/prtgravity.html （二次サマリのみ）
   - 事実: 反応時間は期待あり約 0.70〜0.75 s、予期しない一般的な信号で約 1.25 s、驚愕で約 1.5 s
   - 示唆: 100 km/h で 0.7→1.5 s の差は約 22 m（計算）。補正（質量・劣化）より大きい
6. **NHTSA 1998 年ブレーキ試験（Consumer Braking Information、アーカイブ）** — NHTSA — https://webharvest.gov/peth04/20041017001951/http:/www.nhtsa.dot.gov/cars/testing/brakes
   - 事実: 軽量10台を軽積載と GVWR 積載、乾燥・湿潤で 62 mph から試験。数値は未取得。原報告書の候補 URL（未取得）: https://www.nhtsa.gov/sites/nhtsa.gov/files/braketst.pdf
7. **FMVSS 127（既出再掲）** — https://www.govinfo.gov/content/pkg/FR-2024-05-09/html/2024-09054.htm （15 既出）。AEB の制動開始 0.15g 定義等。本テーマへの直接数値は少ない

### 3.2 質量・劣化の実測幅（サブ論点2）

8. **JAF 系の定員乗車テスト（転載記事）** — Dime、年不明、二次報道 — https://dime.jp/genre/1469368/
   - 事実（抜粋）: 60 km/h・3回平均。軽 28.3→30.3 m（+7%）、セダン 26.9→30.6 m（+14%）、ミニバン 27.2→31.5 m（+16%）。％は本調査の計算。乗員質量の表記が記事内で食い違う（55 kg／70 kg）
9. **VW 商用車 500 kg 積載テスト（報道）** — Volkswagen Commercial Vehicles 系、2019 — https://www.fleetnews.co.uk/news/van-news/2019/02/11/braking-distances-increase-by-a-third-with-a-500kg-payload ／ https://vans.honestjohn.co.uk/van-news/miscellaneous/2019-02/majority-of-van-drivers-unaware-of-heavy-load-risks ／ https://www.parkers.co.uk/vans-pickups/advice/braking-distances/
   - 事実（抜粋）: 30 mph で最大 +36%、60 mph で約 +19%（約 5 m）。見出しは「約3分の1」。報道間で食い違い、方法論は未検証
10. **Skrucany ら (2020) Open Engineering** — 査読論文 — https://www.degruyterbrill.com/document/doi/10.1515/eng-2020-0024/pdf
    - 事実（抜粋）: N1 バンで積載質量と荷台位置を変えて制動減速度を測定。数値は未取得。本文を読む価値が高い
11. **フェード・ブレーキ寿命（FMCSA MCSAC 資料、弁護士事務所ページ）** — https://www.fmcsa.dot.gov/sites/fmcsa.dot.gov/files/docs/mission/advisory-committees/mcsac/426541/commercial-vehicle-lifecycle-brake-performance-how-it-impacts-roadway-safety.pdf ／ https://www.arnolditkin.com/trucking-safety/mechanical-failures/brakes/brake-fade/
    - 事実（抜粋）: 熱いブレーキで停止距離が約 50 ft 追加。60 mph でドラム初期 270 ft→15回制動後 450 ft（+67%）とする記載（原資料未確認）。大型車のみ
12. **Ontario Official Air Brake Handbook** — https://www.ontario.ca/document/official-air-brake-handbook/demands-brakes-while-driving
    - 事実（抜粋）: 停止距離は重量増加に比例し、速度 2 倍で必要制動力は 4 倍
13. **摩耗タイヤの湿潤制動** — DEKRA／Continental／Consumer Reports／What Car — https://dekra.com/en/weaknesses-of-worn-tires ／ https://www.continental.com/en/press/press-releases/2019-09-30-aquaplaning/ ／ https://www.consumerreports.org/tires/what-happens-to-performance-when-tires-are-worn-a8910439854/ ／ https://www.whatcar.com/news/new-vs-worn-tyres-how-they-compare/n25622
    - 事実（抜粋）: DEKRA は摩耗セットで +16〜18%（100 km/h）、Continental は 80 km/h で新品 25.8 m→溝 3 mm 31.0 m（約 +20%）、Consumer Reports は平均約 30 ft 長いが低走行では約 6% 低下。銘柄差が大きい
14. **JAF 溝深さ別試験（報道）** — carview!、年不明 — https://carview.yahoo.co.jp/news/detail/81905ae1b920b21b6aa6aa30a7c09ea0f4f524f5/?mode=top ／ https://bestcarweb.jp/feature/column/1300470
    - 事実（抜粋）: 溝 3.1 mm で約 1.7 倍、別記事で 1.5 倍。倍率が食い違うため JAF 原典確認が必要
15. **パッド摩擦係数と AEB（シミュレーション）** — UMP、2024 — https://journal.ump.edu.my/index.php/ijame/article/view/10120
    - 事実（抜粋）: 湿潤路で摩擦係数 0.24 では衝突を回避できなかった。実測ではない
16. **1954 Commercial Motor 記事（歴史的）** — https://archive.commercialmotor.com/article/12th-november-1954/56/effects-of-load-and-gradient-on-braking
    - 事実（抜粋）: 20 mph から空車約 45 ft、満載約 80 ft。重量比に概ね追従。参考のみ

### 3.3 誤補正の危険側リスク（サブ論点3）

17. **SAE 2024-01-2992 都市 AEB の距離推定・摩擦係数の誤差許容** — SAE、2024 — https://saemobilus.sae.org/papers/enhancing-urban-aeb-systems-simulation-based-analysis-error-tolerance-distance-estimation-road-tire-friction-coefficients-2024-01-2992（抜粋のみ、数値未取得）
18. **質量適応型 AEB（AEKF による時変質量推定）** — IEEE Access、2024 — https://doaj.org/article/3829fbbe8f4e466d9d708f93484bdc80（抜粋のみ）
19. **国内の重量定義** — https://kuruma-news.jp/post/306181 。車両重量は運行に必要な装備を含み、車両総重量は最大定員を加えた重量（抜粋）
- 事実: 質量・制動性能の過大推定の危険性を定量化した出典は見つからなかった
- 【推察】過大推定は警報遅れ、過小推定は早期警報・誤警報。a_req を固定減速度で判定する方式では質量は直接効かない

## 3.4 自前計算（全て【推察】）

前提: v=100 km/h（27.8 m/s）、公称減速度 a₀=8 m/s²、反応 1.0 s。停止距離 = v·t + v²/(2a)。

| 減速度低下 | 制動距離 | 増加分 | 制動部の増加率 | TTC 換算 |
|---|---|---|---|---|
| 0% | 48.2 m | 0 | 0% | 0 |
| −10% | 53.6 m | +5.4 m | +11% | 0.19 s |
| −20% | 60.3 m | +12.1 m | +25% | 0.43 s |
| −30% | 68.9 m | +20.7 m | +43% | 0.74 s |

- 質量はおおむね減速度ではなく制動力が一定のとき a∝1/m に効くが、制動力は荷重とともに増える車種もあるため、実測（+7〜16% 等）とこの式を直結しない
- 補正を入れない場合、減速度 −20% で警報が約 0.4 秒遅い相当。MDPI 2022（49）の 0.2 秒・0.5 秒と桁が合う【推察】

## 4. 統合アーキテクチャ（12）への反映点【推察】

- L5: 補正係数は「保守側へ離散化」（例: 小型商用の積載検知時のみ警報を 0.2〜0.4 秒前倒し）。連続補正は実車評価が無く避ける
- L1: 質量推定（49）の優先は小型商用。乗用車は乗員数が取れなければ補正しない
- L5/L6: 感度分析（a −10/−20/−30%、反応 0.7〜1.5 s）を評価条件に入れる。補正の効果は反応時間の個人差に埋もれる可能性
- L2: 低圧・摩耗は可用性フラグとして持つだけにする

## 5. 課題・ギャップ

- 全て抜粋のみ。減速度低下率（フェード・低圧・パッド摩耗）の実測%は未発見
- 乗用車の質量比（空車〜満載）の一次資料、乾燥路最大減速度の公表値、日本の細目告示の数値は未取得
- 質量推定誤差と警報遅れの感度を扱った論文は未発見。ISO 15623 附属書の数値は有料で未確認

## 6. 次のアクション提案

1. ドメイン許可後、JAF 原典・Skrucany 2020・NHTSA brakes 試験の本文で数値を確認する
2. 3.4 の計算を、30 の評価設計に感度分析として組み込む（スクリプト化）
3. 乗用車の質量比を車検証の公表値（車両重量・総重量）から算出する
4. 小型商用の積載検知（49 の軸重・RLS）と L5 前倒しの組合せを、公開データで検証する
5. ISO 15623・UN R157 の減速度前提を確認する

## 7. 参考文献リスト

3 章の各 URL を参照。クエリ（要約）: FCW required deceleration 0.4g、UN R13-H stopping distance、積載 制動距離 JAF、worn tires wet braking DEKRA、brake fade stopping distance、van payload braking distance。
