# フォーム送信(チャットボットAPI)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/examples/form-submissions.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/examples/form-submissions.md`

# フォーム送信(チャットボットAPI)

カード内のフォームは、ユーザの入力を収集することができます。 投稿はWebhook経由で到着します。

## パターン

1. フォームフィールドでカードを送信します。
2. 受信する `chat_message.submit` webhook.
3. 更新されたカードまたは確認メッセージで入力を検証し、応答します。

## ピットフォールズ

- 常に型(日付、数字)のサーバー側を検証します。
- 投稿されたテキストを信頼できない入力として扱います。

---

<details>
<summary>原文を開く</summary>

````text
# Form Submissions (Chatbot API)

Forms inside cards can collect user input; submissions arrive via webhook.

## Pattern

1. Send a card with form fields.
2. Receive `chat_message.submit` webhook.
3. Validate inputs and respond with an updated card or confirmation message.

## Pitfalls

- Always validate types (dates, numbers) server-side.
- Treat submitted text as untrusted input.

````

</details>
