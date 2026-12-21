# メッセージを扱う

[総合目次](../../../../README.md) ｜ [Slackでの連絡と検索](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/slack/skills/slack-messaging/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/slack/skills/slack-messaging/SKILL.md`

## 定義情報

- 登録名　`slack-messaging`
- 用途　よくフォーマットされた効果的な Slack メッセージのコンパイルを mrkdwn 構文で行うためのガイダンス


# Slackメッセージングベストプラクティス

よく書式化された効果的なSlackメッセージの投稿をするためのガイダンスです。

## 使用する場面

ユーザーが`slack_send_message`、`slack_send_message_draft`、または`slack_create_canvas`を使用するときにを含むSlackメッセージを書き込み、提案、ドラフト、または助けるときは、このスキルを適用します。

## Slackのフォーマット(mrkdwn)

Slack は独自のマークアップ構文を使っています。 **マクドナルド** , これは標準のMarkdownと異なる. Slackメッセージを作曲する際に必ずmrkdwnを使う:

| 形式 | シンタックス | 補足 |
|--------|--------|-------|
| ボールド | `*text*` | シングルアスタリスク、ダブルなし |
| トピックス | `_text_` | アンダースコア |
| ストライクスルー | `~text~` | ティルド |
| コード(インライン) | `` ` コード ` `` | バックティックス |
| コードブロック | `` ``` コード ``` `` | トリプルバックティックス |
| インフォメーション | `> text` | 角度ブラケット |
| リンク集 | `&lt;url\|display text>` | 角度ブラケットでパイプ分離 |
| ユーザー 言及 | `&lt;@U123456>` | 角度ブラケットのユーザーID |
| チャネルの言及 | `&lt;#C123456>` | 角度ブラケットのチャンネルID |
| 箇条書き | `- item` または `• item` | ダッシュまたは弾丸文字 |
| ナンバーリスト | `1. item` | 期間の続く数 |

### 避けるべき一般的な間違い

- 利用しない `**bold**` (ダブルアスタリスク) — Slack は利用する `*bold*` (単一アスタリスク)
- 利用しない `## headers` — Slack は Markdown ヘッダをサポートしていません。代わりに、自分の行で `*bold text*` を使用します。
- リンクは利用しない`text（`url`）` — Slack は `&lt;url|text>` フォーマットを使用する
- 水平ルールでは`---`を使用しないでください。Slackはこれらをレンダリングしません

## メッセージ構成ガイドライン

- **点をリードします。** 最初の行で最も重要な情報を入力します。多くの人が、最初の行のみが示したモバイルまたは通知でSlackを読み込みます。
- **短くしてください。** 1-3段落の略。メッセージが長い場合は、代わりにキャンバスを使用する検討してください。
- **ラインが寛大に壊れるのをご使用ください。** テキストの壁は読みにくい。空白行で異なる考えを分ける。
- **リストの箇条書きポイントを使用する。** 3+ アイテムを持つものは、実行時文ではなくリストでなければなりません。
- **冷たいキー情報。** 利用条件 `*bold*` 名前、日付、期限、アクション項目など、スキャン時に目立つようにします。

## スレッド対チャネル エチケット

- **スレッドで返信** 特定のメッセージに反応してメインチャネルをクリーンに保つ。
- **'reply_broadcast` を使う**(また、チャンネルに投稿)返信が情報を含む場合にのみ、誰もが見る必要があります。
- **チャンネルに投稿**(スレッドではありません)新しいトピックを立ち上げ、発表、またはグループ全体に質問をするとき。
- **新規スレッドを立ち上げないでください** 既存の会話を継続して、元のメッセージを見つけて返信します。

## トーンとオーディエンス

- チャンネルにトーンをマッチさせる — `#general` は通常、より正式です。 `#random` .
- 単純な認識のための返信メッセージではなく emoji 反応を使用する (MCP ツールは、反応を追加することはできません)。そのため、ユーザーはこれを手動で行うことをお勧めします。
- 発表を書いているときは、コンテキスト、キー情報、行動への呼び出しなど、明確な構造を使用します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: slack-messaging
description: Guidance for composing well-formatted, effective Slack messages using mrkdwn syntax
---

# Slack Messaging Best Practices

This skill provides guidance for composing well-formatted, effective Slack messages.

## When to Use

Apply this skill whenever composing, drafting, or helping the user write a Slack message — including when using `slack_send_message`, `slack_send_message_draft`, or `slack_create_canvas`.

## Slack Formatting (mrkdwn)

Slack uses its own markup syntax called **mrkdwn**, which differs from standard Markdown. Always use mrkdwn when composing Slack messages:

| Format | Syntax | Notes |
|--------|--------|-------|
| Bold | `*text*` | Single asterisks, NOT double |
| Italic | `_text_` | Underscores |
| Strikethrough | `~text~` | Tildes |
| Code (inline) | `` `code` `` | Backticks |
| Code block | `` ```code``` `` | Triple backticks |
| Quote | `> text` | Angle bracket |
| Link | `<url\|display text>` | Pipe-separated in angle brackets |
| User mention | `<@U123456>` | User ID in angle brackets |
| Channel mention | `<#C123456>` | Channel ID in angle brackets |
| Bulleted list | `- item` or `• item` | Dash or bullet character |
| Numbered list | `1. item` | Number followed by period |

### Common Mistakes to Avoid

- Do NOT use `**bold**` (double asterisks) — Slack uses `*bold*` (single asterisks)
- Do NOT use `## headers` — Slack does not support Markdown headers. Use `*bold text*` on its own line instead.
- Do NOT use `[text](url)` for links — Slack uses `<url|text>` format
- Do NOT use `---` for horizontal rules — Slack does not render these

## Message Structure Guidelines

- **Lead with the point.** Put the most important information in the first line. Many people read Slack on mobile or in notifications where only the first line shows.
- **Keep it short.** Aim for 1-3 short paragraphs. If the message is long, consider using a Canvas instead.
- **Use line breaks generously.** Walls of text are hard to read. Separate distinct thoughts with blank lines.
- **Use bullet points for lists.** Anything with 3+ items should be a list, not a run-on sentence.
- **Bold key information.** Use `*bold*` for names, dates, deadlines, and action items so they stand out when scanning.

## Thread vs. Channel Etiquette

- **Reply in threads** when responding to a specific message to keep the main channel clean.
- **Use `reply_broadcast`** (also post to channel) only when the reply contains information everyone needs to see.
- **Post in the channel** (not a thread) when starting a new topic, making an announcement, or asking a question to the whole group.
- **Don't start a new thread** to continue an existing conversation — find and reply to the original message.

## Tone and Audience

- Match the tone to the channel — `#general` is usually more formal than `#random`.
- Use emoji reactions instead of reply messages for simple acknowledgments (though note: the MCP tools can't add reactions, so suggest the user do this manually if appropriate).
- When writing announcements, use a clear structure: context, key info, call to action.
````

</details>
