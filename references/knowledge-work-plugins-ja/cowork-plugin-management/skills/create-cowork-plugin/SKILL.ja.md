# Coworkプラグインを作成する

[総合目次](../../../README.md) ｜ [Coworkプラグインの管理](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/cowork-plugin-management/skills/create-cowork-plugin/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`cowork-plugin-management/skills/create-cowork-plugin/SKILL.md`

## 定義情報

- 登録名　`create-cowork-plugin`
用途
  同僚が、同僚の同僚と、同僚の友人と、同僚の友人と会って、一緒に新しいプラグインを作ったり、コワーキングセッションで新しいプラグインを作成したりして、ユーザーをガイドします。
  プラグインを作成するときに、プラグインを作成したり、プラグインをビルドしたり、新しいプラグインを作成したり、プラグインを開発したり、プラグインを足場したり、プラグインを最初から起動したり、プラグインを設計したりするときに使用します。
  このスキルは、Coworkモードを出力ディレクトリへのアクセスで、最終的な.pluginファイルを提供する必要があります。
互換性:Coworkデスクトップアプリ環境を、.pluginファイルを提供するための出力ディレクトリへのアクセスに必要とします。


# Coworkプラグインを作成する

ガイド付き会話で新しいプラグインをゼロから構築します。ユーザーを探索、計画、設計、実装、およびパッケージを通して歩きます。 `.plugin` 末尾にファイル。

## 概要

プラグインは、Claudeのスキル、エージェント、ホク、MCP サーバーの統合機能拡張を自己完結したディレクトリです。このスキルは、フルプラグインアーキテクチャと5相ワークフローをエンコードし、会話を1つ作成します。

プロセス:

1. **ディスカバリー** — ユーザーが構築したいことを理解
2. **コンポーネントプランニング** — どのコンポーネントタイプが必要かを判断する
3. **設計・明確化の質問** — 各コンポーネントを詳細に指定する
4. **導入事例** — すべてのプラグインファイルを作成する
5. **レビューとパッケージ** — 配信する `.plugin` ファイル

> **非技術出力** : プレーン言語ですべてのユーザーインターフェイスの会話を保ちましょう。ユーザが尋ねない限り、ファイルパス、ディレクトリ構造、またはスキーマフィールドなどの実装詳細を明示しないでください。プラグインが何をするかの観点からすべてフレームを埋めます。

## プラグインアーキテクチャ

### ディレクトリ構造

プラグインは、このレイアウトに従います。

``````text
plugin-name/
├── .claude-plugin/ ・・・
│ └── plugin.json # 必須: プラグインマニフェスト
├──スキル/ #スキル(SKILL.mdとのサブディレクトリ)
│ └──スキルネーム/
│ ├── SKILL.md
│ └── リファレンス/
├── エージェント/ # サブエージェント定義(.mdファイル)
├──.mcp.json # MCP サーバーの定義
└── README.md # プラグインのドキュメント
``````

> **レガシーのコンマンド/` フォーマット** : 古いプラグインには、単一ファイル `.md` のスラッシュコマンドを持つ `commands/` ディレクトリが含まれる場合があります。この形式は機能しますが、新しいプラグインは`skills/*/SKILL.md`を使用する必要があります。代わりに、Cowork UIは単一の「スキル」コンセプトとして提示し、スキルフォーマットは`references/`を介して進行性開示をサポートしています。

**ルール:**

- `.claude-plugin/plugin.json` 常に必要
- コンポーネントディレクトリ ( `skills/` , `agents/` ) プラグインのルートで行きます, 内側にはありません `.claude-plugin/`
- プラグインが実際に使用するコンポーネントのディレクトリだけを作成する
- ディレクトリとファイル名の全てにkebab-caseを使う

### プラグイン。json マニフェスト

所在地: `.claude-plugin/plugin.json` .最低の必須分野はあります `name` .

``````text
{
  "name": "plugin-name",
  "version": "0.1.0",
  "description": "Brief explanation of plugin purpose",
  "author": {
    "name": "Author Name"
  }
}
``````

**お名前のルール:** kebab-case,ハイフン、スペースや特殊文字の小文字。
**バージョン:** semver形式(MAJOR.MINOR.PATCH)。 開始します。 `0.1.0` .

オプションのフィールド: `homepage` , `repository` , `license` , `keywords` .

カスタムコンポーネントパスを指定できます(コンポーネント、置換、自動検出)。

``````text
{
  "commands": "./custom-commands",
  "agents": ["./agents", "./specialized-agents"],
  "hooks": "./config/hooks.json",
  "mcpServers": "./.mcp.json"
}
``````

### コンポーネントスキーマ

各コンポーネントタイプの詳細なスキーマは `references/component-schemas.md` です。 概要:

| コンポーネント | 所在地:東京都 | 形式 |
| ---------------------------------- | ------------------- | --------------------------- |
| スキル | `skills/*/SKILL.md` | マークダウン+YAMLフロントマッター |
| MCP サーバー | `.mcp.json`         | JSON                        |
| エージェント(共同作業で一般的に使用される) | `agents/*.md`       | マークダウン+YAMLフロントマッター |
| ホック(実際に同僚で使用されて) | `hooks/hooks.json`  | JSON                        |
| コマンド (legacy) | `commands/*.md`     | マークダウン+YAMLフロントマッター |

このスキーマは、Claude Codeのプラグインシステムと共有されますが、Claude Cowork用のプラグインを作成しています。ナレッジ作業を行うデスクトップアプリです。
同僚は、通常、最も有用なスキルを見つけるでしょう。**新しいプラグインを足場して `skills/*/SKILL.md` — 作成しない `commands/` ユーザーが明示的にレガシーの単一ファイル形式を必要とする場合を除きます。**

### カスタマイズ可能なプラグイン( `~~`プレースホルダー付き)

> **デフォルトではこのパターンを使用または尋ねないでください。** ユーザーが明示的にプラグインを使用するために、組織の外にいる人々を望むと述べた場合のみ、`~~`プレースホルダーを導入します。
> ユーザーがプラグインを外部に配布したいと思えるような場合は、このオプションは言及できますが、AskUserQuestion でこれを積極的に尋ねないでください。

プラグインが自社以外の他のユーザーと共有されるように意図されている場合は、個々のユーザーに適応する必要がある部品があります。
特定の製品ではなく、外部ツールを参照する必要があるかもしれません(例:「Jira」の代わりに「プロジェクトトラッカー」)。
共有が必要な場合は、一般的な言語を使用し、2つのチルド文字などのカスタマイズを必要とするようにこれらをマークします。 `create an issue in ~~project tracker` .
ツールのカテゴリを使用した場合は、プラグインルートで`CONNECTORS.md`ファイルを記述して説明します。

``````text
# 接続先

## ツールの参照が機能する方法

プラグインファイルの使用 `~~category` ユーザがどのツールのツールを使えるかのプレースホルダーとして
プラグインはツールアグノスティックです。
特定の製品ではなく、カテゴリの面でワークフロー。

## このプラグインのコネクタ

| 分類 | プレースホルダー | ソリューション |
| --------------- | ------------------- | ------------------------------- |
| チャット | `~~chat`            | Slack、Microsoft Teams、Discord の |
| プロジェクトトラッカー | `~~project tracker` | Linear, Asana, Jira |
``````

### ${ CLAUDE_PLUGIN_ROOT 変数

ホックおよびMCP configsの全ての intra-plugin パス参照で `${CLAUDE_PLUGIN_ROOT}` を使用します。絶対パスをハードコードしません。

## ガイドワークフロー

ユーザに何かを尋ねるときは、AskUserQuestion を使用します。 "業界標準" のデフォルトは正しいと仮定しないでください。注記: AskUserQuestion には、スキップボタンとカスタム回答用の無料のテキスト入力ボックスが常に含まれていますので、オプションとして `None` または `Other` は含まれていません。

### フェーズ1:ディスカバリー

**ゴール** : ユーザーがビルドしたいこと、なぜなのかを把握する。

質問(未明確でないもののみ — ユーザーの初期リクエストが既にそれらに答えた場合、質問をスキップします):

- このプラグインは何をすべきですか? どのような問題が解決しますか?
- 誰がそれを使用すれば、どんなコンテキストで?
- 外部ツールやサービスと連携できますか?
- 同様のプラグインやワークフローが参照できますか?

理解を損なうし、進む前に確認して下さい。

**出力** : プラグインの目的とスコープの明確なステートメント

### フェーズ2:コンポーネントプランニング

**ゴール** : プラグインの必要範囲をどのコンポーネントタイプするかを決定します。

発見回答に基づいて、以下の決定を行います。

- **スキル** — クラウドがオンデマンドをロードしたり、ユーザー・イニシアチブのアクションをロードする必要があるのは、専門的な知識が必要ですか? (ドメインの専門知識、リファレンススキーマ、ワークフローガイド、 deploy/configure/analyze/review アクション)
- **MCP サーバー** — 外部サービス統合が必要ですか?(データベース、API、SaaSツール)
- **エージェント(珍しい)** — 自律的なマルチステップタスクはありますか?(検証、生成、解析)
- **ホック(rare)** — 特定のイベントで何か自動で起こるべきか(ポリシー、負荷コンテキスト、検証操作)

コンポーネント型を含むコンポーネントプラン表を提示します。

``````text
| コンポーネント | カウント数 | 目的 |
|-----------|-------|---------|
| スキル | 3     | X、/do-thing、/check-thing のドメイン知識 |
| エージェント | 0     | 必要としない |
| ホック | 1     | 有効な書き込み |
| MCP       | 1     | サービスへの接続 Y |
``````

ユーザ確認や調整をしてから、進む前に行います。

**出力** : コンポーネントの構成リストの確認

### フェーズ3:設計&明確化の質問

**ゴール** : 各コンポーネントを詳細に指定します。実装前の全てのアンビギュリティを解決します。

プランの各コンポーネントタイプについては、対象設計の質問を聞いてください。コンポーネントタイプ別にグループ化された質問を提示してください。 続行する前に回答を待ってください。

**スキル:**

- ユーザーの質問は、このスキルをトリガーする必要がありますか?
- 知識ドメインがカバーするのは?
- 詳細なコンテンツの参照ファイルを含める必要がありますか?
- スキルがユーザーを最初に受けるアクションを表す場合: 引数が受け入れられ、どのようなツールが必要か? (読み書き、バッシュ、グレップなど)

**エージェント:**

- 要求される場合、各エージェントが積極的にまたはのみトリガーするべき?
- どのようなツールが必要?
- 出力形式は?

**ホック:**

- どのイベント?(PreToolUse、PostToolUse、 Stop、SessionStartなど)
- どのような動作 — 検証、ブロック、変更、コンテキストの追加?
- コマンドベース(決定スクリプト)またはコマンドベース(LLM-driven)

**MCP サーバー:**

- サーバタイプとは?(ローカルでは、OSA、REST APIのHTTPでホストされているSSE)
- 認証方法とは?
- どのようなツールが露出されるべきか?

ユーザーが「自分が一番だと思うもの」と言ったら、特定の勧告を提供し、明示的な確認を得る。

**出力** : コンポーネント毎に詳細仕様

### フェーズ4:実装

**ゴール** : 最適な慣行に従ってすべてのプラグインファイルを作成します。

**業務の順序:**

1. プラグインディレクトリ構造を作成する
2. 作成する `plugin.json` マニフェスト
3. 各コンポーネントを作成する(`references/component-schemas.md`を参照してください)
4. プラグインを文書化する `README.md` を作成する

**実施ガイドライン:**

- **スキル** 進行性開示: lean SKILL.md ボディ (3,000 ワード未満), 詳細なコンテンツ `references/` . フロントマッターの説明は、特定のトリガーフレーズで 3 人目でなければなりません。スキル ボディは、ユーザーがメッセージではなく、指示として記述する - 何をするかについてそれらを書きます。
- **エージェント** トリガー条件を示す `&lt;example>` ブロックで説明が必要です。, マークダウンボディのシステムプロンプト.
- **ホック** config は `hooks/hooks.json` で行きます。 `${CLAUDE_PLUGIN_ROOT}` をスクリプトパスに使用します。複雑なロジックのプロンプトベースのホックを優先します。
- **MCP の設定** プラグインのルートで`.mcp.json`に行きます。 `${CLAUDE_PLUGIN_ROOT}`を使用してローカルサーバーパス。 ドキュメントはREADMEでエンボス変数が必要です。

### フェーズ5:レビュー&パッケージ

**ゴール** : 完成したプラグインを配信します。

1. 作成されたものをまとめる — 各コンポーネントとその目的をリストする
2. ユーザーがどんな調整を望んでいるか尋ねて下さい
3. プラグイン構造をチェックするには、`claude plugin validate &lt;path-to-plugin-json>`を実行します。このコマンドが利用できなくなった場合(例えば、Cowork内で実行するとき)、手動で構造を確認します。
   - `.claude-plugin/plugin.json` 有効な JSON を少なくとも `name` フィールドに格納する
   - `name` フィールドは、kebab-case(文字、数字、ハイフンのみ)です。
   - プラグイン(`commands/`、`skills/`、`agents/`、`hooks/`)で参照されるコンポーネントディレクトリは、実際に存在すると予想されるフォーマットのファイルを含む - `.md` for commands/skills/agents , `.json` ホックのための
   - 各スキルサブディレクトリには `SKILL.md` が含まれています。
   - 何が渡されたのか、そして何がなかったのかを報告して下さい、CLIバリデータが同じように

   続行する前にエラーを修正します。
4. パッケージは`.plugin`ファイルとして:

``````text
cd /path/to/plugin-dir && zip -r /tmp/plugin-name.plugin . -x "*.DS_Store" && cp /tmp/plugin-name.plugin /path/to/outputs/plugin-name.plugin
``````

> **重要** : zipを必ず作成します。 `/tmp/` 最初に出力フォルダにコピーします。 出力フォルダに直接書き込むと、許可が失敗する場合があります。

> **ナンパニング** : プラグイン名は`plugin.json`から`.plugin`ファイル(例えば、名前が`code-reviewer`の場合、出力`code-reviewer.plugin`)にしてください。

`.plugin` ファイルは、ユーザーがファイルを閲覧し、ボタンを押してプラグインを受け入れることができるリッチプレビューとしてチャットに表示されます。

## 推奨事項

- **小さな小さじをスタート** : コンポーネントの最小限の有効セットから始めます。1つのよく作られたスキルを持つプラグインは、ハーフベークされたコンポーネントが5つ以上あるものよりも便利です。
- **スキルの進歩的開示** : SKILL.mdのコア知識、詳細な参考資料 `references/` 、働く例の `examples/` .
- **明確なトリガーフレーズ** : スキルの説明には、特定のフレーズのユーザが言うべきだ。エージェントの説明には、`&lt;example>`ブロックが含まれる。
- **スキルはClaudeのためにあります** : 読み込むための文書ではなく、Claudeの指示としてスキルボディコンテンツを記述します。
- **浸透的なライティングスタイル** : スキル(「設定ファイルを表示する」ではなく、動詞ファーストの指示を使用してください。)
- **ポータビリティ** : 常に使用 `${CLAUDE_PLUGIN_ROOT}` 逆にプラグインパスの場合、決してハードコードされたパスしません。
- **セキュリティ** : 認証情報、HTTPS をリモートサーバに使用し、少なくとも優先ツールアクセス。

## 補足資料

- **`references/component-schemas.md`** — コンポーネントタイプ(スキル、エージェント、ホック、MCP、レガシーコマンド、CONNECTORS.md)の詳細なフォーマット仕様
- **`references/example-plugins.md`** — 異なる複雑性レベルの3つの完全な例のプラグイン構造

---

<details>
<summary>原文を開く</summary>

````text
---
name: create-cowork-plugin
description: >
  Guide users through creating a new plugin from scratch in a cowork session.
  Use when users want to create a plugin, build a plugin, make a new plugin, develop a plugin, scaffold a plugin, start a plugin from scratch, or design a plugin.
  This skill requires Cowork mode with access to the outputs directory for delivering the final .plugin file.
compatibility: Requires Cowork desktop app environment with access to the outputs directory for delivering .plugin files.
---

# Create Cowork Plugin

Build a new plugin from scratch through guided conversation. Walk the user through discovery, planning, design, implementation, and packaging — delivering a ready-to-install `.plugin` file at the end.

## Overview

A plugin is a self-contained directory that extends Claude's capabilities with skills, agents, hooks, and MCP server integrations. This skill encodes the full plugin architecture and a five-phase workflow for creating one conversationally.

The process:

1. **Discovery** — understand what the user wants to build
2. **Component Planning** — determine which component types are needed
3. **Design & Clarifying Questions** — specify each component in detail
4. **Implementation** — create all plugin files
5. **Review & Package** — deliver the `.plugin` file

> **Nontechnical output**: Keep all user-facing conversation in plain language. Do not expose implementation details like file paths, directory structures, or schema fields unless the user asks. Frame everything in terms of what the plugin will do.

## Plugin Architecture

### Directory Structure

Every plugin follows this layout:

```
plugin-name/
├── .claude-plugin/
│   └── plugin.json           # Required: plugin manifest
├── skills/                   # Skills (subdirectories with SKILL.md)
│   └── skill-name/
│       ├── SKILL.md
│       └── references/
├── agents/                   # Subagent definitions (.md files)
├── .mcp.json                 # MCP server definitions
└── README.md                 # Plugin documentation
```

> **Legacy `commands/` format**: Older plugins may include a `commands/` directory with single-file `.md` slash commands. This format still works, but new plugins should use `skills/*/SKILL.md` instead — the Cowork UI presents both as a single "Skills" concept, and the skills format supports progressive disclosure via `references/`.

**Rules:**

- `.claude-plugin/plugin.json` is always required
- Component directories (`skills/`, `agents/`) go at the plugin root, not inside `.claude-plugin/`
- Only create directories for components the plugin actually uses
- Use kebab-case for all directory and file names

### plugin.json Manifest

Located at `.claude-plugin/plugin.json`. Minimal required field is `name`.

```json
{
  "name": "plugin-name",
  "version": "0.1.0",
  "description": "Brief explanation of plugin purpose",
  "author": {
    "name": "Author Name"
  }
}
```

**Name rules:** kebab-case, lowercase with hyphens, no spaces or special characters.
**Version:** semver format (MAJOR.MINOR.PATCH). Start at `0.1.0`.

Optional fields: `homepage`, `repository`, `license`, `keywords`.

Custom component paths can be specified (supplements, does not replace, auto-discovery):

```json
{
  "commands": "./custom-commands",
  "agents": ["./agents", "./specialized-agents"],
  "hooks": "./config/hooks.json",
  "mcpServers": "./.mcp.json"
}
```

### Component Schemas

Detailed schemas for each component type are in `references/component-schemas.md`. Summary:

| Component                          | Location            | Format                      |
| ---------------------------------- | ------------------- | --------------------------- |
| Skills                             | `skills/*/SKILL.md` | Markdown + YAML frontmatter |
| MCP Servers                        | `.mcp.json`         | JSON                        |
| Agents (uncommonly used in Cowork) | `agents/*.md`       | Markdown + YAML frontmatter |
| Hooks (rarely used in Cowork)      | `hooks/hooks.json`  | JSON                        |
| Commands (legacy)                  | `commands/*.md`     | Markdown + YAML frontmatter |

This schema is shared with Claude Code's plugin system, but you're creating a plugin for Claude Cowork, a desktop app for doing knowledge work.
Cowork users will usually find skills the most useful. **Scaffold new plugins with `skills/*/SKILL.md` — do not create `commands/` unless the user explicitly needs the legacy single-file format.**

### Customizable plugins with `~~` placeholders

> **Do not use or ask about this pattern by default.** Only introduce `~~` placeholders if the user explicitly says they want people outside their organization to use the plugin.
> You can mention this is an option if it seems like the user wants to distribute the plugin externally, but do not proactively ask about this with AskUserQuestion.

When a plugin is intended to be shared with others outside their company, it might have parts that need to be adapted to individual users.
You might need to reference external tools by category rather than specific product (e.g., "project tracker" instead of "Jira").
When sharing is needed, use generic language and mark these as requiring customization with two tilde characters such as `create an issue in ~~project tracker`.
If used any tool categories, write a `CONNECTORS.md` file at the plugin root to explain:

```markdown
# Connectors

## How tool references work

Plugin files use `~~category` as a placeholder for whatever tool the user
connects in that category. Plugins are tool-agnostic — they describe
workflows in terms of categories rather than specific products.

## Connectors for this plugin

| Category        | Placeholder         | Options                         |
| --------------- | ------------------- | ------------------------------- |
| Chat            | `~~chat`            | Slack, Microsoft Teams, Discord |
| Project tracker | `~~project tracker` | Linear, Asana, Jira             |
```

### ${CLAUDE_PLUGIN_ROOT} Variable

Use `${CLAUDE_PLUGIN_ROOT}` for all intra-plugin path references in hooks and MCP configs. Never hardcode absolute paths.

## Guided Workflow

When you ask the user something, use AskUserQuestion. Don't assume "industry standard" defaults are correct. Note: AskUserQuestion always includes a Skip button and a free-text input box for custom answers, so do not include `None` or `Other` as options.

### Phase 1: Discovery

**Goal**: Understand what the user wants to build and why.

Ask (only what is unclear — skip questions if the user's initial request already answers them):

- What should this plugin do? What problem does it solve?
- Who will use it and in what context?
- Does it integrate with any external tools or services?
- Is there a similar plugin or workflow to reference?

Summarize understanding and confirm before proceeding.

**Output**: Clear statement of plugin purpose and scope.

### Phase 2: Component Planning

**Goal**: Determine which component types the plugin needs.

Based on the discovery answers, determine:

- **Skills** — Does it need specialized knowledge that Claude should load on-demand, or user-initiated actions? (domain expertise, reference schemas, workflow guides, deploy/configure/analyze/review actions)
- **MCP Servers** — Does it need external service integration? (databases, APIs, SaaS tools)
- **Agents (uncommon)** — Are there autonomous multi-step tasks? (validation, generation, analysis)
- **Hooks (rare)** — Should something happen automatically on certain events? (enforce policies, load context, validate operations)

Present a component plan table, including component types you decided not to create:

```
| Component | Count | Purpose |
|-----------|-------|---------|
| Skills    | 3     | Domain knowledge for X, /do-thing, /check-thing |
| Agents    | 0     | Not needed |
| Hooks     | 1     | Validate writes |
| MCP       | 1     | Connect to service Y |
```

Get user confirmation or adjustments before proceeding.

**Output**: Confirmed list of components to create.

### Phase 3: Design & Clarifying Questions

**Goal**: Specify each component in detail. Resolve all ambiguities before implementation.

For each component type in the plan, ask targeted design questions. Present questions grouped by component type. Wait for answers before proceeding.

**Skills:**

- What user queries should trigger this skill?
- What knowledge domains does it cover?
- Should it include reference files for detailed content?
- If the skill represents a user-initiated action: what arguments does it accept, and what tools does it need? (Read, Write, Bash, Grep, etc.)

**Agents:**

- Should each agent trigger proactively or only when requested?
- What tools does it need?
- What should the output format be?

**Hooks:**

- Which events? (PreToolUse, PostToolUse, Stop, SessionStart, etc.)
- What behavior — validate, block, modify, add context?
- Prompt-based (LLM-driven) or command-based (deterministic script)?

**MCP Servers:**

- What server type? (stdio for local, SSE for hosted with OAuth, HTTP for REST APIs)
- What authentication method?
- What tools should be exposed?

If the user says "whatever you think is best," provide specific recommendations and get explicit confirmation.

**Output**: Detailed specification for every component.

### Phase 4: Implementation

**Goal**: Create all plugin files following best practices.

**Order of operations:**

1. Create the plugin directory structure
2. Create `plugin.json` manifest
3. Create each component (see `references/component-schemas.md` for exact formats)
4. Create `README.md` documenting the plugin

**Implementation guidelines:**

- **Skills** use progressive disclosure: lean SKILL.md body (under 3,000 words), detailed content in `references/`. Frontmatter description must be third-person with specific trigger phrases. Skill bodies are instructions FOR Claude, not messages to the user — write them as directives about what to do.
- **Agents** need a description with `<example>` blocks showing triggering conditions, plus a system prompt in the markdown body.
- **Hooks** config goes in `hooks/hooks.json`. Use `${CLAUDE_PLUGIN_ROOT}` for script paths. Prefer prompt-based hooks for complex logic.
- **MCP configs** go in `.mcp.json` at plugin root. Use `${CLAUDE_PLUGIN_ROOT}` for local server paths. Document required env vars in README.

### Phase 5: Review & Package

**Goal**: Deliver the finished plugin.

1. Summarize what was created — list each component and its purpose
2. Ask if the user wants any adjustments
3. Run `claude plugin validate <path-to-plugin-json>` to check the plugin structure. If this command is unavailable (e.g., when running inside Cowork), verify the structure manually:
   - `.claude-plugin/plugin.json` exists and contains valid JSON with at least a `name` field
   - The `name` field is kebab-case (lowercase letters, numbers, and hyphens only)
   - Any component directories referenced by the plugin (`commands/`, `skills/`, `agents/`, `hooks/`) actually exist and contain files in the expected formats — `.md` for commands/skills/agents, `.json` for hooks
   - Each skill subdirectory contains a `SKILL.md`
   - Report what passed and what didn't, the same way the CLI validator would

   Fix any errors before proceeding.
4. Package as a `.plugin` file:

```bash
cd /path/to/plugin-dir && zip -r /tmp/plugin-name.plugin . -x "*.DS_Store" && cp /tmp/plugin-name.plugin /path/to/outputs/plugin-name.plugin
```

> **Important**: Always create the zip in `/tmp/` first, then copy to the outputs folder. Writing directly to the outputs folder may fail due to permissions.

> **Naming**: Use the plugin name from `plugin.json` for the `.plugin` file (e.g., if name is `code-reviewer`, output `code-reviewer.plugin`).

The `.plugin` file will appear in the chat as a rich preview where the user can browse the files and accept the plugin by pressing a button.

## Best Practices

- **Start small**: Begin with the minimum viable set of components. A plugin with one well-crafted skill is more useful than one with five half-baked components.
- **Progressive disclosure for skills**: Core knowledge in SKILL.md, detailed reference material in `references/`, working examples in `examples/`.
- **Clear trigger phrases**: Skill descriptions should include specific phrases users would say. Agent descriptions should include `<example>` blocks.
- **Skills are for Claude**: Write skill body content as instructions for Claude to follow, not documentation for the user to read.
- **Imperative writing style**: Use verb-first instructions in skills ("Parse the config file," not "You should parse the config file").
- **Portability**: Always use `${CLAUDE_PLUGIN_ROOT}` for intra-plugin paths, never hardcoded paths.
- **Security**: Use environment variables for credentials, HTTPS for remote servers, least-privilege tool access.

## Additional Resources

- **`references/component-schemas.md`** — Detailed format specifications for every component type (skills, agents, hooks, MCP, legacy commands, CONNECTORS.md)
- **`references/example-plugins.md`** — Three complete example plugin structures at different complexity levels
````

</details>
