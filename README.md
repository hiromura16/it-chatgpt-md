# ChatGPTの使い方と業務別の質問例

**このページには、ChatGPTにそのまま貼り付けて使える質問例が137件あります。** このページと、業務利用が認められたChatGPTを別々のタブで開いてください。ファイルのダウンロードや追加設定は不要です。

**どれを使うか迷ったら**　[困りごとから選ぶ](docs/choose.md) ｜ [複数の仕事をつなぐ29の例](docs/routes.md) ｜ [AIの答えを自分で確かめる](docs/harness.md)

**障害が起きているとき**　[症状から調査方法を選ぶ](trouble.md) ｜ [過去の対処事例を探す](manuals/case-find.md) ｜ [解決手順をスキルにする](manuals/desk-author.md)

## まず、短いメモをまとめてみる

1. **下の枠内を全部コピーします。** 枠の右上にコピー用のボタンがあれば押します。見当たらない場合は、最初の「次の」から最後の「未定です。」までをマウスで選び、Windowsなら Ctrl+C、Macなら ⌘C を押します。
2. **ChatGPTで「新しいチャット」を開きます。** 画面の入力欄をクリックし、Windowsなら Ctrl+V、Macなら ⌘V で貼り付けます。
3. **そのまま送信します。** 内容が下の例だけになっていることを確認し、送信ボタンを押します。

```text
次の架空の会議メモを「決まったこと」「まだ決まっていないこと」の2つに分けてください。
メモにないことは付け足さないでください。

会議メモ
4月5日までに見積もりを取ることが決まりました。
新しいツールを導入するかどうかは未定です。
```

**こんな回答が返ってきたら成功です。**

> **決まったこと**　4月5日までに見積もりを取る。  
> **まだ決まっていないこと**　新しいツールを導入するかどうか。

「4月5日に導入する」と書いてあれば間違いです。4月5日は見積もりの期限です。同じチャットの入力欄に、次の一文を送ってみてください。

```text
4月5日は何の期限ですか？ 元のメモを読み直して、決まったことだけを書き直してください。
```

## 次に、自分の仕事に近いものを選ぶ

|やりたいこと|ここを開く|
|---|---|
|会議のメモを短くまとめたい|[報告・議事録](manuals/brief.md)|
|頼まれた仕事で何を確認すべきか知りたい|[依頼内容の整理](manuals/requirements.md)|
|見積もりが予算に収まるか確かめたい|[予算の計算](manuals/budget.md)|
|Notionに会議の記録を残したい|[Notion用の下書き](manuals/notion-meeting.md)|
|Asanaに登録する作業を洗い出したい|[Asana用の作業一覧](manuals/asana-task.md)|
|工場の計画と実績を比べたい|[製造日報](manuals/factory-daily.md)|
|昔のExcelマクロの動きを調べたい|[VBAの読み解き](manuals/reverse-vba.md)|
|SQLで変更する範囲を確認したい|[SQLの点検](manuals/sql-review.md)|

ほかの仕事は、このページで **Ctrl+F**（Macは **⌘F**）を押して「夜勤」「予算」「Kafka」などの言葉で探します。下の一覧では左端の業務名をクリックしてください。

### 開いたページの使い方

1. 「1」の枠内を全部コピーして、ChatGPTの新しいチャットに貼ります。長い文章もそのまま使えます。
2. 初回は例文のまま送ります。「2」の回答例と比べて、数字や日付、決まっていないことが合っているかを確認します。
3. 自分の仕事で使うときは「3」の記入例を見て、入力欄の最後にある「架空の入力」とその下の例だけを差し替えます。

**送る前に確認してください。** パスワード、個人情報、本番データは入力しません。送ってよいか分からない資料は貼らず、架空の例のまま試してください。ここで作るのは下書きです。NotionやAsanaへの登録、メール送信、データベースの変更は行いません。

[貼り替え方や、困ったときの対処を読む](start.md)

## よく使う組み合わせ

- [Notion議事録](manuals/notion-meeting.md) → [Asanaタスク案](manuals/collaboration-meeting-to-asana.md) → [週報](manuals/collaboration-weekly-to-notion.md)
- [工場の日報](manuals/factory-daily.md) → [不良の重点項目](manuals/factory-pareto.md) → [原因調査](manuals/factory-capa.md)
- [旧処理の呼出関係](manuals/legacy-map.md) → [判定条件の抽出](manuals/extract-rules.md) → [新旧照合](manuals/migration-check.md)

