# Webhook Server - CRC検証とシグネチャ検証でExpress.jsを Express.js

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/examples/webhook-server.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/examples/webhook-server.md`

# Webhook Server - CRC検証とシグネチャ検証でExpress.jsを Express.js

ZoomウェブホークイベントをCRC(Challenge-Response Check)検証とHMAC署名検証で受け取るためのプロダクションレディ・ウェブホックサーバの実装。

> **包括的なWebhookの文書** , 見る [webhooks スキル](../../webhooks/SKILL.ja.md) .

## 最初の手順

### 1. 依存関係をインストール

``````text
npm install express body-parser crypto
``````

### 2. 基本的なWebhookサーバー

``````text
const express = require('express');
const crypto = require('crypto');
const app = express();

// Zoomウェブホックの秘密トークン(アプリの機能ページから)
const WEBHOOK_SECRET_TOKEN = process.env.ZOOM_WEBHOOK_SECRET;

// JSON ボディを解析する
app.use(express.json());

// Webhookエンドポイント
app.post('/webhook', (req, res) => {
  const { event, payload } = req.body;

  // ハンドルCRC検証(チャレンジレスポンセチェック)
  if (event === 'endpoint.url_validation') {
    return handleCRC(req, res);
  }

  // 署名を検証する
  if (!verifySignature(req)) {
    console.error('Invalid signature');
    return res.status(401).send('Unauthorized');
  }

  // ハンドルイベント
  handleEvent(event, payload);

  // 常に200秒以内に3秒で対応
  res.status(200).send();
});

app.listen(3000, () => {
  console.log('Webhook server running on port 3000');
});
``````

## CRC(チャレンジレスポンセチェック)検証

Webhook URL を追加したり変更をしたりすると、Zoom は検証リクエストを送信します。3秒以内に応答しなければなりません。

### CRCの流れ

1. Zoomは POST をと送ります `event: "endpoint.url_validation"`
2. サーバは、あなたのwebhookの秘密を使用して `plainToken`をハッシュします
3. 両方を含むJSON対応 `plainToken` と `encryptedToken`

### 導入事例

``````text
function handleCRC(req, res) {
  const { plainToken } = req.body.payload;

  // HMAC-SHA256でプレーントークンをハッシュ
  const encryptedToken = crypto
    .createHmac('sha256', WEBHOOK_SECRET_TOKEN)
    .update(plainToken)
    .digest('hex');

  // 3秒以内に応答
  res.status(200).json({
    plainToken,
    encryptedToken
  });

  console.log('CRC validation successful');
}
``````

### CRCリクエスト例

``````text
{
  "event": "endpoint.url_validation",
  "payload": {
    "plainToken": "qgg8vlvZRS6UYooatFL8Aw"
  },
  "event_ts": 1654503849680
}
``````

### CRC対応事例

``````text
{
  "plainToken": "qgg8vlvZRS6UYooatFL8Aw",
  "encryptedToken": "23a89b634c017e5364a1c8d9c8ea909b60dd5599e2bb04bb1558d9c3a121faa5"
}
``````

## 署名検証

HMAC署名をチェックすることで、Webhookリクエストは実際にZoomから来ていることを確認してください。

### 署名検証フロー

1. 抽出 `x-zm-signature`と`x-zm-request-timestamp`ヘッダー
2. 投稿ナビゲーション: `v0:{timestamp}:{body}`
3. Webhook の秘密を使って HMAC-SHA256 でハッシュメッセージ
4. プレペンド `v0=` ハッシュ
5. 比較する `x-zm-signature` ヘッダー

### 導入事例

``````text
function verifySignature(req) {
  const signature = req.headers['x-zm-signature'];
  const timestamp = req.headers['x-zm-request-timestamp'];

  if (!signature || !timestamp) {
    console.error('Missing signature headers');
    return false;
  }

  // メッセージの構成
  const message = `v0:${timestamp}:${JSON.stringify(req.body)}`;

  // メッセージのハッシュ
  const hashForVerify = crypto
    .createHmac('sha256', WEBHOOK_SECRET_TOKEN)
    .update(message)
    .digest('hex');

  // プレペンドv0=
  const computedSignature = `v0=${hashForVerify}`;

  // 署名を比較する
  return signature === computedSignature;
}
``````

### 署名ヘッダーの例

``````text
POST /webhook HTTP/1.1
Host: example.com
x-zm-signature: v0=a05d830fa017433bc47887f835a00b9ff33d3882f22f63a2986a8es270341
x-zm-request-timestamp: 1658940994
Content-Type: application/json

{"event":"meeting.started","payload":{...}}
``````

## イベントの処理

### イベント ルーター

``````text
function handleEvent(event, payload) {
  switch (event) {
    case 'meeting.created':
      handleMeetingCreated(payload);
      break;

    case 'meeting.started':
      handleMeetingStarted(payload);
      break;

    case 'meeting.ended':
      handleMeetingEnded(payload);
      break;

    case 'meeting.participant_joined':
      handleParticipantJoined(payload);
      break;

    case 'recording.completed':
      handleRecordingCompleted(payload);
      break;

    default:
      console.log(`Unhandled event: ${event}`);
  }
}
``````

### イベントハンドラ

``````text
function handleMeetingStarted(payload) {
  const { id, uuid, topic, start_time } = payload.object;
  console.log(`Meeting started: ${topic} (ID: ${id})`);
  
  // ロジック:通知の送信、録音開始など
  // 例:トリガー自動録画
  // 待ち時間開始クラウド録画(id);
}

function handleMeetingEnded(payload) {
  const { id, uuid, topic, duration } = payload.object;
  console.log(`Meeting ended: ${topic} (Duration: ${duration}min)`);
  
  // ロジック:プロセス分析、トリガーワークフローなど
}

function handleRecordingCompleted(payload) {
  const { id, uuid, topic, recording_files } = payload.object;
  console.log(`Recording ready: ${topic}`);
  
  // 録画のダウンロード(録音 - pipeline.md 参照)
  recording_files.forEach(file => {
    console.log(`- ${file.file_type}: ${file.download_url}`);
    // ダウンロードRecording( file.download_url , file.id);
  });
}

function handleParticipantJoined(payload) {
  const { participant } = payload.object;
  console.log(`Participant joined: ${participant.user_name}`);
  
  // ロジック:出席を追跡し、歓迎メッセージを送る
}
``````

## 完全な生産サーバー

``````text
const express = require('express');
const crypto = require('crypto');
const app = express();

const WEBHOOK_SECRET_TOKEN = process.env.ZOOM_WEBHOOK_SECRET;
const PORT = process.env.PORT || 3000;

// ミドルウェア
app.use(express.json());

// ログのリクエスト
app.use((req, res, next) => {
  console.log(`${new Date().toISOString()} - ${req.method} ${req.path}`);
  next();
});

// Webhookエンドポイント
app.post('/webhook', async (req, res) => {
  try {
    const { event, payload, event_ts } = req.body;

    // CRC検証
    if (event === 'endpoint.url_validation') {
      return handleCRC(req, res);
    }

    // 署名を検証する
    if (!verifySignature(req)) {
      console.error('Signature verification failed');
      return res.status(401).send('Unauthorized');
    }

    // ログイベント
    console.log(`Event received: ${event} at ${new Date(event_ts)}`);

    // ハンドルイベント非同期
    setImmediate(() => {
      handleEvent(event, payload).catch(error => {
        console.error('Error handling event:', error);
      });
    });

    // 即応対応(3秒以内)
    res.status(200).send();

  } catch (error) {
    console.error('Webhook error:', error);
    res.status(500).send('Internal Server Error');
  }
});

// CRC検証
function handleCRC(req, res) {
  const { plainToken } = req.body.payload;

  const encryptedToken = crypto
    .createHmac('sha256', WEBHOOK_SECRET_TOKEN)
    .update(plainToken)
    .digest('hex');

  res.status(200).json({ plainToken, encryptedToken });
  console.log('CRC validation successful');
}

// 署名検証
function verifySignature(req) {
  const signature = req.headers['x-zm-signature'];
  const timestamp = req.headers['x-zm-request-timestamp'];

  if (!signature || !timestamp) {
    return false;
  }

  const message = `v0:${timestamp}:${JSON.stringify(req.body)}`;

  const hashForVerify = crypto
    .createHmac('sha256', WEBHOOK_SECRET_TOKEN)
    .update(message)
    .digest('hex');

  const computedSignature = `v0=${hashForVerify}`;

  return signature === computedSignature;
}

// イベントハンドラ
async function handleEvent(event, payload) {
  switch (event) {
    case 'meeting.started':
      await handleMeetingStarted(payload);
      break;

    case 'meeting.ended':
      await handleMeetingEnded(payload);
      break;

    case 'recording.completed':
      await handleRecordingCompleted(payload);
      break;

    // 必要に応じてイベントハンドラを追加
    default:
      console.log(`Unhandled event: ${event}`);
  }
}

async function handleMeetingStarted(payload) {
  console.log(`Meeting started: ${payload.object.topic}`);
  // 業務ロジック
}

async function handleMeetingEnded(payload) {
  console.log(`Meeting ended: ${payload.object.topic}`);
  // 業務ロジック
}

async function handleRecordingCompleted(payload) {
  console.log(`Recording completed: ${payload.object.topic}`);
  // ロジックをダウンロード (録画 - pipeline.md 参照)
}

// 健康チェック
app.get('/health', (req, res) => {
  res.status(200).json({ status: 'ok', timestamp: new Date().toISOString() });
});

// サーバの起動
app.listen(PORT, () => {
  console.log(`Webhook server running on port ${PORT}`);
  console.log(`Webhook endpoint: ${process.env.PUBLIC_BASE_URL || 'https://YOUR_PUBLIC_BASE_URL'}/webhook`);
});

// グレースフルシャットダウン
process.on('SIGTERM', () => {
  console.log('SIGTERM received, shutting down gracefully');
  process.exit(0);
});
``````

## Webhook 再試行ポリシー

Zoomは自動的に、応答性が失敗したwebhooks **3回**をバックオフで再取得:

1. **第一次再試行** : 初期故障後5分
2. **第2回 再試行** : 再試行後20分
3. **第三回再試行** : 再試行後60分

### 再試行条件

Zoomレンズのretriesのための:
- HTTP ステータス コード ≥ 500
- ネットワークエラー(接続拒否、タイムアウト等)

Zoomは **NOT** 再試行をします。
- HTTP ステータスコード 200-299 (成功)
- HTTP ステータスコード 300-399 (リダイレクト)
- HTTP ステータスコード 400-499 (クライアントエラー)

### 取扱商品

``````text
// 処理されたイベントを追跡して、重複処理を回避
const processedEvents = new Set();

app.post('/webhook', (req, res) => {
  const { event, event_ts, payload } = req.body;

  // ユニークなイベント ID を作成する
  const eventId = `${event}-${event_ts}-${payload.object?.id || ''}`;

  // 既に処理されているかどうか確認(再試行による重複)
  if (processedEvents.has(eventId)) {
    console.log(`Duplicate event: ${eventId}`);
    return res.status(200).send();  // それでも200を返す
  }

  // 加工される印
  processedEvents.add(eventId);

  // ハンドルイベント
  handleEvent(event, payload);

  res.status(200).send();

  // 2時間後の古いエントリをクリーンアップ
  setTimeout(() => processedEvents.delete(eventId), 2 * 60 * 60 * 1000);
});
``````

## Webhook 無効化

Zoomは、Webhookエンドポイントを自動的に無効化します **お電話でのお問い合わせ**。 無効化が6連続で失敗した場合、ZoomはWebhookを無効にします。

### 無効通知

- **2 失敗** : ファーストメール通知
- **4 障害** : 第二メール通知
- **6 失敗** : 無効なWebhook

### 稼働時間を確保

``````text
// モニタリングによる健康チェック
app.get('/health', (req, res) => {
  // 依存関係(データベース、外部APIなど)をチェックする
  const isHealthy = checkDependencies();

  if (isHealthy) {
    res.status(200).json({
      status: 'ok',
      timestamp: new Date().toISOString(),
      uptime: process.uptime()
    });
  } else {
    res.status(503).json({
      status: 'unhealthy',
      timestamp: new Date().toISOString()
    });
  }
});

function checkDependencies() {
  // データベース接続、外部APIなどをチェック
  return true;
}
``````

## 環境変数

``````text
# .env(エネフ)
ZOOM_WEBHOOK_SECRET=your_webhook_secret_token_here
PORT=3000
NODE_ENV=production
``````

### 環境変数の読み込み

``````text
require('dotenv').config();

const WEBHOOK_SECRET_TOKEN = process.env.ZOOM_WEBHOOK_SECRET;

if (!WEBHOOK_SECRET_TOKEN) {
  throw new Error('ZOOM_WEBHOOK_SECRET environment variable is required');
}
``````

## 導入事例

### 条件:

1. **HTTPS 必須** - ZoomのみHTTPSエンドポイントに送信
2. **パブリックURL** - エンドポイントは一般にアクセス可能である必要があります
3. **温度:+40°C** - 証明書の権限(CA)から有効な証明書
4. **FQDN** - 完全修飾されたドメイン名(IPアドレスではありません)
5. **応答時間** - 3秒以内に応答

### デプロイメントオプション

- **ヒーローク**: `git push heroku main`
- **AWS ランバダ** : API Gateway + Lambda 関数を使用する
- **Vercel/Netlify** : サーバーレス機能
- **セルフホスト** : Nginx + Node.js + 暗号化する

### ローカル開発のためのngrok

``````text
# ngrokをインストール
npm install -g ngrok

# サーバの起動
node server.js

# 別の端末では、公開URLに公開
ngrok http 3000

# Zoomウェブホックの設定で HTTPS URL を使用します
# 事例: https://abc123.ngrok.io/webhook
``````

## テスト

### CRC検証のテスト

``````text
WEBHOOK_BASE_URL="http://YOUR_DEV_HOST:3000"

curl -X POST "$WEBHOOK_BASE_URL/webhook" \
  -H "Content-Type: application/json" \
  -d '{
    "event": "endpoint.url_validation",
    "payload": {
      "plainToken": "test_token_123"
    },
    "event_ts": 1654503849680
  }'
``````

期待される応答:
``````text
{
  "plainToken": "test_token_123",
  "encryptedToken": "..."
}
``````

### 試験イベントの処理

``````text
# 有効な署名を生成します
TIMESTAMP=$(date +%s)
MESSAGE="v0:${TIMESTAMP}:{\"event\":\"meeting.started\",\"payload\":{\"object\":{\"id\":\"123\",\"topic\":\"Test\"}}}"
SIGNATURE="v0=$(echo -n "$MESSAGE" | openssl dgst -sha256 -hmac "YOUR_SECRET" -binary | xxd -p)"

WEBHOOK_BASE_URL="http://YOUR_DEV_HOST:3000"

curl -X POST "$WEBHOOK_BASE_URL/webhook" \
  -H "Content-Type: application/json" \
  -H "x-zm-signature: $SIGNATURE" \
  -H "x-zm-request-timestamp: $TIMESTAMP" \
  -d '{"event":"meeting.started","payload":{"object":{"id":"123","topic":"Test Meeting"}}}'
``````

## 共通イベントタイプ

| イベント情報 | 説明 |
|-------|-------------|
| `meeting.created` | 会議作成 |
| `meeting.updated` | 会議の詳細は変更しました |
| `meeting.deleted` | 会議削除 |
| `meeting.started` | 会議が始まります |
| `meeting.ended` | 会議終了 |
| `meeting.participant_joined` | 参加団体 |
| `meeting.participant_left` | 参加する葉 |
| `recording.completed` | クラウド録画の準備 |
| `recording.transcript_completed` | トランスクリプトの準備 |
| `user.created` | ユーザが作成した |
| `user.updated` | 更新されたユーザー |
| `user.deleted` | 削除されたユーザー |

> **イベント情報一覧を見る**: [webhooks スキル](../../webhooks/SKILL.ja.md)

## 関連文書

- [webhooks スキル](../../webhooks/SKILL.ja.md) - 包括的なWebhookの文書
- [記録パイプライン](recording-pipeline.md) - Webhookイベントから録画をダウンロード
- [会議のライフサイクル](meeting-lifecycle.md) - Create/update/delete 会議
- [よくある問題](../troubleshooting/common-issues.md) - Webhookトラブルシューティング

## 参考資料

- [Webhooks の利用](https://developers.zoom.us/docs/api/webhooks/)
- [Webhook サンプルアプリ](https://github.com/zoom/webhook-sample-node.js)
- [イベントの参照](https://developers.zoom.us/docs/api/rest/webhook-reference/)

---

<details>
<summary>原文を開く</summary>

````text
# Webhook Server - Express.js with CRC Validation and Signature Verification

Production-ready webhook server implementation for receiving Zoom webhook events with CRC (Challenge-Response Check) validation and HMAC signature verification.

> **For comprehensive webhook documentation**, see the **[webhooks skill](../../webhooks/SKILL.md)**.

## Quick Start

### 1. Install Dependencies

```bash
npm install express body-parser crypto
```

### 2. Basic Webhook Server

```javascript
const express = require('express');
const crypto = require('crypto');
const app = express();

