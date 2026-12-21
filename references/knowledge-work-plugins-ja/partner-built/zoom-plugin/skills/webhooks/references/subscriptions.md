# Webhooks - サブスクリプション

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/webhooks/references/subscriptions.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/webhooks/references/subscriptions.md`

# Webhooks - サブスクリプション

リアルタイム通知のWebhookイベントサブスクリプションの設定

## 概要

Zoomイベントに登録して、エンドポイントでリアルタイム通知を受信します。これにより、次のことができます。
- リアルタイムミーティングトラッキング(開始、終了、参加者変更)
- 自動録画処理パイプライン
- ユーザーライフサイクル管理
- スキルチェーン:REST API 呼び出しをイベント主導のワークフローと組み合わせる

## サブスクリプションの構成

### 方法1:マーケットプレイスポータル(セットアップにおすすめ)

1. アプリの検索 [マーケットプレイス](https://marketplace.zoom.us/)
2. ナビゲート **機能** → **イベントのサブスクリプション**
3. サブスクリプション名とエンドポイント URL を追加
4. 購読するイベントを選択
5. 保存してアクティブに

### 方法2:API(プログラム管理)による

Webhook サブスクリプション API を使用して、プログラムのサブスクリプション管理を行います。

#### サブスクリプションの作成

``````text
POST /webhooks/options
``````

``````text
{
  "notification_endpoint_url": "https://your-server.com/zoom/webhook",
  "events": [
    "meeting.started",
    "meeting.ended",
    "meeting.participant_joined",
    "recording.completed"
  ]
}
``````

#### サブスクリプションを入手

``````text
GET /webhooks/options
``````

**応答:**
``````text
{
  "notification_endpoint_url": "https://your-server.com/zoom/webhook",
  "events": [
    "meeting.started",
    "meeting.ended",
    "meeting.participant_joined",
    "recording.completed"
  ]
}
``````

#### サブスクリプションの更新

``````text
PATCH /webhooks/options
``````

``````text
{
  "events": [
    "meeting.started",
    "meeting.ended",
    "recording.completed",
    "user.created"
  ]
}
``````

### サブスクリプション設定

| 設定 | 説明 | 必須 |
|---------|-------------|----------|
| **notification_endpoint_url** | HTTPS エンドポイント (一般にアクセス可能) | はい |
| **イベント情報** | 購読するイベントタイプの配列 | はい |

## イベントカテゴリー

### 会議イベント
| イベント情報 | トリガー |
|-------|---------|
| `meeting.created` | 会議スケジュール |
| `meeting.updated` | 会議の設定変更 |
| `meeting.deleted` | 会議削除 |
| `meeting.started` | 会議が始まります |
| `meeting.ended` | 会議終了 |
| `meeting.participant_joined` | 参加団体 |
| `meeting.participant_left` | 参加する葉 |
| `meeting.sharing_started` | 画面共有が始まります |
| `meeting.sharing_ended` | スクリーンシェアエンド |

### 記録イベント
| イベント情報 | トリガー |
|-------|---------|
| `recording.started` | クラウド録画が始まります |
| `recording.stopped` | クラウド録画のパユース/停止 |
| `recording.paused` | クラウド録画のパユース |
| `recording.resumed` | クラウド録画再開 |
| `recording.completed` | 加工・加工実績あり |
| `recording.trashed` | ゴミ箱に記録が移動 |
| `recording.deleted` | 永久に削除された記録 |
| `recording.recovered` | ゴミから復元された記録 |

### ユーザイベント
| イベント情報 | トリガー |
|-------|---------|
| `user.created` | 新規ユーザー追加 |
| `user.updated` | ユーザの詳細情報が変更されました |
| `user.deleted` | 削除されたユーザ |
| `user.deactivated` | ユーザが非アクティブ化 |
| `user.activated` | アクティブにされるユーザー |

### ウェビナーイベント
| イベント情報 | トリガー |
|-------|---------|
| `webinar.created` | ウェビナースケジュール |
| `webinar.started` | ウェビナーが始まります |
| `webinar.ended` | ウェビナーエンド |
| `webinar.registration_created` | 新規登録 |

## サブスクリプションオブジェクトスキーマ

``````text
{
  "notification_endpoint_url": "string (HTTPS URL)",
  "events": ["array of event type strings"],
  "secret_token": "string (for signature verification)"
}
``````

## コード例

### JavaScript - サブスクリプションチェックでWebhookハンドラをエクスプレス

``````text
const express = require('express');
const crypto = require('crypto');
const axios = require('axios');

const app = express();
app.use(express.json());

// webhook の署名を検証する
function verifyWebhookSignature(req, secret) {
  const message = `v0:${req.headers['x-zm-request-timestamp']}:${JSON.stringify(req.body)}`;
  const hashForVerify = crypto
    .createHmac('sha256', secret)
    .update(message)
    .digest('hex');
  
  const signature = `v0=${hashForVerify}`;
  return signature === req.headers['x-zm-signature'];
}

// ハンドル webhook イベント
app.post('/zoom/webhook', (req, res) => {
  const WEBHOOK_SECRET = process.env.ZOOM_WEBHOOK_SECRET;
  
  if (!verifyWebhookSignature(req, WEBHOOK_SECRET)) {
    return res.status(401).send('Unauthorized');
  }
  
  const { event, payload } = req.body;
  
  switch (event) {
    case 'meeting.started':
      console.log(`Meeting started: ${payload.object.topic}`);
      break;
    case 'meeting.ended':
      console.log(`Meeting ended: ${payload.object.uuid}`);
      break;
    case 'recording.completed':
      processRecording(payload.object);
      break;
  }
  
  res.status(200).send('OK');
});
``````

### JavaScript - API 経由でサブスクリプションを管理する

``````text
async function updateWebhookSubscription(accessToken, events) {
  const response = await axios.patch(
    'https://api.zoom.us/v2/webhooks/options',
    { events },
    {
      headers: {
        'Authorization': `Bearer ${accessToken}`,
        'Content-Type': 'application/json'
      }
    }
  );
  return response.data;
}

// 新規イベントをサブスクリプションに追加する
await updateWebhookSubscription(token, [
  'meeting.started',
  'meeting.ended',
  'recording.completed',
  'user.created',  // 新規イベント
  'user.deleted'   // 新規イベント
]);
``````

## 複数回サブスクリプション

複数のサブスクリプションを以下に作成できます。
- 異なるエンドポイントにさまざまなイベントを送信
- 別々の生産および開発のエンドポイント
- イベントタイプで整理
- 異なるマイクロサービスへのイベントのルート

## スキルチェーン

Webhooks は、一般的に REST API と組み合わせて、スキルチェーンで組み合わされます。

| チェーン | パターン | ユースケース |
|-------|---------|----------|
| REST API → Webhooks の | ミーティングの作成、イベントへの購読 | 会議のライフサイクルを追跡 |
| Webhooks → REST API の | 受取イベント、フェッチの詳細 | 完成版のダウンロード |
| ユーザー API → Webhooks | ユーザ作成、ユーザーイベントへの登録 | ユーザーライフサイクルトラッキング |

**例:イベントトラッキングによるミーティング作成**
``````text
// ステップ1:ミーティングイベント(ワンタイムセットアップ)を購読する
await updateWebhookSubscription(token, ['meeting.started', 'meeting.ended']);

// ステップ2:REST APIで会議を作成
const meeting = await createMeeting(token, { topic: 'Team Standup', type: 2 });

// ステップ3: meeting.started webhookが到着したら、それを追跡します
// ステップ4: meet.ended webhookが到着したら、プロセス出席
``````

スキルチェーンパターンの完全化は、 [ミーティング・ディテールとアビッツ.md](../../general/use-cases/meeting-details-with-events.md) をご覧ください。

## Webhooksのテスト

1. **ローカル開発** : ローカルエンドポイントを調べるために、 [ナグロク](https://ngrok.com/) を使用して
``````text
   ngrok http 3000
``````
2. **Webhookログ** : マーケットプレイスポータル → アプリ → Webhooks → ログをチェック
3. **試験エンドポイント** : ライブ前の署名処理を検証する
4. **再試行の動作** : Zoomレトリーは3回までWebhooks(5xx応答)に失敗しました

## 必要なスコープ

| 範囲 | オペレーション |
|-------|------------|
| `webhook:read:admin` | Webhookの設定を見る |
| `webhook:write:admin` | Webhookの設定を変更 |

## 参考資料

- **Webhooksの概要**: https://developers.zoom.us/docs/api/rest/webhook-reference/
- **イベントの種類**: https://developers.zoom.us/docs/api/rest/reference/zoom-api/events/
- **署名検証** : 参照 [署名検証 - smd](signature-verification.md)

---

<details>
<summary>原文を開く</summary>

````text
# Webhooks - Subscriptions

Configure webhook event subscriptions for real-time notifications.

## Overview

Subscribe to Zoom events to receive real-time notifications at your endpoint. This enables:
- Real-time meeting tracking (started, ended, participant changes)
- Automated recording processing pipelines
- User lifecycle management
- Skill chaining: Combine REST API calls with event-driven workflows

## Configuring Subscriptions

### Method 1: Via Marketplace Portal (Recommended for Setup)

1. Go to your app in [Marketplace](https://marketplace.zoom.us/)
2. Navigate to **Feature** → **Event Subscriptions**
3. Add subscription name and endpoint URL
4. Select events to subscribe to
5. Save and activate

### Method 2: Via API (Programmatic Management)

Use the Webhook Subscriptions API for programmatic subscription management.

#### Create Subscription

```bash
POST /webhooks/options
```

```json
{
  "notification_endpoint_url": "https://your-server.com/zoom/webhook",
  "events": [
    "meeting.started",
    "meeting.ended",
    "meeting.participant_joined",
    "recording.completed"
  ]
}
```

#### Get Subscription

```bash
GET /webhooks/options
```

**Response:**
```json
{
  "notification_endpoint_url": "https://your-server.com/zoom/webhook",
  "events": [
    "meeting.started",
    "meeting.ended",
    "meeting.participant_joined",
    "recording.completed"
  ]
}
```

#### Update Subscription

```bash
PATCH /webhooks/options
```

```json
{
  "events": [
    "meeting.started",
    "meeting.ended",
    "recording.completed",
    "user.created"
  ]
}
```

### Subscription Settings

| Setting | Description | Required |
|---------|-------------|----------|
| **notification_endpoint_url** | Your HTTPS endpoint (must be publicly accessible) | Yes |
| **events** | Array of event types to subscribe to | Yes |

## Event Categories

### Meeting Events
| Event | Trigger |
|-------|---------|
| `meeting.created` | Meeting scheduled |
| `meeting.updated` | Meeting settings changed |
| `meeting.deleted` | Meeting deleted |
| `meeting.started` | Meeting begins |
| `meeting.ended` | Meeting ends |
| `meeting.participant_joined` | Participant joins |
| `meeting.participant_left` | Participant leaves |
| `meeting.sharing_started` | Screen share begins |
| `meeting.sharing_ended` | Screen share ends |

### Recording Events
| Event | Trigger |
|-------|---------|
| `recording.started` | Cloud recording begins |
| `recording.stopped` | Cloud recording paused/stopped |
| `recording.paused` | Cloud recording paused |
| `recording.resumed` | Cloud recording resumed |
| `recording.completed` | Recording processed and available |
| `recording.trashed` | Recording moved to trash |
| `recording.deleted` | Recording permanently deleted |
| `recording.recovered` | Recording restored from trash |

### User Events
| Event | Trigger |
|-------|---------|
| `user.created` | New user added |
| `user.updated` | User details changed |
| `user.deleted` | User removed |
| `user.deactivated` | User deactivated |
| `user.activated` | User activated |

### Webinar Events
| Event | Trigger |
|-------|---------|
| `webinar.created` | Webinar scheduled |
| `webinar.started` | Webinar begins |
| `webinar.ended` | Webinar ends |
| `webinar.registration_created` | New registration |

## Subscription Object Schema

```json
{
  "notification_endpoint_url": "string (HTTPS URL)",
  "events": ["array of event type strings"],
  "secret_token": "string (for signature verification)"
}
```

## Code Examples

### JavaScript - Express Webhook Handler with Subscription Check

```javascript
const express = require('express');
const crypto = require('crypto');
const axios = require('axios');