## 業務別の一覧

左端の業務名を選びます。右端のIDはスキルを指定するときの名前です。覚える必要はありません。

## MES・製造実績の保守

|目的|使う場面|ID|
|---|---|---|
|[MESの完了実績がERPに届かない](manuals/mes-posting.md)|製造完了なのに入庫伝票が見当たらない|mes-posting|
|[仕掛品の残数を追う](manuals/mes-wip.md)|前工程の完了数と次工程の着手数が合わない|mes-wip|
|[ロット履歴の欠落箇所を探す](manuals/mes-lot-history.md)|履歴が分割や再投入の途中で切れている|mes-lot-history|
|[MESの品目・工程マスターの適用版を調べる](manuals/mes-master.md)|特定の日付から指図だけが取り込めない|mes-master|

## ERP・基幹データ保守

|目的|使う場面|ID|
|---|---|---|
|[MESとERPの明細を突き合わせる](manuals/erp-reconcile.md)|合計の差をどの明細が作ったか知りたい|erp-reconcile|
|[取消・再計上のつながりを調べる](manuals/erp-reversal.md)|同じ注文に複数伝票が残る|erp-reversal|
|[月末の計上ずれを切り分ける](manuals/erp-cutoff.md)|月末の出荷と売上が翌月にずれる|erp-cutoff|
|[発注・入庫・請求の数量差を追う](manuals/erp-unit.md)|単位や換算により照合が合わない|erp-unit|

## アドミ系・申請・管理データの保守

|目的|使う場面|ID|
|---|---|---|
|[申請が承認待ちで止まる原因を調べる](manuals/admin-workflow.md)|承認済みのはずなのに次に進まない|admin-workflow|
|[異動日や組織マスターの期間ずれを調べる](manuals/admin-effective.md)|所属変更後に誤った承認先が表示される|admin-effective|
|[管理画面で見える範囲の違いを調べる](manuals/admin-access.md)|同じ役割でも片方だけ行が見えない|admin-access|
|[一括取込の欠落と重複を調べる](manuals/admin-import.md)|CSVの行数と登録件数が合わない|admin-import|

## 障害調査・資料の横断検索

|目的|使う場面|ID|
|---|---|---|
|[Notionとサーバー資料から過去の対処法を探す](manuals/case-find.md)|似た障害の対応記録がどこにあるか不明|case-find|
|[分散したソースと稼働版の関係を確認する](manuals/case-version.md)|同じファイル名の修正版が複数ある|case-version|
|[画面のエラーから旧コードの判定条件をたどる](manuals/case-trace.md)|メッセージは分かるが発生条件が不明|case-trace|
|[データ補正の前に影響と戻し方を点検する](manuals/case-repair.md)|欠損や重複を直す前に二次被害を防ぎたい|case-repair|
|[会話で決めた業務手順をスキルにする](manuals/desk-author.md)|確認した仕事の進め方を次回も使いたい|desk-author|

## Apache Airflow

|目的|使う場面|ID|
|---|---|---|
|[DAGの処理対象日を特定する](manuals/airflow-interval.md)|起動日と集計対象日がずれる|airflow-interval|
|[再試行の重複を点検する](manuals/airflow-retry.md)|失敗後に書込みが重複する|airflow-retry|
|[バックフィルの範囲を設計する](manuals/airflow-backfill.md)|過去データを再計算したい|airflow-backfill|
|[DAGの待ち状態を解釈する](manuals/airflow-dag.md)|タスクが開始されない|airflow-dag|

## データ分析

|目的|使う場面|ID|
|---|---|---|
|[データの基礎品質を点検する](manuals/analytics-profile.md)|集計前に表の癖を把握したい|analytics-profile|
|[比率を正しく統合する](manuals/analytics-weighted.md)|工場別と全社の割合が合わない|analytics-weighted|
|[時系列の変化を読み解く](manuals/analytics-trend.md)|月間比較に稼働日数の差がある|analytics-trend|
|[外れ値の扱いを検討する](manuals/analytics-outliers.md)|極端な値が平均を動かす|analytics-outliers|
|[ロット構成の変化を分析する](manuals/analytics-cohort.md)|全体の品質変化が現場感覚と違う|analytics-cohort|

