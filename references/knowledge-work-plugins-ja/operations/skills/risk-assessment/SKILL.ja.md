# リスクを評価する

[総合目次](../../../README.md) ｜ [業務運用](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/operations/skills/risk-assessment/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`operations/skills/risk-assessment/SKILL.md`

**スキル名**　`risk-assessment`

**用途**　業務上のリスクを特定・評価し、軽減します。「どんなリスクがあるか」「リスク評価」「リスク台帳」「何がうまくいかない可能性があるか」といった言葉が出たとき、または案件、取引先、業務、意思決定に伴うリスクを利用者が評価するときに使います。

# リスク評価

業務上のリスクを体系的に特定・評価し、軽減策を計画します。

## リスク評価表

| 発生可能性 | 影響度・低 | 影響度・中 | 影響度・高 |
|---|---|---|---|
| **高** | 中 | 高 | 重大 |
| **中** | 低 | 中 | 高 |
| **低** | 低 | 低 | 中 |

## リスクの分類

- **業務運用**　処理の失敗、人員不足、システム停止。
- **財務**　予算超過、取引先の値上げ、収益への影響。
- **コンプライアンス**　法令違反、監査での指摘、社内規程違反。
- **戦略**　市場の変化、競合の脅威、技術の変化。
- **評判**　顧客への影響、世間の受け止め、提携先との関係。
- **セキュリティ**　データ侵害、アクセス制御の不備、外部の関係先や製品に起因する脆弱性。

## リスク台帳の形式

リスクごとに次の項目を記録します。

- **説明**　何が起こり得るか。
- **発生可能性**　高・中・低。
- **影響度**　高・中・低。
- **リスク水準**　重大・高・中・低。
- **軽減策**　発生可能性や影響を小さくするために行っていること。
- **責任者**　そのリスクを管理する責任を負う人。
- **状態**　未解決・軽減済み・受容済み・対応完了。

## 出力

優先順位を付けたリスク台帳を作成し、実行できる具体的な軽減策を示します。影響が大きく、自分たちで対処できるリスクを中心に扱います。

---

<details>
<summary>原文を開く</summary>

````text
---
name: risk-assessment
description: Identify, assess, and mitigate operational risks. Trigger with "what are the risks", "risk assessment", "risk register", "what could go wrong", or when the user is evaluating risks associated with a project, vendor, process, or decision.
---

# Risk Assessment

Systematically identify, assess, and plan mitigations for operational risks.

## Risk Assessment Matrix

| | Low Impact | Medium Impact | High Impact |
|---|-----------|---------------|-------------|
| **High Likelihood** | Medium | High | Critical |
| **Medium Likelihood** | Low | Medium | High |
| **Low Likelihood** | Low | Low | Medium |

## Risk Categories

- **Operational**: Process failures, staffing gaps, system outages
- **Financial**: Budget overruns, vendor cost increases, revenue impact
- **Compliance**: Regulatory violations, audit findings, policy breaches
- **Strategic**: Market changes, competitive threats, technology shifts
- **Reputational**: Customer impact, public perception, partner relationships
- **Security**: Data breaches, access control failures, third-party vulnerabilities

## Risk Register Format

For each risk, document:
- **Description**: What could happen
- **Likelihood**: High / Medium / Low
- **Impact**: High / Medium / Low
- **Risk Level**: Critical / High / Medium / Low
- **Mitigation**: What we're doing to reduce likelihood or impact
- **Owner**: Who is responsible for managing this risk
- **Status**: Open / Mitigated / Accepted / Closed

## Output

Produce a prioritized risk register with specific, actionable mitigations. Focus on risks that are controllable and material.
````

</details>