// Zoom webhook secret token (from your app's Feature page)
const WEBHOOK_SECRET_TOKEN = process.env.ZOOM_WEBHOOK_SECRET;

// Parse JSON bodies
app.use(express.json());

// Webhook endpoint
app.post('/webhook', (req, res) => {
  const { event, payload } = req.body;

  // Handle CRC validation (Challenge-Response Check)
  if (event === 'endpoint.url_validation') {
    return handleCRC(req, res);
  }

  // Verify signature
  if (!verifySignature(req)) {
    console.error('Invalid signature');
    return res.status(401).send('Unauthorized');
  }

  // Handle events
  handleEvent(event, payload);

  // Always respond with 200 within 3 seconds
  res.status(200).send();
});

app.listen(3000, () => {
  console.log('Webhook server running on port 3000');
});
```

## CRC (Challenge-Response Check) Validation

When you add a webhook URL or make changes, Zoom sends a validation request. You must respond within 3 seconds.

### CRC Flow

1. Zoom sends POST with `event: "endpoint.url_validation"`
2. Your server hashes the `plainToken` using your webhook secret
3. Respond with JSON containing both `plainToken` and `encryptedToken`

### Implementation

```javascript
function handleCRC(req, res) {
  const { plainToken } = req.body.payload;

  // Hash the plainToken with HMAC-SHA256
  const encryptedToken = crypto
    .createHmac('sha256', WEBHOOK_SECRET_TOKEN)
    .update(plainToken)
    .digest('hex');

  // Respond within 3 seconds
  res.status(200).json({
    plainToken,
    encryptedToken
  });

  console.log('CRC validation successful');
}
```

### CRC Request Example

```json
{
  "event": "endpoint.url_validation",
  "payload": {
    "plainToken": "qgg8vlvZRS6UYooatFL8Aw"
  },
  "event_ts": 1654503849680
}
```

### CRC Response Example

```json
{
  "plainToken": "qgg8vlvZRS6UYooatFL8Aw",
  "encryptedToken": "23a89b634c017e5364a1c8d9c8ea909b60dd5599e2bb04bb1558d9c3a121faa5"
}
```

## Signature Verification

Verify that webhook requests actually come from Zoom by checking the HMAC signature.

### Signature Verification Flow

1. Extract `x-zm-signature` and `x-zm-request-timestamp` headers
2. Construct message: `v0:{timestamp}:{body}`
3. Hash message with HMAC-SHA256 using your webhook secret
4. Prepend `v0=` to the hash
5. Compare with `x-zm-signature` header

### Implementation

```javascript
function verifySignature(req) {
  const signature = req.headers['x-zm-signature'];
  const timestamp = req.headers['x-zm-request-timestamp'];

  if (!signature || !timestamp) {
    console.error('Missing signature headers');
    return false;
  }

  // Construct the message
  const message = `v0:${timestamp}:${JSON.stringify(req.body)}`;

  // Hash the message
  const hashForVerify = crypto
    .createHmac('sha256', WEBHOOK_SECRET_TOKEN)
    .update(message)
    .digest('hex');

  // Prepend v0=
  const computedSignature = `v0=${hashForVerify}`;

  // Compare signatures
  return signature === computedSignature;
}
```

### Signature Headers Example

```http
POST /webhook HTTP/1.1
Host: example.com
x-zm-signature: v0=a05d830fa017433bc47887f835a00b9ff33d3882f22f63a2986a8es270341
x-zm-request-timestamp: 1658940994
Content-Type: application/json

