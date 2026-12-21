# 業務手順を文書化する

[総合目次](../../../README.md) ｜ [業務運用](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/operations/skills/process-doc/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`operations/skills/process-doc/SKILL.md`

**スキル名**　`process-doc`

**用途**　業務手順をフローチャート、役割分担表（RACI）、標準作業手順書（SOP）として文書化します。担当者しか知らない流れを正式な手順にするとき、RACI表で担当範囲を明らかにするとき、引継ぎや監査用のSOPを書くとき、実務での例外や特殊なケースを記録するときに使います。

**引数**　業務の名称または説明

# /process-doc

> 見慣れない仮の表記がある場合や、接続中のツールを確認したい場合は、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

業務の流れを、必要な項目をそろえた標準作業手順書（SOP）にまとめます。

## 使い方

```
/process-doc $ARGUMENTS
```

## 進め方

業務の流れを順に説明するか、既存の文書を貼り付けてください。業務名だけでも、必要な事項をこちらから尋ねます。聞き取った内容をもとにSOPを仕上げます。

## 出力

```markdown
## 業務手順書　[業務名]
**責任者**　[担当者・チーム] | **最終更新日**　[日付] | **見直し頻度**　[四半期ごと・毎年]

### 目的
[この業務が必要な理由と達成すること]

### 適用範囲
[対象と対象外]

### 役割分担表（RACI）
| 工程 | 実行担当（R） | 最終責任者（A） | 相談先（C） | 報告先（I） |
|---|---|---|---|---|
| [工程] | [誰が行うか] | [誰が責任を負うか] | [誰に相談するか] | [誰に知らせるか] |

### 業務の流れ
[文字で描いたフローチャートまたは工程別の説明]

### 詳細な手順

#### 手順1　[名称]
- **誰が**　[役割]
- **いつ**　[開始条件または時期]
- **どのように**　[詳しい操作手順]
- **成果物**　[この工程で作成するもの]

#### 手順2　[名称]
[同じ形式で記入]

### 例外と特殊なケース
| 状況 | 対処方法 |
|---|---|
| [例外] | [どう対処するか] |

### 指標
| 指標 | 目標 | 測定方法 |
|---|---|---|
| [指標] | [目標] | [方法] |

### 関連資料
- [関連する業務手順や方針へのリンク]
```

## コネクターを利用できる場合

**ナレッジベース**（`~~knowledge base`）を接続している場合

- 同じ文書が重複しないよう、更新できる既存の業務文書を検索します。
- 完成したSOPを利用者のWikiに公開します。

**プロジェクト管理**（`~~project tracker`）を接続している場合

- 関連する案件や作業フローと業務手順をひも付けます。
- 業務改善のために必要な対応をタスクとして作成します。

## 使い方のコツ

1. **最初は整理できていなくても大丈夫**　現在のやり方をそのまま教えてください。こちらで構成を整えます。
2. **例外を含める**　「いつもはXですが、時々Yです」という部分こそ、記録する価値があります。
3. **担当者を具体的に示す**　役割が将来変わるとしても、今誰が何をしているかが分かると業務を正確に記録できます。

---

<details>
<summary>原文を開く</summary>

````text
---
name: process-doc
description: Document a business process — flowcharts, RACI, and SOPs. Use when formalizing a process that lives in someone's head, building a RACI to clarify who owns what, writing an SOP for a handoff or audit, or capturing the exceptions and edge cases of how work actually gets done.
argument-hint: "<process name or description>"
---

# /process-doc

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Document a business process as a complete standard operating procedure (SOP).

## Usage

```
/process-doc $ARGUMENTS
```

## How It Works

Walk me through the process — describe it, paste existing docs, or just tell me the name and I'll ask the right questions. I'll produce a complete SOP.

## Output

```markdown
## Process Document: [Process Name]
**Owner:** [Person/Team] | **Last Updated:** [Date] | **Review Cadence:** [Quarterly/Annually]

### Purpose
[Why this process exists and what it accomplishes]

### Scope
[What's included and excluded]

### RACI Matrix
| Step | Responsible | Accountable | Consulted | Informed |
|------|------------|-------------|-----------|----------|
| [Step] | [Who does it] | [Who owns it] | [Who to ask] | [Who to tell] |

### Process Flow
[ASCII flowchart or step-by-step description]

### Detailed Steps

#### Step 1: [Name]
- **Who**: [Role]
- **When**: [Trigger or timing]
- **How**: [Detailed instructions]
- **Output**: [What this step produces]

#### Step 2: [Name]
[Same format]

### Exceptions and Edge Cases
| Scenario | What to Do |
|----------|-----------|
| [Exception] | [How to handle it] |

### Metrics
| Metric | Target | How to Measure |
|--------|--------|----------------|
| [Metric] | [Target] | [Method] |

### Related Documents
- [Link to related process or policy]
```

## If Connectors Available

If **~~knowledge base** is connected:
- Search for existing process documentation to update rather than duplicate
- Publish the completed SOP to your wiki

If **~~project tracker** is connected:
- Link the process to related projects and workflows
- Create tasks for process improvement action items

## Tips

1. **Start messy** — You don't need a perfect description. Tell me how it works today and I'll structure it.
2. **Include the exceptions** — "Usually we do X, but sometimes Y" is the most valuable part to document.
3. **Name the people** — Even if roles change, knowing who does what today helps get the process right.
````

</details>
