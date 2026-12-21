# 複数の情報源から知見をまとめる

[総合目次](../../../README.md) ｜ [社内横断検索](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/enterprise-search/skills/knowledge-synthesis/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`enterprise-search/skills/knowledge-synthesis/SKILL.md`

**スキル名**　`knowledge-synthesis`

**説明**　複数の情報源から集めた検索結果の重複を取り除き、一貫した回答にまとめて出典を示す。情報の新しさと情報源の確かさから信頼度を評価し、大量の結果を効果的に要約する。

**利用者による直接呼び出し**　不可（`user-invocable: false`）

# 知見の統合

社内横断検索の仕上げを担う。複数の情報源から取得した検索結果を基に、筋の通った信頼できる回答を作る。

## 目標

次のような検索結果を、

```
~~chat の結果「サラが #eng で『RESTでいきましょう。今回の用途にGraphQLは大がかりすぎます』と発言」
~~email の結果「件名『APIの決定事項』。サラがREST採用の方針と理由を確認したメール」
~~cloud storage の結果「API設計書 v3。REST採用の決定を反映して第2節を更新」
~~project tracker の結果「タスク『APIの方針を確定する』をサラが完了に変更」
```

以下の形にまとめる。

```
チームはAPI再設計にあたり、GraphQLよりもRESTを採用することに決めました。
サラは今回の用途にGraphQLは大がかりすぎると指摘し、この判断を下しました。
火曜日に #engineering で議論し、水曜日にメールで確認した後、
設計書も決定を反映して更新されました。~~project tracker の関連タスクは完了しています。

出典
- ~~chat：#engineering のスレッド（1月14日）
- ~~email：サラからの「APIの決定事項」（1月15日）
- ~~cloud storage：「API設計書 v3」（1月15日更新）
- ~~project tracker：「APIの方針を確定する」（1月15日完了）
```

## 重複の除去

### 情報源をまたぐ重複の除去

同じ情報が複数の場所に現れることは多い。重複を見つけて統合する。

**同じ内容を扱っていると判断する手掛かり**

- 本文が同じ、または非常によく似ている。
- 著者や送信者が同じである。
- 記録日時が近い（同じ日、前後の日など）。
- 同じ対象（プロジェクト名、文書、決定事項）に言及している。
- 情報源が別の情報源を参照している（「`~~chat` で議論したように」「メールのとおり」「文書を参照」など）。

**統合の方法**

- ひとつの項目にまとめ、流れの分かる文章にする。
- その情報が載っていたすべての出典を示す。
- 背景や内容が最もそろっている版を本文の基にする。
- 各情報源にしかない詳細を加える。

### 重複をまとめるときの優先順位

複数の情報源に同じ情報がある場合は次の順で優先する。

```
1. 最も内容がそろった版（背景が最も詳しいもの）
2. 最も確かな情報源（公式文書をチャットより優先）
3. 最新版（変化し続ける情報は、最後に更新されたものを採用）
```

### 重複として扱わないもの

次の場合は別の項目として残す。

- 同じ話題を議論しているが、結論が異なる。
- 別々の人が異なる見解を述べている。
- 情報源の間で内容が大きく変化している（ある決定の第1版と第2版など）。
- 対象期間が異なる。

## 引用と出典の明示

統合した回答に含まれる主張は、すべて出典までたどれるようにする。

### 出典の書き方

特定の資料を直接参照する場合は本文中に書く。

```
サラは水曜日のメールでREST採用の方針を確認しました。
この内容を反映して設計書が更新されました（~~cloud storage「API設計書 v3」）。
```

出典を漏れなく示すため、末尾にも一覧を付ける。

```
出典
- ~~chat：#engineering での議論（1月14日）。最初に決定したスレッド
- ~~email：サラ・チェンからの「APIの決定事項」（1月15日）。正式な確認
- ~~cloud storage：「API設計書 v3」（最終変更日1月15日）。更新された仕様
```

### 出典を示す際のルール

- 情報源の種類（`~~chat`、`~~email`、`~~cloud storage` など）を必ず記載する。
- 具体的な場所（チャンネル、フォルダー、スレッド）を含める。
- 日付または相対的な時期を含める。
- 関連があれば著者を含める。
- 文書やスレッドのタイトルが分かれば含める。
- `~~chat` ではチャンネル名を記載する。
- `~~email` では件名と送信者を記載する。
- `~~cloud storage` では文書のタイトルを記載する。

## 信頼度の段階

検索結果によって信頼の置ける度合いは異なる。以下の観点で信頼度を評価する。

### 情報の新しさ

| 時期 | 信頼度への影響 |
|---------|------------------|
| 今日・昨日 | 現状を把握するうえで信頼度が高い |
| 今週 | 十分な信頼度がある |
| 今月 | 中程度。既に変化している可能性がある |
| 1か月より前 | 信頼度が下がる。古くなっている可能性を明記する |

状況に関する質問では新しさを強く重視する。方針や事実に関する質問では、新しさの重みを下げる。

### 情報源の確かさ

| 情報源の種類 | 確かさの度合い |
|-------------|----------------|
| 公式Wiki・ナレッジベース | 最高。内容が選別され、保守されている |
| 共有文書（最終版） | 高い。意図して公開されたもの |
| メールによる告知 | 高い。正式な連絡 |
| 議事録 | 中〜高。一部が抜けている場合がある |
| チャットのメッセージ（スレッドの結論） | 中程度。非公式だが即時性がある |
| チャットのメッセージ（スレッドの途中） | やや低い。最終的な立場を反映していない場合がある |
| 文書の下書き | 低い。未確定 |
| タスクへのコメント | 状況次第。コメントした人によって異なる |

### 信頼度を表現する

信頼度が高い場合（新しく確かな複数の情報源が一致）

```
チームはAPI再設計にRESTを採用すると決めました。[直接的な表現]
```

信頼度が中程度の場合（出典がひとつ、またはやや古い）

```
先月の #engineering での議論によると、
チームはAPI再設計にRESTを採用する方向に傾いていました。
その後、方針が変わった可能性があります。
```

信頼度が低い場合（古いデータ、非公式の情報源、または矛盾する手掛かり）

```
~~chat に3か月前のAPI移行の議論への言及がありましたが、
正式な決定文書は見つかりませんでした。情報が古い可能性があります。
現状をチームに確認することをお勧めします。
```

### 矛盾する情報

情報源ごとに内容が異なる場合の例。

```
APIの方針について、食い違う情報が見つかりました。
- 1月10日の ~~chat での議論ではGraphQLが提案されました。
- 1月15日のサラのメールではRESTの採用が確認されました。
- 設計書（1月15日更新）にはRESTが反映されています。

最近の情報源によると最終決定はRESTですが、
それ以前の ~~chat での議論では最初にGraphQLを検討していました。
```

ひとつの版だけを黙って選ぶことは避け、必ず食い違いを表に出す。

## 要約の方針

### 少数の検索結果（1〜5件）

各結果を背景とともに提示する。要約は不要で、すべてを利用者に伝える。

```
[結果を統合した直接の回答]

[情報源1の詳細]
[情報源2の詳細]

出典　[すべての出典情報]
```

### 中程度の検索結果（5〜15件）

テーマ別にまとめ、グループごとに要約する。

```
[全体の回答]

テーマ1　[関連結果の要約]
テーマ2　[関連結果の要約]

主な出典　[関連性が高い上位3〜5件]
全結果　[情報源]で[件数]件が見つかった
```

### 大量の検索結果（15件以上）

全体像をまとめ、必要に応じて詳細に進めるようにする。

```
[最も関連性の高い結果に基づく全体の回答]

概要
- [重要な発見1]（N件の情報源が裏付け）
- [重要な発見2]（N件の情報源が裏付け）
- [重要な発見3]（N件の情報源が裏付け）

主な出典
- [最も確かで関連性の高い情報源]
- [関連性が2番目に高い情報源]
- [関連性が3番目に高い情報源]

[情報源の一覧]で合計[総件数]件の結果が見つかりました。
特に詳しく調べたい点はありますか？
```

### 要約のルール

- 検索方法の説明より先に答えを書く。
- 検索結果をそのまま列挙せず、筋の通った文章にまとめる。
- 情報源が異なっても関連する項目をひとまとめにする。
- 重要なニュアンスや留意事項を残す。
- 利用者がさらに調べるかどうか判断できるだけの詳細を含める。
- 結果が多かった場合は、さらに詳しく説明できることを必ず伝える。

## 統合の流れ

```
[全情報源の未加工の検索結果]
          ↓
[1. 重複除去　複数の情報源にある同じ情報を統合]
          ↓
[2. グループ化　関連する結果をテーマや話題でまとめる]
          ↓
[3. 順位付け　グループと項目を質問との関連性順に並べる]
          ↓
[4. 信頼度の評価　新しさ × 情報源の確かさ × 一致度]
          ↓
[5. 統合　出典を示した一貫性のある回答を書く]
          ↓
[6. 書式の選択　結果の件数に合う詳しさを選ぶ]
          ↓
[出典付きの筋の通った回答]
```

## 避けたいパターン

**避けること**

- 「`~~chat` では……、`~~email` では……、`~~cloud storage` では……」と情報源別に結果を並べる。
- キーワードが一致したという理由だけで、関係のない結果を含める。
- 検索方法の説明に答えを埋もれさせる。
- 矛盾があるのに、その点を指摘せずに提示する。
- 出典を省略する。
- 確かでない情報を、十分な裏付けのある事実と同じ確信を持って伝える。
- 要約しすぎて役立つ詳細を失う。

**心掛けること**

- 答えを先に書く。
- 情報源の枠を越えて話題別にまとめる。
- 必要に応じて信頼度を明示する。
- 矛盾をはっきり示す。
- すべての主張に出典を付ける。
- 結果が多いときは、より詳しく調べられることを伝える。

---

<details>
<summary>原文を開く</summary>

````text
---
name: knowledge-synthesis
description: Combines search results from multiple sources into coherent, deduplicated answers with source attribution. Handles confidence scoring based on freshness and authority, and summarizes large result sets effectively.
user-invocable: false
---

# Knowledge Synthesis

The last mile of enterprise search. Takes raw results from multiple sources and produces a coherent, trustworthy answer.

## The Goal

Transform this:
```
~~chat result: "Sarah said in #eng: 'let's go with REST, GraphQL is overkill for our use case'"
~~email result: "Subject: API Decision — Sarah's email confirming REST approach with rationale"
~~cloud storage result: "API Design Doc v3 — updated section 2 to reflect REST decision"
~~project tracker result: "Task: Finalize API approach — marked complete by Sarah"
```

Into this:
```
The team decided to go with REST over GraphQL for the API redesign. Sarah made the
call, noting that GraphQL was overkill for the current use case. This was discussed
in #engineering on Tuesday, confirmed via email Wednesday, and the design doc has
been updated to reflect the decision. The related ~~project tracker task is marked complete.

Sources:
- ~~chat: #engineering thread (Jan 14)
- ~~email: "API Decision" from Sarah (Jan 15)
- ~~cloud storage: "API Design Doc v3" (updated Jan 15)
- ~~project tracker: "Finalize API approach" (completed Jan 15)
```

## Deduplication

### Cross-Source Deduplication

The same information often appears in multiple places. Identify and merge duplicates:

**Signals that results are about the same thing:**
- Same or very similar text content
- Same author/sender
- Timestamps within a short window (same day or adjacent days)
- References to the same entity (project name, document, decision)
- One source references another ("as discussed in ~~chat", "per the email", "see the doc")

**How to merge:**
- Combine into a single narrative item
- Cite all sources where it appeared
- Use the most complete version as the primary text
- Add unique details from each source

### Deduplication Priority

When the same information exists in multiple sources, prefer:
```
1. The most complete version (fullest context)
2. The most authoritative source (official doc > chat)
3. The most recent version (latest update wins for evolving info)
```

### What NOT to Deduplicate

Keep as separate items when:
- The same topic is discussed but with different conclusions
- Different people express different viewpoints
- The information evolved meaningfully between sources (v1 vs v2 of a decision)
- Different time periods are represented

## Citation and Source Attribution

Every claim in the synthesized answer must be attributable to a source.

### Attribution Format

Inline for direct references:
```
Sarah confirmed the REST approach in her email on Wednesday.
The design doc was updated to reflect this (~~cloud storage: "API Design Doc v3").
```

Source list at the end for completeness:
```
Sources:
- ~~chat: #engineering discussion (Jan 14) — initial decision thread
- ~~email: "API Decision" from Sarah Chen (Jan 15) — formal confirmation
- ~~cloud storage: "API Design Doc v3" last modified Jan 15 — updated specification
```

### Attribution Rules

- Always name the source type (~~chat, ~~email, ~~cloud storage, etc.)
- Include the specific location (channel, folder, thread)
- Include the date or relative time
- Include the author when relevant
- Include document/thread titles when available
- For ~~chat, note the channel name
- For ~~email, note the subject line and sender
- For ~~cloud storage, note the document title

## Confidence Levels

Not all results are equally trustworthy. Assess confidence based on:

### Freshness

| Recency | Confidence impact |
|---------|------------------|
| Today / yesterday | High confidence for current state |
| This week | Good confidence |
| This month | Moderate — things may have changed |
| Older than a month | Lower confidence — flag as potentially outdated |

For status queries, heavily weight freshness. For policy/factual queries, freshness matters less.

### Authority

| Source type | Authority level |
|-------------|----------------|
| Official wiki / knowledge base | Highest — curated, maintained |
| Shared documents (final versions) | High — intentionally published |
| Email announcements | High — formal communication |
| Meeting notes | Moderate-high — may be incomplete |
| Chat messages (thread conclusions) | Moderate — informal but real-time |
| Chat messages (mid-thread) | Lower — may not reflect final position |
| Draft documents | Low — not finalized |
| Task comments | Contextual — depends on commenter |

### Expressing Confidence

When confidence is high (multiple fresh, authoritative sources agree):
```
The team decided to use REST for the API redesign. [direct statement]
```

When confidence is moderate (single source or somewhat dated):
```
Based on the discussion in #engineering last month, the team was leaning
toward REST for the API redesign. This may have evolved since then.
```

When confidence is low (old data, informal source, or conflicting signals):
```
I found a reference to an API migration discussion from three months ago
in ~~chat, but I couldn't find a formal decision document. The information
may be outdated. You might want to check with the team for current status.
```

### Conflicting Information

When sources disagree:
```
I found conflicting information about the API approach:
- The ~~chat discussion on Jan 10 suggested GraphQL
- But Sarah's email on Jan 15 confirmed REST
- The design doc (updated Jan 15) reflects REST

The most recent sources indicate REST was the final decision,
but the earlier ~~chat discussion explored GraphQL first.
```

Always surface conflicts rather than silently picking one version.

## Summarization Strategies

### For Small Result Sets (1-5 results)

Present each result with context. No summarization needed — give the user everything:
```
[Direct answer synthesized from results]

[Detail from source 1]
[Detail from source 2]

Sources: [full attribution]
```

### For Medium Result Sets (5-15 results)

Group by theme and summarize each group:
```
[Overall answer]

Theme 1: [summary of related results]
Theme 2: [summary of related results]

Key sources: [top 3-5 most relevant sources]
Full results: [count] items found across [sources]
```

### For Large Result Sets (15+ results)

Provide a high-level synthesis with the option to drill down:
```
[Overall answer based on most relevant results]

Summary:
- [Key finding 1] (supported by N sources)
- [Key finding 2] (supported by N sources)
- [Key finding 3] (supported by N sources)

Top sources:
- [Most authoritative/relevant source]
- [Second most relevant]
- [Third most relevant]

Found [total count] results across [source list].
Want me to dig deeper into any specific aspect?
```

### Summarization Rules

- Lead with the answer, not the search process
- Do not list raw results — synthesize them into narrative
- Group related items from different sources together
- Preserve important nuance and caveats
- Include enough detail that the user can decide whether to dig deeper
- Always offer to provide more detail if the result set was large

## Synthesis Workflow

```
[Raw results from all sources]
          ↓
[1. Deduplicate — merge same info from different sources]
          ↓
[2. Cluster — group related results by theme/topic]
          ↓
[3. Rank — order clusters and items by relevance to query]
          ↓
[4. Assess confidence — freshness × authority × agreement]
          ↓
[5. Synthesize — produce narrative answer with attribution]
          ↓
[6. Format — choose appropriate detail level for result count]
          ↓
[Coherent answer with sources]
```

## Anti-Patterns

**Do not:**
- List results source by source ("From ~~chat: ... From ~~email: ... From ~~cloud storage: ...")
- Include irrelevant results just because they matched a keyword
- Bury the answer under methodology explanation
- Present conflicting info without flagging the conflict
- Omit source attribution
- Present uncertain information with the same confidence as well-supported facts
- Summarize so aggressively that useful detail is lost

**Do:**
- Lead with the answer
- Group by topic, not by source
- Flag confidence levels when appropriate
- Surface conflicts explicitly
- Attribute all claims to sources
- Offer to go deeper when result sets are large
````

</details>
