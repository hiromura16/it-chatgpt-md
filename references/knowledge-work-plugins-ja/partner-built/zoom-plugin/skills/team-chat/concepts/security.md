# セキュリティベストプラクティス

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/concepts/security.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/concepts/security.md`

# セキュリティベストプラクティス

## ウェビオック

- チームチャットサブスクリプションのZoomの検証メカニズムを使用してWebhookリクエストを確認します。
- 信頼できない入力としてWebhookペイロードを処理し、使用する前にフィールドを検証します。

## OAuth

- リフレッシュトークンを安全に保存(残りで暗号化)。
- クライアントの秘密を漏れた場合に回転させます。
- 優先スコープを最小限に使用してください。

## オペレーション

- webhookエンドポイントにレート制限を追加します。
- ログIDや相関ID(ただし、ログトークン/PIIを避けます)。

---

<details>
<summary>原文を開く</summary>

````text
# Security Best Practices

## Webhooks

- Verify webhook requests using Zoom’s verification mechanism for Team Chat subscriptions.
- Treat webhook payloads as untrusted input; validate fields before using them.

## OAuth

- Store refresh tokens securely (encrypt at rest).
- Rotate client secrets if they leak.
- Use least-privilege scopes.

## Operational

- Add rate limiting on your webhook endpoint.
- Log request IDs and correlation IDs (but avoid logging tokens / PII).

````

</details>