{"event":"meeting.started","payload":{...}}
```

## Event Handling

### Event Router

```javascript
function handleEvent(event, payload) {
  switch (event) {
    case 'meeting.created':
      handleMeetingCreated(payload);
      break;

    case 'meeting.started':
      handleMeetingStarted(payload);
      break;

    case 'meeting.ended':
      handleMeetingEnded(payload);
      break;

    case 'meeting.participant_joined':
      handleParticipantJoined(payload);
      break;

    case 'recording.completed':
      handleRecordingCompleted(payload);
      break;

    default:
      console.log(`Unhandled event: ${event}`);
  }
}
```

### Event Handlers

```javascript
function handleMeetingStarted(payload) {
  const { id, uuid, topic, start_time } = payload.object;
  console.log(`Meeting started: ${topic} (ID: ${id})`);
  
  // Your logic: Send notifications, start recording, etc.
  // Example: Trigger auto-recording
  // await startCloudRecording(id);
}

function handleMeetingEnded(payload) {
  const { id, uuid, topic, duration } = payload.object;
  console.log(`Meeting ended: ${topic} (Duration: ${duration}min)`);
  
  // Your logic: Process analytics, trigger workflows, etc.
}

function handleRecordingCompleted(payload) {
  const { id, uuid, topic, recording_files } = payload.object;
  console.log(`Recording ready: ${topic}`);
  
  // Download recordings (see recording-pipeline.md)
  recording_files.forEach(file => {
    console.log(`- ${file.file_type}: ${file.download_url}`);
    // downloadRecording(file.download_url, file.id);
  });
}