const app = express();
app.use(express.json());

// Verify webhook signature
function verifyWebhookSignature(req, secret) {
  const message = `v0:${req.headers['x-zm-request-timestamp']}:${JSON.stringify(req.body)}`;
  const hashForVerify = crypto
    .createHmac('sha256', secret)
    .update(message)
    .digest('hex');
  
  const signature = `v0=${hashForVerify}`;
  return signature === req.headers['x-zm-signature'];
}

// Handle webhook events
app.post('/zoom/webhook', (req, res) => {
  const WEBHOOK_SECRET = process.env.ZOOM_WEBHOOK_SECRET;
  
  if (!verifyWebhookSignature(req, WEBHOOK_SECRET)) {
    return res.status(401).send('Unauthorized');
  }
  
  const { event, payload } = req.body;
  
  switch (event) {
    case 'meeting.started':
      console.log(`Meeting started: ${payload.object.topic}`);
      break;
    case 'meeting.ended':
      console.log(`Meeting ended: ${payload.object.uuid}`);
      break;
    case 'recording.completed':
      processRecording(payload.object);
      break;
  }
  
  res.status(200).send('OK');
});
```

### JavaScript - Manage Subscriptions via API

```javascript
async function updateWebhookSubscription(accessToken, events) {
  const response = await axios.patch(
    'https://api.zoom.us/v2/webhooks/options',
    { events },
    {
      headers: {
        'Authorization': `Bearer ${accessToken}`,
        'Content-Type': 'application/json'
      }
    }
  );
  return response.data;
}

