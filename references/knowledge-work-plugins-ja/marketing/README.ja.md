# マーケティングの案内

[総合目次](../README.md) ｜ [マーケティング](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/marketing/README.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`marketing/README.md`

# マーケティングプラグイン

Anthropicのデスクトップ型AIエージェントアプリ [Cowork](https://claude.com/product/cowork) を主な利用環境として開発され、Claude Codeでも動作します。コンテンツ制作、キャンペーン計画、ブランドの語り口の管理、競合分析、成果報告を支援します。

## インストール

```bash
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install marketing@knowledge-work-plugins
```

## コマンド

|コマンド|説明|
|---|---|
|`/draft-content`|ブログ記事、SNS投稿、メールマガジン、ランディングページ、プレスリリース、事例紹介を下書きする|
|`/campaign-plan`|目標、媒体、コンテンツの公開予定、成功指標を含むキャンペーン企画書を作成する|
|`/brand-review`|ブランドの語り口、表記指針、中核となるメッセージと原稿を照合する|
|`/competitive-brief`|競合を調査し、市場での位置付けと訴求内容を比較する|
|`/performance-report`|主要指標、傾向、改善提案を含むマーケティングの成果報告書を作る|
|`/seo-audit`|キーワード調査、ページ内の分析、足りないコンテンツ、技術的な確認、競合比較を含む総合的なSEO監査を行う|
|`/email-sequence`|見込み客の育成、利用開始の案内、段階的に配信するキャンペーンなど、複数のメールの流れを設計し文面を作る|

## スキル

|スキル|説明|
|---|---|
|`content-creation`|コンテンツの種類別テンプレート、媒体に合う書き方、SEOの基礎、見出しの型、行動を促す呼びかけ（CTA）の指針|
|`campaign-planning`|キャンペーンの枠組み、媒体選択、公開予定の作成、予算配分、成功指標|
|`brand-voice`|ブランドの語り口の文書化、その特徴、口調の調整、表記指針の適用、用語管理|
|`competitive-analysis`|競合調査の手法、訴求内容の比較、不足コンテンツの分析、市場での位置付け、競合対策資料の作成|
|`performance-analytics`|媒体別の主要指標、報告のひな型、傾向分析、各接点の貢献度のモデル化、改善の枠組み|

## 作業例

### ブログ記事の下書き

```text
> /draft-content
種類　ブログ記事
テーマ　AIは企業間マーケティングをどう変えているか
読者　中堅SaaS企業のマーケティング責任者
主なメッセージ　AIは反復作業を短縮し、個々の顧客に合わせた対応を改善する。人の監督が必要。
文体　専門性が伝わり、親しみやすい
分量　1,200語
```

Claudeが、興味を引く見出し、読者を引き込む導入、整理された各節、SEOに配慮した小見出し、明確に行動を促す結びを含む記事案を作成します。

### キャンペーンを計画する

```text
> /campaign-plan
目標　新製品の発売に向けて500件の登録を獲得する
対象　大企業で技術面の意思決定を担う人
期間　6週間
予算　2万〜3万ドル
```

Claudeが、目標、対象層の分類、主要メッセージ、媒体戦略、週ごとの公開予定、追跡するKPIを含む企画書をまとめます。

### ブランド指針に照らしてコンテンツを確認する

```text
> /brand-review
［原稿を貼り付ける］
```

ローカル設定にブランドの表記指針があれば、Claudeが語り口、口調、用語、メッセージの柱に照らして原稿を確認します。未設定の場合は指針について質問するか、明快さ、一貫性、専門性について一般的な確認を行います。

## 設定

ブランドの語り口、表記指針、対象とするペルソナをローカルの設定ファイルに書いておくと、自社に合った結果が得られます。`/draft-content` や `/brand-review` などのコマンドを使うたびに指示しなくても、自動的にブランドの基準が適用されます。

## MCP連携

> 見慣れない仮の表記がある場合や、接続済みのツールを確認したい場合は [CONNECTORS.md](CONNECTORS.md) を参照してください。

次のMCPサーバーに対応しています。

- **Slack**　下書き、報告書、概要資料をチームと共有する
- **Canva**　デザイン素材を作成・編集する
- **Figma**　デザインファイルとブランド素材を参照する
- **HubSpot**　キャンペーンデータを取得し、連絡先を管理して、マーケティング自動化の状況を追う
- **Amplitude**　成果報告向けに製品分析と利用者の行動データを取得する
- **Notion**　企画書、表記指針、キャンペーン文書を参照する
- **Ahrefs**　SEOキーワード調査、被リンク分析、サイト監査を行う
- **Similarweb**　競合のサイト流入を分析し、市場水準と比較する
- **Klaviyo**　販促メールの連続配信やキャンペーンを下書きし、確認する
- **Supermetrics**　複数のプラットフォームから分析・報告用のマーケティングデータを取得する

---

<details>
<summary>原文を開く</summary>

````text
# Marketing Plugin

A marketing plugin primarily designed for [Cowork](https://claude.com/product/cowork), Anthropic's agentic desktop application — though it also works in Claude Code. Content creation, campaign planning, brand voice management, competitive analysis, and performance reporting.

## Installation

```bash
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install marketing@knowledge-work-plugins
```

## Commands

| Command | Description |
|---|---|
| `/draft-content` | Draft blog posts, social media, email newsletters, landing pages, press releases, and case studies |
| `/campaign-plan` | Generate a full campaign brief with objectives, channels, content calendar, and success metrics |
| `/brand-review` | Review content against your brand voice, style guide, and messaging pillars |
| `/competitive-brief` | Research competitors and generate a positioning and messaging comparison |
| `/performance-report` | Build a marketing performance report with key metrics, trends, and optimization recommendations |
| `/seo-audit` | Run a comprehensive SEO audit — keyword research, on-page analysis, content gaps, technical checks, and competitor comparison |
| `/email-sequence` | Design and draft multi-email sequences for nurture flows, onboarding, drip campaigns, and more |

## Skills

| Skill | Description |
|---|---|
| `content-creation` | Content type templates, writing best practices by channel, SEO fundamentals, headline formulas, and CTA guidance |
| `campaign-planning` | Campaign frameworks, channel selection, content calendar creation, budget allocation, and success metrics |
| `brand-voice` | Brand voice documentation, voice attributes, tone adaptation, style guide enforcement, and terminology management |
| `competitive-analysis` | Competitive research methodology, messaging comparison, content gap analysis, positioning, and battlecard creation |
| `performance-analytics` | Key metrics by channel, reporting templates, trend analysis, attribution modeling, and optimization frameworks |

## Example Workflows

### Drafting a Blog Post

```
> /draft-content
Type: blog post
Topic: How AI is transforming B2B marketing
Audience: Marketing directors at mid-market SaaS companies
Key messages: AI saves time on repetitive tasks, improves personalization, requires human oversight
Tone: Authoritative but approachable
Length: 1200 words
```

Claude will generate a structured blog post draft with an engaging headline, introduction with a hook, organized sections, SEO-optimized subheadings, and a clear call to action.

### Planning a Campaign

```
> /campaign-plan
Goal: Drive 500 signups for our new product launch
Audience: Technical decision-makers at enterprise companies
Timeline: 6 weeks
Budget range: $20,000-$30,000
```

Claude will produce a campaign brief covering objectives, audience segmentation, key messages, channel strategy, a week-by-week content calendar, and KPIs to track.

### Reviewing Content Against Brand Guidelines

```
> /brand-review
[paste your draft content]
```

If your brand style guide is configured in local settings, Claude will check your content against voice, tone, terminology, and messaging pillars. If not configured, Claude will ask about your guidelines or provide a generic review for clarity, consistency, and professionalism.

## Configuration

Configure your brand voice, style guide, and target personas in a local settings file for personalized output. This allows commands like `/draft-content` and `/brand-review` to automatically apply your brand standards without prompting each time.

## MCP Integrations

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](CONNECTORS.md).

This plugin works with the following MCP servers:

- **Slack** — Share drafts, reports, and briefs with your team
- **Canva** — Create and edit design assets
- **Figma** — Access design files and brand assets
- **HubSpot** — Pull campaign data, manage contacts, and track marketing automation
- **Amplitude** — Pull product analytics and user behavior data for performance reporting
- **Notion** — Access briefs, style guides, and campaign documents
- **Ahrefs** — SEO keyword research, backlink analysis, and site audits
- **Similarweb** — Competitive traffic analysis and market benchmarking
- **Klaviyo** — Draft and review email marketing sequences and campaigns
- **Supermetrics** — Pull marketing data from multiple platforms for analytics and reporting
````

</details>
