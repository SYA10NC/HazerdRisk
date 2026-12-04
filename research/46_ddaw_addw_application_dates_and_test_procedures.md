# 46. DDAW／ADDW の適用時期と試験法（B-14）

- 調査日: 2026-12-04
- 論点: EU の DDAW（2021/1341）・ADDW（2023/2590）の適用時期と試験手順を確定し、CAN のみ方式で満たせる要件を整理する。
- 既存調査との関係: 02 R1・R2（KSS≥8、感度40%超、ADDW は視線前提）と 04 R4・R5（法規一覧）は再要約しない。本稿は適用日の突合、試験手順の細部、UN 規則化（R182/R183）、日本の国内基準化、Euro NCAP の間接方式の扱いだけを扱う。
- 制約: eur-lex.europa.eu・arxiv.org は WebFetch で名前解決に失敗する（I-01）。以下の全ソースは WebSearch の抜粋・要約のみで確認した（本文は未読）。条項番号は二次情報からの転記であり、原文照合が済んでいない。
- ソース件数: 新規（本文確認）0件／新規（抜粋のみ）27件／既出の再掲 1件

## 2. エグゼクティブサマリー

1. 適用日は複数の二次ソースで一致した。DDAW は新型式 2022-07-06、全新規登録車 2024-07-07。ADDW は新型式 2024-07-07、全新規登録車 2026-07-07（Optalert、Eyeware、Smart Eye、service-public.gouv.fr など）。02 の「未確認」と 04 の記載に実質的な矛盾は見つからなかった。ただし一次法令本文（Annex II）では未確認である。
2. DDAW の検証試験は被験者10名以上、KSS 7以上の申告で真陽性とする（抜粋）。感度要件の表現には食い違いがあり（後述 §3 A-2）、原文で照合するまで 02 の記述は確定扱いにしない。
3. ADDW の警報条件は、20 km/h 超で作動し、50 km/h 以上は3.5秒、20〜50 km/h は6秒の視線逸脱で警報とされる（MONOist・ETSC 書簡の抜粋。条文本文は未確認）。
4. 2026年3月の WP.29 第198回会期で、DDAW が UN R182、ADDW が UN R183 として採択されたとする二次解説が複数ある。日本の保安基準も改正され、新型車は2031年9月から適用とする報道がある（国交省資料の要約は抜粋のみ）。【推察】視線型 DMS が国内でも標準化し、CAN のみ方式は法規適合の手段にならない。
5. Euro NCAP の DSM 手順（v1.1）は、2026年から間接のみの方式を加点対象外とする旨の記載が抜粋にある。CAN のみ方式は評価面でも不利である。
6. 本プロジェクトへの帰結: DDAW/ADDW は適合の対象ではなく、(a) 眠気側の評価プロトコル（KSS、10名、昼夜）の参照枠、(b) 作動速度域（65〜130 km/h など）の設計参照として使う。

## 3. 主要知見

### A. 適用時期の突合（サブ論点1）
| 規則 | 新型式 | 全新規登録車 | 確認 |
|---|---|---|---|
| 2021/1341（DDAW） | 2022-07-06 | 2024-07-07 | 二次3件が一致（抜粋） |
| 2023/2590（ADDW） | 2024-07-07 | 2026-07-07 | 二次6件が一致（抜粋） |

- M1/N1 と M2/M3/N2/N3 で日付が分かれるかは確認できなかった。GSR 2019/2144 Article 6 が M・N 区分に搭載を求めるとの要約があるが、報道には「乗用車・小型商用車のみ」とするものもあり割れている。【推察】日付は区分で分かれない可能性が高いが未検証である。
- 外れ値: IDIADA 報告書（Optalert 掲載）の抜粋に「全車両は2023年7月から」と読める記述があり、他と矛盾する。【推察】誤記または要約の取り違えの可能性が高い。
- 根拠条文: 2021/1341 の適用日は目次上 Article 6（本文未取得）。GSR Article 16 が Annex II の日付を参照し、Article 19 が発効（公布後20日）とされる（UK 保存版の抜粋）。

