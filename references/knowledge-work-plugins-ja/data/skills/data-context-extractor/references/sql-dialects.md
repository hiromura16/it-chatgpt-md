# SQL の Dialect リファレンス

[総合目次](../../../../README.md) ｜ [データ分析](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/data-context-extractor/references/sql-dialects.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`data/skills/data-context-extractor/references/sql-dialects.md`

# SQL の Dialect リファレンス

ユーザーのデータウェアハウスに基づいて生成されたスキルの適切なセクションを含める。

---

## BigQuery

``````text
## SQL の Dialect: BigQuery

- **テーブルの参照** : バックティックスを使用する:\ `project.dataset.table\`
- **安全部門** : `SAFE_DIVIDE(a, b)` エラーではなくNULLを返す
- **日数関数**:
  - `DATE_TRUNC(date_col, MONTH)`
  - `DATE_SUB(date_col, INTERVAL 1 DAY)`
  - `DATE_DIFF(end_date, start_date, DAY)`
- **コラムの除外**: `SELECT * EXCEPT(column_to_exclude)`
- **配列** : `UNNEST(array_column)` 平坦化
- **シュトゥック** : ドット表記でのアクセス `struct_col.field_name`
- **タイムスタンプ** : `TIMESTAMP_TRUNC()` , デフォルトでUTCの時刻
- **文字列マッチング**: `LIKE`, `REGEXP_CONTAINS(col, r'pattern')`
- **集計中のNULLs** : ほとんどの関数はNULLを無視します。`IFNULL()` または `COALESCE()` を使用します。
``````

---

## 雪の結晶

``````text
## SQL のDialect: Snowflake

- **テーブルの参照** : `DATABASE.SCHEMA.TABLE` またはケースに敏感な引用符で: `"Column_Name"`
- **安全部門** : `DIV0(a, b)` 0 を返す, `DIV0NULL(a, b)` NULL を返す
- **日数関数**:
  - `DATE_TRUNC('MONTH', date_col)`
  - `DATEADD(DAY, -1, date_col)`
  - `DATEDIFF(DAY, start_date, end_date)`
- **コラムの除外**: `SELECT * EXCLUDE (column_to_exclude)`
- **配列** : `FLATTEN(array_column)` フラットテンへ, アクセス `value`
- **Variants/JSON** : コロン表記でのアクセス `variant_col:field_name`
- **タイムスタンプ** : `TIMESTAMP_NTZ` (タイムゾーンなし), `TIMESTAMP_TZ` (タイムゾーン付き)
- **文字列マッチング**: `LIKE`, `REGEXP_LIKE(col, 'pattern')`
- **ケース感度** : 引用符がなければ、識別子はデフォルトで上方です
``````

---

## PostgreSQL / Redshift(レッドシフト)

``````text
## SQL の Dialect: PostgreSQL/Redshift

- **テーブルの参照** : `schema.table` (下表条約)
- **安全部門** : `NULLIF(b, 0)` パターン: `a / NULLIF(b, 0)`
- **日数関数**:
  - `DATE_TRUNC('month', date_col)`
  - `date_col - INTERVAL '1 day'`
  - `DATE_PART('day', end_date - start_date)`
- **コラムの選定** : EXCEPT なし; 明示的に列をリストする必要があります
- **配列** : `UNNEST(array_column)` (PostgreSQL), Redshift に限られる
- **JSON** : `json_col->>'field_name'` テキストの, `json_col->'field_name'` JSON の
- **タイムスタンプ** : `AT TIME ZONE 'UTC'` タイムゾーン変換用
- **文字列マッチング** : `LIKE` , `col ~ 'pattern'` 正規表現用
- **ブーリアン** : ネイティブボロレンタイプ;使用 `TRUE` / `FALSE`
``````

---

## データブリック/SQLをスパーク

``````text
## SQL の Dialect: Databricks/Spark SQL

- **テーブルの参照** : `catalog.schema.table` (単位カタログ) または `schema.table`
- **安全部門** : 利用方法 `NULLIF` : `a / NULLIF(b, 0)` または `TRY_DIVIDE(a, b)`
- **日数関数**:
  - `DATE_TRUNC('MONTH', date_col)`
  - `DATE_SUB(date_col, 1)`
  - `DATEDIFF(end_date, start_date)`
- **コラムの除外** : `SELECT * EXCEPT (column_to_exclude)` (SQL のデータベース)
- **配列** : `EXPLODE(array_column)` 平坦化
- **シュトゥック** : ドット表記でのアクセス `struct_col.field_name`
- **JSON** : `json_col:field_name` または `GET_JSON_OBJECT()`
- **文字列マッチング** : `LIKE` , `RLIKE` 正規表現用
- **デルタの特徴** : `DESCRIBE HISTORY` , 旅行時間 `VERSION AS OF`
``````

---

## MySQL

``````text
## SQL の Dialect: MySQL

- **テーブルの参照** : \ `database\` .\ `table\` バックティックス
- **安全部門** : マニュアル: `IF(b = 0, NULL, a / b)` または `a / NULLIF(b, 0)`
- **日数関数**:
  - `DATE_FORMAT(date_col, '%Y-%m-01')` トランケーションのため
  - `DATE_SUB(date_col, INTERVAL 1 DAY)`
  - `DATEDIFF(end_date, start_date)`
- **コラムの選定** : EXCEPT なし; 明示的に列をリストする必要があります
- **配列** : ネイティブサポートが限られているため、JSONとして保存されることが多い
- **JSON** : `JSON_EXTRACT(col, '$.field')` または `col->>'$.field'`
- **タイムスタンプ** : `CONVERT_TZ()` タイムゾーン変換用
- **文字列マッチング** : `LIKE` , `REGEXP` 正規表現用
- **ケース感度** : Windows ではなく Linux で表名ケースに敏感
``````

---

## ダイアレクト全体で共通パターン

| 運営会社 | BigQuery | 雪の結晶 | PostgreSQL | データブリック |
|-----------|----------|-----------|------------|------------|
| 最新日付 | `CURRENT_DATE()` | `CURRENT_DATE()` | `CURRENT_DATE` | `CURRENT_DATE()` |
| 現在のタイムスタンプ | `CURRENT_TIMESTAMP()` | `CURRENT_TIMESTAMP()` | `NOW()` | `CURRENT_TIMESTAMP()` |
| 文字列のコンカット | `CONCAT()` または `\|\|` | `CONCAT()` または `\|\|` | `CONCAT()` または `\|\|` | `CONCAT()` または `\|\|` |
| コールエース | `COALESCE()` | `COALESCE()` | `COALESCE()` | `COALESCE()` |
| 場合のとき | `CASE WHEN` | `CASE WHEN` | `CASE WHEN` | `CASE WHEN` |
| カウントの明瞭 | `COUNT(DISTINCT x)` | `COUNT(DISTINCT x)` | `COUNT(DISTINCT x)` | `COUNT(DISTINCT x)` |

---

<details>
<summary>原文を開く</summary>

````text
# SQL Dialect Reference

Include the appropriate section in generated skills based on the user's data warehouse.

---

## BigQuery

```markdown
## SQL Dialect: BigQuery

- **Table references**: Use backticks: \`project.dataset.table\`
- **Safe division**: `SAFE_DIVIDE(a, b)` returns NULL instead of error
- **Date functions**:
  - `DATE_TRUNC(date_col, MONTH)`
  - `DATE_SUB(date_col, INTERVAL 1 DAY)`
  - `DATE_DIFF(end_date, start_date, DAY)`
- **Column exclusion**: `SELECT * EXCEPT(column_to_exclude)`
- **Arrays**: `UNNEST(array_column)` to flatten
- **Structs**: Access with dot notation `struct_col.field_name`
- **Timestamps**: `TIMESTAMP_TRUNC()`, times in UTC by default
- **String matching**: `LIKE`, `REGEXP_CONTAINS(col, r'pattern')`
- **NULLs in aggregations**: Most functions ignore NULLs; use `IFNULL()` or `COALESCE()`
```

---

## Snowflake

```markdown
## SQL Dialect: Snowflake

- **Table references**: `DATABASE.SCHEMA.TABLE` or with quotes for case-sensitive: `"Column_Name"`
- **Safe division**: `DIV0(a, b)` returns 0, `DIV0NULL(a, b)` returns NULL
- **Date functions**:
  - `DATE_TRUNC('MONTH', date_col)`
  - `DATEADD(DAY, -1, date_col)`
  - `DATEDIFF(DAY, start_date, end_date)`
- **Column exclusion**: `SELECT * EXCLUDE (column_to_exclude)`
- **Arrays**: `FLATTEN(array_column)` to flatten, access with `value`
- **Variants/JSON**: Access with colon notation `variant_col:field_name`
- **Timestamps**: `TIMESTAMP_NTZ` (no timezone), `TIMESTAMP_TZ` (with timezone)
- **String matching**: `LIKE`, `REGEXP_LIKE(col, 'pattern')`
- **Case sensitivity**: Identifiers are uppercase by default unless quoted
```

---

## PostgreSQL / Redshift

```markdown
## SQL Dialect: PostgreSQL/Redshift

- **Table references**: `schema.table` (lowercase convention)
- **Safe division**: `NULLIF(b, 0)` pattern: `a / NULLIF(b, 0)`
- **Date functions**:
  - `DATE_TRUNC('month', date_col)`
  - `date_col - INTERVAL '1 day'`
  - `DATE_PART('day', end_date - start_date)`
- **Column selection**: No EXCEPT; must list columns explicitly
- **Arrays**: `UNNEST(array_column)` (PostgreSQL), limited in Redshift
- **JSON**: `json_col->>'field_name'` for text, `json_col->'field_name'` for JSON
- **Timestamps**: `AT TIME ZONE 'UTC'` for timezone conversion
- **String matching**: `LIKE`, `col ~ 'pattern'` for regex
- **Boolean**: Native BOOLEAN type; use `TRUE`/`FALSE`
```

---

## Databricks / Spark SQL

```markdown
## SQL Dialect: Databricks/Spark SQL

- **Table references**: `catalog.schema.table` (Unity Catalog) or `schema.table`
- **Safe division**: Use `NULLIF`: `a / NULLIF(b, 0)` or `TRY_DIVIDE(a, b)`
- **Date functions**:
  - `DATE_TRUNC('MONTH', date_col)`
  - `DATE_SUB(date_col, 1)`
  - `DATEDIFF(end_date, start_date)`
- **Column exclusion**: `SELECT * EXCEPT (column_to_exclude)` (Databricks SQL)
- **Arrays**: `EXPLODE(array_column)` to flatten
- **Structs**: Access with dot notation `struct_col.field_name`
- **JSON**: `json_col:field_name` or `GET_JSON_OBJECT()`
- **String matching**: `LIKE`, `RLIKE` for regex
- **Delta features**: `DESCRIBE HISTORY`, time travel with `VERSION AS OF`
```

---

## MySQL

```markdown
## SQL Dialect: MySQL

- **Table references**: \`database\`.\`table\` with backticks
- **Safe division**: Manual: `IF(b = 0, NULL, a / b)` or `a / NULLIF(b, 0)`
- **Date functions**:
  - `DATE_FORMAT(date_col, '%Y-%m-01')` for truncation
  - `DATE_SUB(date_col, INTERVAL 1 DAY)`
  - `DATEDIFF(end_date, start_date)`
- **Column selection**: No EXCEPT; must list columns explicitly
- **Arrays**: Limited native support; often stored as JSON
- **JSON**: `JSON_EXTRACT(col, '$.field')` or `col->>'$.field'`
- **Timestamps**: `CONVERT_TZ()` for timezone conversion
- **String matching**: `LIKE`, `REGEXP` for regex
- **Case sensitivity**: Table names case-sensitive on Linux, not on Windows
```

---

## Common Patterns Across Dialects

| Operation | BigQuery | Snowflake | PostgreSQL | Databricks |
|-----------|----------|-----------|------------|------------|
| Current date | `CURRENT_DATE()` | `CURRENT_DATE()` | `CURRENT_DATE` | `CURRENT_DATE()` |
| Current timestamp | `CURRENT_TIMESTAMP()` | `CURRENT_TIMESTAMP()` | `NOW()` | `CURRENT_TIMESTAMP()` |
| String concat | `CONCAT()` or `\|\|` | `CONCAT()` or `\|\|` | `CONCAT()` or `\|\|` | `CONCAT()` or `\|\|` |
| Coalesce | `COALESCE()` | `COALESCE()` | `COALESCE()` | `COALESCE()` |
| Case when | `CASE WHEN` | `CASE WHEN` | `CASE WHEN` | `CASE WHEN` |
| Count distinct | `COUNT(DISTINCT x)` | `COUNT(DISTINCT x)` | `COUNT(DISTINCT x)` | `COUNT(DISTINCT x)` |
````

</details>
