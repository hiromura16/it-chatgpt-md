# ソフトウェア開発の案内

[総合目次](../README.md) ｜ [ソフトウェア開発](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/engineering/README.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`engineering/README.md`

# ソフトウェア開発プラグイン

Anthropicのデスクトップアプリで、エージェントが作業を進める[Cowork](https://claude.com/product/cowork)向けに設計されたソフトウェア開発プラグインです。Claude Codeでも使えます。朝会、コードレビュー、アーキテクチャの意思決定、インシデント対応、デバッグ、技術文書の作成を支援します。どの開発チームでも、まず入力した情報だけで使えます。ソース管理、プロジェクト管理、監視ツールを接続すると、さらに多くの作業を任せられます。

## インストール

```bash
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install engineering@knowledge-work-plugins
```

## コマンド

スラッシュコマンドで次の作業を明示的に呼び出せます。

| コマンド | 説明 |
|---|---|
| `/standup` | 直近のコミット、プルリクエスト（PR）、チケット、チャットを基に朝会の報告を作成します。 |
| `/review` | セキュリティ、性能、書き方、正確性の観点でコードの変更をレビューします。 |
| `/debug` | 再現、切り分け、診断、修正の順にデバッグを進めます。 |
| `/architecture` | トレードオフを分析し、アーキテクチャに関する意思決定をADR形式で記録・評価します。 |
| `/incident` | インシデントの初期判断、関係者への連絡、影響の軽減、事後検証の記録を進めます。 |
| `/deploy-checklist` | デプロイ前にテスト結果、変更内容、依存関係、切り戻し計画を点検します。 |

すべてのコマンドは**単独で**使えます。コードを貼り付ける、システムを説明する、ファイルをアップロードするなどの方法があります。MCPコネクターを使って**連携機能を追加**できます。

## スキル

Claudeは必要に応じて、次の分野の知識を自動的に使います。

| スキル | 説明 |
|---|---|
| `code-review` | バグ、セキュリティ上の問題、性能、保守性を確認します。 |
| `incident-response` | 本番インシデントを切り分けて対応を管理し、状況報告、運用手順書、事後検証に役立てます。 |
| `system-design` | 構成図、API設計、データモデリングを通してシステムやサービスを設計します。 |
| `tech-debt` | 技術的負債を洗い出して分類し、優先順位を付けて解消計画を立てます。 |
| `testing-strategy` | 単体・結合・E2Eテストのカバー範囲を設計し、テスト計画を作ります。 |
| `documentation` | README、API文書、運用手順書、新規参加者向けガイドなどの技術文書を作成・保守します。 |

## 使い方の例

### 朝会

```
/standup
```

ツールを接続していれば、直近のコミット、PR上の活動、チケットの更新を取得します。接続していない場合は、作業内容を教えてください。報告用に整えます。

### コードレビュー

```
/review https://github.com/org/repo/pull/123
```

PRのリンクを渡す、差分を貼り付ける、ファイルを指定する、のいずれかで依頼できます。セキュリティ、性能、正確性、書き方の観点ごとにレビュー結果を整理します。

### 不具合のデバッグ

```
/debug 購入手続きのページで利用者に500エラーが表示されます
```

再現、切り分け、診断、修正の順で進め、問題を体系的に考えるお手伝いをします。

### アーキテクチャの意思決定

```
/architecture サービス間の通信にはメッセージキューとAPIの直接呼び出しのどちらを使うべきですか？
```

選択肢の分析、トレードオフ、推奨案を整理したADRを作成します。

### インシデント対応

```
/incident 決済サービスが503を返しています
```

重大度の判定、連絡文の下書き、経過の時系列管理を始め、解消後に事後検証レポートを作成します。

### デプロイ前の点検

```
/deploy-checklist auth-service v2.3.0
```

対象サービスと変更内容に合わせてデプロイ用チェックリストを作成します。

## 単独利用とツール連携

どのコマンドもスキルも、外部連携なしで利用できます。

| 作業 | 単独で使う方法 | 連携で加わる機能 |
|---|---|---|
| 朝会の報告 | 作業内容を説明 | ソース管理、プロジェクト管理、チャット |
| コードレビュー | 差分やコードを貼り付け | ソース管理からPRを自動取得 |
| デバッグ | 問題を説明 | 監視ツールからログと指標を取得 |
| アーキテクチャの意思決定 | システムを説明 | ナレッジベースから過去のADRを検索 |
| インシデント対応 | 事象を説明 | 監視、インシデント管理、チャット |
| デプロイ用チェックリスト | デプロイ内容を説明 | CI/CD、ソース管理 |

## MCP連携

> 見慣れないプレースホルダーがあるときや、接続済みのツールを確認したいときは、[CONNECTORS.md](CONNECTORS.md)を参照してください。

ツールを接続すると、次の情報や機能を利用できます。

| 分類 | ツールの例 | 利用できる情報・機能 |
|---|---|---|
| **ソース管理** | GitHub、GitLab | PRの差分、コミット履歴、ブランチの状態 |
| **プロジェクト管理** | Linear、Jira、Asana | チケットの状態、スプリントのデータ、担当の割り当て |
| **監視** | Datadog、New Relic | ログ、指標、アラート、ダッシュボード |
| **インシデント管理** | PagerDuty、Opsgenie | オンコール当番表、インシデントの追跡、担当者の呼び出し |
| **チャット** | Slack、Teams | チームでの議論、朝会用チャンネル |
| **ナレッジベース** | Notion、Confluence | ADR、運用手順書、新規参加者向け資料 |

対応する連携先の全一覧は[CONNECTORS.md](CONNECTORS.md)にあります。

## 設定

自分の環境に合わせるには、`engineering/.claude/settings.local.json` にローカル設定ファイルを作成します。

```json
{
  "name": "氏名",
  "title": "ソフトウェアエンジニア",
  "team": "チーム名",
  "company": "会社名",
  "techStack": ["Python", "TypeScript", "PostgreSQL", "AWS"],
  "defaultBranch": "main",
  "deployProcess": "canary"
}
```

設定がない場合は、プラグインとの対話でこれらの情報を尋ねられます。

---

<details>
<summary>原文を開く</summary>

````text
# Engineering Plugin

A software engineering plugin primarily designed for [Cowork](https://claude.com/product/cowork), Anthropic's agentic desktop application — though it also works in Claude Code. Helps with standups, code review, architecture decisions, incident response, debugging, and technical documentation. Works with any engineering team — standalone with your input, supercharged when you connect your source control, project tracker, and monitoring tools.

## Installation

```bash
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install engineering@knowledge-work-plugins
```

## Commands

Explicit workflows you invoke with a slash command:

| Command | Description |
|---|---|
| `/standup` | Generate a standup update from your recent activity — commits, PRs, tickets, and chat |
| `/review` | Review code changes — security, performance, style, and correctness |
| `/debug` | Structured debugging session — reproduce, isolate, diagnose, and fix |
| `/architecture` | Create or evaluate architecture decisions — ADR format with trade-off analysis |
| `/incident` | Run an incident response workflow — triage, communicate, mitigate, and write postmortem |
| `/deploy-checklist` | Pre-deployment checklist — verify tests, review changes, check dependencies, confirm rollback plan |

All commands work **standalone** (paste code, describe your system, upload files) and get **supercharged** with MCP connectors.

## Skills

Domain knowledge Claude uses automatically when relevant:

| Skill | Description |
|---|---|
| `code-review` | Review code for bugs, security issues, performance, and maintainability |
| `incident-response` | Triage and manage production incidents — status updates, runbooks, postmortems |
| `system-design` | Design systems and services — architecture diagrams, API design, data modeling |
| `tech-debt` | Identify, categorize, and prioritize technical debt — build a remediation plan |
| `testing-strategy` | Design test strategies — unit, integration, e2e coverage, test plan creation |
| `documentation` | Write and maintain technical documentation — READMEs, API docs, runbooks, onboarding guides |

## Example Workflows

### Morning Standup

```
/standup
```

If your tools are connected, I'll pull your recent commits, PR activity, and ticket updates. Otherwise, tell me what you worked on and I'll format it.

### Code Review

```
/review https://github.com/org/repo/pull/123
```

Share a PR link, paste a diff, or point to files. Get a structured review covering security, performance, correctness, and style.

### Debugging an Issue

```
/debug Users are getting 500 errors on the checkout page
```

Walk through a structured debugging process: reproduce, isolate, diagnose, fix. I'll help you think through it systematically.

### Architecture Decision

```
/architecture Should we use a message queue or direct API calls between services?
```

Get a structured ADR with options analysis, trade-offs, and a recommendation.

### Incident Response

```
/incident The payments service is returning 503s
```

Start an incident workflow: triage severity, draft communications, track timeline, and generate a postmortem when resolved.

### Pre-Deploy Check

```
/deploy-checklist auth-service v2.3.0
```

Get a customized deployment checklist based on your service and what's changing.

## Standalone + Supercharged

Every command and skill works without any integrations:

| What You Can Do | Standalone | Supercharged With |
|-----------------|------------|-------------------|
| Standup updates | Describe your work | Source control, Project tracker, Chat |
| Code review | Paste diff or code | Source control (pull PRs automatically) |
| Debug sessions | Describe the problem | Monitoring (pull logs and metrics) |
| Architecture decisions | Describe the system | Knowledge base (find prior ADRs) |
| Incident response | Describe the incident | Monitoring, Incident management, Chat |
| Deploy checklists | Describe the deploy | CI/CD, Source control |

## MCP Integrations

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](CONNECTORS.md).

Connect your tools for a richer experience:

| Category | Examples | What It Enables |
|---|---|---|
| **Source control** | GitHub, GitLab | PR diffs, commit history, branch status |
| **Project tracker** | Linear, Jira, Asana | Ticket status, sprint data, assignments |
| **Monitoring** | Datadog, New Relic | Logs, metrics, alerts, dashboards |
| **Incident management** | PagerDuty, Opsgenie | On-call schedules, incident tracking, paging |
| **Chat** | Slack, Teams | Team discussions, standup channels |
| **Knowledge base** | Notion, Confluence | ADRs, runbooks, onboarding docs |

See [CONNECTORS.md](CONNECTORS.md) for the full list of supported integrations.

## Settings

Create a local settings file at `engineering/.claude/settings.local.json` to personalize:

```json
{
  "name": "Your Name",
  "title": "Software Engineer",
  "team": "Your Team",
  "company": "Your Company",
  "techStack": ["Python", "TypeScript", "PostgreSQL", "AWS"],
  "defaultBranch": "main",
  "deployProcess": "canary"
}
```

The plugin will ask you for this information interactively if it's not configured.
````

</details>
