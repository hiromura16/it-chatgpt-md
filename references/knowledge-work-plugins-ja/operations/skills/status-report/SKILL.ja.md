# 進捗を報告する

[総合目次](../../../README.md) ｜ [業務運用](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/operations/skills/status-report/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`operations/skills/status-report/SKILL.md`

**スキル名**　`status-report`

**用途**　KPI、リスク、対応事項を含む状況報告書を作成します。経営層向けに週次・月次報告を書くとき、案件の状況を緑・黄・赤で示すとき、関係者の注意が必要なリスクや判断事項を明らかにするとき、プロジェクト管理ツールにたまった活動履歴を読みやすい文章にするときに使います。

**引数**　`[weekly | monthly | quarterly]`（週次・月次・四半期）と対象プロジェクトまたはチーム

# /status-report

> 見慣れない仮の表記がある場合や、接続中のツールを確認したい場合は、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

経営層や関係者に渡せる形で状況報告書を作成します。リスク評価表の考え方や重大度の定義は、**risk-assessment** スキルを参照してください。

## 使い方

```
/status-report $ARGUMENTS
```

## 出力

```markdown
## 状況報告　[プロジェクト・チーム]　[対象期間]
**作成者**　[氏名] | **日付**　[日付]

### 経営層向けの要約
[順調な点、注意すべき点、主な成果を3〜4文で記載]

### 全体の状況　🟢 順調 / 🟡 要注意 / 🔴 計画から逸脱

### 主要指標
| 指標 | 目標 | 実績 | 傾向 | 状態 |
|---|---|---|---|---|
| [KPI] | [目標] | [実績] | [上昇・下降・横ばい] | 🟢/🟡/🔴 |

### 今期の成果
- [成果1]
- [成果2]

### 進行中の項目
| 項目 | 担当 | 状況 | 完了見込み | 備考 |
|---|---|---|---|---|
| [項目] | [担当者] | [状況] | [日付] | [背景] |

### リスクと課題
| リスク・課題 | 影響 | 軽減策 | 担当 |
|---|---|---|---|
| [リスク] | [影響] | [取り組んでいること] | [担当者] |

### 必要な意思決定
| 判断事項 | 背景 | 期限 | 推奨する対応 |
|---|---|---|---|
| [何を決めるか] | [重要な理由] | [いつまでか] | [推奨案] |

### 次期の優先事項
1. [優先事項1]
2. [優先事項2]
3. [優先事項3]
```

## コネクターを利用できる場合

**プロジェクト管理**（`~~project tracker`）を接続している場合

- 案件の状況、完了した項目、今後の節目を自動取得します。
- 遅延などのおそれがある項目と、期限を過ぎたタスクを特定します。

**チャット**（`~~chat`）を接続している場合

- チームの最近のやり取りから、報告に含める決定事項や障害を探します。
- 完成した報告書をチャンネルに投稿することを提案します。

**カレンダー**（`~~calendar`）を接続している場合

- 報告期間中の重要な会議や決定事項を参照します。

## 使い方のコツ

1. **要点を冒頭に置く**　多忙な経営層が読む最初の3行に、重要なことをまとめます。
2. **リスクを正直に伝える**　課題を早期に共有すれば信頼が高まります。土壇場での報告は信頼を損ないます。
3. **判断しやすくする**　決めてほしいことごとに、背景と推奨案を添えます。

---

<details>
<summary>原文を開く</summary>

````text
---
name: status-report
description: Generate a status report with KPIs, risks, and action items. Use when writing a weekly or monthly update for leadership, summarizing project health with green/yellow/red status, surfacing risks and decisions that need stakeholder attention, or turning a pile of project tracker activity into a readable narrative.
argument-hint: "[weekly | monthly | quarterly] [project or team]"
---

# /status-report

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Generate a polished status report for leadership or stakeholders. See the **risk-assessment** skill for risk matrix frameworks and severity definitions.

## Usage

```
/status-report $ARGUMENTS
```

## Output

```markdown
## Status Report: [Project/Team] — [Period]
**Author:** [Name] | **Date:** [Date]

### Executive Summary
[3-4 sentence overview — what's on track, what needs attention, key wins]

### Overall Status: 🟢 On Track / 🟡 At Risk / 🔴 Off Track

### Key Metrics
| Metric | Target | Actual | Trend | Status |
|--------|--------|--------|-------|--------|
| [KPI] | [Target] | [Actual] | [up/down/flat] | 🟢/🟡/🔴 |

### Accomplishments This Period
- [Win 1]
- [Win 2]

### In Progress
| Item | Owner | Status | ETA | Notes |
|------|-------|--------|-----|-------|
| [Item] | [Person] | [Status] | [Date] | [Context] |

### Risks and Issues
| Risk/Issue | Impact | Mitigation | Owner |
|------------|--------|------------|-------|
| [Risk] | [Impact] | [What we're doing] | [Who] |

### Decisions Needed
| Decision | Context | Deadline | Recommended Action |
|----------|---------|----------|--------------------|
| [Decision] | [Why it matters] | [When] | [What I recommend] |

### Next Period Priorities
1. [Priority 1]
2. [Priority 2]
3. [Priority 3]
```

## If Connectors Available

If **~~project tracker** is connected:
- Pull project status, completed items, and upcoming milestones automatically
- Identify at-risk items and overdue tasks

If **~~chat** is connected:
- Scan recent team discussions for decisions and blockers to include
- Offer to post the finished report to a channel

If **~~calendar** is connected:
- Reference key meetings and decisions from the reporting period

## Tips

1. **Lead with the headline** — Busy leaders read the first 3 lines. Make them count.
2. **Be honest about risks** — Surfacing issues early builds trust. Surprises erode it.
3. **Make decisions easy** — For each decision needed, provide context and a recommendation.
````

</details>
