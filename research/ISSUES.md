# 調査の問題点とタスク

調査の進め方や既存レポートの問題点をタスクとして管理する。自動調査ループは毎回このファイルを読み、手順 3 で状態を更新する（docs/LOOP.md）。

- 状態: `未対応` / `対応中` / `完了 YYYY-MM-DD` / `要オーナー対応`（環境設定など、ループでは直せないもの）
- 種別: `環境` / `プロセス` / `品質` / `重複` / `設計`（調査ではなく設計・実装の作業）
- 調査で解く必要がある問題は BACKLOG.md のテーマ（B-xx）に紐づけ、ここでは追跡だけを行う

棚卸し日: 2026-11-01（01〜13、news、ルーチン設定を確認。`python3 scripts/sources_index.py --dups` の結果を含む）

## 未対応・対応中

### I-01 [環境] WebFetch が多くのホストで名前解決に失敗する — 要オーナー対応
- 事実: 2026-11-01 の実行で、arxiv.org、waymo.com、mobileye.com、tesla.com、global.toyota、pressroom.toyota.com、woven.toyota、docs.autoware.org、autowarefoundation.github.io、blog.comma.ai、techcrunch.com、bloomberg.com、automotiveworld.com などで `getaddrinfo ENOTFOUND` になった。github.com は読めた
- 影響: 13 のソース28件のうち、本文を読めたのは GitHub の README 等の一部だけで、残りは検索結果の抜粋のみ。news の arXiv 新着も取れていない
- 対処: クラウド環境の Network access で、上記ホストを Allowed domains に追加するか、より広いアクセスレベルにする（https://code.claude.com/docs/en/cloud-environments#network-access）
- 完了条件: 上記ホストで WebFetch が成功する。その後 B-15 で 13 の本文再確認を行う

### I-01 追記（2026-11-16）
- arxiv.org・eur-lex.europa.eu が WebFetch で名前解決失敗のまま。B-14/15/16/19/20/26 は引き続き見送り。

### I-03 [環境] ルーチンの実行時刻が名前・設定書と食い違う — 要オーナー対応
- 事実: ルーチン名と docs/ROUTINE_PROMPT.md は「毎日 06:00 JST（cron `0 21 * * *` UTC）」だが、実際のスケジュールは `CRON_TZ=Asia/Tokyo 0 4 * * *`（毎日 04:00 JST）である
- 対処: どちらに合わせるかをオーナーが決める。決まったらルーチンか ROUTINE_PROMPT.md を直す

### I-04 [重複] 13 が既存レポートと同じ論点・ソースを再調査した — 対策実施、効果確認中
- 事実:
  - 13 は 07 の Toyota Guardian [1]・RSS [9]・openpilot 安全モデル [19]、11 の openpilot（§6.1）・Autoware（§6.2）と論点が重なる
  - 13 が新規ソースとして載せた URL のうち 6 件は既出だった（waymo.com/safety/impact=04、tesla safety-score=06、comma ブログ=07、SAE 2026-01-0520=08、opendbc=03/11、openpilot SAFETY.md=11）
  - 原因: サブエージェントへのゴールプロンプトに「既存調査で扱い済みの論点」を渡しておらず、既出URLの照合もしていなかった
- 対策（2026-11-01 実施）:
  - 論点の網羅表 research/COVERAGE.md を作成
  - BACKLOG の各テーマにゴールプロンプトと「扱い済み（調べない）」欄を付けた
  - 既出URL索引 research/SOURCES.md と照合スクリプト scripts/sources_index.py を追加
  - docs/LOOP.md に重複チェック手順を追加
- 完了条件: 次回以降の 2 回の実行で、新規ファイルの「新規ソース」に既出URLが混ざらないこと

### I-05 [品質] 13 の次のアクション「RSS 式を arXiv 1708.06374 で照合」は 07 で既出 — 完了 2026-11-01
- 07 の [9] がすでに arXiv:1708.06374 を扱っている。13 に【訂正】を追記した。式そのものの照合（d_min の各項）は B-15 で 07 [9] を起点に行う

### I-06 [プロセス] 日付の不整合 — 完了 2026-11-01（訂正追記）
- README・BACKLOG・LOG は第2弾（07〜12）を 2026-11-02 としているが、各ファイルの調査日は 2026-11-01 であり、2026-11-01 時点で未来の日付になっている。README と LOG に【訂正】を追記した
- 再発防止: LOOP.md 手順 0 で `date -u +%Y-%m-%d` を取り、その値だけを使う（既存の手順どおり）