### B. DDAW の試験手順（サブ論点2、すべて抜粋のみ）
- 被験者は最低10名。警報が出れば合格、不合格なら技術サービスが最大2回再試験できる。
- KSS が警報の直前または直後に7以上なら真陽性。偽陰性は「最後に閾値未満の評価をしてから10分以内に警報なし」。KSS 以外の指標を使う場合は KSS 8 との同等性の証拠を要する。
- 起動は 70 km/h 超（3.1.4）、通常動作は 65〜130 km/h（3.1.5）、起動から監視開始まで5分未満の遅延を許容。
- A-2【食い違い】感度要件は「平均40%超または90%信頼区間下限20%超」（02 と整合する要約）がある一方、別の抜粋には「15分以下の間隔で35%以上、間隔が長いシミュレータで45%以上」とする調整値があり、帰属が曖昧である。Ahlström ら2025 の紹介文は「95%超の被験者で感度20%超」と書く。原文照合まで確定しない。
- 偽警報専用の試験は見つからなかった。【推察】偽警報率の上限が規則にない点は 02 の指摘どおりで、本プロジェクトの独自 KPI が必要である。
- Ahlström ら2025（J Sleep Res）は、プロのトラック運転者24名、昼夜各180 km の実路試験で KSS≥8 が DDAW 検証に適すると結論した（抜粋）。

### C. ADDW と CAN のみ方式の限界（サブ論点3、すべて抜粋のみ）
- 規則は長い視覚的注意散漫を対象とし、技術中立の前文はあるが、視線方向の監視が中核である。視線以外で適合できるとする規定・解説は見つからなかった。
- 警報条件: 20 km/h 超で作動、50 km/h 以上で3.5秒、20〜50 km/h で6秒（MONOist 報道と ETSC 書簡の6秒の記述が整合。条文本文は未確認）。
- 国内: 国交省資料の要約では、保安基準改正は2026-09-30公布、新型車の適用は2031-09、継続生産車は2033-09、トラック・バスも対象とされる（要約のみ、PDF 本文は未読）。
- Euro NCAP: 長い脇見の判定窓は3〜4秒、短い脇見は累積で扱う（SD 202 v1.2 の抜粋）。ADDW より範囲が広い。

## 4. 統合アーキテクチャ（12）への反映点
- L6（警告出力）: 起動条件と作動速度域（70 km/h 超で起動、65〜130 km/h）を眠気系の警告の既定値の参照にできる【推察】。
- L0〜L2: 2026-07 以降の新車では DDAW/ADDW の警報状態が CAN に出る可能性があるが、フラグの有無は車種依存で未確認である。出ていれば L2 のラベル・補助特徴に使える【推察】。
- 評価（L6 検証）: 10名以上・昼夜・KSS 評価の枠を「眠気側の最低限の評価計画」として採る。
- 位置づけ: CAN のみ方式は法規適合ではなく、旧型車・後付け用途の補助層とする。12 の更新履歴への追記は、原文確認後に行う（今回は見送り）。

## 5. 課題・ギャップ
1. 一次法令本文（2021/1341・2023/2590 の適用日条文、Annex II、Annex I Part 2）は未読。boe.es の PDF が別経路になりうる。
2. 感度要件の表現の食い違い（A-2）が未解決。
3. UN R182/R183 の発効日は二次情報のみ（「2027-01-01」とする要約もあり出典未確認で不採用）。
4. 国交省の「代替基準」の有無、M/N 区分別の日付が未確認。
5. 日本語ソースは国交省関連の要約を除き乏しい。

## 6. 次のアクション提案
1. boe.es の 2023/2590 PDF（https://www.boe.es/doue/2023/2590/L00001-00017.pdf）など別経路で、Annex を読む試行をする（I-01 の影響を受けない可能性）。
2. UNECE の WP.29/2026/39 と R183 原文で、警報時間・合格基準を確認する。
3. 国交省 002024951 の本文を確認し、国内の適用範囲と代替基準を確定する。
4. TRL PPR2068 と IDIADA ADAS2302005 の本文を確認する。
5. 保有車両の CAN で、DDAW/ADDW 警報フラグの有無を調べる項目を B-17 系に追加する。