function handleParticipantJoined(payload) {
  const { participant } = payload.object;
  console.log(`Participant joined: ${participant.user_name}`);
  
  // Your logic: Track attendance, send welcome message, etc.
}
```

## Complete Production Server

```javascript
const express = require('express');
const crypto = require('crypto');
const app = express();

const WEBHOOK_SECRET_TOKEN = process.env.ZOOM_WEBHOOK_SECRET;
const PORT = process.env.PORT || 3000;

// Middleware
app.use(express.json());

// Request logging
app.use((req, res, next) => {
  console.log(`${new Date().toISOString()} - ${req.method} ${req.path}`);
  next();
});

// Webhook endpoint
app.post('/webhook', async (req, res) => {
  try {
    const { event, payload, event_ts } = req.body;

    // CRC validation
    if (event === 'endpoint.url_validation') {
      return handleCRC(req, res);
    }

    // Verify signature
    if (!verifySignature(req)) {
      console.error('Signature verification failed');
      return res.status(401).send('Unauthorized');
    }

    // Log event
    console.log(`Event received: ${event} at ${new Date(event_ts)}`);

    // Handle event asynchronously
    setImmediate(() => {
      handleEvent(event, payload).catch(error => {
        console.error('Error handling event:', error);
      });
    });

    // Respond immediately (within 3 seconds)
    res.status(200).send();

  } catch (error) {
    console.error('Webhook error:', error);
    res.status(500).send('Internal Server Error');
  }
});

