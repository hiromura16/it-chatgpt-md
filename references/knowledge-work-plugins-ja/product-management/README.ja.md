# プロダクト管理の案内

[総合目次](../README.md) ｜ [プロダクト管理](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/product-management/README.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`product-management/README.md`

# プロダクト管理プラグイン

Anthropicのデスクトップ型AIエージェントアプリ [Cowork](https://claude.com/product/cowork) を主な利用環境として開発され、Claude Codeでも動作します。機能仕様の作成、ロードマップの管理、関係者との連絡、利用者調査の整理、競合分析、製品指標の追跡など、プロダクト管理業務の全体を扱います。

## インストール

```
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install product-management@knowledge-work-plugins
```

## できること

AIがプロダクト管理のパートナーとして次の仕事を支援します。

- **機能仕様・製品要求仕様書（PRD）**　課題の記述や機能のアイデアから、構成の整った製品要求仕様書を生成します。ユーザーストーリー、要件の優先順位付け、成功指標、対象範囲の管理を含みます。
- **ロードマップの計画**　製品ロードマップを作成・更新し、優先順位を見直します。「今・次・後で」の時期別、四半期のテーマ別、OKRに沿った形式に対応し、依存関係を整理できます。
- **関係者への報告**　経営層、開発者、顧客など、相手に合わせて近況報告を作成します。接続先のツールから情報を集め、毎週の報告作業を軽くします。
- **利用者調査の整理**　面談メモ、アンケート、問い合わせ記録から知見を整理します。テーマを特定し、利用者像を作り、改善の余地を根拠とともに示します。
- **競合分析**　競合を調査し、機能の比較、市場での位置付け、戦略への影響をまとめます。
- **指標の確認**　製品指標を分析して傾向を特定し、目標値と比べて行動に移せる知見を示します。
- **製品のアイデア出し**　鋭く問い返す議論の相手と一緒に課題を探り、案を出して、製品についての考えが厳しい条件でも成り立つかを検討します。「どうすれば〜できるか」（How Might We）、ジョブ理論、第一原理、機会と解決策のツリーなどを活用し、発想の幅を広げ、前提を検証し、戦略を探ります。

## コマンド

|コマンド|動作|
|---|---|
|`/write-spec`|課題の記述から機能仕様書またはPRDを書く|
|`/roadmap-update`|ロードマップの更新、作成、優先順位の変更を行う|
|`/stakeholder-update`|関係者への報告を作成する（週次、月次、製品公開時）|
|`/synthesize-research`|面談、アンケート、問い合わせ記録を基に利用者調査をまとめる|
|`/competitive-brief`|競合分析の要点をまとめる|
|`/metrics-review`|製品指標を確認・分析する|
|`/brainstorm`|製品のアイデア、課題領域、戦略上の問いについて対話しながら発想を広げる|

## スキル

|スキル|対象|
|---|---|
|`feature-spec`|PRDの構成、ユーザーストーリー、要件の分類、受入基準|
|`roadmap-management`|優先順位付けの手法（RICE、MoSCoW）、ロードマップの形式、依存関係の整理|
|`stakeholder-comms`|相手別の報告テンプレート、リスクの伝え方、意思決定の記録|
|`user-research-synthesis`|テーマ分析、親和図の作成、ペルソナの策定、改善機会の規模の見積もり|
|`competitive-analysis`|機能比較表、市場での位置付け、受注・失注の分析|
|`metrics-tracking`|製品指標の階層、目標設定（OKR）、ダッシュボードの設計、振り返りの頻度|
|`product-brainstorming`|発想のモード（課題探索、解決策の発想、仮定の検証、戦略）、プロダクト管理手法、進行の構成、議論の相手としての振る舞い|

## 作業例

### PRDを書く

```text
利用者　/write-spec
Claude　どの機能や課題を仕様にまとめますか？
利用者　大企業のお客様向けに、シングルサインオン（SSO）を追加したいです。
Claude　［対象ユーザー、制約、成功指標を質問］
Claude　［課題、ユーザーストーリー、要件、成功指標、未解決の質問を含むPRD全体を生成］
```

### 関係者への報告を準備する

```text
利用者　/stakeholder-update
Claude　報告の種類は何ですか？（週次、月次、公開時、随時）
利用者　経営陣向けの週次報告です。
Claude　［プロジェクト管理ツール、チャット、文書から情報を取得］
Claude　［進捗、決定事項、リスク、次の節目を含む経営陣向けの要約を作成］
```

### 利用者調査をまとめる

```text
利用者　/synthesize-research
Claude　どの調査をまとめますか？ 面談メモの貼り付けやファイルのアップロードのほか、
　　　　接続済みの参照元からの取得もできます。
利用者　［8件の面談記録を貼り付け］
Claude　［面談全体からテーマ、共通する傾向、知見を抽出］
Claude　［主な発見、利用者像、改善の余地、根拠をまとめた資料を作成］
```

### 製品のアイデアを出し合う

```text
利用者　/brainstorm 製品にAI検索を追加するべきでしょうか？
Claude　AI検索を検討する前に、現状の検索で利用者がどんな問題に直面しているか教えてください。
利用者　探し物が見つからないんです。「○○が見つからない」は問い合わせ件数で2番目です。
Claude　必要なものを発見しづらい問題ですね。検索技術以外にも原因が考えられます。掘り下げましょう。
Claude　［検索品質、情報設計、コンテンツの見つけやすさのどこに問題があるかを探る］
Claude　［分類の改善、AI検索、案内付きの画面遷移など、異なる5案を提示］
Claude　［前提を問い直し、最もリスクの高い前提を最小費用で検証する実験を提案］
```

### 競合分析

```text
利用者　/competitive-brief
Claude　分析したい競合や機能の領域はどこですか？
利用者　利用開始時の案内の流れを、当社と競合A社、競合B社で比較してください。
Claude　［各社の利用開始時の案内方法を調査］
Claude　［機能比較、強みと弱み、戦略への影響を含む概要を作成］
```

## データの参照元

> 見慣れない仮の表記がある場合や、接続済みのツールを確認したい場合は [CONNECTORS.md](CONNECTORS.md) を参照してください。

プロジェクト管理ツールと連絡用ツールを接続すると機能を活用できます。未接続の場合は背景情報を手動で渡してください。

**標準のMCP接続**

- チャット（Slack）でチームの状況や関係者のやり取りを確認
- プロジェクト管理（Linear、Asana、monday.com、ClickUp、Atlassian）でロードマップ連携、チケットの背景確認、進捗追跡
- ナレッジベース（Notion）で既存の仕様書、調査、議事録を確認
- デザイン（Figma）で設計の背景を確認し引継ぎを実施
- 製品分析（Amplitude、Pendo）で利用データ、指標、行動を分析
- 利用者の声（Intercom）から問い合わせ、機能要望、ユーザーとの会話を確認
- 会議の文字起こし（Fireflies）で議事録や議論の背景を確認

**追加の選択肢**

- 種類ごとの代替ツールは [CONNECTORS.md](CONNECTORS.md) を参照してください。

---

<details>
<summary>原文を開く</summary>

````text
# Product Management Plugin

A product management plugin primarily designed for [Cowork](https://claude.com/product/cowork), Anthropic's agentic desktop application — though it also works in Claude Code. Covers the full PM workflow: writing feature specs, managing roadmaps, communicating with stakeholders, synthesizing user research, analyzing competitors, and tracking product metrics.

## Installation

```
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install product-management@knowledge-work-plugins
```

## What It Does

This plugin gives you an AI-powered product management partner that can help with:

- **Feature Specs & PRDs** — Generate structured product requirements documents from a problem statement or feature idea. Includes user stories, requirements prioritization, success metrics, and scope management.
- **Roadmap Planning** — Create, update, and reprioritize your product roadmap. Supports Now/Next/Later, quarterly themes, and OKR-aligned formats with dependency mapping.
- **Stakeholder Updates** — Generate status updates tailored to your audience (executives, engineering, customers). Pulls context from connected tools to save you the weekly update grind.
- **User Research Synthesis** — Turn interview notes, survey data, and support tickets into structured insights. Identifies themes, builds personas, and surfaces opportunity areas with supporting evidence.
- **Competitive Analysis** — Research competitors and generate briefs with feature comparisons, positioning analysis, and strategic implications.
- **Metrics Review** — Analyze product metrics, identify trends, compare against targets, and surface actionable insights.
- **Product Brainstorming** — Explore problem spaces, generate ideas, and stress-test product thinking with a sharp sparring partner. Supports divergent ideation, assumption testing, and strategy exploration using frameworks like How Might We, Jobs-to-be-Done, First Principles, and Opportunity Solution Trees.

## Commands

| Command | What It Does |
|---|---|
| `/write-spec` | Write a feature spec or PRD from a problem statement |
| `/roadmap-update` | Update, create, or reprioritize your roadmap |
| `/stakeholder-update` | Generate a stakeholder update (weekly, monthly, launch) |
| `/synthesize-research` | Synthesize user research from interviews, surveys, and tickets |
| `/competitive-brief` | Create a competitive analysis brief |
| `/metrics-review` | Review and analyze product metrics |
| `/brainstorm` | Brainstorm a product idea, problem space, or strategic question with a thinking partner |

## Skills

| Skill | What It Covers |
|---|---|
| `feature-spec` | PRD structure, user stories, requirements categorization, acceptance criteria |
| `roadmap-management` | Prioritization frameworks (RICE, MoSCoW), roadmap formats, dependency mapping |
| `stakeholder-comms` | Update templates by audience, risk communication, decision documentation |
| `user-research-synthesis` | Thematic analysis, affinity mapping, persona development, opportunity sizing |
| `competitive-analysis` | Feature comparison matrices, positioning analysis, win/loss analysis |
| `metrics-tracking` | Product metrics hierarchy, goal setting (OKRs), dashboard design, review cadences |
| `product-brainstorming` | Brainstorming modes (problem exploration, solution ideation, assumption testing, strategy), PM frameworks, session structure, thinking partner behaviors |

## Example Workflows

### Writing a PRD

```
You: /write-spec
Claude: What feature or problem are you speccing out?
You: We need to add SSO support for enterprise customers
Claude: [Asks about target users, constraints, success metrics]
Claude: [Generates full PRD with problem statement, user stories, requirements, success metrics, open questions]
```

### Preparing a Stakeholder Update

```
You: /stakeholder-update
Claude: What type of update? (weekly, monthly, launch, ad-hoc)
You: Weekly update for the exec team
Claude: [Pulls context from project management tool, chat, and docs]
Claude: [Generates executive summary with progress, decisions, risks, and next milestones]
```

### Synthesizing User Research

```
You: /synthesize-research
Claude: What research do you want to synthesize? You can paste interview notes, upload files, or I can pull from connected sources.
You: [Pastes 8 interview transcripts]
Claude: [Identifies themes, patterns, and insights across interviews]
Claude: [Generates synthesis with key findings, personas, opportunity areas, and evidence]
```

### Brainstorming a Product Idea

```
You: /brainstorm Should we add AI-powered search to our product?
Claude: Before we jump to AI search — what problem are your users hitting with search today?
You: They can't find things. Support tickets about "can't find X" are our #2 category.
Claude: That's a discovery problem, not necessarily a search technology problem. Let me push on this...
Claude: [Explores whether the issue is search quality, information architecture, or content discoverability]
Claude: [Generates 5 distinct approaches ranging from better taxonomy to AI search to guided navigation]
Claude: [Challenges assumptions, suggests cheapest experiment to test the riskiest one]
```

### Competitive Analysis

```
You: /competitive-brief
Claude: Which competitor(s) or feature area do you want to analyze?
You: Compare our onboarding flow to [competitor A] and [competitor B]
Claude: [Researches competitor onboarding approaches]
Claude: [Generates brief with feature comparison, strengths/weaknesses, and strategic implications]
```

## Data Sources

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](CONNECTORS.md).

Connect your project management and communication tools for the best experience. Without them, provide context manually.

**Included MCP connections:**
- Chat (Slack) for team context and stakeholder threads
- Project tracker (Linear, Asana, monday.com, ClickUp, Atlassian) for roadmap integration, ticket context, and status tracking
- Knowledge base (Notion) for existing specs, research, and meeting notes
- Design (Figma) for design context and handoff
- Product analytics (Amplitude, Pendo) for usage data, metrics, and behavioral analysis
- User feedback (Intercom) for support tickets, feature requests, and user conversations
- Meeting transcription (Fireflies) for meeting notes and discussion context

**Additional options:**
- See [CONNECTORS.md](CONNECTORS.md) for alternative tools in each category
````

</details>
