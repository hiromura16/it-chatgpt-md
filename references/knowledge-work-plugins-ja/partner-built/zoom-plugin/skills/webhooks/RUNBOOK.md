# Webhooks 5分プリフライトのランブック

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/webhooks/RUNBOOK.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/webhooks/RUNBOOK.md`

# Webhooks 5分プリフライトのランブック

ディープデバッグの前にこれを使用してください。一般的なWebhookの故障を迅速にキャッチします。

## スキル Doc 標準ノート

- エージェントスキル標準のエントリーポイントは`SKILL.md`です。
- 必要なスキルファイルではなく、運用慣行(推奨)です。
- `SKILL.md` より大きなスキルのドキュメントのナビゲーション・コンベンションです。

## 1)エンドポイントの到達性の確認

- パブリックHTTPSエンドポイントはZoomから入手できます。
- 正しいサービスパスへのプロキシルートを逆にします。

## 2) 署名の確認

- 生の要求ボディと `x-zm-signature` を検証します。
- 用途 `x-zm-request-timestamp` スタトルタイムスタンプを拒絶する。
- 署名材料の解析したJSONを再認証しないでください。

### 署名式リマインダー

``````text
ペイロード = "v0:" + x-zm-request-timestamp + ":" + raw_body
期待 = "v0=" + HMAC_SHA256 ( webhook_secret , ペイロード)
``````

`raw_body`が元のバイト(プレット・プリント/リストレーション)と異なる場合、検証は失敗します。

## 3) URL の検証処理の確認

- ハンドル `endpoint.url_validation` 正しくチャレンジします。
- 返品のキャンセル `plainToken` と計算 `encryptedToken` 必要であれば。

### URL 検証リマインダー

`event = endpoint.url_validation` , hash `payload.plainToken` と webhook の秘密で両方の値を正確に返します。

## 4)イベントのサブスクリプション設定の確認

- 機能/イベントのサブスクリプションは、アプリの設定で有効になっています。
- 選択されたイベントの種類と保存が必要です。

## 5) 加工パターンの確認

- すぐにHTTP 200に対応。
- 業務ロジックを非同期に処理する。
- ハンドルを、レトリーに不浸透させる。

## 6) 速い調査

- ローカルテストペイロードは、署名パスを検証します。
- Zoomテストイベントはエンドポイントに達し、ログを記録しています。
- ログに反復しない-200応答はありません。

### コピー/ペースト検証コマンド

``````text
# 1) 到達性チェック(Webhookルートに置き換えてください)
curl -sS -i "https://your-domain.example/webhook"

# 2) 試験イベント送信時にサービスログを迅速にチェック
# (ランタイムでコマンドを置換します。 pm2/docker/systemd )
pm2 logs your-service --lines 100

# 3) 利用可能な場合の基本的なエンドポイント健康チェック
curl -sS -i "https://your-domain.example/health"
``````

期待:エンドポイントはHTTPS上で到達可能で、イベントが一度現れ、応答は一貫して2xxです。

## 7) 速い決定の木

- **開催予定なし** -> 到達不能または間違ったサブスクリプションをエンドポイントします。
- **401 無効な署名** -> 生体不一致/シークレット不一致。
- **重複イベント** -> 不利な対応や遅延なし

## 8) 再試行および出血のガードレール

- 自宅でWebhookを配達してください。
- 副作用の前にイベント ID/timestamp/resource キーで重複します。.
- ハンドルを安全に再実行できるようにします。

---

<details>
<summary>原文を開く</summary>

````text
# Webhooks 5-Minute Preflight Runbook

Use this before deep debugging. It catches common webhook failures quickly.

## Skill Doc Standard Note

- Agent-skill standard entrypoint is `SKILL.md`.
- This runbook is an operational convention (recommended), not a required skill file.
- `SKILL.md` is also a navigation convention for larger skill docs.

## 1) Confirm Endpoint Reachability

- Public HTTPS endpoint is reachable from Zoom.
- Reverse proxy routes to the correct service path.

## 2) Confirm Signature Verification

- Verify `x-zm-signature` with raw request body.
- Use `x-zm-request-timestamp` and reject stale timestamps.
- Do not re-serialize parsed JSON for signature material.

### Signature Formula Reminder

```text
payload = "v0:" + x-zm-request-timestamp + ":" + raw_body
expected = "v0=" + HMAC_SHA256(webhook_secret, payload)
```

If `raw_body` differs from original bytes (pretty print/re-stringify), verification fails.

## 3) Confirm URL Validation Handling

- Handle `endpoint.url_validation` challenge correctly.
- Return expected `plainToken` and computed `encryptedToken` when required.

### URL Validation Reminder

On `event = endpoint.url_validation`, hash `payload.plainToken` with your webhook secret and return both values exactly.

## 4) Confirm Event Subscription Setup

- Feature/Event subscriptions enabled in app config.
- Required event types selected and saved.

## 5) Confirm Processing Pattern

- Respond HTTP 200 quickly.
- Process business logic asynchronously.
- Make handlers idempotent for retries.

## 6) Quick Probes

- Local test payload verifies signature path.
- Zoom test event reaches endpoint and is logged.
- No repeated non-200 responses in logs.

### Copy/Paste Validation Commands

```bash
# 1) Reachability check (replace with your webhook route)
curl -sS -i "https://your-domain.example/webhook"

# 2) Check service logs quickly while sending test events
# (replace command with your runtime: pm2/docker/systemd)
pm2 logs your-service --lines 100

# 3) Basic endpoint health check if available
curl -sS -i "https://your-domain.example/health"
```

Expected: endpoint is reachable over HTTPS, events appear once, and responses are consistently 2xx.

## 7) Fast Decision Tree

- **No events received** -> endpoint unreachable or wrong subscription.
- **401 invalid signature** -> raw body mismatch/secret mismatch.
- **Duplicate events** -> no idempotency or delayed responses.

## 8) Retry and Idempotency Guardrail

- Treat webhook delivery as at-least-once.
- Deduplicate by event ID/timestamp/resource key before side effects.
- Keep handlers safe to re-run.
````

</details>
