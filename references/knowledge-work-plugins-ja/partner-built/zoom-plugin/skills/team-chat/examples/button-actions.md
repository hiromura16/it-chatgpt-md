# ボタンアクション(チャットボットAPI)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/examples/button-actions.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/examples/button-actions.md`

# ボタンアクション(チャットボットAPI)

メッセージカードのボタンをクリックすると、クリック時にWebhookが送信されます。

## パターン

1. ボタンが一意の`actions.items[]`でカードを送信します。 `value`
2. Zoomは、あなたのwebhookに`interactive_message_actions`を送信します。
3. ハンドラがそのルートに基づいてルーティング `value` .

## ルーティングのヒント

次のような安定したアクション ID を使用します。

- `approve_request`
- `reject_request`
- `open_ticket:123`

---

<details>
<summary>原文を開く</summary>

````text
# Button Actions (Chatbot API)

Buttons in message cards send a webhook when clicked.

## Pattern

1. You send a card with `actions.items[]` where each button has a unique `value`.
2. Zoom sends `interactive_message_actions` to your webhook.
3. Your handler routes based on that `value`.

## Routing Tip

Use stable action IDs like:

- `approve_request`
- `reject_request`
- `open_ticket:123`

````

</details>