## 7. 参考文献リスト（すべて抜粋のみ。◆は既出）
適用時期
- Optalert, EU GSR DDAW compliance — https://www.optalert.com/eu-gsr-ddaw-compliance/
- IDIADA, Driver Drowsiness Metrics for DDAW and Euro NCAP, 2023 — https://www.optalert.com/wp-content/uploads/2023/05/IDIADA_ADAS2302005_REPORT_Driver-Drowsiness-Metrics-for-DDAW-and-Euro-NCAP-1.pdf
- Eyeware, ADDW Explained — https://eyeware.tech/blog/addw-eu-driver-distraction-warning-eye-tracking/
- alwaycare, DDAW vs ADDW — https://www.alwaycare.com/blog/EU-GSR-Compliance-Guide-Driver-Monitoring-Systems-DMS-Fatigue-Detection-Mandates_b37042
- Smart Eye, DDAW and ADDW Systems Are Now Mandatory — https://smarteye.se/blog/what-to-know-about-ddaw-and-addw-systems/
- Smart Eye, 4 Key Things about the New ADDW Regulation — https://smarteye.se/blog/4-key-things-about-the-new-addw-regulation/
- service-public.gouv.fr, Normes européennes — https://www.service-public.gouv.fr/particuliers/actualites/A18954?lang=en
- ACL, 記事 — https://autotouring.acl.lu/?p=9145
- AutoScout24.nl, 記事 — https://www.autoscout24.nl/informeren/autonieuws/sinds-7-juli-zit-het-meest-irritante-systeem-verplicht-in-elke-nieuwe-auto/
- The Next Web, GSR phase two — https://thenextweb.com/news/eu-vehicle-safety-rules-gsr-phase-two
- legislation.gov.uk, 2019/2144 Article 19（UK 保存版）— https://legislation.gov.uk/eur/2019/2144/article/19/2020-12-31/data.pdf
- EEA-Lex 2021/1341 — https://www.efta.int/eea-lex/32021R1341
- EEA-Lex 2023/2590 — https://www.efta.int/eea-lex/32023r2590

DDAW 試験・UN 規則化
- UNECE press, New UN regulation to prevent fatigue-related crashes — https://unece.org/media/transport/Vehicle-Regulations/press/412103
- Lovguiden, UN Regulation 182 — https://www.lovguiden.dk/en/det-offentlige/eur-lex-eu-tidende/2026-11-13-un-regulation-182-new-global-rules-for-drowsiness-warnings-in-vehicles
- GlobalAutoRegs, DDAW proposal — https://globalautoregs.com/modifications/2675
- UNECE GRSG-2025-50 — https://unece.org/sites/default/files/2025-10/ECE-TRANS-WP.29-GRSG-2025-50e.pdf
- Euro NCAP SD 202 v1.1 — https://cdn.euroncap.com/cars/assets/sd_202_driver_monitoring_test_procedure_v11_58ce3b3a54.pdf
- Ahlström ら, J Sleep Res, 2025 — https://onlinelibrary.wiley.com/doi/10.1111/jsr.14259
- TRL PPR2068, 2025 — https://www.trl.co.uk/uploads/trl/documents/PPR2068-Driver-Fatigue-and-Attention-Monitoring_1.pdf

ADDW・国内
- Council ST-11895-2023-ADD-1 — https://data.consilium.europa.eu/doc/document/ST-11895-2023-ADD-1/en/pdf
- ETSC, Letter on ADDW, 2023 — https://etsc.eu/wp-content/uploads/2023-01-18-ETSC-Letter-on-Concerns-ADDW-System-Requirements.pdf
- 国交省, 保安基準改正 — https://www.mlit.go.jp/report/press/content/002024951.pdf
- MONOist, DMS 義務化 — https://monoist.itmedia.co.jp/mn/spv/2610/01/news038.html
- Best Car Web — https://bestcarweb.jp/fullload/1646031
- Euro NCAP SD 202 v1.2 — https://cdn.euroncap.com/cars/assets/SD_202_Driver_Monitoring_Test_Procedure_v1_2_d3420cb629.pdf
- Lovguiden, UN Regulation 183 — https://www.lovguiden.dk/en/det-offentlige/eur-lex-eu-tidende/2026-11-13-un-regulation-183-global-rules-for-camera-based-driver-distraction-warnings
- ◆ Euro NCAP Safe Driving Driver Engagement Protocol v1.2（既出）— https://cdn.euroncap.com/cars/assets/Euro_NCAP_Protocol_Safe_Driving_Driver_Engagement_v1_2_ebce03a443.pdf
