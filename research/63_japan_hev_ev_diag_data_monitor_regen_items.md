# 63. 日本向け HEV/EV の整備診断データモニタ・公開 PID/CAN 定義に現れる回生・モータトルク項目（B-58）

- 調査日: 2026-12-22
- 論点: 57 で未検索だった整備書・診断機（Techstream・MUT-III・Consult・HDS）のデータモニタ項目名、およびコミュニティ PID・公開 CAN 定義から、回生/モータトルクの外部可視性を確定する。「未検索」と「探して未発見」を区別する。
- 既存調査との関係: 57（全ソース）、52、51、58、59 は扱い済みとして再調査しない。Techstream の Regenerative Brake Torq / Rqst Regen Brake Torq、OVMS、iDoka、plaes/i-miev-obd2、Mode21/22 Prius PID、三菱 ID287 は既出。
- ソース件数: 新規（本文確認）7件／新規（抜粋のみ）16件／既出の再掲 9件。
- 確認方法: 本セッションでは WebFetch が全ホストで名前解決に失敗（I-01 継続）。GitHub の7件は raw.githubusercontent.com または git clone で本文確認。それ以外は WebSearch 抜粋のみ。
- 効く層: L0（信号取得・欠測検知）、L1（回生分離）、L2。

## 2. エグゼクティブサマリー

- 日本向け診断機のデータモニタで項目名を確認できたのは、三菱 i-MiEV の MUT-III（「Motor torque」「Regeneration limitation」）のみである（抜粋のみ。単位・符号は未確認）。Honda HDS・日産 Consult・マツダ・スバルは「探して未発見」。
- Gen2 Prius の修理書ミラーに REGEN EXEC TORQ（0〜186 Nm）、MG2 TORQ（−500〜500 Nm）の記載がある（抜粋のみ・出典文書の特定は不確実）。
- Honda IMA（CR-Z/Insight）の逆解析資料に、ECM→DMCM のトルク指令 ID 0x115（int16、0.02 Nm/LSB、負が回生）と BECM の充電/回生電力制限 ID 0x179 の記述がある（本文確認。公式資料ではなく実車突合は未確認）。
- Leaf AZE0 の CAR-CAN には目標回生（0x1CB）、適用回生（0x1D5）、ABS トルクダウン要求（0x245）、回生電力上限（0x260）の定義がある（DBC コメントに推測表現を含む。59 で 0x1CB/0x1D5 のログ検証は未了）。
- iternio/ev-obd-pids と WiCAN の日系車種プロファイルに、回生/トルク PID は無い（探して未発見）。市販ドングル系からは電流の符号（負＝回生）しか得られない。
- 【推察】日本向け主力の HEV（トヨタ・ホンダ e:HEV・e-POWER）は、受動 CAN 上の回生定義が公開されておらず、57 の方針（回生は「あれば取る任意チャネル」、欠測時は補正無効）を維持するのが妥当である。

## 3. 主要知見

