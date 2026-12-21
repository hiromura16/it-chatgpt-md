# 仕事をつなぐ29の進め方

[最初の一件を選ぶ](choose.md) ｜ [仕事の進め方と記録](harness.md) ｜ [一覧](../README.md)

困りごとに近い見出しを探し、必要な手順を選びます。リンク先のマニュアルでは、架空例を実行してから入力を差し替えられます。ここで紹介する29通りには選択肢が含まれます。「次に渡すもの」を確認してから必要な工程へ進み、矛盾が出たら該当する入力に戻ります。

### 金額を次の計算に渡してみる

クローンしたフォルダーで、架空の案件 `trial` を作ります。この例では見積の検算から費用対効果の試算までをつないであります。`trial` を既に使っている場合は、以降の3か所を同じ未使用の名前に置き換えてください。

```sh
python run.py init trial estimate
```

見積工程 `estimate` は人の照合待ちです。後続の `benefit` は `WAIT` のままです。初期費6万円と月額2万2千円の12か月分で、合計32万4千円。予算30万円を2万4千円超えます。この計算が合っていると確認できたら、照合したことを記録します。

```sh
python run.py accept trial estimate
```

これで `benefit` に32万4千円が渡ります。作業の続きを見るには次の1行を使います。

```sh
python run.py resume trial
```

利用率80％の場合は時間価値が支払額を10万8千円上回り、40％では逆に10万8千円下回ります。手作業の削減が現金の節約につながるかは別に確認してください。`accept` で記録するのは計算の照合までです。予算超過の扱いは未決です。

ほかの組み合わせでは、まず[必要な項目を選んで渡す例](choose.md)を試してください。工程間の参照を設定する方法と停止条件は[仕事の進め方と記録](harness.md)にあります。

## 見積を予算に収めたい

[budget](../manuals/budget.md) ・ [cost-scenario](../manuals/cost-scenario.md) ・ [vendor-review](../manuals/vendor-review.md)

**次に渡すもの**　対象年度の現金支出、削減時間、契約外の費用を別欄にする。

**判断の前に**　税区分と支払月をそろえて経理が再計算する。

## 試行を続けるか判断したい

[research-interview](../manuals/research-interview.md) ・ [dx-trial](../manuals/dx-trial.md) ・ [research-poc](../manuals/research-poc.md) ・ [research-compare](../manuals/research-compare.md)

**次に渡すもの**　現状値と比較条件、失敗の判定、検証環境の制約を渡す。

**判断の前に**　試行時だけの補助工数を含めて利用者が採否を決める。

## 技術や製品を調べたい

[research-plan](../manuals/research-plan.md) ・ [research-evidence](../manuals/research-evidence.md) ・ [research-eol](../manuals/research-eol.md) ・ [notion-research](../manuals/notion-research.md)

**次に渡すもの**　対象版、契約種別、原典の日付と異説を残す。

**判断の前に**　保守終了日と有償延長の条件が別か確認する。

## 会議を仕事につなげたい

[brief](../manuals/brief.md) ・ [collaboration-meeting-to-asana](../manuals/collaboration-meeting-to-asana.md) ・ [asana-task](../manuals/asana-task.md) ・ [asana-intake](../manuals/asana-intake.md)

**次に渡すもの**　決定済みの内容だけを取り出す。未定の担当・期限を補わない。

**判断の前に**　依頼者が重複と担当の了承を確認する。

## 計画を組みたい

[requirements](../manuals/requirements.md) ・ [asana-project](../manuals/asana-project.md) ・ [asana-dependencies](../manuals/asana-dependencies.md) ・ [asana-workload](../manuals/asana-workload.md) ・ [sprint-plan](../manuals/sprint-plan.md)

**次に渡すもの**　受入条件、前提タスク、稼働可能な時間を渡す。

**判断の前に**　循環がなく、休暇と兼務を引いた時間内か確認する。

## 進捗とリスクを伝えたい

[asana-progress](../manuals/asana-progress.md) ・ [asana-risk](../manuals/asana-risk.md) ・ [asana-weekly](../manuals/asana-weekly.md) ・ [collaboration-weekly-to-notion](../manuals/collaboration-weekly-to-notion.md) ・ [notion-digest](../manuals/notion-digest.md)

