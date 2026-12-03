# 45. Tesla vehicle_alert の ADAS アラート名と粒度 — alert_dictionary.csv の所在確認と代替一次情報

- 調査日: 2026-12-03
- 論点: B-40。Tesla fleet-telemetry の `alert_dictionary.csv` 等から、FCW・AEB・LDW 等のアラート名と開始／終了イベントの粒度を確定する
- 既存調査との関係: 43 §3.1 [1]〜[7]（vehicle_data.proto の ADAS Field、vehicle_alert.proto のスキーマ、README、第三者実装の送信周期）は除外し、アラート名の実体と粒度だけを調べた
- ソース件数: 新規（本文確認）4件／新規（抜粋のみ）10件／既出の再掲 3件
- 確認方法: WebFetch は github.com のみ成功。stats.tessie.com・tesla.com・developer.tesla.com・tesla-alerts-dictionary.corehacked.com は名前解決失敗（I-01 継続）。WebSearch の抜粋で確認したものは「抜粋」と明記する
- 効く層: L0（ラベル源としての粒度の下限）、ラベル設計（L6）

## 2. エグゼクティブサマリー

- 前提だった `alert_dictionary.csv` は、teslamotors/fleet-telemetry の直下（ルート・doc・tools の一覧）に存在しなかった。WebSearch でも同名ファイルは見つからなかった。B-40 の前提は誤りの可能性が高い。
- 公式側にあるのは vehicle_alert.proto（name・audiences・started_at・ended_at）だけで、アラート名の一覧は公式リポジトリ内で確認できなかった。
- アラート名は `<ECU>_<種別><番号>_<名前>` 形式（例: APP_w050_aeb_event）で、非公式の辞書・統計サイト（Tessie、core-hacked）に、AEB・FCW・LDW・死角警報に対応する名称が載っていた（全て抜粋または一覧のみ）。
- 名称上は AEB 作動（APP_w050）、前方衝突警告（APP_w260）、車線逸脱警告のエスカレーション（APP_w073）が「イベント型」として存在する。ただし開始・終了時刻の粒度（秒・ミリ秒）は未確認である。
- 【推察】アラートは「作動の有無・区間」を取れるが、作動直前の数秒の信号は取れない。予兆モデルのラベル（警報発生時刻）には使えるが、入力には使えない。

## 3. 主要知見

凡例: 本文＝WebFetch で本文を読んだ。抜粋＝検索結果の抜粋のみ。

### 3.1 alert_dictionary.csv の所在（サブ論点 1）

[1] fleet-telemetry リポジトリのルート一覧 — Tesla、継続更新、https://github.com/teslamotors/fleet-telemetry（本文。一覧の要約）
- 事実: ルートは .github・cmd・config・datastore・doc・examples・logger・messages・metrics・protos・server・telemetry・test/integration・tools と、README 等のファイル。CSV やアラート辞書は無い（既出URL。43 [2] の README とは別の確認）。
- 示唆: B-40 の前提（CSV の存在）は崩れた。

[2] fleet-telemetry の doc フォルダ・tools フォルダ — Tesla、https://github.com/teslamotors/fleet-telemetry/tree/main/doc 、https://github.com/teslamotors/fleet-telemetry/tree/main/tools（本文。「全ファイル表示」リンクがあり一覧は不完全の可能性）
- 事実: doc は README.md・all_licenses.txt・grafana-dashboard.png・license_decisions.yml。tools は lib・check_server_cert.sh・main.go。
- 示唆: 辞書らしき CSV は無い。

[3] 同名ファイルの検索 — WebSearch（`teslamotors fleet-telemetry alert_dictionary.csv`）
- 事実: 同名ファイルも説明ページも見つからず、非公式の辞書（[5]）が見つかっただけだった。
- 示唆: 「見つからなかった」こと自体が成果。

### 3.2 公式スキーマと設定（既出の補足）

[4] vehicle_alert.proto（再確認）— Tesla、https://raw.githubusercontent.com/teslamotors/fleet-telemetry/main/protos/vehicle_alert.proto（本文。既出 43 [4]）
- 事実: VehicleAlerts は alerts・created_at・vin。VehicleAlert は name・audiences・started_at・ended_at を持ち、コメントに「ended_at が nil なら継続中」とある。Audience は Unknown/Customer/Service/ServiceFix。アラート名の列挙や辞書への言及は無い。
- 示唆: 名前は文字列で、スキーマ側に型や分類は無い。

