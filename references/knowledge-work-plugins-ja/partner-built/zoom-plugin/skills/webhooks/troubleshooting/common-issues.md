# よくある問題

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/webhooks/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/webhooks/troubleshooting/common-issues.md`

# よくある問題

ZoomWebhooksの統合のための速い診断。

## 署名検証失敗(401/無効なシグネチャ)

**一般的な原因**:
- HMACを計算する **re-serialized** ボディ(異様な空白/キーオーダー)。
- 間違った秘密(webhook secretとOAuthsec)を使っています。
- 正確に`v0:{timestamp}:{body}`接頭辞を含まない。

**修正方法**:
- 正確な生の要求ボディバイト(JSON解析前の生体を捕捉)を使用してシグネチャを確認します。
- 両方を検証します。 `x-zm-signature` と `x-zm-request-timestamp` 階段タイムスタンプを拒否 (再生保護).

参照: [verification.md](../references/verification.md)

## タイムアウト/リトリーズ/重複イベント

**シンプトム** : Zoomレトリー配信、同じイベントを複数回処理します。

**修正方法**:
- 応答速度(確認ASAP、その後の作業)。
- ハンドラの不意(イベントID/タイムスタンプ+ペイロード識別子による)を生成します。

## URL 検証失敗

**シンプトム** : マーケットプレイスのwebhookエンドポイントを有効にすることはできません。検証は失敗します。

**修正方法**:
- `endpoint.url_validation` 正しく応答を実行します(plainToken + CryptoToken)。

参照: [verification.md](../references/verification.md)

---

<details>
<summary>原文を開く</summary>

````text
# Common Issues

Quick diagnostics for Zoom Webhooks integrations.

## Signature Verification Fails (401 / "Invalid signature")

**Common causes**:
- You are computing the HMAC over a **re-serialized** body (different whitespace/key order).
- You are using the wrong secret (webhook secret vs OAuth secret).
- You are not including the `v0:{timestamp}:{body}` prefix exactly.

**Fix**:
- Verify signatures using the exact raw request body bytes (capture raw body before JSON parsing).
- Validate both `x-zm-signature` and `x-zm-request-timestamp` and reject stale timestamps (replay protection).

See: [verification.md](../references/verification.md)

## Timeouts / Retries / Duplicate Events

**Symptom**: Zoom retries delivery, you process the same event multiple times.

**Fix**:
- Respond fast (acknowledge ASAP, then enqueue work).
- Make handlers idempotent (dedupe by event ID/timestamp + payload identifiers).

## URL Validation Fails

**Symptom**: You can’t enable the webhook endpoint in Marketplace; validation fails.

**Fix**:
- Implement `endpoint.url_validation` response correctly (plainToken + encryptedToken).

See: [verification.md](../references/verification.md)

````

</details>