**次に渡すもの**　集計基準日と対象IDを固定し、遅延の根拠と相談事項を渡す。

**判断の前に**　前週の完了を再加算せず、共有先で閲覧可能か確認する。

## 仕様を実装の単位に分けたい

[notion-spec](../manuals/notion-spec.md) ・ [notion-adr](../manuals/notion-adr.md) ・ [collaboration-spec-to-asana](../manuals/collaboration-spec-to-asana.md) ・ [design](../manuals/design.md)

**次に渡すもの**　要求ID、選ばなかった案、利用者の受入条件を渡す。

**判断の前に**　未決の仕様を確定扱いしたタスクを戻す。

## 修正案を出荷前に確認したい

[debug](../manuals/debug.md) ・ [change-review](../manuals/change-review.md) ・ [test-design](../manuals/test-design.md) ・ [release](../manuals/release.md) ・ [notion-release-notes](../manuals/notion-release-notes.md)

**次に渡すもの**　再現条件、変更差分、変更しない動作、試験結果と未実施を渡す。

**判断の前に**　切戻し後のデータ整合と実測がそろうまで公開を保留する。

## Notionの台帳を設計したい

[notion-database](../manuals/notion-database.md) ・ [notion-relations](../manuals/notion-relations.md) ・ [notion-views](../manuals/notion-views.md) ・ [notion-formula](../manuals/notion-formula.md) ・ [notion-template](../manuals/notion-template.md)

**次に渡すもの**　一行の意味、関連先の件数、空欄ルール、利用者別の表示例を渡す。

**判断の前に**　関連ゼロ件と複数件で式を手計算し、非表示と権限を区別する。

## Notionで知識を残したい

[notion-meeting](../manuals/notion-meeting.md) ・ [notion-knowledge](../manuals/notion-knowledge.md) ・ [notion-glossary](../manuals/notion-glossary.md) ・ [notion-wiki](../manuals/notion-wiki.md) ・ [notion-catalog](../manuals/notion-catalog.md)

**次に渡すもの**　決定事項、用語の別名、正本の参照先、更新担当を渡す。

**判断の前に**　同名の別業務を誤って統合していないか確認する。

## 担当交代に備えたい

[notion-manual](../manuals/notion-manual.md) ・ [notion-handover](../manuals/notion-handover.md) ・ [notion-onboarding](../manuals/notion-onboarding.md) ・ [notion-review-cycle](../manuals/notion-review-cycle.md)

**次に渡すもの**　初回の操作、例外時の連絡先、未完作業と有効期限を渡す。

**判断の前に**　初めて読む人が架空例を再現できるか確認する。

## Notionを整理・移行したい

[notion-license](../manuals/notion-license.md) ・ [notion-permissions](../manuals/notion-permissions.md) ・ [notion-risks](../manuals/notion-risks.md) ・ [notion-cleanup](../manuals/notion-cleanup.md) ・ [notion-migration](../manuals/notion-migration.md)

**次に渡すもの**　利用範囲、継承権限、保持要件、旧新ID対応を残す。

**判断の前に**　移行件数と参照切れ、意図せず見えるページを点検する。

## 申請が届かない

[admin-import](../manuals/admin-import.md) ・ [admin-effective](../manuals/admin-effective.md) ・ [admin-workflow](../manuals/admin-workflow.md) ・ [admin-access](../manuals/admin-access.md) ・ [sharepoint-access](../manuals/sharepoint-access.md)

**次に渡すもの**　取込単位、基準日、経路、利用者区分ごとの実効権限を渡す。

**判断の前に**　申請時点と現在を区別し、許可と拒否の両方を確かめる。

## 問合せを再利用したい

[ticket-triage](../manuals/ticket-triage.md) ・ [incident](../manuals/incident.md) ・ [collaboration-incident-to-notion](../manuals/collaboration-incident-to-notion.md) ・ [kb-article](../manuals/kb-article.md)

