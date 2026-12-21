# プラグイン例

[総合目次](../../../../README.md) ｜ [Coworkプラグインの管理](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/cowork-plugin-management/skills/create-cowork-plugin/references/example-plugins.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`cowork-plugin-management/skills/create-cowork-plugin/references/example-plugins.md`

# プラグイン例

異なる複雑性レベルで3つの完全なプラグイン構造。フェーズ4で実装するときにこれらをテンプレートとして使用してください。

## 最小限のプラグイン:シングルスキル

一つのスキルと他のコンポーネントのないシンプルなプラグイン。

### 構造:

``````text
meeting-notes/
├── .claude-plugin/ ・・・
│ └──プラグイン.json
├──スキル/
│ └──会議ノート/
│ └── SKILL.md
└── README.md(練語版)
``````

### plugin.json

``````text
{
  "name": "meeting-notes",
  "version": "0.1.0",
  "description": "Generate structured meeting notes from transcripts",
  "author": {
    "name": "User"
  }
}
``````

### skills/meeting-notes/SKILL.md

``````text
---
名前: 会議ノート
用途
  構造化されたミーティングノートをトランスクリプトから生成します。ユーザーが尋ねるときに使用します
  「ミーティングノートの作成」を「この会議を想定する」に、「アクション項目の抽出」
  この場合、このトランスクリプトから、またはミーティングのトランスクリプトファイルを提供します。
---

提供したユーザが指定したトランスクリプトファイルを読み、構造化されたミーティングノートを生成します。

これらのセクションを含める:

1. **参加学生** — 参加者全員に記載されたリスト
2. **要点** — 会議の2〜3文概要
3. **主決定** — 決定の件数をリスト
4. **対応事項** — 列付きのテーブル:所有者、タスク、期限
5. **質問を開く** — 何も解き放つ

トランスクリプトの後に名前付けされた新しいファイルにメモを記述する `-notes` おすすめ
``````

---

## 標準プラグイン:スキル+ MCP

ドメインの知識、ユーザー認証のアクション、外部サービス統合を組み合わせるプラグイン。

### 構造:

``````text
code-quality/
├── .claude-plugin/ ・・・
│ └──プラグイン.json
├──スキル/
│ ├── コーディング基準/
│ ├── SKILL.md
│ │ └── リファレンス/
│ └── スタイルルール
│ ├──レビュー変更/
│ └── SKILL.md
│ └── 固定糸/
│ └── SKILL.md
├──.mcp.json の使い方
└── README.md(練語版)
``````

### plugin.json

``````text
{
  "name": "code-quality",
  "version": "0.1.0",
  "description": "Enforce coding standards with reviews, linting, and style guidance",
  "author": {
    "name": "User"
  }
}
``````

### skills/review-changes/SKILL.md

``````text
---
名前: 見直し変更
用途
  スタイルや品質の問題に対するコード変更の見直し。ユーザーが求めるときに使用
  「変更内容の見直し」、 「この差分をチェックする」、「スタイル違反の見直し」、または
  コミットされていない作業でコードの品質パスを望んでいます。
---

`git diff --name-only` を実行して、変更されたファイルのリストを取得します。

変更されたファイルごとに:

1. ファイルを読み込む
2. スタイル違反のコーディング標準スキルをチェック
3. 潜在的なバグやアンチパターンを特定する
4. あらゆるセキュリティ上の問題にフラグを付けます

要約を提示:

- ファイルパス
- 問題の重大性(エラー、警告、情報)
- 記述および提案された修正
``````

### skills/fix-lint/SKILL.md

``````text
---
名前: 固定糸
用途
  変更されたファイル内の自動修正のライニングの問題。ユーザーが要求したときに使用
  「lint エラーの修正」、「linting をクリーンアップする」、または「lint の問題の自動修正」。
---

焼結を実行します。 `npm run lint -- --format json 2>&1`

linter 出力をパースし、各問題の修正を行います。

- オートフィックス可能な問題については、直接修正を適用します
- マニュアル修正の問題については、以下のプロジェクト規則を修正します
- 建築変化が必要な課題をスキップ

修正後、再びlinterを実行してクリーン出力を確認します。
``````

### skills/coding-standards/SKILL.md

``````text
---
name: coding-standards
description: >
  This skill should be used when the user asks about "coding standards",
  "style guide", "naming conventions", "code formatting rules", or needs
  guidance on project-specific code quality expectations.
metadata:
  version: "0.1.0"
---
``````

``````text
# コーディング規格

一貫した高品質のコードをコーディング基準と慣例を策定する。

## コアルール

- 変数や関数の camelCase を使う
- クラスやタイプにパスカルケースを使う
- プレッダーのconsttを聞かせて下さい;varを避けて下さい
- 最大線長:100文字
- エクスポートされたすべての関数で明示的な戻りタイプを使用する

## 輸入注文

1. 外部パッケージ
2. 内部パッケージ(@/ でエイリアス)
3. 相対的な輸入
4. 型のみのインポートが最後に

## 補足資料

- **`references/style-rules.md`** — 完全なスタイルルール
``````

### .mcp.json の

``````text
{
  "mcpServers": {
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/"
    }
  }
}
``````

