# データ分析の案内

[総合目次](../README.md) ｜ [データ分析](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/README.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`data/README.md`

# データ分析プラグイン

Anthropicのエージェント型デスクトップアプリ [Cowork](https://claude.com/product/cowork) 向けに設計したプラグインです。Claude Codeでも利用できます。SQLによる問い合わせ、データ探索、可視化、ダッシュボード作成、分析からの知見の抽出に対応します。データウェアハウス、SQLの方言、分析ツールの構成を問わず使えます。

## インストール

```
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install data@knowledge-work-plugins
```

## できること

このプラグインを使うと、Claudeが分析担当者として一緒に作業します。データの中身を調べ、最適化したSQLを書き、グラフや対話型ダッシュボードを作り、関係者に共有する前に分析結果を検証できます。

### データウェアハウスに接続する場合

機能を十分に活用するには、Snowflake、Databricks、BigQueryなど、利用中のデータウェアハウスやSQL対応データベースのMCPサーバーに接続します。Claudeは次の作業を行います。

- データウェアハウスに直接問い合わせる
- スキーマやテーブルのメタデータを調べる
- データをコピーして貼り付ける手間をかけず、分析を最初から最後まで実行する
- 結果を見ながらクエリを改善する

### データウェアハウスに接続しない場合

SQLの実行結果を貼り付けるか、CSVやExcelファイルをアップロードすると、分析や可視化ができます。Claudeが作ったSQLを自分で実行し、その結果を渡して分析してもらうこともできます。

## コマンド

| コマンド | 説明 |
|---|---|
| `/analyze` | 簡単な数値の確認から本格的な分析まで、データに関する質問に答える |
| `/explore-data` | データの特徴を調べ、構造、品質、パターンを把握する |
| `/write-query` | 利用環境のSQL方言に合わせ、推奨される書き方で最適化したSQLを作る |
| `/create-viz` | Pythonで公開資料に使える品質のグラフを作る |
| `/build-dashboard` | 絞り込み機能とグラフを備えた対話型HTMLダッシュボードを作る |
| `/validate` | 共有前に分析手法、正確さ、偏りを検証する |

## スキル

| スキル | 説明 |
|---|---|
| `sql-queries` | 各SQL方言の推奨事項、定番の書き方、性能の最適化 |
| `data-exploration` | データの特徴の把握、品質評価、パターンの発見 |
| `data-visualization` | グラフの選択、Pythonによる可視化のコード例、設計原則 |
| `statistical-analysis` | 記述統計、傾向分析、外れ値の検出、仮説検定 |
| `data-validation` | 提出前の品質確認、妥当性の点検、文書化の基準 |
| `interactive-dashboard-builder` | Chart.js、フィルター、スタイル設定を使ったHTML・JavaScriptのダッシュボード作成 |

## 仕事の進め方の例

### 個別の疑問を調べる

```
利用者　/analyze 過去12か月の月別売上の推移を製品系列別に教えてください。

Claude　SQLを書く → データウェアハウスで実行 → 推移をグラフ化
        → 主な傾向を抽出「製品系列Aは前年同期比23%増、Bは横ばい」
        → 妥当性を点検して結果を検証
```

### データ探索

```
利用者　/explore-data users テーブル

Claude　テーブルの特徴を把握（230万行、47列）
        → created_at のNULL率は0.2%、email の異なる値の比率は99.8%と報告
        → status 列の340行に想定外の値「UNKNOWN」があると指摘
        → 「plan_type、signup_source、countryを軸に調べると有用」と提案
```

### クエリ作成

```
利用者　/write-query 登録月ごとに利用者をまとめて継続率を分析したいです。
        1、3、6、12か月後も利用している人の割合を出してください。環境はSnowflakeです。

Claude　共通テーブル式（CTE）を使い、Snowflake向けに最適化したSQLを作成
        → 各工程を説明するコメントを追加
        → 不要なパーティションの読み取りを省くための性能上の注意を記載
```

### ダッシュボード作成

```
利用者　/build-dashboard 月別売上、売れ筋商品、地域別内訳を示す売上ダッシュボードを
        作ってください。データはこちらです。（CSVを貼り付ける）

Claude　単体で完結するHTMLファイルを生成
        → Chart.jsで操作できるグラフを組み込む
        → 地域と期間を選ぶドロップダウンを追加
        → ブラウザーで開いて確認
```

### 共有前の検証

```
利用者　/validate （分析資料を共有）

Claude　分析手法を確認 → 解約分析に生存者バイアスがないか点検
        → 集計ロジックを検証
        → 「分母から試用中の利用者を除いており、転換率が約5ポイント高く出る可能性」と指摘
        → 信頼度を評価「上記の注意点を添えれば共有可能」
```

## 利用中のデータ基盤と接続する

> 見慣れない仮の記号や名前がある場合、または接続中のツールを確認したい場合は [CONNECTORS.md](CONNECTORS.md) を参照してください。

このプラグインはデータ基盤と接続すると機能を十分に活用できます。次のサービスのMCPサーバーを追加します。

- **データウェアハウス**　Snowflake、Databricks、BigQuery、Definite、その他のSQL対応データベース
- **分析・BI**　Amplitude、Looker、Tableauなど
- **ノートブック**　Jupyter、Hexなど
- **表計算**　Google スプレッドシート、Excel
- **データ処理の実行管理**　Airflow、dbt、Dagster、Prefect
- **データの取り込み**　Fivetran、Airbyte、Stitch

データに直接アクセスするには、`.mcp.json` またはClaude Codeの設定でMCPサーバーを構成します。

---

<details>
<summary>原文を開く</summary>

````text
# Data Analyst Plugin

A data analyst plugin primarily designed for [Cowork](https://claude.com/product/cowork), Anthropic's agentic desktop application — though it also works in Claude Code. SQL queries, data exploration, visualization, dashboards, and insight generation. Works with any data warehouse, any SQL dialect, and any analytics stack.

## Installation

```
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install data@knowledge-work-plugins
```

## What It Does

This plugin transforms Claude into a data analyst collaborator. It helps you explore datasets, write optimized SQL, build visualizations, create interactive dashboards, and validate analyses before sharing with stakeholders.

### With a Data Warehouse Connection

Connect your data warehouse MCP server (e.g., Snowflake, Databricks, BigQuery, or any SQL-compatible database) for the best experience. Claude will:

- Query your data warehouse directly
- Explore schemas and table metadata
- Run analyses end-to-end without copy-pasting
- Iterate on queries based on results

### Without a Data Warehouse Connection

Without a data warehouse connection, paste SQL results or upload CSV/Excel files for analysis and visualization. Claude can also write SQL queries for you to run manually, and then analyze the results you provide.

## Commands

| Command | Description |
|---------|-------------|
| `/analyze` | Answer data questions -- from quick lookups to full analyses |
| `/explore-data` | Profile and explore a dataset to understand its shape, quality, and patterns |
| `/write-query` | Write optimized SQL for your dialect with best practices |
| `/create-viz` | Create publication-quality visualizations with Python |
| `/build-dashboard` | Build interactive HTML dashboards with filters and charts |
| `/validate` | QA an analysis before sharing -- methodology, accuracy, and bias checks |

## Skills

| Skill | Description |
|-------|-------------|
| `sql-queries` | SQL best practices across dialects, common patterns, and performance optimization |
| `data-exploration` | Data profiling, quality assessment, and pattern discovery |
| `data-visualization` | Chart selection, Python viz code patterns, and design principles |
| `statistical-analysis` | Descriptive stats, trend analysis, outlier detection, and hypothesis testing |
| `data-validation` | Pre-delivery QA, sanity checks, and documentation standards |
| `interactive-dashboard-builder` | HTML/JS dashboard construction with Chart.js, filters, and styling |

## Example Workflows

### Ad-Hoc Analysis

```
You: /analyze What was our monthly revenue trend for the past 12 months, broken down by product line?

Claude: [Writes SQL query] → [Executes against data warehouse] → [Generates trend chart]
       → [Identifies key patterns: "Product line A grew 23% YoY while B was flat"]
       → [Validates results with sanity checks]
```

### Data Exploration

```
You: /explore-data users table

Claude: [Profiles table: 2.3M rows, 47 columns]
       → [Reports: created_at has 0.2% nulls, email has 99.8% cardinality]
       → [Flags: status column has unexpected value "UNKNOWN" in 340 rows]
       → [Suggests: "High-value dimensions to explore: plan_type, signup_source, country"]
```

### Query Writing

```
You: /write-query I need a cohort retention analysis -- users grouped by signup month,
     showing what % are still active 1, 3, 6, and 12 months later. We use Snowflake.

Claude: [Writes optimized Snowflake SQL with CTEs]
       → [Adds comments explaining each step]
       → [Includes performance notes about partition pruning]
```

### Dashboard Building

```
You: /build-dashboard Create a sales dashboard with monthly revenue, top products,
     and regional breakdown. Here's the data: [pastes CSV]

Claude: [Generates self-contained HTML file]
       → [Includes interactive Chart.js visualizations]
       → [Adds dropdown filters for region and time period]
       → [Opens in browser for review]
```

### Pre-Share Validation

```
You: /validate [shares analysis document]

Claude: [Reviews methodology] → [Checks for survivorship bias in churn analysis]
       → [Verifies aggregation logic] → [Flags: "Denominator excludes trial users
          which could overstate conversion rate by ~5pp"]
       → [Confidence: "Ready to share with noted caveat"]
```

## Connecting Your Data Stack

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](CONNECTORS.md).

This plugin works best when connected to your data infrastructure. Add MCP servers for:

- **Data Warehouse**: Snowflake, Databricks, BigQuery, Definite, or any SQL-compatible database
- **Analytics/BI**: Amplitude, Looker, Tableau, or similar
- **Notebooks**: Jupyter, Hex, or similar
- **Spreadsheets**: Google Sheets, Excel
- **Data Orchestration**: Airflow, dbt, Dagster, Prefect
- **Data Ingestion**: Fivetran, Airbyte, Stitch

Configure MCP servers in your `.mcp.json` or Claude Code settings to enable direct data access.
````

</details>
