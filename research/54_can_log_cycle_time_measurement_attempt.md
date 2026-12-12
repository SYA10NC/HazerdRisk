# 54. 公開 CAN ログからの ID 別送信周期・ジッタ実測の試行

- 調査日: 2026-12-12
- 論点: B-55。ROAD・HCRL 等の公開ログのタイムスタンプ差分から ID 別の周期・ジッタ・欠損を実測し、DBC 公称値と比較する（取得可能なホストのみ）。
- 既存調査との関係: 53 の全ソース、51 §3.2 は扱い済みとして再調査しない。
- ソース件数: 新規（本文確認）3件／新規（抜粋のみ）11件／既出の再掲 2件
- 確認方法: GitHub の README 3件は raw.githubusercontent.com から取得して本文確認。cloudpose の CSV は実際にダウンロードして自前計算した。それ以外は WebSearch の抜粋のみ。
- 効く層: L0（取得周期の正規化・時間窓設計）

## 2. エグゼクティブサマリー

- 本実行の環境では zenodo.org・ieee-dataport.org・hcrl.csie.ncku.edu.tw・kaggle.com・drive.google.com がプロキシで拒否され（HTTP 403）、ROAD・HCRL・CAN-MIRGU 本体の生ログは取得できなかった。B-55 の主目的（ID 別の実測表）は未達である。
- GitHub 上で取得できた実走行データは cloudpose の BMW M235i の CSV（dataset1_car.csv）のみだった。これは ID 別の生フレームではなく、デコード済みの信号を1行にまとめたロガー出力である。
- 自前計算（事実）: 4,709 行・約 342 秒。行間隔は中央値 85.8 ms、5 パーセンタイル 14.5 ms、95 パーセンタイル 100 ms、最大 100.0 ms、最小 0.055 ms。度数は 100 ms 付近が最多（2,223 件）、次いで 20 ms 付近（861 件）、80 ms 付近（829 件）。
- 行間隔が 100 ms で頭打ちになる点から、信号ごとの更新はそれより遅いか同程度で、行はロガーが複数ソースを束ねて出力したものと読める【推察】。直前行から値が変わった割合は、速度 97.7%、回転数 79.9%、操舵角 51.8%、アクセル 15.6%、横G 14.8%、前後G 17.0%。更新頻度が信号ごとに異なることは見えるが、CAN の送信周期とは同一視できない【推察】。
- 文献側では、ログから ID 別の周期とジッタを推定する手法（Olufowobi ら）が実車ログで ±2 ms 以内に収束すると報告されている（抜粋）。しかし周期の表そのものは抜粋に出ない。
- 結論: ID 別周期の実測表は本実行でも作れなかった。L0 は引き続き「周期は実測で信号ごとに記録する」前提とし、実測用の手順（下記 §3.3）を提案にとどめる。

## 3. 主要知見

### 3.1 取得できた実データ（事実）

| 項目 | 内容 |
|---|---|
| 出典 | cloudpose/smartphone_driving_dataset の dataset1_car.csv（BMW M235i、Austin、2018-04-08、約5分42秒） |
| 列 | 時刻・緯度経度・距離・速度・操舵角・アクセル開度・回転数・横G・前後G |
| 行間隔（ms） | 最小 0.055／5%点 14.5／中央値 85.8／95%点 100.0／最大 100.0 |
| 更新（直前行から値が変化した割合） | 速度 97.7%、回転数 79.9%、操舵角 51.8%、アクセル 15.6%、横G 14.8%、前後G 17.0% |

- 算出法: Seconds 列の差分を ms に換算し、パーセンタイルを計算した。件数は 4,708 差分。欠損（250 ms 超の間隔）は 0 件。
- 注意: これは公式の周期値ではなく、1台・1回の走行のロガー出力である。ID 別でも DBC 属性でもない。

### 3.2 取得できなかったデータ（事実）

- ROAD・HCRL・can-train-and-test 本体（Bitbucket 等）・CAN-MIRGU の生ログ（README は Google Drive を案内）・ECUPrint の CAN ログは、本実行のネットワーク設定下では取得できなかった。ホスト別の拒否は ISSUES に記録する。
- 「データが存在しない」ではなく「本実行では取得できない」である。

### 3.3 文献・データ資源（抜粋のみ。本文は読んでいない）