### I-07 [プロセス] BACKLOG の番号に欠番・空行があり、テーマにゴールが書かれていない — 完了 2026-11-01
- 15 番が欠け、16・17 の前に空行があった。各テーマは1行の題名だけで、サブエージェントに渡すゴール・範囲・除外が毎回その場の作文になっていた
- BACKLOG.md を B-xx 形式に作り直し、テーマごとにゴールプロンプトを置いた（題名の文言はすべて残した）

### I-08 [品質] news の最新動向ウォッチがほぼ機能していない — 未対応

- 2026-11-01 の news は 4 件で、すべて検索抜粋ベースの報道。arXiv 新着・NHTSA・UNECE・Euro NCAP・国交省の一次発表は取れていない
- 原因: I-01（arXiv・公式サイトの WebFetch 不可）と、検索クエリが毎回その場の作文であること
- 対処: docs/LOOP.md 手順 2 に固定の検索クエリ表を追加した（2026-11-01）。I-01 解消後に効果を確認する

### I-09 [品質] 13 のソースに二次報道・ベンダー宣伝・個人ブログが多い — 未対応
- 例: CSDN 個人ブログ（S3）、Apex.AI のベンダー紹介（S26）、Drive Tesla Canada・The Autopian の二次報道（S22・S23）。Wayve の安全アーキテクチャは一次資料が見つかっていない
- 対処: B-15 で一次資料に置き換えるか、一次資料が無い旨を明記する

### I-10 [品質] ソース件数の数え方がファイルごとに違う — 未対応
- README の件数表記は「29件、うち論文21件」「参考文献48項目、うちデータセット20種」など基準がまちまち。13 は補足URL（S11・S16・S19）も1件に数えている
- 対処: 今後は「本文確認済み／抜粋のみ／既出の再掲」の3区分で件数を書く（LOOP.md 手順 1 に追記した）。既存ファイルは触らず、README に注記する

### I-11 [設計] 統合アーキテクチャ（12）への具体設計の反映が溜まっている — 未対応（調査ループの対象外）
- 13 の「入力健全性 DAG・可用性ベクトル・警告の単調エスカレート／ラッチ」（旧 BACKLOG 17）
- 07〜11 の次のアクションにある試作・ベンチマーク（縦RSS のオフライン検証、comma2k19 での同一条件ベンチマーク、KPI 定義書、シャドーモードの偽警報ベンチマーク、openpilot 縮小構成での試作）
- これらは調査ではなく設計・実装の作業なので、自動調査ループでは扱わない。人が着手するときにこの項目を分割する

### I-12 [品質] B-01（14）は全ソースが検索抜粋のみで、数値が未検証 — 未対応（I-01 依存）
- 事実: 2026-11-01 の実行でも arxiv.org への WebFetch が名前解決に失敗した（I-01 継続）。14 の38件はすべて抜粋のみ
- 対処: I-01 解消後に B-16 で主要6件の本文確認を行う

### I-25 [環境] I-01 継続: unece.org・eur-lex.europa.eu・www.mlit.go.jp・nhtsa.gov も WebFetch 不可 — 要オーナー対応
- 事実: 2026-11-12 の実行で arxiv.org・unece.org・eur-lex.europa.eu・www.mlit.go.jp が ENOTFOUND。25 は全て抜粋のみ
- 対処: 上記ホストを許可ドメインに追加（I-01 に統合してよい）

### I-30 [環境] 2026-11-14 実行で eur-lex・jstage・ipsj・kaken・global.honda・woven.toyota・nissannews・nedo 等も WebFetch 不可と確認 — 要オーナー対応
- 事実: arxiv.org に加え、eur-lex.europa.eu（B-14 の一次資料）、jstage、ipsj.ixsq.nii.ac.jp、global.honda 等が名前解決に失敗した。このため B-14・B-15・B-16・B-19・B-20・B-26 を見送り、B-22 を実施した（27 は全16件抜粋のみ）。状態: I-01 と同根。セッションのネットワーク許可ドメインの追加が必要

### I-01 追記（2026-11-20）
- jstage・repo.nii.ac.jp・kokusen・mlit・city.yokohama・kaken・arxiv・eur-lex が WebFetch で名前解決失敗のまま。B-29（33）は全27件抜粋のみ。B-14/15/16/19/20/26 は引き続き見送り。

