# 知識業務向けプラグインの概要

[総合目次](README.md) ｜ [リポジトリ共通資料](common.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/README.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`README.md`

# 知識労働のためのプラグイン集

> [!IMPORTANT]
> **このリポジトリで公開しているのは、Anthropic独自のプラグインです。** `.claude-plugin/marketplace.json` にClaude用プラグインのすべてが載っているわけではありません。プラグインは [claude.ai/plugins](https://claude.ai/plugins) から探せます。自作のプラグインは [claude.ai/directory/manage](https://claude.ai/directory/manage) から申請してください。このリポジトリではプルリクエストへの積極的な対応は行っていません。

Claudeを、あなたの職務やチーム、会社に詳しい専門家にするプラグインです。[Claude Cowork](https://claude.com/product/cowork) 向けに開発し、[Claude Code](https://claude.com/product/claude-code) にも対応しています。

## プラグインを使う理由

Coworkでは、目標を設定するとClaudeが専門性のある成果物を仕上げます。プラグインを使えば、作業の進め方、参照するツールやデータ、重要な業務の手順、使えるようにするスラッシュコマンドまで指定できます。チーム全体で成果の質と一貫性を高められます。

各プラグインは特定の職務に必要なスキル、コネクタ、スラッシュコマンド、サブエージェントをひとまとめにしています。初期状態でも、その職務を担う人をClaudeが支援するための土台になります。自社のツール、用語、手順に合わせて調整すれば、チーム専用に開発されたかのようにClaudeが働きます。

## プラグインマーケットプレイス

私たち自身の業務で生まれたアイデアを基に開発した11種類のプラグインをオープンソースで公開します。

|プラグイン|できること|コネクタ|
|---|---|---|
|**[仕事の整理](productivity/index.md)**|タスク、予定、日課、個人の前提情報を管理し、同じ説明を繰り返す時間を減らします。|Slack, Notion, Asana, Linear, Jira, Monday, ClickUp, Microsoft 365|
|**[営業](sales/index.md)**|見込み客の調査、商談の準備、案件の進捗確認、連絡文の下書き、競合対策資料の作成を支援します。|Slack, HubSpot, Close, Clay, ZoomInfo, Notion, Jira, Fireflies, Microsoft 365|
|**[顧客サポート](customer-support/index.md)**|問い合わせの分類、回答案の作成、専門担当への引継ぎ、顧客の背景調査、解決済みの問題のナレッジ記事化に対応します。|Slack, Intercom, HubSpot, Guru, Jira, Notion, Microsoft 365|
|**[プロダクト管理](product-management/index.md)**|仕様書の作成、ロードマップの策定、利用者調査の整理、関係者への進捗共有、競争環境の把握を支援します。|Slack, Linear, Asana, Monday, ClickUp, Jira, Notion, Figma, Amplitude, Pendo, Intercom, Fireflies|
|**[マーケティング](marketing/index.md)**|原稿の下書き、販促企画、ブランドの文体統一、競合情報の要約、複数の媒体を通じた成果報告に対応します。|Slack, Canva, Figma, HubSpot, Amplitude, Notion, Ahrefs, SimilarWeb, Klaviyo|
|**[法務](legal/index.md)**|契約の確認、秘密保持契約の一次審査、法令順守への対応、リスク評価、会議準備、定型回答の下書きを支援します。|Slack, Box, Egnyte, Jira, Microsoft 365|
|**[経理・財務](finance/index.md)**|仕訳の準備、勘定照合、財務諸表の作成、差異分析、決算管理、監査対応を支援します。|Snowflake, Databricks, BigQuery, Slack, Microsoft 365|
|**[データ分析](data/index.md)**|データを抽出、可視化、解釈します。SQL作成、統計分析、ダッシュボード構築、共有前の検証に対応します。|Snowflake, Databricks, BigQuery, Definite, Hex, Amplitude, Jira|
|**[社内横断検索](enterprise-search/index.md)**|一度の検索で社内のツールを横断し、メール、チャット、文書、Wikiから必要な情報を探します。|Slack, Notion, Guru, Jira, Asana, Microsoft 365|
|**[生命科学研究](bio-research/index.md)**|文献検索、ゲノム解析、標的の優先順位付けなどの前臨床研究ツールやデータベースと連携し、生命科学の初期研究開発を加速します。|PubMed, BioRender, bioRxiv, ClinicalTrials.gov, ChEMBL, Synapse, Wiley, Owkin, Open Targets, Benchling|
|**[Coworkプラグイン管理](cowork-plugin-management/index.md)**|組織固有のツールや業務手順に合わせ、プラグインを新規作成したり既存のものを調整したりします。|—|

Coworkから直接インストールする、GitHubで一覧を確認する、自分で作る、いずれの方法も選べます。

## 使い始める

### Cowork

[claude.com/plugins](https://claude.com/plugins/) からプラグインをインストールします。

### Claude Code

```bash
# 先にマーケットプレイスを追加
claude plugin marketplace add anthropics/knowledge-work-plugins

# 次に必要なプラグインをインストール
claude plugin install sales@knowledge-work-plugins
```

インストールすると自動で有効になります。状況に応じてスキルが起動し、セッション中に `/sales:call-prep` や `/data:write-query` などのスラッシュコマンドが使えるようになります。

## プラグインの仕組み

どのプラグインも共通の構造を持ちます。

```text
plugin-name/
├── .claude-plugin/plugin.json   # マニフェスト
├── .mcp.json                    # ツールとの接続設定
├── commands/                    # 明示的に呼び出すスラッシュコマンド
└── skills/                      # Claudeが自動的に参照する専門知識
```

- **スキル**には、Claudeが役立つ支援を行うために必要な専門知識、推奨事項、段階ごとの作業手順が書かれています。必要なときにClaudeが自動的に参照します。
- **コマンド**は利用者が明示的に呼び出す操作です。例として `/finance:reconciliation` や `/product-management:write-spec` があります。
- **コネクタ**は、[MCPサーバー](https://modelcontextprotocol.io/) を介して、顧客管理システム、プロジェクト管理ツール、データウェアハウス、デザインツールなど、仕事で使う外部ツールとClaudeをつなぎます。

各要素はMarkdownとJSONのファイルで構成され、コードの作成、インフラの準備、ビルドの手順は不要です。

## 自社向けに調整する

このプラグイン集は幅広く使える出発点です。実際の業務に合わせて調整すれば、さらに役立ちます。

- **コネクタを入れ替える**　`.mcp.json` を編集し、実際に利用するツールを指定します。
- **社内の前提情報を加える**　用語、組織構造、手順をスキルのファイルに書き込み、Claudeが業務の背景を把握できるようにします。
- **作業の流れを調整する**　一般的な手順を、チームが実際に行う手順に合わせて書き換えます。
- **新しいプラグインを作る**　まだ扱っていない職務や手順については、`cowork-plugin-management` を利用するか、上記の構造に沿ってプラグインを作ります。

チームでプラグインを作って共有するにつれ、Claudeは部門を横断する専門家になります。定義した前提が関連するやり取りのたびに反映されるので、責任者や管理者は手順を守らせる手間を減らし、改善により多くの時間を使えます。

## 貢献するには

このリポジトリではプルリクエストへの積極的な対応は行っていません。自作のプラグインを公開するには、[claude.ai/directory/manage](https://claude.ai/directory/manage) から申請してください。

---

<details>
<summary>原文を開く</summary>

````text
# Knowledge Work Plugins

> [!IMPORTANT]
> **This repository only hosts Anthropic's own plugins.** `.claude-plugin/marketplace.json` is not the list of all Claude plugins. Find plugins at [claude.ai/plugins](https://claude.ai/plugins) and submit yours at [claude.ai/directory/manage](https://claude.ai/directory/manage). Pull requests here are not actively maintained.

Plugins that turn Claude into a specialist for your role, team, and company. Built for [Claude Cowork](https://claude.com/product/cowork), also compatible with [Claude Code](https://claude.com/product/claude-code).

## Why Plugins

Cowork lets you set the goal and Claude delivers finished, professional work. Plugins let you go further: tell Claude how you like work done, which tools and data to pull from, how to handle critical workflows, and what slash commands to expose — so your team gets better and more consistent outcomes.

Each plugin bundles the skills, connectors, slash commands, and sub-agents for a specific job function. Out of the box, they give Claude a strong starting point for helping anyone in that role. The real power comes when you customize them for your company — your tools, your terminology, your processes — so Claude works like it was built for your team.

## Plugin Marketplace

We're open-sourcing 11 plugins built and inspired by our own work:

| Plugin | How it helps | Connectors |
|--------|-------------|------------|
| **[productivity](./productivity)** | Manage tasks, calendars, daily workflows, and personal context so you spend less time repeating yourself. | Slack, Notion, Asana, Linear, Jira, Monday, ClickUp, Microsoft 365 |
| **[sales](./sales)** | Research prospects, prep for calls, review your pipeline, draft outreach, and build competitive battlecards. | Slack, HubSpot, Close, Clay, ZoomInfo, Notion, Jira, Fireflies, Microsoft 365 |
| **[customer-support](./customer-support)** | Triage tickets, draft responses, package escalations, research customer context, and turn resolved issues into knowledge base articles. | Slack, Intercom, HubSpot, Guru, Jira, Notion, Microsoft 365 |
| **[product-management](./product-management)** | Write specs, plan roadmaps, synthesize user research, keep stakeholders updated, and track the competitive landscape. | Slack, Linear, Asana, Monday, ClickUp, Jira, Notion, Figma, Amplitude, Pendo, Intercom, Fireflies |
| **[marketing](./marketing)** | Draft content, plan campaigns, enforce brand voice, brief on competitors, and report on performance across channels. | Slack, Canva, Figma, HubSpot, Amplitude, Notion, Ahrefs, SimilarWeb, Klaviyo |
| **[legal](./legal)** | Review contracts, triage NDAs, navigate compliance, assess risk, prep for meetings, and draft templated responses. | Slack, Box, Egnyte, Jira, Microsoft 365 |
| **[finance](./finance)** | Prep journal entries, reconcile accounts, generate financial statements, analyze variances, manage close, and support audits. | Snowflake, Databricks, BigQuery, Slack, Microsoft 365 |
| **[data](./data)** | Query, visualize, and interpret datasets — write SQL, run statistical analysis, build dashboards, and validate your work before sharing. | Snowflake, Databricks, BigQuery, Definite, Hex, Amplitude, Jira |
| **[enterprise-search](./enterprise-search)** | Find anything across email, chat, docs, and wikis — one query across all your company's tools. | Slack, Notion, Guru, Jira, Asana, Microsoft 365 |
| **[bio-research](./bio-research)** | Connect to preclinical research tools and databases (literature search, genomics analysis, target prioritization) to accelerate early-stage life sciences R&D. | PubMed, BioRender, bioRxiv, ClinicalTrials.gov, ChEMBL, Synapse, Wiley, Owkin, Open Targets, Benchling |
| **[cowork-plugin-management](./cowork-plugin-management)** | Create new plugins or customize existing ones for your organization's specific tools and workflows. | — |

Install these directly from Cowork, browse the full collection here on GitHub, or build your own.

## Getting Started

### Cowork

Install plugins from [claude.com/plugins](https://claude.com/plugins/).

### Claude Code

```bash
# Add the marketplace first
claude plugin marketplace add anthropics/knowledge-work-plugins

# Then install a specific plugin
claude plugin install sales@knowledge-work-plugins
```

Once installed, plugins activate automatically. Skills fire when relevant, and slash commands are available in your session (e.g., `/sales:call-prep`, `/data:write-query`).

## How Plugins Work

Every plugin follows the same structure:

```
plugin-name/
├── .claude-plugin/plugin.json   # Manifest
├── .mcp.json                    # Tool connections
├── commands/                    # Slash commands you invoke explicitly
└── skills/                      # Domain knowledge Claude draws on automatically
```

- **Skills** encode the domain expertise, best practices, and step-by-step workflows Claude needs to give you useful help. Claude draws on them automatically when relevant.
- **Commands** are explicit actions you trigger (e.g., `/finance:reconciliation`, `/product-management:write-spec`).
- **Connectors** wire Claude to the external tools your role depends on — CRMs, project trackers, data warehouses, design tools, and more — via [MCP servers](https://modelcontextprotocol.io/).

Every component is file-based — markdown and JSON, no code, no infrastructure, no build steps.

## Making Them Yours

These plugins are generic starting points. They become much more useful when you customize them for how your company actually works:

- **Swap connectors** — Edit `.mcp.json` to point at your specific tool stack.
- **Add company context** — Drop your terminology, org structure, and processes into skill files so Claude understands your world.
- **Adjust workflows** — Modify skill instructions to match how your team actually does things, not how a textbook says to.
- **Build new plugins** — Use the `cowork-plugin-management` plugin or follow the structure above to create plugins for roles and workflows we haven't covered yet.

As your team builds and shares plugins, Claude becomes a cross-functional expert. The context you define gets baked into every relevant interaction, so leaders and admins can spend less time enforcing processes and more time improving them.

## Contributing

Pull requests to this repository are not actively maintained. To publish your own plugin, submit it at [claude.ai/directory/manage](https://claude.ai/directory/manage).
````

</details>