## Asana

|目的|使う場面|ID|
|---|---|---|
|[プロジェクトの骨組みを作る](manuals/asana-project.md)|新規案件の進め方を共有したい|asana-project|
|[依頼をタスクに分ける](manuals/asana-task.md)|依頼が大きく完了を判断できない|asana-task|
|[遅延と停滞を見分ける](manuals/asana-progress.md)|進捗会議で優先確認先を絞りたい|asana-progress|
|[週報をまとめる](manuals/asana-weekly.md)|会議前に今週の変化を把握したい|asana-weekly|
|[依存関係からリスクを洗い出す](manuals/asana-risk.md)|一つの遅れが後工程へ波及しそう|asana-risk|
|[作業負荷を比較する](manuals/asana-workload.md)|特定の週に予定が集中する|asana-workload|
|[タスクの前後関係を検査する](manuals/asana-dependencies.md)|予定表が矛盾している|asana-dependencies|
|[依頼の受付項目を整える](manuals/asana-intake.md)|チケットの追加質問が多い|asana-intake|

## BigQuery

|目的|使う場面|ID|
|---|---|---|
|[クエリの費用見込みを読む](manuals/bigquery-cost.md)|定期集計の費用を見積もりたい|bigquery-cost|
|[パーティション条件を確認する](manuals/bigquery-partition.md)|一日分の集計で広い範囲を読む|bigquery-partition|
|[配列展開の件数を検算する](manuals/bigquery-unnest.md)|UNNEST後に親の金額が増えた|bigquery-unnest|
|[ジョブの遅延要因を整理する](manuals/bigquery-jobs.md)|同じ集計の所要時間が変化した|bigquery-jobs|

## NotionとAsanaの連携

|目的|使う場面|ID|
|---|---|---|
|[Notion議事録をAsanaタスク案にする](manuals/collaboration-meeting-to-asana.md)|会議後の対応漏れを防ぎたい|collaboration-meeting-to-asana|
|[Asana実績をNotion週報にする](manuals/collaboration-weekly-to-notion.md)|担当外の人にも状況を伝えたい|collaboration-weekly-to-notion|
|[Notion要件をAsana作業へ展開する](manuals/collaboration-spec-to-asana.md)|要件漏れを防ぎたい|collaboration-spec-to-asana|
|[Asana障害記録をNotion記事にする](manuals/collaboration-incident-to-notion.md)|対応完了後に知見を共有したい|collaboration-incident-to-notion|

## SQL・データ分析

|目的|使う場面|ID|
|---|---|---|
|[SQL更新の影響を点検する](manuals/sql-review.md)|データ修正依頼の条件に漏れがないか調べたい|sql-review|
|[集計結果を検算する](manuals/data-check.md)|配布前にレポートの数字を確認したい|data-check|
|[ダッシュボードを設計する](manuals/dashboard.md)|月次報告の数字から対応が選べない|dashboard|

## Debezium・CDC

|目的|使う場面|ID|
|---|---|---|
|[変更イベントを業務状態に戻す](manuals/debezium-events.md)|CDCの件数と現在行数が違う|debezium-events|
|[削除とトゥームストーンを区別する](manuals/debezium-delete.md)|削除件数が合わない|debezium-delete|
|[初期読込と差分を照合する](manuals/debezium-snapshot.md)|初期移行時の二重計上が疑われる|debezium-snapshot|
|[変更伝播の遅延を切り分ける](manuals/debezium-latency.md)|DB更新が帳票に届くまで長い|debezium-latency|

## 設計・開発・テスト

|目的|使う場面|ID|
|---|---|---|
|[システム構成を比較する](manuals/design.md)|設計の選択理由を後から説明したい|design|
|[コード変更をレビューする](manuals/change-review.md)|マージ前に仕様からの逸脱を探したい|change-review|
|[不具合の原因を切り分ける](manuals/debug.md)|症状はあるが原因が特定できない|debug|
|[テストケースを設計する](manuals/test-design.md)|仕様の境界や異常系を漏れなく確認したい|test-design|
|[リリース可否の材料を整理する](manuals/release.md)|変更の反映前に抜けを確認したい|release|

