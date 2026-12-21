# 参考資料　summarize-channel.md

[総合目次](../../../README.md) ｜ [Slackでの連絡と検索](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/slack/commands/summarize-channel.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/slack/commands/summarize-channel.md`

## 定義情報

- 用途　Slack チャネルで最近のアクティビティをまとめる


$ARGUMENTSで提供されているチャンネル名を提示 (任意のリードをストリップ `#` ):

1. 指定されたチャンネル名でチャンネルIDを見つけるには、`slack_search_channels`ツールを使用します。検索する前に、引数から`#`を任意のリードします。
2. `slack_read_channel` ツールを使用して、チャンネルから最新のメッセージを読み込む (デフォルトでは 100 メッセージの制限)。
3. 返信にスレッドを持つメッセージについては、`slack_read_thread` を使用してスレッドの内容を読み込み、サマリーはスレッドされたディスカッションをキャプチャします。
4. トピックやテーマによって組織される簡潔な要約を生成します。要約には以下が含まれます:
   - 議論のメイントピックの概要
   - 重要な決定事項または行動項目について述べた
   - 通知や更新
   - アクティブスレッドとその結論(もしあれば)
5. 要約スキャン可能を維持 — トピックによってグループ化された短い箇条書きポイントを使用します。 関連するときに何を言っていた言及した言及(例、決定、行動項目)。
6. チャネルが最近あまり活動していない場合は、メッセージが投稿された最後の時間に注意してください。

---

<details>
<summary>原文を開く</summary>

````text
---
description: Summarize recent activity in a Slack channel
---

Given the channel name provided in $ARGUMENTS (strip any leading `#`):

1. Use the `slack_search_channels` tool to find the channel ID for the provided channel name. Strip any leading `#` from the argument before searching.
2. Use the `slack_read_channel` tool to read recent messages from the channel (default limit of 100 messages).
3. For any messages that have threads with replies, use `slack_read_thread` to read the thread contents so the summary captures threaded discussions.
4. Produce a concise summary organized by topic or theme. The summary should include:
   - An overview of the main topics discussed
   - Key decisions or action items mentioned
   - Notable announcements or updates
   - Active threads and their conclusions (if any)
5. Keep the summary scannable — use short bullet points grouped by topic. Mention who said what when it's relevant (e.g., decisions, action items).
6. If the channel has very little recent activity, say so and note the last time a message was posted.
````

</details>
