# スキルをつないで使う

[初めての方へ](start.md) ｜ [一覧](README.md) ｜ [仕事の流れを選ぶ](docs/routes.md)

## 工場の例　良品数が現場記録と合わない

架空の工場では、日本時間6時を一日の区切りとします。5月1日分の良品数は現場では1個、帳票は3個です。ここでの指標は「業務日内で個体ごとの最終判定が合格の個数」です。

|個体|工場時刻|イベント|結果|
|---|---|---|---|
|A|5月1日 15時|初回検査|不合格|
|A|5月1日 16時|再検査|合格|
|A|5月1日 16時|同じ再検査の再配信|合格|
|B|5月2日 06時00分|初回検査|合格|

上の表ではイベントの合格行は3行です。再配信の1行を除き、次の業務日のBを除くとAの1個が残ります。実案件では一致する時刻だけで再配信と決めず、元のイベントIDや変更位置で裏付けます。

### どこから突き合わせるか

想定構成は「生産管理DB → Debezium → Kafka → Spark → レイクハウス → BigQuery」です。Airflowは処理日と再試行の管理に使います。実際の構成にある段階だけを選びます。

|確認順|使うスキル|見る資料と確認すること|
|---|---|---|
|1|[業務日](manuals/factory-shift.md)・[良品率](manuals/factory-yield.md)|工場時刻と業務日、検査回数と個体数を区別。5月2日6時ちょうどは次の業務日|
|2|[CDCの復元](manuals/debezium-events.md)・[順序](manuals/kafka-ordering.md)|元の変更位置、イベントキー、区画と位置を確認。同じ業務イベントの再配信は別の位置にも届き得る|
|3|[遅着](manuals/spark-stream.md)・[版比較](manuals/lakehouse-snapshot.md)|重複判定キーと保持期間、遅着の扱い、集計した版を確認。最初に件数がずれた段階を記録|
|4|[処理区間](manuals/airflow-interval.md)・[再試行](manuals/airflow-retry.md)|対象区間と出力の確定時点を照合。追記が重なっていないか確認|
|5|[区画](manuals/bigquery-partition.md)・[最新行](manuals/sql-latest.md)・[結合](manuals/sql-joins.md)|日本時間の対象はUTC4月30日21時以上、5月1日21時未満。区画、最終判定の選び方、結合倍率を確認|
|6|[調査記録](manuals/notion-research.md)・[タスク分割](manuals/asana-task.md)|根拠の場所と未確認事項を記入。件数を照合する作業と修正案の判断を分ける|

### 表の数字を自分で確かめる

まずクローンしたフォルダーで入力見本を作ります。`demo` は別の架空例で使い方を試すコマンドです。上の表を検算するために、2行目で作るファイルの中身をこの後で置き換えます。すでに同名のファイルがある場合は、保存先と読み込み先を同じ未使用の名前に変えてください。

```sh
python run.py demo factory-shift
python run.py sample factory-shift --out .work/input.json
```

テキストエディターで `.work/input.json` を開き、次の内容でUTF-8保存します。表の上から順に4行分の時刻を並べました。日本はUTCより9時間進んでいるため、時差を分で表すと540です。

```json
{
  "発生時刻": [
    "2026-05-01T15:00:00+09:00",
    "2026-05-01T16:00:00+09:00",
    "2026-05-01T16:00:00+09:00",
    "2026-05-02T06:00:00+09:00"
  ],
  "現地時差分": 540,
  "始業時": 6
}
```

```sh
python run.py run factory-shift .work/input.json
```

`業務日` の先頭3件が5月1日、最後だけが5月2日です。最初の3件から、再配信だと確認できた3行目を外します。残る2件の検査を初回と再検査の順に並べ、別のファイル `.work/yield.json` を次の内容で作ります。

```json
{"検査": [["A", 1, "不合格"], ["A", 2, "合格"]]}
```

```sh
python run.py run factory-yield .work/yield.json
```

検査は2件、個体は1個、初回合格率は0％、最終良品率は100％なので、最終良品は1個です。時刻の判定と検査の集計はプログラムが行いました。再配信を除く判断には元の記録が必要です。裏付けが取れない場合は、除外した件数を確定値にせず、イベントIDを確認します。

## NotionとAsanaの使い分け

- **立ち上げ**　[Wiki](manuals/notion-wiki.md) → [台帳](manuals/notion-database.md) → [関連付け](manuals/notion-relations.md) → [共有点検](manuals/notion-permissions.md)
- **会議後**　[議事録](manuals/notion-meeting.md) → [タスク案](manuals/collaboration-meeting-to-asana.md) → [依存関係](manuals/asana-dependencies.md) → [週報](manuals/collaboration-weekly-to-notion.md)
- **古いシステムの引継ぎ**　[入口調査](manuals/legacy-map.md) → [VBA読解](manuals/reverse-vba.md) → [業務ルール](manuals/extract-rules.md) → [現場確認](manuals/research-interview.md) → [引継ぎページ](manuals/notion-handover.md)

### 連携なしで試す

次の2行で別々の架空例を試せます。1行目は議事録の下書き、2行目は会議の項目を起票案・既存・保留に分けます。

```sh
python run.py demo notion-meeting
python run.py demo collaboration-meeting-to-asana
```

同じ会議の情報を使いたい場合は[議事録からタスクに引き継ぐ練習](docs/choose.md)へ進みます。表の貼り付けだけでリレーションや権限が自動設定されることはありません。転記前に読み手、担当、期限、既存ID、通知対象を確認します。

### 承認済みアプリを使える場合

このキットは下書き用です。管理者が許可したアプリで利用可能な操作とアクセス範囲を別途確認します。読取りが許可されている場合は、別の承認済み手順で対象ページやプロジェクトを指定し、必要な項目だけを取得します。社内ルールで許された抜粋をスキルの入力に使い、参照元IDと取得日を残します。登録は担当者が既存手順で実施します。

転記前には「元ID・版、転記先、既存ID、新規／変更／保留、通知先、確認者」を1行ずつ照合します。同じ元IDがあれば差分確認に回します。転記先で新たに閲覧できる人がいる場合（同人数を含む）や共有範囲が不明なときは転記を保留します。
