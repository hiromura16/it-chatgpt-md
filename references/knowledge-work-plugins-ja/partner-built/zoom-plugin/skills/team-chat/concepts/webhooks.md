# Webhook アーキテクチャ

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/concepts/webhooks.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/concepts/webhooks.md`

# Webhook アーキテクチャ

インタラクティブチャットボットのZoom TeamチャットWebhookを理解し、実装するための完全なガイド。

## 概要

Webhooks は、特定のイベントが発生したときに、**ボットエンドポイント URL** にZoom送信する HTTP POST リクエストです(コマンドをスラッシュしたり、ボタンをクリックしたり、フォームの送信など)。

### 仕組み

``````text
Zoom → Zoomでユーザアクションが webhook → サーバプロセスを送信します → 応答を送信
``````

**事例の流れ**:
``````text
1. Zoomチームチャットで「/weather San Francisco」と入力
2. Zoomはボットエンドポイント URL に POST を送信します
3. サーバはペイロードでwebhookを受け取ります。cmd = "サンフランシスコ"
4. サーバが天気APIを呼び出します
5. サーバがチャットボットメッセージを天気データで送信
``````

## Webhook のライフサイクル

### セットアップ(ワンタイム)

1. **ボットエンドポイント URL の設定** Zoomマーケットプレイス:
   - 開発: `https://abc123.ngrok.io/webhook`
   - 生産: `https://yourdomain.com/webhook`

2. **エンドポイントの検証** - ZoomはURLを保存したときに検証リクエストを送信

### 実行時間(イベントごとに)

``````text
ユーザーアクション → Zoom webhook → ハンドラ → 応答
``````

## Webhookイベント

| イベント情報 | トリガー | 火が起きるとき |
|-------|---------|---------------|
| `endpoint.url_validation` | URL の設定・変更 | セットアップのみ |
| `bot_installed` | ボットがアカウントに追加 | インストール |
| `bot_notification` | ユーザーメッセージボットまたはスラッシュコマンドを使用する | ユーザーインタラクション |
| `interactive_message_actions` | ボタンをクリック | ユーザはボタンをクリック |
| `chat_message.submit` | フォーム送信 | ユーザがフォームを送信 |
| `app_deauthorized` | アカウントから削除されたボット | アンインストール |

**おすすめ** : [Webhook イベント 参照](../references/webhook-events.md) 完全イベントカタログ

## Webhook 構造

### リクエストヘッダー

すべての webhook には、これらのヘッダーが含まれます。

``````text
{
  'x-zm-signature': 'v0=abc123...',          // 検証の署名
  'x-zm-request-timestamp': '1234567890',    // Unix タイムスタンプ
  'content-type': 'application/json'
}
``````

### リクエストボディ

``````text
{
  "event": "bot_notification",  // イベントタイプ
  "payload": {                   // イベント固有のデータ
    "accountId": "...",
    "toJid": "...",
    "cmd": "...",
    // より多くの分野
  }
}
``````

## Webhook 検証

**CRITICAL** : 不正な要求を防ぐため、必ずwebhookの署名を検証します。

### なぜ検証するのか?

検証なしで、誰でもあなたのエンドポイントに偽のWebhookを送信することができます。
- 不正行為をトリガーする
- サービスの不正行為を悪用する
- 機密データへのアクセス

### 検証アルゴリズム

``````text
const crypto = require('crypto');

function verifyZoomWebhookSignature(req) {
  const signature = req.headers['x-zm-signature'];
  const timestamp = req.headers['x-zm-request-timestamp'];
  const secretToken = process.env.ZOOM_VERIFICATION_TOKEN;

  if (!signature || !timestamp) {
    throw new Error('Missing signature headers');
  }

  // メッセージを投稿する
  const message = `v0:${timestamp}:${JSON.stringify(req.body)}`;

  // 予想されるシグネチャを計算する
  const expectedSignature = crypto
    .createHmac('sha256', secretToken)
    .update(message)
    .digest('hex');

  // 署名を比較する
  if (signature !== `v0=${expectedSignature}`) {
    throw new Error('Invalid webhook signature');
  }

  return true;
}
``````

### 検証フロー

``````text
1. ヘッダーから署名とタイムスタンプを抽出
2. 投稿のコメント: "v0:{timestamp}:{JSON body}"
3. 秘密トークンでHMAC-SHA256を計算する
4. 計算されたシグネチャをヘッダ署名と比較する
5. マッチした場合には、誤ったマッチを拒絶する
``````

## Webhookハンドラパターン

