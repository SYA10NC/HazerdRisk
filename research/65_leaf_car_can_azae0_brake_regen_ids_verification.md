# 65. Leaf CAR-CAN（AZE0）の 0x1CB・0x1D5・0x1CA・0x292 の公開ログ・資料による検証（B-59）

- 調査日: 2026-12-23
- 論点: 59 で「公開ログ無しで空白」とした CAR-CAN の回生要求・実績・ブレーキ関連 ID の符号・スケールを、公開ログ・フォーラム・日本語資料から検証する。
- 既存調査との関係: 58・59（EV-CAN 0x1DA/0x1D4 の符号、EV-CANlogs の電力収支）、52（DBC 実態）、63・64（日系 PID/診断項目）は扱い済みとして再調査しない。dalathegreat の DBC 自体は 52 で既出（再掲）。
- ソース件数: 新規（本文確認）8件／新規（抜粋のみ）13件／既出の再掲 1件（12件の目安は新規合計21件で満たす）
- 効く層: L0（信号の符号・スケール・ログ採取手順）、L1（回生と摩擦ブレーキの分離）。統合アーキテクチャ（12）の構成は変えない。
- 確認方法: arxiv.org・mynissanleaf.com・carhackingwiki 等は WebFetch 不可（I-01 継続）で、フォーラム・wiki・スプレッドシートは検索抜粋のみ。GitHub は `git clone` と raw で本文を取得し、ログは `python3 -I` で自前復号した（サブエージェント実施。作業物は /tmp 配下でリポジトリには含めない）。

## 2. エグゼクティブサマリー

- 事実（自前解析）: danjulio の 2015 AZE0 実走ログ（ukoda/NissanLeafCANData 経由、105 ファイル）に CAR-CAN の 0x1D5（138,969 フレーム）・0x1CB（85,422）・0x292（42,680）が含まれる。0x1CA は 0 フレームである。
- 事実（自前解析）: 0x1D5（印加回生、DBC は 11bit）は全区間で負にならず、加速・巡航・惰行・停止で 0、ブレーキ時に正となる。一例の最大値は 976。つまり回生の符号は 0x1DA（負＝回生）と異なり「正の大きさ」で表れる。
- 事実（自前解析）: 0x1CB の目標回生は 0x1D5 に近く追従する（差 −7〜＋21、一例）。同 ID の BrakingForce は強ブレーキで 2044 に飽和し、停止中のブレーキ保持でも非ゼロ（約900〜1500）である。
- 事実（自前解析）: 0x292 の byte 6 は非負で、ブレーキ非操作で 0、停止保持で 17〜27、強ブレーキで 39（最大 57）。ブレーキ踏力・油圧の代理量として振る舞う。スケールは未確定。
- 事実（自前解析）: 0x1D5 と減速度の回帰は傾き約 0.0016〜0.0022 m/s²/カウント（r=0.89〜0.94、n=9〜10）で粗い。DBC の「Nm」注記の単位は未確認（最大 976 Nm は非現実的）。
- 事実: 0x1CA は ZE0 のみで AZE0 には流れない（AZE0 ログで 0 フレーム、ZE0 の car_drive.csv では 27,695 フレーム）。
- 【推察】回生・減速の意図の特徴量としては、0x1D5 を「正の減速要求」として使い、0x1CB の BrakingForce は「ブレーキ作動中」フラグ程度に留めるのが安全である。B モードのログでは 1D5・目標がほぼ 0 なのにブレーキ力が増える例があり、モード別の挙動は未確定。
- 結論: 59 の空白は「符号・範囲の公開ログ検証」まで前進した。物理単位（Nm か否か）と 0x1CA は未確定で、固定条件の走行（制御減速度）による再検証が要る。

## 3. 主要知見

