# 変更を申請する

[総合目次](../../../README.md) ｜ [業務運用](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/operations/skills/change-request/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`operations/skills/change-request/SKILL.md`

**スキル名**　`change-request`

**用途**　影響分析と切戻し計画を含む変更申請を作ります。承認が必要なシステムや業務の変更を提案するとき、変更諮問委員会（CAB）の審査に向けて記録を準備するとき、展開前にリスクと切戻し手順を記録するとき、展開時の関係者への周知を計画するときに使います。

**引数**　変更内容

# /change-request

> 見慣れない仮の表記がある場合や、接続中のツールを確認したい場合は、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

影響分析、リスク評価、切戻し計画を含む変更申請を項目別にまとめます。

## 使い方

```
/change-request $ARGUMENTS
```

## 変更管理の進め方

申請書は、評価・計画・実施・定着の4段階に沿って作成します。

### 1. 評価

- 何が変わるか。
- 誰に影響するか。
- 変更の規模はどの程度か（小・中・大）。
- どのような反発が予想されるか。

### 2. 計画

- 周知計画（誰に、何を、いつ、どのように伝えるか）
- 教育計画（必要なスキルと教え方）
- 支援計画（ヘルプデスク、推進担当、よくある質問）
- 節目ごとの目標を記した日程表

### 3. 実施

- 変更を発表し、その理由を説明する。
- 教育と支援を行う。
- 新しい方法の利用状況を確認する。
- 反発や懸念に対応する。

### 4. 定着

- 普及度と効果を測る。
- 新しいやり方の継続を後押しする。
- 残った課題に対応する。
- 得られた教訓を記録する。

## 周知の原則

- **何を変えるか**に先立ち、**なぜ変えるか**を説明する。
- 早めに、繰り返し伝える。
- 複数の連絡手段を使う。
- 得られるものに加え、失われるものにも触れる。
- 質問や懸念を伝える方法を明確にする。

## 出力

```markdown
## 変更申請　[件名]
**申請者**　[氏名] | **日付**　[日付] | **優先度**　[最優先・高・中・低]
**状態**　草案 | 承認待ち | 承認済み | 実施中 | 完了

### 変更内容
[何を、なぜ変更するか]

### 業務上の必要性
[費用削減、法令順守、効率化、リスク低減などの観点で必要性を説明]

### 影響分析
| 領域 | 影響度 | 詳細 |
|---|---|---|
| 利用者 | [高・中・低・なし] | [誰にどのような影響があるか] |
| システム | [高・中・低・なし] | [影響を受けるシステム] |
| 業務手順 | [高・中・低・なし] | [変更が生じる業務の流れ] |
| 費用 | [高・中・低・なし] | [予算への影響] |

### リスク評価
| リスク | 発生可能性 | 影響度 | 軽減策 |
|---|---|---|---|
| [リスク] | [高・中・低] | [高・中・低] | [軽減する方法] |

### 実施計画
| 工程 | 担当者 | 日程 | 依存関係 |
|---|---|---|---|
| [工程] | [担当者] | [日付] | [前提となる作業] |

### 周知計画
| 対象者 | 伝える内容 | 手段 | 時期 |
|---|---|---|---|
| [誰に] | [何を] | [どのように] | [いつ] |

### 切戻し計画
[必要な場合に変更を元に戻すための手順]
- 判断条件　[いつ切り戻すか]
- 手順　[どのように元に戻すか]
- 検証　[正常に戻ったことを確かめる方法]

### 必要な承認
| 承認者 | 役割 | 状態 |
|---|---|---|
| [氏名] | [役割] | 承認待ち |
```

## コネクターを利用できる場合

**ITサービス管理**（`~~ITSM`）を接続している場合

- 変更申請チケットを自動作成します。
- 変更諮問委員会の日程と承認の流れを取得します。

**プロジェクト管理**（`~~project tracker`）を接続している場合

- 関連する実施タスクとその依存関係をひも付けます。
- 計画した節目に照らして変更の進捗を追跡します。

**チャット**（`~~chat`）を接続している場合

- 周知計画に沿って関係者向けの通知文を下書きします。
- 変更に関する最新情報を関係チームのチャンネルに投稿します。

## 使い方のコツ

1. **影響を具体的に示す**　「全員」だけでは範囲を判断できません。「請求業務チームの利用者200人」のように書きます。
2. **必ず切戻し計画を作る**　成功を確信していても、失敗した場合の備えを用意します。
3. **早めに伝える**　突然の変更は反発を招きます。前もって内容を見せると賛同を得やすくなります。

---

<details>
<summary>原文を開く</summary>

````text
---
name: change-request
description: Create a change management request with impact analysis and rollback plan. Use when proposing a system or process change that needs approval, preparing a change record for CAB review, documenting risk and rollback steps before a deployment, or planning stakeholder communications for a rollout.
argument-hint: "<change description>"
---

# /change-request

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Create a structured change request with impact analysis, risk assessment, and rollback plan.

## Usage

```
/change-request $ARGUMENTS
```

## Change Management Framework

Apply the assess-plan-execute-sustain framework when building the request:

### 1. Assess
- What is changing?
- Who is affected?
- How significant is the change? (Low / Medium / High)
- What resistance should we expect?

### 2. Plan
- Communication plan (who, what, when, how)
- Training plan (what skills are needed, how to deliver)
- Support plan (help desk, champions, FAQs)
- Timeline with milestones

### 3. Execute
- Announce and explain the "why"
- Train and support
- Monitor adoption
- Address resistance

### 4. Sustain
- Measure adoption and effectiveness
- Reinforce new behaviors
- Address lingering issues
- Document lessons learned

## Communication Principles

- Explain the **why** before the **what**
- Communicate early and often
- Use multiple channels
- Acknowledge what's being lost, not just what's being gained
- Provide a clear path for questions and concerns

## Output

```markdown
## Change Request: [Title]
**Requester:** [Name] | **Date:** [Date] | **Priority:** [Critical/High/Medium/Low]
**Status:** Draft | Pending Approval | Approved | In Progress | Complete

### Description
[What is changing and why]

### Business Justification
[Why this change is needed — cost savings, compliance, efficiency, risk reduction]

### Impact Analysis
| Area | Impact | Details |
|------|--------|---------|
| Users | [High/Med/Low/None] | [Who is affected and how] |
| Systems | [High/Med/Low/None] | [What systems are affected] |
| Processes | [High/Med/Low/None] | [What workflows change] |
| Cost | [High/Med/Low/None] | [Budget impact] |

### Risk Assessment
| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| [Risk] | [H/M/L] | [H/M/L] | [How to mitigate] |

### Implementation Plan
| Step | Owner | Timeline | Dependencies |
|------|-------|----------|--------------|
| [Step] | [Person] | [Date] | [What it depends on] |

### Communication Plan
| Audience | Message | Channel | Timing |
|----------|---------|---------|--------|
| [Who] | [What to tell them] | [How] | [When] |

### Rollback Plan
[Step-by-step plan to reverse the change if needed]
- Trigger: [When to roll back]
- Steps: [How to roll back]
- Verification: [How to confirm rollback worked]

### Approvals Required
| Approver | Role | Status |
|----------|------|--------|
| [Name] | [Role] | Pending |
```

## If Connectors Available

If **~~ITSM** is connected:
- Create the change request ticket automatically
- Pull change advisory board schedule and approval workflows

If **~~project tracker** is connected:
- Link to related implementation tasks and dependencies
- Track change progress against milestones

If **~~chat** is connected:
- Draft stakeholder notifications for the communication plan
- Post change updates to the relevant team channels

## Tips

1. **Be specific about impact** — "Everyone" is not an impact assessment. "200 users in the billing team" is.
2. **Always have a rollback plan** — Even if you're confident, plan for failure.
3. **Communicate early** — Surprises create resistance. Previews create buy-in.
````

</details>
