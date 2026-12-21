# WebSockets 5分プリペイライトランブック

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/websockets/RUNBOOK.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/websockets/RUNBOOK.md`

# WebSockets 5分プリペイライトランブック

ディープデバッグの前にこれを使用してください。一般的なZoomWebSocketsの故障を迅速にキャッチします。

## スキル Doc 標準ノート

- エージェントスキル標準のエントリーポイントは`SKILL.md`です。
- 必要なスキルファイルではなく、運用慣行(推奨)です。
- `SKILL.md` より大きなスキルのドキュメントのナビゲーション・コンベンションです。

## 1) OAuthトークン生成の確認

- S2S認証とアカウントIDを使用します。
- トークンエンドポイント: `https://zoom.us/oauth/token`
- 有効期限が切れる前にトークンをリフレッシュします。

### トークンのSanityチェック

- トークン応答を検証するとJSONが含まれ、 `access_token` .
- レコードトークンは、積極的に取り除かれ、そして再生します。
- authが断続的に失敗した場合は、クロックスキューとキャッシュされたトークンのスタイルをチェックしてください。

## 2) サブスクリプション構成の確認

- WebSockets デリバリータイプで作成されたイベントサブスクリプション。
- 選択されたイベントの種類と保存が必要です。

## 3) 接続 URL と Auth の確認

- Zoomサブスクリプション設定から、WebSocket URL を正確に使用してください。
- プロトコル/ヘッダーで必要なアクセストークンを添付します。

## 4) 操業時間信頼性を確認して下さい

- バックオフとのリコネクションを実装。
- ハートビート/ピンポンとコネクションのライフサイクルイベントを処理します。
- 複数の労働者が実行した場合、重複する消費者を防ぐ。

### 最小限の信頼性方針

- バックオフ:ジッタに指数関数的。
- 持続的な失敗の後で帽子のretriesそして警報。
- 各環境でサブスクリプションストリームごとに1つのアクティブな消費者だけを確保します。

## 5)イベント処理のセマティクスの確認

- 注文を慎重に処理します。.
- イベントハンドラを意図しないようにする。
- ログイベントIDと配信タイムスタンプ。

## 6) 速い調査

- アクセストークンはリクエストを成功させ、JSON を返します。
- WebSocketは、少なくとも1つの購読イベントを接続し、受信します。
- 強制切断後、パスの動作を再接続します。

### コピー/ペースト検証コマンド

``````text
# 1) S2Sトークンリクエストの検証
curl -X POST "https://zoom.us/oauth/token" \
  -H "Authorization: Basic $(printf '%s:%s' "$ZOOM_CLIENT_ID" "$ZOOM_CLIENT_SECRET" | base64)" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=account_credentials&account_id=$ZOOM_ACCOUNT_ID"

# 2) トークンによる基本的なZoomAPIプローブ
curl -X GET "https://api.zoom.us/v2/users/me" \
  -H "Authorization: Bearer $ZOOM_ACCESS_TOKEN"

# 3) テールアプリは、テストを再接続する間ログをログに記録します
pm2 logs your-websocket-service --lines 120
``````

期待:トークン/ APIプローブはJSONを返します。Websocketサービスログは、接続→再接続シーケンスを受け取ります。

## 7) 速い決定の木

- **接続拒否/閉鎖** -> トークン無効、間違ったURL、またはサブスクリプション設定の問題。
- **接続されたイベントがない場合** -> 間違ったイベント選択やトリガーなしのアクティビティ.
- **イベントの嵐/重複** → 欠損/出欠の論理。

## 8) WebSockets対Webhooksガードレール

- ご使用の場合、永続性低遅延の配送を必要としない場合、webhook 配達は操作が簡単です。
- 接続ライフサイクルの監視と再接続動作を保有できるWebSocketを選択します。

---

<details>
<summary>原文を開く</summary>

````text
# WebSockets 5-Minute Preflight Runbook

Use this before deep debugging. It catches common Zoom WebSockets failures quickly.

## Skill Doc Standard Note

- Agent-skill standard entrypoint is `SKILL.md`.
- This runbook is an operational convention (recommended), not a required skill file.
- `SKILL.md` is also a navigation convention for larger skill docs.

## 1) Confirm OAuth Token Generation

- Use S2S credentials and account ID.
- Token endpoint: `https://zoom.us/oauth/token`.
- Refresh token before expiry.

### Token Sanity Checks

- Verify token response is JSON and contains `access_token`.
- Record token expiry and refresh proactively.
- If auth intermittently fails, check for clock skew and stale cached tokens.

## 2) Confirm Subscription Configuration

- Event subscription created with WebSockets delivery type.
- Required event types selected and saved.

## 3) Confirm Connection URL and Auth

- Use exact WebSocket URL from Zoom subscription config.
- Attach access token as required by protocol/headers.

## 4) Confirm Runtime Reliability

- Implement reconnect with backoff.
- Handle heartbeat/ping-pong and connection lifecycle events.
- Prevent duplicate consumers if multiple workers run.

### Minimal Reliability Policy

- Backoff: exponential with jitter.
- Cap retries and alert after sustained failures.
- Ensure only one active consumer per subscription stream in each environment.

## 5) Confirm Event Processing Semantics

- Handle ordering assumptions carefully.
- Make event handlers idempotent.
- Log event IDs and delivery timestamps.

## 6) Quick Probes

- Access token request succeeds and returns JSON.
- WebSocket connects and receives at least one subscribed event.
- Reconnect path works after forced disconnect.

### Copy/Paste Validation Commands

```bash
# 1) Validate S2S token request
curl -X POST "https://zoom.us/oauth/token" \
  -H "Authorization: Basic $(printf '%s:%s' "$ZOOM_CLIENT_ID" "$ZOOM_CLIENT_SECRET" | base64)" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=account_credentials&account_id=$ZOOM_ACCOUNT_ID"

# 2) Basic Zoom API probe with token
curl -X GET "https://api.zoom.us/v2/users/me" \
  -H "Authorization: Bearer $ZOOM_ACCESS_TOKEN"

# 3) Tail app logs while forcing reconnect tests
pm2 logs your-websocket-service --lines 120
```

Expected: token/API probes return JSON; websocket service logs show connect -> receive -> reconnect sequence.

## 7) Fast Decision Tree

- **Connection refused/closed** -> token invalid, wrong URL, or subscription config issue.
- **Connected but no events** -> wrong event selection or no triggering activity.
- **Event storms/duplicates** -> missing dedupe/idempotency logic.

## 8) WebSockets vs Webhooks Guardrail

- If your use case does not need persistent low-latency delivery, webhook delivery may be simpler to operate.
- Choose WebSockets when you can own connection lifecycle monitoring and reconnect behavior.
````

</details>
