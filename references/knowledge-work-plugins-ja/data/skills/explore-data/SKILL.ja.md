# データの構造と分布を調べる

[総合目次](../../../README.md) ｜ [データ分析](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/explore-data/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`data/skills/explore-data/SKILL.md`

# /explore-data　データの特徴を調べて探索する

**スキル名**　`explore-data`  
**説明**　データの構造、品質、パターンを把握します。初めて見るテーブルやファイルを調べるとき、NULL率や列の分布を確認するとき、重複や不審な値などの品質問題を探すとき、分析の切り口や指標を決めるときに使います。  
**引数**　`<テーブルまたはファイル>`

> 見慣れない仮の記号や名前がある場合、または接続中のツールを確認したい場合は [CONNECTORS.md](../../CONNECTORS.md) を参照してください。

テーブルまたはアップロードしたファイルについてデータの特徴を網羅的にまとめ、分析に入る前に構造、品質、パターンを把握します。

## 使い方

```
/explore-data <テーブル名またはファイル>
```

## 作業の流れ

### 1. データにアクセスする

**データウェアハウスのMCPサーバーに接続している場合**

1. スキーマ名の接頭辞を考慮してテーブル名を特定し、曖昧な場合は候補を示します。
2. テーブルのメタデータから列名、型、利用できれば説明を取得します。
3. 実際のデータに対して特徴を調べるクエリを実行します。

**ファイル（CSV、Excel、Parquet、JSON）が提供された場合**

1. ファイルを読み込み、作業用のデータセットに取り込みます。
2. データから各列の型を推定します。

**どちらもない場合**

1. データウェアハウスに接続した状態でテーブル名を指定するか、ファイルをアップロードするよう利用者に依頼します。
2. テーブルのスキーマについて説明を受けたら、特徴を調べるために実行すべきクエリを案内します。

### 2. 構造を理解する

分析前にデータの構造を確認します。

**テーブル全体についての問い**

- 行数と列数はいくつか。
- 粒度はどの程度か。1行が何に対応するか。
- 主キーは何か。一意か。
- 最終更新はいつか。
- いつまで遡れるか。

**列の分類**　各列を次のいずれかに分類します。

- **識別子**　一意キー、外部キー、対象を識別するID
- **分析の切り口**　グループ化や絞り込みに使う分類属性（状態、種類、地域、分類）
- **指標**　測定に使う量的な値（売上、件数、所要時間、得点）
- **日時**　日付やタイムスタンプ（created_at、updated_at、event_date）
- **テキスト**　自由記述欄（説明、注記、名前）
- **真偽値**　真か偽を示すフラグ
- **構造化された値**　JSON、配列、入れ子の構造

### 3. データの特徴をまとめる

次の項目を調べます。

**テーブル全体の指標**

- 総行数
- 列数と型の内訳
- テーブルのおおよそのサイズ（メタデータから取得できる場合）
- 対象期間（日付列の最小値と最大値）

**すべての列**

- NULL件数とNULL率
- 異なる値の数とその比率（異なる値の数÷全件数）
- 最も多い値（上位5〜10件とその頻度）
- 最も少ない値（異常を探すための下位5件）

**数値列（指標）**

```
最小、最大、平均、中央値（p50）
標準偏差
パーセンタイル p1、p5、p25、p75、p95、p99
ゼロの件数
負の値の件数（想定外の場合）
```

**文字列の列（分析の切り口、テキスト）**

```
最短、最長、平均の文字数
空文字列の件数
パターン分析（一定の形式に従っているか）
大文字と小文字の統一状況（大文字のみ、小文字のみ、混在）
先頭や末尾に空白がある件数
```

**日付・タイムスタンプの列**

```
最も早い日付と最も遅い日付
日付のNULL
未来の日付（想定外の場合）
月別・週別の分布
時系列の抜け
```

**真偽値の列**

```
真、偽、NULLの各件数
真の比率
```

**見やすい要約表で提示します。** 分析の切り口、指標、日付、IDなど、列の種類ごとにまとめます。

### 4. データ品質の問題を特定する

後述の品質評価の枠組みを使い、問題の可能性がある箇所を指摘します。

- **高いNULL率**　5%を超える列は注意、20%を超える列は警告。
- **想定より少ない値の種類**　種類が多いはずの列で少ない場合。例えば user_id に異なる値が50種類しかない場合。
- **想定より多い値の種類**　分類用の列なのに種類が多すぎる場合。
- **疑わしい値**　正の金額しか想定していない列の負数、過去データの未来日、明らかな仮の値（「N/A」「TBD」「test」「999999」など）。
- **重複の検出**　業務データそのもので一意に識別できる自然キーがあるか、重複していないか。
- **分布の偏り**　平均値に影響しうる極端に偏った数値分布。
- **表記上の問題**　分類項目での大文字・小文字の混在、末尾の空白、書式の不統一。

### 5. 関係とパターンを発見する

個々の列を調べた後、次の関係を探します。

- **外部キーの候補**　ほかのテーブルとつながり得るID列
- **階層**　国→州→市のように自然に詳細をたどれる列
- **相関**　一緒に変動する数値列
- **派生列**　ほかの列から算出されていると思われる列
- **冗長な列**　同じか、ほぼ同じ情報を持つ列

### 6. 有用な分析の切り口と指標を提案する

各列の特徴に基づき、次の項目を提案します。

- データを切り分けるのに**適した分類列**（異なる値が3〜50種類程度の列）
- 測定に使う**主要な指標列**（意味のある分布を持つ数値列）
- 傾向分析に適した**日時列**
- データから読み取れる**自然なグループや階層**
- ほかのテーブルとつなぐ**結合キーの候補**（ID列、外部キー）

### 7. 次の分析を提案する

利用者が次に実行できる具体的な分析を3〜5件提案します。

- 「[指標]の推移を[日時列]に沿って[分類列]別に分析する」
- 「外れ値を理解するため、[偏りのある列]の分布を詳しく調べる」
- 「[問題がある列]のデータ品質を調査する」
- 「[指標A]と[指標B]の相関を分析する」
- 「[日付列]と[状態列]でコホート分析を行う」

## 出力形式

```
## データの特徴　[テーブル名]

### 概要
- 行数　2,340,891
- 列数　23（分類列8、指標6、日付4、ID 5）
- 対象期間　2021-03-15〜2024-01-22

### 列の詳細
[要約表]

### データ品質の問題
[指摘事項と重大度]

### 次に勧める調査
[追加分析の提案を番号付きで列挙]
```

---

## 品質評価の枠組み

### 完全性の評価

列ごとにNULL以外の値の割合で評価します。

- **完全**（99%超）　緑。
- **ほぼ完全**（95〜99%）　黄。NULLを調査します。
- **不完全**（80〜95%）　オレンジ。原因と影響の有無を確認します。
- **まばら**（80%未満）　赤。欠損値を補完しないと使えない可能性があります。

### 一貫性の確認

次の点を調べます。

- **表記の不統一**　同じ概念を「USA」「US」「United States」「us」など異なる形で示している。
- **型の不統一**　数値が文字列で保存されている、日付の形式が複数ある。
- **参照整合性**　どの親レコードとも一致しない外部キーがある。
- **業務ルール違反**　数量が負、終了日が開始日より前、割合が100%を超える。
- **列同士の整合性**　状態が「completed」なのに completed_at がNULL。

### 正確さの手がかり

正確さに問題がある可能性を示す兆候です。

- **仮の値**　0、−1、999999、「N/A」「TBD」「test」「xxx」
- **既定値**　一つの値の出現頻度が不自然に高い。
- **古いデータ**　稼働中のシステムなのに Updated_at に最近の変更がない。
- **あり得ない値**　150歳超、遠い将来の日付、負の所要時間。
- **丸い数への偏り**　すべての値が0か5で終わる。実測せずに見積もった可能性がある。

### 適時性の評価

- テーブルの最終更新はいつか。
- 本来の更新頻度はどれくらいか。
- イベント発生時刻と取り込み時刻に遅れがあるか。
- 時系列に抜けはあるか。

## パターンを発見する方法

### 分布の分析

数値列の分布の特徴を捉えます。

- **正規分布**　平均値と中央値が近く、釣り鐘形。
- **右に裾が長い分布**　大きい値の側に裾が伸びる。売上やセッション時間によく見られる。
- **左に裾が長い分布**　小さい値の側に裾が伸びる。比較的少ない。
- **二峰性分布**　山が二つ。異なる二つの母集団が含まれる可能性がある。
- **べき乗則**　非常に大きな値が少数、小さな値が多数。利用者の活動によく見られる。
- **一様分布**　範囲全体で出現頻度がほぼ等しい。人工データや乱数によく見られる。

### 時間に伴うパターン

時系列データでは次の点を調べます。

- **傾向**　継続的な上昇や下降
- **季節性**　週、月、四半期、年ごとの反復
- **曜日効果**　平日と週末の違い
- **休日効果**　既知の休日の前後の落ち込みや急増
- **変化点**　水準や傾向の急変
- **異常値**　規則性から外れる個々の観測点

### セグメントの発見

自然なグループを次の方法で探します。

- 異なる値が3〜20種類ある分類列を探す。
- 各グループで指標の分布を比較する。
- 振る舞いが大きく異なるグループを探す。
- 各グループが均質か、さらに小さなグループに分けられるかを検証する。

### 相関の探索

数値列の間で次の項目を調べます。

- 全指標の組み合わせで相関行列を計算する。
- 強い相関（|r| > 0.7）は調査対象とする。
- 相関から因果関係があるとは言えないことを明記する。
- 二次関数や対数関数のような非線形の関係がないかも確認する。

## スキーマの理解と文書化

### スキーマ文書のひな型

チームで使うデータセットを文書化するときに利用します。

```markdown
## テーブル　[schema.table_name]

**説明**　[このテーブルが表す対象]
**粒度**　[1行が何に対応するか]
**主キー**　[列名、複数可]
**行数**　[概数と確認日]
**更新頻度**　[リアルタイム／毎時／毎日／毎週]
**管理責任者**　[担当チームまたは担当者]

### 主な列

| 列名 | 型 | 説明 | 値の例 | 注記 |
|---|---|---|---|---|
| user_id | STRING | 利用者を一意に識別するID | "usr_abc123" | users.id への外部キー |
| event_type | STRING | イベント種別 | "click", "view", "purchase" | 全15種類 |
| revenue | DECIMAL | 取引の売上額（米ドル） | 29.99, 149.00 | 購入以外のイベントではNULL |
| created_at | TIMESTAMP | イベント発生時刻 | 2024-01-15 14:23:01 | この列でパーティション分割 |

### 関係
- `user_id` で `users` と結合
- `product_id` で `products` と結合
- `event_details` の親（event_id による1対多）

### 既知の問題
- [既知のデータ品質の問題を列挙]
- [分析担当者が注意すべき点]

### よく使うクエリのパターン
- [このテーブルの代表的な用途]
```

### スキーマを探索するクエリ

データウェアハウスに接続したら、次の例を参考にスキーマを調べます。

```sql
-- スキーマ内の全テーブルを一覧表示（PostgreSQL）
SELECT table_name, table_type
FROM information_schema.tables
WHERE table_schema = 'public'
ORDER BY table_name;

-- 列の詳細（PostgreSQL）
SELECT column_name, data_type, is_nullable, column_default
FROM information_schema.columns
WHERE table_name = 'my_table'
ORDER BY ordinal_position;

-- テーブルのサイズ（PostgreSQL）
SELECT relname, pg_size_pretty(pg_total_relation_size(relid))
FROM pg_catalog.pg_statio_user_tables
ORDER BY pg_total_relation_size(relid) DESC;

-- 全テーブルの行数（一般的な書き方）
-- テーブルごとに実行する式　SELECT COUNT(*) FROM table_name
```

### データの流れと依存関係

初めてのデータ環境を調べる場合は、次のように進めます。

1. 報告書やダッシュボードが使う出力テーブルから始めます。
2. 上流へ遡り、入力元のテーブルを調べます。
3. 生データ層、中間処理層、データマート層を特定します。
4. 生データから分析用テーブルまで、変換のつながりを図示します。
5. どこでデータを補足し、絞り込み、集計しているかを記録します。

## 使い方のヒント

- 1億行以上の非常に大きなテーブルでは、既定でデータを抽出して調べます。正確な件数が必要ならその旨を伝えてください。
- 新しいデータセットを初めて調べるときは、個別のクエリを書く前にこのコマンドで全体像を把握できます。
- 品質の指摘には経験則を使います。実際に問題があるとは限りませんが、それぞれ一度は目を通す価値があります。

---

<details>
<summary>原文を開く</summary>

````text
---
name: explore-data
description: Profile and explore a dataset to understand its shape, quality, and patterns. Use when encountering a new table or file, checking null rates and column distributions, spotting data quality issues like duplicates or suspicious values, or deciding which dimensions and metrics to analyze.
argument-hint: "<table or file>"
---

# /explore-data - Profile and Explore a Dataset

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Generate a comprehensive data profile for a table or uploaded file. Understand its shape, quality, and patterns before diving into analysis.

## Usage

```
/explore-data <table_name or file>
```

## Workflow

### 1. Access the Data

**If a data warehouse MCP server is connected:**

1. Resolve the table name (handle schema prefixes, suggest matches if ambiguous)
2. Query table metadata: column names, types, descriptions if available
3. Run profiling queries against the live data

**If a file is provided (CSV, Excel, Parquet, JSON):**

1. Read the file and load into a working dataset
2. Infer column types from the data

**If neither:**

1. Ask the user to provide a table name (with their warehouse connected) or upload a file
2. If they describe a table schema, provide guidance on what profiling queries to run

### 2. Understand Structure

Before analyzing any data, understand its structure:

**Table-level questions:**
- How many rows and columns?
- What is the grain (one row per what)?
- What is the primary key? Is it unique?
- When was the data last updated?
- How far back does the data go?

**Column classification** — categorize each column as one of:
- **Identifier**: Unique keys, foreign keys, entity IDs
- **Dimension**: Categorical attributes for grouping/filtering (status, type, region, category)
- **Metric**: Quantitative values for measurement (revenue, count, duration, score)
- **Temporal**: Dates and timestamps (created_at, updated_at, event_date)
- **Text**: Free-form text fields (description, notes, name)
- **Boolean**: True/false flags
- **Structural**: JSON, arrays, nested structures

### 3. Generate Data Profile

Run the following profiling checks:

**Table-level metrics:**
- Total row count
- Column count and types breakdown
- Approximate table size (if available from metadata)
- Date range coverage (min/max of date columns)

**All columns:**
- Null count and null rate
- Distinct count and cardinality ratio (distinct / total)
- Most common values (top 5-10 with frequencies)
- Least common values (bottom 5 to spot anomalies)

**Numeric columns (metrics):**
```
min, max, mean, median (p50)
standard deviation
percentiles: p1, p5, p25, p75, p95, p99
zero count
negative count (if unexpected)
```

**String columns (dimensions, text):**
```
min length, max length, avg length
empty string count
pattern analysis (do values follow a format?)
case consistency (all upper, all lower, mixed?)
leading/trailing whitespace count
```

**Date/timestamp columns:**
```
min date, max date
null dates
future dates (if unexpected)
distribution by month/week
gaps in time series
```

**Boolean columns:**
```
true count, false count, null count
true rate
```

**Present the profile as a clean summary table**, grouped by column type (dimensions, metrics, dates, IDs).

### 4. Identify Data Quality Issues

Apply the quality assessment framework below. Flag potential problems:

- **High null rates**: Columns with >5% nulls (warn), >20% nulls (alert)
- **Low cardinality surprises**: Columns that should be high-cardinality but aren't (e.g., a "user_id" with only 50 distinct values)
- **High cardinality surprises**: Columns that should be categorical but have too many distinct values
- **Suspicious values**: Negative amounts where only positive expected, future dates in historical data, obviously placeholder values (e.g., "N/A", "TBD", "test", "999999")
- **Duplicate detection**: Check if there's a natural key and whether it has duplicates
- **Distribution skew**: Extremely skewed numeric distributions that could affect averages
- **Encoding issues**: Mixed case in categorical fields, trailing whitespace, inconsistent formats

### 5. Discover Relationships and Patterns

After profiling individual columns:

- **Foreign key candidates**: ID columns that might link to other tables
- **Hierarchies**: Columns that form natural drill-down paths (country > state > city)
- **Correlations**: Numeric columns that move together
- **Derived columns**: Columns that appear to be computed from others
- **Redundant columns**: Columns with identical or near-identical information

### 6. Suggest Interesting Dimensions and Metrics

Based on the column profile, recommend:

- **Best dimension columns** for slicing data (categorical columns with reasonable cardinality, 3-50 values)
- **Key metric columns** for measurement (numeric columns with meaningful distributions)
- **Time columns** suitable for trend analysis
- **Natural groupings** or hierarchies apparent in the data
- **Potential join keys** linking to other tables (ID columns, foreign keys)

### 7. Recommend Follow-Up Analyses

Suggest 3-5 specific analyses the user could run next:

- "Trend analysis on [metric] by [time_column] grouped by [dimension]"
- "Distribution deep-dive on [skewed_column] to understand outliers"
- "Data quality investigation on [problematic_column]"
- "Correlation analysis between [metric_a] and [metric_b]"
- "Cohort analysis using [date_column] and [status_column]"

## Output Format

```
## Data Profile: [table_name]

### Overview
- Rows: 2,340,891
- Columns: 23 (8 dimensions, 6 metrics, 4 dates, 5 IDs)
- Date range: 2021-03-15 to 2024-01-22

### Column Details
[summary table]

### Data Quality Issues
[flagged issues with severity]

### Recommended Explorations
[numbered list of suggested follow-up analyses]
```

---

## Quality Assessment Framework

### Completeness Score

Rate each column:
- **Complete** (>99% non-null): Green
- **Mostly complete** (95-99%): Yellow -- investigate the nulls
- **Incomplete** (80-95%): Orange -- understand why and whether it matters
- **Sparse** (<80%): Red -- may not be usable without imputation

### Consistency Checks

Look for:
- **Value format inconsistency**: Same concept represented differently ("USA", "US", "United States", "us")
- **Type inconsistency**: Numbers stored as strings, dates in various formats
- **Referential integrity**: Foreign keys that don't match any parent record
- **Business rule violations**: Negative quantities, end dates before start dates, percentages > 100
- **Cross-column consistency**: Status = "completed" but completed_at is null

### Accuracy Indicators

Red flags that suggest accuracy issues:
- **Placeholder values**: 0, -1, 999999, "N/A", "TBD", "test", "xxx"
- **Default values**: Suspiciously high frequency of a single value
- **Stale data**: Updated_at shows no recent changes in an active system
- **Impossible values**: Ages > 150, dates in the far future, negative durations
- **Round number bias**: All values ending in 0 or 5 (suggests estimation, not measurement)

### Timeliness Assessment

- When was the table last updated?
- What is the expected update frequency?
- Is there a lag between event time and load time?
- Are there gaps in the time series?

## Pattern Discovery Techniques

### Distribution Analysis

For numeric columns, characterize the distribution:
- **Normal**: Mean and median are close, bell-shaped
- **Skewed right**: Long tail of high values (common for revenue, session duration)
- **Skewed left**: Long tail of low values (less common)
- **Bimodal**: Two peaks (suggests two distinct populations)
- **Power law**: Few very large values, many small ones (common for user activity)
- **Uniform**: Roughly equal frequency across range (often synthetic or random)

### Temporal Patterns

For time series data, look for:
- **Trend**: Sustained upward or downward movement
- **Seasonality**: Repeating patterns (weekly, monthly, quarterly, annual)
- **Day-of-week effects**: Weekday vs. weekend differences
- **Holiday effects**: Drops or spikes around known holidays
- **Change points**: Sudden shifts in level or trend
- **Anomalies**: Individual data points that break the pattern

### Segmentation Discovery

Identify natural segments by:
- Finding categorical columns with 3-20 distinct values
- Comparing metric distributions across segment values
- Looking for segments with significantly different behavior
- Testing whether segments are homogeneous or contain sub-segments

### Correlation Exploration

Between numeric columns:
- Compute correlation matrix for all metric pairs
- Flag strong correlations (|r| > 0.7) for investigation
- Note: Correlation does not imply causation -- flag this explicitly
- Check for non-linear relationships (e.g., quadratic, logarithmic)

## Schema Understanding and Documentation

### Schema Documentation Template

When documenting a dataset for team use:

```markdown
## Table: [schema.table_name]

**Description**: [What this table represents]
**Grain**: [One row per...]
**Primary Key**: [column(s)]
**Row Count**: [approximate, with date]
**Update Frequency**: [real-time / hourly / daily / weekly]
**Owner**: [team or person responsible]

### Key Columns

| Column | Type | Description | Example Values | Notes |
|--------|------|-------------|----------------|-------|
| user_id | STRING | Unique user identifier | "usr_abc123" | FK to users.id |
| event_type | STRING | Type of event | "click", "view", "purchase" | 15 distinct values |
| revenue | DECIMAL | Transaction revenue in USD | 29.99, 149.00 | Null for non-purchase events |
| created_at | TIMESTAMP | When the event occurred | 2024-01-15 14:23:01 | Partitioned on this column |

### Relationships
- Joins to `users` on `user_id`
- Joins to `products` on `product_id`
- Parent of `event_details` (1:many on event_id)

### Known Issues
- [List any known data quality issues]
- [Note any gotchas for analysts]

### Common Query Patterns
- [Typical use cases for this table]
```

### Schema Exploration Queries

When connected to a data warehouse, use these patterns to discover schema:

```sql
-- List all tables in a schema (PostgreSQL)
SELECT table_name, table_type
FROM information_schema.tables
WHERE table_schema = 'public'
ORDER BY table_name;

-- Column details (PostgreSQL)
SELECT column_name, data_type, is_nullable, column_default
FROM information_schema.columns
WHERE table_name = 'my_table'
ORDER BY ordinal_position;

-- Table sizes (PostgreSQL)
SELECT relname, pg_size_pretty(pg_total_relation_size(relid))
FROM pg_catalog.pg_statio_user_tables
ORDER BY pg_total_relation_size(relid) DESC;

-- Row counts for all tables (general pattern)
-- Run per-table: SELECT COUNT(*) FROM table_name
```

### Lineage and Dependencies

When exploring an unfamiliar data environment:

1. Start with the "output" tables (what reports or dashboards consume)
2. Trace upstream: What tables feed into them?
3. Identify raw/staging/mart layers
4. Map the transformation chain from raw data to analytical tables
5. Note where data is enriched, filtered, or aggregated

## Tips

- For very large tables (100M+ rows), profiling queries use sampling by default -- mention if you need exact counts
- If exploring a new dataset for the first time, this command gives you the lay of the land before writing specific queries
- The quality flags are heuristic -- not every flag is a real problem, but each is worth a quick look
````

</details>
