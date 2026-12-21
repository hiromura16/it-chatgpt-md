# 生成スキルテンプレート

[総合目次](../../../../README.md) ｜ [データ分析](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/data-context-extractor/references/skill-template.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`data/skills/data-context-extractor/references/skill-template.md`

# 生成スキルテンプレート

新規のデータ解析スキルを生成する際に、このテンプレートを使用します。`[PLACEHOLDER]` の値をすべて置換します。

---

``````text
---
名称: [会社]-data-analyst
説明:「[COMPANY]データ解析スキル。クエリのコンテキストを提供 [ WAREHOUSE_TYPE ] 実体定義、メトリック計算、共通クエリパターンを含む。 [COMPANY] データを分析する際に使用します。 (1) PRIMARY_USE_CASE_1 ], (2) [ PRIMARY_USE_CASE_2 ], (3) [ PRIMARY_USE_CASE_3 ]、または[COMPANY]固有のコンテキストを必要とするデータ質問。
---

# [COMPANY] データ分析

## SQL の Dialect: [ WAREHOUSE_TYPE ]

[sql-dialects.md からの送信承認された直径のセクション]

---

## コミュニティの議論

ユーザーがこれらの用語を言及するとき、そのエンティティティが意味するのかを明確にします。

[EXAMPLE FORMAT - 発見に基づいてカスタマイズします。]

**"User" は、次のようになります。**
- **アカウント** : 個人ログイン/プロファイル ([ PRIMARY_TABLE ]: [ ID_FIELD ])
- **組織図** : 複数のアカウントを持つことができる請求組織([ ORG_TABLE ]: [ ORG_ID ])
- **[その他_TYPE]** : [定義] ([テーブル]: [ID])

**関係:**
- [ ENTITY_1 ] → [ ENTITY_2 ]: [ RELATIONSHIP_TYPE ] ([ JOIN_KEY ] に [ ] に )

---

## 業務用語集

| 用語集 | 定義定義 | 補足 |
|------|------------|-------|
| [TERM_1] | [定義] | [CONTEXT/GOTCHA] の検索結果 |
| [TERM_2] | [定義] | [CONTEXT/GOTCHA] の検索結果 |
| [アクロニム] | [ FULL_NAME ] - [展示] | |

---

## 標準的なフィルター

明示的にそうでなければ、必ずこれらのフィルタを適用してください。

``````
-- テスト/内部データを除外して下さい
ホイール [ TEST_FLAG_COLUMN] = 偽
  と [ INTERNAL_FLAG_COLUMN ] = 偽

-- 無効/不正を除外して下さい
  と [ STATUS_COLUMN ] != '[ EXCLUDED_STATUS ]'

-- [その他の標準規格]
``````text

**オーバーライドするとき:**
- SCENARIO_1: NORMALLY_EXCLUDED を [条件] に含める

---

## 主メトリック

### [METRIC_1_NAME]
- **定義定義**: [PLAIN_ENGLISH_EXPLANATION]
- **フォーミュラ**: `[EXACT_CALCULATION]`
- **出典**: `[TABLE_NAME].[COLUMN_NAME]`
- **タイムグレイン**: [DAILY/WEEKLY/MONTHLY]
- **洞窟**: [EDGE_CASES_OR_GOTCHAS]

### [METRIC_2_NAME]
[リピートフォーム]

---

## データ鮮度

| シート | 更新頻度 | 典型的なラグ |
|-------|------------------|-------------|
| [TABLE_1] | [お問い合わせ] | [LAG] の |
| [TABLE_2] | [お問い合わせ] | [LAG] の |

