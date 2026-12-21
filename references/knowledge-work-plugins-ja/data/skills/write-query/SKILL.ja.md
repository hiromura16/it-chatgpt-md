# クエリを作成する

[総合目次](../../../README.md) ｜ [データ分析](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/write-query/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`data/skills/write-query/SKILL.md`

# /write-query　SQLを最適化して作成する

**スキル名**　`write-query`  
**説明**　推奨される書き方で、利用環境のSQL方言に合ったクエリを作成します。日常の言葉で書かれたデータの要件をSQLに変換するとき、結合と集計を含む複数の共通テーブル式（CTE）を組むとき、大きなパーティション分割テーブルへの問い合わせを最適化するとき、Snowflake、BigQuery、PostgreSQLなどに固有の構文を調べるときに使います。  
**引数**　`<必要なデータの説明>`

> 見慣れない仮の記号や名前がある場合、または接続中のツールを確認したい場合は [CONNECTORS.md](../../CONNECTORS.md) を参照してください。

普段の言葉で書いた説明から、使用中のSQL方言に合わせて推奨事項を反映したクエリを作成します。

## 使い方

```
/write-query <必要なデータの説明>
```

## 作業の流れ

### 1. 依頼を理解する

利用者の説明を読み、次のことを特定します。

- **出力列**　結果に含める項目は何か。
- **絞り込み**　期間、対象の層、状態など、データの範囲を決める条件は何か。
- **集計**　GROUP BYによるグループ化、件数、合計、平均の計算があるか。
- **結合**　複数のテーブルを組み合わせる必要があるか。
- **並び順**　どの順番で結果を表示するか。
- **件数の制限**　上位何件、標本抽出といった要件があるか。

### 2. SQLの方言を特定する

使っているSQL方言がまだ分からない場合、次のどれを使うか尋ねます。

- **PostgreSQL**（Aurora、RDS、Supabase、Neonを含む）
- **Snowflake**
- **BigQuery**（Google Cloud）
- **Redshift**（Amazon）
- **Databricks SQL**
- **MySQL**（Aurora MySQL、PlanetScaleを含む）
- **SQL Server**（Microsoft）
- **DuckDB**
- **SQLite**
- **その他**（具体的に尋ねる）

同じセッションでこの後作るクエリにも使えるよう、方言を覚えておきます。

### 3. スキーマを調べる（データウェアハウスに接続している場合）

データウェアハウスのMCPサーバーに接続している場合は、次の手順で調べます。

1. 利用者の説明に基づき、関連するテーブルを探します。
2. 列名、型、列やテーブル間の関係を確認します。
3. 性能に影響するパーティションキーやクラスタリングキーを確認します。
4. クエリを簡潔にできそうな既存ビューやマテリアライズドビューを探します。

### 4. クエリを書く

次の推奨事項に従います。

**構造**

- 処理が複数の段階に分かれるときは、読みやすくするためにCTE（WITH句）を使います。
- 論理的な変換処理またはデータソースごとに一つのCTEを用意します。
- `daily_signups`、`active_users`、`revenue_by_product` のように役割が分かる名前を付けます。

**性能**

- 本番のクエリでは `SELECT *` を使わず、必要な列だけを指定します。
- 早い段階で絞り込みます。WHERE句はできる限り元のテーブルを読み込む段階に置きます。
- 利用可能ならパーティションに対するフィルターを使います。特に日付パーティションを意識します。
- 結果が大きくなるサブクエリでは `IN` より `EXISTS` を優先します。
- 目的に合った結合を使います。INNER JOINが適切な場面でLEFT JOINを使わないようにします。
- 結合やウィンドウ関数で処理できる場合は相関サブクエリを避けます。
- 多対多の結合で行数が急増しないか注意します。

**読みやすさ**

- 意図が分かりにくい処理には、なぜそうするのかをコメントに書きます。
- 字下げと書式を統一します。
- テーブルの別名は `a`、`b`、`c` だけで済ませず、短く意味のあるものにします。
- 主要な句ごとに改行します。

**方言ごとの最適化**

- 方言固有の構文と関数を使います。詳しくは `sql-queries` スキルを参照してください。
- 日付関数、文字列関数、ウィンドウ構文は利用環境に合ったものを選びます。
- SnowflakeのクラスタリングやBigQueryのパーティション分割など、性能に関わる固有機能を注記します。

### 5. クエリを提示する

次の内容を示します。

1. **クエリ全文**　構文を色分けできるSQLコードブロックに入れます。
2. **簡単な説明**　CTEや処理のまとまりごとに何をしているか説明します。
3. **性能上の注意点**　該当するときは想定費用、パーティションの利用、ボトルネックの候補を記載します。
4. **変更方法の提案**　期間や集計単位の変更、フィルター追加など、よくある変更にどう対応するか示します。

### 6. 実行を提案する

データウェアハウスに接続している場合は、クエリの実行と結果の分析を提案します。利用者が自分で実行したい場合は、そのままコピーして使える状態にします。

## 使用例

**簡単な集計**

```
/write-query 過去30日間の注文数をステータス別に集計してください。
```

**複雑な分析**

```
/write-query 登録月ごとのコホート継続率を分析してください。登録から1、3、6、12か月後に利用を続けている人（イベントが1件以上ある人）の割合を示してください。
```

**性能が重要な場合**

```
/write-query 日付でパーティション分割された5億行のイベントテーブルがあります。過去7日間のイベント数の上位100人を抽出し、各利用者の最新のイベント種別を付けてください。
```

## 使い方のヒント

- 最初にSQL方言を伝えると、すぐに正しい構文が得られます。
- テーブル名が分かる場合は記載します。分からない場合はClaudeが探すのを手伝います。
- 冪等性（安全に再実行できる性質）が必要か、今回限りの実行かを明示します。
- 定期的に実行する場合は、日付範囲をパラメーター化する必要があるか伝えます。

---

<details>
<summary>原文を開く</summary>

````text
---
name: write-query
description: Write optimized SQL for your dialect with best practices. Use when translating a natural-language data need into SQL, building a multi-CTE query with joins and aggregations, optimizing a query against a large partitioned table, or getting dialect-specific syntax for Snowflake, BigQuery, Postgres, etc.
argument-hint: "<description of what data you need>"
---

# /write-query - Write Optimized SQL

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Write a SQL query from a natural language description, optimized for your specific SQL dialect and following best practices.

## Usage

```
/write-query <description of what data you need>
```

## Workflow

### 1. Understand the Request

Parse the user's description to identify:

- **Output columns**: What fields should the result include?
- **Filters**: What conditions limit the data (time ranges, segments, statuses)?
- **Aggregations**: Are there GROUP BY operations, counts, sums, averages?
- **Joins**: Does this require combining multiple tables?
- **Ordering**: How should results be sorted?
- **Limits**: Is there a top-N or sample requirement?

### 2. Determine SQL Dialect

If the user's SQL dialect is not already known, ask which they use:

- **PostgreSQL** (including Aurora, RDS, Supabase, Neon)
- **Snowflake**
- **BigQuery** (Google Cloud)
- **Redshift** (Amazon)
- **Databricks SQL**
- **MySQL** (including Aurora MySQL, PlanetScale)
- **SQL Server** (Microsoft)
- **DuckDB**
- **SQLite**
- **Other** (ask for specifics)

Remember the dialect for future queries in the same session.

### 3. Discover Schema (If Warehouse Connected)

If a data warehouse MCP server is connected:

1. Search for relevant tables based on the user's description
2. Inspect column names, types, and relationships
3. Check for partitioning or clustering keys that affect performance
4. Look for pre-built views or materialized views that might simplify the query

### 4. Write the Query

Follow these best practices:

**Structure:**
- Use CTEs (WITH clauses) for readability when queries have multiple logical steps
- One CTE per logical transformation or data source
- Name CTEs descriptively (e.g., `daily_signups`, `active_users`, `revenue_by_product`)

**Performance:**
- Never use `SELECT *` in production queries -- specify only needed columns
- Filter early (push WHERE clauses as close to the base tables as possible)
- Use partition filters when available (especially date partitions)
- Prefer `EXISTS` over `IN` for subqueries with large result sets
- Use appropriate JOIN types (don't use LEFT JOIN when INNER JOIN is correct)
- Avoid correlated subqueries when a JOIN or window function works
- Be mindful of exploding joins (many-to-many)

**Readability:**
- Add comments explaining the "why" for non-obvious logic
- Use consistent indentation and formatting
- Alias tables with meaningful short names (not just `a`, `b`, `c`)
- Put each major clause on its own line

**Dialect-specific optimizations:**
- Apply dialect-specific syntax and functions (see `sql-queries` skill for details)
- Use dialect-appropriate date functions, string functions, and window syntax
- Note any dialect-specific performance features (e.g., Snowflake clustering, BigQuery partitioning)

### 5. Present the Query

Provide:

1. **The complete query** in a SQL code block with syntax highlighting
2. **Brief explanation** of what each CTE or section does
3. **Performance notes** if relevant (expected cost, partition usage, potential bottlenecks)
4. **Modification suggestions** -- how to adjust for common variations (different time range, different granularity, additional filters)

### 6. Offer to Execute

If a data warehouse is connected, offer to run the query and analyze the results. If the user wants to run it themselves, the query is ready to copy-paste.

## Examples

**Simple aggregation:**
```
/write-query Count of orders by status for the last 30 days
```

**Complex analysis:**
```
/write-query Cohort retention analysis -- group users by their signup month, then show what percentage are still active (had at least one event) at 1, 3, 6, and 12 months after signup
```

**Performance-critical:**
```
/write-query We have a 500M row events table partitioned by date. Find the top 100 users by event count in the last 7 days with their most recent event type.
```

## Tips

- Mention your SQL dialect upfront to get the right syntax immediately
- If you know the table names, include them -- otherwise Claude will help you find them
- Specify if you need the query to be idempotent (safe to re-run) or one-time
- For recurring queries, mention if it should be parameterized for date ranges
````

</details>