### 3.1 ログと自前解析（本文確認）
1. ukoda/NissanLeafCANData（GitHub、コミット fec90530f13095014304652f6e21f82cca137d9b、2026-10-29）— 2015_AZE0/danjulio に OVMS CRTD 形式の CAR-CAN（bus 1）・EV-CAN（bus 2）ログ105本、2011_ZE0 に JDM ZE0 の CSV。https://github.com/ukoda/NissanLeafCANData
   - 復号: 速度は 0x284 byte0-1 ×0.005 km/h（ファイル名の速度と一致を確認。÷100 は2倍ずれ）、0x1D5/0x1CB は DBC どおり先頭 11bit。
   - ZE0 の car_drive.csv でも同様に正のみ（1D5 最大 622、1CB 目標最大 631、BrakingForce 最大 2046）。
   - 示唆: 公開 CAR-CAN ログの不在（59 §2）を埋める最初の資料。【推察】符号に関する結論は DBC の符号なし定義と整合する。
2. busymanbusyman/Ha-Kake-leafspy（GitHub、コミット e5b1ff33870e4105f2be2a39e8b18b3d8132765a）— docs/SIGNALS.md は 0x292 byte 6 をブレーキペダル/ランプ（暫定）、0x1D5 を「観測のみ・未復号」とし、ROADMAP は 0x180/0x292 のスケールを暫定と明記。https://github.com/busymanbusyman/Ha-Kake-leafspy
   - 示唆: 独立観測として 0x292 byte 6 の読みと整合。スケール未検証が明示されている。
3. Guillaumeds/S3ATOM_NissanLeaf（GitHub、コミット f30eceaedfff1be5026fc86d951f6204b6616f62）— 2010 ZE0 の ESP32 ロガー。0x1CB・0x1D5 は「この車で観測」、0x1CA は「観測なし」。0x260 モータ電力は駆動で電池より 10〜30% 低く回生で大きくずれると注記。https://github.com/Guillaumeds/S3ATOM_NissanLeaf
   - 示唆: 0x1CA の欠如が AZE0 だけでなく個体差・年式で変わりうる点に注意（【推察】）。
4. luca-mifsud/Nissan-LEAF-AZE-0-30-kWh-and-Hyundai-KONA-Electric-2019-CAN-Bus-Messages（GitHub、学部論文リポジトリ）— 受動の 0x1CB 等ではなく診断要求で、ブレーキ圧は UDS 0x740/0x760 PID 1209（÷1.536 で Bosch 機材に整合）、ブレーキペダル位置は 0x70E/0x70F ×1.3/256、EV-CAN 0x1DA は符号付き 0.5 Nm/カウント。https://github.com/luca-mifsud/Nissan-LEAF-AZE-0-30-kWh-and-Hyundai-KONA-Electric-2019-CAN-Bus-Messages
   - 示唆: 独立の油圧基準を取る経路（診断系）。受動のみ原則（本プロジェクトの推論時）には使えず、検証用のみ。
5. OpenVehicles/Open-Vehicle-Monitoring-System-3 の vehicle_nissanleaf.cpp（GitHub、master）— 0x1CB・0x1D5・0x1CA は出現せず、0x292 は AZE0 CAN2 のフィルタで「フットブレーキフレーム」として除外とのコメントのみ（359行付近）。0x1DA は符号付きで扱う。https://github.com/openvehicles/Open-Vehicle-Monitoring-System-3/blob/master/vehicle/OVMS.V3/components/vehicle_nissanleaf/src/vehicle_nissanleaf.cpp
   - 示唆: OVMS 実装は対象4IDのスケール根拠にならない。0x292 がブレーキ系との認識は確認できる。
6. Zektopic/Esp32LeafInverterBridge（GitHub README）— 0x1D4 は符号付き12bit・0.25 Nm、回生は負トルク。0x1CB は 0x1F2 から合成するフレームとして挙げられるのみ（符号・スケールなし）。https://github.com/Zektopic/Esp32LeafInverterBridge
   - 示唆: 58・59 の EV-CAN 結論の再確認。CAR-CAN への新情報は無い。