## 工場・製造業

|目的|使う場面|ID|
|---|---|---|
|[設備総合効率を分解する](manuals/factory-oee.md)|生産性低下の内訳を説明したい|factory-oee|
|[初回合格率と最終良品率を比較する](manuals/factory-yield.md)|再検査で検査件数が膨らむ|factory-yield|
|[夜勤の実績を業務日へ割り当てる](manuals/factory-shift.md)|深夜の実績が翌日計上される|factory-shift|
|[停止時間の重複を解消する](manuals/factory-downtime.md)|停止の総和が操業時間を超える|factory-downtime|
|[ロットの分割と合流を追跡する](manuals/factory-lot.md)|対象原料を使った製品を確認したい|factory-lot|
|[不良の重点項目を把握する](manuals/factory-pareto.md)|件数の多い不良を絞りたい|factory-pareto|
|[生産計画と実績を照合する](manuals/factory-plan-actual.md)|品番ごとの不足を捉えたい|factory-plan-actual|
|[交替時の申し送りを作る](manuals/factory-handoff.md)|未解決の事象を次の班に渡したい|factory-handoff|
|[朝会用の製造日報を作る](manuals/factory-daily.md)|昨日の実績と今日判断する点をまとめたい|factory-daily|
|[原因調査と是正処置の記録を作る](manuals/factory-capa.md)|再発を防ぐために仮説を整理したい|factory-capa|

## 予算・費用対効果

|目的|使う場面|ID|
|---|---|---|
|[予算差異を説明する](manuals/budget.md)|見積と年度予算の差を上申前に確かめたい|budget|
|[費用対効果を試算する](manuals/cost-scenario.md)|席数や利用率によって導入判断が変わる|cost-scenario|

## DX・RPA・SharePoint

|目的|使う場面|ID|
|---|---|---|
|[業務改善の小さな実験を作る](manuals/dx-trial.md)|転記作業を自動化する前に効果を確かめたい|dx-trial|
|[RPA中断時の再開条件を整理する](manuals/rpa-restart.md)|送信直後にロボットが止まった|rpa-restart|
|[SharePointの閲覧範囲を整理する](manuals/sharepoint-access.md)|サイト移行前に意図した公開範囲を点検したい|sharepoint-access|

## Kafka

|目的|使う場面|ID|
|---|---|---|
|[消費の遅れを分解する](manuals/kafka-lag.md)|特定のパーティションだけ遅い|kafka-lag|
|[イベント順序の保証範囲を調べる](manuals/kafka-ordering.md)|更新前後が入れ替わって見える|kafka-ordering|
|[再読込の重複影響を見積もる](manuals/kafka-replay.md)|過去区間の再処理を検討している|kafka-replay|
|[再割当の影響を整理する](manuals/kafka-rebalance.md)|消費速度が周期的に落ちる|kafka-rebalance|

## データレイクハウス

|目的|使う場面|ID|
|---|---|---|
|[データ層の役割を設計する](manuals/lakehouse-layers.md)|生データと指標の境界が曖昧|lakehouse-layers|
|[スキーマ変更の影響を追う](manuals/lakehouse-schema.md)|上流の型が変わる|lakehouse-schema|
|[スナップショットの差分を説明する](manuals/lakehouse-snapshot.md)|同じ日付の数字が後で変わる|lakehouse-snapshot|
|[履歴保持と再処理を照合する](manuals/lakehouse-retention.md)|障害時に何日前まで戻せるか知りたい|lakehouse-retention|

## レガシー保守・移行

|目的|使う場面|ID|
|---|---|---|
|[レガシー処理を地図にする](manuals/legacy-map.md)|引継ぎ前に開始点と更新先を知りたい|legacy-map|
|[ソースから業務ルールを抽出する](manuals/extract-rules.md)|設計書のないシステムの判定条件を言語化したい|extract-rules|
|[新旧システムの結果を照合する](manuals/migration-check.md)|移行後に失われた仕様を見つけたい|migration-check|

## Notion

