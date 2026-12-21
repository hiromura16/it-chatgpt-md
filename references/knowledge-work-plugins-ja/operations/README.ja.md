# 業務運用の案内

[総合目次](../README.md) ｜ [業務運用](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/operations/README.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`operations/README.md`

# 業務運用プラグイン

AnthropicのAIエージェントを使うデスクトップアプリ[Cowork](https://claude.com/product/cowork)を主な利用環境として設計した、業務運用のためのプラグインです。Claude Codeでも利用できます。取引先の管理、業務手順の文書化、変更管理、処理能力の計画、法令・規程への対応状況の把握、要員や予算の計画を支援します。どの運用チームでも、手元の情報を入力すれば単独で利用できます。ITサービス管理（ITSM）やプロジェクト管理などのツールを接続すると、さらに多くの業務に活用できます。

## インストール

```bash
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install operations@knowledge-work-plugins
```

## コマンド

以下の作業は、スラッシュコマンドを入力して明示的に呼び出します。

| コマンド | 説明 |
|---|---|
| `/vendor-review` | 取引先を評価し、費用分析、リスク評価、契約の要約、更新の推奨案をまとめる |
| `/process-doc` | 業務の流れを文書化し、フローチャート、役割分担表（RACI）、標準作業手順書（SOP）、運用手順書を作る |
| `/change-request` | 影響分析、切戻し計画、承認経路を含む変更申請を作る |
| `/capacity-plan` | 業務負荷を分析し、必要人数の試算と稼働率の予測から要員計画を作る |
| `/status-report` | プロジェクトの進捗、重要業績評価指標（KPI）、リスク、対応事項を経営層向けにまとめる |
| `/runbook` | 繰り返し行う業務について、一つずつ手順を記した運用手順書を作成・更新する |

どのコマンドも背景や詳細を入力すれば**単独で利用**できます。MCPコネクターを使えば**連携先の情報も活用**できます。

## スキル

関連する作業でClaudeが自動的に活用する専門知識です。

| スキル | 説明 |
|---|---|
| `vendor-management` | 契約、実績、リスクの観点から取引先を評価・比較し、取引関係を管理する |
| `process-optimization` | 業務を分析して、処理が滞る箇所を特定し、無駄を減らして作業の流れを改善する |
| `change-management` | 周知、教育、定着までを含めて組織や技術の変更を計画・実施する |
| `risk-assessment` | リスク台帳、影響分析、管理策を使って業務上のリスクを特定・評価し、軽減する |
| `compliance-tracking` | 監査、認証、規制上の期限、方針の順守など、守るべき要件への対応状況を追跡する |
| `resource-planning` | 処理能力、稼働率、今後の見通し、予算を踏まえて資源配分を計画し、最適化する |

## 活用例

### 取引先を評価する

```
/vendor-review
```

取引先名と契約の詳細を入力するか、提案書をアップロードします。費用分析、注意すべきリスク、推奨案を項目別に整理した評価結果が得られます。

### 業務手順を文書化する

```
/process-doc 従業員の退職手続き
```

業務の概要や実際の流れを順番に説明してください。フローチャート、RACI表、各作業の手順をそろえた標準作業手順書を作成します。

### 変更申請を提出する

```
/change-request
```

変更内容を説明してください。影響分析、リスク評価、切戻し計画、周知文のひな形をそろえ、承認に回せる形でまとめます。

### 要員の余力を見積もる

```
/capacity-plan
```

チームのデータをアップロードするか、利用可能な人員などを説明してください。稼働率を分析し、負荷が集中する箇所を特定して、必要人数を提案します。

### 経営層に状況を報告する

```
/status-report
```

接続したツールから最新情報を取得します。接続がない場合は入力をお願いします。KPI、リスク、次の対応を盛り込み、読みやすい報告書に仕上げます。

### 運用手順書を作る

```
/runbook 月次決算の手順
```

作業の流れを一度説明してください。チェックリスト、問題が起きたときの対処、上位担当への連絡経路を含む、繰り返し使える運用手順書にまとめます。

## 単独利用とツール連携

すべてのコマンドとスキルは、外部ツールとの連携がなくても利用できます。

| できること | 単独で使う場合 | 連携すると役立つツール |
|---|---|---|
| 取引先の評価 | 詳細を入力し、提案書をアップロードする | 調達管理、ナレッジベース |
| 業務の文書化 | 作業の流れを説明する | ナレッジベース（既存文書） |
| 変更申請 | 変更内容を説明する | ITSM、プロジェクト管理 |
| 要員計画 | データをアップロードし、チーム構成を説明する | プロジェクト管理（業務負荷データ） |
| 状況報告 | 最新情報を手入力する | プロジェクト管理、チャット、カレンダー |
| 運用手順書 | 作業を順番に説明する | ナレッジベース、ITSM |

## MCP連携

> 見慣れない仮の表記がある場合や、接続中のツールを確認したい場合は、[CONNECTORS.md](CONNECTORS.md)を参照してください。

利用中のツールを接続すると、次のように活用できます。

| 分類 | 例 | できること |
|---|---|---|
| **ITSM** | ServiceNow、Zendesk | チケット管理、変更申請、インシデント追跡 |
| **プロジェクト管理** | Asana、Jira、monday.com | 進捗の把握、要員配置、タスクの追跡 |
| **ナレッジベース** | Notion、Confluence | 業務文書、運用手順書、方針の管理 |
| **チャット** | Slack、Teams | チーム内の調整、承認、進捗共有 |
| **カレンダー** | Google カレンダー、Microsoft 365 | 会議の日程調整、期限の追跡 |
| **メール** | Gmail、Microsoft 365 | 取引先との連絡、承認 |

対応する連携先の一覧は[CONNECTORS.md](CONNECTORS.md)を参照してください。

## 設定

利用環境に合わせるには、`operations/.claude/settings.local.json` にローカル設定ファイルを作成します。

```json
{
  "company": "会社名",
  "team": "業務運用チーム",
  "reportingCadence": "weekly",
  "approvalChain": ["課長", "部長", "担当役員"],
  "complianceFrameworks": ["SOC 2", "ISO 27001"],
  "fiscalYearStart": "January"
}
```

この例では、報告は毎週、会計年度の開始は1月です。設定がない場合は、プラグインが対話形式でこれらの情報を尋ねます。

---

<details>
<summary>原文を開く</summary>

````text
# Operations Plugin

A business operations plugin primarily designed for [Cowork](https://claude.com/product/cowork), Anthropic's agentic desktop application — though it also works in Claude Code. Helps with vendor management, process documentation, change management, capacity planning, compliance tracking, and resource planning. Works with any ops team — standalone with your input, supercharged when you connect your ITSM, project tracker, and other tools.

## Installation

```bash
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install operations@knowledge-work-plugins
```

## Commands

Explicit workflows you invoke with a slash command:

| Command | Description |
|---|---|
| `/vendor-review` | Evaluate a vendor — cost analysis, risk assessment, contract summary, and renewal recommendation |
| `/process-doc` | Document a business process — flowcharts, RACI matrices, SOPs, and runbooks |
| `/change-request` | Create a change management request — impact analysis, rollback plan, approval routing |
| `/capacity-plan` | Plan resource capacity — workload analysis, headcount modeling, utilization forecasting |
| `/status-report` | Generate a status report — project updates, KPIs, risks, and action items for leadership |
| `/runbook` | Create or update an operational runbook — step-by-step procedures for recurring tasks |

All commands work **standalone** (provide context and details) and get **supercharged** with MCP connectors.

## Skills

Domain knowledge Claude uses automatically when relevant:

| Skill | Description |
|---|---|
| `vendor-management` | Evaluate, compare, and manage vendor relationships — contracts, performance, risk |
| `process-optimization` | Analyze and improve business processes — identify bottlenecks, reduce waste, streamline workflows |
| `change-management` | Plan and execute organizational or technical changes — communication, training, adoption |
| `risk-assessment` | Identify, assess, and mitigate operational risks — risk registers, impact analysis, controls |
| `compliance-tracking` | Track compliance requirements — audits, certifications, regulatory deadlines, policy adherence |
| `resource-planning` | Plan and optimize resource allocation — capacity, utilization, forecasting, budget |

## Example Workflows

### Evaluating a Vendor

```
/vendor-review
```

Provide the vendor name, contract details, or upload a proposal. Get a structured evaluation with cost analysis, risk flags, and a recommendation.

### Documenting a Process

```
/process-doc employee offboarding
```

Describe the process or walk me through it. Get a complete SOP with flowchart, RACI matrix, and step-by-step procedures.

### Submitting a Change Request

```
/change-request
```

Describe the change. Get an impact analysis, risk assessment, rollback plan, and communication template ready for approval.

### Planning Capacity

```
/capacity-plan
```

Upload team data or describe your resources. Get utilization analysis, bottleneck identification, and headcount recommendations.

### Leadership Status Report

```
/status-report
```

I'll pull updates from your connected tools (or ask you for input) and generate a polished status report with KPIs, risks, and next steps.

### Creating a Runbook

```
/runbook monthly close process
```

Walk me through the process once. I'll document it as a repeatable runbook with checklists, troubleshooting, and escalation paths.

## Standalone + Supercharged

Every command and skill works without any integrations:

| What You Can Do | Standalone | Supercharged With |
|-----------------|------------|-------------------|
| Vendor reviews | Provide details, upload proposals | Procurement, Knowledge base |
| Process documentation | Describe the process | Knowledge base (existing docs) |
| Change requests | Describe the change | ITSM, Project tracker |
| Capacity planning | Upload data, describe team | Project tracker (workload data) |
| Status reports | Provide updates manually | Project tracker, Chat, Calendar |
| Runbooks | Walk through the process | Knowledge base, ITSM |

## MCP Integrations

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](CONNECTORS.md).

Connect your tools for a richer experience:

| Category | Examples | What It Enables |
|---|---|---|
| **ITSM** | ServiceNow, Zendesk | Ticket management, change requests, incident tracking |
| **Project tracker** | Asana, Jira, monday.com | Project status, resource allocation, task tracking |
| **Knowledge base** | Notion, Confluence | Process docs, runbooks, policies |
| **Chat** | Slack, Teams | Team coordination, approvals, status updates |
| **Calendar** | Google Calendar, Microsoft 365 | Meeting scheduling, deadline tracking |
| **Email** | Gmail, Microsoft 365 | Vendor communications, approvals |

See [CONNECTORS.md](CONNECTORS.md) for the full list of supported integrations.

## Settings

Create a local settings file at `operations/.claude/settings.local.json` to personalize:

```json
{
  "company": "Your Company",
  "team": "Operations",
  "reportingCadence": "weekly",
  "approvalChain": ["Manager", "Director", "VP"],
  "complianceFrameworks": ["SOC 2", "ISO 27001"],
  "fiscalYearStart": "January"
}
```

The plugin will ask you for this information interactively if it's not configured.
````

</details>
