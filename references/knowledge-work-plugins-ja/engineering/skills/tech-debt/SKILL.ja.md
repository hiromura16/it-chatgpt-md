# 技術的負債を整理する

[総合目次](../../../README.md) ｜ [ソフトウェア開発](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/engineering/skills/tech-debt/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`engineering/skills/tech-debt/SKILL.md`

**識別子**　`tech-debt`  
**用途**　技術的負債を洗い出し、分類して優先順位を付けます。「技術的負債」「技術的負債の点検」「何をリファクタリングすべき？」「コードの健全性」という話題や、コードの品質、リファクタリングの優先順位、未着手の保守作業に関する相談に使います。

# 技術的負債の管理

技術的負債を体系的に洗い出し、分類して優先順位を付けます。

## 分類

| 種別 | 例 | リスク |
|---|---|---|
| **コードの負債** | 重複したロジック、不適切な抽象化、意味の分からない数値の直接記述 | 不具合、開発速度の低下 |
| **アーキテクチャの負債** | 分割すべき一体型システム、不適切なデータストア | 拡張の限界 |
| **テストの負債** | 低いカバレッジ、結果が安定しないテスト、結合テストの不足 | 既存機能の不具合を見逃したままリリース |
| **依存関係の負債** | 古いライブラリ、保守されていない依存先 | セキュリティ上の脆弱性 |
| **文書の負債** | 運用手順書の欠如、古いREADME、一部の人しか知らない知識 | 新規参加者の立ち上がりが難しくなる |
| **インフラの負債** | 手作業のデプロイ、監視の欠如、インフラがコードで管理されていない | 障害、復旧の遅れ |

## 優先順位の決め方

各項目を次の観点で採点します。

- **影響度**　チームの作業速度がどの程度落ちるか（1〜5）。
- **リスク**　修正しないと何が起こるか（1〜5）。
- **工数**　修正はどれほど大変か（1〜5。計算時に反転し、工数が小さいほど優先度を上げる）。

優先度 ＝（影響度 ＋ リスク）×（6 − 工数）

## 出力

各項目の見積工数と業務上の対応理由を添えた優先順位付きの一覧、機能開発と並行して実施できる段階的な解消計画を作成します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: tech-debt
description: Identify, categorize, and prioritize technical debt. Trigger with "tech debt", "technical debt audit", "what should we refactor", "code health", or when the user asks about code quality, refactoring priorities, or maintenance backlog.
---

# Tech Debt Management

Systematically identify, categorize, and prioritize technical debt.

## Categories

| Type | Examples | Risk |
|------|----------|------|
| **Code debt** | Duplicated logic, poor abstractions, magic numbers | Bugs, slow development |
| **Architecture debt** | Monolith that should be split, wrong data store | Scaling limits |
| **Test debt** | Low coverage, flaky tests, missing integration tests | Regressions ship |
| **Dependency debt** | Outdated libraries, unmaintained dependencies | Security vulns |
| **Documentation debt** | Missing runbooks, outdated READMEs, tribal knowledge | Onboarding pain |
| **Infrastructure debt** | Manual deploys, no monitoring, no IaC | Incidents, slow recovery |

## Prioritization Framework

Score each item on:
- **Impact**: How much does it slow the team down? (1-5)
- **Risk**: What happens if we don't fix it? (1-5)
- **Effort**: How hard is the fix? (1-5, inverted — lower effort = higher priority)

Priority = (Impact + Risk) x (6 - Effort)

## Output

Produce a prioritized list with estimated effort, business justification for each item, and a phased remediation plan that can be done alongside feature work.
````

</details>