|目的|使う場面|ID|
|---|---|---|
|[社内Wikiの入口を作る](manuals/notion-wiki.md)|初めての人が手順にたどり着けない|notion-wiki|
|[Notionの議事録を作る](manuals/notion-meeting.md)|後日、決定理由と宿題を追いたい|notion-meeting|
|[台帳のプロパティを決める](manuals/notion-database.md)|Excel台帳をNotionに移したい|notion-database|
|[複数の台帳を関連付ける](manuals/notion-relations.md)|案件ごとの問い合わせ件数を知りたい|notion-relations|
|[目的ごとのビューを作る](manuals/notion-views.md)|完了済みと期限超過が混ざる|notion-views|
|[期限判定の数式を設計する](manuals/notion-formula.md)|日付が空の行まで遅延になる|notion-formula|
|[要件ページを作る](manuals/notion-spec.md)|仕様の合意範囲を追跡したい|notion-spec|
|[操作マニュアルを書く](manuals/notion-manual.md)|画面操作を人に引き継ぎたい|notion-manual|
|[障害を再利用可能な知識にする](manuals/notion-knowledge.md)|過去の対処を症状から探したい|notion-knowledge|
|[設計判断を記録する](manuals/notion-adr.md)|設計変更の背景が後から分からない|notion-adr|
|[新任者向けの学習ページを作る](manuals/notion-onboarding.md)|着任後の学習順が不明|notion-onboarding|
|[引継ぎページを作る](manuals/notion-handover.md)|担当交代で定例作業が抜けそう|notion-handover|
|[用語辞典を整える](manuals/notion-glossary.md)|部署間で同じ用語が違う意味を持つ|notion-glossary|
|[社内システム台帳を作る](manuals/notion-catalog.md)|担当や依存先が散在している|notion-catalog|
|[ライセンス更新台帳を作る](manuals/notion-license.md)|自動更新の通知期限を逃しそう|notion-license|
|[変更案内を作る](manuals/notion-release-notes.md)|技術的な変更履歴を利用者に伝えたい|notion-release-notes|
|[共有範囲の棚卸しをする](manuals/notion-permissions.md)|ページを部門外に案内する前に確認したい|notion-permissions|
|[重複ページを整理する](manuals/notion-cleanup.md)|似た手順書が複数ある|notion-cleanup|
|[記事の見直し計画を立てる](manuals/notion-review-cycle.md)|情報が古い記事を優先して見直したい|notion-review-cycle|
|[既存文書の移行を設計する](manuals/notion-migration.md)|SharePointなどから資料を整理して移したい|notion-migration|
|[技術調査を出典付きで残す](manuals/notion-research.md)|比較結果の根拠を後で再確認したい|notion-research|
|[リスク台帳を整備する](manuals/notion-risks.md)|懸念事項と発生済み問題が混ざる|notion-risks|
|[定型ページの雛形を設計する](manuals/notion-template.md)|案件ごとに記録項目のばらつきがある|notion-template|
|[週次の更新を要約する](manuals/notion-digest.md)|多数のページ変更から読むべき点を知りたい|notion-digest|

## インフラ・運用・障害

|目的|使う場面|ID|
|---|---|---|
|[インフラ変更を計画する](manuals/ops-plan.md)|サーバーやネットワーク変更の影響を見積もりたい|ops-plan|
|[障害の初報を作る](manuals/incident.md)|原因調査中に状況を共有したい|incident|
|[運用手順書を作る](manuals/runbook.md)|担当交代時に作業の判断基準を残したい|runbook|
|[サーバー容量の見通しを出す](manuals/capacity.md)|追加容量の調達時期を検討したい|capacity|

## 企画・報告・調達

|目的|使う場面|ID|
|---|---|---|
|[報告・議事録をまとめる](manuals/brief.md)|会議後に決定事項と提案が混ざっている|brief|
|[要件と受入条件を整理する](manuals/requirements.md)|依頼が「もっと便利に」のまま開発に渡りそう|requirements|
|[短期の作業計画を組む](manuals/sprint-plan.md)|依存関係がある作業を限られた日数に収めたい|sprint-plan|
|[調達候補を比較する](manuals/vendor-review.md)|見積ごとに支援内容が違い比較しにくい|vendor-review|

