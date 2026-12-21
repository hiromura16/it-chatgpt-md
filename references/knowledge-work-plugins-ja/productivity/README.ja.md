# 日々の仕事の整理の案内

[総合目次](../README.md) ｜ [日々の仕事の整理](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/productivity/README.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`productivity/README.md`

# 仕事の整理プラグイン

Anthropicのデスクトップ型AIエージェントアプリ [Cowork](https://claude.com/product/cowork) を主な利用環境として開発され、Claude Codeでも動作します。タスク管理、職場の情報を覚える仕組み、視覚的なダッシュボードを備えています。Claudeが関係者、プロジェクト、用語を学び、同僚のように仕事を進められます。

## インストール

```
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install productivity@knowledge-work-plugins
```

## できること

Claudeが仕事の背景を継続的に把握できるようになります。

- **タスク管理**　ClaudeがMarkdownのタスク一覧（`TASKS.md`）を読み書きし、その内容に沿って作業します。普段の言葉でタスクを追加すれば、Claudeが進捗を追い、更新されていない項目を整理して、外部ツールと同期します。
- **職場の情報を記憶**　二層の記憶の仕組みで略語、関係者、プロジェクト、用語を学びます。「オラクルのPSRをトッドに頼んで」と言えば、誰に何を頼むのか、どの案件なのかが伝わります。
- **視覚的なダッシュボード**　ローカルのHTMLファイルでタスクをボード表示し、Claudeが把握している職場の情報もリアルタイムで確認できます。ボードとファイルはどちらから編集しても同期されます。

## コマンド

|コマンド|動作|
|---|---|
|`/start`|タスクと記憶を初期化し、ダッシュボードを開く|
|`/update`|古い項目を整理し、記憶の不足を確認して、利用可能なら外部ツールから同期する|
|`/update --comprehensive`|メール、予定表、チャットを詳しく調べ、見落とした作業を示して、新たに覚える情報を提案する|

## スキル

|スキル|説明|
|---|---|
|`memory-management`|二層で記憶を管理する。作業中の記憶は `CLAUDE.md`、長期保存する情報は `memory/` に置く|
|`task-management`|共有ファイル `TASKS.md` を使い、Markdownでタスクを追跡する|

## 作業例

### 使い始める

```text
利用者　/start

Claude　［TASKS.md、CLAUDE.md、memory/ ディレクトリ、dashboard.html を作成］
　　　　［ブラウザーでダッシュボードを開く］
　　　　［最初に覚える情報として、職務、チーム、現在の優先事項を質問］
```

### 普段の言葉でタスクを加える

```text
利用者　金曜までにサラ向けの予算案を確認して、グレッグと打ち合わせた後に
　　　　第2四半期のロードマップ案を作る必要があります。
　　　　プラットフォームチームから届いたAPI仕様の件も確認してください。

Claude　［背景情報を添えて3件ともTASKS.mdに追加］
　　　　［ダッシュボードを自動更新］
```

### 朝の同期

```text
利用者　/update --comprehensive

Claude　［メール、予定表、チャットから新たな作業を探す］
　　　　［注意「予算案の確認は明日が期限ですが、まだ未完了です」］
　　　　［提案「3つのスレッドで新しい人物の名前が出ました。
　　　　　デザイン責任者のジェイミー・パークを記憶に追加しますか？」］
　　　　［古いタスクを更新し、記憶の不足を補う］
```

### 職場の略語

記憶に情報が入ると、Claudeが略語をすぐに理解します。

```text
利用者　オラクルのPSRをトッドに頼んで

Claude　「財務責任者トッド・マルティネスに、オラクル・システムズの案件
　　　　 （230万ドル、第2四半期に成約予定）の営業案件進捗報告書の作成を依頼する」
```

確認の質問も、何度ものやり取りも必要ありません。

## データの参照元

> 見慣れない仮の表記がある場合や、接続済みのツールを確認したい場合は [CONNECTORS.md](CONNECTORS.md) を参照してください。

連絡用ツールやプロジェクト管理ツールと接続すると機能を活用できます。接続しない場合はタスクと記憶を手動で管理します。

**標準のMCP接続**

- チャット（Slack）でチームの状況とメッセージを確認
- メールと予定表（Microsoft 365）から必要な作業を発見
- ナレッジベース（Notion）で参考文書を参照
- プロジェクト管理（Asana、Linear、Atlassian、monday.com、ClickUp）でタスクを同期
- オフィス製品群（Microsoft 365）で文書を扱う

**追加の選択肢**

- 種類ごとの代替ツールは [CONNECTORS.md](CONNECTORS.md) を参照してください。

---

<details>
<summary>原文を開く</summary>

````text
# Productivity Plugin

A productivity plugin primarily designed for [Cowork](https://claude.com/product/cowork), Anthropic's agentic desktop application — though it also works in Claude Code. Task management, workplace memory, and a visual dashboard — Claude learns your people, projects, and terminology so it can act like a colleague, not a chatbot.

## Installation

```
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install productivity@knowledge-work-plugins
```

## What It Does

This plugin gives Claude a persistent understanding of your work:

- **Task management** — A markdown task list (`TASKS.md`) that Claude reads, writes, and executes against. Add tasks naturally, and Claude tracks status, triages stale items, and syncs with external tools.
- **Workplace memory** — A two-tier memory system that teaches Claude your shorthand, people, projects, and terminology. Say "ask todd to do the PSR for oracle" and Claude knows exactly who, what, and which deal.
- **Visual dashboard** — A local HTML file that gives you a board view of your tasks and a live view of what Claude knows about your workplace. Edit from the board or the file — they stay in sync.

## Commands

| Command | What it does |
|---------|--------------|
| `/start` | Initialize tasks + memory, open the dashboard |
| `/update` | Triage stale items, check memory for gaps, sync from external tools if applicable |
| `/update --comprehensive` | Deep scan email, calendar, chat — flag missed todos and suggest new memories |

## Skills

| Skill | Description |
|-------|-------------|
| `memory-management` | Two-tier memory system — CLAUDE.md for working memory, memory/ directory for deep storage |
| `task-management` | Markdown-based task tracking using a shared TASKS.md file |

## Example Workflows

### Getting Started

```
You: /start

Claude: [Creates TASKS.md, CLAUDE.md, memory/ directory, and dashboard.html]
        [Opens the dashboard in your browser]
        [Asks about your role, team, and current priorities to seed memory]
```

### Adding Tasks Naturally

```
You: I need to review the budget proposal for Sarah by Friday,
     draft the Q2 roadmap after syncing with Greg, and follow up
     on the API spec from the Platform team

Claude: [Adds all three tasks to TASKS.md with context]
        [Dashboard updates automatically]
```

### Morning Sync

```
You: /update --comprehensive

Claude: [Scans email, calendar, and chat for new action items]
        [Flags: "Budget proposal review is due tomorrow — still open"]
        [Suggests: "New person mentioned in 3 threads: Jamie Park,
         Design Lead — add to memory?"]
        [Updates stale tasks and fills memory gaps]
```

### Workplace Shorthand

Once memory is populated, Claude decodes your shorthand instantly:

```
You: ask todd to do the PSR for oracle

Claude: "Ask Todd Martinez (Finance lead) to prepare the Pipeline
         Status Report for the Oracle Systems deal ($2.3M, closing Q2)"
```

No clarifying questions. No round trips.

## Data Sources

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](CONNECTORS.md).

Connect your communication and project management tools for the best experience. Without them, manage tasks and memory manually.

**Included MCP connections:**
- Chat (Slack) for team context and message scanning
- Email and calendar (Microsoft 365) for action item discovery
- Knowledge base (Notion) for reference documents
- Project tracker (Asana, Linear, Atlassian, monday.com, ClickUp) for task syncing
- Office suite (Microsoft 365) for documents

**Additional options:**
- See [CONNECTORS.md](CONNECTORS.md) for alternative tools in each category
````

</details>
