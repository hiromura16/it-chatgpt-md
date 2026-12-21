# アーキテクチャを検討する

[総合目次](../../../README.md) ｜ [ソフトウェア開発](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/engineering/skills/architecture/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`engineering/skills/architecture/SKILL.md`

**識別子**　`architecture`  
**用途**　アーキテクチャ決定記録（ADR）を作成または評価します。技術の選定（KafkaとSQSなど）、トレードオフや影響を含む設計判断の記録、システム設計案のレビュー、要件と制約に基づく新しい構成要素の設計に使います。  
**引数**　〈決定事項または設計対象のシステム〉

# /architecture

> 見慣れないプレースホルダーがあるときや、接続済みのツールを確認したいときは、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

アーキテクチャ決定記録（ADR）を作るか、システム設計を評価します。

## 使い方

```
/architecture $ARGUMENTS
```

## モード

**ADRの作成**　「イベントバスにはKafkaとSQSのどちらを使うべきですか？」  
**設計の評価**　「このマイクロサービスの提案をレビューしてください」  
**システム設計**　「アプリの通知システムを設計してください」

要件の聞き取り、拡張性の分析、トレードオフの評価の詳しい進め方は、**system-design** スキルを参照してください。

## 出力するADRの書式

```markdown
# ADR-[番号]　[題名]

**状態**　提案中 | 採択済み | 非推奨 | 後継の決定に移行済み
**日付**　[日付]
**決定者**　[承認が必要な人]

## 背景
[現状はどうなっているか。判断に影響する要因は何か]

## 決定内容
[どんな変更を提案しているか]

## 検討した選択肢

### 案A　[名称]
| 観点 | 評価 |
|---|---|
| 複雑さ | [低・中・高] |
| 費用 | [評価] |
| 拡張性 | [評価] |
| チームの習熟度 | [評価] |

**利点**　[一覧]
**欠点**　[一覧]

### 案B　[名称]
[同じ書式]

## トレードオフの分析
[選択肢の間で何を優先すると何を犠牲にするか。主な点を根拠とともに明示]

## 影響
- [簡単になること]
- [難しくなること]
- [再検討が必要なこと]

## 対応項目
1. [ ] [実装手順]
2. [ ] [追加対応]
```

## コネクターが使える場合

**ナレッジベース**（`~~knowledge base`）を接続している場合

- 過去のADRや設計書を検索します。
- 関連する技術的な背景を調べます。

**プロジェクト管理**（`~~project tracker`）を接続している場合

- 関連するエピックやチケットへのリンクを付けます。
- 実装タスクを作成します。

## 依頼のコツ

1. **制約を最初に伝える。** 「2週間でリリースする」「毎秒1万件のリクエストを処理する必要がある」などの条件で答えは変わります。
2. **候補を挙げる。** 有力な案があっても、他の選択肢を明示すればバランスよく分析できます。
3. **非機能要件を含める。** 遅延、費用、チームの専門知識、保守負担も機能と同じくらい重要です。

---

<details>
<summary>原文を開く</summary>

````text
---
name: architecture
description: Create or evaluate an architecture decision record (ADR). Use when choosing between technologies (e.g., Kafka vs SQS), documenting a design decision with trade-offs and consequences, reviewing a system design proposal, or designing a new component from requirements and constraints.
argument-hint: "<decision or system to design>"
---

# /architecture

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Create an Architecture Decision Record (ADR) or evaluate a system design.

## Usage

```
/architecture $ARGUMENTS
```

## Modes

**Create an ADR**: "Should we use Kafka or SQS for our event bus?"
**Evaluate a design**: "Review this microservices proposal"
**System design**: "Design the notification system for our app"

See the **system-design** skill for detailed frameworks on requirements gathering, scalability analysis, and trade-off evaluation.

## Output — ADR Format

```markdown
# ADR-[number]: [Title]

**Status:** Proposed | Accepted | Deprecated | Superseded
**Date:** [Date]
**Deciders:** [Who needs to sign off]

## Context
[What is the situation? What forces are at play?]

## Decision
[What is the change we're proposing?]

## Options Considered

### Option A: [Name]
| Dimension | Assessment |
|-----------|------------|
| Complexity | [Low/Med/High] |
| Cost | [Assessment] |
| Scalability | [Assessment] |
| Team familiarity | [Assessment] |

**Pros:** [List]
**Cons:** [List]

### Option B: [Name]
[Same format]

## Trade-off Analysis
[Key trade-offs between options with clear reasoning]

## Consequences
- [What becomes easier]
- [What becomes harder]
- [What we'll need to revisit]

## Action Items
1. [ ] [Implementation step]
2. [ ] [Follow-up]
```

## If Connectors Available

If **~~knowledge base** is connected:
- Search for prior ADRs and design docs
- Find relevant technical context

If **~~project tracker** is connected:
- Link to related epics and tickets
- Create implementation tasks

## Tips

1. **State constraints upfront** — "We need to ship in 2 weeks" or "Must handle 10K rps" shapes the answer.
2. **Name your options** — Even if you're leaning one way, I'll give a more balanced analysis with explicit alternatives.
3. **Include non-functional requirements** — Latency, cost, team expertise, and maintenance burden matter as much as features.
````

</details>
