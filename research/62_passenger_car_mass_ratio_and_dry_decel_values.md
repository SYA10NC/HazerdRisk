# 62. 乗用車の定員乗車質量比と乾燥路最大減速度の公表値

- 調査日: 2026-12-21
- 論点: B-57。55 の試算で未取得だった、乗用車の車両重量・総重量比と乾燥路の制動減速度の公表値を出典付きで集める
- 既存調査との関係: 55（JAF 定員乗車 +7〜16%、VW バン積載、DEKRA 摩耗タイヤ、R13-H 6.43 m/s²）、49、56（IEEE Access 2024 の質量推定、US12466371）は再要約しない。Parkers（55）、Kidambi（50）、NILIM ks087308（61）は既出
- ソース件数: 新規（本文確認）0件／新規（抜粋のみ）27件／既出の再掲 5件（Parkers=55、doaj 3829fbbe=55、US12466371=56、Kidambi=50、NILIM ks087308=61）
- 確認方法の注意: WebFetch は toyota.jp・mlit.go.jp・adac.de・nhtsa.gov・nature.com 等で名前解決に失敗した（I-01 継続）。全ソースは WebSearch の抜粋のみで、本文は未読。換算値は v²/(2d) による自前計算で、【推察】である。

## 2. エグゼクティブサマリー

- 国内メーカーの諸元表では、車両総重量は車両重量に乗員分を足した値になっている。トヨタの表で差は定員5で275 kg、定員7で385 kg（いずれも 55 kg×定員と一致、抜粋）。55 kg/人の規約は出典に明記が無く【推察】
- 定員乗車の質量比（総重量÷車両重量）は、ヤリス 1.23〜1.25、RAV4 1.16〜1.18、ノア/ヴォクシー HV 1.23、アルファード 1.18〜1.20（計算）。軽い車ほど比が大きい【推察】
- 国交省アセスメントの乾燥路 100 km/h 停止距離は 39.2〜44.4 m（2010年度、ABS 装備）。換算で約 8.7〜9.8 m/s²（約 0.89〜1.0 g）。ADAC では 100 km/h から 31〜33 m（スポーツ・小型）、換算 11.8〜12.3 m/s²
- 換算値は踏込みから立上りまでの区間を含むため、完全発達減速度より小さめに出る【推察】。SAE 2023-01-0616 は後期型20車種の平均減速度を約 0.871〜1.081 g と報告（抜粋）
- 乗用車で「質量＋X% → 制動距離＋Y%」を実測した新規の査読文献は見つからなかった。取れたのは軸荷重配分・重心の影響（Synák 2023）、タイヤ荷重感度（定性）、質量推定の手法論のみ
- 【推察】55 の試算の公称 a=8 m/s² は、乾燥路の公表値（8.7〜10 m/s²）より保守側。警報閾値には妥当だが、質量比 1.2 前後でも荷重感度が小さければ減速度の低下は数%に収まる可能性がある（未検証）

## 3. 主要知見（全て抜粋のみ）

### 3.1 質量比（サブ論点1）
1. トヨタ ヤリス主要諸元表。車両重量 1,090［1,180］kg、総重量 1,365［1,455］kg（［ ］は4WD）。定員5。https://toyota.jp/pages/contents/yaris/001_p_001/pdf/yaris_spec_202611.pdf 【推察】比 1.252／1.233
2. トヨタ RAV4 諸元表（2024）。ガソリン 1,570〜1,630 kg → 1,845〜1,905 kg、HV 1,670〜1,700 kg → 1,945〜1,975 kg。対応は並び順からの読み取り。https://toyota.jp/pages/contents/rav4/002_p_001/pdf/rav4_spec_202411.pdf 比 約1.16〜1.18
3. トヨタ ノア/ヴォクシー 福祉車両諸元（2026）。HV E-Four 7人で 1,690 kg → 2,075 kg。https://toyota.jp/pages/contents/noah/004_p_001/pdf/welcab/liftup/spec_202605.pdf 比 1.228
4. トヨタ アルファード特別仕様車諸元（2021）。7人乗りガソリン2WD 1,970 → 2,355 kg、HV 4WD 2,150 → 2,535 kg。https://toyota.jp/pages/contents/alphard/003_p_009/4.0/pdf/spec/alphard_special_spec_202104.pdf 比 1.195／1.179
5. ホンダ N-BOX 諸元表。定員4、車両重量は概ね 920〜1,020 kg。総重量は表の抽出が崩れ読めず。https://www.honda.co.jp/Nbox/common/pdf/nbox_spec_list.pdf 【推察】+55×4 の仮定で比 約1.22〜1.24
6. スズキ ワゴンR（二次情報）。ZL の車両重量 MT 750 kg／CVT 770 kg、定員4。メーカー一次ではない。https://www.kurumaerabi.com/catalog/suzuki/9-11044 総重量は未取得
7. iseecars（第三者スペック集）。2025 Corolla LE の curb 3,110 lb、"weight rating" 3,925 lb。サイトは GVWR と明示していない。https://www.iseecars.com/car/2025-toyota-corolla-specs 日本の総重量とは意味が違う（積載余裕を含む可能性）ため混ぜない【推察】
8. American Honda 2007 Fit 諸元（プレスリリース）。curb 2,432〜2,551 lb、定員5。https://hondanews.com/en-US/honda-automobiles/releases/release-038289ba6cfd8bd9199f65004c34c06f-2007-honda-fit-specifications

