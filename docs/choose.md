# 困りごとからスキルを選ぶ

[全137件の一覧](../README.md) ｜ [初めての方へ](../start.md) ｜ [障害が起きているとき](../trouble.md)

**表から1件選んで、リンク先の実行例を試します。** 例えば、会議で何を決めたか確認するなら、クローンしたフォルダーでこの1行を実行します。コマンドの入力場所に迷ったら[初めての方へ](../start.md)から始めてください。

```sh
python run.py demo brief
```

「仕様確認」は決定、「一括移行」は合意がないため提案に分かれます。表示が `HOLD` になるのは、未合意の内容が残っているためです。メモに書かれているだけの提案を決定事項に含めていないか確認します。

|いま困っていること|最初に試すスキル|
|---|---|
|頼まれたことが曖昧で、着手できない|[依頼元に聞くことを整理する](../manuals/requirements.md)|
|会議の後で、決まったことを確認したい|[決定と提案を仕分ける](../manuals/brief.md)|
|前にも似たエラーがあったはず|[過去の対処事例を探す](../manuals/case-find.md)|
|申請が次の人へ進まない|[承認経路を確認する](../manuals/admin-workflow.md)|
|工場では完成したのに入庫が見えない|[製造完了から入庫まで追う](../manuals/mes-posting.md)|
|集計結果が手元の数字と違う|[分母と集計単位を確認する](../manuals/data-check.md)|
|古いプログラムのどこから読めばよいか分からない|[入口・呼出先・更新先を整理する](../manuals/legacy-map.md)|

**自分の内容で試す前に**　[例の差し替え方](../start.md)を確認します。認証情報、個人情報、本番データは入れません。入力許可が不明なら架空例のままにします。誤送信や本来見えない情報の表示に気づいた場合は利用を止め、履歴を消さずに上長と社内の情報セキュリティ窓口へ報告します。

## 似たスキルの使い分け

左から順に全部使う必要はありません。必要な答えが出たらそこで終わります。このページ内を探すときは、Windowsなら Ctrl+F、Macなら ⌘F で「見積」「夜勤」「Kafka」などを検索できます。

### 会議・依頼・予算

|困りごと|どちらから始めるか|
|---|---|
|会議内容を残したい|短い共有文なら[報告・議事録](../manuals/brief.md)。後から決定理由をたどるなら[Notion議事録](../manuals/notion-meeting.md)|
|仕事を小さくしたい|ゴールが未定なら[要件整理](../manuals/requirements.md)。ゴールが決まっていれば[短期計画](../manuals/sprint-plan.md)|
|見積を選びたい|契約条件の違いは[調達候補比較](../manuals/vendor-review.md)。予算に収まるかは[予算差額](../manuals/budget.md)。利用率で効果がどう変わるかは[費用対効果](../manuals/cost-scenario.md)|
|手作業を減らしたい|現状が見えないなら[現場で聞くこと](../manuals/research-interview.md)。件数と時間が分かれば[小さな改善実験](../manuals/dx-trial.md)|

### Notionで資料を作る・整える

|困りごと|作りたいものから選ぶ|
|---|---|
|どこに何を置くか迷う|入口は[社内Wiki](../manuals/notion-wiki.md)、毎回の書式は[ページのひな形](../manuals/notion-template.md)、部署ごとの言葉の違いは[用語辞典](../manuals/notion-glossary.md)|
|一覧表を作りたい|列の設計は[台帳](../manuals/notion-database.md)、別の台帳との対応は[関連付け](../manuals/notion-relations.md)、絞り込みは[ビュー](../manuals/notion-views.md)、期限の自動判定案は[数式](../manuals/notion-formula.md)|
|開発の経緯を残したい|何を作るかは[要件](../manuals/notion-spec.md)、選んだ理由は[設計判断](../manuals/notion-adr.md)、調べた根拠は[調査記録](../manuals/notion-research.md)|
|管理対象を一覧にしたい|[社内システム](../manuals/notion-catalog.md)・[ライセンス更新](../manuals/notion-license.md)・[リスクと発生済みの課題](../manuals/notion-risks.md)|
|交代する人に伝えたい|手順そのものは[操作マニュアル](../manuals/notion-manual.md)、直近の宿題は[引継ぎ](../manuals/notion-handover.md)、初日から学ぶ順番は[新任者向け案内](../manuals/notion-onboarding.md)|
|記事が増えて探せない|似た記事をまとめるなら[重複整理](../manuals/notion-cleanup.md)、古い記述を探すなら[見直し予定](../manuals/notion-review-cycle.md)|
|変更点を知らせたい|製品の変更は[リリース案内](../manuals/notion-release-notes.md)、複数ページの更新は[週次まとめ](../manuals/notion-digest.md)|
|社内資料を移したい|[移行対象と件数](../manuals/notion-migration.md)を確認し、転記前に[共有範囲](../manuals/notion-permissions.md)を照合。元がSharePointなら[継承と個別共有](../manuals/sharepoint-access.md)も確認|

