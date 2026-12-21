# ドメイン参照ファイルテンプレート

[総合目次](../../../../README.md) ｜ [データ分析](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/data-context-extractor/references/domain-template.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`data/skills/data-context-extractor/references/domain-template.md`

# ドメイン参照ファイルテンプレート

特定のデータドメイン(例、収益、ユーザー、マーケティング)の参照ファイルを作成するときにこのテンプレートを使用します。

---

``````text
# DOMAIN_NAME 表

このドキュメントには、 [ドメイン] 関連の表、メトリック、クエリパターンが含まれています。

---

## 早見表

### 業務内容

【2～3 ドメインカバーとキーコンセプトについての説明文】

### エンティティティクラリファイ

**"[AMBIGUOUS_TERM]" は、次のようになります。**
- **[MEANING_1] の検索結果** : [定義] ([テーブル]: [ ID_FIELD ])
- **[MEANING_2] は、** : [定義] ([テーブル]: [ ID_FIELD ])

クエリの前に、どのものを明らかにする。

### 標準的なフィルター

[ドメイン] のクエリは、常に:
``````
ホイール [ STANDARD_FILTER_1 ]
  と STANDARD_FILTER_2
``````text

---

## 主要テーブル

### [TABLE_1_NAME]
**所在地:東京都** : `[project.dataset.table]` または `[schema.table]`
**説明** : [このテーブルが含まれているもの、使用時]
**主キー** : [COLUMN(S)]
**更新頻度** : [Daily/Hourly/Real-time ([LAG]) ラグ)
**参加条件** : PARTITION_COLUMN (該当する場合)

| コラム | 種類 | 説明 | 補足 |
|--------|------|-------------|-------|
| **[column_1] の検索結果** | [タイプ] | [説明] | [GOTCHA_OR_CONTEXT] |
| **[column_2] の検索結果** | [タイプ] | [説明] | |
| **[column_3] の検索結果** | [タイプ] | [説明] | 数値化 |

**関係性**:
- 参加する `[OTHER_TABLE]` 上へ `[JOIN_KEY]`
- 両親の `[CHILD_TABLE]` ビア `[FOREIGN_KEY]`

**ネスト/ストラクトラムフィールド**(該当する場合):
- `[struct_name].[field_1]` : [説明]
- `[struct_name].[field_2]` : [説明]

---

### [TABLE_2_NAME]
[リピートフォーム]

---

## 主メトリック

| メトリック | 定義定義 | シート | フォーミュラ | 補足 |
|--------|------------|-------|---------|-------|
| [METRIC_1] | [定義] | [テーブル] | `[FORMULA]` | [キャブア] |
| [METRIC_2] | [定義] | [テーブル] | `[FORMULA]` | |

---

## サンプルクエリ

### [QUERY_PURPOSE_1]
``````
-- [このクエリが何をしているのかのBriefの説明]
SELECT
    [コラム]
から [テーブル]
ホイール [ standard_filters ]
グループ別グループ別
注文方法:
``````text

### [QUERY_PURPOSE_2]
``````
[ANOTHER_COMMON_QUERY]
``````text

### QUERY_PURPOSE_3: [もっと複雑なパターン]
``````
で cte_name として (
    [CTE_LOGIC]
)
SELECT
    [final_columns]
から cte_name
[joins_and_filters]
``````text

---

## 普通のゴッチャ

1. **[GOTCHA_1] の検索結果** : [展示]
   - 間違った: `[INCORRECT_APPROACH]`
   - 右: `[CORRECT_APPROACH]`

2. **[GOTCHA_2] の検索結果** : [展示]

---

## 関連ダッシュボード(該当する場合)

| ダッシュボード | リンク集 | 用途 用 |
|-----------|------|---------|
| [DASHBOARD_1] | [URL] | [説明] |
| [DASHBOARD_2] | [URL] | [説明] |
``````

---

## ドメインファイルを作成するヒント

1. **最も特徴的なテーブルで始める** - すべてを文書化しようとしないでください
2. **重要な列だけにカラムレベルの詳細を含める** - 明白なものをスキップする `created_at`
3. **実際のクエリ例 > 抽象的な説明** - ショーは指示しません
4. **著名なゴッチャを文書化** - これらは最も時間を節約
5. **サンプルクエリを実行可能に保つ** - 実際のテーブル/カラム名を使用する
6. **ネスト/structフィールドを明示的にメモする** - 旅行の人達がいる

## ドメインファイルを提案

共通ドメインを文書化(各ファイルごとに別々に作成)

- `revenue.md` - 請求、サブスクリプション、ARR、取引
- `users.md` - 口座、認証、ユーザー属性
- `product.md` - 機能利用、イベント、セッション
- `growth.md` - DAU/WAU/MAU , 保持, 活性化
- `sales.md` - CRM、パイプライン、機会
- `marketing.md` - キャンペーン、アトリビューション、リード
- `support.md` - チケット、CSAT、応答時間

---

<details>
<summary>原文を開く</summary>

````text
# Domain Reference File Template

Use this template when creating reference files for specific data domains (e.g., revenue, users, marketing).

---

```markdown
# [DOMAIN_NAME] Tables

This document contains [domain]-related tables, metrics, and query patterns.

---

## Quick Reference

### Business Context

[2-3 sentences explaining what this domain covers and key concepts]

### Entity Clarification

**"[AMBIGUOUS_TERM]" can mean:**
- **[MEANING_1]**: [DEFINITION] ([TABLE]: [ID_FIELD])
- **[MEANING_2]**: [DEFINITION] ([TABLE]: [ID_FIELD])

Always clarify which one before querying.

### Standard Filters

For [domain] queries, always:
```sql
WHERE [STANDARD_FILTER_1]
  AND [STANDARD_FILTER_2]
```

---

## Key Tables

### [TABLE_1_NAME]
**Location**: `[project.dataset.table]` or `[schema.table]`
**Description**: [What this table contains, when to use it]
**Primary Key**: [COLUMN(S)]
**Update Frequency**: [Daily/Hourly/Real-time] ([LAG] lag)
**Partitioned By**: [PARTITION_COLUMN] (if applicable)

| Column | Type | Description | Notes |
|--------|------|-------------|-------|
| **[column_1]** | [TYPE] | [DESCRIPTION] | [GOTCHA_OR_CONTEXT] |
| **[column_2]** | [TYPE] | [DESCRIPTION] | |
| **[column_3]** | [TYPE] | [DESCRIPTION] | Nullable |

**Relationships**:
- Joins to `[OTHER_TABLE]` on `[JOIN_KEY]`
- Parent of `[CHILD_TABLE]` via `[FOREIGN_KEY]`

**Nested/Struct Fields** (if applicable):
- `[struct_name].[field_1]`: [DESCRIPTION]
- `[struct_name].[field_2]`: [DESCRIPTION]

---

### [TABLE_2_NAME]
[REPEAT FORMAT]

---

## Key Metrics

| Metric | Definition | Table | Formula | Notes |
|--------|------------|-------|---------|-------|
| [METRIC_1] | [DEFINITION] | [TABLE] | `[FORMULA]` | [CAVEATS] |
| [METRIC_2] | [DEFINITION] | [TABLE] | `[FORMULA]` | |

---

## Sample Queries

### [QUERY_PURPOSE_1]
```sql
-- [Brief description of what this query does]
SELECT
    [columns]
FROM [table]
WHERE [standard_filters]
GROUP BY [grouping]
ORDER BY [ordering]
```

### [QUERY_PURPOSE_2]
```sql
[ANOTHER_COMMON_QUERY]
```

### [QUERY_PURPOSE_3]: [More Complex Pattern]
```sql
WITH [cte_name] AS (
    [CTE_LOGIC]
)
SELECT
    [final_columns]
FROM [cte_name]
[joins_and_filters]
```

---

## Common Gotchas

1. **[GOTCHA_1]**: [EXPLANATION]
   - Wrong: `[INCORRECT_APPROACH]`
   - Right: `[CORRECT_APPROACH]`

2. **[GOTCHA_2]**: [EXPLANATION]

---

## Related Dashboards (if applicable)

| Dashboard | Link | Use For |
|-----------|------|---------|
| [DASHBOARD_1] | [URL] | [DESCRIPTION] |
| [DASHBOARD_2] | [URL] | [DESCRIPTION] |
```

---

## Tips for Creating Domain Files

1. **Start with the most-queried tables** - Don't try to document everything
2. **Include column-level detail only for important columns** - Skip obvious ones like `created_at`
3. **Real query examples > abstract descriptions** - Show don't tell
4. **Document the gotchas prominently** - These save the most time
5. **Keep sample queries runnable** - Use real table/column names
6. **Note nested/struct fields explicitly** - These trip people up

## Suggested Domain Files

Common domains to document (create separate files for each):

- `revenue.md` - Billing, subscriptions, ARR, transactions
- `users.md` - Accounts, authentication, user attributes
- `product.md` - Feature usage, events, sessions
- `growth.md` - DAU/WAU/MAU, retention, activation
- `sales.md` - CRM, pipeline, opportunities
- `marketing.md` - Campaigns, attribution, leads
- `support.md` - Tickets, CSAT, response times
````

</details>