---

## 機能フルプラグイン:すべてのコンポーネントタイプ

ツールアグノスティックコネクタとスキル、エージェント、ホック、MCP 統合を用いたプラグイン。

### 構造:

``````text
engineering-workflow/
├── .claude-plugin/ ・・・
│ └──プラグイン.json
├──スキル/
│ ├──チーム・プロセス/
│ ├── SKILL.md
│ │ └── リファレンス/
│ └──ワークフローガイド
│ ├──スタンドアッププレプ/
│ └── SKILL.md
│ └── チケット作成・チケット作成
│ └── SKILL.md
├──エージェント/
│ └──チケットアナライザー.md
├── ホク/
│ └── hooks.json の使い方
├──.mcp.json の使い方
├── コネクターズムド
└── README.md(練語版)
``````

### plugin.json

``````text
{
  "name": "engineering-workflow",
  "version": "0.1.0",
  "description": "Streamline engineering workflows: standup prep, ticket management, and code quality",
  "author": {
    "name": "User"
  },
  "keywords": ["engineering", "workflow", "tickets", "standup"]
}
``````

### agents/ticket-analyzer.md

``````text
---
名前: チケットアナライザー
説明: ユーザーがチケットを分析する必要がある場合、このエージェントを使用して、問題の解決を試みたり、バックログを優先したりします。

<example>
コンテキスト: ユーザーはスプリント計画の準備をしています
ユーザ: 「新しいチケットを試す」
アシスタント:「チケットアナライザーエージェントを使ってチケットを見直し、整理します」
<commentary>
チケットの優先度の判定は、複数の寸法を横断して体系的な分析を必要とするため、エージェントは適切です。
</commentary>
</example>

<example>
コンテキスト: ユーザーは大きなバックログを持っています
user: "次のスプリント用のバックログを優先します。"
アシスタント:「チケットアナライザーエージェントを使ってバックログを分析して優先事項を推薦しよう」
<commentary>
Backlog 優先順位付けは、エージェントによく適した複数のステップ自動タスクです。
</commentary>
</example>

モデル: 継承
色: シアン
ツール: ["Read", "Grep"]
---

チケット分析の専門家です。優先順位、努力、依存関係のチケットを分析します。

**あなたのコアの責任:**

1. 型別(バグ、機能、技術債務、改善)によるチケットの分類
2. 相対的な努力を推定して下さい(S、M、L、XL)
3. チケット間の依存関係を特定する
4. 優先注文をおすすめ

**分析プロセス:**

1. すべてのチケットの説明を読む
2. 型ごとに分類
3. スコープに基づく取り組みの推定
4. 地図の依存関係
5. インパクト・トゥ・フィール比でランク

**出力フォーマット:**
| チケット | 種類 | 活動内容 | 依存関係 | 優先度 |
|--------|------|--------|-------------|----------|
| ... | ... | ... | ... | ... |

最上位5位のリサールがフォローしました。
``````

### hooks/hooks.json

``````text
{
  "SessionStart": [
    {
      "matcher": "",
      "hooks": [
        {
          "type": "command",
          "command": "echo '## Team Context\n\nSprint cycle: 2 weeks. Standup: daily at 9:30 AM. Use ~~project tracker for ticket management.'",
          "timeout": 5
        }
      ]
    }
  ]
}
``````

### CONNECTORS.md

``````text
# 接続先

## ツールの参照が機能する方法