**次に渡すもの**　影響範囲、復旧の根拠、再発条件、公開可能な範囲を渡す。

**判断の前に**　回答に未確認の解決策や個別情報がないか確認する。

## 運用作業を安全に計画したい

[capacity](../manuals/capacity.md) ・ [ops-plan](../manuals/ops-plan.md) ・ [runbook](../manuals/runbook.md) ・ [rpa-restart](../manuals/rpa-restart.md)

**次に渡すもの**　警戒値、実施可能時間、停止点、処理済みの識別方法を渡す。

**判断の前に**　二重処理と切戻し不能の条件を運用担当が確認する。

## 旧アプリの仕様を復元したい

[legacy-map](../manuals/legacy-map.md) ・ [reverse-csharp](../manuals/reverse-csharp.md) ・ [reverse-java](../manuals/reverse-java.md) ・ [reverse-cpp](../manuals/reverse-cpp.md) ・ [reverse-js](../manuals/reverse-js.md) ・ [reverse-vba](../manuals/reverse-vba.md) ・ [reverse-python](../manuals/reverse-python.md) ・ [extract-rules](../manuals/extract-rules.md) ・ [migration-check](../manuals/migration-check.md)

**次に渡すもの**　言語別の読解は該当分だけを並行で選ぶ。入口、枝、更新先、例外を共通表へ戻す。

**判断の前に**　現行動作と新仕様を分け、同じ入力で新旧の差を説明する。

## 夜間処理の集計が変わった

[reverse-batch](../manuals/reverse-batch.md) ・ [reverse-sql-flow](../manuals/reverse-sql-flow.md) ・ [sql-review](../manuals/sql-review.md) ・ [sql-joins](../manuals/sql-joins.md) ・ [sql-nulls](../manuals/sql-nulls.md) ・ [sql-latest](../manuals/sql-latest.md) ・ [sql-plan](../manuals/sql-plan.md)

**次に渡すもの**　実行引数、対象日、結合前後の行数、同順位とNULLの扱いを渡す。

**判断の前に**　速度改善前後で件数と値が一致するか小さな表で確かめる。

## 生産日報をまとめたい

[factory-shift](../manuals/factory-shift.md) ・ [factory-plan-actual](../manuals/factory-plan-actual.md) ・ [factory-yield](../manuals/factory-yield.md) ・ [factory-oee](../manuals/factory-oee.md) ・ [factory-daily](../manuals/factory-daily.md) ・ [factory-handoff](../manuals/factory-handoff.md)

**次に渡すもの**　日跨ぎの扱い、計画と実績の単位、良品の定義、停止の内訳を渡す。

**判断の前に**　交替間の二重計上と予定停止の扱いを確認する。

## 停止時間を減らしたい

[factory-downtime](../manuals/factory-downtime.md) ・ [factory-pareto](../manuals/factory-pareto.md) ・ [factory-capa](../manuals/factory-capa.md)

**次に渡すもの**　重複時間を除いた区間、分類不能、主要因候補を渡す。

**判断の前に**　上位の分類だけで原因を断定せず対策後の観察期間を決める。

## 仕掛品とロットの所在を知りたい

[mes-wip](../manuals/mes-wip.md) ・ [mes-lot-history](../manuals/mes-lot-history.md) ・ [factory-lot](../manuals/factory-lot.md)

**次に渡すもの**　数量差と分割・合流の枝、払戻しと保留の記録を渡す。

**判断の前に**　追跡不能な子ロットがあれば影響範囲を閉じない。

## 実績と会計の差を説明したい

[mes-posting](../manuals/mes-posting.md) ・ [mes-master](../manuals/mes-master.md) ・ [erp-unit](../manuals/erp-unit.md) ・ [erp-reconcile](../manuals/erp-reconcile.md) ・ [erp-reversal](../manuals/erp-reversal.md) ・ [erp-cutoff](../manuals/erp-cutoff.md)

**次に渡すもの**　送信・受信・計上を分け、品目版、換算、取消、締めの順に差を分解する。

**判断の前に**　明細単位で相殺と重複を確認し、補正は保留する。

## 古い対処法が現行でも使えるか知りたい