// CRC validation
function handleCRC(req, res) {
  const { plainToken } = req.body.payload;

  const encryptedToken = crypto
    .createHmac('sha256', WEBHOOK_SECRET_TOKEN)
    .update(plainToken)
    .digest('hex');

  res.status(200).json({ plainToken, encryptedToken });
  console.log('CRC validation successful');
}

// Signature verification
function verifySignature(req) {
  const signature = req.headers['x-zm-signature'];
  const timestamp = req.headers['x-zm-request-timestamp'];

  if (!signature || !timestamp) {
    return false;
  }

  const message = `v0:${timestamp}:${JSON.stringify(req.body)}`;

  const hashForVerify = crypto
    .createHmac('sha256', WEBHOOK_SECRET_TOKEN)
    .update(message)
    .digest('hex');

  const computedSignature = `v0=${hashForVerify}`;

  return signature === computedSignature;
}

// Event handler
async function handleEvent(event, payload) {
  switch (event) {
    case 'meeting.started':
      await handleMeetingStarted(payload);
      break;

    case 'meeting.ended':
      await handleMeetingEnded(payload);
      break;

    case 'recording.completed':
      await handleRecordingCompleted(payload);
      break;

    // Add more event handlers as needed
    default:
      console.log(`Unhandled event: ${event}`);
  }
}

