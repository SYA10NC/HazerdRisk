# 59. EV-CANlogs の Leaf 走行ログによる回生信号の符号・スケール検証（B-58）

- 調査日: 2026-12-17
- 論点: 58 で未検証だった AZE0・ZE1 の回生関連信号（0x1DA・0x1D4・0x1CB 等）の符号を、公開生ログの電力収支（トルク×回転数 vs 電圧×電流）で確認する。
- 既存調査との関係: 58 §3.3（LeafLogs＝ZE0 の自前復号）、52（DBC 実態）、40（OBD 可視性）は扱い済みとして再調査しない。本稿は dalathegreat/EV-CANlogs の AZE0 24kWh ログと ZE1 62kWh ログが新規。
- ソース件数: 新規（本文確認）2件／新規（抜粋のみ）0件／既出の再掲 2件（GitHub のみで完結するテーマのため、12件の目安には届かない）
- 効く層: L0（信号の符号・周期）、L1（回生分離）。
- 確認方法: 本セッションでは arxiv.org 等は WebFetch 不可（I-01 継続）。GitHub は git clone で取得できたため、2リポジトリ（下記コミット固定）を直接読み、Python で復号した。解析スクリプトは自作で、リポジトリには載せていない（手順は §3.2 に記述）。

## 2. エグゼクティブサマリー

- 事実（自前解析）: ZE1 62kWh の走行ログ（EV-CAN、34,546 フレーム分の 0x1DA）を ZE1 DBC（signed）で復号すると、トルク正＝駆動、負＝回生で、機械出力と電池電力（V×I）の符号が整合した。LB_Current は駆動中が負、回生中が正である。
- 事実（自前解析）: 電力収支。駆動（機械出力10kW超の区間）で機械/電気＝0.915（絶対値）、回生（同）で電気/機械＝0.908。AZE0 24kWh ログでは 0.80・0.73（補機負荷を含むため効率として読めない）。
- 事実（自前解析）: 0x1DA の実トルクと 0x1D4 の指令トルクの平均差は 0.1〜0.3 Nm 程度で、指令と実績の符号・スケールが一致する。
- 事実（自前解析）: 0x1DA の周期は ZE1 の CSV タイムスタンプ（µs 想定）の中央値で約10.0 ms（1DA）で、DBC コメントの 10 ms と一致する。
- 事実: ZE1 の EV-CAN 上の 0x1CB は DBC で「Unknown」の別用途で、AZE0 の CAR-CAN の 0x1CB（回生トルク要求）とは別物。多くのフレームが 0 で、トルクではない。0x1D5・0x1CA・0x292（CAR-CAN）は全 Leaf ログに出現せず、**AZE0・ZE1 の 0x1CB/0x1D5 の符号は今回も未検証**。
- 結論: 回生の代理量としては EV-CAN の 0x1DA（実績）・0x1D4（指令）の負側が使え、検証済み。CAR-CAN の回生要求・実績は検証用ログが公開されていない。

## 3. 主要知見

### 3.1 使用データ（本文確認）
- dalathegreat/EV-CANlogs、固定コミット 2374e521eaca79e3d9e6ee38e730266f5fa91553（2026-11-29、clone で確認）。URL: https://github.com/dalathegreat/EV-CANlogs （ディレクトリ「Nissan LEAF」配下）
  - 62kWh/「Nissan leaf 62kwh driving , burst of acceleration v2.csv」（ZE1、EV-CAN、CSV）
  - 62kWh/EV-CANeplus1.log（ZE1、同形式の別走行）
  - 24kWh/AZE0w24kWhstock.log（AZE0、走行を含む）
  - 24kWh/ZE0w24kWhstock.log、Special Logs の ZE0・AZE0w40kWh・ZE0_Shift_P_D_ECO_N は静止（トルクほぼ 0）で収支評価に使えない
- dalathegreat/leaf_can_bus_messages、固定コミット 6eca0f8d2f2103412b160f241f7e14e9181fecad（58 と同じ）。URL: https://github.com/dalathegreat/leaf_can_bus_messages （EV-can_ZE1.dbc・EV-can_AZE0.dbc・EV-can_ZE0.dbc）

### 3.2 復号手順と結果（自前解析）
- 復号式（DBC どおり、Motorola・開始ビットが MSB）: 0x1DA トルク＝18|11 signed ×0.5 Nm、回転数＝39|15 signed rpm。0x1DB 電流＝7|11 signed ×0.5 A、電圧＝23|10 unsigned ×0.5 V。0x1D4 指令＝23|12 signed ×0.25 Nm。電力は直近の 0x1DB の V×I と 0x1DA の瞬時値を対にした。
- 結果:

