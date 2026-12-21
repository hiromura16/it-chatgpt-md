# 会議+ Webhooks + OAuthがオーケストレーションをリフレッシュ

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/references/meeting-webhooks-oauth-refresh-orchestration.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/references/meeting-webhooks-oauth-refresh-orchestration.md`

# 会議+ Webhooks + OAuthがオーケストレーションをリフレッシュ

このガイドでは、すべての3つのソリューションを同時に処理する1つのソリューションを実行します。
1. 会議の作成、
2. プロセス webhook の更新,
3. OAuthトークンを安全に更新します。

## 直接回答

このスキルチェーンを使用する:

1. `zoom-general` リクエストを分類する
2. `zoom-oauth` トークンの仲介および更新制御のため
3. `zoom-rest-api` 会議を作成する
4. `zoom-webhooks` リアルタイムの更新を受け取る

最小流量:

``````text
クライアントのリクエスト
  -> TokenBroker.getToken() の
  -> POST /v2/users/{userId}/meetings
  -> パーシストミーティング+ 出欠キー
  -> Zoomは、あなたの侵入にWebhooksを送信
  -> 署名の検証
  -> 出展イベント
  -> 投影作業員のアップデート会議の状態
``````

Webhook サブスクリプションノート:
- 受信機の実装は、アプリコードに住んでいる
- 実際のZoomイベントのサブスクリプションは、マーケットプレースアプリレベルで設定されます
- Zoomが製品固有の管理 API をその正確な表面に公開しない限り、Webhook サブスクリプションの有効化を 1 回リクエストの実行時間 API としてモデル化しません。

## スキルチェーン

1. `zoom-general`
2. `zoom-oauth`
3. `zoom-rest-api`
4. `zoom-webhooks`

## コンポーネントの設計

- `TokenBroker` : 中央アクセストークンキャッシュ+ロックをリフレッシュします。
- `MeetingService` : ブローカーによるREST呼び出し
- `WebhookIngress` : 署名検証+ URL検証+イベントのエンキュー
- `ProjectionWorker` : 会議の状況にイベントを適用します。

## トークンブローカーはロックをリフレッシュします(TypeScript)

``````text
type TokenState = { accessToken: string; expiresAt: number; refreshing?: Promise<string> };

export class TokenBroker {
  private state: TokenState = { accessToken: '', expiresAt: 0 };

  constructor(
    private accountId: string,
    private clientId: string,
    private clientSecret: string,
  ) {}

  async getToken(): Promise<string> {
    const now = Date.now();
    if (this.state.accessToken && now < this.state.expiresAt - 60_000) {
      return this.state.accessToken;
    }

    if (!this.state.refreshing) {
      this.state.refreshing = this.refresh();
      this.state.refreshing.finally(() => { this.state.refreshing = undefined; });
    }

    return this.state.refreshing;
  }

  invalidate() {
    this.state.accessToken = '';
    this.state.expiresAt = 0;
  }

  async forceRefresh(): Promise<string> {
    this.invalidate();
    return this.getToken();
  }

  private async refresh(): Promise<string> {
    const q = new URLSearchParams({ grant_type: 'account_credentials', account_id: this.accountId });
    const basic = Buffer.from(`${this.clientId}:${this.clientSecret}`).toString('base64');

    const res = await fetch(`https://zoom.us/oauth/token?${q.toString()}`, {
      method: 'POST',
      headers: { Authorization: `Basic ${basic}` },
    });

    if (!res.ok) throw new Error(`token_refresh_failed:${res.status}`);
    const data = await res.json() as { access_token: string; expires_in: number };

    this.state.accessToken = data.access_token;
    this.state.expiresAt = Date.now() + data.expires_in * 1000;
    return this.state.accessToken;
  }
}
``````

## 401 再試行式で会議サービス

