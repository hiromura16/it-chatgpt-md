# 複数のサービスを横断検索する

[総合目次](../../../README.md) ｜ [社内横断検索](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/enterprise-search/skills/search/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`enterprise-search/skills/search/SKILL.md`

**スキル名**　`search`

**説明**　1回の問い合わせで接続済みの全情報源を検索する。「〜に関するあの文書を探して」「〜について何を決めたか」「〜の会話はどこだったか」といった依頼に使う。チャット、メール、クラウドストレージ、プロジェクト管理ツールのいずれかにある決定事項、文書、議論を探す場合にも使う。

**引数**　`<query>`（検索したい内容）

# 検索コマンド

> 見慣れない仮の名称がある場合や、接続済みのツールを確認する場合は、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

1回の問い合わせで、MCPに接続済みの全情報源を検索する。利用者の質問を分解し、並行して検索を実行し、結果をまとめる。

## 手順

### 1. 利用可能な情報源を確認する

検索前に利用可能なMCPの情報源を調べる。使えるツールの一覧から接続済みのものを特定する。主な情報源は以下のとおり。

- **`~~chat`**　チャットサービスのツール
- **`~~email`**　メールツール
- **`~~cloud storage`**　クラウドストレージのツール
- **`~~project tracker`**　プロジェクトの進捗管理ツール
- **`~~CRM`**　顧客関係管理ツール
- **`~~knowledge base`**　ナレッジベースのツール

MCPの接続先がなければ、次のように伝える。

```
ツールを横断検索するには少なくとも1つの情報源への接続が必要です。
MCP設定から ~~chat、~~email、~~cloud storage などのツールを追加してください。

対応する情報源は ~~chat、~~email、~~cloud storage、~~project tracker、
~~CRM、~~knowledge base、そのほかMCPに接続されているサービスです。
```

### 2. 利用者の問い合わせを読み解く

検索したい内容を分析して以下を把握する。

- **意図**　利用者が探しているものは何か。決定事項、文書、人物、最新の状況、会話など。
- **登場するもの**　言及されている人物、プロジェクト、チーム、ツール。
- **期間の制約**　「今週」「先月」や特定の日付など、情報の時期に関する手掛かり。
- **情報源のヒント**　「`~~chat` で」「あのメール」「例の文書」など、特定のツールを示す言葉。
- **絞り込み**　明示された条件を問い合わせから抜き出す。
  - `from:`　送信者または著者で絞り込む。
  - `in:`　チャンネル、フォルダー、場所で絞り込む。
  - `after:`　指定日より後の結果だけを対象にする。
  - `before:`　指定日より前の結果だけを対象にする。
  - `type:`　メッセージ、メール、文書、スレッド、ファイルなどの種類で絞り込む。

### 3. 個別の検索式に分解する

利用可能な情報源ごとに、そのサービス固有の検索構文を使って的を絞った検索式を作る。

**`~~chat`**

- チャットサービスで使える検索・閲覧ツールを使う。
- `from:` は送信者、`in:` はチャンネルやルーム、日付は期間の絞り込み条件に変換する。
- 意味を基に検索するときは、必要に応じて自然な言葉で問い合わせる。
- 完全一致にはキーワード検索を使う。

**`~~email`**

- 利用可能なメール検索ツールを使う。
- `from:` は送信者、日付は期間の絞り込み条件に変換する。
- `type:` は必要に応じて添付ファイルの絞り込みや件名の検索に置き換える。

**`~~cloud storage`**

- 利用可能なファイル検索ツールを使う。
- ファイル名に含まれる語、全文に含まれる語、変更日、ファイル形式などを指定するファイル検索構文に変換する。
- ファイル名と内容の両方を考慮する。

**`~~project tracker`**

- タスク検索や入力候補の検索ツールを使う。
- タスク本文の検索、担当者、日付、プロジェクトの絞り込み条件に置き換える。

**`~~CRM`**

- 利用可能なCRM照会ツールを使う。
- 取引先、連絡先、商談などの関連オブジェクトを横断検索する。

**`~~knowledge base`**

- 概念に関する質問は意味を基に検索する。
- 完全一致はキーワードで検索する。

### 4. 並行して検索を実行する

利用可能な情報源に対して、すべての個別検索を同時に実行する。ある検索先の結果を待ってから次の検索を始めることはしない。

各情報源で次を行う。

- 変換済みの検索式を実行する。
- 日時、著者、リンク、情報源の種類などの付随情報と一緒に結果を取得する。
- 失敗した情報源やエラーを返した情報源を記録する。ひとつの失敗でほかの検索を止めない。

### 5. 結果の優先順位を決めて重複を取り除く

**重複の除去**

- 複数の情報源に現れる同じ情報を特定する。例として、`~~chat` で議論し、メールでも確認した決定事項がある。
- 関連する結果をひとまとめにして重複表示を避ける。
- 裏付けが最も確かな版、または情報が最もそろった版を優先する。

**順位付けの要素**

- **関連性**　問い合わせの意図にどれだけ合っているか。
- **新しさ**　状況や決定事項の問い合わせでは、新しい結果を上位に置く。
- **情報源の確かさ**　事実に関する質問では公式文書、Wiki、チャットの順。「何を議論したか」という問い合わせでは文書より会話を優先する。
- **情報の充実度**　背景情報の多い結果を上位に置く。

### 6. 結果をひとつにまとめて提示する

検索結果を読み解き、組み合わせて回答を作る。

**事実や決定事項の問い合わせ**

```
[質問に対する直接の回答]

出典
- [出典1の短い説明]（~~chat、#チャンネル、日付）
- [出典2の短い説明]（~~email、送信者、日付）
- [出典3の短い説明]（~~cloud storage、文書名、最終変更日）
```

**探索的な問い合わせ（「Xについて何が分かっているか」）**

```
[すべての情報源の内容を統合した要約]

見つかった場所と件数
- ~~chat：Y個のチャンネルに関連メッセージX件
- ~~email：関連スレッドX件
- ~~cloud storage：関連文書X件
- [該当するほかの情報源]

主な出典
- [最も重要な出典とリンクまたは参照先]
- [2番目に重要な出典]
```

**特定のものを探す問い合わせ**

```
[探しているものと、それを直接参照できる場所]

ほかに見つかったもの
- [他の情報源の関連項目]
```

### 7. 例外的な状況に対応する

**質問が曖昧なとき**

複数の解釈が成り立つ場合は、検索前に確認の質問をひとつだけする。

```
「API再設計」にはいくつか候補があります。どれをお探しですか？
1. REST API v2 の再設計（プロジェクトAurora）
2. 社内SDKのAPI変更
3. そのほか
```

**結果がないとき**

```
[検索した情報源の一覧]を調べましたが、「[検索内容]」に一致するものは見つかりませんでした。

次の方法を試してください。
- より広い意味の言葉で探す（例「PostgreSQL移行」から「データベース」に変更）
- 期間を変える（現在は[期間]を検索）
- 該当する情報源に接続済みか確認する（現在の検索先は[情報源]）
```

**一部だけ結果を取得できたとき（一部の情報源で失敗）**

```
[取得できた情報源からの結果]

注記　今回の検索中、[失敗した情報源]に接続できませんでした。
上記の結果は[取得できた情報源]だけに基づいています。
```

## 注意点

- 複数の情報源を検索するときは常に並行して実行し、逐次実行しない。
- 検索結果の羅列で終えず、情報を統合して回答する。
- 利用者がさらに調べられるよう出典を添える。
- 利用者が指定した絞り込み構文を尊重し、各情報源に合わせて適用する。
- 特定の人物への言及がある場合は、その人のメッセージ、文書、その人へのメンションを全情報源で検索する。
- 時間の影響を受ける問い合わせは新しい情報を上位に置く。
- 接続済みの情報源がひとつだけでも、そこから役立つ結果を提示する。

---

<details>
<summary>原文を開く</summary>

````text
---
name: search
description: Search across all connected sources in one query. Trigger with "find that doc about...", "what did we decide on...", "where was the conversation about...", or when looking for a decision, document, or discussion that could live in chat, email, cloud storage, or a project tracker.
argument-hint: "<query>"
---

# Search Command

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Search across all connected MCP sources in a single query. Decompose the user's question, run parallel searches, and synthesize results.

## Instructions

### 1. Check Available Sources

Before searching, determine which MCP sources are available. Attempt to identify connected tools from the available tool list. Common sources:

- **~~chat** — chat platform tools
- **~~email** — email tools
- **~~cloud storage** — cloud storage tools
- **~~project tracker** — project tracking tools
- **~~CRM** — CRM tools
- **~~knowledge base** — knowledge base tools

If no MCP sources are connected:
```
To search across your tools, you'll need to connect at least one source.
Check your MCP settings to add ~~chat, ~~email, ~~cloud storage, or other tools.

Supported sources: ~~chat, ~~email, ~~cloud storage, ~~project tracker, ~~CRM, ~~knowledge base,
and any other MCP-connected service.
```

### 2. Parse the User's Query

Analyze the search query to understand:

- **Intent**: What is the user looking for? (a decision, a document, a person, a status update, a conversation)
- **Entities**: People, projects, teams, tools mentioned
- **Time constraints**: Recency signals ("this week", "last month", specific dates)
- **Source hints**: References to specific tools ("in ~~chat", "that email", "the doc")
- **Filters**: Extract explicit filters from the query:
  - `from:` — Filter by sender/author
  - `in:` — Filter by channel, folder, or location
  - `after:` — Only results after this date
  - `before:` — Only results before this date
  - `type:` — Filter by content type (message, email, doc, thread, file)

### 3. Decompose into Sub-Queries

For each available source, create a targeted sub-query using that source's native search syntax:

**~~chat:**
- Use available search and read tools for your chat platform
- Translate filters: `from:` maps to sender, `in:` maps to channel/room, dates map to time range filters
- Use natural language queries for semantic search when appropriate
- Use keyword queries for exact matches

**~~email:**
- Use available email search tools
- Translate filters: `from:` maps to sender, dates map to time range filters
- Map `type:` to attachment filters or subject-line searches as appropriate

**~~cloud storage:**
- Use available file search tools
- Translate to file query syntax: name contains, full text contains, modified date, file type
- Consider both file names and content

**~~project tracker:**
- Use available task search or typeahead tools
- Map to task text search, assignee filters, date filters, project filters

**~~CRM:**
- Use available CRM query tools
- Search across Account, Contact, Opportunity, and other relevant objects

**~~knowledge base:**
- Use semantic search for conceptual questions
- Use keyword search for exact matches

### 4. Execute Searches in Parallel

Run all sub-queries simultaneously across available sources. Do not wait for one source before searching another.

For each source:
- Execute the translated query
- Capture results with metadata (timestamps, authors, links, source type)
- Note any sources that fail or return errors — do not let one failure block others

### 5. Rank and Deduplicate Results

**Deduplication:**
- Identify the same information appearing across sources (e.g., a decision discussed in ~~chat AND confirmed via email)
- Group related results together rather than showing duplicates
- Prefer the most authoritative or complete version

**Ranking factors:**
- **Relevance**: How well does the result match the query intent?
- **Freshness**: More recent results rank higher for status/decision queries
- **Authority**: Official docs > wiki > chat messages for factual questions; conversations > docs for "what did we discuss" queries
- **Completeness**: Results with more context rank higher

### 6. Present Unified Results

Format the response as a synthesized answer, not a raw list of results:

**For factual/decision queries:**
```
[Direct answer to the question]

Sources:
- [Source 1: brief description] (~~chat, #channel, date)
- [Source 2: brief description] (~~email, from person, date)
- [Source 3: brief description] (~~cloud storage, doc name, last modified)
```

**For exploratory queries ("what do we know about X"):**
```
[Synthesized summary combining information from all sources]

Found across:
- ~~chat: X relevant messages in Y channels
- ~~email: X relevant threads
- ~~cloud storage: X related documents
- [Other sources as applicable]

Key sources:
- [Most important source with link/reference]
- [Second most important source]
```

**For "find" queries (looking for a specific thing):**
```
[The thing they're looking for, with direct reference]

Also found:
- [Related items from other sources]
```

### 7. Handle Edge Cases

**Ambiguous queries:**
If the query could mean multiple things, ask one clarifying question before searching:
```
"API redesign" could refer to a few things. Are you looking for:
1. The REST API v2 redesign (Project Aurora)
2. The internal SDK API changes
3. Something else?
```

**No results:**
```
I couldn't find anything matching "[query]" across [list of sources searched].

Try:
- Broader terms (e.g., "database" instead of "PostgreSQL migration")
- Different time range (currently searching [time range])
- Checking if the relevant source is connected (currently searching: [sources])
```

**Partial results (some sources failed):**
```
[Results from successful sources]

Note: I couldn't reach [failed source(s)] during this search.
Results above are from [successful sources] only.
```

## Notes

- Always search multiple sources in parallel — never sequentially
- Synthesize results into answers, do not just list raw search results
- Include source attribution so users can dig deeper
- Respect the user's filter syntax and apply it appropriately per source
- When a query mentions a specific person, search for their messages/docs/mentions across all sources
- For time-sensitive queries, prioritize recency in ranking
- If only one source is connected, still provide useful results from that source
````

</details>