1. CAN-MIRGU（GitHub README のみ本文確認）。走行中の自動運転対応車の良性ログ（日別）と攻撃ログを Google Drive で配布。URL: https://github.com/sampathrajapaksha/CAN-MIRGU
2. cloudpose/smartphone_driving_dataset（README と CSV を本文確認）。URL: https://github.com/cloudpose/smartphone_driving_dataset
3. ECUPrint（README を本文確認）。10 台・計 8,213,881 フレームのクロックスキュー用ログ（表の合計値、README 記載）。タイムスタンプ付き。ログ本体は外部サイト。URL: https://github.com/LucianPopaLP/ECUPrint
4. D2CAV（arXiv 2005.13781）。人間運転の都市走行で、マニューバ別に GPS と CAN を CSV 化（抜粋）。URL: https://arxiv.org/html/2005.13781
5. ReCAN（Data in Brief）。アルファロメオ・ジュリアの実走行ログ（検索担当の記述では9本、リポジトリ位置は未確認・抜粋）。URL: https://www.sciencedirect.com/science/article/pii/S2352340920300433
6. 大型トラック（Renault T520）の CAN データ。180 時間超、1行1フレーム（時刻・ID・長さ・データ）、約1分ごとのファイル（抜粋）。URL: https://research.fi/en/results/dataset/7586f24f-c91b-41df-92af-283524de8b3e
7. Olufowobi ら、CAN ログと ID から周期とリリースジッタを推定する手法（IEEE TVT 2020）。実車ログで周期推定が ±2 ms に収束（抜粋）。URL: https://rcl.ece.iastate.edu/sites/default/files/papers/OluYou19A.pdf
8. 同 NSF 公開版。URL: https://par.nsf.gov/servlets/purl/10173573
9. 同 Work-in-Progress（OBD-II 経由のセダンのログで評価、抜粋）。URL: https://www.researchgate.net/publication/330246142_Work-in-Progress_Real-Time_Modeling_for_Intrusion_Detection_in_Automotive_Controller_Area_Network
10. EV パワートレイン向け IDS（MDPI Electronics 2026）。ID ごとに直近時刻・最新の到着間隔・最大間隔・平均間隔を保持（抜粋）。URL: https://www.mdpi.com/2079-9292/15/9/1788
11. NIDS 技術報告（arXiv 1905.11587）。CAN は厳密な周期ではなく「ジッタ付きの周期」と整理（抜粋）。URL: https://arxiv.org/pdf/1905.11587
12. 時間異常検知の特許 US10846166 相当。最大/最小到着間隔の比が閾値以下（例 Tp=1.5）なら周期 ID と分類（抜粋）。URL: https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10846166
13. OpenXC メッセージ形式仕様（トレースは時刻・名前・値の JSON 行、抜粋）。URL: https://github.com/openxc/openxc-message-format
14. ecomcat_to_openxc（生 CAN ログを OpenXC 形式へ変換、抜粋）。URL: https://github.com/peplin/ecomcat_to_openxc

既出の再掲: can-train-and-test（https://arxiv.org/pdf/2308.04972、03 で既出）、DriveDNA（https://huggingface.co/datasets/HenryYHW/DriveDNA、30 で既出。10 Hz の CAN テレメトリで ID 別周期の検証には使えない【推察】）。

### 3.4 推察

- 【推察】周期性の判定は「最大/最小到着間隔の比」（特許例）や「最大間隔の保持」（MDPI）など、IDS 側に既製の実装がある。L0 の欠損・遅延検知はこれらを流用できる。
- 【推察】ロガー出力が 100 ms で頭打ちになる例では、元の CAN 周期より粗い。公開 CSV を使うときは、生フレームか、ロガーで束ねられたものかを先に確認する必要がある。

## 4. 統合アーキテクチャ（12）への反映点

- L0: 信号ごとの「想定周期・許容ジッタ・最大無更新時間」を実測から自動推定するモジュールを置く案（Olufowobi 型、IDS の ID 別統計）。公式周期に依存しない。
- L0: 公開 CSV を使う検証では、元データが生フレームか束ね出力かを区別するメタデータを持つ。
- 12 本体は変更しない。

## 5. 課題・ギャップ

- ROAD・HCRL・CAN-MIRGU・ECUPrint の生ログに本実行ではアクセスできず、ID 別実測表は未作成。
- 取得できた唯一の実走行 CSV はデコード済みで、ID 別ではない。
- 各 IDS 論文の周期表は検索抜粋に出ず、本文未確認。

## 6. 次のアクション提案

1. zenodo.org・ieee-dataport.org・hcrl.csie.ncku.edu.tw・drive.google.com・kaggle.com を許可ドメインに追加し（要オーナー対応）、B-55 を再実行する。
2. GitHub 上に生 CAN ログ（candump 形式）を含むリポジトリを `add_repo` で追加して実測する。
3. Olufowobi 型の周期・ジッタ推定を小さなスクリプトにして、手元ログで DBC 公称値と比較する。
4. 欠損・遅延検知の閾値を ID 別の最大到着間隔から決める方式を 12 の L0 に仕様化する。

## 7. 参考文献リスト

§3.3 の URL を参照（14件＋既出2件）。