### 3.2 乾燥路の制動距離と換算減速度（サブ論点2）
換算は a=v²/(2d)、100 km/h=27.78 m/s（【推察/計算】）。
9. 国交省 自動車アセスメント ブレーキ性能（平成22年度）。100 km/h・乾燥路 39.2 m（CR-Z）〜44.4 m（パッソ）、全車 ABS。路面温度が規定を下回り短めに出た可能性の注記あり。https://www.mlit.go.jp/jidosha/anzen/02assessment/car_h22/result_brake.html 換算 9.84〜8.69 m/s²
10. 国交省 同（平成19年度）。乾燥路 39.7 m（ブレイド）〜43.0 m（ラッシュ）。2005年度のテストコース移転で年度間の単純比較に注意。https://www.mlit.go.jp/jidosha/anzen/02assessment/car_h19/list_brake.html 換算 9.72〜8.97 m/s²
11. ADAC プレスリリース。100 km/h から Mini One D 32.7 m、ポルシェ911 31.3 m、ジャンパー コンビ 47.8 m。試験日・手順は抜粋で未確認。https://presse.adac.de/meldungen/adac-ev/tests/top---der-mini-steht-nach-33-metern.html 換算 11.80／12.33／8.07 m/s²
12. AUTO BILD。良いブレーキは 100 km/h から約 37 m、40 m から危険と記す。https://www.autobild.de/artikel/15-autos-im-bremsentest-56709.html 換算 10.43／9.65 m/s²
13. Consumer Reports。60 mph→0 の乾燥路平均停止距離: 小型車 130 ft、小型SUV 132 ft、スポーツ 120 ft。会員制で本文未確認。https://www.consumerreports.org/car-safety/best-and-worst-braking-distances 換算 9.07／8.94／9.83 m/s²
14. Car and Driver（Yahoo 転載）。70 mph→0 を VBOX で計測、性能志向車は約 150 ft に集まる。https://autos.yahoo.com/short-stop-weve-added-brake-170000639.html 換算 約10.7 m/s²
15. Motor-Fan（JAF 二輪テスト）。乾燥路 100 km/h で 38.1 m（レブル250）。二輪であり乗用車の参考にならない。https://motor-fan.jp/?p=1628869
16. NHTSA ABS Performance Final Report。一定ペダル力の試験では乗用車は利用可能な付着を過小評価すると記述。https://nhtsa.gov/sites/nhtsa.gov/files/absperformancefinalreport.pdf
17. SAE 2023-01-0616（2023）。後期型20車種の平均減速度 約 0.871〜1.081 g、アスファルトはコンクリートより約 0.042 g 高い。https://saemobilus.sae.org/content/2023-01-0616 換算 8.54〜10.60 m/s²

