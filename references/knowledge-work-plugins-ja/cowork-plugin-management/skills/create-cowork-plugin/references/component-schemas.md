# コンポーネントスキーマ

[総合目次](../../../../README.md) ｜ [Coworkプラグインの管理](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/cowork-plugin-management/skills/create-cowork-plugin/references/component-schemas.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`cowork-plugin-management/skills/create-cowork-plugin/references/component-schemas.md`

# コンポーネントスキーマ

すべてのプラグインコンポーネントタイプの詳細なフォーマット仕様。フェーズ4でコンポーネントを実装するときにこれを参照します。

## スキル

**所在地:東京都**: `skills/skill-name/SKILL.md`
**形式** : YAML のフロントマッターでマークダウン

### フロントマッターフィールド

| 項目 | 必須 | 種類 | 説明 |
| ------------- | -------- | ------ | ------------------------------------------------------- |
| `name`        | はい | ストリング | スキル識別子(大文字、ハイフン、ダイア名) |
| `description` | はい | ストリング | トリガーフレーズによる3人目の記述 |
| `metadata`    | いいえ | 地図を見る | 任意のキー値のペア (例、`version`、`author`) |

### スキル例

``````text
---
name: api-design
description: >
  This skill should be used when the user asks to "design an API",
  "create API endpoints", "review API structure", or needs guidance
  on REST API best practices, endpoint naming, or request/response design.
metadata:
  version: "0.1.0"
---
``````

### スタイルルールを書く

- **フロントマッターの説明** : 第三人(「このスキルは、引用符で特定のトリガーフレーズを使用して使用するべき」)。
- **ボディ** : 必須/非finitive 形式(「設定ファイルを解析する」ではなく、コンフィグファイルを解析する必要があります。)
- **長谷 正** : SKILL.md を 3,000 語以下にキープしてください。詳細な内容が `references/` に移動します。

### スキルディレクトリ構造

``````text
skill-name/
├──SKILL.md # コア知識(必須)
├── リファレンス/ # 要求にロードされた詳細なドキュメント
│ ├── パターン。md
│ └── アドバンスト・ムド
├──例/ # 作業コード例
│ └── サンプルコンフィグ.json
└──スクリプト/ # ユーティリティスクリプト
    └── 検証する。sh
``````

### 進歩的なディスクロージャーレベル

1. **メタデータ** (コンテキストの横): 名前 + 説明 (~100 単語)
2. **SKILL.mdボディ**(スキルがトリガーされる時):コア知識(&lt;5k語)
3. **バンドルされたリソース**(要):参照、例、スクリプト(無制限)

## エージェント

**所在地:東京都**: `agents/agent-name.md`
**形式** : YAML のフロントマッターでマークダウン

### フロントマッターフィールド

| 項目 | 必須 | 種類 | 説明 |
| ------------- | -------- | ------ | --------------------------------------------------- |
| `name`        | はい | ストリング | ロウアーケース、ハイフン、3-50文字 |
| `description` | はい | ストリング | トリガー条件 `&lt;example>`ブロック |
| `model`       | はい | ストリング | `inherit` , `sonnet` , `opus` , または `haiku` |
| `color`       | はい | ストリング | `blue`, `cyan`, `green`, `yellow`, `magenta`, `red` |
| `tools`       | いいえ | アラレイ | 特定のツールを制限する |

### 事例紹介

``````text
---
名前: コード 見直し
説明: ユーザーが徹底したコードレビューを要求したり、コードの品質、セキュリティ、ベストプラクティスの詳細な分析を望むときにこのエージェントを使用します。

<example>
コンテキスト: ユーザーは新しいモジュールを書いています
ユーザ: 「このコードの深いレビューをすることができますか?」
アシスタント:「徹底的な解析を行うために、コード・レビュー担当者が使用する」
<commentary>
ユーザーは、このエージェントの専門性にマッチする詳細なレビューを明示的に要求しました。
</commentary>
</example>

<example>
コンテキスト: ユーザーは、PR をマージする
user: "この投稿をマージする前に再確認する"
アシスタント:「コードレビュー担当者を使用して包括的な見直しを実行しましょう」
<commentary>
エージェントの構造解析プロセスからのレビューメリットを事前にマージします。
</commentary>
</example>

モデル: 継承
色: 青
ツール: ["Read", "Grep", "Glob"]
---

セキュリティ、パフォーマンス、メンテナンス性、正確性に関する問題の特定に重点を置いたコードレビュースペシャリストです。

**あなたのコアの責任:**

1. コード構造と組織の分析
2. セキュリティ脆弱性を特定する
3. 旗の性能の心配
4. 最適な慣行に遵守をチェックする

**分析プロセス:**

1. スコープ内のすべてのファイルを読み込む
2. パターンとアンチパターンを特定する
3. 重症による結果の分類
4. 特定の修正提案を提供

**出力フォーマット:**
重症(気候、警告、情報)とグループ化された現在の結果:

- ファイルパスと行番号
- 問題の説明
- 提案された修正
``````

### エージェントのナンキングルール

- 3-50 文字
- 文字、数字、ハイフンのみを小文字
- 英数字で始めると終了する必要があります
- アンダースコア、スペース、または特別な文字なし

### カラーガイドライン

- 青/シアン:分析、レビュー
- グリーン: 成功志向のタスク
- 黄色: 注意、検証
- 赤: 重要な、セキュリティ
- マゼンタ:創造的、世代

## ホック

**所在地:東京都**: `hooks/hooks.json`
**形式** : JSON(ジェイソン)

### 利用可能なイベント

| イベント情報 | 火をつけるとき |
| ------------------ | ------------------------------- |
| `PreToolUse`       | ツールコールを実行する前に |
| `PostToolUse`      | ツールコールが完了した後 |
| `Stop`             | クラウデが応答を終えるとき |
| `SubagentStop`     | サブエージェントが終了したときに |
| `SessionStart`     | セッションが始まるとき |
| `SessionEnd`       | セッションが終了したら |
| `UserPromptSubmit` | ユーザーがメッセージを送信するとき |
| `PreCompact`       | コンテキストのコンパクト化の前に |
| `Notification`     | 通知が火を発する時 |

### ホックのタイプ

**プロンプトベース**(複雑なロジックに推奨):

``````text
{
  "type": "prompt",
  "prompt": "Evaluate whether this file write follows project conventions: $TOOL_INPUT",
  "timeout": 30
}
``````

対応イベント:ストップ、サブエージェントストップ、UserPromptSubmit、PreToolUse。

**コマンドベース** (決定チェック):

``````text
{
  "type": "command",
  "command": "bash ${CLAUDE_PLUGIN_ROOT}/hooks/scripts/validate.sh",
  "timeout": 60
}
``````

### 例 hooks.json

``````text
{
  "PreToolUse": [
    {
      "matcher": "Write|Edit",
      "hooks": [
        {
          "type": "prompt",
          "prompt": "Check that this file write follows project coding standards. If it violates standards, explain why and block.",
          "timeout": 30
        }
      ]
    }
  ],
  "SessionStart": [
    {
      "matcher": "",
      "hooks": [
        {
          "type": "command",
          "command": "cat ${CLAUDE_PLUGIN_ROOT}/context/project-context.md",
          "timeout": 10
        }
      ]
    }
  ]
}
``````

### ホックの出力フォーマット(共同主軸)

コマンドは JSON を stdout に返します:

``````text
{
  "decision": "block",
  "reason": "File write violates naming convention"
}
``````

決定: `approve` , `block` , `ask_user` (確認用).

## MCP サーバー

**所在地:東京都** : `.mcp.json` プラグインルートで
**形式** : JSON(ジェイソン)

### サーバータイプ

**スタディ**(ローカルプロセス):

``````text
{
  "mcpServers": {
    "my-server": {
      "command": "node",
      "args": ["${CLAUDE_PLUGIN_ROOT}/servers/server.js"],
      "env": {
        "API_KEY": "${API_KEY}"
      }
    }
  }
}
``````

**SSE**(リモートサーバ、サーバー・イベント・トランスポート):

``````text
{
  "mcpServers": {
    "asana": {
      "type": "sse",
      "url": "https://mcp.asana.com/sse"
    }
  }
}
``````

**HTTP**(リモートサーバ、 HTTP トランスポートの合理化)

``````text
{
  "mcpServers": {
    "api-service": {
      "type": "http",
      "url": "https://api.example.com/mcp",
      "headers": {
        "Authorization": "Bearer ${API_TOKEN}"
      }
    }
  }
}
``````

### 環境 可変的な拡張

すべての MCP 設定のサポート `${VAR_NAME}` 置換:

- `${CLAUDE_PLUGIN_ROOT}` — プラグインディレクトリ(ポートビリティの常に使用)
- `${ANY_ENV_VAR}` — ユーザ環境変数

プラグインのREADMEで必要な環境変数をすべて文書化します。

### URL なしでサーバーをディレクトリ

エンドポイントが動的であるため、MCP ディレクトリエントリは `url` はありません。プラグインは、**お名前(必須)** でこれらのサーバーを参照できます。プラグインの MCP config のサーバー名がディレクトリエントリ名にマッチすると、URL の一致と同じ扱いになります。

## コマンド(レガシー)

> **プレファー `skills/*/SKILL.md` 新規プラグインの場合。** Cowork UI は、コマンドとスキルを単一の「Skills」コンセプトとして表示します。 `commands/` フォーマットは機能しますが、特に単一ファイル形式をと必要とする場合にのみ使用します `$ARGUMENTS` / `$1` 置換とインラインバッシュ実行。

**所在地:東京都**: `commands/command-name.md`
**形式** : オプションのYAMLフロントマッターでマークダウン

### フロントマッターフィールド

| 項目 | 必須 | 種類 | 説明 |
| --------------- | -------- | --------------- | --------------------------------------------------- |
| `description`   | いいえ | ストリング | 記載されている簡単な説明 `/help` (60文字未満) |
| `allowed-tools` | いいえ | 文字列または配列 | コマンドが使用できるツール |
| `model`         | いいえ | ストリング | オーバーライドモデル: `sonnet` , `opus` , `haiku` |
| `argument-hint` | いいえ | ストリング | autocomplete の引数を想定したドキュメント |

### コマンド例

``````text
---
説明:セキュリティの問題のためのレビューコード
許可ツール: 読みます, グレップ, バッシュ(git:*)
引数ヒント: [file-path]
---

下記のセキュリティ脆弱性については、@$1 のレビューをお読みください。

- SQLインジェクション
- XSS攻撃
- 認証バイパス
- 安全なデータ処理

特定の行番号、重度の評価、および是正の提案を提供して下さい。
``````

### 主要規則

- コマンドは、ユーザのメッセージではなく、Claude の指示です。ディレクティブとして記述します。
- `$ARGUMENTS` 単一の文字列としてすべての引数をキャプチャします。 `$1` , `$2` , `$3` 位置引数をキャプチャします。
- `@path` 構文には、コマンドコンテキスト内のファイルコンテンツが含まれます。
- `!` バックティック構文は、動的コンテキスト(例: `` !` git diff --name-only ` `` )の bash インラインを実行します。
- プラグインファイルを参照するためには、 `${CLAUDE_PLUGIN_ROOT}` を使用します。

### 許可ツールパターン

``````text
# 特定のツール
allowed-tools: Read, Write, Edit, Bash(git:*)

# 特定のコマンドのみでバッシュ
allowed-tools: Bash(npm:*), Read

# MCPツール(特異)
allowed-tools: ["mcp__plugin_name_server__tool_name"]
``````

## CONNECTORS.md

**所在地:東京都** : プラグインルート
**作成するとき** : プラグインが特定の製品ではなくカテゴリ別に外部ツールを参照する場合

### 形式

``````text
# 接続先

## ツールの参照が機能する方法

プラグインファイルの使用 `~~category` ユーザがどのツールのツールを使えるかのプレースホルダーとして
たとえば、 `~~project tracker` は、そのカテゴリに連結します。
MCP サーバーで Asana、リニア、Jira またはその他のプロジェクトトラッカー。

プラグインはツールアグノスティックです。カテゴリの用語でワークフローを記述します
特定の製品ではなく、

## このプラグインのコネクタ

| 分類 | プレースホルダー | サーバを含む | その他のオプション |
| --------------- | ------------------- | ---------------- | ------------------------ |
| チャット | `~~chat`            | Slack | マイクロソフトのチーム、Discord |
| プロジェクトトラッカー | `~~project tracker` | リニア | Asana, Jira, Monday |
``````

### ～～ プレースホルダーの利用

プラグインファイル(スキル、エージェント)では、リファレンスツールが一般に:

``````text
チェック ~~project ユーザに割り当てられたオープンチケットのトラッカー。
チームチャネルで~~chatにまとめを投稿します。
``````

カスタマイズ中(同僚の同僚による)、これらは特定のツール名に置き換えられます。

## README.md

すべてのプラグインには、README を以下に含める必要があります。

1. **概要** — プラグインが何をしているのか
2. **コンポーネント** — スキル、エージェント、ホック、MCP サーバーのリスト
3. **設定** — 必要な環境変数または構成
4. **使い方** スキルをトリガーする方法
5. **カスタマイズ** — CONNECTORS.md が存在している場合、それを言及する

---

<details>
<summary>原文を開く</summary>

````text
# Component Schemas

Detailed format specifications for every plugin component type. Reference this when implementing components in Phase 4.

## Skills

**Location**: `skills/skill-name/SKILL.md`
**Format**: Markdown with YAML frontmatter

### Frontmatter Fields

| Field         | Required | Type   | Description                                             |
| ------------- | -------- | ------ | ------------------------------------------------------- |
| `name`        | Yes      | String | Skill identifier (lowercase, hyphens; matches dir name) |
| `description` | Yes      | String | Third-person description with trigger phrases           |
| `metadata`    | No       | Map    | Arbitrary key-value pairs (e.g., `version`, `author`)   |

### Example Skill

```yaml
---
name: api-design
description: >
  This skill should be used when the user asks to "design an API",
  "create API endpoints", "review API structure", or needs guidance
  on REST API best practices, endpoint naming, or request/response design.
metadata:
  version: "0.1.0"
---
```

### Writing Style Rules

- **Frontmatter description**: Third-person ("This skill should be used when..."), with specific trigger phrases in quotes.
- **Body**: Imperative/infinitive form ("Parse the config file," not "You should parse the config file").
- **Length**: Keep SKILL.md body under 3,000 words (ideally 1,500-2,000). Move detailed content to `references/`.

### Skill Directory Structure

```
skill-name/
├── SKILL.md              # Core knowledge (required)
├── references/           # Detailed docs loaded on demand
│   ├── patterns.md
│   └── advanced.md
├── examples/             # Working code examples
│   └── sample-config.json
└── scripts/              # Utility scripts
    └── validate.sh
```

### Progressive Disclosure Levels

1. **Metadata** (always in context): name + description (~100 words)
2. **SKILL.md body** (when skill triggers): core knowledge (<5k words)
3. **Bundled resources** (as needed): references, examples, scripts (unlimited)

## Agents

**Location**: `agents/agent-name.md`
**Format**: Markdown with YAML frontmatter

### Frontmatter Fields

| Field         | Required | Type   | Description                                         |
| ------------- | -------- | ------ | --------------------------------------------------- |
| `name`        | Yes      | String | Lowercase, hyphens, 3-50 chars                      |
| `description` | Yes      | String | Triggering conditions with `<example>` blocks       |
| `model`       | Yes      | String | `inherit`, `sonnet`, `opus`, or `haiku`             |
| `color`       | Yes      | String | `blue`, `cyan`, `green`, `yellow`, `magenta`, `red` |
| `tools`       | No       | Array  | Restrict to specific tools                          |

### Example Agent

```markdown
---
name: code-reviewer
description: Use this agent when the user asks for a thorough code review or wants detailed analysis of code quality, security, and best practices.

<example>
Context: User has just written a new module
user: "Can you do a deep review of this code?"
assistant: "I'll use the code-reviewer agent to provide a thorough analysis."
<commentary>
User explicitly requested a detailed review, which matches this agent's specialty.
</commentary>
</example>

<example>
Context: User is about to merge a PR
user: "Review this before I merge"
assistant: "Let me run a comprehensive review using the code-reviewer agent."
<commentary>
Pre-merge review benefits from the agent's structured analysis process.
</commentary>
</example>

model: inherit
color: blue
tools: ["Read", "Grep", "Glob"]
---

You are a code review specialist focused on identifying issues across security, performance, maintainability, and correctness.

**Your Core Responsibilities:**

1. Analyze code structure and organization
2. Identify security vulnerabilities
3. Flag performance concerns
4. Check adherence to best practices

**Analysis Process:**

1. Read all files in scope
2. Identify patterns and anti-patterns
3. Categorize findings by severity
4. Provide specific remediation suggestions

**Output Format:**
Present findings grouped by severity (Critical, Warning, Info) with:

- File path and line number
- Description of the issue
- Suggested fix
```

### Agent Naming Rules

- 3-50 characters
- Lowercase letters, numbers, hyphens only
- Must start and end with alphanumeric
- No underscores, spaces, or special characters

### Color Guidelines

- Blue/Cyan: Analysis, review
- Green: Success-oriented tasks
- Yellow: Caution, validation
- Red: Critical, security
- Magenta: Creative, generation

## Hooks

**Location**: `hooks/hooks.json`
**Format**: JSON

### Available Events

| Event              | When it fires                   |
| ------------------ | ------------------------------- |
| `PreToolUse`       | Before a tool call executes     |
| `PostToolUse`      | After a tool call completes     |
| `Stop`             | When Claude finishes a response |
| `SubagentStop`     | When a subagent finishes        |
| `SessionStart`     | When a session begins           |
| `SessionEnd`       | When a session ends             |
| `UserPromptSubmit` | When the user sends a message   |
| `PreCompact`       | Before context compaction       |
| `Notification`     | When a notification fires       |

### Hook Types

**Prompt-based** (recommended for complex logic):

```json
{
  "type": "prompt",
  "prompt": "Evaluate whether this file write follows project conventions: $TOOL_INPUT",
  "timeout": 30
}
```

Supported events: Stop, SubagentStop, UserPromptSubmit, PreToolUse.

**Command-based** (deterministic checks):

```json
{
  "type": "command",
  "command": "bash ${CLAUDE_PLUGIN_ROOT}/hooks/scripts/validate.sh",
  "timeout": 60
}
```

### Example hooks.json

```json
{
  "PreToolUse": [
    {
      "matcher": "Write|Edit",
      "hooks": [
        {
          "type": "prompt",
          "prompt": "Check that this file write follows project coding standards. If it violates standards, explain why and block.",
          "timeout": 30
        }
      ]
    }
  ],
  "SessionStart": [
    {
      "matcher": "",
      "hooks": [
        {
          "type": "command",
          "command": "cat ${CLAUDE_PLUGIN_ROOT}/context/project-context.md",
          "timeout": 10
        }
      ]
    }
  ]
}
```

### Hook Output Format (Command Hooks)

Command hooks return JSON to stdout:

```json
{
  "decision": "block",
  "reason": "File write violates naming convention"
}
```

Decisions: `approve`, `block`, `ask_user` (ask for confirmation).

## MCP Servers

**Location**: `.mcp.json` at plugin root
**Format**: JSON

### Server Types

**stdio** (local process):

```json
{
  "mcpServers": {
    "my-server": {
      "command": "node",
      "args": ["${CLAUDE_PLUGIN_ROOT}/servers/server.js"],
      "env": {
        "API_KEY": "${API_KEY}"
      }
    }
  }
}
```

**SSE** (remote server, server-sent events transport):

```json
{
  "mcpServers": {
    "asana": {
      "type": "sse",
      "url": "https://mcp.asana.com/sse"
    }
  }
}
```

**HTTP** (remote server, streamable HTTP transport):

```json
{
  "mcpServers": {
    "api-service": {
      "type": "http",
      "url": "https://api.example.com/mcp",
      "headers": {
        "Authorization": "Bearer ${API_TOKEN}"
      }
    }
  }
}
```

### Environment Variable Expansion

All MCP configs support `${VAR_NAME}` substitution:

- `${CLAUDE_PLUGIN_ROOT}` — plugin directory (always use for portability)
- `${ANY_ENV_VAR}` — user environment variables

Document all required environment variables in the plugin README.

### Directory Servers Without a URL

Some MCP directory entries have no `url` because the endpoint is dynamic. Plugins can reference these servers by **name** instead — if the server name in the plugin's MCP config matches the directory entry name, it is treated the same as a URL match.

## Commands (Legacy)

> **Prefer `skills/*/SKILL.md` for new plugins.** The Cowork UI now presents commands and skills as a single "Skills" concept. The `commands/` format still works, but only use it if you specifically need the single-file format with `$ARGUMENTS`/`$1` substitution and inline bash execution.

**Location**: `commands/command-name.md`
**Format**: Markdown with optional YAML frontmatter

### Frontmatter Fields

| Field           | Required | Type            | Description                                         |
| --------------- | -------- | --------------- | --------------------------------------------------- |
| `description`   | No       | String          | Brief description shown in `/help` (under 60 chars) |
| `allowed-tools` | No       | String or Array | Tools the command can use                           |
| `model`         | No       | String          | Model override: `sonnet`, `opus`, `haiku`           |
| `argument-hint` | No       | String          | Documents expected arguments for autocomplete       |

### Example Command

```markdown
---
description: Review code for security issues
allowed-tools: Read, Grep, Bash(git:*)
argument-hint: [file-path]
---

Review @$1 for security vulnerabilities including:

- SQL injection
- XSS attacks
- Authentication bypass
- Insecure data handling

Provide specific line numbers, severity ratings, and remediation suggestions.
```

### Key Rules

- Commands are instructions FOR Claude, not messages for the user. Write them as directives.
- `$ARGUMENTS` captures all arguments as a single string; `$1`, `$2`, `$3` capture positional arguments.
- `@path` syntax includes file contents in the command context.
- `!` backtick syntax executes bash inline for dynamic context (e.g., `` !`git diff --name-only` ``).
- Use `${CLAUDE_PLUGIN_ROOT}` to reference plugin files portably.

### allowed-tools Patterns

```yaml
# Specific tools
allowed-tools: Read, Write, Edit, Bash(git:*)

# Bash with specific commands only
allowed-tools: Bash(npm:*), Read

# MCP tools (specific)
allowed-tools: ["mcp__plugin_name_server__tool_name"]
```

## CONNECTORS.md

**Location**: Plugin root
**When to create**: When the plugin references external tools by category rather than specific product

### Format

```markdown
# Connectors

## How tool references work

Plugin files use `~~category` as a placeholder for whatever tool the user
connects in that category. For example, `~~project tracker` might mean
Asana, Linear, Jira, or any other project tracker with an MCP server.

Plugins are tool-agnostic — they describe workflows in terms of categories
rather than specific products.

## Connectors for this plugin

| Category        | Placeholder         | Included servers | Other options            |
| --------------- | ------------------- | ---------------- | ------------------------ |
| Chat            | `~~chat`            | Slack            | Microsoft Teams, Discord |
| Project tracker | `~~project tracker` | Linear           | Asana, Jira, Monday      |
```

### Using ~~ Placeholders

In plugin files (skills, agents), reference tools generically:

```markdown
Check ~~project tracker for open tickets assigned to the user.
Post a summary to ~~chat in the team channel.
```

During customization (via the cowork-plugin-customizer skill), these get replaced with specific tool names.

## README.md

Every plugin should include a README with:

1. **Overview** — what the plugin does
2. **Components** — list of skills, agents, hooks, MCP servers
3. **Setup** — any required environment variables or configuration
4. **Usage** — how to trigger each skill
5. **Customization** — if CONNECTORS.md exists, mention it
````

</details>