7. johnmacmillan96/CAN（GitHub）— PiCAN2 + can-utils の 500 kbit/s 受動ログ手順（README のみ。サンプルログ無し）。https://github.com/johnmacmillan96/CAN
8. uzef1x/canlogger（GitHub、コミット 705c59996dc0b2e68d2b2f9073a92be97e66a6c0）— EV-CAN と CAR-CAN の2バスロガー。dalathegreat の DBC で復号。ログデータは無い。https://github.com/uzef1x/canlogger
   - 示唆（7・8）: 採取リグの参考。

### 3.2 フォーラム・wiki・シート・日本語資料（抜粋のみ）
9. MyNissanLEAF「LEAF CANbus decoding (Open discussion)」p.35 — 「targetBraking = cc1cb.23 * cc176.23 * 0.0000345」と、目標ブレーキ量はモータ電流（トルク）相当という投稿。https://mynissanleaf.com/threads/leaf-canbus-decoding-open-discussion.4131/page-35 【推察】0x1CB を目標ブレーキ（回生）要求とみなす公開上の有力な手がかりだが、投稿者の推測で符号は不明。
10. MyNissanLEAF「Anybody mess with the CAN Commanded Torque Message ID 0x1D4?」— 要求は符号付き12bit・0.25。末尾バイトが CRC かセキュリティかで議論が割れる。https://mynissanleaf.com/threads/anybody-mess-with-the-can-commanded-torque-message-id-0x1d4.8270/ （EV-CAN の話）
11. MyNissanLEAF「Stand alone OBC/PDModule EV system Can 2015 - SOLVED」p.4 — 7バイトの CAR-CAN パケット（最終バイトがチェックサム）を「ブレーキ/回生指令」と読む投稿。ID は抜粋に無い。https://mynissanleaf.com/threads/stand-alone-obc-pdmodule-ev-system-can-2015-solved.30915/page-4 【推察】0x1CB（7バイト）の可能性。
12. Google スプレッドシート「Leaf CAN messages」— 「1ca,292 Brake fluid pressure command」「1cb Target braking force」の記載（抜粋）。https://docs.google.com/spreadsheets/d/1ijvNE4lU9Xoruvcg5AhUNLKr7xYyHcxa8YSkTxAERUw/edit
13. Google スプレッドシート（TickTock 系の一覧）— 「CarCAN Brake 0x292 Unsigned 1.28」「0x292 12V 0.01」、0x1D5 は AWD 専用とする記載（抜粋）。対象車種は不明。https://docs.google.com/spreadsheets/d/1EHa4R85BttuY4JZ-EnssH4YZddpsDVu6rUFm0P7ouwg/edit 【推察】自前解析の 0x1D5 が FWD の AZE0 に存在する事実と食い違う。シートの対象車種・版が異なる可能性。
14. nissanleaf.carhackingwiki.com「CAR-CAN」— 「ZE0/AZE0 のみ」。対象4IDの記載は抜粋に無い。https://nissanleaf.carhackingwiki.com/index.php/CAR-CAN
15. MyNissanLEAF p=97602 — 主 CAN は J2284 の 6/14 番、EV CAN は DLC の 12/13 番。https://mynissanleaf.com/viewtopic.php?p=97602
16. MyNissanLEAF p=558236 / goto/post?id=641882 — 2018年式では ECU 間通信が OBD に現れない報告、ブレーキ ECU の問い合わせ ID 0x70E、LeafSpy の数値は多くが推定という指摘。https://mynissanleaf.com/viewtopic.php?p=558236 。示唆: ZE1 以降は受動ログが難しい（40・58 と整合）。
17. 価格.com 掲示板「ZE0 24kWh 回生ブレーキ効目について」— 低速域で回生が効かなくなる体感報告。https://bbs.kakaku.com/bbs/K0000287092/SortID=24016846/ 【推察】低速域の回生減衰を検証区間に含めるべき。
18. 日産 ZE0 取扱説明書「ブレーキ操作時の注意事項」— 回生協調ブレーキは踏込み時に油圧より回生を優先し、満充電時などは回生減速力が弱まる。https://www.nissan.co.jp/OPTIONAL-PARTS/NAVIOM/LEAF/OM/1112_CONTENTS/ze0-j01-59b6eeb9-40f6-48ee-8fee-5f72de59a2fc.html 【推察】満充電付近・低温を分けて採取すると要求と実績の差が見える。
19. UBILab Nissan Leaf 2018 データセット — OBD2、250 ms、約450万サンプル。https://ubilab.mpu.edu.mo/data.html （抜粋のみ・ホスト不可）【推察】受動の対象4IDは含まれない可能性が高い。
20. mjankela/buslogs — DBC のミラー（2022-02-19 スナップショット）でログ無し。https://github.com/mjankela/buslogs （抜粋のみ）
21. sethfischer/nissan-leaf-obd-manual — Car-CAN は OBD 6/14 番、500 kbit/s、11bit ID。https://github.com/sethfischer/nissan-leaf-obd-manual/blob/main/source/diagnostic-connector.rst （抜粋のみ）