### I-31 [品質] 33 の一部ソースは URL と数値の対応が推定、または URL 未確定 — 未対応
- 事実: 33 項目1（心電図アラーム調査）は URL と数値の対応が推定。病棟報告（機種変更後600件超）と前橋赤十字の記事は URL 未確定のため件外。
- 対処: I-01 解消後に本文で確認する。

### I-xx [環境] 2026-12-05 も WebFetch 不可（I-01 継続）
- 事実: arxiv.org・www.euroncap.com・cdn.euroncap.com・www.mlit.go.jp・ecfr.gov・govinfo.gov・law.cornell.edu が名前解決失敗。47 は全件抜粋のみ
- 追加: バックログの B-17 は 39 で処理済みなのに「未着手」に残っていた（重複。今回「見送り」として完了へ移した）
- 状態: 要オーナー対応（上記ホストの許可）

## 完了

- I-02 [環境] main への push が 403（Claude GitHub App の権限なし）— 完了 2026-11-01。オーナーが権限を直し、同日の再 push が成功した（commit d256ae2）

## 追記 2026-11-02
- I-01 継続: 2026-11-02 も arxiv.org に加え govinfo.gov・iihs.org・ncbi.nlm.nih.gov・erieinsurance.com 等が WebFetch 不可。15 の本文確認は 0 件。要オーナー対応
- I-03 継続: 今回の起動は 2026-11-02 19:15 UTC（04:15 JST ではなく 04:15 相当の食い違い未解消。ルーチン名は毎日6時JST）

### I-12 [環境] 2026-11-03 の実行でも arxiv.org・csselectronics.com・blog.comma.ai・wikipedia・isobus.net・youcanic.com が WebFetch 不可
- 事実: 名前解決に失敗。github.com と raw.githubusercontent.com は取得できた。I-01 の対処（Allowed domains 追加）が未実施
- 影響: 16 の抜粋のみ 6 件、AEBS の PGN/SPN 未確認（B-17）。状態: 要オーナー対応

### I-13 [プロセス] 15 までの「ファイルを書くとき BACKLOG の旧テーマ定義を消さない」運用
- 事実: B-03 を完了に移す際、定義を要約して「完了」欄に残した（CLAUDE.md の削除禁止に配慮）。LOOP.md に「完了へ移すときは元定義を要約して残す」と明記するとよい。状態: 未対応

### I-14 [環境] 2026-11-04 も vtechworks・mlit.go.jp・saemobilus・cir.nii.ac.jp・onlinepubs.trb.org・arxiv.org が WebFetch 不可
- 事実: 名前解決に失敗。17 の全ソース24件が検索抜粋のみ。SHRP2 トリガ表は確定できず（B-19）。状態: 要オーナー対応（I-01 と同根）

### I-15 [プロセス] サブエージェント間で同一文献を別 URL で返す重複
- 事実: 17 の調査で、Sudweeks・Perez 2017・SWOV 書誌ページ・Chalmers が複数エージェントから返り、さらに Sudweeks・Perez は 05 の既出文献だった（URL が異なるため sources_index.py は NEW と判定）。対策案: URL だけでなく著者・題名でも照合する。状態: 未対応

### I-16 [環境] 2026-11-05 実行でも WebFetch 不可（I-01 継続）
- 事実: arxiv.org に加え、mlit.go.jp、saemobilus.sae.org、patents.google.com、unece.org、toyota.jp、cdn.euroncap.com、nhtsa.gov、jstage.jst.go.jp 等で名前解決に失敗。18 の全ソースが抜粋のみ。B-15・B-16・B-19・B-20 は前提未達で着手不可。状態: 要オーナー対応（I-01 と同じ）

### I-17 [環境] 2026-11-06 実行でも WebFetch 不可（I-01 継続）
- 事実: arxiv.org に加え vtechworks・ugpti.org・pref.aichi.jp・jama.or.jp・scilit.net・sciencegate.app で名前解決に失敗。19 の全18件が抜粋のみ。状態: 要オーナー対応（I-01 と同じ）

### I-18 [品質] 19 の一部ソースは著者・年・正規URLが未特定
- 事実: S2（図書館カタログ）、SAE 論文2件（test ホストURL）、愛知県PDF（対象特定未了）。次回、原典特定が要る。状態: 未対応

### I-19 [環境] 2026-11-07 実行でも WebFetch 不可（I-01 継続）
- arxiv.org・blog.comma.ai・monoist.itmedia.co.jp が名前解決に失敗。20 は全34件が抜粋のみ。B-20（I-01 解消後）は前提未達のため見送り。

