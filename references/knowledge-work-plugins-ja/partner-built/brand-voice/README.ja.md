# ブランドの表現方針の案内

[総合目次](../../README.md) ｜ [ブランドの表現方針](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/brand-voice/README.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/brand-voice/README.md`

# ブランドボイスプラグイン

A [トライベAI](https://tribe.ai) Claude・コワークのプラグイン。コワーキング・ローンチ・パートナーとして構築

企業がどこにも、認識できないというブランド知識は、ほとんどなく、どこにでも生きています。2022年、Confluenceページでは、最終ブランド以来のアップデートが誰もいないし、その理由から十分な数人のシニアの本能は知っているのです。セールス担当者がAIと新しい雇用でアウトリーチを生成しているとき、それはまさに失われたことです。

ブランドボイスは、分散型ブランド素材を強制可能なAIガードレールに変えます。Confluence、Google Drive、Box、SharePoint、Slack、Gong、Granolaなどを検索して、貴社が実際にどのように通信するかを発見し、LMLreadyブランドのガイドラインを作成し、AI生成されたコンテンツのあらゆる部分を検証します。Claudeは単なる高速ではありません。あなたのような書き込みです。

## 仕様

### 1. ブランドディスカバリー
ブランドの知識は、Notion、Confluence、Google Drive、Gong、Slack、および販売コールの年々に埋め込まれ、成績証明書を満たしています。 ブランドボイスは、すべての機能で検索します。スタイルガイド、ピッチデッキ、メールテンプレート、トランスクリプト、デザインシステム、そして、最も強いブランド信号を1つに、現在の真実のソースに蒸留します。 実際に3年前からスタイルガイドが言うべきかではなく、あなたの最高の人々がどのように伝えるかを根拠にしました。

**コマンドをスラッシュ:** `/brand-voice:discover-brand`

``````text
/ブランドボイス:ディスカバーブランド
/brand-voice:discover-brand アシム株式会社
``````

### 2. ガイドラインの生成
LLM 対応ガイドラインに材料を合成:音声柱、トーンパラメータ、Claude が明確な動作境界を与える「We Are / We Are Not」フレームワーク、および実際の企業言語を反映した用語基準 - は、インスピレーションのコピーではなく。ベテランのチームをオンブランドに保つ同じガードレールは、3ヶ月ではなく1週間で品質コンテンツを生成します。

**コマンドをスラッシュ:** `/brand-voice:generate-guidelines`

``````text
/ブランドボイス:生成ガイドライン
/brand-voice:generate-guidelines 発見報告と3つのPDFから
``````

### 3. ブランドボイス強化
AI 生成されたコンテンツのあらゆる部分 — セールスメール、提案、マーケティングページ、プレスリリース — スタートからガイドラインに書かれています。 ボイスは、フォームファリティ、エネルギー、および技術的な深さがコールドメールと企業提案対のために自動的に適応します。 LinkedIn 投稿。 トーンドリフトと配置ギャップは、見込み客や投資家に達する前にキャッチされます。

**コマンドをスラッシュ:** `/brand-voice:enforce-voice`

``````text
/brand-voice:enforce-voice ミッドマーケットSaaS企業で販売のVPに冷たいメールをドラッグ
/brand-voice:enforce-voice LinkedIn 投稿を新しい機能に公開
``````

### 質問を開く
プラグインが曖昧さに遭遇したとき、それは解決できません - 文書の競合、ガイドラインの欠落、および対. 練習されたブランドの利息 - それはチームディスカッションのための質問を開きます。すべての質問には、エージェントの勧告、デッドエンドではなく「確認またはオーバーライド」の相互作用にアンビグティを回すが含まれます。

## MCPコネクタ

| コネクタ | URL | 目的 |
|-----------|-----|---------|
| **Notion** | `https://mcp.notion.com/mcp` | ディスカバリー・バックボーン — Google Drive、SharePoint、OneDrive、Slack、Jira を横断して実現。また、出力ガイドラインも保存します。 |
| **アトラスティアン** | `https://mcp.atlassian.com/v1/mcp` | ディープコンフルエンス検索+アトラスシャンハイビ企業のためのJiraコンテキスト |
| **箱箱箱箱** | `https://mcp.box.com` | クラウドファイルストレージ — オフィシャルブランドドキュメント、共有デッキ、スタイルガイドがここに住んでいることが多い |
| **Microsoft 365 の** | `https://microsoft365.mcp.claude.com/mcp` | SharePoint、OneDrive、Outlook、チーム — 企業文書ストレージとメールテンプレート |
| **フィクションマ** | `https://mcp.figma.com/mcp` | ブランドデザインシステム — カラー、タイポグラフィ、デザイントークンは音声を通知 |
| **ガング** | `https://mcp.gong.io/mcp` | エンタープライズ会話インテリジェンス — セールスコールのトランスクリプトと分析 |
| **グランオラ** | `https://mcp.granola.ai/mcp` | 会議インテリジェンス — 売上、顧客、戦略会議の成績とメモ |

### ネイティブインテグレーション

これらのプラットフォームは、MCP コネクタがインストールされていないネイティブの Claude 統合です。Claude Desktop または Cowork で接続するツールとして利用できます。

| 統合統合 | 目的 |
|-------------|---------|
| **Google Drive** | シェアされたブランド文書、スタイルガイド、マーケティング資料、Googleドキュメントとスライド |
| **Slack** | ブランドディスカッション、チャンネル検索、ピン留めブランドガイドライン、非公式ボイスパターン |

## 最初の手順

1. プラグインをインストールし、Claude Coworkを開く
2. 少なくとも1つのプラットフォームを接続します(Notionは推奨します。Googleドライブ、SharePoint、Slack、Jiraを横断しています)
3. Run `/brand-voice:discover-brand` — クラウデは、ブランド素材の接続されたナレッジベースを自動的に検索
4. 発見レポートからガイドラインの耐久性のあるセットを生成するために `/brand-voice:generate-guidelines`を実行します
5. 利用条件 `/brand-voice:enforce-voice` コンテンツを作成するとき — 販売メール、提案、LinkedIn投稿、顧客対応のあらゆるもの

必要に応じて特定の文書でClaudeを指すこともできます。 どちらの方法でも、プロセスを通したまま歩くことができます。

現在は、個々のレベルでのブランディングをしています。チーム全体で実施されるのは、すぐにです。

### プロジェクト設定

コピー `settings/brand-voice.local.md.example` に へ へ `.claude/brand-voice.local.md` 貴社のプロジェクトに、貴社名、有効化プラットフォーム、既知のブランド素材の場所を記入します。

## ファイル構造

``````text
├── .claude-plugin/ ・・・
│ └── plugin.json # プラグインマニフェスト
├──.mcp.json #7 MCP サーバー接続
├── README.md(練語版)
├──エージェント/
│ ├── 発見・ブランド・md # 自動プラットフォーム検索エージェント
│ ├──コンテンツ・ジェネレーションズMd # ブランドを合わせたコンテンツ制作
│ ├── 会話解析.md # セールスコールの成績表分析
│ ├── ドキュメント解析.md # ブランド文書解析
│ └──品質・安心・安全・安全・安心・安全・安全・安全・安心・安全・安全・安全・安心・安心・安全・安全・安心・安心・安全・安心・安全・安全・安心・安心・安全・安全・安全・安心・安心・
├── コマンド/
│ ├── 発見・ブランド・Md # /ブランド・ボイス:ディスカバー・ブランド
│ ├── enforce-voice.md # /brand-voice:enforce-voice
│ └── 生成-guidelines.md # /ブランド-voice:generate-guidelines
├──設定/
│ └── ブランド・ボイス.local.md.example # Per-project 設定テンプレート
└──スキル/
    ├── 発見・ブランド/
    │ ├──SKILL.md # ディスカバリー・オーケストラ
    │ └── リファレンス/
    │ ├── 検索戦略.md # プラットフォーム固有のクエリパターン
    │ └── ソースランキング.md # ランキングアルゴリズムとカテゴリ
    ├── ブランド・ボイス・エンフォースメント/
    │ ├── SKILL.md # 執行のオーケストレーション
    │ └── リファレンス/
    │ ├── 前例.md # コンテンツ型変換例
    │ └── 声優のトーンフレックス # 「We Are / We Are Not」+トーンマトリックス
    └──ガイドライン・世代別
        ├──SKILL.md # ジェネレーションオーケストレーション
        └──参考文献/
            ├──自信スコアリング.md # スコアリング方法論
            └──ガイドラインテンプレート # フル出力テンプレート
``````

## 建築設計

**スキル** ドメインの知識とワークフローをオーケストする。ユーザの意図に基づいて自動的にアクティブにします。

**エージェント** プラットフォームの検索、文書の分析、トランスクリプトの解析、コンテンツの生成、品質検証など、重大な自律的な作業を処理します。

**コマンド** は、スキルワークフローをトリガーする明示的なユーザーエントリ ポイントです。

**主要な設計決定:**
- 音声は定数で、トーンの屈曲 — 執行のための明確な精神的なモデル
- ディスカバリーエージェントは、自動で説明できるが、実証済みの競合とその作業を示す
- 質問は機能ではなく、失敗です。すべての曖昧さには推奨事項が含まれています
- 進歩的開示 — フロントマッターはリーンで、SKILL.mdは焦点を合わせ、詳細は参照に住んでいます。
- ノクションAIは、フェデレーションされた発見エンジンとして検索 — 1つのAPIは、接続されたソースを介して8以上のプラットフォームを検索します
- Google Drive と Slack は、ネイティブの Claude 統合です。MCP コネクタは必要ありません。

---

<details>
<summary>原文を開く</summary>

````text
# Brand Voice Plugin

A [Tribe AI](https://tribe.ai) plugin for Claude Cowork. Built as a Cowork launch partner.

The brand knowledge that makes a company recognizable rarely lives anywhere useful. It's in a deck from 2022, a Confluence page no one's updated since the last rebrand, and the instincts of a few senior people who've been there long enough to just know. When sales reps are generating outreach with AI and new hires are producing content in their first week, that's exactly what gets lost.

Brand Voice transforms scattered brand materials into enforceable AI guardrails. It searches across Confluence, Google Drive, Box, SharePoint, Slack, Gong, and Granola to discover how your company actually communicates — then creates LLM-ready brand guidelines and validates every piece of AI-generated content against them. Claude doesn't just write faster. It writes like you.

## Features

### 1. Brand Discovery
Your brand knowledge is buried across Notion, Confluence, Google Drive, Gong, Slack, and years of sales calls and meeting transcripts. Brand Voice searches across all of it — style guides, pitch decks, email templates, transcripts, design systems — to distill your strongest brand signals into a single, current source of truth. Grounded in how your best people actually communicate, not just how a style guide from three years ago says you should.

**Slash Command:** `/brand-voice:discover-brand`

```
/brand-voice:discover-brand
/brand-voice:discover-brand Acme Corp
```

### 2. Guideline Generation
Synthesizes your materials into LLM-ready guidelines: voice pillars, tone parameters, a "We Are / We Are Not" framework that gives Claude a clear operating boundary, and terminology standards that reflect real company language — not aspirational copy. The same guardrails that keep veteran teams on-brand mean new hires produce quality content in week one instead of month three.

**Slash Command:** `/brand-voice:generate-guidelines`

```
/brand-voice:generate-guidelines
/brand-voice:generate-guidelines from the discovery report and these 3 PDFs
```

### 3. Brand Voice Enforcement
Every piece of AI-generated content — sales emails, proposals, marketing pages, press releases — gets written against your guidelines from the start. Voice stays constant while tone flexes by context: formality, energy, and technical depth adapt automatically for cold emails vs. enterprise proposals vs. LinkedIn posts. Tone drift and positioning gaps get caught before they reach a prospect or investor.

**Slash Command:** `/brand-voice:enforce-voice`

```
/brand-voice:enforce-voice Draft a cold email to a VP of Sales at a mid-market SaaS company
/brand-voice:enforce-voice Write a LinkedIn post announcing our new feature
```

### Open Questions
When the plugin encounters ambiguity it can't resolve — conflicting documents, missing guidelines, stated vs. practiced brand divergence — it surfaces open questions for team discussion. Every question includes an agent recommendation, turning ambiguity into a "confirm or override" interaction rather than a dead end.

## MCP Connectors

| Connector | URL | Purpose |
|-----------|-----|---------|
| **Notion** | `https://mcp.notion.com/mcp` | Discovery backbone — federates across connected Google Drive, SharePoint, OneDrive, Slack, Jira. Also stores output guidelines. |
| **Atlassian** | `https://mcp.atlassian.com/v1/mcp` | Deep Confluence search + Jira context for Atlassian-heavy enterprises |
| **Box** | `https://mcp.box.com` | Cloud file storage — official brand docs, shared decks, and style guides often live here |
| **Microsoft 365** | `https://microsoft365.mcp.claude.com/mcp` | SharePoint, OneDrive, Outlook, Teams — enterprise document storage and email templates |
| **Figma** | `https://mcp.figma.com/mcp` | Brand design systems — color, typography, design tokens inform voice |
| **Gong** | `https://mcp.gong.io/mcp` | Enterprise conversation intelligence — sales call transcripts and analysis |
| **Granola** | `https://mcp.granola.ai/mcp` | Meeting intelligence — transcripts and notes from sales, customer, and strategy meetings |

### Native Integrations

These platforms are native Claude integrations — no MCP connector install needed. They are available as tools when the user connects them in Claude Desktop or Cowork.

| Integration | Purpose |
|-------------|---------|
| **Google Drive** | Shared brand documents, style guides, marketing materials, Google Docs and Slides |
| **Slack** | Brand discussions, channel searches, pinned brand guidelines, informal voice patterns |

## Quick Start

1. Install the plugin and open Claude Cowork
2. Connect at least one platform (Notion recommended — it federates across Google Drive, SharePoint, Slack, and Jira)
3. Run `/brand-voice:discover-brand` — Claude searches your connected knowledge bases for brand materials automatically
4. Run `/brand-voice:generate-guidelines` to produce a durable set of guidelines from the discovery report
5. Use `/brand-voice:enforce-voice` when creating content — sales emails, proposals, LinkedIn posts, anything customer-facing

You can also point Claude at specific documents if you prefer. Either way, it walks you through the process.

Brand Voice currently works at the individual level — team-wide enforcement is coming soon.

### Per-Project Settings

Copy `settings/brand-voice.local.md.example` to `.claude/brand-voice.local.md` in your project and fill in your company name, enabled platforms, and known brand material locations.

## File Structure

```
├── .claude-plugin/
│   └── plugin.json                              # Plugin manifest
├── .mcp.json                                    # 7 MCP server connections
├── README.md
├── agents/
│   ├── discover-brand.md                        # Autonomous platform search agent
│   ├── content-generation.md                    # Brand-aligned content creation
│   ├── conversation-analysis.md                 # Sales call transcript analysis
│   ├── document-analysis.md                     # Brand document parsing
│   └── quality-assurance.md                     # Compliance and open questions audit
├── commands/
│   ├── discover-brand.md                        # /brand-voice:discover-brand
│   ├── enforce-voice.md                         # /brand-voice:enforce-voice
│   └── generate-guidelines.md                   # /brand-voice:generate-guidelines
├── settings/
│   └── brand-voice.local.md.example             # Per-project settings template
└── skills/
    ├── discover-brand/
    │   ├── SKILL.md                             # Discovery orchestration
    │   └── references/
    │       ├── search-strategies.md             # Platform-specific query patterns
    │       └── source-ranking.md                # Ranking algorithm and categories
    ├── brand-voice-enforcement/
    │   ├── SKILL.md                             # Enforcement orchestration
    │   └── references/
    │       ├── before-after-examples.md         # Content type transformation examples
    │       └── voice-constant-tone-flexes.md    # "We Are / We Are Not" + tone matrix
    └── guideline-generation/
        ├── SKILL.md                             # Generation orchestration
        └── references/
            ├── confidence-scoring.md            # Scoring methodology
            └── guideline-template.md            # Full output template
```

## Architecture

**Skills** provide domain knowledge and orchestrate workflows. They activate automatically based on user intent.

**Agents** handle heavy autonomous work — searching platforms, analyzing documents, parsing transcripts, generating content, and validating quality.

**Commands** are explicit user entry points that trigger the skill workflows.

**Key design decisions:**
- Voice is constant, tone flexes — a clear mental model for enforcement
- Discovery agent is autonomous but accountable — shows its work with provenance and conflicts
- Open questions are a feature, not a failure — every ambiguity includes a recommendation
- Progressive disclosure — frontmatter is lean, SKILL.md is focused, detail lives in references/
- Notion AI Search as federated discovery engine — one API searches 8+ platforms via connected sources
- Google Drive and Slack are native Claude integrations — no MCP connector needed
````

</details>