### Asanaで仕事を分ける・追う

|困りごと|選び方|
|---|---|
|仕事を受け付けて登録したい|最初に聞く項目は[受付フォーム案](../manuals/asana-intake.md)、案件全体の節目は[プロジェクト案](../manuals/asana-project.md)、1件ずつの作業は[タスク分割](../manuals/asana-task.md)|
|作業が遅れている|今の遅れは[進捗確認](../manuals/asana-progress.md)、互いに待っているなら[依存関係](../manuals/asana-dependencies.md)、今後の波及は[リスク](../manuals/asana-risk.md)|
|週次会議に備えたい|先週から何が変わったかは[週報](../manuals/asana-weekly.md)、来週の予定が入り切るかは[作業負荷](../manuals/asana-workload.md)|
|Notionの内容をAsanaへ渡したい|決定事項が元なら[議事録から作業案](../manuals/collaboration-meeting-to-asana.md)、仕様が元なら[要件から設計・試験の作業案](../manuals/collaboration-spec-to-asana.md)|
|Asanaの結果をNotionへ残したい|週の成果は[週報ページ案](../manuals/collaboration-weekly-to-notion.md)、復旧後の経緯は[障害記事案](../manuals/collaboration-incident-to-notion.md)|

ここで作るのは下書きです。NotionやAsanaの検索、登録、更新、通知は自動で行われません。転記前に元の記録と重複していないか、読み手全員に共有してよいかを確認します。

### 問い合わせ・申請・障害

|困りごと|選び方|
|---|---|
|連絡が重なった|対応順を決める材料は[問い合わせの優先度](../manuals/ticket-triage.md)、関係者への状況共有は[障害初報](../manuals/incident.md)|
|前の対処法が使えるか分からない|[過去事例の探索](../manuals/case-find.md)の後に[稼働版との一致](../manuals/case-version.md)を確認。画面の文言しか分からなければ[エラーから判定条件を追う](../manuals/case-trace.md)|
|承認や表示がおかしい|申請の停滞は[承認経路](../manuals/admin-workflow.md)、異動後の宛先違いは[組織の適用日](../manuals/admin-effective.md)、表示差は[閲覧範囲](../manuals/admin-access.md)|
|一括処理が途中で止まった|CSVは[一括取込の照合](../manuals/admin-import.md)、ロボットは[RPA再開条件](../manuals/rpa-restart.md)。補正の前に[影響と戻し方](../manuals/case-repair.md)を整理|
|再発に備えたい|利用者向けは[FAQ](../manuals/kb-article.md)、保守用は[障害ナレッジ](../manuals/notion-knowledge.md)、次回の調べ方は[スキルの作成](../manuals/desk-author.md)と[評価](../manuals/skill-eval.md)|

### 工場・製造実行システム（MES）・基幹システム（ERP）

