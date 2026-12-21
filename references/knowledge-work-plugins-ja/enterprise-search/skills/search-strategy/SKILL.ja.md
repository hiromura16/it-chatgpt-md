# 検索方針を立てる

[総合目次](../../../README.md) ｜ [社内横断検索](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/enterprise-search/skills/search-strategy/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`enterprise-search/skills/search-strategy/SKILL.md`

**スキル名**　`search-strategy`

**説明**　問い合わせを分解し、複数の情報源での検索を調整する。日常の言葉で書かれた質問から、検索先ごとに的を絞った検索を組み立て、各サービスの構文に変換する。関連性で結果に順位を付け、曖昧な表現に対処し、必要なら代替手段を使う。

**利用者による直接呼び出し**　不可（`user-invocable: false`）

# 検索方針

> 見慣れない仮の名称がある場合や、接続済みのツールを確認する場合は、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

社内横断検索の中核となる判断を担う。日常の言葉で書かれたひとつの質問を、情報源ごとに並行実行できる検索に変換し、優先順位を付けて重複を取り除いた結果を返す。

## 目標

次の質問を、

```
「API移行の日程について、何を決めましたか？」
```

接続済みの全情報源に対する、的を絞った検索に変換する。

```
~~chat：「API 移行 日程 決定」（意味検索）と「API 移行」in:#engineering after:2025-01-01
~~knowledge base：「API 移行 日程 決定」を意味検索
~~project tracker：該当するワークスペースで「API 移行」をテキスト検索
```

最後に、結果を一貫したひとつの回答にまとめる。

## 問い合わせの分解

### 手順1　問い合わせの種類を見極める

利用者の質問を分類し、検索方針を決める。

| 問い合わせの種類 | 例 | 検索方針 |
|-----------|---------|----------|
| **決定事項** | 「Xについて何を決めたか」 | 会話（`~~chat`、メール）を優先し、結論を示す言葉を探す |
| **現状** | 「プロジェクトYの状況は」 | 最近の活動、タスク管理、進捗報告を優先する |
| **文書** | 「Zの仕様書はどこか」 | ドライブ、Wiki、共有文書を優先する |
| **人物** | 「Xを担当している人は」 | タスクの割り当て、メッセージ投稿者、文書の共同編集者を調べる |
| **事実** | 「Xに関する当社の方針は」 | Wikiや公式文書を優先し、次にその裏付けになる会話を探す |
| **時期** | 「Xが起きたのはいつか」 | 期間を広く取って検索し、日時の記録を探す |
| **探索** | 「Xについて何が分かっているか」 | 全情報源を広く検索し、結果を統合する |

### 手順2　検索に必要な要素を抜き出す

問い合わせから以下を抽出する。

- **キーワード**　検索結果に必ず含めるべき中心的な語句。
- **対象**　人物、プロジェクト、チーム、ツール。利用可能なら記憶の仕組みを使う。
- **意図の手掛かり**　決定、状況、時期を示す言葉。
- **制約**　期間、情報源のヒント、著者の絞り込み。
- **否定表現**　対象から除くもの。

### 手順3　情報源別の検索式を作る

利用可能な情報源ごとに、的を絞った検索式をひとつ以上作る。

**意味に基づく検索を優先する場合**

- 概念を扱う質問（「〜についてどう考えているか」）
- 正確なキーワードが分からない質問
- 探索的な問い合わせ

**キーワード検索を優先する場合**

- 既知の用語、プロジェクト名、略語
- 利用者が引用した表現との完全一致
- 絞り込み条件の多い問い合わせ（`from:`、`in:`、`after:`）

同じ話題に異なる呼び方があり得る場合は、**複数の検索式を用意する**。

```
利用者「Kubernetesの構成」
検索語「Kubernetes」「k8s」「クラスター」「コンテナオーケストレーション」
```

## 情報源別に検索式を変換する

### `~~chat`

**意味に基づく検索**（日常の言葉で書かれた質問）

```
query: "プロジェクトAuroraの状況はどうですか？"
```

**キーワード検索**

```
query: "プロジェクト Aurora 状況 更新"
query: "aurora in:#engineering after:2025-01-15"
query: "from:<@UserID> aurora"
```

**絞り込み条件の対応**

| 横断検索の条件 | `~~chat` の構文 |
|------------------|--------------|
| `from:sarah` | `from:sarah` または `from:<@USERID>` |
| `in:engineering` | `in:engineering` |
| `after:2025-01-01` | `after:2025-01-01` |
| `before:2025-02-01` | `before:2025-02-01` |
| `type:thread` | `is:thread` |
| `type:file` | `has:file` |

### `~~knowledge base`（Wiki）

**意味に基づく検索**　概念に関する問い合わせに使う。

```
descriptive_query: "API移行の日程と決定の根拠"
```

**キーワード検索**　特定の語句を正確に探すときに使う。

```
query: "API移行"
query: "\"API移行の日程\""  （完全一致）
```

### `~~project tracker`

**タスク検索**

```
text: "API移行"
workspace: [workspace_id]
completed: false  （状況を確認する場合）
assignee_any: "me"  （「自分のタスク」を問い合わせる場合）
```

**絞り込み条件の対応**

| 横断検索の条件 | `~~project tracker` のパラメーター |
|------------------|----------------|
| `from:sarah` | `assignee_any` または `created_by_any` |
| `after:2025-01-01` | `modified_on_after: "2025-01-01"` |
| `type:milestone` | `resource_subtype: "milestone"` |

## 検索結果の順位付け

### 関連性の評価

各結果を次の項目で採点する。重みは問い合わせの種類によって変える。

| 評価項目 | 決定事項の重み | 現状の重み | 文書の重み | 事実の重み |
|--------|-------------------|------------------|--------------------|-------------------|
| キーワードの一致 | 0.3 | 0.2 | 0.4 | 0.3 |
| 新しさ | 0.3 | 0.4 | 0.2 | 0.1 |
| 情報源の確かさ | 0.2 | 0.1 | 0.3 | 0.4 |
| 情報の充実度 | 0.2 | 0.3 | 0.1 | 0.2 |

### 情報源の確かさの順序

問い合わせの種類によって異なる。

**事実や方針についての質問**

```
Wiki・公式文書 > 共有文書 > メールでの告知 > チャットのメッセージ
```

**何が起きたか、何を決めたかについての質問**

```
議事録 > スレッドの結論 > メールでの確認 > チャットのメッセージ
```

**状況についての質問**

```
タスク管理 > 最近のチャット > 状況をまとめた文書 > メールでの報告
```

## 曖昧な問い合わせへの対応

曖昧な場合は、推測する前に、焦点を絞った確認の質問をひとつする。

```
曖昧な依頼「移行について検索して」
→「いくつかの移行に関する記述が見つかりました。どれをお探しですか？
   1. データベースの移行（プロジェクトPhoenix）
   2. クラウドの移行（AWS → GCP）
   3. メールの移行（Exchange → O365）」
```

確認の質問をするのは次の場合だけとする。

- 明らかに異なる解釈があり、それぞれ検索結果が大きく変わる。
- 曖昧さが、どの情報源を検索するかの判断を大きく左右する。

次の場合は確認の質問をしない。

- 有用な結果を返せるくらい十分に明確な問い合わせである。
- わずかな曖昧さで、複数の解釈に基づく結果を返せば解消できる。

## 代替手段

情報源が利用できない、または検索結果が得られない場合は以下のようにする。

1. **情報源を利用できない**　その情報源を飛ばし、残りを検索して、調べられなかった範囲を明記する。
2. **ある情報源で結果が出ない**　より広い意味の検索語を試し、日付の絞り込みを外し、別のキーワードを試す。
3. **どの情報源でも結果が出ない**　検索内容の変更案を利用者に示す。
4. **回数制限に達した**　制限について記載し、ほかの情報源の結果を返し、後で再試行するよう提案する。

### 検索範囲を広げる

最初の検索で結果が少なすぎたら、次のように範囲を広げる。

```
当初の検索語「PostgreSQL 移行 第2四半期 日程 決定」
拡大　　　　「PostgreSQL 移行」
さらに拡大　「データベース 移行」
最も広い条件「移行」
```

次の順で制約を外す。

1. 日付の絞り込み（全期間を検索）
2. 情報源・場所の絞り込み
3. 重要度の低いキーワード
4. 中心となる対象・話題を示す言葉だけを残す

## 並行実行

情報源をまたぐ検索は常に並行して実行し、逐次実行は避ける。総検索時間は、各情報源の所要時間を足した値よりも、最も遅い情報源ひとつの所要時間に近くなるはずである。

```
[利用者の問い合わせ]
     ↓ 分解
[~~chat の検索] [~~email の検索] [~~cloud storage の検索] [Wikiの検索] [~~project tracker の検索]
     ↓             ↓               ↓                       ↓           ↓
  （並行実行）
     ↓
[統合、順位付け、重複の除去]
     ↓
[情報をまとめた回答]
```

---

<details>
<summary>原文を開く</summary>

````text
---
name: search-strategy
description: Query decomposition and multi-source search orchestration. Breaks natural language questions into targeted searches per source, translates queries into source-specific syntax, ranks results by relevance, and handles ambiguity and fallback strategies.
user-invocable: false
---

# Search Strategy

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

The core intelligence behind enterprise search. Transforms a single natural language question into parallel, source-specific searches and produces ranked, deduplicated results.

## The Goal

Turn this:
```
"What did we decide about the API migration timeline?"
```

Into targeted searches across every connected source:
```
~~chat:  "API migration timeline decision" (semantic) + "API migration" in:#engineering after:2025-01-01
~~knowledge base: semantic search "API migration timeline decision"
~~project tracker:  text search "API migration" in relevant workspace
```

Then synthesize the results into a single coherent answer.

## Query Decomposition

### Step 1: Identify Query Type

Classify the user's question to determine search strategy:

| Query Type | Example | Strategy |
|-----------|---------|----------|
| **Decision** | "What did we decide about X?" | Prioritize conversations (~~chat, email), look for conclusion signals |
| **Status** | "What's the status of Project Y?" | Prioritize recent activity, task trackers, status updates |
| **Document** | "Where's the spec for Z?" | Prioritize Drive, wiki, shared docs |
| **Person** | "Who's working on X?" | Search task assignments, message authors, doc collaborators |
| **Factual** | "What's our policy on X?" | Prioritize wiki, official docs, then confirmatory conversations |
| **Temporal** | "When did X happen?" | Search with broad date range, look for timestamps |
| **Exploratory** | "What do we know about X?" | Broad search across all sources, synthesize |

### Step 2: Extract Search Components

From the query, extract:

- **Keywords**: Core terms that must appear in results
- **Entities**: People, projects, teams, tools (use memory system if available)
- **Intent signals**: Decision words, status words, temporal markers
- **Constraints**: Time ranges, source hints, author filters
- **Negations**: Things to exclude

### Step 3: Generate Sub-Queries Per Source

For each available source, create one or more targeted queries:

**Prefer semantic search** for:
- Conceptual questions ("What do we think about...")
- Questions where exact keywords are unknown
- Exploratory queries

**Prefer keyword search** for:
- Known terms, project names, acronyms
- Exact phrases the user quoted
- Filter-heavy queries (from:, in:, after:)

**Generate multiple query variants** when the topic might be referred to differently:
```
User: "Kubernetes setup"
Queries: "Kubernetes", "k8s", "cluster", "container orchestration"
```

## Source-Specific Query Translation

### ~~chat

**Semantic search** (natural language questions):
```
query: "What is the status of project aurora?"
```

**Keyword search:**
```
query: "project aurora status update"
query: "aurora in:#engineering after:2025-01-15"
query: "from:<@UserID> aurora"
```

**Filter mapping:**
| Enterprise filter | ~~chat syntax |
|------------------|--------------|
| `from:sarah` | `from:sarah` or `from:<@USERID>` |
| `in:engineering` | `in:engineering` |
| `after:2025-01-01` | `after:2025-01-01` |
| `before:2025-02-01` | `before:2025-02-01` |
| `type:thread` | `is:thread` |
| `type:file` | `has:file` |

### ~~knowledge base (Wiki)

**Semantic search** — Use for conceptual queries:
```
descriptive_query: "API migration timeline and decision rationale"
```

**Keyword search** — Use for exact terms:
```
query: "API migration"
query: "\"API migration timeline\""  (exact phrase)
```

### ~~project tracker

**Task search:**
```
text: "API migration"
workspace: [workspace_id]
completed: false  (for status queries)
assignee_any: "me"  (for "my tasks" queries)
```

**Filter mapping:**
| Enterprise filter | ~~project tracker parameter |
|------------------|----------------|
| `from:sarah` | `assignee_any` or `created_by_any` |
| `after:2025-01-01` | `modified_on_after: "2025-01-01"` |
| `type:milestone` | `resource_subtype: "milestone"` |

## Result Ranking

### Relevance Scoring

Score each result on these factors (weighted by query type):

| Factor | Weight (Decision) | Weight (Status) | Weight (Document) | Weight (Factual) |
|--------|-------------------|------------------|--------------------|-------------------|
| Keyword match | 0.3 | 0.2 | 0.4 | 0.3 |
| Freshness | 0.3 | 0.4 | 0.2 | 0.1 |
| Authority | 0.2 | 0.1 | 0.3 | 0.4 |
| Completeness | 0.2 | 0.3 | 0.1 | 0.2 |

### Authority Hierarchy

Depends on query type:

**For factual/policy questions:**
```
Wiki/Official docs > Shared documents > Email announcements > Chat messages
```

**For "what happened" / decision questions:**
```
Meeting notes > Thread conclusions > Email confirmations > Chat messages
```

**For status questions:**
```
Task tracker > Recent chat > Status docs > Email updates
```

## Handling Ambiguity

When a query is ambiguous, prefer asking one focused clarifying question over guessing:

```
Ambiguous: "search for the migration"
→ "I found references to a few migrations. Are you looking for:
   1. The database migration (Project Phoenix)
   2. The cloud migration (AWS → GCP)
   3. The email migration (Exchange → O365)"
```

Only ask for clarification when:
- There are genuinely distinct interpretations that would produce very different results
- The ambiguity would significantly affect which sources to search

Do NOT ask for clarification when:
- The query is clear enough to produce useful results
- Minor ambiguity can be resolved by returning results from multiple interpretations

## Fallback Strategies

When a source is unavailable or returns no results:

1. **Source unavailable**: Skip it, search remaining sources, note the gap
2. **No results from a source**: Try broader query terms, remove date filters, try alternate keywords
3. **All sources return nothing**: Suggest query modifications to the user
4. **Rate limited**: Note the limitation, return results from other sources, suggest retrying later

### Query Broadening

If initial queries return too few results:
```
Original: "PostgreSQL migration Q2 timeline decision"
Broader:  "PostgreSQL migration"
Broader:  "database migration"
Broadest: "migration"
```

Remove constraints in this order:
1. Date filters (search all time)
2. Source/location filters
3. Less important keywords
4. Keep only core entity/topic terms

## Parallel Execution

Always execute searches across sources in parallel, never sequentially. The total search time should be roughly equal to the slowest single source, not the sum of all sources.

```
[User query]
     ↓ decompose
[~~chat query] [~~email query] [~~cloud storage query] [Wiki query] [~~project tracker query]
     ↓            ↓            ↓              ↓            ↓
  (parallel execution)
     ↓
[Merge + Rank + Deduplicate]
     ↓
[Synthesized answer]
```
````

</details>
