# 投稿を検索する

[総合目次](../../../../README.md) ｜ [Slackでの連絡と検索](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/slack/skills/slack-search/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/slack/skills/slack-search/SKILL.md`

## 定義情報

- 登録名　`slack-search`
- 用途　Slack の検索を効果的に行うためのガイドです。メッセージ、ファイル、チャンネル、そして人々 を検索します。


# Slack検索

このスキルは、Slack の検索を効果的に行うためのガイダンスで、メッセージやファイル、情報を検索します。

## 使用する場面

Slack で情報を見つける必要があるときは、このスキルを適用します。たとえば、ユーザーがメッセージ、会話、ファイル、または人を見つけようように要求したり、Slack で何が起きているのかを疑問に答える前にコンテキストを収集する必要がある場合などです。

## ツールの検索 概要

| ツール | いつ使うか |
|------|----------|
| `slack_search_public` | パブリックチャネルのみを検索します。ユーザー同意を必要としません。 |
| `slack_search_public_and_private` | プライベート、DM、グループDMなど、あらゆるチャネルを検索できます。ユーザーの同意を得ることが必要です。 |
| `slack_search_channels` | 名前や説明でチャンネルを検索します。 |
| `slack_search_users` | 氏名、Eメール、またはロールで人を見つける。 |

## 戦略検索

### 起動します。 ブロード, その後、ナロー

1. 簡単なキーワードや自然言語の質問から始まります。
2. 結果が多すぎると、フィルタ(`in:`、`from:`)を追加し、日付範囲を設定します。
3. 結果が少ない場合は、フィルタを削除し、同義語または関連語を試してください。

### 右検索モードを選択

- **自然言語の質問**(例:「プロジェクトXの期限」) — ふるまい、概念的検索で、正確なキーワードがわからないところがベストです。
- **キーワード検索** (例: `project X deadline` ) — 特定のコンテンツを見つけるのに最適な

### 複数の検索を使用する

単一の検索に依存しないでください。複雑な質問をより小さい検索に破棄してください。
- トピックを検索する 最初に
- 特定の人の貢献を探し、
- それから特定のチャネルで検索

## 修飾子の参照を検索します

### 位置フィルター
- `in:channel-name` — 特定のチャネル内で検索
- `in:&lt;#C123456>` — ID でチャンネルを検索
- `-in:channel-name` — チャンネルを除外する
- `in:&lt;@U123456>` — DMでユーザを検索

### ユーザーフィルタ
- `from:&lt;@U123456>` — 特定のユーザーからのメッセージ(IDによる)
- `from:username` — ユーザからのメッセージ(Slackユーザ名)
- `to:me` — ダイレクトに送信されたメッセージ

### コンテンツフィルタ
- `is:thread` — スレッドメッセージのみ
- `has:pin` — ピン留めされたメッセージ
- `has:link` — リンクを含むメッセージ
- `has:file` — 添付ファイルによるメッセージ
- `has::emoji:` — 特定の反応のメッセージ

### デイトフィルタ
- `before:YYYY-MM-DD` — 前のメッセージ
- `after:YYYY-MM-DD` — 日後のメッセージ
- `on:YYYY-MM-DD` — 特定の日付のメッセージ
- `during:month` — 特定の月間メッセージ (例: `during:january` )

### テキストマッチング
- `"exact phrase"` — 正確なフレーズをマッチさせる
- `-word` — 単語を含むメッセージを除く
- `wild*` — ワイルドカードマッチング(最低3文字前 `*`)

## ファイル検索

ファイルを検索するには、タイプフィルタで`content_types="files"`パラメータを使用します。
- `type:images` — 画像ファイル
- `type:documents` — ドキュメントファイル
- `type:pdfs` 資料ダウンロード
- `type:spreadsheets` — スプレッドシートファイル
- `type:canvases` — Slack キャンバス

事例: `content_types="files" type:pdfs budget after:2025-01-01`

## 結果のフォローアップ

関連するメッセージを見つけた後:
- スレッドメッセージの完全スレッドコンテキストを取得するには、`slack_read_thread` を使用します。
- 利用条件 `slack_read_channel` とりあえず `oldest` / `latest` コンテキストのために周囲のメッセージを読むタイムスタンプ。
- 結果にIDが表示されるときに、ユーザーが誰であるかを識別するために`slack_read_user_profile`を使用します。

## 注意点

- **ブーリアン演算子は動作しません。** `AND` , `OR` , `NOT` はサポートされていません。スペース(シンプルで、)と`-`を除外するために使用します。
- **育児は仕事しません。** で検索条件をグループ化しようとすると、 `()` .
- **リアルタイム検索は行いません。** 最近のメッセージ(秒数)は検索結果に表示されません。最新のメッセージでは、`slack_read_channel` を使用します。
- **プライベートチャネルアクセス** プライベートチャネルを含む必要がある場合は、`slack_search_public_and_private` を使用しますが、これはユーザーの同意が必要です。

---

<details>
<summary>原文を開く</summary>

````text
---
name: slack-search
description: Guidance for effectively searching Slack to find messages, files, channels, and people
---

# Slack Search

This skill provides guidance for effectively searching Slack to find messages, files, and information.

## When to Use

Apply this skill whenever you need to find information in Slack — including when a user asks you to locate messages, conversations, files, or people, or when you need to gather context before answering a question about what's happening in Slack.

## Search Tools Overview

| Tool | Use When |
|------|----------|
| `slack_search_public` | Searching public channels only. Does not require user consent. |
| `slack_search_public_and_private` | Searching all channels including private, DMs, and group DMs. Requires user consent. |
| `slack_search_channels` | Finding channels by name or description. |
| `slack_search_users` | Finding people by name, email, or role. |

## Search Strategy

### Start Broad, Then Narrow

1. Begin with a simple keyword or natural language question.
2. If too many results, add filters (`in:`, `from:`, date ranges).
3. If too few results, remove filters and try synonyms or related terms.

### Choose the Right Search Mode

- **Natural language questions** (e.g., "What is the deadline for project X?") — Best for fuzzy, conceptual searches where you don't know exact keywords.
- **Keyword search** (e.g., `project X deadline`) — Best for finding specific, exact content.

### Use Multiple Searches

Don't rely on a single search. Break complex questions into smaller searches:
- Search for the topic first
- Then search for specific people's contributions
- Then search in specific channels

## Search Modifiers Reference

### Location Filters
- `in:channel-name` — Search within a specific channel
- `in:<#C123456>` — Search in channel by ID
- `-in:channel-name` — Exclude a channel
- `in:<@U123456>` — Search in DMs with a user

### User Filters
- `from:<@U123456>` — Messages from a specific user (by ID)
- `from:username` — Messages from a user (by Slack username)
- `to:me` — Messages sent directly to you

### Content Filters
- `is:thread` — Only threaded messages
- `has:pin` — Pinned messages
- `has:link` — Messages containing links
- `has:file` — Messages with file attachments
- `has::emoji:` — Messages with a specific reaction

### Date Filters
- `before:YYYY-MM-DD` — Messages before a date
- `after:YYYY-MM-DD` — Messages after a date
- `on:YYYY-MM-DD` — Messages on a specific date
- `during:month` — Messages during a specific month (e.g., `during:january`)

### Text Matching
- `"exact phrase"` — Match an exact phrase
- `-word` — Exclude messages containing a word
- `wild*` — Wildcard matching (minimum 3 characters before `*`)

## File Search

To search for files, use the `content_types="files"` parameter with type filters:
- `type:images` — Image files
- `type:documents` — Document files
- `type:pdfs` — PDF files
- `type:spreadsheets` — Spreadsheet files
- `type:canvases` — Slack Canvases

Example: `content_types="files" type:pdfs budget after:2025-01-01`

## Following Up on Results

After finding relevant messages:
- Use `slack_read_thread` to get the full thread context for any threaded message.
- Use `slack_read_channel` with `oldest`/`latest` timestamps to read surrounding messages for context.
- Use `slack_read_user_profile` to identify who a user is when their ID appears in results.

## Common Pitfalls

- **Boolean operators don't work.** `AND`, `OR`, `NOT` are not supported. Use spaces (implicit AND) and `-` for exclusion.
- **Parentheses don't work.** Don't try to group search terms with `()`.
- **Search is not real-time.** Very recent messages (last few seconds) may not appear in search results. Use `slack_read_channel` for the most recent messages.
- **Private channel access.** Use `slack_search_public_and_private` when you need to include private channels, but note this requires user consent.
````

</details>
