# データに関する問いに答える

[総合目次](../../../README.md) ｜ [データ分析](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/analyze/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`data/skills/analyze/SKILL.md`

# /analyze　データに関する質問に答える

**スキル名**　`analyze`  
**説明**　簡単な確認から本格的な分析まで、データに関する問いに答えます。単一の指標を調べるとき、傾向の変化や数値の落ち込みの要因を調べるとき、期間ごとに利用者層などを比較するとき、関係者に正式なデータ報告書を作成するときに使います。  
**引数**　`<質問>`

> 見慣れない仮の記号や名前がある場合、または接続中のツールを確認したい場合は [CONNECTORS.md](../../CONNECTORS.md) を参照してください。

簡単な照会、本格的な分析、正式な報告書の作成まで、データに関する問いに答えます。

## 使い方

```
/analyze <普段の言葉で書いた質問>
```

## 作業の流れ

### 1. 質問を理解する

利用者の質問を読み、次の点を判断します。

- **複雑さ**
  - **簡単な回答**　単一指標、簡単な絞り込み、事実の確認。「先週の新規登録者は何人ですか」など。
  - **本格的な分析**　複数の切り口での探索、傾向分析、比較。「転換率の低下には何が影響していますか」など。
  - **正式な報告書**　手法、注意点、提言を含む包括的な調査。「定期契約の指標を使って四半期の事業レビューをまとめてください」など。
- **必要なデータ**　テーブル、指標、分析の切り口、対象期間。
- **出力形式**　数値、表、グラフ、説明文、またはそれらの組み合わせ。

### 2. データを集める

**データウェアハウスのMCPサーバーに接続している場合**

1. スキーマを調べ、関連するテーブルと列を探します。
2. 必要なデータを抽出するSQLを、必要に応じて複数作成します。
3. クエリを実行し、結果を取得します。
4. 失敗したら列名、テーブルの参照先、利用環境のSQL方言に合った構文を確認し、修正して再試行します。
5. 結果が想定と異なる場合は、先に妥当性を点検します。

**データウェアハウスに接続していない場合**

1. 次のいずれかの方法でデータを提供してもらいます。
   - クエリの結果を直接貼り付ける。
   - CSVまたはExcelファイルをアップロードする。
   - 利用者が実行するクエリを作れるよう、スキーマを説明してもらう。
2. 利用者が手動で実行するクエリを書く場合、`sql-queries` スキルでSQL方言ごとの推奨事項を確認します。
3. データを受け取ったら分析に進みます。

### 3. 分析する

- 関連する指標を計算し、集計・比較します。
- パターン、傾向、外れ値、異常を特定します。
- 期間、利用者層、分類など、切り口を変えて比較します。
- 複雑な分析では、問題を小さな問いに分けて一つずつ扱います。

### 4. 提示前に検証する

結果を共有する前に次の項目を確認します。

- **行数の妥当性**　レコード数は妥当か。
- **NULL**　結果を偏らせる想定外のNULLがないか。
- **数値の大きさ**　妥当な範囲に収まっているか。
- **時系列の連続性**　予想外の期間の抜けがないか。
- **集計ロジック**　小計の和は合計と一致するか。

気になる点があれば調査し、注意事項として記載します。

### 5. 分かったことを提示する

**簡単な回答**

- 必要な背景を添え、答えを端的に述べます。
- 再現できるように、実際に使ったクエリを折りたたみ表示またはコードブロックで示します。

**本格的な分析**

- 最も重要な発見や知見を最初に示します。
- 根拠を表やグラフで示します。
- 手法と注意点を記載します。
- 続けて調べるとよい問いを提案します。

**正式な報告書**

- 要点をまとめた意思決定者向けの概要
- 分析の進め方とデータの出典を説明する手法の節
- 裏付けを伴う詳しい調査結果
- 注意事項、限界、データ品質に関する補足
- 提言と次に取る行動の案

### 6. 必要に応じて可視化する

表よりもグラフで示すほうが結果を伝えやすい場合は、次のようにします。

- `data-visualization` スキルを使って適切なグラフを選びます。
- Pythonでグラフを作成するか、HTMLダッシュボードに組み込みます。
- 明確さと正確さを保つため、可視化の推奨事項に従います。

## 使用例

**簡単な回答**

```
/analyze 12月の新規登録者は何人ですか。
```

**本格的な分析**

```
/analyze 過去3か月間にサポートの問い合わせ件数が増えた理由を、分類別、優先度別に調べてください。
```

**正式な報告書**

```
/analyze 顧客テーブルのデータ品質について、欠損の有無、一貫性、対応すべき問題を評価してください。
```

## 使い方のヒント

- できるだけ期間、対象の層、指標を具体的に伝えます。
- テーブル名が分かる場合は、先に伝えると作業が早く進みます。
- 複雑な質問は、Claudeが複数のクエリに分ける場合があります。
- 結果は常に提示前に検証され、疑わしい点があればClaudeが指摘します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: analyze
description: Answer data questions -- from quick lookups to full analyses. Use when looking up a single metric, investigating what's driving a trend or drop, comparing segments over time, or preparing a formal data report for stakeholders.
argument-hint: "<question>"
---

# /analyze - Answer Data Questions

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Answer a data question, from a quick lookup to a full analysis to a formal report.

## Usage

```
/analyze <natural language question>
```

## Workflow

### 1. Understand the Question

Parse the user's question and determine:

- **Complexity level**:
  - **Quick answer**: Single metric, simple filter, factual lookup (e.g., "How many users signed up last week?")
  - **Full analysis**: Multi-dimensional exploration, trend analysis, comparison (e.g., "What's driving the drop in conversion rate?")
  - **Formal report**: Comprehensive investigation with methodology, caveats, and recommendations (e.g., "Prepare a quarterly business review of our subscription metrics")
- **Data requirements**: Which tables, metrics, dimensions, and time ranges are needed
- **Output format**: Number, table, chart, narrative, or combination

### 2. Gather Data

**If a data warehouse MCP server is connected:**

1. Explore the schema to find relevant tables and columns
2. Write SQL query(ies) to extract the needed data
3. Execute the query and retrieve results
4. If the query fails, debug and retry (check column names, table references, syntax for the specific dialect)
5. If results look unexpected, run sanity checks before proceeding

**If no data warehouse is connected:**

1. Ask the user to provide data in one of these ways:
   - Paste query results directly
   - Upload a CSV or Excel file
   - Describe the schema so you can write queries for them to run
2. If writing queries for manual execution, use the `sql-queries` skill for dialect-specific best practices
3. Once data is provided, proceed with analysis

### 3. Analyze

- Calculate relevant metrics, aggregations, and comparisons
- Identify patterns, trends, outliers, and anomalies
- Compare across dimensions (time periods, segments, categories)
- For complex analyses, break the problem into sub-questions and address each

### 4. Validate Before Presenting

Before sharing results, run through validation checks:

- **Row count sanity**: Does the number of records make sense?
- **Null check**: Are there unexpected nulls that could skew results?
- **Magnitude check**: Are the numbers in a reasonable range?
- **Trend continuity**: Do time series have unexpected gaps?
- **Aggregation logic**: Do subtotals sum to totals correctly?

If any check raises concerns, investigate and note caveats.

### 5. Present Findings

**For quick answers:**
- State the answer directly with relevant context
- Include the query used (collapsed or in a code block) for reproducibility

**For full analyses:**
- Lead with the key finding or insight
- Support with data tables and/or visualizations
- Note methodology and any caveats
- Suggest follow-up questions

**For formal reports:**
- Executive summary with key takeaways
- Methodology section explaining approach and data sources
- Detailed findings with supporting evidence
- Caveats, limitations, and data quality notes
- Recommendations and suggested next steps

### 6. Visualize Where Helpful

When a chart would communicate results more effectively than a table:

- Use the `data-visualization` skill to select the right chart type
- Generate a Python visualization or build it into an HTML dashboard
- Follow visualization best practices for clarity and accuracy

## Examples

**Quick answer:**
```
/analyze How many new users signed up in December?
```

**Full analysis:**
```
/analyze What's causing the increase in support ticket volume over the past 3 months? Break down by category and priority.
```

**Formal report:**
```
/analyze Prepare a data quality assessment of our customer table -- completeness, consistency, and any issues we should address.
```

## Tips

- Be specific about time ranges, segments, or metrics when possible
- If you know the table names, mention them to speed up the process
- For complex questions, Claude may break them into multiple queries
- Results are always validated before presentation -- if something looks off, Claude will flag it
````

</details>
