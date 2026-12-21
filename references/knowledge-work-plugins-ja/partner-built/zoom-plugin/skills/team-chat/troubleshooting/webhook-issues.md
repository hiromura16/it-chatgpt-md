# Webhook の問題 (チャットボット API)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/troubleshooting/webhook-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/troubleshooting/webhook-issues.md`

# Webhook の問題 (チャットボット API)

## 参加イベントなし

- エンドポイントが HTTPS 上で公開されていることを確認してください。
- 正しいアプリ/アカウントがインストールされ、購読されていることを確認します。
- 検証設定(シークレットトークン、バリデーションフロー)をチェックします。

## 重複イベント

- 一度にWebhooksを配信することができます。
- 出金(処理されたイベント ID を利用可能な場合)に追加します。

---

<details>
<summary>原文を開く</summary>

````text
# Webhook Issues (Chatbot API)

## No Events Arriving

- Ensure your endpoint is publicly reachable over HTTPS.
- Confirm the correct app/account is installed and subscribed.
- Check verification settings (secret token, validation flow).

## Duplicate Events

- Webhooks can be delivered more than once.
- Add idempotency (store processed event IDs if available).

````

</details>
