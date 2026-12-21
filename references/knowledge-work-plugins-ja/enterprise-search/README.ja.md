# 社内横断検索の案内

[総合目次](../README.md) ｜ [社内横断検索](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/enterprise-search/README.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`enterprise-search/README.md`

# 社内横断検索（Enterprise Search）

Anthropicのデスクトップ向けエージェントアプリ[Cowork](https://claude.com/product/cowork)を主な対象に設計した社内横断検索プラグインです。Claude Codeでも動作します。アプリを切り替えずに、メール、チャット、文書、Wikiなど社内のツールを一か所から検索できます。

---

## 仕組み

一度の問い合わせで、接続済みのツールをすべて同時に検索します。Claudeは質問を分解し、情報源ごとに検索条件を絞って調べ、結果を出典付きの一貫した回答にまとめます。

```
利用者「APIの再設計について何を決めましたか？」
              ↓ Claudeが検索
~~chat：#engineering で火曜日に決定事項を記したスレッド
~~email：サラから届いた、仕様書を添えた続報メール
~~cloud storage：更新されたAPI設計書（昨日変更）
              ↓ Claudeが結果を整理
「チームは火曜日、GraphQLよりもRESTを採用することに決めました。
 サラが木曜日に更新版の仕様書を送りました。
 設計書には最終方針が反映されています。」
```

タブを切り替えたり、どのツールに何があるか覚えておいたりする必要はありません。質問すれば回答が得られます。

---

## 検索の対象

> 見慣れない仮の名称がある場合や、接続済みのツールを確認する場合は、[CONNECTORS.md](CONNECTORS.md)を参照してください。

情報源は自由に組み合わせて接続できます。接続先が増えるほど、回答の網羅性が高まります。

| 情報源 | 見つかるもの |
|--------|---------------|
| **`~~chat`** | メッセージ、スレッド、チャンネル、ダイレクトメッセージ（DM） |
| **`~~email`** | メール、添付ファイル、やり取り |
| **`~~cloud storage`** | 文書、表計算シート、スライド、PDF |
| **Wiki・ナレッジベース** | 社内文書、運用手順書 |
| **プロジェクト管理** | タスク、課題、エピック、マイルストーン |
| **顧客関係管理（CRM）** | 取引先、担当者、商談 |
| **チケット管理** | サポートチケット、顧客の問題 |

各情報源にはMCPを介して接続します。MCP設定で情報源を追加すると、Claudeが検索できる範囲が広がります。

---

## コマンド

| コマンド | 機能 |
|---------|--------------|
| `/search` | 1回の問い合わせで接続済みのすべての情報源を検索 |
| `/digest` | 全情報源での活動を日次または週次で要約 |

### 検索

```
/enterprise-search:search プロジェクトAuroraの状況は？
/enterprise-search:search from:sarah about:予算 after:2025-01-01
/enterprise-search:search 今週 #product で決まったこと
```

`from:`、`in:`、`after:`、`before:`、`type:` の絞り込みに対応し、各情報源の検索構文に合わせて適切に適用します。

### ダイジェスト

```
/enterprise-search:digest --daily      # すべての情報源から今日の出来事を確認
/enterprise-search:digest --weekly     # プロジェクト・話題別に1週間を振り返る
```

対応が必要な項目、決定事項、自分宛てのメンションを目立たせます。話題ごとに活動をまとめるので、重要な部分をすばやく拾い読みできます。

---

## スキル

検索を支えるのは次の3つのスキルです。

**検索方針**　問い合わせを分解し、情報源ごとの検索式に変換します。日常の言葉で書かれた質問から、情報源ごとに的を絞った検索を組み立てます。曖昧な表現に対処し、利用できない情報源があれば別の手段に切り替えます。

**情報源の管理**　利用可能なMCP接続先を把握し、新しい情報源への接続方法を案内します。検索先の優先順位を管理し、リクエスト回数の制限にも対応します。

**知見の統合**　複数の情報源の結果から筋の通った回答を作ります。情報源をまたぐ重複を取り除き、出典を示し、情報の新しさと情報源の確かさに基づいて信頼度を評価します。結果が多いときは要約します。

---

## 業務での使用例

### 決定事項を探す

```
利用者：/enterprise-search:search Postgresへの切り替えを決めたのはいつ？

Claudeの検索先
  ~~chat → #engineering と #infrastructure で「postgres」「切り替え」「決定」を検索
  ~~email → 件名に「postgres」が入ったスレッド
  ~~cloud storage → データベース移行に言及した文書

結果「3月3日に #infrastructure で決まりました（リンク）。
      3月4日のサラのメールで日程が確認されました。
      移行計画書の更新は3月5日です。」
```

### 休み明けに状況を把握する

```
利用者：/enterprise-search:digest --weekly

Claudeの確認先
  ~~chat → 参加チャンネル、DM、メンション
  ~~email → 受信箱の動き
  ~~cloud storage → 自分に共有された文書や変更された文書

結果：プロジェクトごとの要約。対応事項に印が付き、決定事項が強調される。
```

### 詳しい人を探す

```
利用者：/enterprise-search:search 当社のKubernetes構成に詳しいのは誰？

Claudeの検索先
  ~~chat → Kubernetes、k8s、クラスターに関するメッセージ
  ~~cloud storage → インフラに関する文書と著者
  Wiki → 運用手順書とアーキテクチャ文書

結果「メッセージ履歴と文書の執筆者から見ると、
      k8sについてはアレックスとプリヤに相談するのがよさそうです。
      主な運用手順書はこちらです（リンク）。」
```

---

## 使い始めるには

```bash
# 1. インストール
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install enterprise-search@knowledge-work-plugins

# 2. 全情報源を横断検索
/enterprise-search:search [ここに質問を記入]

# 3. ダイジェストを取得
/enterprise-search:digest --daily
```

MCPで接続する情報源が増えるほど、検索結果の網羅性が高まります。まず `~~chat`、`~~email`、`~~cloud storage` から始め、必要に応じてWiki、プロジェクト管理ツール、CRMを追加してください。

---

## 背景にある考え方

知識を扱う仕事では、複数のツールに散らばった情報を探すのに毎週何時間もかかります。答えはSlackのスレッド、メールのやり取り、文書、Wikiのページなど、どこかに存在します。探すには各ツールで検索し、結果を突き合わせ、探した場所が正しかったことを願うしかありません。

社内横断検索では、すべてのツールをひとつの検索可能なナレッジベースとして扱います。1回の問い合わせで全情報源を検索し、結果をまとめて返します。社内の知識を個々のツールに閉じ込めず、一度に探せるようにします。

---

<details>
<summary>原文を開く</summary>

````text
# Enterprise Search

An enterprise search plugin primarily designed for [Cowork](https://claude.com/product/cowork), Anthropic's agentic desktop application — though it also works in Claude Code. Search across all your company's tools in one place — email, chat, documents, and wikis — without switching between apps.

---

## How It Works

One query searches all your connected tools simultaneously. Claude decomposes your question, runs targeted searches across every source, and synthesizes the results into a single coherent answer with source attribution.

```
You: "What did we decide about the API redesign?"
              ↓ Claude searches
~~chat: #engineering thread from Tuesday with the decision
~~email: Follow-up email from Sarah with the spec
~~cloud storage: Updated API design doc (modified yesterday)
              ↓ Claude synthesizes
"The team decided on Tuesday to go with REST over GraphQL.
 Sarah sent the updated spec Thursday. The design doc
 reflects the final approach."
```

No tab switching. No remembering which tool has what. Ask the question, get the answer.

---

## What It Searches

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](CONNECTORS.md).

Connect any combination of sources. The more you connect, the more complete your answers.

| Source | What it finds |
|--------|---------------|
| **~~chat** | Messages, threads, channels, DMs |
| **~~email** | Emails, attachments, conversations |
| **~~cloud storage** | Docs, sheets, slides, PDFs |
| **Wiki / Knowledge Base** | Internal documentation, runbooks |
| **Project Management** | Tasks, issues, epics, milestones |
| **CRM** | Accounts, contacts, opportunities |
| **Ticketing** | Support tickets, customer issues |

Each source is an MCP connection. Add more sources in your MCP settings to expand what Claude can search.

---

## Commands

| Command | What it does |
|---------|--------------|
| `/search` | Search across all connected sources in one query |
| `/digest` | Generate a daily or weekly digest of activity across all sources |

### Search

```
/enterprise-search:search what's the status of Project Aurora?
/enterprise-search:search from:sarah about:budget after:2025-01-01
/enterprise-search:search decisions made in #product this week
```

Supports filters: `from:`, `in:`, `after:`, `before:`, `type:` — applied intelligently across each source's native query syntax.

### Digest

```
/enterprise-search:digest --daily      # What happened today across all sources
/enterprise-search:digest --weekly     # Weekly rollup grouped by project/topic
```

Highlights action items, decisions, and mentions of you. Groups activity by topic so you can skim what matters.

---

## Skills

Three skills power the search experience:

**Search Strategy** — Query decomposition and source-specific translation. Breaks your natural language question into targeted searches per source, handles ambiguity, and falls back gracefully when sources are unavailable.

**Source Management** — Knows which MCP sources are available, guides you to connect new ones, manages source priority, and handles rate limits.

**Knowledge Synthesis** — Combines results from multiple sources into coherent answers. Deduplicates cross-source information, attributes sources, scores confidence based on freshness and authority, and summarizes large result sets.

---

## Example Workflows

### Finding a decision

```
You: /enterprise-search:search when did we decide to switch to Postgres?

Claude searches:
  ~~chat → #engineering, #infrastructure for "postgres" "switch" "decision"
  ~~email → threads with "postgres" in subject
  ~~cloud storage → docs mentioning database migration

Result: "The decision was made March 3 in #infrastructure (link).
         Sarah's email on March 4 confirmed the timeline.
         The migration plan doc was updated March 5."
```

### Catching up after time off

```
You: /enterprise-search:digest --weekly

Claude scans:
  ~~chat → channels you're in, DMs, mentions
  ~~email → inbox activity
  ~~cloud storage → docs shared with you or modified

Result: Grouped summary by project with action items
        flagged and decisions highlighted.
```

### Finding an expert

```
You: /enterprise-search:search who knows about our Kubernetes setup?

Claude searches:
  ~~chat → messages about Kubernetes, k8s, clusters
  ~~cloud storage → docs authored about infrastructure
  Wiki → runbooks and architecture docs

Result: "Based on message history and doc authorship,
         Alex and Priya are your go-to people for k8s.
         Here's the main runbook (link)."
```

---

## Getting Started

```bash
# 1. Install
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install enterprise-search@knowledge-work-plugins

# 2. Search across everything
/enterprise-search:search [your question here]

# 3. Get a digest
/enterprise-search:digest --daily
```

The more sources you connect via MCP, the more complete your search results. Start with ~~chat, ~~email, and ~~cloud storage, then add your wiki, project management tool, and CRM as needed.

---

## Philosophy

Knowledge workers spend hours every week hunting for information scattered across tools. The answer exists somewhere — in a Slack thread, an email chain, a doc, a wiki page — but finding it means searching each tool individually, cross-referencing results, and hoping you checked the right place.

Enterprise Search treats all your tools as one searchable knowledge base. One query, all sources, synthesized results. Your company's knowledge shouldn't be locked in silos. Search everything at once.
````

</details>
