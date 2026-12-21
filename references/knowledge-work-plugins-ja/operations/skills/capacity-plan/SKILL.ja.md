# 処理能力と要員を計画する

[総合目次](../../../README.md) ｜ [業務運用](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/operations/skills/capacity-plan/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`operations/skills/capacity-plan/SKILL.md`

**スキル名**　`capacity-plan`

**用途**　業務負荷を分析し、稼働率を予測して要員の処理能力を見積もります。四半期計画を始めるとき、チームの負担感を数字で確認したいとき、採用するか業務の優先度を下げるかを判断するとき、今後の案件を現有の人員でこなせるか厳しい条件で検証するときに使います。

**引数**　対象チームまたはプロジェクトの範囲

# /capacity-plan

> 見慣れない仮の表記がある場合や、接続中のツールを確認したい場合は、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

チームが対応できる業務量を分析し、資源配分を計画します。

## 使い方

```
/capacity-plan $ARGUMENTS
```

## 用意する情報

- **チームの人数と役割**　どのようなメンバーがいますか。
- **現在の業務負荷**　それぞれ何に取り組んでいますか。プロジェクト管理ツールのデータをアップロードするか、状況を説明してください。
- **今後の作業**　次の四半期にどのような仕事がありますか。
- **制約**　予算、採用時期、必要なスキルを挙げてください。

## 計画で考慮すること

### 人員

- 稼働できる人数とスキル
- 現在の担当配分と稼働率
- 採用予定と時期
- 契約スタッフや委託先の対応能力

### 予算

- 費目別の運営予算
- プロジェクトごとの予算
- 差異の追跡
- 見通しと実績の比較

### 時間

- 各プロジェクトの日程と依存関係
- 全体の完了時期を左右する工程（クリティカルパス）の分析
- 余裕時間の確保と不測の事態への備え
- 期限管理

## 稼働率の目安

| 役割 | 目標稼働率 | 備考 |
|---|---|---|
| 個人で実務を担う担当者・専門職 | 75〜80% | 突発対応や能力開発の時間を確保する |
| 管理職 | 60〜70% | 管理業務、会議、個別面談がある |
| 当番・サポート担当 | 50〜60% | 割り込みが多く、作業量の予測が難しい |

## よくある落とし穴

- 稼働率100%を前提に予定を組み、突発事態への余裕がなくなる。
- 会議の負担と、仕事を切り替える際の時間や労力を見落とす。
- 休暇、祝日、病欠を織り込まない。
- どの時間も同じように使えると考える。創造的な作業と事務作業では、必要な時間の性質が異なる。

## 出力

```markdown
## 要員計画　[チーム名・プロジェクト名]
**対象期間**　[期間] | **チーム人数**　[X人]

### 現在の稼働率
| 担当者・役割 | 稼働可能時間 | 割当済み時間 | 空き時間 | 稼働率 |
|---|---|---|---|---|
| [氏名・役割] | [時間/週] | [時間/週] | [時間/週] | [X]% |

### 稼働余力の概要
- **総稼働可能時間**　週[X]時間
- **割当済み**　週[X]時間（[X]%）
- **空き時間**　週[X]時間（[X]%）
- **割当超過**　[稼働率が100%を超える人はX人]

### 今後の需要
| プロジェクト・施策 | 開始 | 終了 | 必要な人員 | 過不足 |
|---|---|---|---|---|
| [案件名] | [日付] | [日付] | [常勤換算でX人] | [充足・不足分] |

### 負荷の集中
- [需要が対応能力を超えるスキルや役割]
- [業務が集中する時期]

### 推奨案
1. [採用・外部契約・優先順位の見直し・延期]
2. [具体的な対応]

### 選択肢ごとの見通し
| 選択肢 | 結果 |
|---|---|
| 現状を維持する | [何が起きるか] |
| [X]人採用する | [何が変わるか] |
| [Y]の優先度を下げる | [どの程度の余力が生まれるか] |
```

## コネクターを利用できる場合

**プロジェクト管理**（`~~project tracker`）を接続している場合

- 現在の業務負荷とチケットの担当割当を自動取得します。
- 次のスプリントまたは四半期で引き受けた業務を個人別に表示します。

**カレンダー**（`~~calendar`）を接続している場合

- 有給休暇、祝日、定例会議の負担を考慮します。
- 個人ごとに実際に使える時間を計算します。

## 使い方のコツ

1. **すべての業務を含める**　定常業務、案件、サポート、会議を数えます。勤務時間のすべてを案件に使えるわけではありません。
2. **余裕を確保する**　稼働率80%を目安とします。100%では突発的な業務に対応できません。
3. **定期的に更新する**　要員計画はすぐに古くなります。毎月見直してください。

---

<details>
<summary>原文を開く</summary>

````text
---
name: capacity-plan
description: Plan resource capacity — workload analysis and utilization forecasting. Use when heading into quarterly planning, the team feels overallocated and you need the numbers, deciding whether to hire or deprioritize, or stress-testing whether upcoming projects fit the people you have.
argument-hint: "<team or project scope>"
---

# /capacity-plan

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Analyze team capacity and plan resource allocation.

## Usage

```
/capacity-plan $ARGUMENTS
```

## What I Need From You

- **Team size and roles**: Who do you have?
- **Current workload**: What are they working on? (Upload from project tracker or describe)
- **Upcoming work**: What's coming next quarter?
- **Constraints**: Budget, hiring timeline, skill requirements

## Planning Dimensions

### People
- Available headcount and skills
- Current allocation and utilization
- Planned hires and timeline
- Contractor and vendor capacity

### Budget
- Operating budget by category
- Project-specific budgets
- Variance tracking
- Forecast vs. actual

### Time
- Project timelines and dependencies
- Critical path analysis
- Buffer and contingency planning
- Deadline management

## Utilization Targets

| Role Type | Target Utilization | Notes |
|-----------|-------------------|-------|
| IC / Specialist | 75-80% | Leave room for reactive work and growth |
| Manager | 60-70% | Management overhead, meetings, 1:1s |
| On-call / Support | 50-60% | Interrupt-driven work is unpredictable |

## Common Pitfalls

- Planning to 100% utilization (no buffer for surprises)
- Ignoring meeting load and context-switching costs
- Not accounting for vacation, holidays, and sick time
- Treating all hours as equal (creative work ≠ admin work)

## Output

```markdown
## Capacity Plan: [Team/Project]
**Period:** [Date range] | **Team Size:** [X]

### Current Utilization
| Person/Role | Capacity | Allocated | Available | Utilization |
|-------------|----------|-----------|-----------|-------------|
| [Name/Role] | [hrs/wk] | [hrs/wk] | [hrs/wk] | [X]% |

### Capacity Summary
- **Total capacity**: [X] hours/week
- **Currently allocated**: [X] hours/week ([X]%)
- **Available**: [X] hours/week ([X]%)
- **Overallocated**: [X people above 100%]

### Upcoming Demand
| Project/Initiative | Start | End | Resources Needed | Gap |
|--------------------|-------|-----|-----------------|-----|
| [Project] | [Date] | [Date] | [X FTEs] | [Covered/Gap] |

### Bottlenecks
- [Skill or role that's oversubscribed]
- [Time period with a crunch]

### Recommendations
1. [Hire / Contract / Reprioritize / Delay]
2. [Specific action]

### Scenarios
| Scenario | Outcome |
|----------|---------|
| Do nothing | [What happens] |
| Hire [X] | [What changes] |
| Deprioritize [Y] | [What frees up] |
```

## If Connectors Available

If **~~project tracker** is connected:
- Pull current workload and ticket assignments automatically
- Show upcoming sprint or quarter commitments per person

If **~~calendar** is connected:
- Factor in PTO, holidays, and recurring meeting load
- Calculate actual available hours per person

## Tips

1. **Include all work** — BAU, projects, support, meetings. People aren't 100% available for project work.
2. **Plan for buffer** — Target 80% utilization. 100% means no room for surprises.
3. **Update regularly** — Capacity plans go stale fast. Review monthly.
````

</details>
