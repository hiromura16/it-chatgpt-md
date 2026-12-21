# Webhooks - 検証

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/webhooks/references/verification.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/webhooks/references/verification.md`

# Webhooks - 検証

Webhook の認証を検証し、URL の検証を処理します。

## 概要

Zoomは2つの検証メカニズムを提供します:
1. **URL 検証** - 設定時にエンドポイントを検証する
2. **リクエスト署名** - 各Webhookリクエストの確認

## URL 検証

Webhookエンドポイントを設定すると、Zoom は検証リクエストを送信します。

``````text
{
  "event": "endpoint.url_validation",
  "payload": {
    "plainToken": "random_token_string"
  }
}
``````

### 対応必須

Webhook の秘密でトークンをハッシュし、次の応答を行います。

``````text
const crypto = require('crypto');

app.post('/webhook', (req, res) => {
  const { event, payload } = req.body;
  
  if (event === 'endpoint.url_validation') {
    const hashForValidation = crypto
      .createHmac('sha256', WEBHOOK_SECRET_TOKEN)
      .update(payload.plainToken)
      .digest('hex');
    
    return res.json({
      plainToken: payload.plainToken,
      encryptedToken: hashForValidation
    });
  }
  
  // その他のイベントを処理...
  res.status(200).send();
});
``````

## 署名の検証を要求する

各WebhookリクエストはZoomから確認します。

### ヘッダー

| ヘッダー | 説明 |
|--------|-------------|
| `x-zm-signature` | 署名を要求して下さい |
| `x-zm-request-timestamp` | リクエストタイムスタンプ |

### 検証コード

``````text
const crypto = require('crypto');

function verifyWebhook(req) {
  const signature = req.headers['x-zm-signature'];
  const timestamp = req.headers['x-zm-request-timestamp'];
  // JSON 再シリアライズの不一致を避けるために、フレームワークによって捕獲された生体バイトを優先します。
  const body = req.rawBody ? req.rawBody.toString('utf8') : JSON.stringify(req.body);
  
  const message = `v0:${timestamp}:${body}`;
  const hash = crypto
    .createHmac('sha256', WEBHOOK_SECRET_TOKEN)
    .update(message)
    .digest('hex');
  
  const expectedSignature = `v0=${hash}`;
  
  return signature === expectedSignature;
}
``````

## セキュリティベストプラクティス

1. 署名を常に確認
2. 再生攻撃を防ぐタイムスタンプをチェック
3. HTTPS エンドポイントのみを使用する
4. 秘密を安全に保つ

## 参考資料

- **Webhook 検証**: https://developers.zoom.us/docs/api/rest/webhook-reference/#verify-webhook-events

---

<details>
<summary>原文を開く</summary>

````text
# Webhooks - Verification

Verify webhook authenticity and handle URL validation.

## Overview

Zoom provides two verification mechanisms:
1. **URL Validation** - Verify your endpoint during setup
2. **Request Signature** - Verify each webhook request

## URL Validation

When you configure a webhook endpoint, Zoom sends a validation request:

```json
{
  "event": "endpoint.url_validation",
  "payload": {
    "plainToken": "random_token_string"
  }
}
```

### Response Required

Hash the token with your webhook secret and respond:

```javascript
const crypto = require('crypto');

app.post('/webhook', (req, res) => {
  const { event, payload } = req.body;
  
  if (event === 'endpoint.url_validation') {
    const hashForValidation = crypto
      .createHmac('sha256', WEBHOOK_SECRET_TOKEN)
      .update(payload.plainToken)
      .digest('hex');
    
    return res.json({
      plainToken: payload.plainToken,
      encryptedToken: hashForValidation
    });
  }
  
  // Handle other events...
  res.status(200).send();
});
```

## Request Signature Verification

Verify each webhook request is from Zoom:

### Headers

| Header | Description |
|--------|-------------|
| `x-zm-signature` | Request signature |
| `x-zm-request-timestamp` | Request timestamp |

### Verification Code

```javascript
const crypto = require('crypto');

function verifyWebhook(req) {
  const signature = req.headers['x-zm-signature'];
  const timestamp = req.headers['x-zm-request-timestamp'];
  // Prefer raw body bytes captured by your framework to avoid JSON re-serialization mismatches.
  const body = req.rawBody ? req.rawBody.toString('utf8') : JSON.stringify(req.body);
  
  const message = `v0:${timestamp}:${body}`;
  const hash = crypto
    .createHmac('sha256', WEBHOOK_SECRET_TOKEN)
    .update(message)
    .digest('hex');
  
  const expectedSignature = `v0=${hash}`;
  
  return signature === expectedSignature;
}
```

## Security Best Practices

1. Always verify signatures
2. Check timestamp to prevent replay attacks
3. Use HTTPS endpoints only
4. Keep webhook secret secure

## Resources

- **Webhook verification**: https://developers.zoom.us/docs/api/rest/webhook-reference/#verify-webhook-events
````

</details>