### I-20 [環境] 2026-11-08 実行でも WebFetch 不可（I-01 継続）
- arxiv.org・docs.comma.ai・preprints.org・jstage.jst.go.jp が名前解決に失敗。21 は全31件が抜粋のみ。B-20（I-01 前提）は見送り。状態: 要オーナー対応

### I-21 [品質] 21 の一部ソースは題名・著者・URL対応が未確定
- 事実: 21 の [29]（tjsai）・[30]（jsceiii）は検索要約依存で、論文との対応が未確定。次回、本文または書誌で特定が要る

### I-22 [環境] 2026-11-09 実行でも WebFetch 不可（I-01 継続）
- arxiv.org・pmc/ncbi・cir.nii.ac.jp・jstage.jst.go.jp・c2smarter 等が名前解決に失敗。22 は全27件が抜粋のみ。B-20 は前提未達で見送り。状態: 要オーナー対応

### I-23 [品質] 22 の一部ソースは題名・著者・年が未特定
- [S4][S5][S6][S9][S14] と [S8] の図書館カタログURL。次回、書誌の特定が要る。状態: 未対応

### I-24 [環境] 2026-11-10 実行でも WebFetch 不可（I-01 継続）
- arxiv.org・iihs.org・pmc/ncbi・jstage・www8.cao.go.jp・rosap.ntl.bts.gov・medinform.jmir.org が名前解決に失敗（セッションの許可ドメイン外）。23 は全34件が抜粋のみ。B-20 は前提未達で見送り。状態: 要オーナー対応（上記ホストの許可）

### I-25 [品質] 23 の一部ソースは書誌・対応URLが未確定
- [S25]（高齢者RF判別0.859）、[S19] の原論文、[S21] の論文対応、[S30]、[S34] 等。数値は暫定。次回、書誌の特定が要る。状態: 未対応

### I-26 [環境] 2026-11-11 実行でも WebFetch 不可（I-01 継続）
- arxiv.org・www.mlit.go.jp・www.mhlw.go.jp・www.fmcsa.dot.gov・isobus.net・csselectronics.com 等が名前解決に失敗。24 は全29件が抜粋のみ。また GitHub MCP は本リポジトリ以外を読めず、公開 j1939 DBC を直接確認できなかった。状態: 要オーナー対応（I-01 と同じ）

### I-27 [品質] 24 の一部ソースは版・年が未特定
- 保安基準告示 S151.pdf の版、厚労省 0912-2d の題名・年、事故調査委員会 001326946 が個別報告か、FMCSA の数値の出典表。数値は暫定。状態: 未対応


### I-28 [環境] 2026-11-13 も arxiv.org・web.tuat.ac.jp・itarda.or.jp・npa.go.jp・jstage が WebFetch 不可
- B-13（26）は全36件が抜粋のみ。SMRC の利用条件・ITARDA の外部提供手続の本文を確認できていない。状態: 要オーナー対応（I-01 と同根）

### I-29 [品質] 26 の SMRC 件数・誤検出率70%の帰属が未確認
- 件数が資料で食い違い（3.3万〜22万）、70%誤検出の記述の出典論文が特定できていない。状態: 未対応

### I-31 [環境] 2026-11-15 も arxiv.org・jstage が WebFetch 不可（I-01 継続）— 要オーナー対応
- 事実: arxiv.org が ENOTFOUND。28 は全29件が抜粋のみ。B-14・15・16・19・20・26 は見送り。状態: I-01 と同根

### I-32 [品質] 28 の車線変更2集団論文（[20]）で arXiv ID と数値が抜粋間で食い違う（2509.06529 / 2507.08365）— 未対応
- 本文確認（I-01 解消後）で ID と数値を確定する

### I-33 [環境] 2026-11-17 も arxiv.org・huggingface.co・jstage・ieee-dataport・usenix が WebFetch 不可（I-01 継続）— 要オーナー対応
- 事実: 30 は全ソースが抜粋のみ。B-14・15・16・19・20・26 は見送り。状態: I-01 と同根

### I-34 [環境] 2026-11-18 も arxiv.org・jstage・mlit・uspto・man.eu・manual.toyota.jp が WebFetch 不可（I-01 継続）— 要オーナー対応
- 事実: 31 は全21件が抜粋のみ。B-14・15・16・19・20・26 は見送り。状態: I-01 と同根