|困りごと|差が出た場所から選ぶ|
|---|---|
|生産実績を伝えたい|朝会は[製造日報](../manuals/factory-daily.md)、次の班へは[申し送り](../manuals/factory-handoff.md)、品番別の不足は[計画と実績](../manuals/factory-plan-actual.md)|
|生産性や品質が落ちた|設備全体は[設備総合効率（OEE）](../manuals/factory-oee.md)、停止が重なるなら[停止時間](../manuals/factory-downtime.md)、再検査があるなら[初回と最終の良品率](../manuals/factory-yield.md)|
|不良の対策を検討したい|件数の内訳は[不良の重点項目](../manuals/factory-pareto.md)、原因の裏付けと対策後の確認は[是正処置](../manuals/factory-capa.md)|
|材料や仕掛品を追いたい|分割・合流のつながりは[ロット追跡](../manuals/factory-lot.md)、履歴が途切れるなら[MESの履歴調査](../manuals/mes-lot-history.md)、工程間の数量差は[仕掛品残数](../manuals/mes-wip.md)|
|製造指図や実績が見えない|指図を取り込めないなら[品目・工程マスターの適用版](../manuals/mes-master.md)、製造完了後に伝票がなければ[入庫までの経路](../manuals/mes-posting.md)|
|数量の合計が合わない|差のある行を探すなら[明細照合](../manuals/erp-reconcile.md)、箱と個が混在するなら[単位換算](../manuals/erp-unit.md)、同じ注文の伝票が複数なら[取消・再計上](../manuals/erp-reversal.md)|
|日付をまたいで数字がずれる|夜勤は[工場の業務日](../manuals/factory-shift.md)、月末の出荷と売上は[締めと計上日](../manuals/erp-cutoff.md)|

### 技術調査・アプリ開発・インフラ

|困りごと|選び方|
|---|---|
|調べものを頼まれた|問いが曖昧なら[調査計画](../manuals/research-plan.md)、資料同士が食い違えば[出典照合](../manuals/research-evidence.md)、保守期限なら[製品サポート](../manuals/research-eol.md)|
|採用技術を決めたい|既存資料は[比較](../manuals/research-compare.md)、自分たちで測るなら[検証計画](../manuals/research-poc.md)、構成案の利点と代償は[設計比較](../manuals/design.md)|
|改修を確かめたい|症状からは[原因の切り分け](../manuals/debug.md)、仕様からは[テスト設計](../manuals/test-design.md)、変更箇所からは[差分レビュー](../manuals/change-review.md)、反映前は[リリース確認](../manuals/release.md)|
|サーバーやネットワークを保守したい|増設時期は[容量予測](../manuals/capacity.md)、変更の影響と切戻しは[変更計画](../manuals/ops-plan.md)、繰り返す作業は[運用手順書](../manuals/runbook.md)|

### リバースエンジニアリング・既存ソースの読解

保守を許された資料だけを使います。[全体の呼出関係](../manuals/legacy-map.md)から、分からない箇所に対応するスキルを選びます。

