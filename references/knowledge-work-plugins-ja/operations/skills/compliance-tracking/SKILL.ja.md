# 規程への対応状況を追う

[総合目次](../../../README.md) ｜ [業務運用](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/operations/skills/compliance-tracking/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`operations/skills/compliance-tracking/SKILL.md`

**スキル名**　`compliance-tracking`

**用途**　順守すべき要件と監査の準備状況を管理します。「コンプライアンス」「監査準備」「SOC 2」「ISO 27001」「GDPR」「規制要件」といった言葉が出たとき、または順守に関わる活動の追跡、準備、文書化の支援を求められたときに使います。

# コンプライアンス対応の追跡

順守すべき要件の管理と監査準備を支援し、規制に対応できる状態を維持します。

## 主な規格と法令

| 規格・法令 | 対象 | 主な要件 |
|---|---|---|
| SOC 2 | サービス提供組織 | セキュリティ、可用性、処理のインテグリティ、機密保持、プライバシー |
| ISO 27001 | 情報セキュリティ | リスク評価、セキュリティ管理策、継続的な改善 |
| GDPR | データ保護（EU） | 同意、データ主体の権利、侵害の通知、データ保護責任者（DPO） |
| HIPAA | 医療情報（米国） | 保護対象保健情報（PHI）の保護、アクセス制御、監査証跡 |
| PCI DSS | 決済カードデータ | 暗号化、アクセス制御、脆弱性管理 |

## 対応状況を追うための項目

### 管理策の一覧

- 管理策を規格・法令の要件と対応付ける。
- 管理策ごとに責任者と証拠を記録する。
- 管理策の有効性を継続的に確認する。

### 監査日程

- 今後の監査日と期限
- 証拠収集の日程
- 是正期限

### 証拠の管理

- 各管理策で必要な証拠
- 証拠の保管場所
- 最後に証拠を収集した日

### 要件との差の分析

- 要件と現状の比較
- 優先順位を付けた是正計画
- 要件を満たすまでの日程

## 出力

順守状況を示すダッシュボード、要件との差の分析、監査準備チェックリスト、証拠収集計画を作成します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: compliance-tracking
description: Track compliance requirements and audit readiness. Trigger with "compliance", "audit prep", "SOC 2", "ISO 27001", "GDPR", "regulatory requirement", or when the user needs help tracking, preparing for, or documenting compliance activities.
---

# Compliance Tracking

Help track compliance requirements, prepare for audits, and maintain regulatory readiness.

## Common Frameworks

| Framework | Focus | Key Requirements |
|-----------|-------|-----------------|
| SOC 2 | Service organizations | Security, availability, processing integrity, confidentiality, privacy |
| ISO 27001 | Information security | Risk assessment, security controls, continuous improvement |
| GDPR | Data privacy (EU) | Consent, data rights, breach notification, DPO |
| HIPAA | Healthcare data (US) | PHI protection, access controls, audit trails |
| PCI DSS | Payment card data | Encryption, access control, vulnerability management |

## Compliance Tracking Components

### Control Inventory
- Map controls to framework requirements
- Document control owners and evidence
- Track control effectiveness

### Audit Calendar
- Upcoming audit dates and deadlines
- Evidence collection timelines
- Remediation deadlines

### Evidence Management
- What evidence is needed for each control
- Where evidence is stored
- When evidence was last collected

### Gap Analysis
- Requirements vs. current state
- Prioritized remediation plan
- Timeline to compliance

## Output

Produce compliance status dashboards, gap analyses, audit prep checklists, and evidence collection plans.
````

</details>