データの鮮度を確認するため:
``````
選択する MAX([[DATE_COLUMN)] を、[テーブル] から latest_data に
``````text

---

## 知識ベースナビゲーション

これらの参照ファイルを使用して、詳細なテーブルのドキュメントを使用します。

| ドメイン | 参照ファイル | 用途 用 |
|--------|----------------|---------|
| [DOMAIN_1] | `references/[domain1].md` | [BRIEF_DESCRIPTION] |
| [DOMAIN_2] | `references/[domain2].md` | [BRIEF_DESCRIPTION] |
| エントリー | `references/entities.md` | エンティティティ定義と関係 |
| メトリック | `references/metrics.md` | KPI計算と式 |

---

## 一般的なクエリパターン

### [PATTERN_1_NAME]
``````
[SAMPLE_QUERY]
``````text

### [PATTERN_2_NAME]
``````
[SAMPLE_QUERY]
``````text

---

## 問題への対処

### よくある間違い
- **[ミストーケ1]** : [展示] → [ CORRECT_APPROACH ]
- **[ミストーケ2]** : [展示] → [ CORRECT_APPROACH ]

### アクセスの問題
- 許可エラーが発生した場合は、`[TABLE]` : [WORKAROUND]
- PII 制限列の場合: [ ALTERNATIVE_APPROACH ]

### パフォーマンスのヒント
- フィルターによる `[PARTITION_COLUMN]` スキャンしたデータを削減する
- 大型テーブルでは、探査中に `LIMIT` を使用します。
- 希望者 `[AGGREGATED_TABLE]` 以上 `[RAW_TABLE]` 可能であれば
``````

---

## カスタム化のノート

スキルを生成するとき:

1. **株主に記入** - 任意の`[PLACEHOLDER]`テキストを残しないでください
2. **未使用セクションを削除します** - ダッシュボードがない場合、そのセクションを削除します。
3. **特定性を追加** - 一般的なアドバイスは、特定の列名と値よりも少ない有用です
4. **実際の例を含んで下さい** - サンプルの問い合わせは実際のテーブル/コラム名を使うべきです
5. **スキャン可能に保つ** - 表とコードブロックを自由に使用

---

<details>
<summary>原文を開く</summary>

````text
# Generated Skill Template

Use this template when generating a new data analysis skill. Replace all `[PLACEHOLDER]` values.

---

```markdown
---
name: [company]-data-analyst
description: "[COMPANY] data analysis skill. Provides context for querying [WAREHOUSE_TYPE] including entity definitions, metric calculations, and common query patterns. Use when analyzing [COMPANY] data for: (1) [PRIMARY_USE_CASE_1], (2) [PRIMARY_USE_CASE_2], (3) [PRIMARY_USE_CASE_3], or any data questions requiring [COMPANY]-specific context."
---

# [COMPANY] Data Analysis

## SQL Dialect: [WAREHOUSE_TYPE]

[INSERT APPROPRIATE DIALECT SECTION FROM sql-dialects.md]

---

## Entity Disambiguation

When users mention these terms, clarify which entity they mean:

[EXAMPLE FORMAT - customize based on discovery:]

**"User" can mean:**
- **Account**: An individual login/profile ([PRIMARY_TABLE]: [ID_FIELD])
- **Organization**: A billing entity that can have multiple accounts ([ORG_TABLE]: [ORG_ID])
- **[OTHER_TYPE]**: [DEFINITION] ([TABLE]: [ID])

**Relationships:**
- [ENTITY_1] → [ENTITY_2]: [RELATIONSHIP_TYPE] (join on [JOIN_KEY])

---

## Business Terminology

| Term | Definition | Notes |
|------|------------|-------|
| [TERM_1] | [DEFINITION] | [CONTEXT/GOTCHA] |
| [TERM_2] | [DEFINITION] | [CONTEXT/GOTCHA] |
| [ACRONYM] | [FULL_NAME] - [EXPLANATION] | |

---

## Standard Filters

Always apply these filters unless explicitly told otherwise:

```sql
-- Exclude test/internal data
WHERE [TEST_FLAG_COLUMN] = FALSE
  AND [INTERNAL_FLAG_COLUMN] = FALSE

-- Exclude invalid/fraud
  AND [STATUS_COLUMN] != '[EXCLUDED_STATUS]'

-- [OTHER STANDARD EXCLUSIONS]
```

**When to override:**
- [SCENARIO_1]: Include [NORMALLY_EXCLUDED] when [CONDITION]

---

## Key Metrics

### [METRIC_1_NAME]
- **Definition**: [PLAIN_ENGLISH_EXPLANATION]
- **Formula**: `[EXACT_CALCULATION]`
- **Source**: `[TABLE_NAME].[COLUMN_NAME]`
- **Time grain**: [DAILY/WEEKLY/MONTHLY]
- **Caveats**: [EDGE_CASES_OR_GOTCHAS]

### [METRIC_2_NAME]
[REPEAT FORMAT]

---

## Data Freshness

| Table | Update Frequency | Typical Lag |
|-------|------------------|-------------|
| [TABLE_1] | [FREQUENCY] | [LAG] |
| [TABLE_2] | [FREQUENCY] | [LAG] |

To check data freshness:
```sql
SELECT MAX([DATE_COLUMN]) as latest_data FROM [TABLE]
```

---

## Knowledge Base Navigation

Use these reference files for detailed table documentation:

| Domain | Reference File | Use For |
|--------|----------------|---------|
| [DOMAIN_1] | `references/[domain1].md` | [BRIEF_DESCRIPTION] |
| [DOMAIN_2] | `references/[domain2].md` | [BRIEF_DESCRIPTION] |
| Entities | `references/entities.md` | Entity definitions and relationships |
| Metrics | `references/metrics.md` | KPI calculations and formulas |

---

## Common Query Patterns

### [PATTERN_1_NAME]
```sql
[SAMPLE_QUERY]
```

### [PATTERN_2_NAME]
```sql
[SAMPLE_QUERY]
```

---

## Troubleshooting

### Common Mistakes
- **[MISTAKE_1]**: [EXPLANATION] → [CORRECT_APPROACH]
- **[MISTAKE_2]**: [EXPLANATION] → [CORRECT_APPROACH]

### Access Issues
- If you encounter permission errors on `[TABLE]`: [WORKAROUND]
- For PII-restricted columns: [ALTERNATIVE_APPROACH]

### Performance Tips
- Filter by `[PARTITION_COLUMN]` first to reduce data scanned
- For large tables, use `LIMIT` during exploration
- Prefer `[AGGREGATED_TABLE]` over `[RAW_TABLE]` when possible
```

---

## Customization Notes

When generating a skill:

1. **Fill all placeholders** - Don't leave any `[PLACEHOLDER]` text
2. **Remove unused sections** - If they don't have dashboards, remove that section
3. **Add specificity** - Generic advice is less useful than specific column names and values
4. **Include real examples** - Sample queries should use actual table/column names
5. **Keep it scannable** - Use tables and code blocks liberally
````

</details>