// Add new events to subscription
await updateWebhookSubscription(token, [
  'meeting.started',
  'meeting.ended',
  'recording.completed',
  'user.created',  // New event
  'user.deleted'   // New event
]);
```

## Multiple Subscriptions

You can create multiple subscriptions to:
- Send different events to different endpoints
- Separate production and development endpoints
- Organize by event type
- Route events to different microservices

## Skill Chaining

Webhooks are commonly combined with REST API in skill chains:

| Chain | Pattern | Use Case |
|-------|---------|----------|
| REST API → Webhooks | Create meeting, subscribe to events | Track meeting lifecycle |
| Webhooks → REST API | Receive event, fetch details | Recording download on completion |
| Users API → Webhooks | Create user, subscribe to user events | User lifecycle tracking |

**Example: Meeting creation with event tracking**
```javascript
// Step 1: Subscribe to meeting events (one-time setup)
await updateWebhookSubscription(token, ['meeting.started', 'meeting.ended']);

// Step 2: Create meeting via REST API
const meeting = await createMeeting(token, { topic: 'Team Standup', type: 2 });

// Step 3: When meeting.started webhook arrives, track it
// Step 4: When meeting.ended webhook arrives, process attendance
```

See [meeting-details-with-events.md](../../general/use-cases/meeting-details-with-events.md) for complete skill chaining patterns.

## Testing Webhooks

1. **Local development**: Use [ngrok](https://ngrok.com/) to expose local endpoint
   ```bash
   ngrok http 3000
   ```
2. **Webhook logs**: Check Marketplace portal → App → Webhooks → Logs
3. **Test endpoint**: Validate signature handling before going live
4. **Retry behavior**: Zoom retries failed webhooks (5xx responses) up to 3 times

## Required Scopes

| Scope | Operations |
|-------|------------|
| `webhook:read:admin` | View webhook settings |
| `webhook:write:admin` | Modify webhook settings |

## Resources

- **Webhooks overview**: https://developers.zoom.us/docs/api/rest/webhook-reference/
- **Event types**: https://developers.zoom.us/docs/api/rest/reference/zoom-api/events/
- **Signature verification**: See [signature-verification.md](signature-verification.md)
````

</details>