### I-35 [品質] 31 の国交省統計・三菱ふそう報道は、数値とURLの対応が未確定
- 3.2秒・0.25G、健康起因事故の件数・割合の出典URLを切り分けられていない。状態: 未対応

### I-01 追記（2026-11-19）
- arxiv.org・eur-lex・jstage・tech.jsae.or.jp・ipsj.ixsq.nii.ac.jp・doaj.org・mdpi.com が WebFetch で名前解決失敗のまま。B-27（32）も全て抜粋のみ。許可が必要なホストに jstage.jst.go.jp、tech.jsae.or.jp、ipsj.ixsq.nii.ac.jp、doaj.org、mdpi.com を追加。

### I-01 追記（2026-11-21）
- arxiv.org・pmc.ncbi.nlm.nih.gov・bmjopenquality.bmj.com・controlglobal.com・hexagon.com・automation.com・era.library.ualberta.ca 等が WebFetch で名前解決失敗のまま。B-30（34）は全29件抜粋のみ。B-14/15/16/19/20/26 は引き続き見送り。

### I-01 追記（2026-11-23）
- arxiv.org に加え cir.nii.ac.jp・www.jstage.jst.go.jp・www.jreast.co.jp・papers.phmsociety.org も WebFetch で名前解決失敗（B-32 のサブエージェント報告）。B-14/15/16/19/20/26 は引き続き見送り。

### I-01 追記（2026-11-25）
- arxiv.org に加え jafmate.jp・atpress.ne.jp・www.mlit.go.jp・www.jstage.jst.go.jp・manual.toyota.jp・doaj.org も WebFetch で名前解決失敗。B-14/15/16/19/20/26 は引き続き見送り。

### I-01 追記（2026-11-26）
- arxiv.org に加え jstage.jst.go.jp・cir.nii.ac.jp・core.ac.uk・informahealthcare.com・koreascience.kr・link.springer.com・macsphere.mcmaster.ca も WebFetch で名前解決失敗。B-34（38）は全16件抜粋のみ。B-14/15/16/19/20/26 は引き続き見送り。

### I-36 [品質] 38 の日本語文献 No.2〜7 は著者・年・掲載誌が抜粋で確定できていない — 未対応
- 本文確認（I-01 解消後）で書誌を確定する。自前 AR(1) 計算は既知パラメータ・定常のみで、推定誤差入りの検証は未実施。

### I-37 [環境] 2026-11-27 も arxiv.org・isobus.net・csselectronics.com・docs.rs・mlit.go.jp・bodybuilder.scania.com・govinfo.gov・eur-lex・static.nhtsa.gov が WebFetch 不可（I-01 継続）— 要オーナー対応
- B-17 の AEBS PGN 確定が不能だった。許可ホスト: isobus.net、csselectronics.com、fms-standard.com、mlit.go.jp、github.com。

### I-38 [品質] 39 の SPN 5676〜5680 の名称は検索要約の英語表現で、J1939DA の正式名称・PGN 対応が未確認 — 未対応

### I-01 追記（2026-11-28）
- arxiv.org・eur-lex.europa.eu のほか、mlit.go.jp・csselectronics.com・geotab.com・smartcar.com・developer.tesla.com・hackaday.com・carloop.github.io・community.autopi.io・par.nsf.gov・dbcutility.com・klavkarr.com・automotivetechinfo.com・monoist.itmedia.co.jp が WebFetch で名前解決失敗。github.com のみ成功。B-14/15/16/19/20/26 は引き続き見送り。B-14 は eur-lex 不可のため着手不能。

### I-39 [品質] 40 の本文確認は GitHub の7件のみで、SGW 方針・OEM API・国交省資料は全て抜粋 — 未対応
- 遮断範囲（書込みのみか読出しも含むか）は未確認。B-36・B-37 で、ホスト許可後に本文確認する。optskug/docs は 204,752 文字中 100,000 文字のみ読了。

### I-01 追記（2026-11-29）
- arxiv.org・pubmed・chalmers・trid・ieice・nhtsa.gov 等が WebFetch で名前解決失敗のまま。B-14/15/16/19/20/26 は見送り。B-21（41）は GitHub 以外すべて抜粋のみ。

### I-01 追記（2026-11-30）
- meti.go.jp・soumu.go.jp・mlit.go.jp・exseli.com・logi-today.com・bestcarweb.jp・tiger-inc.co.jp も WebFetch 不可。42 は全件抜粋のみ。許可ホストの追加が要オーナー対応。