### 3.1 公開リポジトリ（本文確認）
1. Leaf CAR-can_AZE0.dbc — dalathegreat/leaf_can_bus_messages — コミュニティ — https://raw.githubusercontent.com/dalathegreat/leaf_can_bus_messages/master/CAR-can_AZE0.dbc — 0x1CA に BrakePressure1〜4・RegenBraking、0x1CB に TargetRegenBraking_TorqueRequest（11bit, Nm）、0x1D5 に AppliedRegenBraking_RegenTorque、0x245 に VDC_TorqueDownRequest（2.5 Nm/LSB）、0x260 に MotorRegenerationPowerMax（0〜50 kW）。コメントに「appears to be」等の推測がある。【推察】0x1CB と 0x1D5 の差は回生が制限された量で、満充電・低温・低μの区別に使える。
2. jamiejones85/honda-ima-reference — 個人 — 最終コミット 2026-12-09 — https://github.com/jamiejones85/honda-ima-reference — 0x115（ECM→DMCM）は B1〜B2 が int16 ビッグエンディアン、0.02 Nm/LSB、正がアシスト・負が回生、B7 にローリングカウンタとチェックサム。0x179 は B0〜B1 放電電力制限・B2〜B3 充電/回生電力制限（10 W/LSB）。公式ファームの解析と記載があり、実車ログとの突合は未確認。【推察】カウンタ/チェックサムは L0 の欠落検知に使える。
3. ilduganov/priidash — 個人 — 2011 — https://github.com/ilduganov/priidash — Gen2 Prius の受動 CAN は 0x030 がブレーキ、0x244 がアクセル、0x03B が HV 電流（12bit signed, ×0.1）・電圧。Mode21 の 61C3 応答から mg2Nm=0.125×(raw−0x0FA0) を復号。61C3 は 57 の Mode21 PID と同系統の可能性が高い。
4. HbirdJ/CAN-Translator — 個人 — https://github.com/HbirdJ/CAN-Translator — Prius の Brake Level（ID 0x30、係数 0.787）、高分解能速度（0xB4）等。回生・トルクは無い。0x30 は priidash と一致。
5. damienmaguire/Outlander-PHEV — Damien Maguire — https://github.com/damienmaguire/Outlander-PHEV — ID 0x287 の B0〜B1 前モータ・B2〜B3 後モータ・B4〜B5 発電機、0x2710 が 0 Nm、コメント上は ±200 Nm。57 の ID287 の補強（符号・オフセット）。走行ログ（SavvyCAN 形式）あり、符号の突合は未了。
6. iternio/ev-obd-pids — Iternio（ABRP） — 最終コミット 2026-10-17 — https://github.com/iternio/ev-obd-pids — 日系は honda/eny1.json と mazda/mazda6e.json（中国 Deepal 系）のみ。電池・距離・速度系が中心で、torque/regen/brake の PID は日系ファイルに無い（grep で確認）。探して未発見。mazda6e の電池電流は負が回生（約 −231.6 A）。
7. meatpiHQ/wican-fw vehicle_profiles — MeatPi — https://github.com/meatpiHQ/wican-fw — トヨタ（bz4x, corolla, hilux, rav4, sienna）、ホンダ（clarity-2018, prologue）、三菱（imiev, outlander）、日産（ariya, leaf）、スバル（outback）、マツダ（ez6）。電池・距離・燃料が中心で、日系に回生/トルク PID は無い。

### 3.2 整備書・診断機・メーカー資料（抜粋のみ）
8. i-MiEV Service Manual 2011「SERVICE DATA REFERENCE TABLE」（M.U.T.-III） — 三菱（第三者ミラー）— https://mmc-manuals.ru/manuals/i-miev/online/Service_Manual/2011/54/html/M154930080001600ENG.HTM — 項目31「Motor torque」、項目110「Regeneration limitation」。単位・範囲・符号は抜粋で切れており未確認。
9. Prius(2004) 修理書のデータリスト（ミラー）— Toyota — https://share.qclt.com/%E4%B8%B0%E7%94%B0%E6%99%AE%E7%91%9E%E6%96%AF%E5%8E%9F%E5%8E%82%E8%8B%B1%E6%96%87%E6%89%8B%E5%86%8CPDF%E6%A0%BC%E5%BC%8F/Repair%20Manual/04pruisr/05/21bpm/cidlitac.pdf — REGEN EXEC TORQ 0〜186 Nm、MG2 TORQ −500〜500 Nm。検索要約の根拠文書がこの URL か断定できない。
10. Gen2 Prius 診断レポート（PriusChat 添付）— https://attachments.priuschat.com/attachment-files/2017/04/122812_USBSeawolf2000_Gen2_Prius_10-28-15_US.pdf — 回生関連項目名が 57 の既出項目と並ぶ。新規性は低い。
11. PriusChat 投稿 — https://www.priuschat.com/goto/post?id=3322091 — 回生 PID はクルーズ回生中はゼロで、ブレーキ ECU の回生要求時に値が出るとの報告（単一投稿）。【推察】アクセルオフ回生は取れない可能性がある。
12. PriusChat「GenIII Prius Custom PIDs for Torque app」 — https://priuschat.com/goto/post?id=1522394 — MG2 torque、regen brake execution/request torque 相当を含むとの要約。57 と重複の可能性が高い。
13. PriusChat「Car Scanner Pro」 — https://priuschat.com/goto/post?id=3573000 — Gen5 Prius で強いブレーキ時に約200 A の回生電力表示との報告。確度は低い。
14. PriusChat「Complete List of Toyota OBD2 Parameter IDs」 — https://priuschat.com/goto/post?id=2966524 — タイトルのみ確認。内容未確認。
15. HSD HSI（scithings.id.au）— https://scithings.id.au/HSD_HSI.pdf — MG2 トルク上限は MG1 とバッテリ共有電流に依存するとの要約。【推察】回生量の特徴量は SOC・電流制限と併用が要る。
16. Honda「減速セレクター」— 本田技研工業 — https://global.honda/jp/tech/Deceleration_Selector/ — 摩擦ブレーキとの協調、満充電時も安定した減速との記載。HDS 項目名の記載なし。
17. Honda フィット ファクトブック 2013/09 p37 — https://www.honda.co.jp/factbook/auto/fit/201309/p37.pdf — 電動サーボブレーキと回生協調制御。CAN 項目の記載なし。
18. Nissan Technical Review 87（e-POWER 関連）— https://www.nissan-global.com/JP/TECHNICALREVIEW/pdf/topic/NISSAN_TECHINICAL_REVIEW_87_Ja_SP2.pdf — 題名のみ確認。Consult 項目の記載は不明。
19. Nissan Leaf CAN 解析（carhackingwiki）— https://nissanleaf.carhackingwiki.com/ — Target motor torque、Current regenerative torque の信号名があるとの要約。
20. Leaf Gen2 Tuning Guide（ECUTEK）— https://ecutek.atlassian.net/wiki/x/AQAnYw — target motor/regen torque のパラメータ言及（要約）。
21. Blitz「TL OBD アダプター ハイブリッド」— https://www.blitz.co.jp/new-product/tl_obdadapter_hybrid.pdf — トヨタ HV 専用の表示項目一覧があるが、回生項目の有無は未確認。
22. Outlander PHEV 2026 Brochure（カナダ）— https://www.mitsubishi-motors.ca/content/dam/mitsubishi-motors-ca/images/pages/vehicle-brochures/2026/26-Outlander-PHEV-Brochure-EN.pdf — パドルで回生段階を変更。【推察】段階値が CAN に出る可能性はあるが未確認。
23. Real-time battery diagnosis using CAN bus data and a smartphone — MDPI Energies — https://www.mdpi.com/1996-1073/17/22/5808 — HV のバッテリー診断。使用信号は未確認。

