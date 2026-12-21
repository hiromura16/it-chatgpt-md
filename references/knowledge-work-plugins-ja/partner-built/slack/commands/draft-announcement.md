# 参考資料　draft-announcement.md

[総合目次](../../../README.md) ｜ [Slackでの連絡と検索](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/slack/commands/draft-announcement.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/slack/commands/draft-announcement.md`

## 定義情報

- 用途　よくフォーマットされたSlackの通知をドラフトし、それをドラフトとして保存します


$ARGUMENTSで提供されるトピックやコンテキストを提示します。

1. ユーザーの次の明確化質問をしてください(提供されたコンテキストから既にクリアされている質問をしてください):
   - どのチャンネルがこの発表をしたの?
   - 対象者とは?
   - 重要なメッセージや行動への呼び出しは何ですか?
   - 期限や日付がハイライトされますか?
   - 正式でカジュアル、または緊急のトーンは?

2. Slack のフォーマットでベストプラクティスを書いていると発表を行います。
   - Slackのmrkdwn構文を使う: `*bold*` 重点を置いて下さい(ない) `**bold**` ), `_italic_` 二次重点を置いて下さい、 `>` コールアウトの
   - 最も重要な情報で、ポイントを埋めることはありません。
   - 見出しとして機能する明確で記述的な開口部ラインを使用してください。
   - 段落を短く保ち(2-3文 max)。
   - アイテムやアクションの手順のリストに箇条書きポイントを使用します。
   - 関連する emoji をスキャニング (例: :mega: 発表のため、 :calendar: 日付の : point_right : アクション項目) にスキャニングを援助するためにスキャニング.
   - アクションまたは次のステップへの明確な呼び出しで、該当する場合。

3. レビューをユーザーに提示します。トーン、長さ、またはフォーマットを調整するオファー。

4. ユーザが承認したら、`slack_search_channels` を使用して、対象チャンネル ID を見つけ、`slack_send_message_draft` を使って Slack でドラフトを作成します。

5. ユーザーは、このドラフトがSlackで準備ができて、Slackクライアントからレビューして送信できるようにしましょう。

---

<details>
<summary>原文を開く</summary>

````text
---
description: Draft a well-formatted Slack announcement and save it as a draft
---

Given the topic or context provided in $ARGUMENTS:

1. Ask the user the following clarifying questions (skip any that are already clear from the provided context):
   - Which channel should this announcement be posted in?
   - Who is the target audience?
   - What is the key message or call to action?
   - Is there a deadline or date to highlight?
   - What tone is appropriate — formal, casual, or urgent?

2. Compose the announcement following Slack formatting best practices:
   - Use Slack's mrkdwn syntax: `*bold*` for emphasis (not `**bold**`), `_italic_` for secondary emphasis, `>` for callouts.
   - Lead with the most important information — don't bury the point.
   - Use a clear, descriptive opening line that works as a headline.
   - Keep paragraphs short (2-3 sentences max).
   - Use bullet points for lists of items or action steps.
   - Include relevant emoji sparingly to aid scanning (e.g., :mega: for announcements, :calendar: for dates, :point_right: for action items).
   - End with a clear call to action or next step if applicable.

3. Present the draft to the user for review. Offer to adjust tone, length, or formatting.

4. Once the user approves, use `slack_search_channels` to find the target channel ID, then use `slack_send_message_draft` to create the draft in Slack.

5. Let the user know the draft is ready in Slack and they can review and send it from the Slack client.
````

</details>