### I-01 追記（2026-12-01）
- support.geotab.com・docs.high-mobility.com・helpcenter.gomotive.com・docs.otonomo.io・source.android.com・developer.tesla.com・teslemetry.com も WebFetch 不可。許可ホスト追加がオーナー対応。B-14/15/16/19/20/26/36/39 は見送り。

### I-40 [品質] 43 の Tesla proto 内容は WebFetch の小型モデル要約で、Field と enum の対応は推定を含む — 未対応

### I-01 追記（2026-12-02）
- arxiv.org・global.honda・jafmate.jp・police.pref.okinawa.jp・www8.cao.go.jp・cir.nii.ac.jp・jstage.jst.go.jp も WebFetch 不可（44 は全件抜粋のみ）。許可ホスト追加がオーナー対応のまま。B-14/15/16/19/20/26/36/39 は見送り

### I-xx [環境] 2026-12-03 も WebFetch 不可（I-01 継続）
- 事実: arxiv.org・tesla.com・stats.tessie.com・tesla-alerts-dictionary.corehacked.com が名前解決失敗。github.com のみ可。B-40 の前提「alert_dictionary.csv」は公式リポジトリに無く、BACKLOG の前提記述が誤りだった（45 で確認）
- 状態: 要オーナー対応

### I-xx [環境] 2026-12-04 も WebFetch 不可（I-01 継続）
- 事実: arxiv.org・eur-lex.europa.eu が名前解決失敗。WebSearch のみ可。46 は全件抜粋のみ。B-15/16/19/20/26/36/39 は見送り
- 追加: 検索ツールの要約は URL と主張の対応が曖昧な場合がある（news の MLIT 検討会 URL は推定）。サブエージェントの報告で「日本語ソース0件」が出たため、日本語クエリの精度に課題
- 状態: 要オーナー対応（eur-lex.europa.eu・unece.org・arxiv.org の許可）

### I-xx [環境] 2026-12-06 も WebFetch 不可（I-01 継続）
- 事実: arxiv.org・cdn.euroncap.com・digitalcommons.usf.edu・pure.bit.edu.cn・acl.kaist.ac.kr・global.honda・swov.nl・weathernews.jp 等が名前解決失敗。BACKLOG の B-15/16/19/20/26/36/39/41/43 が全て I-01 待ちとなり、新テーマ B-44〜46 を補充した。48 は全件抜粋のみ
- 状態: 要オーナー対応（arxiv.org・eur-lex.europa.eu・unece.org 等の許可）

### I-xx [環境] 2026-12-07 も WebFetch 不可（I-01 継続）
- 事実: arxiv.org・patents.google.com・ncbi.nlm.nih.gov が名前解決失敗。49 は全件抜粋のみ。B-15/16/19/20/26/36/39/41/43 は見送り
- 追加: 特許ソースが多く、出願人・年が抜粋で取れない。特許の存在は量産実装の証拠にならない（49 に明記）
- 状態: 要オーナー対応（arxiv.org・patents.google.com・unece.org・eur-lex.europa.eu の許可）

### I-xx [環境] 2026-12-08 も WebFetch 不可（I-01 継続）
- 事実: arxiv.org・link.springer.com・odr.chalmers.se・mlit.go.jp・e-nexco.co.jp・image-ppubs.uspto.gov・jstage 等が名前解決失敗。50 は全37件抜粋のみ。B-15/16/19/20/26/36/39/41/43 は見送り
- 状態: 要オーナー対応（上記ホストの許可）

### I-xx [環境] 2026-12-09 も WebFetch 不可（I-01 継続）
- 事実: arxiv.org・pangea.stanford.edu・aisin.com・global.honda・ncbi が名前解決失敗。一方 Bash の git clone と raw.githubusercontent.com は到達でき、opendbc を本文確認できた（51）。GitHub 上のコード・DBC を扱うテーマは I-01 下でも本文確認が可能
- 状態: 要オーナー対応（arxiv.org 等の許可）

### I-xx [手順] セッションのブランチ指定と main 直接 push の指示が食い違う
- 事実: 2026-12-09 の実行ではセッションが `claude/...` ブランチ上で起動した。スケジュール指示（main 直接 push）に従い main に切り替えた
- 状態: 要オーナー確認（ルーチンの push 先ブランチ設定）