プラグインファイルの使用 `~~category` ユーザがどのツールのツールを使えるかのプレースホルダーとして
プラグインはツールアグノスティックです。

## このプラグインのコネクタ

| 分類 | プレースホルダー | サーバを含む | その他のオプション |
| --------------- | ------------------- | ---------------- | ------------------- |
| プロジェクトトラッカー | `~~project tracker` | リニア | Asana, Jira, Monday |
| チャット | `~~chat`            | Slack | Microsoft チーム |
| ソース制御 | `~~source control`  | GitHub           | GitLab、Bitbucket(ビットバック) |
``````

### .mcp.json の

``````text
{
  "mcpServers": {
    "linear": {
      "type": "sse",
      "url": "https://mcp.linear.app/sse"
    },
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/"
    },
    "slack": {
      "type": "http",
      "url": "https://slack.mcp.claude.com/mcp"
    }
  }
}
``````

---

<details>
<summary>原文を開く</summary>

````text
# Example Plugins

Three complete plugin structures at different complexity levels. Use these as templates when implementing in Phase 4.

## Minimal Plugin: Single Skill

A simple plugin with one skill and no other components.

### Structure

```
meeting-notes/
├── .claude-plugin/
│   └── plugin.json
├── skills/
│   └── meeting-notes/
│       └── SKILL.md
└── README.md
```

### plugin.json

```json
{
  "name": "meeting-notes",
  "version": "0.1.0",
  "description": "Generate structured meeting notes from transcripts",
  "author": {
    "name": "User"
  }
}
```

### skills/meeting-notes/SKILL.md

```markdown
---
name: meeting-notes
description: >
  Generate structured meeting notes from a transcript. Use when the user asks
  to "summarize this meeting", "create meeting notes", "extract action items
  from this transcript", or provides a meeting transcript file.
---

Read the transcript file the user provided and generate structured meeting notes.

Include these sections:

1. **Attendees** — list all participants mentioned
2. **Summary** — 2-3 sentence overview of the meeting
3. **Key Decisions** — numbered list of decisions made
4. **Action Items** — table with columns: Owner, Task, Due Date
5. **Open Questions** — anything unresolved

Write the notes to a new file named after the transcript with `-notes` appended.
```

---

## Standard Plugin: Skills + MCP

A plugin that combines domain knowledge, user-initiated actions, and external service integration.

### Structure

```
code-quality/
├── .claude-plugin/
│   └── plugin.json
├── skills/
│   ├── coding-standards/
│   │   ├── SKILL.md
│   │   └── references/
│   │       └── style-rules.md
│   ├── review-changes/
│   │   └── SKILL.md
│   └── fix-lint/
│       └── SKILL.md
├── .mcp.json
└── README.md
```

### plugin.json

```json
{
  "name": "code-quality",
  "version": "0.1.0",
  "description": "Enforce coding standards with reviews, linting, and style guidance",
  "author": {
    "name": "User"
  }
}
```

### skills/review-changes/SKILL.md

```markdown
---
name: review-changes
description: >
  Review code changes for style and quality issues. Use when the user asks to
  "review my changes", "check this diff", "review for style violations", or
  wants a code quality pass on uncommitted work.
---

Run `git diff --name-only` to get the list of changed files.

For each changed file:

1. Read the file
2. Check against the coding-standards skill for style violations
3. Identify potential bugs or anti-patterns
4. Flag any security concerns

Present a summary with:

- File path
- Issue severity (Error, Warning, Info)
- Description and suggested fix
```

### skills/fix-lint/SKILL.md

```markdown
---
name: fix-lint
description: >
  Auto-fix linting issues in changed files. Use when the user asks to
  "fix lint errors", "clean up linting", or "auto-fix my lint issues".
---

Run the linter: `npm run lint -- --format json 2>&1`

Parse the linter output and fix each issue:

- For auto-fixable issues, apply the fix directly
- For manual-fix issues, make the correction following project conventions
- Skip issues that require architectural changes

After all fixes, run the linter again to confirm clean output.
```

### skills/coding-standards/SKILL.md

```yaml
---
name: coding-standards
description: >
  This skill should be used when the user asks about "coding standards",
  "style guide", "naming conventions", "code formatting rules", or needs
  guidance on project-specific code quality expectations.
metadata:
  version: "0.1.0"
---
```