[5] fleet-telemetry README（旧版）— Tesla、https://github.com/teslamotors/fleet-telemetry/blob/2cb04c30d25fcf643ed34dc96f4627dcee588c7a/README.md?plain=1（抜粋）
- 事実: 検索の要約によれば、クライアント設定にアラートの audience の指定があり、README は service のみの利用を推奨する。現行 README は alerts を記録種別・Kafka トピック接尾辞として挙げるのみ（本文確認）。
- 示唆: 【推察】customer 向け ADAS 警告を受けたい場合は audience 設定が要る可能性がある。未確認。

[6] Access Tesla Fleet Telemetry — Tessie、https://developer.tessie.com/reference/access-tesla-fleet-telemetry（抜粋）
- 事実: 検索の要約によれば、ペイロード例は name・audiences（Service・Customer）・開始／終了時刻を持つ。アラート名の例は `VCFRONT_a361_washerFluidLowMomentary`、`APP_w269_autopilotLimited`。例では camelCase（startedAt/endedAt）と報告された。
- 示唆: 名称は `ECU_種別番号_名前` 形式。粒度（時刻の精度）は例からは分からない。

### 3.3 ADAS 関連アラート名（サブ論点 2。全て非公式・抜粋）

[7] APP_w050_aeb_event — Tessie 統計、https://stats.tessie.com/alerts/APP_w050_aeb_event（抜粋）
- 事実: 検索抜粋では、Autopilot ECU が前方衝突の可能性を検知して AEB を作動させる。運転者に視覚警告と音。条件が解消するか完全停止で解除。出現率は 0.08%（Rare）。
- 示唆: AEB 作動の開始・終了区間が取れる。出現率は Tessie の集計で、母集団は未確認。

[8] APP_w260_collisionWarningEvent — Tessie 統計、https://stats.tessie.com/alerts/APP_w260_collisionWarningEvent（抜粋）
- 事実: 検索抜粋では、Autopilot ECU が衝突の可能性を検知し FCW またはブレーキ容量警告を記録。FCW が有効でなくなると自動解除。
- 示唆: FCW の継続区間が取れる。ブレーキ容量警告と区別できるかは未確認。

[9] APP_w073_issueEscalatedLDW／DAS_w073_issueEscalatedLDW — Tessie 統計、https://stats.tessie.com/alerts/APP_w073_issueEscalatedLDW 、https://stats.tessie.com/alerts/DAS_w073_issueEscalatedLDW（抜粋）
- 事実: 検索抜粋では、手放しで車線逸脱が始まったときの LDW のエスカレーション。DAS 版は極めて稀（<0.01%）。
- 示唆: 通常の LDW（初段）ではなく「エスカレーション」である点に注意。初段の名称は未確認。

[10] APP_w273_lssEvent・APP_w263_lssAbort — Tessie 統計、https://stats.tessie.com/alerts/APP_w273_lssEvent 、https://stats.tessie.com/alerts/APP_w263_lssAbort（抜粋）
- 事実: lssEvent は車線支援（車線逸脱回避など）作動時のログ専用アラートで、約1秒後に自動解除。lssAbort は作動条件の信号が期待値でないとき。
- 示唆: 約1秒で終わる極短区間のイベントが存在する。【推察】秒オーダーの粒度であり、予兆ラベルとしては十分だが、継続時間の測定には粗い。

[11] APP_w270_blindspotRestricted — Tessie 統計、https://stats.tessie.com/alerts/APP_w270_blindspotRestricted（抜粋）
- 事実: 死角警報が制限・使用不可。カメラ・超音波センサ・ウインカーの状態が原因になりうる。出現率 0.04%。
- 示唆: 死角警報の「作動」ではなく「機能制限」の名称。

[12] DI_a130_aebFault・EPBL_a180_dynamicActive — Tessie 統計、https://stats.tessie.com/alerts/DI_a130_aebFault 、https://stats.tessie.com/alerts/EPBL_a180_dynamicActive（検索結果のタイトルのみ。内容は未確認）
- 事実: 名称の存在のみ。
- 示唆: AEB 故障（DI）と、動的ブレーキ系（EPBL）の名称が辞書にある。内容は未確認のため使わない。

[13] tesla-alerts-dictionary — core-hacked、https://github.com/core-hacked/tesla-alerts-dictionary（本文。ルート一覧のみ）
- 事実: 説明は「Tesla alert codes and their definitions」。alerts フォルダに定義があると推測されるが、フォルダの一覧は 404 で取得できず、ADAS 名称の有無は確認できなかった。
- 示唆: 非公式。取得できれば名称の網羅確認に使えるが、本回は不可。

### 3.4 オーナーズマニュアル（機能側の根拠）