| ログ | 世代 | 0x1DA 件数 | 駆動（トルク>5Nm）平均 機械/電気 kW | 回生（<-5Nm）平均 機械/電気 kW | 駆動 Σ機械/Σ電気（|P|>10kW） | 回生 Σ電気/Σ機械（|P|>10kW） |
|---|---|---|---|---|---|---|
| 62kWh driving burst v2 | ZE1 | 34,546 | +29.3 / −32.6 | −21.9 / +19.5 | 0.915 | 0.908 |
| EV-CANeplus1 | ZE1 | 29,224 | +30.8 / −33.6 | −7.8 / +6.5 | 0.925 | 0.842 |
| AZE0w24kWhstock | AZE0 | 18,097 | +7.3 / −11.0 | −4.1 / +1.0 | 0.804 | 0.734 |

- 解釈（事実）: 駆動中は機械出力正・電池電力（V×I）負、回生中は機械出力負・V×I 正で、LB_Current の符号は「放電が負・充電が正」である。トルクの符号は ZE1・AZE0 の signed DBC で正しい。58 の ZE0（LeafLogs）の結論と同じ向きである。
- 注意（事実）: 回生区間の符号一致率は ZE1 で 5.6%・1.2% と低いが、これは「機械出力と V×I」の符号が逆であること（V×I が正）を表す指標で、電力が逆向きに流れることと整合する。収支の比は補機・損失・時刻ずれを含むため効率そのものではない。
- 【推察】AZE0 の回生収支が低い（0.73）のは、低トルク域で補機負荷（空調等）が相対的に大きく、V×I に含まれるためと考えられる。ログに補機の情報はなく未検証。

### 3.3 0x1CB・0x1D5・0x1CA・0x292 の扱い（58 の未検証点）
- 事実（本文確認）: ZE1 DBC の 0x1CB は EV-CAN 上で「x1CB」の Unknown 信号（40|8、48|8、CRC）であり、値は 0 が大半（62kWh 走行ログで先頭3バイト 000000 が 22,979 件、0000ff が 2,523 件）。AZE0 の CAR-CAN の 0x1CB（回生トルク要求、58 の表）とは同じ ID でもバスと意味が異なる。
- 事実（自前確認）: 0x1D5・0x1CA・0x292 は EV-CANlogs の Leaf ログ全体に出現しない（CAR-CAN のログが公開されていない）。
- 【推察】CAR-CAN 側の回生要求・実績は OBD 端子の AZE0（6・14番）から取れる設計だが、公開ログ不足のため符号・スケールは検証できない。自前でキャプチャする場合は CAR-CAN 側で 0x1CB・0x1D5 と 0x1DA を同時採取する手順が必要。

## 4. 統合アーキテクチャ（12）への反映点
- L0: Leaf の車両プロファイルに「EV-CAN 0x1DA/0x1D4 は ZE1・AZE0 で signed、ZE0 の DBC は unsigned」「0x1CB は EV-CAN と CAR-CAN で意味が違う」を明記する。周期 10 ms（0x1DA、ZE1 ログ実測）を採用値とする。
- L1: 回生分離は 0x1DA の負側（検証済み）を使い、CAR-CAN の回生要求は検証完了まで使わない。回生中の電池電流は符号が逆である点を前処理で扱う。

## 5. 課題・ギャップ
- CAR-CAN（0x1CB・0x1D5・0x1CA・0x292）の公開ログが無く、AZE0・ZE1 とも符号未検証のまま。
- 電力収支は V×I と機械出力の対応で、補機・損失の分離ができない。0x1DB と 0x1DA のタイムスタンプ同期は最後に受信した値の対応で、厳密ではない。
- 走行ログの路面・勾配・ブレーキ操作が不明で、回生量を運転状況と結べない。日本語の一次情報は今回も探していない（GitHub のみのテーマ）。

## 6. 次のアクション提案
1. CAR-CAN 側のログ（AZE0）を自前採取し、0x1CB・0x1D5・0x1CA と 0x1DA を同時に復号する（実車が必要）。
2. 0x1DA の周期・欠損を 62kWh ログ（CSV の µs タイムスタンプ）で ID 別に集計し、53・54 の周期表に追加する（B-56 の GitHub 版）。
3. 回生トルク（負側）をブレーキ操作・減速度と対応づけ、L1 の回生分離の閾値を決める。

## 7. 参考文献リスト
1. dalathegreat/EV-CANlogs（コミット 2374e52…、clone で本文確認） https://github.com/dalathegreat/EV-CANlogs
2. dalathegreat/leaf_can_bus_messages（コミット 6eca0f8…、clone で本文確認。58・52 で既出） https://github.com/dalathegreat/leaf_can_bus_messages