## 2026-12-10 実行分
- I-01 継続: arxiv.org が WebFetch で名前解決失敗。Leaf 関連の mynissanleaf.com・priuschat.com・nissanleaf.carhackingwiki.com も同様に不可（抜粋のみ）。
- 品質メモ: opendbc の clone を事前に行いサブエージェントへパスを渡す方式は、GitHub 系テーマで有効だった（本文確認が増える）。

### I-11 [環境] 2026-12-11 も arxiv.org・jstage.jst.go.jp・usenix.org・csselectronics.com・docs.ros.org が WebFetch で名前解決不可
- 事実: I-01 の継続。raw.githubusercontent.com は curl・WebFetch とも取得可（DBC の直接照合に有効）
- 影響: 53 の文献系ソース12件は抜粋のみ。B-15/16/19/20/26/36/39/41/43 は引き続き見送り

## 2026-12-12 実行分

### I-12 [環境] zenodo.org・ieee-dataport.org・hcrl.csie.ncku.edu.tw・kaggle.com・drive.google.com がプロキシで HTTP 403、arxiv.org も名前解決不可 — 要オーナー対応
- 事実: B-55 で公開 CAN ログ本体（ROAD・HCRL・CAN-MIRGU）を取得できず、ID 別周期の実測表が作れなかった。github.com の通常ページも 403、raw.githubusercontent.com は可
- 対処: 上記ホストを許可ドメインに追加。B-55 を再実行（BACKLOG に再掲済み）

### I-11 追記（2026-12-13）
- dime.jp・rosap.ntl.bts.gov・www.mlit.go.jp・www.fmcsa.dot.gov・webharvest.gov・arxiv.org が WebFetch で名前解決不可。B-48（55）は全ソース抜粋のみ。JAF 原典・Skrucany 2020 の本文確認が未了

## 2026-12-14 実行分

### I-13 [環境] patents.google.com・patents.justia.com・image-ppubs.uspto.gov・www.jstage.jst.go.jp・www.nilim.go.jp・www.mlit.go.jp が WebFetch で名前解決不可 — 要オーナー対応
- 事実: B-49（56）は全ソース抜粋のみ。arxiv.org も継続して不可（I-01）
- 対処: 上記ホストと cir.nii.ac.jp を許可ドメインに追加し、B-49 の本文確認を再実行

## 2026-12-15 実行分

### I-14 [環境] I-01 継続。image-ppubs.uspto.gov・global.honda・aisin.com・mazda.com・oguchi-rd.com・myoutlanderphev.com・csselectronics.com・docs.google.com が WebFetch/curl で到達不可
- 事実: B-53（57）は GitHub raw のみ本文確認。他は抜粋のみ。arxiv.org も名前解決不可
- 対処: 上記ホストを許可ドメインに追加。B-15/16/19/20/26/36/39/41/43/56 も引き続き見送り

## 2026-12-16 実行分

### I-15 [環境] I-01 継続: arxiv.org に加え mynissanleaf.com・carhackingwiki・leaf-obd.readthedocs.io・docs.openvehicles.com・csselectronics・um.edu.mt・saemobilus が WebFetch 不可
- 事実: B-54（58）は GitHub clone のみ本文確認。gh api（commits・issues）は 403
- 対処: 上記ホストを許可ドメインに追加

### I-16 [品質] ZE0 の公開 DBC（EV-can_ZE0）が 0x1DA・0x1D4 を unsigned で定義（範囲は負を含む）
- 事実: AZE0/ZE1 は signed。ZE0 のまま復号すると回生が巨大値になる（58 §3.2）
- 対処: 本プロジェクトで使う際は signed に補正する。B-58 で AZE0/ZE1 の符号を検証

### I-01 追記（2026-12-17）
- arxiv.org が WebFetch で名前解決失敗のまま。B-15/16/19/20/26/36/39/41/43 は引き続き見送り。B-58（GitHub のみ）は git clone で実施できた。

## 2026-12-18 実行分

### I-01 追記（2026-12-18）
- arxiv.org・www.mlit.go.jp・wwwtb.mlit.go.jp・iieta.org・chalmers・comt.ca・nhtsa.gov が WebFetch/サブエージェントで名前解決不可。B-50（60）は全ソース抜粋のみ。B-15/16/19/20/26/36/39/41/43/56 は見送り
- 対処: 上記ホストを許可ドメインに追加

### I-17 [品質] 60 の自前試算は hA・ディスク質量を仮置きにしている
- 事実: 60 §4 の約260℃は出典付きでない前提値を含む。再現コードは未保存
- 対処: B-60 で本文確認後に置き換える