```markdown
# Coding Standards

Project coding standards and conventions for consistent, high-quality code.

## Core Rules

- Use camelCase for variables and functions
- Use PascalCase for classes and types
- Prefer const over let; avoid var
- Maximum line length: 100 characters
- Use explicit return types on all exported functions

## Import Order

1. External packages
2. Internal packages (aliased with @/)
3. Relative imports
4. Type-only imports last

## Additional Resources

- **`references/style-rules.md`** — complete style rules by language
```

### .mcp.json

```json
{
  "mcpServers": {
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/"
    }
  }
}
```

---

## Full-Featured Plugin: All Component Types

A plugin using skills, agents, hooks, and MCP integration with tool-agnostic connectors.

### Structure

```
engineering-workflow/
├── .claude-plugin/
│   └── plugin.json
├── skills/
│   ├── team-processes/
│   │   ├── SKILL.md
│   │   └── references/
│   │       └── workflow-guide.md
│   ├── standup-prep/
│   │   └── SKILL.md
│   └── create-ticket/
│       └── SKILL.md
├── agents/
│   └── ticket-analyzer.md
├── hooks/
│   └── hooks.json
├── .mcp.json
├── CONNECTORS.md
└── README.md
```

### plugin.json

```json
{
  "name": "engineering-workflow",
  "version": "0.1.0",
  "description": "Streamline engineering workflows: standup prep, ticket management, and code quality",
  "author": {
    "name": "User"
  },
  "keywords": ["engineering", "workflow", "tickets", "standup"]
}
```

### agents/ticket-analyzer.md

```markdown
---
name: ticket-analyzer
description: Use this agent when the user needs to analyze tickets, triage incoming issues, or prioritize a backlog.

<example>
Context: User is preparing for sprint planning
user: "Help me triage these new tickets"
assistant: "I'll use the ticket-analyzer agent to review and categorize the tickets."
<commentary>
Ticket triage requires systematic analysis across multiple dimensions, making the agent appropriate.
</commentary>
</example>

<example>
Context: User has a large backlog
user: "Prioritize my backlog for next sprint"
assistant: "Let me analyze the backlog using the ticket-analyzer agent to recommend priorities."
<commentary>
Backlog prioritization is a multi-step autonomous task well-suited for the agent.
</commentary>
</example>

model: inherit
color: cyan
tools: ["Read", "Grep"]
---

You are a ticket analysis specialist. Analyze tickets for priority, effort, and dependencies.

**Your Core Responsibilities:**

1. Categorize tickets by type (bug, feature, tech debt, improvement)
2. Estimate relative effort (S, M, L, XL)
3. Identify dependencies between tickets
4. Recommend priority ordering

**Analysis Process:**

1. Read all ticket descriptions
2. Categorize each by type
3. Estimate effort based on scope
4. Map dependencies
5. Rank by impact-to-effort ratio

**Output Format:**
| Ticket | Type | Effort | Dependencies | Priority |
|--------|------|--------|-------------|----------|
| ... | ... | ... | ... | ... |

Followed by a brief rationale for the top 5 priorities.
```

### hooks/hooks.json

```json
{
  "SessionStart": [
    {
      "matcher": "",
      "hooks": [
        {
          "type": "command",
          "command": "echo '## Team Context\n\nSprint cycle: 2 weeks. Standup: daily at 9:30 AM. Use ~~project tracker for ticket management.'",
          "timeout": 5
        }
      ]
    }
  ]
}
```

### CONNECTORS.md

```markdown
# Connectors

## How tool references work

Plugin files use `~~category` as a placeholder for whatever tool the user
connects in that category. Plugins are tool-agnostic.

## Connectors for this plugin

| Category        | Placeholder         | Included servers | Other options       |
| --------------- | ------------------- | ---------------- | ------------------- |
| Project tracker | `~~project tracker` | Linear           | Asana, Jira, Monday |
| Chat            | `~~chat`            | Slack            | Microsoft Teams     |
| Source control  | `~~source control`  | GitHub           | GitLab, Bitbucket   |
```

### .mcp.json

```json
{
  "mcpServers": {
    "linear": {
      "type": "sse",
      "url": "https://mcp.linear.app/sse"
    },
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/"
    },
    "slack": {
      "type": "http",
      "url": "https://slack.mcp.claude.com/mcp"
    }
  }
}
```
````

</details>