|読みたい箇所|スキル|
|---|---|
|呼び出される実装や更新範囲|[C#の実装先](../manuals/reverse-csharp.md)・[Javaのトランザクション](../manuals/reverse-java.md)・[C++の所有者と寿命](../manuals/reverse-cpp.md)|
|処理が動き出すタイミング|[Excel VBAのイベント](../manuals/reverse-vba.md)・[JavaScriptの非同期処理](../manuals/reverse-js.md)|
|夜間処理と帳票のつながり|[ジョブの前後関係](../manuals/reverse-batch.md)・[Pythonの入出力](../manuals/reverse-python.md)・[SQLで帳票列の出所を追う](../manuals/reverse-sql-flow.md)|
|動きの意味を確かめたい|現行処理は[業務ルールの抽出](../manuals/extract-rules.md)、移行後の違いは[新旧結果の照合](../manuals/migration-check.md)。どちらが正しいかは業務の要求と照合|

### データ分析・SQL・BigQuery

|困りごと|選び方|
|---|---|
|集計前に表を確かめたい|全体を眺めるなら[欠損や重複](../manuals/analytics-profile.md)、極端な値があるなら[外れ値](../manuals/analytics-outliers.md)|
|割合や推移の説明に困る|拠点別の率をまとめるなら[加重集計](../manuals/analytics-weighted.md)、期間の長さが違えば[時系列比較](../manuals/analytics-trend.md)、品種の割合が変われば[構成比分析](../manuals/analytics-cohort.md)|
|数字を共有したい|計算の裏付けは[検算](../manuals/data-check.md)、見せ方と判断基準は[ダッシュボード設計](../manuals/dashboard.md)|
|SQLの結果が増減した|表をつないだ後なら[結合](../manuals/sql-joins.md)、除外条件の後なら[NULL](../manuals/sql-nulls.md)、複数版が残るなら[最新行の選択](../manuals/sql-latest.md)、配列を展開したなら[BigQueryのUNNEST](../manuals/bigquery-unnest.md)|
|SQLを変更する予定がある|更新対象は[影響範囲](../manuals/sql-review.md)、時間がかかる箇所は[実行計画の読解](../manuals/sql-plan.md)|
|BigQueryの処理が重い|読みすぎは[パーティション条件](../manuals/bigquery-partition.md)、待ち時間は[ジョブ比較](../manuals/bigquery-jobs.md)、料金は[費用見込み](../manuals/bigquery-cost.md)|

### データ連携・処理基盤

どこでずれたか分からない場合は、[工場データが3件から1件になる例](../guide.md)を先に読みます。次の表は調査する場所が分かったときに使います。

|どこが気になるか|スキル|
|---|---|
|DebeziumでDBの変更を受け取る|[変更と最終状態](../manuals/debezium-events.md)・[削除の数え方](../manuals/debezium-delete.md)・[初期読込と差分](../manuals/debezium-snapshot.md)・[伝播の遅れ](../manuals/debezium-latency.md)|
|Kafkaでイベントを渡す|[消費の遅れ](../manuals/kafka-lag.md)・[順序の保証範囲](../manuals/kafka-ordering.md)・[再読込の影響](../manuals/kafka-replay.md)・[担当の再割当](../manuals/kafka-rebalance.md)|
|Sparkで処理する|[一部だけ遅い](../manuals/spark-skew.md)・[転送量が多い](../manuals/spark-shuffle.md)・[遅れて届いたデータ](../manuals/spark-stream.md)・[小さなファイルが多い](../manuals/spark-files.md)|
|レイクハウスに保存する|[層ごとの役割](../manuals/lakehouse-layers.md)・[列や型の変更](../manuals/lakehouse-schema.md)・[保存時点の差](../manuals/lakehouse-snapshot.md)・[履歴の保持期間](../manuals/lakehouse-retention.md)|
|Airflowで処理を動かす|[対象日](../manuals/airflow-interval.md)・[開始待ち](../manuals/airflow-dag.md)・[再試行の重複](../manuals/airflow-retry.md)・[過去分の再計算](../manuals/airflow-backfill.md)|

## 2つ目のスキルに引き継ぐとき

会議で「見積を取る」と決め、購入は保留になったとします。[議事録](../manuals/notion-meeting.md)を元の記録と照合し、[タスク案](../manuals/collaboration-meeting-to-asana.md)に決定した作業だけを渡します。

1. 次のコマンドで入力見本を作ります。同名のファイルを既に使っている場合は、別の名前を決めてこの後のコマンドでも同じ名前を使います。

```sh
python run.py sample collaboration-meeting-to-asana --out .work/meeting.json
```

2. テキストエディターで `.work/meeting.json` を開き、中身を次の例に置き換えてUTF-8で保存します。ここでは登録済みの項目がないと確認できたため、`登録済` は空の配列にします。まだ調べていない場合は、先に既存タスクと照合してください。

```json
{
  "会議": "N1",
  "登録済": [],
  "項目": [
    {"ID": "A", "作業": "見積を取る", "担当": "未定", "期限": "未定", "合意": true}
  ]
}
```

3. 次の1行を実行します。

```sh
python run.py run collaboration-meeting-to-asana .work/meeting.json
```

`保留` に A が入り、`起票案` は空になります。担当と期限を決めて再実行すると、見積取得だけが起票案に入ります。練習では担当を「甲」、期限を「2026-05-01」にして試してください。Asanaへの登録や通知は行いません。

[仕事をつなぐ進め方](routes.md) ｜ [スキルの一覧に戻る](../README.md)