### 3.3 質量・荷重の影響（サブ論点3）
18. Synák ら, Sci. Rep. 13:21072（2023）。同一質量でも軸荷重の偏り・重心位置の偏りが大きいほど制動減速度が低下する。数値は抜粋に無い。https://www.nature.com/articles/s41598-023-48083-8 【推察】総質量の推定誤差とは別に荷重配分由来の不確かさがある
19. TAC 2013 No.1 07（題名・著者は未確認）。乗用車の積載・非積載の制動で停止結果はほぼ同一、前軸ブレーキ力は約13.8 kN→約17.2 kN。条件不明。https://tac.uniza.sk/pdfs/tac/2013/01/07.pdf 【推察】荷重追従配分で乗用車の積載範囲では差が小さい可能性。単独では根拠にしない
20. Open Engineering 2020（軽商用バン制動試験）。重心が低く静的軸荷重が均等なほど減速度が高い。数値未確認。https://www.degruyterbrill.com/document/doi/10.1515/eng-2020-0024/html
21. SAE 741137（1974、軽トラック用タイヤ）。バイアスタイヤの乾燥路ピーク値は動的荷重に反比例。現代の乗用車には直接使えない。https://saemobilus.sae.org/content/741137
22. Wikipedia "Tire load sensitivity"（補助）。垂直荷重が増すと μ が低下、最大力は荷重の約0.7〜0.9乗とあるが一次ソースではない。https://en.wikipedia.org/wiki/Tire_load_sensitivity 【推察】0.8乗なら質量+10%で比減速度は約2%低下（自前算術）
23. Fathy, Kang, Stein, ACC 2008（題名は未確認）。RLS による質量推定と誤差範囲。https://skoge.folk.ntnu.no/prost/proceedings/acc08/data/papers/1307.pdf
24. US 特許 8493196。警報距離を自車質量と前方車両サイズの関数として調整。内容は題名のみ。https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8493196
25. SAE 2026-36-0339。商用車の ADAS 性能への荷重配分の影響（理論）。要旨未確認。https://saemobilus.sae.org/papers/theoretical-influence-load-distribution-adas-performance-commercial-vehicles-2026-36-0339
26. TRID 2742678（上記の補助）。https://trid.trb.org/View/2742678
27. Fleet News（2019、VW バン 500 kg 積載で制動距離増）。Parkers（既出）と同一試験の報道。https://www.fleetnews.co.uk/news/van-news/2019/02/11/braking-distances-increase-by-a-third-with-a-500kg-payload
- 既出の再掲: Parkers（55）、Kidambi（50）、doaj 3829fbbe（55）、US12466371（56）、NILIM ks087308（61）

## 4. 統合アーキテクチャ（12）への反映点
- L2（物理・制動モデル）: 質量の事前分布を「空車質量＋乗員 55 kg×人数」とする案。比は車重が軽いほど大きく、定員乗車で +16〜29%（計算）【推察】
- L3（閾値）: 公称減速度は乾燥路の公表値 8.7〜10 m/s² を上限の目安とし、警報用は保守側（55 の 8 m/s²）で妥当。荷重配分の不確かさ（Synák）は別途余裕に含める【推察】
- L5/L6: 乾燥路 100 km/h 停止距離 約 40〜44 m を、自前の制動ログ検証の基準にできる（国交省アセスメント）

## 5. 課題・ギャップ
- 本文確認 0 件。諸元表の総重量・数値は抜粋のみ。軽・セダンの日本向け総重量は未取得
- 乗用車の質量→制動距離変化の実測（NHTSA・ADAC・Thatcham・Euro NCAP の質量別）は見つからなかった
- FMVSS 135、JAF 四輪100 km/h 乾燥路、IIHS の停止距離は未取得（見つからなかった／未検索を区別: JAF・IIHS・FMVSS 135 は検索済みで未発見）
- 質量推定誤差が警報タイミングに与える感度の定量文献は未発見。IEEE Access 2024 本文が最有力

## 6. 次のアクション提案
1. toyota.jp・honda.co.jp・mlit.go.jp 等が許可されたら諸元表・アセスメント表を本文確認する（I-01）
2. 自前ログで 55 kg×人数の質量増加時の減速度差を検証する設計を 30 系の評価設計に足す
3. J-STAGE で「制動 減速度 質量推定」を個別検索する
4. 軽・セダンの総重量を車検証値で補う
5. 55 §3.4 の試算に公表値の幅（8.7〜10 m/s²）を感度として加える

## 7. 参考文献リスト
上記 3 章の URL（1〜27）。