### 3.3 既出の再掲（件数のみ）
mynissanleaf CAN decoding（52）、priuschat 3582276（57）、oguchi-rd Gen2 PID（51）、leaf-obd ELM327（58）、Honda 回生協調 技術論文・Aisin 技報26号・モーターファン（57）、Colorado State Toyota CAN（52/53）、ToyotaSniffer（57）、dalathegreat/leaf_can_bus_messages（52/58/59）。ToyotaSniffer は HV ECU–MG 間が同期シリアルと CAN の混成で CAN ID・トルク定義なしとされ、57 の結論を補強する。

## 4. 統合アーキテクチャ（12）への反映点

- L0: 回生トルク・要求/実績・回生電力上限を車種別の任意チャネルとする方針（52・57）を維持。Honda 0x115/Leaf の カウンタ・チェックサムは欠落検知に使える【推察】。
- L1: 回生分離は、Leaf（要求−実績、0x1CB/0x1D5）と Honda IMA（符号付き指令）で可能性がある。トヨタ・e-POWER は未確認で、回生電流の符号（負＝回生）が代替になる。
- L2: 回生電力上限（0x179、0x260、LB_Charge_Power_Limit）は、回生が出ない原因（満充電・低温）の切り分けに使える【推察】。

## 5. 課題・ギャップ

- 本文を読めた診断機データモニタは無い（全て抜粋）。MUT-III の単位・符号は未確認。
- 未検索: マツダ MX-30/CX-60 PHEV、スバル e-BOXER、e-POWER（ノート/セレナ）、ホンダ e、レクサス HV の MG トルク PID、i-MiEV 受動 CAN（OVMS 以外）。取得不可のホスト: csselectronics.com、priuschat.com、mynissanleaf.com、ecrostech.com、scithings.id.au（I-01）。
- 探して未発見: Honda HDS、日産 Consult（e-POWER/Leaf）の項目名、Qiita/Zenn/note/みんカラ/価格.com の日本語個人解析、J-STAGE の実車 CAN 回生トルク計測。
- Honda IMA 資料と Leaf 0x1CB コメントは推測を含み、実車ログ突合が無い。

## 6. 次のアクション提案

1. I-01 解消後に MUT-III 表（項目31・110）と Blitz PDF を本文確認する。
2. projectgus/mitsubishi-outlander-phev-can-logs と damienmaguire/Outlander-PHEV の走行ログで 0x287 の符号・オフセットを自前検証する（59 と同手法）。
3. 未検索の e-POWER・マツダ・スバル・ホンダ e を検索する。
4. Honda IMA 0x115 のログ公開有無を確認する。

## 7. 参考文献リスト
3 節の URL（1〜23）と同一。
