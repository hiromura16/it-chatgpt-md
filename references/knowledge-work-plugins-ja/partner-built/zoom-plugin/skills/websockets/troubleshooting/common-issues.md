# よくある問題

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/websockets/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/websockets/troubleshooting/common-issues.md`

# よくある問題

ZoomWebSocketsイベントサブスクリプションのための迅速な診断。

## 「WebSocket URL はどこにありますか?」

**シンプトム** : 一般的なものが見つからない `wss://...` みんなのために働くエンドポイント。

**リアルな** : 接続は、サブスクリプション( `subscriptionId`)とアクセストークンによってパラメータ化されます。

参照: [connection.md](../references/connection.md)

## 接続解除/ループの再接続

**一般的な原因**:
- アクセストークンが期限切れ(通常〜1時間)。
- サブスクリプションごとにシングルコネクション制限(新しい接続は、以前のものを閉じる可能性があります)。
- クライアントの心拍/けいれんが処理無し。

**修正方法**:
- トークンを積極的に更新し、新しいトークンと再接続します。
- 指数関数のバックオフ(ジッタ付き)を実行します。
- サブスクリプションごとに1つのアクティブな接続のみを確保します。

## 開催予定なし

**一般的な原因**:
- 購読されたイベントのトピックは、テストの対象と一致しません。
- アカウントの設定で、必要に応じてアプリ/サブスクリプションが有効または展開されていない。

**修正方法**:
- マーケットプレイスでトピックを確認し、実際に購読したイベントを生成します。
- 生の着信メッセージを記録し、解析を検証します。

---

<details>
<summary>原文を開く</summary>

````text
# Common Issues

Quick diagnostics for Zoom WebSockets event subscriptions.

## "Where Is the WebSocket URL?"

**Symptom**: You can’t find a generic `wss://...` endpoint that works for everyone.

**Reality**: Your connection is parameterized by your subscription (`subscriptionId`) and an access token.

See: [connection.md](../references/connection.md)

## Disconnects / Reconnect Loops

**Common causes**:
- Access token expired (typically ~1 hour).
- Single-connection limit per subscription (a new connection may close the previous one).
- No heartbeat/keep-alive handling in your client.

**Fix**:
- Refresh token proactively and reconnect with the new token.
- Implement exponential backoff (with jitter).
- Ensure only one active connection per subscription.

## No Events Received

**Common causes**:
- Subscribed event topics don’t match what you’re testing.
- App/subscription not enabled or not deployed as required by your account settings.

**Fix**:
- Confirm topics in Marketplace and generate an event you actually subscribed to.
- Log raw incoming messages and validate parsing.

````

</details>