[14] Collision Avoidance Assist — Tesla、https://www.tesla.com/ownersmanual/model3/en_co/GUID-8EA7EF10-7D27-42AC-A31A-96BCE5BC0A85.html（抜粋）
- 事実: 検索抜粋では、FCW は視覚・音の警告のみでブレーキはかけない。衝突が差し迫り AEB が有効なら自動ブレーキ。機能に故障があるとアラートが出る。
- 示唆: 警告（FCW）と介入（AEB）は別イベントとして記録される構造と整合する。

[15] Troubleshooting Alerts — Tesla、https://www.tesla.com/ownersmanual/model3/en_hk/GUID-9A3F0F72-71F4-433D-B68B-0A472A9359DF.html（検索結果のタイトルのみ。取得失敗）
- 事実: APP_w・BMS_a 接頭辞のコードが載ると検索の要約にあるが、本文は未確認。
- 示唆: 公式の名称表の候補。ホストが許可されれば確認する。

[16] Available Data — Tesla、https://developer.tesla.com/docs/fleet-api/fleet-telemetry/available-data（既出。40・43）
- 示唆: 本回は再確認せず。

## 4. 統合アーキテクチャ（12）への反映点

- L0: Tesla 経路のアラートは「名称付き・開始／終了付き」のイベント型で、AEB（APP_w050）・FCW（APP_w260）・LDW エスカレーション（APP_w073）・車線支援作動（APP_w273）に対応する名称が非公式に確認できた（全て抜粋）。CAN 生信号の代替ではなくラベル源として扱う。
- L6（ラベル設計）: 警報・介入の発生時刻ラベルとして使える。ただし粒度は秒オーダーと推察され、audience・送信設定の影響で取りこぼしうる。
- 12 に追記する場合: Tesla アラートを「警報実績の外部ラベル」とする行を足す案。ただし名称は非公式・抜粋のため、確認済みになるまで 12 は変えない。

## 5. 課題・ギャップ

- 公式のアラート名一覧は見つからなかった。非公式辞書（Tessie・core-hacked）の本文は未取得。
- 開始・終了時刻の精度、送信遅延、audience が customer 向け ADAS アラートに及ぶか、は未確認。
- Tessie の出現率の母集団・集計期間は不明。
- 車種・ソフトウェア版による名称の差は未確認。
- I-01 が解消しておらず、tesla.com・tessie.com 等の本文は読めない。

## 6. 次のアクション提案

1. tessie.com・tesla.com・corehacked.com を許可ドメインに追加し、[7]〜[15] を本文で再確認する（I-01）。
2. core-hacked/tesla-alerts-dictionary の alerts フォルダの中身を取得し、ADAS 名称を表にする。
3. Fleet Telemetry の `vehicle_alert` の customer audience 設定の公式記述を確認する。
4. 国内 OEM クラウド（42 §）のアラート粒度と比較する表を作る。

## 7. 参考文献リスト

[1] https://github.com/teslamotors/fleet-telemetry
[2] https://github.com/teslamotors/fleet-telemetry/tree/main/doc ／ https://github.com/teslamotors/fleet-telemetry/tree/main/tools
[4] https://raw.githubusercontent.com/teslamotors/fleet-telemetry/main/protos/vehicle_alert.proto
[5] https://github.com/teslamotors/fleet-telemetry/blob/2cb04c30d25fcf643ed34dc96f4627dcee588c7a/README.md?plain=1
[6] https://developer.tessie.com/reference/access-tesla-fleet-telemetry
[7] https://stats.tessie.com/alerts/APP_w050_aeb_event
[8] https://stats.tessie.com/alerts/APP_w260_collisionWarningEvent
[9] https://stats.tessie.com/alerts/APP_w073_issueEscalatedLDW ／ https://stats.tessie.com/alerts/DAS_w073_issueEscalatedLDW
[10] https://stats.tessie.com/alerts/APP_w273_lssEvent ／ https://stats.tessie.com/alerts/APP_w263_lssAbort
[11] https://stats.tessie.com/alerts/APP_w270_blindspotRestricted
[12] https://stats.tessie.com/alerts/DI_a130_aebFault ／ https://stats.tessie.com/alerts/EPBL_a180_dynamicActive
[13] https://github.com/core-hacked/tesla-alerts-dictionary
[14] https://www.tesla.com/ownersmanual/model3/en_co/GUID-8EA7EF10-7D27-42AC-A31A-96BCE5BC0A85.html
[15] https://www.tesla.com/ownersmanual/model3/en_hk/GUID-9A3F0F72-71F4-433D-B68B-0A472A9359DF.html
[16] https://developer.tesla.com/docs/fleet-api/fleet-telemetry/available-data
