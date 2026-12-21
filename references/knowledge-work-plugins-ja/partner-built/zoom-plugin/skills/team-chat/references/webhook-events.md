# Webhookイベント(チャットボットAPI)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/references/webhook-events.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/references/webhook-events.md`

# Webhookイベント(チャットボットAPI)

一般的な webhook イベントの種類:

- `bot_notification` : ボットをユーザメッセージしたり、コマンドをトリガーしたりする
- `interactive_message_actions` : ボタンをクリック
- `chat_message.submit` : フォームをユーザが送信する
- `bot_installed` : ボットがアカウントに追加
- `app_deauthorized` : ボット削除/アプリの不正使用

## ハンドラチェックリスト

- リクエスト(Zoomの検証ガイダンス)を確認します。
- ペイロードを慎重にパース(信頼できない入力として処理)。
- イベントタイプやアクション値によるルート
- 迅速に対応し、必要に応じて重力作業を非同期化します。

---

<details>
<summary>原文を開く</summary>

````text
# Webhook Events (Chatbot API)

Common webhook event types you will handle:

- `bot_notification`: user messages your bot or triggers a command
- `interactive_message_actions`: user clicks a button
- `chat_message.submit`: user submits a form
- `bot_installed`: bot added to an account
- `app_deauthorized`: bot removed / app deauthorized

## Handler Checklist

- Verify the request (per Zoom's verification guidance).
- Parse payload carefully (treat as untrusted input).
- Route by event type and action values.
- Respond quickly; do heavy work async if needed.

````

</details>