async function handleMeetingStarted(payload) {
  console.log(`Meeting started: ${payload.object.topic}`);
  // Your business logic
}

async function handleMeetingEnded(payload) {
  console.log(`Meeting ended: ${payload.object.topic}`);
  // Your business logic
}

async function handleRecordingCompleted(payload) {
  console.log(`Recording completed: ${payload.object.topic}`);
  // Download logic (see recording-pipeline.md)
}

// Health check
app.get('/health', (req, res) => {
  res.status(200).json({ status: 'ok', timestamp: new Date().toISOString() });
});

// Start server
app.listen(PORT, () => {
  console.log(`Webhook server running on port ${PORT}`);
  console.log(`Webhook endpoint: ${process.env.PUBLIC_BASE_URL || 'https://YOUR_PUBLIC_BASE_URL'}/webhook`);
});

// Graceful shutdown
process.on('SIGTERM', () => {
  console.log('SIGTERM received, shutting down gracefully');
  process.exit(0);
});
```

## Webhook Retry Policy

Zoom automatically retries failed webhooks **3 times** with exponential backoff:

1. **First retry**: 5 minutes after initial failure
2. **Second retry**: 20 minutes after first retry
3. **Third retry**: 60 minutes after second retry

### Retry Conditions

Zoom retries for:
- HTTP status codes ≥ 500
- Network errors (connection refused, timeout, etc.)

Zoom does **NOT** retry for:
- HTTP status codes 200-299 (success)
- HTTP status codes 300-399 (redirects)
- HTTP status codes 400-499 (client errors)

### Handling Retries

```javascript
// Track processed events to avoid duplicate processing
const processedEvents = new Set();