``````text
export async function createMeeting(tokenBroker: TokenBroker, userId: string, payload: object) {
  async function call(): Promise<Response> {
    const token = await tokenBroker.getToken();
    return fetch(`https://api.zoom.us/v2/users/${encodeURIComponent(userId)}/meetings`, {
      method: 'POST',
      headers: {
        Authorization: `Bearer ${token}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(payload),
    });
  }

  let res = await call();
  if (res.status === 401) {
    await tokenBroker.forceRefresh();
    res = await call(); // 新鮮なトークンで一度再試行
  }

  if (!res.ok) throw new Error(`create_meeting_failed:${res.status}`);
  return res.json();
}
``````

## Webhook Ingress スクルートン

``````text
import crypto from 'crypto';
import type { Request, Response } from 'express';

export function verifyZoomSignature(req: Request, secret: string): boolean {
  const ts = String(req.headers['x-zm-request-timestamp'] || '');
  const sig = String(req.headers['x-zm-signature'] || '');
  const rawBody = (req as any).rawBody || JSON.stringify(req.body);
  const msg = `v0:${ts}:${rawBody}`;
  const expected = `v0=${crypto.createHmac('sha256', secret).update(msg).digest('hex')}`;
  return sig === expected;
}

export async function handleWebhook(req: Request, res: Response, secret: string, enqueue: (e: any) => Promise<void>) {
  if (req.body?.event === 'endpoint.url_validation') {
    const plainToken = req.body.payload?.plainToken;
    const encryptedToken = crypto.createHmac('sha256', secret).update(plainToken).digest('hex');
    return res.json({ plainToken, encryptedToken });
  }

  if (!verifyZoomSignature(req, secret)) {
    return res.status(401).send('invalid_signature');
  }

  await enqueue(req.body); // 耐久性のあるキュー書き込み
  return res.status(200).send('ok');
}
``````

## イベントの処理ルール

- 重複した状態の更新を避けるために、idempotency キーを適用します。
- 注文したイベントの受付は、必要に応じて`last_event_ts`をキープし、必要時にはストール書き込みを拒否します。
- webhook のラグや障害が検出された場合、REST 会議ステータスをポールする調整作業員を追加してください。

## 実行時間設定ノート

- Server-to-Server OAuth ミーティング作成のために、依存しないで、explicit host `userId` /email を渡します。 `me`
- Express では、生のリクエストボディを `express.json({ verify })` にキャプチャし、シグネチャ認証のために使用します。

---

<details>
<summary>原文を開く</summary>

````text
# Meeting + Webhooks + OAuth Refresh Orchestration

This guide implements one solution that handles all three simultaneously:
1. create meeting,
2. process webhook updates,
3. refresh OAuth tokens safely.

## Direct Answer

Use this skill chain:

1. `zoom-general` to classify the request
2. `zoom-oauth` for token brokerage and refresh control
3. `zoom-rest-api` to create the meeting
4. `zoom-webhooks` to receive real-time updates

Minimal flow:

```text
client request
  -> TokenBroker.getToken()
  -> POST /v2/users/{userId}/meetings
  -> persist meeting + idempotency key
  -> Zoom sends webhooks to your ingress
  -> verify signature
  -> enqueue event
  -> projection worker updates meeting state
```

Webhook subscription note:
- the receiver implementation lives in your app code
- the actual Zoom event subscription is configured at the Marketplace app level
- do not model webhook subscription enablement as a per-request runtime API step unless Zoom exposes a product-specific admin API for that exact surface

## Skill Chain

1. `zoom-general`
2. `zoom-oauth`
3. `zoom-rest-api`
4. `zoom-webhooks`

## Component Design

- `TokenBroker`: central access token cache + refresh lock.
- `MeetingService`: REST calls using broker.
- `WebhookIngress`: signature validation + URL validation + event enqueue.
- `ProjectionWorker`: applies events to meeting state.

## Token Broker with Refresh Lock (TypeScript)

```ts
type TokenState = { accessToken: string; expiresAt: number; refreshing?: Promise<string> };

export class TokenBroker {
  private state: TokenState = { accessToken: '', expiresAt: 0 };

  constructor(
    private accountId: string,
    private clientId: string,
    private clientSecret: string,
  ) {}

  async getToken(): Promise<string> {
    const now = Date.now();
    if (this.state.accessToken && now < this.state.expiresAt - 60_000) {
      return this.state.accessToken;
    }

    if (!this.state.refreshing) {
      this.state.refreshing = this.refresh();
      this.state.refreshing.finally(() => { this.state.refreshing = undefined; });
    }

    return this.state.refreshing;
  }

  invalidate() {
    this.state.accessToken = '';
    this.state.expiresAt = 0;
  }

  async forceRefresh(): Promise<string> {
    this.invalidate();
    return this.getToken();
  }

  private async refresh(): Promise<string> {
    const q = new URLSearchParams({ grant_type: 'account_credentials', account_id: this.accountId });
    const basic = Buffer.from(`${this.clientId}:${this.clientSecret}`).toString('base64');

    const res = await fetch(`https://zoom.us/oauth/token?${q.toString()}`, {
      method: 'POST',
      headers: { Authorization: `Basic ${basic}` },
    });

    if (!res.ok) throw new Error(`token_refresh_failed:${res.status}`);
    const data = await res.json() as { access_token: string; expires_in: number };

    this.state.accessToken = data.access_token;
    this.state.expiresAt = Date.now() + data.expires_in * 1000;
    return this.state.accessToken;
  }
}
```

## Meeting Service with 401 Retry-once

```ts
export async function createMeeting(tokenBroker: TokenBroker, userId: string, payload: object) {
  async function call(): Promise<Response> {
    const token = await tokenBroker.getToken();
    return fetch(`https://api.zoom.us/v2/users/${encodeURIComponent(userId)}/meetings`, {
      method: 'POST',
      headers: {
        Authorization: `Bearer ${token}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(payload),
    });
  }

  let res = await call();
  if (res.status === 401) {
    await tokenBroker.forceRefresh();
    res = await call(); // retry once with fresh token
  }

  if (!res.ok) throw new Error(`create_meeting_failed:${res.status}`);
  return res.json();
}
```

## Webhook Ingress Skeleton

```ts
import crypto from 'crypto';
import type { Request, Response } from 'express';

export function verifyZoomSignature(req: Request, secret: string): boolean {
  const ts = String(req.headers['x-zm-request-timestamp'] || '');
  const sig = String(req.headers['x-zm-signature'] || '');
  const rawBody = (req as any).rawBody || JSON.stringify(req.body);
  const msg = `v0:${ts}:${rawBody}`;
  const expected = `v0=${crypto.createHmac('sha256', secret).update(msg).digest('hex')}`;
  return sig === expected;
}

export async function handleWebhook(req: Request, res: Response, secret: string, enqueue: (e: any) => Promise<void>) {
  if (req.body?.event === 'endpoint.url_validation') {
    const plainToken = req.body.payload?.plainToken;
    const encryptedToken = crypto.createHmac('sha256', secret).update(plainToken).digest('hex');
    return res.json({ plainToken, encryptedToken });
  }

  if (!verifyZoomSignature(req, secret)) {
    return res.status(401).send('invalid_signature');
  }

  await enqueue(req.body); // durable queue write
  return res.status(200).send('ok');
}
```

## Event Processing Rules

- Apply idempotency key to avoid duplicate state updates.
- Accept out-of-order events; keep `last_event_ts` and reject stale writes when necessary.
- Add reconciliation worker that polls REST meeting status if webhook lag or failures are detected.

## Runtime Setup Notes

- For Server-to-Server OAuth meeting creation, pass an explicit host `userId`/email instead of relying on `me`.
- In Express, capture raw request body in `express.json({ verify })` and use it for signature verification.
````

</details>
