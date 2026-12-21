# 試験・開発環境

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/testing-development.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/testing-development.md`

# 試験・開発環境

Zoomインテグレーション用の開発環境とテスト環境を設定します。

## 概要

Zoomは開発およびテストのための複数の選択を提供します:
- 開発アプリの資格情報(制作から分離)
- 試験アカウント
- ローカルWebhookテストツール
- SDKサンドボックスモード

## 必要なスキル

- **総合案内** - アプリの設定
- **ウェビオク** - Webhookテスト

---

## 開発対生産アプリ

### 別のアプリを作成する

**開発と生産のための別のアプリを常に作成します。**

| 環境 | 目的 | 資格情報 |
|-------------|---------|-------------|
| 開発実績 | 試験、デバッグ | DevクライアントID/シークレット |
| 産品展示 | ライブユーザー | クライアントID/シークレット |

1. 行き方 [Zoomマーケットプレイス](https://marketplace.zoom.us/)
2. テスト用マイアプリ開発
3. ライブ展開のための「MyApp - Production」を作成
4. 環境変数を使用して、それらの間で切り替える

``````text
// .env.development(エネフ)
ZOOM_CLIENT_ID=dev_client_id_here
ZOOM_CLIENT_SECRET=dev_secret_here
ZOOM_ACCOUNT_ID=dev_account_id

// .env.production の特長
ZOOM_CLIENT_ID=prod_client_id_here
ZOOM_CLIENT_SECRET=prod_secret_here
ZOOM_ACCOUNT_ID=prod_account_id
``````

---

## 試験アカウント

### Option 1: 開発者アカウント

独自のZoomアカウントを使用して、初期開発を行います。
- ベーシックなAPIテストで無料ティアが機能
- SDKテストに必要なプロアカウント
- 手動でテスト会議を作成

### Option 2:Zoom開発者のサンドボックス(ISVパートナー)

ISV パートナーは、サンドボックスアカウントをリクエストできます。
- Zoomパートナーチームに連絡
- 分離されたテスト環境
- 複数のテスト ユーザー

### オプション3:プログラムテストユーザー

API でテスト ユーザーを作成する(管理者アカウントが必要です):

``````text
// テストユーザーを作成する
const response = await axios.post(
  'https://api.zoom.us/v2/users',
  {
    action: 'create',
    user_info: {
      email: 'testuser+1@yourcompany.com',  // +エイリアスを使う
      type: 1,  // 基本ユーザー
      first_name: 'Test',
      last_name: 'User'
    }
  },
  { headers: { 'Authorization': `Bearer ${accessToken}` }}
);
``````

**ヒント** : 1つの受信トレイにすべてのルートを電子メールエイリアス( `testuser+1@company.com` , `testuser+2@company.com` )を使用します。

---

## ローカルWebhookテスト

### オプション1:ngrok(推奨)

ローカル開発のWebhookサーバーをインターネットに公開してテストを行います。

``````text
# ngrokをインストール
npm install -g ngrok

# ローカルサーバーを始動
node server.js  # 港で動く 3000

# 別のターミナルでは、トンネルを作成します
ngrok http 3000
``````

出力
``````text
フォワード https://abc123.ngrok.io → http://YOUR_DEV_HOST:3000
``````

Zoomマーケットプレイスで1.`https://abc123.ngrok.io/webhook`をwebhook URLとして使用してください。

### Option 2:Cloudflareトンネル

``````text
# クラウドフラッドをインストール
brew install cloudflare/cloudflare/cloudflared

# トンネルの作成
LOCAL_WEBHOOK_BASE_URL="http://YOUR_DEV_HOST:3000"
cloudflared tunnel --url "$LOCAL_WEBHOOK_BASE_URL"
``````

### オプション3: localtunnel

``````text
npm install -g localtunnel
lt --port 3000
``````

### Webhook URL の検証

Zoomは、Webhookエンドポイントの有効化が必要です。サーバーは、課題に対処する必要があります。

``````text
app.post('/webhook', (req, res) => {
  // Zoomのエンドポイント検証を処理します
  if (req.body.event === 'endpoint.url_validation') {
    const hashForValidate = crypto
      .createHmac('sha256', ZOOM_WEBHOOK_SECRET)
      .update(req.body.payload.plainToken)
      .digest('hex');
    
    return res.json({
      plainToken: req.body.payload.plainToken,
      encryptedToken: hashForValidate
    });
  }
  
  // 実際のイベントの処理
  // ...
});
``````

