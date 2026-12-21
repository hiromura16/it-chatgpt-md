# 顧客サポートの案内

[総合目次](../README.md) ｜ [顧客サポート](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/customer-support/README.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`customer-support/README.md`

# 顧客サポートプラグイン

Anthropicのデスクトップ型AIエージェントアプリ [Cowork](https://claude.com/product/cowork) を主な利用環境として開発され、Claude Codeでも動作します。サポートチーム向けに、問い合わせの振り分け、専門担当への引継ぎ管理、返信案の作成、顧客調査、ナレッジ記事の執筆を支援します。

## インストール

```
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install customer-support@knowledge-work-plugins
```

## できること

Claudeが顧客サポートの相棒となり、次の仕事を支援します。

- **新規問い合わせの振り分け**　体系的に分類し、優先度を判断して、担当先を提案します。
- **顧客の質問の調査**　複数の情報源から内容を取りまとめ、確信度を示します。
- **顧客にふさわしい回答案の作成**　状況、緊急度、連絡手段に合わせて文章を作ります。
- **専門担当への引継ぎ準備**　開発または製品担当に、経緯、再現手順、事業への影響を一式にまとめます。
- **ナレッジ記事の作成**　解決した問題を記事化し、将来の問い合わせを減らします。

## コマンド

|コマンド|説明|
|---|---|
|`/triage`|サポートチケットや顧客の問題を分類し、優先順位を付けて振り分ける|
|`/research`|顧客からの質問や指定されたテーマを複数の情報源で調査する|
|`/draft-response`|さまざまな状況に応じた顧客向け回答を下書きする|
|`/escalate`|開発担当、製品担当、責任者への引継ぎ資料を作る|
|`/kb-article`|解決済みの問題からナレッジ記事を起草する|

## スキル

|スキル|説明|
|---|---|
|`ticket-triage`|分類体系、優先度の判断基準（P1〜P4）、振分け規則、重複の検出|
|`customer-research`|複数の情報源で調査する方法、情報源の優先順位、回答の取りまとめ|
|`response-drafting`|効果的な伝え方、文体の指針、典型的な状況ごとのテンプレート|
|`escalation`|引継ぎの段階と標準様式、影響評価、状況を追う頻度|
|`knowledge-management`|記事の標準構成、検索しやすい書き方、見直しの頻度、維持管理|

## データの参照元

> 見慣れない仮の表記がある場合や、接続済みのツールを確認したい場合は [CONNECTORS.md](CONNECTORS.md) を参照してください。

サポート基盤、ナレッジベース、連絡用ツールを接続すると機能を活用できます。未接続の場合は顧客の背景情報を手動で渡してください。

**標準のMCP接続**

- チャット（Slack）で社内の議論と顧客向けチャンネルの経緯を確認
- サポート基盤（Intercom）でチケットの履歴と顧客との会話を確認
- 顧客管理（HubSpot）で取引先の詳細と連絡先を確認
- ナレッジベース（Guru、Notion）で社内文書と運用手順書を参照
- プロジェクト管理（Atlassian）で不具合報告と機能要望を確認
- メールとクラウドストレージ（Microsoft 365）で顧客とのやり取りを確認

**追加の選択肢**

- 種類ごとの代替ツールは [CONNECTORS.md](CONNECTORS.md) を参照してください。

## 作業例

### 新しいチケットを振り分ける

```text
利用者　/triage Enterpriseプランのお客様から、今朝からダッシュボードが
　　　　真っ白なままという連絡がありました。

Claude　問題を分析しています……

## 振分け　ダッシュボードの白画面（Enterprise契約のお客様）

**分類**　不具合
**優先度**　P2・高（主要機能の障害、Enterprise契約のお客様）
**製品領域**　ダッシュボード／フロントエンド

### 振分け先の提案
二次サポートへ。ブラウザーやアカウント固有の条件を調べ、
再現できれば開発担当へ引き継ぐ。

### 初回回答の案
［問題を受け付けた旨を伝え、ブラウザーや最近の変更点について質問し、
稼働状況ページへのリンクを案内する文面］
```

### 顧客の質問を調べる

```text
利用者　/research 当社のプラットフォームはOktaでのSSOに対応していますか？

Claude　利用できる情報源を横断して確認します……

［文書、ナレッジベース、過去のやり取り、ウェブを検索し、
確信度と出典を添えて回答をまとめる］
```

### 専門担当への引継ぎを準備する

```text
利用者　/escalate APIが断続的に500エラーを返します。
　　　　今週、Enterprise契約の3社から報告がありました。

Claude　背景情報を集め、引継ぎの要点をまとめます……

［チケット履歴を取得し、影響を受けた契約先を特定。再現手順を整理して
事業への影響を評価し、開発担当向けの引継ぎ資料を作成］
```

### 返信案を作る

```text
利用者　/draft-response お客様から上位担当への対応依頼が来ました。
　　　　連携機能が2日間停止しており、強い不満をお持ちです。

Claude　［不満を受け止め、責任を持って対応する姿勢を示し、時期を明示した
　　　　行動計画と電話での相談を提案。相手に寄り添い、丁寧な文面を作成］
```

### ナレッジ記事を書く

```text
利用者　/kb-article Webhook通知の設定方法。これで今月3社目の問題解決です。

Claude　［前提条件、順を追った説明、確認手順、よくある問題をまとめ、
　　　　 検索しやすい手順記事を作成］
```

## 設定

付属のMCP接続で使い始められます。さらに活用するにはClaudeの設定から次の参照元を追加します。

1. **サポート基盤**　チケット管理システムを追加し、履歴と顧客の背景を参照します。
2. **ナレッジベース**　Wikiを追加し、社内文書と既存のナレッジ記事を参照します。
3. **プロジェクト管理**　課題管理システムを追加し、不具合報告や機能要望を参照します。
4. **顧客管理**　CRMを追加し、取引先の詳細と連絡先を参照します。

接続しない場合、プラグインは背景情報を手動で入力するよう促し、自分のデータを記入できる枠組みとテンプレートを提示します。

---

<details>
<summary>原文を開く</summary>

````text
# Customer Support Plugin

A customer support plugin primarily designed for [Cowork](https://claude.com/product/cowork), Anthropic's agentic desktop application — though it also works in Claude Code. Provides ticket triage, escalation management, response drafting, customer research, and knowledge base authoring for support teams.

## Installation

```
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install customer-support@knowledge-work-plugins
```

## What It Does

This plugin turns Claude into a customer support co-pilot. It helps you:

- **Triage incoming tickets** with structured categorization, priority assessment, and routing recommendations
- **Research customer questions** by synthesizing information from multiple sources with confidence scoring
- **Draft professional responses** tailored to the situation, urgency, and communication channel
- **Package escalations** with full context, reproduction steps, and business impact for engineering or product
- **Write KB articles** from resolved issues to reduce future ticket volume

## Commands

| Command | Description |
|---|---|
| `/triage` | Categorize, prioritize, and route a support ticket or customer issue |
| `/research` | Multi-source research on a customer question or topic |
| `/draft-response` | Draft a customer-facing response for any situation |
| `/escalate` | Package an escalation for engineering, product, or leadership |
| `/kb-article` | Draft a knowledge base article from a resolved issue |

## Skills

| Skill | Description |
|---|---|
| `ticket-triage` | Category taxonomy, priority framework (P1-P4), routing rules, duplicate detection |
| `customer-research` | Multi-source research methodology, source prioritization, answer synthesis |
| `response-drafting` | Communication best practices, tone guidelines, templates for common scenarios |
| `escalation` | Escalation tiers, structured escalation format, impact assessment, follow-up cadence |
| `knowledge-management` | Article structure standards, writing for searchability, review cadence, maintenance |

## Data Sources

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](CONNECTORS.md).

Connect your support platform, knowledge base, and communication tools for the best experience. Without them, provide customer context manually.

**Included MCP connections:**
- Chat (Slack) for internal discussions and customer channel context
- Support platform (Intercom) for ticket history and customer conversations
- CRM (HubSpot) for account details and contact information
- Knowledge base (Guru, Notion) for internal documentation and runbooks
- Project tracker (Atlassian) for bug reports and feature requests
- Email and cloud storage (Microsoft 365) for customer correspondence

**Additional options:**
- See [CONNECTORS.md](CONNECTORS.md) for alternative tools in each category

## Example Workflows

### Triaging an Incoming Ticket

```
You: /triage Customer says their dashboard has been showing a blank
     page since this morning — they're on the Enterprise plan

Claude: Analyzing the issue...

## Triage: Dashboard blank page — Enterprise customer

**Category:** Bug
**Priority:** P2 — High (core feature broken, enterprise customer)
**Product area:** Dashboard / Frontend

### Routing Recommendation
Route to: Tier 2 Support (investigate browser/account specifics,
then escalate to Engineering if reproducible)

### Suggested Initial Response
[Draft acknowledging the issue, asking clarifying questions
about browser and any recent changes, offering status page link]
```

### Researching a Customer Question

```
You: /research Does our platform support SSO with Okta?

Claude: Let me check across available sources...

[Searches docs, knowledge base, previous conversations,
 and web sources — synthesizes answer with confidence
 level and source attribution]
```

### Packaging an Escalation

```
You: /escalate API returning 500 errors intermittently — 3
     Enterprise customers reported this week

Claude: I'll gather context and build the escalation brief...

[Pulls ticket history, identifies affected accounts,
 structures reproduction steps, assesses business impact,
 and generates a structured escalation for engineering]
```

### Drafting a Response

```
You: /draft-response Customer escalation — their integration
     has been down for 2 days and they're frustrated

Claude: [Generates empathetic, professional response acknowledging
 the frustration, taking ownership, providing a clear action
 plan with timeline, and offering a call]
```

### Writing a KB Article

```
You: /kb-article How to configure webhook notifications —
     just resolved this for the third customer this month

Claude: [Generates a structured how-to article with prerequisites,
 step-by-step instructions, verification steps, and common
 issues — optimized for search]
```

## Configuration

The plugin works out of the box with the included MCP connections. For the richest experience, connect additional data sources through your Claude settings:

1. **Support platform**: Add your ticketing system for ticket history and customer context
2. **Knowledge base**: Add your wiki for internal documentation and existing KB articles
3. **Project tracker**: Add your issue tracker for bug reports and feature requests
4. **CRM**: Add your CRM for account details and contact information

Without these connections, the plugin will ask you to provide context manually and offer frameworks and templates you can fill in with your own data.
````

</details>