app.post('/webhook', (req, res) => {
  const { event, event_ts, payload } = req.body;

  // Create unique event ID
  const eventId = `${event}-${event_ts}-${payload.object?.id || ''}`;

  // Check if already processed (duplicate due to retry)
  if (processedEvents.has(eventId)) {
    console.log(`Duplicate event: ${eventId}`);
    return res.status(200).send();  // Still return 200
  }

  // Mark as processed
  processedEvents.add(eventId);

  // Handle event
  handleEvent(event, payload);

  res.status(200).send();

  // Clean up old entries after 2 hours
  setTimeout(() => processedEvents.delete(eventId), 2 * 60 * 60 * 1000);
});
```

## Webhook Revalidation

Zoom automatically revalidates webhook endpoints every **72 hours**. If revalidation fails 6 consecutive times, Zoom disables the webhook.

### Revalidation Notifications

- **2 failures**: First email notification
- **4 failures**: Second email notification
- **6 failures**: Webhook disabled

### Ensure Uptime

```javascript
// Health check with monitoring
app.get('/health', (req, res) => {
  // Check dependencies (database, external APIs, etc.)
  const isHealthy = checkDependencies();

  if (isHealthy) {
    res.status(200).json({
      status: 'ok',
      timestamp: new Date().toISOString(),
      uptime: process.uptime()
    });
  } else {
    res.status(503).json({
      status: 'unhealthy',
      timestamp: new Date().toISOString()
    });
  }
});