### 3.3 既出の再掲
- dalathegreat/leaf_can_bus_messages の CAR-can_AZE0.dbc（52 で既出）— 1CB の TargetRegenBraking（7|11）・BrakingForce（23|11）、1D5 の AppliedRegen（7|11）、292 の FrictionBrakePressure（byte 6）・12V（byte 3）。自前復号はこの配置で行った。https://raw.githubusercontent.com/dalathegreat/leaf_can_bus_messages/main/CAR-can_AZE0.dbc

## 4. 統合アーキテクチャ（12）への反映点
- L0: CAR-CAN の減速意図は 0x1D5（印加回生・非負）と 0x1CB（目標回生・非負）を使う。符号で回生を判別する 0x1DA（負＝回生、EV-CAN）とは扱いが異なる。信号辞書に「符号なし・減速要求の大きさ」と書く。
- L0: 0x292 byte 6 はブレーキ踏力/油圧の代理（スケール未確定）。0x1CB の BrakingForce は停止中も非ゼロで、移動の指標に使わない。
- L1: 回生と摩擦ブレーキの分離は 0x1D5（回生）と 0x292（摩擦側）の比で近似できる可能性があるが、【推察】で未検証。
- L6: 検証データに 0x1CA 有無・モード（D/B/Eco）・満充電付近/低温の条件を記録する。

## 5. 課題・ギャップ
- 物理単位（DBC の Nm 注記）は未確認。最大値 976 は Nm として非現実的。
- 回帰（傾き約 0.0016〜0.0022 m/s²/カウント）は n=9〜10 と少なく、窓も粗い。
- B モードで 1D5・目標が ≈0 なのにブレーキ力が増える例の原因（ファイル誤ラベルか実挙動か）が不明。
- 0x1CA の値は ZE0 CSV から未抽出。
- 2015 米国 AZE0 のみで、日本仕様・他年式・ZE1 は別（ZE1 は OBD 隔離、58）。
- mynissanleaf.com・carhackingwiki・スプレッドシートの本文は未読（I-01）。

## 6. 次のアクション提案
1. 105 ファイル全体で同じ復号を回し、速度微分の減速度に対して回帰する（B-66 として登録）。
2. ZE0 の car_drive.csv から 0x1CA を抽出し、0x292 と比較する。
3. B/D/Eco モード別の 1D5・目標・BrakingForce の関係を整理する。
4. mynissanleaf.com・docs.google.com の許可後に 9〜13 を本文で確認する。

## 7. 参考文献リスト
3.1・3.2・3.3 の URL（21件＋既出1件）を参照。