---

## SDK開発モード

### SDK のミーティング

デバッグログを有効にします。

``````text
const client = ZoomMtgEmbedded.createClient();

client.init({
  debug: true,  // デバッグログを有効にする
  zoomAppRoot: document.getElementById('meetingSDKElement'),
  language: 'en-US',
});
``````

### 映像SDK Web

``````text
const client = ZoomVideo.createClient();

await client.init('en-US', 'CDN', {
  enforceMultipleVideos: true,
  stayAwake: true,
  patchJsMedia: true,
  leaveOnPageUnload: true,
});

// デバッグモードを有効にする
ZoomVideo.setLogLevel('debug');
``````

### ネイティブ SDK (ネイティブSDK) iOS/Android/Desktop )

動詞ログを有効にします。

``````text
// iOS
let initParams = ZoomVideoSDKInitParams()
initParams.enableLog = true
initParams.logFilePrefix = "videosdk_debug"
``````

``````text
// アンドロイド
val initParams = ZoomVideoSDKInitParams().apply {
    enableLog = true
    logFilePrefix = "videosdk_debug"
}
``````

---

## 模擬Webhookイベント

### カールによる手動テスト

ローカルでWebhookハンドラをテストします。

``````text
LOCAL_WEBHOOK_BASE_URL="http://YOUR_DEV_HOST:3000"

# ミーティングをシミュレートする。イベント開始
curl -X POST "$LOCAL_WEBHOOK_BASE_URL/webhook" \
  -H "Content-Type: application/json" \
  -H "x-zm-signature: v0=test" \
  -H "x-zm-request-timestamp: $(date +%s)" \
  -d '{
    "event": "meeting.started",
    "payload": {
      "account_id": "abc123",
      "object": {
        "id": "123456789",
        "uuid": "abcd-1234-efgh",
        "topic": "Test Meeting",
        "host_id": "xyz789"
      }
    }
  }'
``````

### Webhook 再生ツール

テストのための簡単な再生ツールを構築します。

``````text
const fs = require('fs');

// 着信するWebhookをファイルに保存する
app.post('/webhook', (req, res) => {
  const filename = `webhooks/${Date.now()}_${req.body.event}.json`;
  fs.writeFileSync(filename, JSON.stringify(req.body, null, 2));
  
  // プロセスは、通常...
});

// 保存された webhook を再生
async function replayWebhook(filename) {
  const payload = JSON.parse(fs.readFileSync(filename));
  await processWebhook(payload);
}
``````

---

## チェックリストのテスト

### ライブに行く前に

- [ ] OAuth フローのエンドツーエンドをテストする
- [ ] Webhook のシグニチャ検証を検証
- [ ] 複数のユーザータイプ(ホスト、参加者、管理者)でテスト
- [ ] ハンドル率が上品に制限される
- [ ] エラーシナリオをテスト (無効なトークン、ネットワークの失敗)
- [ ] 録画ダウンロード権限の確認
- [ ] 対象プラットフォームでSDKをテスト
- [ ] 想定したユーザーボリュームでテストをロード

### APIのテスト

``````text
// API 呼び出しのヘルパーをテストする
async function testAPICall(name, fn) {
  console.log(`Testing: ${name}`);
  try {
    const result = await fn();
    console.log(`Pass: ${name}`);
    return result;
  } catch (error) {
    console.error(`Fail: ${name}:`, error.message);
    throw error;
  }
}

// 試験を実行
await testAPICall('Create meeting', () => 
  createMeeting({ topic: 'Test' })
);
await testAPICall('Get meeting', () => 
  getMeeting(meetingId)
);
await testAPICall('Delete meeting', () => 
  deleteMeeting(meetingId)
);
``````

---

## デバッグのヒント

### リクエストのログ作成を有効に

``````text
const axios = require('axios');

// すべてのリクエストをログに記録する
axios.interceptors.request.use(config => {
  console.log(`-> ${config.method.toUpperCase()} ${config.url}`);
  return config;
});