### I-01 追記（2026-12-20）
- doaj.org・arxiv.org・nap.edu・vtti.vt.edu・cornell.edu・gpo.gov・nhtsa.gov・nilim.go.jp・jstage・mlit.go.jp が名前解決不可。B-61（61）は全ソース抜粋のみ
- 対処: 上記ホストを許可ドメインに追加

### I-30 [環境] 2026-12-22 も I-01 継続（arxiv.org・mmc-manuals.ru・blitz.co.jp・priuschat.com・scribd.com 等が WebFetch 不可）— 要オーナー対応。B-58 は GitHub のみ本文確認

### I-30 追記（2026-12-22 第2回）
- blitz.co.jp・racelogic.co.uk・priuschat.com・carview.yahoo.co.jp・nissan-global.com・www2.mazda.com・subaru.co.jp が WebFetch 不可。B-63（64）は新規25件が全て抜粋のみ。raw.githubusercontent.com は 404、git clone のみ成功
- 対処: 上記ホストを許可ドメインに追加

## 2026-12-23 実行分

### I-30 追記（2026-12-23）
- mynissanleaf.com・nissanleaf.carhackingwiki.com・ovms.readthedocs.io・minkara.carview.co.jp・docs.google.com・ubilab.mpu.edu.mo が WebFetch 不可（arxiv.org も継続）。B-59（65）のフォーラム・シート系13件は抜粋のみ。github.com の clone と raw は可、`gh api` はサブエージェントで拒否された
- 対処: 上記ホストを許可ドメインに追加

## 2026-12-25 実行分

### I-01 追記（2026-12-25）
- arxiv.org ほか多数のホスト（mdpi.com・tokyokankyo.jp・tsukuba.repo.nii.ac.jp・saemobilus.sae.org 等）が WebFetch で名前解決不可（I-01 継続）。B-64 の 28 件は全て抜粋のみ。

## 2026-12-26 実行分（2回目）
### I-01 追記（2026-12-26）
- arxiv.org・www.mlit.go.jp・car.watch.impress.co.jp が WebFetch で名前解決不可（I-01 継続）。B-59 は完了済みで、残り未着手は全て I-01/I-12 前提だった。68 は全て抜粋のみ。
### I-13 [手順] BACKLOG の完了済みテーマ（B-59）が未着手欄に残っていた — 2026-12-26 整理済み
- 完了処理時に未着手欄から削除する運用を徹底する。

### I-26 [環境] 2026-12-27: c-nexco.co.jp・e-nexco.co.jp・mlit.go.jp・express-highway.or.jp・trid.trb.org・repository.tudelft.nl・doaj.org・honda.co.jp・newsroom.aaa.com 等も WebFetch 不可 — 要オーナー対応
- 事実: arxiv.org を含め getaddrinfo ENOTFOUND。69 は全23件が抜粋のみ。I-01 と同根。ネットワーク許可ドメインの追加が必要

### I-27 [環境] 2026-12-29: arxiv.org・research.chalmers.se・marklines.com・jstage 等も WebFetch 不可（I-01 継続）— 要オーナー対応
- 事実: 起動時の arxiv.org/abs/1708.06374 取得が ENOTFOUND。B-71 を含む I-01 前提の全テーマを見送り。

### I-28 [環境] 2026-12-30: I-01 継続。raw.githubusercontent.com のみ WebFetch 可
- 事実: arxiv.org は ENOTFOUND。サブエージェントの調査でも autosar.org・sae.org・marklines.com・jstage 等が不可。raw.githubusercontent.com は到達でき、DBC/コードの本文確認は可能（B-74 の前提）。

### I-29 [環境] 2026-12-30（2回目）: I-01 継続。git clone（github.com）は可能で opendbc を取得できた
- 事実: arxiv.org は ENOTFOUND。B-74 は clone で実施。今後 DBC・コード系のテーマは clone で本文確認できる
- 注: B-74 の機械抽出は正規表現の取りこぼしあり（72 §5）。

### I-30 [環境] 2027-01-02: I-01 継続。arxiv・iihs・nhtsa・mlit・pubmed・iowa 等も WebFetch 不可
- 事実: 74 の全43件が検索抜粋のみ。サブエージェントは既出URL照合ができず、親が sources_index --check で実施した（手順上、照合は親で行う旨をプロンプトに明記すると良い）