### 基本ハンドル

``````text
app.post('/webhook', (req, res) => {
  try {
    // ステップ1:署名を検証する
    verifyZoomWebhookSignature(req);

    // ステップ2:イベントとペイロードを抽出
    const { event, payload } = req.body;

    // ステップ3:ハンドルイベント
    switch (event) {
      case 'endpoint.url_validation':
        return handleUrlValidation(req, res);
      
      case 'bot_installed':
        return handleBotInstalled(payload, res);
      
      case 'bot_notification':
        return handleBotNotification(payload, res);
      
      case 'interactive_message_actions':
        return handleButtonClick(payload, res);
      
      case 'app_deauthorized':
        return handleBotUninstalled(payload, res);
      
      default:
        console.log('Unsupported event:', event);
        return res.status(200).json({ success: true });
    }
  } catch (error) {
    if (error.message.includes('signature')) {
      return res.status(401).json({ error: 'Invalid webhook signature' });
    }
    return res.status(500).json({ error: error.message });
  }
});
``````

## イベントハンドラ

### 1. URL 検証(URL バリデーション) `endpoint.url_validation` )

Zoomすると、ボットエンドポイント URL の設定や変更を行うとこれに送信されます。

**目的** : エンドポイントの制御を確認します

**ペイロード**:
``````text
{
  "event": "endpoint.url_validation",
  "payload": {
    "plainToken": "xyz123abc"
  }
}
``````

**必須の応答**:
``````text
{
  "plainToken": "xyz123abc",
  "encryptedToken": "hmac_sha256(plainToken, secret_token)"
}
``````

**導入事例**:
``````text
function handleUrlValidation(req, res) {
  const { plainToken } = req.body.payload;
  
  const encryptedToken = crypto
    .createHmac('sha256', process.env.ZOOM_VERIFICATION_TOKEN)
    .update(plainToken)
    .digest('hex');

  return res.status(200).json({
    plainToken,
    encryptedToken
  });
}
``````

### 2. ボットインストール ( `bot_installed` )

ボットをアカウントに追加すると、誰かがそのアカウントに火をつけます。

**ペイロード**:
``````text
{
  "event": "bot_installed",
  "payload": {
    "accountId": "...",
    "userId": "...",
    "timestamp": 1234567890
  }
}
``````

**ユースケース** : ボット状態を初期化し、ウェルカムメッセージを送る

**導入事例**:
``````text
async function handleBotInstalled(payload, res) {
  console.log('Bot installed for account:', payload.accountId);
  
  // オプション: データベースの初期化、ウェルカムメッセージの送信
  // 待たせて、初期化BotForAccount(payload.accountId) を初期化します。
  
  return res.status(200).json({ success: true });
}
``````

### 3. ボット通知(ボット通知) `bot_notification` )

火曜:
- ユーザーは、slashコマンドでボットにメッセージを送る
- ボットにダイレクトメッセージを送信する

**ペイロード**:
``````text
{
  "event": "bot_notification",
  "payload": {
    "accountId": "...",
    "toJid": "channel@conference.xmpp.zoom.us",
    "robotJid": "bot@xmpp.zoom.us",
    "userJid": "user@xmpp.zoom.us",
    "cmd": "user's input text",
    "userName": "John Doe",
    "channelName": "Marketing",
    "timestamp": 1234567890
  }
}
``````

**主要分野**:
- `cmd` - slashコマンドの後にユーザの入力
- `toJid` - 応答を送信する場所(チャンネルまたはDM)
- `accountId` - 口座識別子

**ユースケース** : プロセスコマンド、LLM の統合、応答の送信

**導入事例**:
``````text
async function handleBotNotification(payload, res) {
  const { toJid, cmd, accountId, userName } = payload;
  
  console.log(`${userName} sent: ${cmd}`);
  
  // プロセスコマンド(例、LLM 呼び出し)
  const response = await processCommand(cmd);
  
  // 応答を送信
  await sendChatbotMessage(toJid, accountId, {
    body: [{ type: 'message', text: response }]
  });
  
  return res.status(200).json({ success: true });
}
``````

### 4. インタラクティブメッセージアクション(対話型メッセージアクション) `interactive_message_actions` )

ユーザーがチャットボットメッセージのボタンをクリックしたときに、ファイアされます。

**ペイロード**:
``````text
{
  "event": "interactive_message_actions",
  "payload": {
    "accountId": "...",
    "toJid": "...",
    "actionItem": {
      "text": "Approve",
      "value": "approve"  // チェックする内容
    },
    "messageId": "...",
    "userName": "John Doe"
  }
}
``````