axios.interceptors.response.use(
  response => {
    console.log(`<- ${response.status} ${response.config.url}`);
    return response;
  },
  error => {
    console.error(`<- ${error.response?.status} ${error.config?.url}`);
    console.error('Error:', error.response?.data);
    throw error;
  }
);
``````

### SDK ログ収集

SDK デバッグログの収集は [SDK のログとトラブルシューティング](../references/sdk-logs-troubleshooting.md) を参照してください。

## 参考資料

- **ナグロク**: https://ngrok.com/
- **ポストマンコレクション**: https://developers.zoom.us/docs/api/rest/postman/
- **開発者フォーラム**: https://devforum.zoom.us/

---

<details>
<summary>原文を開く</summary>

````text
# Testing & Development Environment

Set up development and testing environments for Zoom integrations.

## Overview

Zoom provides several options for development and testing:
- Development app credentials (separate from production)
- Test accounts
- Local webhook testing tools
- SDK sandbox modes

## Skills Needed

- **general** - App configuration
- **webhooks** - Webhook testing

---

## Development vs Production Apps

### Create Separate Apps

**Always create separate apps for development and production:**

| Environment | Purpose | Credentials |
|-------------|---------|-------------|
| Development | Testing, debugging | Dev Client ID/Secret |
| Production | Live users | Prod Client ID/Secret |