## スキル評価

|目的|使う場面|ID|
|---|---|---|
|[スキルの品質を評価する](manuals/skill-eval.md)|配布前に想定外の回答を減らしたい|skill-eval|

## 調査

|目的|使う場面|ID|
|---|---|---|
|[調査の範囲を決める](manuals/research-plan.md)|何を調べれば判断できるか不明|research-plan|
|[主張と出典を照合する](manuals/research-evidence.md)|複数の資料の記載が矛盾する|research-evidence|
|[製品のサポート期限を調べる](manuals/research-eol.md)|更新時期の根拠が必要|research-eol|
|[技術検証の計画を作る](manuals/research-poc.md)|候補技術の採否を定量化したい|research-poc|
|[現場ヒアリングを設計する](manuals/research-interview.md)|文書にない例外を知りたい|research-interview|
|[技術候補を比較する](manuals/research-compare.md)|条件が違うベンチマークを整理したい|research-compare|

## リバースエンジニアリング

|目的|使う場面|ID|
|---|---|---|
|[C#の依存注入を追う](manuals/reverse-csharp.md)|インターフェースの実装先が分からない|reverse-csharp|
|[Javaのトランザクション境界を読む](manuals/reverse-java.md)|更新のまとまりを知りたい|reverse-java|
|[C++のオブジェクト寿命を整理する](manuals/reverse-cpp.md)|保守前に所有者を把握したい|reverse-cpp|
|[VBAのイベントと帳票を復元する](manuals/reverse-vba.md)|Excelを開いた時の処理を理解したい|reverse-vba|
|[JavaScriptの非同期順序を読む](manuals/reverse-js.md)|画面の更新順を説明したい|reverse-js|
|[Pythonバッチの入出力を復元する](manuals/reverse-python.md)|定期処理の引数や生成物が不明|reverse-python|
|[ストアド処理のデータ系統を復元する](manuals/reverse-sql-flow.md)|帳票列の出どころを追いたい|reverse-sql-flow|
|[夜間ジョブの依存関係を復元する](manuals/reverse-batch.md)|ジョブ順と業務日の関係が不明|reverse-batch|

## Apache Spark

|目的|使う場面|ID|
|---|---|---|
|[タスクの偏りを調べる](manuals/spark-skew.md)|一部のタスクだけ終わらない|spark-skew|
|[シャッフル負荷を読む](manuals/spark-shuffle.md)|結合や集約の通信量が大きい|spark-shuffle|
|[Structured Streamingの遅延を調べる](manuals/spark-stream.md)|遅着イベントが集計に現れない|spark-stream|
|[小さいファイルの影響を整理する](manuals/spark-files.md)|読取開始が遅い|spark-files|

## SQL設計・保守

|目的|使う場面|ID|
|---|---|---|
|[結合で増えた行を調べる](manuals/sql-joins.md)|JOIN後に金額が倍増する|sql-joins|
|[最新行を一意に決める](manuals/sql-latest.md)|同一時刻に複数の更新がある|sql-latest|
|[NULLと未登録行の違いを調べる](manuals/sql-nulls.md)|除外条件で全件が消えた|sql-nulls|
|[実行計画を読解する](manuals/sql-plan.md)|集計時間が長く原因を絞りたい|sql-plan|

## 問い合わせ・FAQ

|目的|使う場面|ID|
|---|---|---|
|[問い合わせの優先度を整理する](manuals/ticket-triage.md)|複数の依頼の初動順を決めたい|ticket-triage|
|[問い合わせをFAQにする](manuals/kb-article.md)|同じ質問を何度も受ける|kb-article|

## 仕事の途中で使う資料

- [複数のスキルを組み合わせる](guide.md)
- [変更前の確認と夜勤データの検算例](docs/workflow.md)
- [資料の出典と版を記録する](templates/evidence.md)
- [調査結果を引き継ぐ](templates/investigation.md)
- [工程ごとの確認事項を残す](templates/handoff.md)
- [繰り返す作業をスキルにする](skill-making.md)

## 参考資料

[Anthropicの業務プラグインを日本語で読む](references/knowledge-work-plugins-ja/README.md)　他の業務手順や書き方を調べたいときに使えます。