**主分野** : `actionItem.value` - 定義したボタンの値

**導入事例**:
``````text
async function handleButtonClick(payload, res) {
  const { actionItem, toJid, accountId, userName } = payload;
  
  console.log(`${userName} clicked: ${actionItem.value}`);
  
  switch (actionItem.value) {
    case 'approve':
      await sendChatbotMessage(toJid, accountId, {
        body: [{ type: 'message', text: '✅ Approved!' }]
      });
      break;
    
    case 'reject':
      await sendChatbotMessage(toJid, accountId, {
        body: [{ type: 'message', text: '❌ Rejected' }]
      });
      break;
    
    default:
      console.log('Unknown action:', actionItem.value);
  }
  
  return res.status(200).json({ success: true });
}
``````

## Webhookベストプラクティス

### 1. 署名を常に確認する

``````text
// ✅ グッド
app.post('/webhook', (req, res) => {
  verifyZoomWebhookSignature(req);
  // ... ハンドルイベント
});

// ❌ BAD
app.post('/webhook', (req, res) => {
  // 検証なし - 偽のWebhookに脆弱!
});
``````

### 2. 迅速に対応

Zoomは3秒以内に200応答を期待しています。

``````text
// ✅ GOOD - すぐに応答し、非同期処理
app.post('/webhook', (req, res) => {
  verifyZoomWebhookSignature(req);
  
  // すぐに応答
  res.status(200).json({ success: true });
  
  // 非同期処理
  processWebhookAsync(req.body);
});

// ××BAD - スロー処理ブロック応答
app.post('/webhook', async (req, res) => {
  await slowLLMCall();  // 5月 タイムアウト!
  res.status(200).json({ success: true });
});
``````

### 3. ハンドルすべてのでき事は優雅に

``````text
// ✅ GOOD - 不明なイベントを扱います
switch (event) {
  case 'bot_notification':
    return handleBotNotification(payload, res);
  default:
    console.log('Unsupported event:', event);
    return res.status(200).json({ success: true });
}

// ×BAD - 未知のイベントでクラッシュ
switch (event) {
  case 'bot_notification':
    return handleBotNotification(payload, res);
  // デフォルトケースを欠く - 新しいイベントでクラッシュ!
}
``````

### 4. ログWebhook活動

``````text
app.post('/webhook', (req, res) => {
  const { event, payload } = req.body;
  
  console.log(`[Webhook] ${event}`, {
    timestamp: new Date().toISOString(),
    accountId: payload.accountId,
    userId: payload.userId
  });
  
  // ... ハンドルイベント
});
``````

### 5. 環境変数を使用する

``````text
// ✅ グッド
const SECRET_TOKEN = process.env.ZOOM_VERIFICATION_TOKEN;

// ×BAD - ハードコード秘密
const SECRET_TOKEN = 'abc123xyz';
``````

## Webhooksのテスト

### ローカル開発とngrok

``````text
# ngrokをインストール
npm install -g ngrok

# ローカルサーバを露光
ngrok http 4000

# HTTPS URLをコピーしてマーケットプレイスをZoom
# 事例: https://abc123.ngrok.io/webhook
``````

### 手動テスト

``````text
WEBHOOK_BASE_URL="http://YOUR_DEV_HOST:4000"

# カールでテスト(シグネチャ検証に失敗します - 期待)
curl -X POST "$WEBHOOK_BASE_URL/webhook" \
  -H "Content-Type: application/json" \
  -d '{"event":"test"}'

# 期待される応答:「無効な webhook 署名」 (これは正しい!)
``````

### Webhook が動作していることを確認する

**成功指標**:
1. Zoomはエンドポイント URL を正常に検証します
2. `bot_installed` ボットを追加するとイベントの火災
3. `bot_notification` slashコマンドを使用するときに火を発します
4. ボタンクリックトリガー `interactive_message_actions`

## 一般的なWebhookの問題

| 問題 | 原因 | 解決方法 |
|-------|-------|----------|
| 「GET/webhook はできず」 | ブラウザはGET、webhookがPOSTを送信します | ノーマル - POSTまたはZoomでテスト |
| 「無効なシグネチャ」 | 秘密トークンが間違っている | Verify ZOOM_VERIFICATION_TOKEN はZoomマーケットプレースと一致します |
| URL 検証が失敗する | 応答形式が誤り | プレーントークン + 暗号化トークンを返す |
| ノーウェブホークが受け取らない | 間違ったエンドポイント URL | ZoomマーケットプレイスのURLをサーバーに確認 |
| Webhooks タイムアウト | スロー応答 | すぐに200を返す、プロセス非同期 |