function checkDependencies() {
  // Check database connection, external APIs, etc.
  return true;
}
```

## Environment Variables

```bash
# .env
ZOOM_WEBHOOK_SECRET=your_webhook_secret_token_here
PORT=3000
NODE_ENV=production
```

### Loading Environment Variables

```javascript
require('dotenv').config();

const WEBHOOK_SECRET_TOKEN = process.env.ZOOM_WEBHOOK_SECRET;

if (!WEBHOOK_SECRET_TOKEN) {
  throw new Error('ZOOM_WEBHOOK_SECRET environment variable is required');
}
```

## Deployment

### Requirements

1. **HTTPS required** - Zoom only sends to HTTPS endpoints
2. **Public URL** - Endpoint must be publicly accessible
3. **TLS 1.2+** - Valid certificate from a Certificate Authority (CA)
4. **FQDN** - Fully qualified domain name (not IP address)
5. **Response time** - Respond within 3 seconds

### Deployment Options

- **Heroku**: `git push heroku main`
- **AWS Lambda**: Use API Gateway + Lambda function
- **Vercel/Netlify**: Serverless functions
- **Self-hosted**: Nginx + Node.js + Let's Encrypt

### ngrok for Local Development

```bash
# Install ngrok
npm install -g ngrok

# Start your server
node server.js

# In another terminal, expose to public URL
ngrok http 3000

# Use the HTTPS URL in Zoom webhook configuration
# Example: https://abc123.ngrok.io/webhook
```

## Testing

### Test CRC Validation

```bash
WEBHOOK_BASE_URL="http://YOUR_DEV_HOST:3000"

curl -X POST "$WEBHOOK_BASE_URL/webhook" \
  -H "Content-Type: application/json" \
  -d '{
    "event": "endpoint.url_validation",
    "payload": {
      "plainToken": "test_token_123"
    },
    "event_ts": 1654503849680
  }'
```

Expected response:
```json
{
  "plainToken": "test_token_123",
  "encryptedToken": "..."
}
```

### Test Event Handling

```bash
# Generate valid signature
TIMESTAMP=$(date +%s)
MESSAGE="v0:${TIMESTAMP}:{\"event\":\"meeting.started\",\"payload\":{\"object\":{\"id\":\"123\",\"topic\":\"Test\"}}}"
SIGNATURE="v0=$(echo -n "$MESSAGE" | openssl dgst -sha256 -hmac "YOUR_SECRET" -binary | xxd -p)"

WEBHOOK_BASE_URL="http://YOUR_DEV_HOST:3000"

curl -X POST "$WEBHOOK_BASE_URL/webhook" \
  -H "Content-Type: application/json" \
  -H "x-zm-signature: $SIGNATURE" \
  -H "x-zm-request-timestamp: $TIMESTAMP" \
  -d '{"event":"meeting.started","payload":{"object":{"id":"123","topic":"Test Meeting"}}}'
```

## Common Event Types

| Event | Description |
|-------|-------------|
| `meeting.created` | Meeting created |
| `meeting.updated` | Meeting details changed |
| `meeting.deleted` | Meeting deleted |
| `meeting.started` | Meeting begins |
| `meeting.ended` | Meeting ends |
| `meeting.participant_joined` | Participant joins |
| `meeting.participant_left` | Participant leaves |
| `recording.completed` | Cloud recording ready |
| `recording.transcript_completed` | Transcript ready |
| `user.created` | User created |
| `user.updated` | User updated |
| `user.deleted` | User deleted |

> **See complete event catalog**: [webhooks skill](../../webhooks/SKILL.md)

## Related Documentation

- **[webhooks skill](../../webhooks/SKILL.md)** - Comprehensive webhook documentation
- **[Recording Pipeline](recording-pipeline.md)** - Download recordings from webhook events
- **[Meeting Lifecycle](meeting-lifecycle.md)** - Create/update/delete meetings
- **[Common Issues](../troubleshooting/common-issues.md)** - Webhook troubleshooting

## Resources

- [Using Webhooks](https://developers.zoom.us/docs/api/webhooks/)
- [Webhook Sample App](https://github.com/zoom/webhook-sample-node.js)
- [Event Reference](https://developers.zoom.us/docs/api/rest/webhook-reference/)
````

</details>
