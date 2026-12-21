# 参考資料　channel-digest.md

[総合目次](../../../README.md) ｜ [Slackでの連絡と検索](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/slack/commands/channel-digest.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/slack/commands/channel-digest.md`

## 定義情報

- 用途　複数のSlackチャンネルで最近のアクティビティの消化をゲット


$ARGUMENTS(ストリップリード)で提供されているコンマ区切りのチャンネル名を付与 `#` それぞれの空白:

1. 引数を個々のチャンネル名にパースします。各名前から`#`と空白のストライプを先頭に表示します。

2. 各チャネルのため:
   a. `slack_search_channels` を使用して、チャンネル ID を検索します。
   b. `slack_read_channel` を使用して、最近のメッセージ(管理可能なものを保つために、チャネルごとの 50 個のメッセージの制限を使用する)を読み込みます。
   c. チャンネルで重要な活動をまとめる:主なトピック、決定、質問、および注目すべきメッセージ。

3. この形式の消化器を提示します。

``````text
   *チャンネルダイジェスト — `<today's date>` *

   *#channel-1*の
   - 要約ポイント1
   - 要約ポイント2

   *#channel-2*の
   - 要約ポイント1
   - 要約ポイント2

   ...
``````

4. 各チャンネルでは、要約を3-5箇条書きに留めておく。 何が実行可能か注目すべきかに焦点を当てます。

5. チャンネルが最近活動していない場合は、最後のメッセージが投稿されたときに静かに言及されていることに注意してください(可視の場合)。

6. チャンネル名が見つからない場合は、残りのチャンネルをユーザに知らせて続行してください。

---

<details>
<summary>原文を開く</summary>

````text
---
description: Get a digest of recent activity across multiple Slack channels
---

Given the comma-separated channel names provided in $ARGUMENTS (strip leading `#` and whitespace from each):

1. Parse the argument into individual channel names. Strip leading `#` and whitespace from each name.

2. For each channel:
   a. Use `slack_search_channels` to find the channel ID.
   b. Use `slack_read_channel` to read recent messages (use a limit of 50 messages per channel to keep things manageable).
   c. Summarize the key activity in that channel: main topics, decisions, questions, and notable messages.

3. Present the digest in this format:

   ```
   *Channel Digest — <today's date>*

   *#channel-1*
   - Summary point 1
   - Summary point 2

   *#channel-2*
   - Summary point 1
   - Summary point 2

   ...
   ```

4. For each channel, keep the summary to 3-5 bullet points maximum. Focus on what's actionable or noteworthy.

5. If a channel has no recent activity, note that it's been quiet and mention when the last message was posted (if visible).

6. If a channel name can't be found, let the user know and continue with the remaining channels.
````

</details>