## 次の手順

- [Webhook イベント 参照](../references/webhook-events.md) - イベントの完全カタログ
- [ボタンアクション例](../examples/button-actions.md) - ハンドルボタンをクリック
- [コマンドのスラッシュ例](../examples/slash-commands.md) - プロセススラッシュコマンド
- [LLM の統合の例](../examples/llm-integration.md) - 統合クラウデ/GPT

## 参考資料

- [チャットボット・ウェブホック・イベント](https://developers.zoom.us/docs/api/chatbot/events/)
- [Webhook 検証](https://developers.zoom.us/docs/api/webhooks/#verify-webhook-events)
- [チャットボットクイックスタート](https://github.com/zoom/chatbot-nodejs-quickstart)

---

<details>
<summary>原文を開く</summary>

````text
# Webhook Architecture

Complete guide to understanding and implementing Zoom Team Chat webhooks for interactive chatbots.

## Overview

Webhooks are HTTP POST requests that Zoom sends to your **Bot Endpoint URL** when specific events occur (slash commands, button clicks, form submissions, etc.).

### How It Works

```
User action in Zoom → Zoom sends webhook → Your server processes → Send response
```

**Example flow**:
```
1. User types "/weather San Francisco" in Zoom Team Chat
2. Zoom sends POST request to your Bot Endpoint URL
3. Your server receives webhook with payload.cmd = "San Francisco"
4. Your server calls weather API
5. Your server sends chatbot message back with weather data
```

## Webhook Lifecycle

### Setup (One-time)

1. **Configure Bot Endpoint URL** in Zoom Marketplace:
   - Development: `https://abc123.ngrok.io/webhook`
   - Production: `https://yourdomain.com/webhook`

2. **Verify endpoint** - Zoom sends validation request when you save the URL

### Runtime (Per Event)

```
User action → Zoom webhook → Your handler → Response
```

## Webhook Events

| Event | Trigger | When It Fires |
|-------|---------|---------------|
| `endpoint.url_validation` | URL configured/changed | Setup only |
| `bot_installed` | Bot added to account | Installation |
| `bot_notification` | User messages bot or uses slash command | User interaction |
| `interactive_message_actions` | Button clicked | User clicks button |
| `chat_message.submit` | Form submitted | User submits form |
| `app_deauthorized` | Bot removed from account | Uninstallation |

**See**: [Webhook Events Reference](../references/webhook-events.md) for complete event catalog

## Webhook Structure

### Request Headers

Every webhook includes these headers:

```javascript
{
  'x-zm-signature': 'v0=abc123...',          // Signature for verification
  'x-zm-request-timestamp': '1234567890',    // Unix timestamp
  'content-type': 'application/json'
}
```

### Request Body

```javascript
{
  "event": "bot_notification",  // Event type
  "payload": {                   // Event-specific data
    "accountId": "...",
    "toJid": "...",
    "cmd": "...",
    // ... more fields
  }
}
```

## Webhook Verification

**CRITICAL**: Always verify webhook signatures to prevent unauthorized requests.

### Why Verify?

Without verification, anyone can send fake webhooks to your endpoint, potentially:
- Triggering unauthorized actions
- Causing denial-of-service attacks
- Accessing sensitive data

### Verification Algorithm

```javascript
const crypto = require('crypto');

function verifyZoomWebhookSignature(req) {
  const signature = req.headers['x-zm-signature'];
  const timestamp = req.headers['x-zm-request-timestamp'];
  const secretToken = process.env.ZOOM_VERIFICATION_TOKEN;

  if (!signature || !timestamp) {
    throw new Error('Missing signature headers');
  }

  // Construct message
  const message = `v0:${timestamp}:${JSON.stringify(req.body)}`;

  // Calculate expected signature
  const expectedSignature = crypto
    .createHmac('sha256', secretToken)
    .update(message)
    .digest('hex');

  // Compare signatures
  if (signature !== `v0=${expectedSignature}`) {
    throw new Error('Invalid webhook signature');
  }

  return true;
}
```

### Verification Flow

```
1. Extract signature and timestamp from headers
2. Construct message: "v0:{timestamp}:{JSON body}"
3. Calculate HMAC-SHA256 with secret token
4. Compare calculated signature with header signature
5. Accept if match, reject if mismatch
```

## Webhook Handler Pattern

### Basic Handler

```javascript
app.post('/webhook', (req, res) => {
  try {
    // Step 1: Verify signature
    verifyZoomWebhookSignature(req);

    // Step 2: Extract event and payload
    const { event, payload } = req.body;

    // Step 3: Handle event
    switch (event) {
      case 'endpoint.url_validation':
        return handleUrlValidation(req, res);
      
      case 'bot_installed':
        return handleBotInstalled(payload, res);
      
      case 'bot_notification':
        return handleBotNotification(payload, res);
      
      case 'interactive_message_actions':
        return handleButtonClick(payload, res);
      
      case 'app_deauthorized':
        return handleBotUninstalled(payload, res);
      
      default:
        console.log('Unsupported event:', event);
        return res.status(200).json({ success: true });
    }
  } catch (error) {
    if (error.message.includes('signature')) {
      return res.status(401).json({ error: 'Invalid webhook signature' });
    }
    return res.status(500).json({ error: error.message });
  }
});
```

## Event Handlers

### 1. URL Validation (`endpoint.url_validation`)

Zoom sends this when you configure or change your Bot Endpoint URL.

**Purpose**: Verify you control the endpoint

**Payload**:
```javascript
{
  "event": "endpoint.url_validation",
  "payload": {
    "plainToken": "xyz123abc"
  }
}
```

**Required Response**:
```javascript
{
  "plainToken": "xyz123abc",
  "encryptedToken": "hmac_sha256(plainToken, secret_token)"
}
```

**Implementation**:
```javascript
function handleUrlValidation(req, res) {
  const { plainToken } = req.body.payload;
  
  const encryptedToken = crypto
    .createHmac('sha256', process.env.ZOOM_VERIFICATION_TOKEN)
    .update(plainToken)
    .digest('hex');

  return res.status(200).json({
    plainToken,
    encryptedToken
  });
}
```

### 2. Bot Installed (`bot_installed`)

Fired when someone adds your bot to their account.

**Payload**:
```javascript
{
  "event": "bot_installed",
  "payload": {
    "accountId": "...",
    "userId": "...",
    "timestamp": 1234567890
  }
}
```

**Use Case**: Initialize bot state, send welcome message

**Implementation**:
```javascript
async function handleBotInstalled(payload, res) {
  console.log('Bot installed for account:', payload.accountId);
  
  // Optional: Initialize database, send welcome message
  // await initializeBotForAccount(payload.accountId);
  
  return res.status(200).json({ success: true });
}
```

### 3. Bot Notification (`bot_notification`)

Fired when:
- User sends message to bot via slash command
- User sends direct message to bot

**Payload**:
```javascript
{
  "event": "bot_notification",
  "payload": {
    "accountId": "...",
    "toJid": "channel@conference.xmpp.zoom.us",
    "robotJid": "bot@xmpp.zoom.us",
    "userJid": "user@xmpp.zoom.us",
    "cmd": "user's input text",
    "userName": "John Doe",
    "channelName": "Marketing",
    "timestamp": 1234567890
  }
}
```

**Key Fields**:
- `cmd` - User's input after the slash command
- `toJid` - Where to send response (channel or DM)
- `accountId` - Account identifier

**Use Case**: Process commands, integrate LLM, send responses

**Implementation**:
```javascript
async function handleBotNotification(payload, res) {
  const { toJid, cmd, accountId, userName } = payload;
  
  console.log(`${userName} sent: ${cmd}`);
  
  // Process command (e.g., call LLM)
  const response = await processCommand(cmd);
  
  // Send response
  await sendChatbotMessage(toJid, accountId, {
    body: [{ type: 'message', text: response }]
  });
  
  return res.status(200).json({ success: true });
}
```

### 4. Interactive Message Actions (`interactive_message_actions`)

Fired when user clicks a button in a chatbot message.

**Payload**:
```javascript
{
  "event": "interactive_message_actions",
  "payload": {
    "accountId": "...",
    "toJid": "...",
    "actionItem": {
      "text": "Approve",
      "value": "approve"  // This is what you check
    },
    "messageId": "...",
    "userName": "John Doe"
  }
}
```

**Key Field**: `actionItem.value` - The button's value you defined

**Implementation**:
```javascript
async function handleButtonClick(payload, res) {
  const { actionItem, toJid, accountId, userName } = payload;
  
  console.log(`${userName} clicked: ${actionItem.value}`);
  
  switch (actionItem.value) {
    case 'approve':
      await sendChatbotMessage(toJid, accountId, {
        body: [{ type: 'message', text: '✅ Approved!' }]
      });
      break;
    
    case 'reject':
      await sendChatbotMessage(toJid, accountId, {
        body: [{ type: 'message', text: '❌ Rejected' }]
      });
      break;
    
    default:
      console.log('Unknown action:', actionItem.value);
  }
  
  return res.status(200).json({ success: true });
}
```

## Webhook Best Practices

### 1. Always Verify Signatures

```javascript
// ✅ GOOD
app.post('/webhook', (req, res) => {
  verifyZoomWebhookSignature(req);
  // ... handle event
});

// ❌ BAD
app.post('/webhook', (req, res) => {
  // No verification - vulnerable to fake webhooks!
});
```

### 2. Respond Quickly

Zoom expects a 200 response within 3 seconds.

```javascript
// ✅ GOOD - Respond immediately, process async
app.post('/webhook', (req, res) => {
  verifyZoomWebhookSignature(req);
  
  // Respond immediately
  res.status(200).json({ success: true });
  
  // Process asynchronously
  processWebhookAsync(req.body);
});

// ❌ BAD - Slow processing blocks response
app.post('/webhook', async (req, res) => {
  await slowLLMCall();  // May timeout!
  res.status(200).json({ success: true });
});
```

### 3. Handle All Events Gracefully

```javascript
// ✅ GOOD - Handle unknown events
switch (event) {
  case 'bot_notification':
    return handleBotNotification(payload, res);
  default:
    console.log('Unsupported event:', event);
    return res.status(200).json({ success: true });
}

// ❌ BAD - Crash on unknown events
switch (event) {
  case 'bot_notification':
    return handleBotNotification(payload, res);
  // Missing default case - crashes on new events!
}
```

### 4. Log Webhook Activity

```javascript
app.post('/webhook', (req, res) => {
  const { event, payload } = req.body;
  
  console.log(`[Webhook] ${event}`, {
    timestamp: new Date().toISOString(),
    accountId: payload.accountId,
    userId: payload.userId
  });
  
  // ... handle event
});
```

### 5. Use Environment Variables

```javascript
// ✅ GOOD
const SECRET_TOKEN = process.env.ZOOM_VERIFICATION_TOKEN;

// ❌ BAD - Hardcoded secret
const SECRET_TOKEN = 'abc123xyz';
```

## Testing Webhooks

### Local Development with ngrok

```bash
# Install ngrok
npm install -g ngrok

# Expose local server
ngrok http 4000

# Copy HTTPS URL to Zoom Marketplace
# Example: https://abc123.ngrok.io/webhook
```

### Manual Testing

```bash
WEBHOOK_BASE_URL="http://YOUR_DEV_HOST:4000"

# Test with curl (will fail signature verification - expected)
curl -X POST "$WEBHOOK_BASE_URL/webhook" \
  -H "Content-Type: application/json" \
  -d '{"event":"test"}'

# Expected response: "Invalid webhook signature" (this is correct!)
```

### Verify Webhook is Working

**Success indicators**:
1. Zoom successfully validates your endpoint URL
2. `bot_installed` event fires when you add the bot
3. `bot_notification` fires when you use slash command
4. Button clicks trigger `interactive_message_actions`

## Common Webhook Issues

| Issue | Cause | Solution |
|-------|-------|----------|
| "Cannot GET /webhook" | Browser sends GET, webhook is POST | Normal - test with POST or Zoom |
| "Invalid signature" | Wrong secret token | Verify ZOOM_VERIFICATION_TOKEN matches Zoom Marketplace |
| URL validation fails | Response format incorrect | Return plainToken + encryptedToken |
| No webhooks received | Wrong endpoint URL | Verify URL in Zoom Marketplace matches your server |
| Webhooks timeout | Slow response | Return 200 immediately, process async |

## Next Steps

- [Webhook Events Reference](../references/webhook-events.md) - Complete event catalog
- [Button Actions Example](../examples/button-actions.md) - Handle button clicks
- [Slash Commands Example](../examples/slash-commands.md) - Process slash commands
- [LLM Integration Example](../examples/llm-integration.md) - Integrate Claude/GPT

## Resources

- [Chatbot Webhook Events](https://developers.zoom.us/docs/api/chatbot/events/)
- [Webhook Verification](https://developers.zoom.us/docs/api/webhooks/#verify-webhook-events)
- [Chatbot Quickstart](https://github.com/zoom/chatbot-nodejs-quickstart)
````

</details>