[case-find](../manuals/case-find.md) ・ [case-version](../manuals/case-version.md) ・ [case-trace](../manuals/case-trace.md) ・ [case-repair](../manuals/case-repair.md)

**次に渡すもの**　資料ID、稼働版、判定分岐、再送済みかを渡す。

**判断の前に**　過去事例と異なる条件を列挙し、復旧の採否を人へ戻す。

## 数値の変化を説明したい

[analytics-profile](../manuals/analytics-profile.md) ・ [data-check](../manuals/data-check.md) ・ [analytics-weighted](../manuals/analytics-weighted.md) ・ [analytics-trend](../manuals/analytics-trend.md) ・ [analytics-cohort](../manuals/analytics-cohort.md) ・ [analytics-outliers](../manuals/analytics-outliers.md) ・ [dashboard](../manuals/dashboard.md)

**次に渡すもの**　粒度、分母、母集団、観測期間、除外前後の結果を渡す。

**判断の前に**　構成比が変わっただけでも同じ傾向が出るか確認する。

## BigQueryの費用を抑えたい

[bigquery-jobs](../manuals/bigquery-jobs.md) ・ [bigquery-cost](../manuals/bigquery-cost.md) ・ [bigquery-partition](../manuals/bigquery-partition.md) ・ [bigquery-unnest](../manuals/bigquery-unnest.md)

**次に渡すもの**　待機時間、課金方式、読取範囲、配列展開前後の件数を渡す。

**判断の前に**　費用を減らしても欠落や集計重複が増えないか確かめる。

## Sparkの遅い処理を調べたい

[spark-skew](../manuals/spark-skew.md) ・ [spark-shuffle](../manuals/spark-shuffle.md) ・ [spark-files](../manuals/spark-files.md) ・ [spark-stream](../manuals/spark-stream.md)

**次に渡すもの**　タスク別の分布、転送量、ファイルサイズ、処理速度を渡す。

**判断の前に**　一部の偏りと全体の負荷を区別し、遅着の影響を確認する。

## Airflowの処理漏れを確認したい

[airflow-dag](../manuals/airflow-dag.md) ・ [airflow-interval](../manuals/airflow-interval.md) ・ [airflow-retry](../manuals/airflow-retry.md) ・ [airflow-backfill](../manuals/airflow-backfill.md)

**次に渡すもの**　実行ID、対象区間、試行番号、既に書き込まれた範囲を渡す。

**判断の前に**　再実行範囲が重複しても出力が増えないか確認する。

## 変更データの遅れや重複を調べたい

[debezium-snapshot](../manuals/debezium-snapshot.md) ・ [debezium-events](../manuals/debezium-events.md) ・ [debezium-delete](../manuals/debezium-delete.md) ・ [debezium-latency](../manuals/debezium-latency.md) ・ [kafka-ordering](../manuals/kafka-ordering.md) ・ [kafka-lag](../manuals/kafka-lag.md) ・ [kafka-rebalance](../manuals/kafka-rebalance.md) ・ [kafka-replay](../manuals/kafka-replay.md)

**次に渡すもの**　初期読込と変更、削除、時刻の意味、区画と読取位置を渡す。

**判断の前に**　別区画の順序を断定せず、下流の重複排除条件を確認する。

## レイクハウスの数字を再現したい

[lakehouse-layers](../manuals/lakehouse-layers.md) ・ [lakehouse-schema](../manuals/lakehouse-schema.md) ・ [lakehouse-snapshot](../manuals/lakehouse-snapshot.md) ・ [lakehouse-retention](../manuals/lakehouse-retention.md)

**次に渡すもの**　各層の入力と処理ID、列の変更、読取版、保持期限を渡す。

**判断の前に**　過去版の参照可否と削除影響を確認する。

## 仕事の手順をスキルにしたい

[desk-author](../manuals/desk-author.md) ・ [skill-eval](../manuals/skill-eval.md)

**次に渡すもの**　固有名を除き、使う条件、失敗例、期待する判断を渡す。

**判断の前に**　変更前後を別の会話で比較し、配布は人が決める。