1. Go to [Zoom Marketplace](https://marketplace.zoom.us/)
2. Create "MyApp - Development" for testing
3. Create "MyApp - Production" for live deployment
4. Use environment variables to switch between them

```javascript
// .env.development
ZOOM_CLIENT_ID=dev_client_id_here
ZOOM_CLIENT_SECRET=dev_secret_here
ZOOM_ACCOUNT_ID=dev_account_id

// .env.production
ZOOM_CLIENT_ID=prod_client_id_here
ZOOM_CLIENT_SECRET=prod_secret_here
ZOOM_ACCOUNT_ID=prod_account_id
```

---

## Test Accounts

### Option 1: Developer Account

Use your own Zoom account for initial development:
- Free tier works for basic API testing
- Pro account needed for SDK testing
- Create test meetings manually

### Option 2: Zoom Developer Sandbox (ISV Partners)

ISV partners can request sandbox accounts:
- Contact Zoom partnership team
- Isolated test environment
- Multiple test users

### Option 3: Programmatic Test Users

Create test users via API (requires admin account):

```javascript
// Create a test user
const response = await axios.post(
  'https://api.zoom.us/v2/users',
  {
    action: 'create',
    user_info: {
      email: 'testuser+1@yourcompany.com',  // Use + alias
      type: 1,  // Basic user
      first_name: 'Test',
      last_name: 'User'
    }
  },
  { headers: { 'Authorization': `Bearer ${accessToken}` }}
);
```

**Tip**: Use email aliases (`testuser+1@company.com`, `testuser+2@company.com`) that all route to one inbox.

---

## Local Webhook Testing

### Option 1: ngrok (Recommended)

Expose your local development webhook server to the internet for testing:

```bash
# Install ngrok
npm install -g ngrok

# Start your local server
node server.js  # Running on port 3000

# In another terminal, create tunnel
ngrok http 3000
```

Output:
```
Forwarding  https://abc123.ngrok.io -> http://YOUR_DEV_HOST:3000
```

Use `https://abc123.ngrok.io/webhook` as your webhook URL in Zoom Marketplace.

### Option 2: Cloudflare Tunnel

```bash
# Install cloudflared
brew install cloudflare/cloudflare/cloudflared

# Create tunnel
LOCAL_WEBHOOK_BASE_URL="http://YOUR_DEV_HOST:3000"
cloudflared tunnel --url "$LOCAL_WEBHOOK_BASE_URL"
```

### Option 3: localtunnel

```bash
npm install -g localtunnel
lt --port 3000
```

### Webhook URL Validation

Zoom requires validating your webhook endpoint. Your server must respond to the challenge:

```javascript
app.post('/webhook', (req, res) => {
  // Handle Zoom's endpoint validation
  if (req.body.event === 'endpoint.url_validation') {
    const hashForValidate = crypto
      .createHmac('sha256', ZOOM_WEBHOOK_SECRET)
      .update(req.body.payload.plainToken)
      .digest('hex');
    
    return res.json({
      plainToken: req.body.payload.plainToken,
      encryptedToken: hashForValidate
    });
  }
  
  // Handle actual events
  // ...
});
```

---

## SDK Development Mode

### Meeting SDK Web

Enable debug logging:

```javascript
const client = ZoomMtgEmbedded.createClient();

client.init({
  debug: true,  // Enable debug logs
  zoomAppRoot: document.getElementById('meetingSDKElement'),
  language: 'en-US',
});
```

### Video SDK Web

```javascript
const client = ZoomVideo.createClient();

await client.init('en-US', 'CDN', {
  enforceMultipleVideos: true,
  stayAwake: true,
  patchJsMedia: true,
  leaveOnPageUnload: true,
});

// Enable debug mode
ZoomVideo.setLogLevel('debug');
```

### Native SDKs (iOS/Android/Desktop)

Enable verbose logging:

```swift
// iOS
let initParams = ZoomVideoSDKInitParams()
initParams.enableLog = true
initParams.logFilePrefix = "videosdk_debug"
```

```kotlin
// Android
val initParams = ZoomVideoSDKInitParams().apply {
    enableLog = true
    logFilePrefix = "videosdk_debug"
}
```

---

## Mock Webhook Events

### Manual Testing with curl

Test your webhook handler locally:

```bash
LOCAL_WEBHOOK_BASE_URL="http://YOUR_DEV_HOST:3000"

# Simulate meeting.started event
curl -X POST "$LOCAL_WEBHOOK_BASE_URL/webhook" \
  -H "Content-Type: application/json" \
  -H "x-zm-signature: v0=test" \
  -H "x-zm-request-timestamp: $(date +%s)" \
  -d '{
    "event": "meeting.started",
    "payload": {
      "account_id": "abc123",
      "object": {
        "id": "123456789",
        "uuid": "abcd-1234-efgh",
        "topic": "Test Meeting",
        "host_id": "xyz789"
      }
    }
  }'
```

### Webhook Replay Tool

Build a simple replay tool for testing:

```javascript
const fs = require('fs');

// Save incoming webhooks to file
app.post('/webhook', (req, res) => {
  const filename = `webhooks/${Date.now()}_${req.body.event}.json`;
  fs.writeFileSync(filename, JSON.stringify(req.body, null, 2));
  
  // Process normally...
});

// Replay saved webhook
async function replayWebhook(filename) {
  const payload = JSON.parse(fs.readFileSync(filename));
  await processWebhook(payload);
}
```

---

## Testing Checklist

### Before Going Live

- [ ] Test OAuth flow end-to-end
- [ ] Verify webhook signature validation
- [ ] Test with multiple user types (host, participant, admin)
- [ ] Handle rate limiting gracefully
- [ ] Test error scenarios (invalid tokens, network failures)
- [ ] Verify recording download permissions
- [ ] Test SDK on all target platforms
- [ ] Load test with expected user volume

### API Testing

```javascript
// Test helper for API calls
async function testAPICall(name, fn) {
  console.log(`Testing: ${name}`);
  try {
    const result = await fn();
    console.log(`Pass: ${name}`);
    return result;
  } catch (error) {
    console.error(`Fail: ${name}:`, error.message);
    throw error;
  }
}

// Run tests
await testAPICall('Create meeting', () => 
  createMeeting({ topic: 'Test' })
);
await testAPICall('Get meeting', () => 
  getMeeting(meetingId)
);
await testAPICall('Delete meeting', () => 
  deleteMeeting(meetingId)
);
```

---

## Debugging Tips

### Enable Request Logging

```javascript
const axios = require('axios');

// Log all requests
axios.interceptors.request.use(config => {
  console.log(`-> ${config.method.toUpperCase()} ${config.url}`);
  return config;
});

axios.interceptors.response.use(
  response => {
    console.log(`<- ${response.status} ${response.config.url}`);
    return response;
  },
  error => {
    console.error(`<- ${error.response?.status} ${error.config?.url}`);
    console.error('Error:', error.response?.data);
    throw error;
  }
);
```

### SDK Log Collection

See [SDK Logs & Troubleshooting](../references/sdk-logs-troubleshooting.md) for collecting SDK debug logs.

## Resources

- **ngrok**: https://ngrok.com/
- **Postman Collection**: https://developers.zoom.us/docs/api/rest/postman/
- **Developer Forum**: https://devforum.zoom.us/
````

</details>
