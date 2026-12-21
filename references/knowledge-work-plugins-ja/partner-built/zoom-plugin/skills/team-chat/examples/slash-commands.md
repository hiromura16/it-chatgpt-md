# コマンドのスラッシュ (Chatbot API)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/examples/slash-commands.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/examples/slash-commands.md`

# コマンドのスラッシュ (Chatbot API)

MarketplaceアプリでSlashコマンドを設定し、Webhookイベントをトリガーします。

## パターン

1. チャットボット機能の設定で`/yourcommand`を設定します。
2. ユーザーはチームチャットでコマンドを実行します。
3. コマンドテキストで、Webhook が `bot_notification` (または同等の) を受け取ります。
4. argsをパースし、メッセージカードに応答します。

## ピットフォールズ

- コマンドはアカウントスコープです。正しいアカウントでテストしていることを確認してください。
- クライアント側の解析に依存しない。サーバー上での解析を行う。

---

<details>
<summary>原文を開く</summary>

````text
# Slash Commands (Chatbot API)

Slash commands are configured on the Marketplace app and trigger webhook events.

## Pattern

1. Configure `/yourcommand` in the Chatbot feature settings.
2. User runs the command in Team Chat.
3. Your webhook receives `bot_notification` (or equivalent) with the command text.
4. Parse args and respond with a message card.

## Pitfalls

- Commands are account-scoped; make sure you're testing in the right account.
- Don’t rely on client-side parsing; parse on your server.

````

</details>
