# 委託先を評価する

[総合目次](../../../README.md) ｜ [業務運用](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/operations/skills/vendor-review/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`operations/skills/vendor-review/SKILL.md`

**スキル名**　`vendor-review`

**用途**　費用分析とリスク評価をもとに取引先を評価し、推奨案をまとめます。新しい取引先の提案を審査するとき、契約の更新や切替えを判断するとき、2社を並べて比較するとき、調達承認前に総保有コスト（TCO）の内訳や交渉材料を整理するときに使います。

**引数**　取引先名または提案内容

# /vendor-review

> 見慣れない仮の表記がある場合や、接続中のツールを確認したい場合は、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

費用、リスク、実績、自社との適合性を項目別に分析して取引先を評価します。

## 使い方

```
/vendor-review $ARGUMENTS
```

## 用意する情報

- **取引先名**　どの取引先を評価しますか。
- **背景**　新規取引の評価、契約更新の判断、複数社の比較のどれですか。
- **詳細**　契約条件、価格、提案書、現在の実績データなどを用意してください。

## 評価の観点

### 費用分析（総保有コスト）

- ライセンス料を含む総保有コスト
- 導入・移行費用
- 研修・利用開始時の支援費用
- 継続的なサポートと保守
- 撤退費用（データ移行、契約終了）

### リスク評価

- 取引先の財務の安定性
- セキュリティおよび法令・規程への対応状況
- 集中リスク（1社への依存）
- 契約による拘束と解約条件
- 事業継続と災害復旧

### 実績指標

- サービス水準合意（SLA）の順守状況
- サポートの応答時間
- 稼働率と信頼性
- 機能を提供する頻度
- 顧客満足度

### 比較表

複数の取引先を比べる場合は、価格、機能、外部連携、セキュリティ、サポート、契約条件、実績の照会先を横並びにした表を作成します。

## 出力

```markdown
## 取引先評価　[取引先名]
**日付**　[日付] | **区分**　[新規・更新・比較]

### 要約
[推奨案を2〜3文で記載]

### 費用分析
| 項目 | 年間費用 | 備考 |
|---|---|---|
| ライセンス・利用契約 | $[X] | [利用者単位・定額・従量] |
| 導入 | $[X] | [初回のみ] |
| サポート・保守 | $[X] | [基本料金に含む・追加料金] |
| **初年度合計** | **$[X]** | |
| **3年間合計** | **$[X]** | |

### リスク評価
| リスク | 発生可能性 | 影響度 | 軽減策 |
|---|---|---|---|
| [リスク] | 高・中・低 | 高・中・低 | [軽減策] |

### 強み
- [強み1]
- [強み2]

### 懸念点
- [懸念1]
- [懸念2]

### 推奨案
[進める・交渉する・見送る]　[理由]

### 交渉材料
- [交渉に活用できる点1]
- [交渉に活用できる点2]
```

## コネクターを利用できる場合

**ナレッジベース**（`~~knowledge base`）を接続している場合

- 既存の取引先評価、契約書、実績の評価資料を検索します。
- 調達方針と承認が必要になる基準額を取得します。

**調達管理**（`~~procurement`）を接続している場合

- 現在の契約条件、支出履歴、更新日を取得します。
- 既存の取引先との契約に照らして価格を比較します。

## 使い方のコツ

1. **提案書をアップロードする**　取引先から受け取った文書から、価格、条件、SLAを抽出できます。
2. **複数社を比較する**　「取引先Aと取引先Bを比較して」と依頼すると、両社を並べて分析できます。
3. **現在の支出を含める**　更新時は現行の支払額が分かると、価格変更の妥当性を判断しやすくなります。

---

<details>
<summary>原文を開く</summary>

````text
---
name: vendor-review
description: Evaluate a vendor — cost analysis, risk assessment, and recommendation. Use when reviewing a new vendor proposal, deciding whether to renew or replace a contract, comparing two vendors side-by-side, or building a TCO breakdown and negotiation points before procurement sign-off.
argument-hint: "<vendor name or proposal>"
---

# /vendor-review

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Evaluate a vendor with structured analysis covering cost, risk, performance, and fit.

## Usage

```
/vendor-review $ARGUMENTS
```

## What I Need From You

- **Vendor name**: Who are you evaluating?
- **Context**: New vendor evaluation, renewal decision, or comparison?
- **Details**: Contract terms, pricing, proposal document, or current performance data

## Evaluation Framework

### Cost Analysis (Total Cost of Ownership)
- Total cost of ownership (not just license fees)
- Implementation and migration costs
- Training and onboarding costs
- Ongoing support and maintenance
- Exit costs (data migration, contract termination)

### Risk Assessment
- Vendor financial stability
- Security and compliance posture
- Concentration risk (single vendor dependency)
- Contract lock-in and exit terms
- Business continuity and disaster recovery

### Performance Metrics
- SLA compliance
- Support response times
- Uptime and reliability
- Feature delivery cadence
- Customer satisfaction

### Comparison Matrix
When comparing vendors, produce a side-by-side matrix covering: pricing, features, integrations, security, support, contract terms, and references.

## Output

```markdown
## Vendor Review: [Vendor Name]
**Date:** [Date] | **Type:** [New / Renewal / Comparison]

### Summary
[2-3 sentence recommendation]

### Cost Analysis
| Component | Annual Cost | Notes |
|-----------|-------------|-------|
| License/subscription | $[X] | [Per seat, flat, usage-based] |
| Implementation | $[X] | [One-time] |
| Support/maintenance | $[X] | [Included or add-on] |
| **Total Year 1** | **$[X]** | |
| **Total 3-Year** | **$[X]** | |

### Risk Assessment
| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| [Risk] | High/Med/Low | High/Med/Low | [Mitigation] |

### Strengths
- [Strength 1]
- [Strength 2]

### Concerns
- [Concern 1]
- [Concern 2]

### Recommendation
[Proceed / Negotiate / Pass] — [Reasoning]

### Negotiation Points
- [Leverage point 1]
- [Leverage point 2]
```

## If Connectors Available

If **~~knowledge base** is connected:
- Search for existing vendor evaluations, contracts, and performance reviews
- Pull procurement policies and approval thresholds

If **~~procurement** is connected:
- Pull current contract terms, spend history, and renewal dates
- Compare pricing against existing vendor agreements

## Tips

1. **Upload the proposal** — I can extract pricing, terms, and SLAs from vendor documents.
2. **Compare vendors** — "Compare Vendor A vs Vendor B" gets you a side-by-side analysis.
3. **Include current spend** — For renewals, knowing what you pay now helps evaluate price changes.
````

</details>
