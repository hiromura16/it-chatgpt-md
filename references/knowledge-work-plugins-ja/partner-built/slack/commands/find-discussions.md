# 参考資料　find-discussions.md

[総合目次](../../../README.md) ｜ [Slackでの連絡と検索](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/slack/commands/find-discussions.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/slack/commands/find-discussions.md`

## 定義情報

- 用途　Slack チャンネルで特定のトピックに関する議論を見つける


$ARGUMENTSで提供されるトピックを提示しました。

1. トピックに合ったメッセージを検索するには、`slack_search_public`ツールを使用します。トピックを自然言語の質問として最初に使用して、皮脂質の結果のために。
2. 意味のある結果が sparse の場合、トピックからキーの用語を使用してキーワード検索でフォローアップします。
3. 関連する最も結果については、`slack_read_thread` を使用して、完全なスレッドの会話をキャプチャして、完全なディスカッションコンテキストをキャプチャします。
4. 関連する結果を表示します。
   - 各ディスカッションでは、チャンネル名、開始したチャンネル名、会話の簡単なまとめ、日付が表示されます。
   - 複数のチャネルに及ぶ場合、グループ関連のディスカッション。
   - 結論、決定、または未解決の質問を強調表示します。
5. 結果の管理を可能に保つために、トップ5-10の最も関連性の高い議論に出力を制限します。
6. 結果が見つからない場合, 代替検索条件や広範なクエリをユーザーに試すことができます提案.

---

<details>
<summary>原文を開く</summary>

````text
---
description: Find discussions about a specific topic across Slack channels
---

Given the topic provided in $ARGUMENTS:

1. Use the `slack_search_public` tool to search for messages matching the topic. Use the topic as a natural language question first for semantic results.
2. If semantic results are sparse, follow up with a keyword search using key terms from the topic.
3. For the most relevant results, use `slack_read_thread` to fetch full thread conversations so you capture the complete discussion context.
4. Present the results organized by relevance:
   - For each discussion found, show: the channel name, who started it, a brief summary of the conversation, and the date.
   - Group related discussions together if they span multiple channels.
   - Highlight any conclusions, decisions, or unresolved questions.
5. Limit output to the top 5-10 most relevant discussions to keep results manageable.
6. If no results are found, suggest alternative search terms or broader queries the user could try.
````

</details>
