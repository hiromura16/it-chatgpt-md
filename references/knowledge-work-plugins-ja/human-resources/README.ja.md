# 人事・採用の案内

[総合目次](../README.md) ｜ [人事・採用](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/human-resources/README.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`human-resources/README.md`

# 人事プラグイン

Anthropicのエージェント機能を備えたデスクトップアプリ[Cowork](https://claude.com/product/cowork)向けに設計された人事業務支援プラグインです。Claude Codeでも使えます。採用、入社時の受け入れ、人事評価、社内規程の案内、報酬分析を支援します。どのような人事チームでも、入力した情報だけで使い始められます。人事情報システム（HRIS）、採用管理システム（ATS）などと連携すると、利用できる機能が広がります。

## インストール

```bash
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install human-resources@knowledge-work-plugins
```

## コマンド

スラッシュコマンドで作業を指定して呼び出します。

| コマンド | 機能 |
|---|---|
| `/draft-offer` | 報酬の詳細、入社日、雇用条件を含む採用条件通知書の案を作ります。 |
| `/onboarding` | 新入社員の受け入れチェックリストと最初の1週間の予定を作ります。 |
| `/performance-review` | 自己評価用の質問、上司用の様式、評価のすり合わせの準備など、人事評価の進め方を整理します。 |
| `/policy-lookup` | 有給休暇、福利厚生、経費、出張、リモート勤務に関する社内規程を検索し、説明します。 |
| `/comp-analysis` | 市場水準との比較、報酬レンジ内の位置、追加の株式報酬の試算など、報酬データを分析します。 |
| `/people-report` | 人員数、離職、多様性、組織の健全性に関する報告書を作ります。 |

すべてのコマンドは、背景と詳細を入力することで**単独で使えます**。MCPコネクターで**機能を拡張できます**。

## スキル

Claudeは依頼内容に応じて、次の専門知識を自動的に活用します。

| スキル | 機能 |
|---|---|
| `recruiting-pipeline` | 候補者の発掘、選考、面接、採用条件の提示まで、採用の各段階を追跡・管理します。 |
| `employee-handbook` | 社内規程、福利厚生、手続きに関する質問に答えます。 |
| `compensation-benchmarking` | 基本給、株式報酬、総報酬を市場データと比較します。 |
| `org-planning` | 人員計画、組織設計、チーム構成の最適化を支援します。 |
| `people-analytics` | 離職の傾向、従業員の意欲や関与を示す兆候、多様性の指標など、人材データを分析します。 |
| `interview-prep` | 職務能力に基づく質問、採点表、面接後の振り返り様式を含む構造化面接の計画を立てます。 |

## 作業例

### 採用条件通知書の案を作る

```
/draft-offer
```

職種、等級、勤務地、報酬の詳細を伝えます。雇用条件、株式報酬の内訳、福利厚生の概要を網羅した通知書案が得られます。

### 新入社員を迎える

```
/onboarding
```

新入社員の氏名、職種、配属先、入社日を入力します。受け入れに必要な確認事項をまとめたチェックリスト、初週の予定表、利用権限が必要なツールの一覧、サポート役を割り当てるための様式が得られます。

### 人事評価を準備する

```
/performance-review
```

自己評価、上司による評価、評価のすり合わせに使う様式が得られます。具体的で次の行動につながり、公平性も備えたフィードバックを組み立てるのに役立ちます。

### 福利厚生の内容を把握する

普段どおりの言葉で質問します。

```
育児休業について、うちの会社ではどう定められていますか？
```

`employee-handbook`スキルが自動的に起動し、接続されたナレッジベースから回答を探します。

### 報酬を市場水準と比較する

```
/comp-analysis
```

報酬データをアップロードするか、報酬レンジを説明します。市場との比較、報酬レンジ内での位置の分析、調整案が得られます。

## 単独で使う場合と連携して使う場合

すべてのコマンドとスキルは、外部ツールを接続せずに使えます。

| 作業 | 単独での使い方 | 連携でできること |
|-----------------|------------|-------------------|
| 採用条件通知書の作成 | 詳細を手入力する | HRISやATSから自動入力 |
| 受け入れチェックリスト | 手順を説明する | HRISやナレッジベースから様式を取得 |
| 人事評価 | 手入力する | HRISで評価履歴を参照 |
| 規程検索 | 社員向けハンドブックの内容を貼る | ナレッジベースを検索 |
| 報酬分析 | CSVのアップロード、報酬レンジの説明 | 報酬データ用MCPを利用 |
| 人事報告 | データをアップロードする | HRISから最新のデータを取得 |

## MCP連携

> 見慣れない仮の記号がある場合や、接続済みツールを確認する場合は、[CONNECTORS.md](CONNECTORS.md)を参照してください。

次のツールと接続すると、より多くの情報を活用できます。

| 分類 | 例 | 利用できる機能・情報 |
|---|---|---|
| **人事情報システム（HRIS）** | Workday、BambooHR、Rippling | 従業員情報、組織構成、有給休暇の残日数 |
| **採用管理システム（ATS）** | Greenhouse、Lever、Ashby | 候補者の選考状況、面接日程、採用条件提示後の状況 |
| **報酬** | Pave、Radford | 市場の基準値、報酬レンジのデータ |
| **チャット** | Slack、Teams | チームへの周知、候補者との調整 |
| **カレンダー** | Google Calendar、Microsoft 365 | 面接日程の調整、受け入れ予定表 |
| **メール** | Gmail、Microsoft 365 | 採用条件通知書、候補者との連絡 |

対応する連携先の一覧は[CONNECTORS.md](CONNECTORS.md)を参照してください。

## 設定

利用環境に合わせるには、`settings.local.json`ファイルを作成します。

- **Cowork**　フォルダー選択画面でCoworkと共有したフォルダーのいずれかに保存します。プラグインが自動で見つけます。
- **Claude Code**　`human-resources/.claude/settings.local.json`に保存します。

```json
{
  "company": "会社名",
  "headquarters": "市区町村、都道府県・州",
  "employeeCount": 500,
  "benefits": {
    "healthInsurance": "保険者名",
    "pto": "上限なし、またはX日",
    "parentalLeave": "X週間"
  },
  "compensation": {
    "currency": "USD",
    "equityType": "RSU（譲渡制限付株式ユニット）またはストックオプション",
    "vestingSchedule": "4年間、最初の1年経過時から権利確定"
  }
}
```

設定していない項目は、プラグインが対話の中で質問します。

---

<details>
<summary>原文を開く</summary>

````text
# HR Plugin

A people operations plugin primarily designed for [Cowork](https://claude.com/product/cowork), Anthropic's agentic desktop application — though it also works in Claude Code. Helps with recruiting, onboarding, performance management, policy guidance, and compensation analysis. Works with any HR team — standalone with your input, supercharged when you connect your HRIS, ATS, and other tools.

## Installation

```bash
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install human-resources@knowledge-work-plugins
```

## Commands

Explicit workflows you invoke with a slash command:

| Command | Description |
|---|---|
| `/draft-offer` | Draft an offer letter with compensation details, start date, and terms |
| `/onboarding` | Generate an onboarding checklist and first-week plan for a new hire |
| `/performance-review` | Structure a performance review — self-assessment prompts, manager template, calibration prep |
| `/policy-lookup` | Find and explain company policies — PTO, benefits, expense, travel, remote work |
| `/comp-analysis` | Analyze compensation data — benchmarking, band placement, equity refresh modeling |
| `/people-report` | Generate headcount, attrition, diversity, or org health reports |

All commands work **standalone** (provide context and details) and get **supercharged** with MCP connectors.

## Skills

Domain knowledge Claude uses automatically when relevant:

| Skill | Description |
|---|---|
| `recruiting-pipeline` | Track and manage recruiting pipeline — source, screen, interview, offer stages |
| `employee-handbook` | Answer questions about company policies, benefits, and procedures |
| `compensation-benchmarking` | Benchmark compensation against market data — base, equity, total comp |
| `org-planning` | Headcount planning, org design, and team structure optimization |
| `people-analytics` | Analyze workforce data — attrition trends, engagement signals, diversity metrics |
| `interview-prep` | Create structured interview plans — competency-based questions, scorecards, debrief templates |

## Example Workflows

### Drafting an Offer

```
/draft-offer
```

Tell me the role, level, location, and comp details. Get a complete offer letter draft with terms, equity breakdown, and benefits summary.

### Onboarding a New Hire

```
/onboarding
```

Provide the new hire's name, role, team, and start date. Get a comprehensive onboarding checklist, first-week calendar, tool access list, and buddy assignment template.

### Preparing for Performance Reviews

```
/performance-review
```

Get templates for self-assessments, manager reviews, and calibration. I'll help structure feedback that's specific, actionable, and fair.

### Understanding Benefits

Just ask naturally:
```
What's our parental leave policy?
```

The `employee-handbook` skill triggers automatically and searches your connected knowledge base for the answer.

### Compensation Benchmarking

```
/comp-analysis
```

Upload comp data or describe your bands. Get market comparisons, band placement analysis, and recommendations for adjustments.

## Standalone + Supercharged

Every command and skill works without any integrations:

| What You Can Do | Standalone | Supercharged With |
|-----------------|------------|-------------------|
| Draft offers | Provide details manually | HRIS, ATS for auto-fill |
| Onboarding checklists | Describe your process | HRIS, Knowledge base for templates |
| Performance reviews | Manual input | HRIS for review history |
| Policy lookup | Paste handbook content | Knowledge base |
| Comp analysis | Upload CSV, describe bands | Compensation data MCP |
| People reports | Upload data | HRIS for live data |

## MCP Integrations

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](CONNECTORS.md).

Connect your tools for a richer experience:

| Category | Examples | What It Enables |
|---|---|---|
| **HRIS** | Workday, BambooHR, Rippling | Employee data, org structure, PTO balances |
| **ATS** | Greenhouse, Lever, Ashby | Candidate pipeline, interview schedules, offer tracking |
| **Compensation** | Pave, Radford | Market benchmarks, comp band data |
| **Chat** | Slack, Teams | Team announcements, candidate coordination |
| **Calendar** | Google Calendar, Microsoft 365 | Interview scheduling, onboarding calendar |
| **Email** | Gmail, Microsoft 365 | Offer letters, candidate communications |

See [CONNECTORS.md](CONNECTORS.md) for the full list of supported integrations.

## Settings

Create a `settings.local.json` file to personalize:

- **Cowork**: Save it in any folder you've shared with Cowork (via the folder picker). The plugin finds it automatically.
- **Claude Code**: Save it at `human-resources/.claude/settings.local.json`.

```json
{
  "company": "Your Company",
  "headquarters": "City, State",
  "employeeCount": 500,
  "benefits": {
    "healthInsurance": "Provider Name",
    "pto": "Unlimited / X days",
    "parentalLeave": "X weeks"
  },
  "compensation": {
    "currency": "USD",
    "equityType": "RSU / Options",
    "vestingSchedule": "4 years, 1 year cliff"
  }
}
```

The plugin will ask you for this information interactively if it's not configured.
````

</details>
