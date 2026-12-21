# 認証ガイド

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/authentication.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/authentication.md`

# 認証ガイド

OAuth 2.0、サーバー・ツー・サーバ OAuth、JWT(legacy) の API 認証方法のZoom化を総合ガイド。

## 概要

Zoom API は、使用例に応じて複数の認証方法をサポートしています。

| メソッド | ユースケース | トークンライフタイム |
|--------|----------|----------------|
| **ユーザー OAuth 2.0** | ユーザーの代理 | 1時間(リフレッシュ:15年) |
| **サーバー・ツー・サーバー OAuth** | バックエンドの自動化 | 1時間 |
| **JWT(非推奨)** | レガシーの統合 | 注文方法 |

## Server-to-Server OAuth (バックエンドに推奨)

ユーザインタラクションを必要としないバックエンドサービスの場合。

### 設定

1. 行き方 [Zoomアプリマーケットプレイス](https://marketplace.zoom.us/)
2. クリック **開発** → **アプリのビルド**
3. 選択する **サーバー・ツー・サーバー OAuth**
4. 資格情報を入力してください:
   - 口座ID
   - クライアントID
   - クライアントシークレット

### アクセストークンの取得

``````text
curl -X POST "https://zoom.us/oauth/token" \
  -H "Authorization: Basic $(echo -n '{clientId}:{clientSecret}' | base64)" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=account_credentials&account_id={accountId}"
``````

### 応答

``````text
{
  "access_token": "eyJhbGciOiJIUzI1NiJ9...",
  "token_type": "bearer",
  "expires_in": 3600,
  "scope": "meeting:read meeting:write user:read"
}
``````

### コード例(Node.js)

``````text
const axios = require('axios');

class ZoomAuth {
  constructor(accountId, clientId, clientSecret) {
    this.accountId = accountId;
    this.clientId = clientId;
    this.clientSecret = clientSecret;
    this.token = null;
    this.tokenExpiry = null;
  }

  async getAccessToken() {
    // 有効であればキャッシュトークンを返す
    if (this.token && this.tokenExpiry > Date.now() + 60000) {
      return this.token;
    }

    const credentials = Buffer.from(
      `${this.clientId}:${this.clientSecret}`
    ).toString('base64');

    const response = await axios.post(
      'https://zoom.us/oauth/token',
      `grant_type=account_credentials&account_id=${this.accountId}`,
      {
        headers: {
          'Authorization': `Basic ${credentials}`,
          'Content-Type': 'application/x-www-form-urlencoded'
        }
      }
    );

    this.token = response.data.access_token;
    this.tokenExpiry = Date.now() + (response.data.expires_in * 1000);
    
    return this.token;
  }

  async apiRequest(method, endpoint, data = null) {
    const token = await this.getAccessToken();
    
    const config = {
      method,
      url: `https://api.zoom.us/v2${endpoint}`,
      headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json'
      }
    };

    if (data) {
      config.data = data;
    }

    return axios(config);
  }
}

// 使い方
const zoom = new ZoomAuth(
  process.env.ZOOM_ACCOUNT_ID,
  process.env.ZOOM_CLIENT_ID,
  process.env.ZOOM_CLIENT_SECRET
);

const users = await zoom.apiRequest('GET', '/users');
``````

## ユーザー OAuth 2.0 (ユーザーアクションの場合)

個人利用者の代理業務を行うアプリケーション

### OAuth フロー

``````text
1. ユーザーが「Zoomに接続」をクリック
       ↓
2. Zoom認証URLへのリダイレクト
       ↓
3. 利用者は、許可を付与します
       ↓
4. Zoomはコードでコールバックにリダイレクト
       ↓
5. アクセストークンの交換コード
       ↓
6. API 呼び出しのアクセストークンを使用する
       ↓
7. 期限切れ時にトークンをリフレッシュ
``````

### ステップ1: OAuthアプリを作成する

1. 行き方 [Zoomアプリマーケットプレイス](https://marketplace.zoom.us/)
2. クリック **開発** → **アプリのビルド**
3. 選択する **OAuth**
4. 設定:
   - 再方向の URI(s)
   - 必須スコープ
   - アプリ情報

### ステップ2:認可URL

ユーザーにリダイレクトする:

``````text
https://zoom.us/oauth/authorize?response_type=code&client_id={clientId}&redirect_uri={redirectUri}&state={state}
``````

| パラメータ | 説明 |
|-----------|-------------|
| `response_type` | 常に `code` |
| `client_id` | OAuth アプリクライアント ID |
| `redirect_uri` | 登録されたURIにマッチする |
| `state` | CSRF保護のためのランダムな文字列 |

### ステップ3:ハンドルコールバック

ユーザーはコールバックURLにリダイレクトされます。

``````text
https://yourapp.com/callback?code=AUTH_CODE&state=STATE
``````

### ステップ4:トークンの交換コード

``````text
curl -X POST "https://zoom.us/oauth/token" \
  -H "Authorization: Basic $(echo -n '{clientId}:{clientSecret}' | base64)" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=authorization_code&code={authCode}&redirect_uri={redirectUri}"
``````

### 応答

``````text
{
  "access_token": "eyJhbGciOiJIUzI1NiJ9...",
  "token_type": "bearer",
  "refresh_token": "eyJhbGciOiJIUzI1NiJ9...",
  "expires_in": 3600,
  "scope": "meeting:read meeting:write user:read"
}
``````

### ステップ5:トークンをリフレッシュ

``````text
curl -X POST "https://zoom.us/oauth/token" \
  -H "Authorization: Basic $(echo -n '{clientId}:{clientSecret}' | base64)" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=refresh_token&refresh_token={refreshToken}"
``````

### OAuth の完全例 (Express.js)

``````text
const express = require('express');
const axios = require('axios');
const crypto = require('crypto');

const app = express();

const ZOOM_CLIENT_ID = process.env.ZOOM_CLIENT_ID;
const ZOOM_CLIENT_SECRET = process.env.ZOOM_CLIENT_SECRET;
const REDIRECT_URI = 'https://yourapp.com/auth/zoom/callback';

// ステップ2: OAuthを初期化
app.get('/auth/zoom', (req, res) => {
  const state = crypto.randomBytes(16).toString('hex');
  req.session.oauthState = state;
  
  const authUrl = new URL('https://zoom.us/oauth/authorize');
  authUrl.searchParams.set('response_type', 'code');
  authUrl.searchParams.set('client_id', ZOOM_CLIENT_ID);
  authUrl.searchParams.set('redirect_uri', REDIRECT_URI);
  authUrl.searchParams.set('state', state);
  
  res.redirect(authUrl.toString());
});

// ステップ3&4:コールバックとコードの交換
app.get('/auth/zoom/callback', async (req, res) => {
  const { code, state } = req.query;
  
  // 状態を検証する
  if (state !== req.session.oauthState) {
    return res.status(400).send('Invalid state');
  }
  
  try {
    // トークンの交換コード
    const credentials = Buffer.from(
      `${ZOOM_CLIENT_ID}:${ZOOM_CLIENT_SECRET}`
    ).toString('base64');
    
    const tokenResponse = await axios.post(
      'https://zoom.us/oauth/token',
      `grant_type=authorization_code&code=${code}&redirect_uri=${REDIRECT_URI}`,
      {
        headers: {
          'Authorization': `Basic ${credentials}`,
          'Content-Type': 'application/x-www-form-urlencoded'
        }
      }
    );
    
    const { access_token, refresh_token, expires_in } = tokenResponse.data;
    
    // トークンを安全に保存(データベース)
    await storeTokens(req.user.id, {
      accessToken: access_token,
      refreshToken: refresh_token,
      expiresAt: Date.now() + (expires_in * 1000)
    });
    
    res.redirect('/dashboard');
  } catch (error) {
    console.error('OAuth error:', error.response?.data);
    res.status(500).send('Authentication failed');
  }
});

// Helper: 有効なアクセストークンの取得 (必要に応じて再発行)
async function getValidToken(userId) {
  const tokens = await getStoredTokens(userId);
  
  // トークンが期限切れになったかどうか確認 (バッファ1 min)
  if (tokens.expiresAt < Date.now() + 60000) {
    const credentials = Buffer.from(
      `${ZOOM_CLIENT_ID}:${ZOOM_CLIENT_SECRET}`
    ).toString('base64');
    
    const response = await axios.post(
      'https://zoom.us/oauth/token',
      `grant_type=refresh_token&refresh_token=${tokens.refreshToken}`,
      {
        headers: {
          'Authorization': `Basic ${credentials}`,
          'Content-Type': 'application/x-www-form-urlencoded'
        }
      }
    );
    
    await storeTokens(userId, {
      accessToken: response.data.access_token,
      refreshToken: response.data.refresh_token,
      expiresAt: Date.now() + (response.data.expires_in * 1000)
    });
    
    return response.data.access_token;
  }
  
  return tokens.accessToken;
}
``````

## スコープ

### 一般的なスコープ

| 範囲 | 説明 |
|-------|-------------|
| `user:read` | ユーザープロファイルを読み取り |
| `user:write` | ユーザープロファイルの更新 |
| `meeting:read` | 会議データを読む |
| `meeting:write` | 作成/更新会議 |
| `recording:read` | アクセス記録 |
| `recording:write` | 録画の管理 |
| `phone:read` | Zoom電話データを読む |
| `phone:write` | Zoom電話の管理 |

### 管理者スコープ

| 範囲 | 説明 |
|-------|-------------|
| `user:read:admin` | すべてのユーザーを読んでください |
| `user:write:admin` | すべてのユーザーを管理する |
| `meeting:read:admin` | すべての会議を読む |
| `account:read:admin` | 口座設定を読む |

### スコープ選択

必要な範囲だけを要求して下さい:
- より多くのスコープ = ユーザの摩擦
- スコープが少ない=承認チャンスが向上
- 機能が成長するにつれてスコープを増やす

## トークンストレージベストプラクティス

``````text
// DO: トークンを残りの部分で暗号化する
const encryptedToken = encrypt(accessToken, encryptionKey);
await db.tokens.save({ userId, encryptedToken });

// DO: 安全な httpWebアプリのクッキーのみを使用する
res.cookie('zoom_token', accessToken, {
  httpOnly: true,
  secure: true,
  sameSite: 'strict',
  maxAge: 3600000
});

// DON'T: ローカルストレージでトークンを保存
localStorage.setItem('zoom_token', token); // BAD

// DON'T: ログトークン
console.log('Token:', accessToken); // BAD
``````

## エラー処理

### 一般的な OAuth エラー

| エラー | 原因 | 解決方法 |
|-------|-------|----------|
| `invalid_grant` | 有効期限/使用コード | OAuth フローの再起動 |
| `invalid_client` | 間違った資格情報 | クライアント ID/secret をチェック |
| `invalid_scope` | 不正なスコープ | 承認されたスコープのみをリクエスト |
| `access_denied` | 利用者は、権限を否定しました | ハンドルを優雅に |

### トークンはエラーをリフレッシュ

``````text
try {
  const newToken = await refreshToken(refreshToken);
} catch (error) {
  if (error.response?.data?.error === 'invalid_grant') {
    // トークンの有効期限が切れたり、再発したりする
    // ユーザは再承認する必要があります
    redirectToOAuth();
  }
}
``````

## Webhook 検証

Webhook セキュリティーの場合、要求のシグネチャを検証します。

``````text
const crypto = require('crypto');

function verifyWebhook(req, secret) {
  const message = `v0:${req.headers['x-zm-request-timestamp']}:${JSON.stringify(req.body)}`;
  const signature = crypto
    .createHmac('sha256', secret)
    .update(message)
    .digest('hex');
  
  const expected = `v0=${signature}`;
  return req.headers['x-zm-signature'] === expected;
}

app.post('/webhooks/zoom', (req, res) => {
  if (!verifyWebhook(req, process.env.ZOOM_WEBHOOK_SECRET)) {
    return res.status(401).send('Invalid signature');
  }
  
  // プロセス webhook
  const event = req.body;
  // ...
});
``````

## JWT(非推奨)からの移行

JWT アプリは非推奨です。サーバーからサーバーへ移行します。

1. 新規サーバー・ツー・サーバー OAuth アプリを作成する
2. 同じスコープをリクエストする
3. OAuthトークンエンドポイントを使用するコードを更新する
4. 徹底的にテスト
5. JWTアプリの削除

``````text
// OLD(JWT - 廃止)
const token = jwt.sign(payload, apiSecret);

// 新規 (サーバー・ツー・サーバ OAuth)
const token = await getServerToServerToken();
``````

## 参考資料

- **OAuthガイド**: https://developers.zoom.us/docs/integrations/oauth/
- **サーバー・ツー・サーバー OAuth**: https://developers.zoom.us/docs/internal-apps/s2s-oauth/
- **スコープ参照**: https://developers.zoom.us/docs/integrations/oauth-scopes/
- **移行ガイド**: https://developers.zoom.us/docs/internal-apps/jwt-app-migration/

---

<details>
<summary>原文を開く</summary>

````text
# Authentication Guide

Comprehensive guide to Zoom API authentication methods: OAuth 2.0, Server-to-Server OAuth, and JWT (legacy).

## Overview

Zoom APIs support multiple authentication methods depending on your use case:

| Method | Use Case | Token Lifetime |
|--------|----------|----------------|
| **User OAuth 2.0** | Act on behalf of users | 1 hour (refresh: 15 years) |
| **Server-to-Server OAuth** | Backend automation | 1 hour |
| **JWT (Deprecated)** | Legacy integrations | Custom |

## Server-to-Server OAuth (Recommended for Backend)

For backend services that don't need user interaction.

### Setup

1. Go to [Zoom App Marketplace](https://marketplace.zoom.us/)
2. Click **Develop** → **Build App**
3. Select **Server-to-Server OAuth**
4. Note your credentials:
   - Account ID
   - Client ID
   - Client Secret

### Get Access Token

```bash
curl -X POST "https://zoom.us/oauth/token" \
  -H "Authorization: Basic $(echo -n '{clientId}:{clientSecret}' | base64)" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=account_credentials&account_id={accountId}"
```

### Response

```json
{
  "access_token": "eyJhbGciOiJIUzI1NiJ9...",
  "token_type": "bearer",
  "expires_in": 3600,
  "scope": "meeting:read meeting:write user:read"
}
```

### Code Example (Node.js)

```javascript
const axios = require('axios');

class ZoomAuth {
  constructor(accountId, clientId, clientSecret) {
    this.accountId = accountId;
    this.clientId = clientId;
    this.clientSecret = clientSecret;
    this.token = null;
    this.tokenExpiry = null;
  }

  async getAccessToken() {
    // Return cached token if still valid
    if (this.token && this.tokenExpiry > Date.now() + 60000) {
      return this.token;
    }

    const credentials = Buffer.from(
      `${this.clientId}:${this.clientSecret}`
    ).toString('base64');

    const response = await axios.post(
      'https://zoom.us/oauth/token',
      `grant_type=account_credentials&account_id=${this.accountId}`,
      {
        headers: {
          'Authorization': `Basic ${credentials}`,
          'Content-Type': 'application/x-www-form-urlencoded'
        }
      }
    );

    this.token = response.data.access_token;
    this.tokenExpiry = Date.now() + (response.data.expires_in * 1000);
    
    return this.token;
  }

  async apiRequest(method, endpoint, data = null) {
    const token = await this.getAccessToken();
    
    const config = {
      method,
      url: `https://api.zoom.us/v2${endpoint}`,
      headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json'
      }
    };

    if (data) {
      config.data = data;
    }

    return axios(config);
  }
}

// Usage
const zoom = new ZoomAuth(
  process.env.ZOOM_ACCOUNT_ID,
  process.env.ZOOM_CLIENT_ID,
  process.env.ZOOM_CLIENT_SECRET
);

const users = await zoom.apiRequest('GET', '/users');
```

## User OAuth 2.0 (For User Actions)

For applications that act on behalf of individual users.

### OAuth Flow

```
1. User clicks "Connect to Zoom"
       ↓
2. Redirect to Zoom authorization URL
       ↓
3. User grants permission
       ↓
4. Zoom redirects to your callback with code
       ↓
5. Exchange code for access token
       ↓
6. Use access token for API calls
       ↓
7. Refresh token when expired
```

### Step 1: Create OAuth App

1. Go to [Zoom App Marketplace](https://marketplace.zoom.us/)
2. Click **Develop** → **Build App**
3. Select **OAuth**
4. Configure:
   - Redirect URI(s)
   - Required scopes
   - App information

### Step 2: Authorization URL

Redirect users to:

```
https://zoom.us/oauth/authorize?response_type=code&client_id={clientId}&redirect_uri={redirectUri}&state={state}
```

| Parameter | Description |
|-----------|-------------|
| `response_type` | Always `code` |
| `client_id` | Your OAuth app client ID |
| `redirect_uri` | Must match registered URI |
| `state` | Random string for CSRF protection |

### Step 3: Handle Callback

User is redirected to your callback URL:

```
https://yourapp.com/callback?code=AUTH_CODE&state=STATE
```

### Step 4: Exchange Code for Token

```bash
curl -X POST "https://zoom.us/oauth/token" \
  -H "Authorization: Basic $(echo -n '{clientId}:{clientSecret}' | base64)" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=authorization_code&code={authCode}&redirect_uri={redirectUri}"
```

### Response

```json
{
  "access_token": "eyJhbGciOiJIUzI1NiJ9...",
  "token_type": "bearer",
  "refresh_token": "eyJhbGciOiJIUzI1NiJ9...",
  "expires_in": 3600,
  "scope": "meeting:read meeting:write user:read"
}
```

### Step 5: Refresh Token

```bash
curl -X POST "https://zoom.us/oauth/token" \
  -H "Authorization: Basic $(echo -n '{clientId}:{clientSecret}' | base64)" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=refresh_token&refresh_token={refreshToken}"
```

### Complete OAuth Example (Express.js)

```javascript
const express = require('express');
const axios = require('axios');
const crypto = require('crypto');

const app = express();

const ZOOM_CLIENT_ID = process.env.ZOOM_CLIENT_ID;
const ZOOM_CLIENT_SECRET = process.env.ZOOM_CLIENT_SECRET;
const REDIRECT_URI = 'https://yourapp.com/auth/zoom/callback';

// Step 2: Initiate OAuth
app.get('/auth/zoom', (req, res) => {
  const state = crypto.randomBytes(16).toString('hex');
  req.session.oauthState = state;
  
  const authUrl = new URL('https://zoom.us/oauth/authorize');
  authUrl.searchParams.set('response_type', 'code');
  authUrl.searchParams.set('client_id', ZOOM_CLIENT_ID);
  authUrl.searchParams.set('redirect_uri', REDIRECT_URI);
  authUrl.searchParams.set('state', state);
  
  res.redirect(authUrl.toString());
});

// Step 3 & 4: Handle callback and exchange code
app.get('/auth/zoom/callback', async (req, res) => {
  const { code, state } = req.query;
  
  // Verify state
  if (state !== req.session.oauthState) {
    return res.status(400).send('Invalid state');
  }
  
  try {
    // Exchange code for token
    const credentials = Buffer.from(
      `${ZOOM_CLIENT_ID}:${ZOOM_CLIENT_SECRET}`
    ).toString('base64');
    
    const tokenResponse = await axios.post(
      'https://zoom.us/oauth/token',
      `grant_type=authorization_code&code=${code}&redirect_uri=${REDIRECT_URI}`,
      {
        headers: {
          'Authorization': `Basic ${credentials}`,
          'Content-Type': 'application/x-www-form-urlencoded'
        }
      }
    );
    
    const { access_token, refresh_token, expires_in } = tokenResponse.data;
    
    // Store tokens securely (database)
    await storeTokens(req.user.id, {
      accessToken: access_token,
      refreshToken: refresh_token,
      expiresAt: Date.now() + (expires_in * 1000)
    });
    
    res.redirect('/dashboard');
  } catch (error) {
    console.error('OAuth error:', error.response?.data);
    res.status(500).send('Authentication failed');
  }
});

// Helper: Get valid access token (refresh if needed)
async function getValidToken(userId) {
  const tokens = await getStoredTokens(userId);
  
  // Check if token is expired (with 1 min buffer)
  if (tokens.expiresAt < Date.now() + 60000) {
    const credentials = Buffer.from(
      `${ZOOM_CLIENT_ID}:${ZOOM_CLIENT_SECRET}`
    ).toString('base64');
    
    const response = await axios.post(
      'https://zoom.us/oauth/token',
      `grant_type=refresh_token&refresh_token=${tokens.refreshToken}`,
      {
        headers: {
          'Authorization': `Basic ${credentials}`,
          'Content-Type': 'application/x-www-form-urlencoded'
        }
      }
    );
    
    await storeTokens(userId, {
      accessToken: response.data.access_token,
      refreshToken: response.data.refresh_token,
      expiresAt: Date.now() + (response.data.expires_in * 1000)
    });
    
    return response.data.access_token;
  }
  
  return tokens.accessToken;
}
```

## Scopes

### Common Scopes

| Scope | Description |
|-------|-------------|
| `user:read` | Read user profile |
| `user:write` | Update user profile |
| `meeting:read` | Read meeting data |
| `meeting:write` | Create/update meetings |
| `recording:read` | Access recordings |
| `recording:write` | Manage recordings |
| `phone:read` | Read Zoom Phone data |
| `phone:write` | Manage Zoom Phone |

### Admin Scopes

| Scope | Description |
|-------|-------------|
| `user:read:admin` | Read all users |
| `user:write:admin` | Manage all users |
| `meeting:read:admin` | Read all meetings |
| `account:read:admin` | Read account settings |

### Scope Selection

Request only scopes you need:
- More scopes = more user friction
- Less scopes = better approval chance
- Add scopes incrementally as features grow

## Token Storage Best Practices

```javascript
// DO: Encrypt tokens at rest
const encryptedToken = encrypt(accessToken, encryptionKey);
await db.tokens.save({ userId, encryptedToken });

// DO: Use secure, httpOnly cookies for web apps
res.cookie('zoom_token', accessToken, {
  httpOnly: true,
  secure: true,
  sameSite: 'strict',
  maxAge: 3600000
});

// DON'T: Store tokens in localStorage
localStorage.setItem('zoom_token', token); // BAD

// DON'T: Log tokens
console.log('Token:', accessToken); // BAD
```

## Error Handling

### Common OAuth Errors

| Error | Cause | Solution |
|-------|-------|----------|
| `invalid_grant` | Expired/used code | Restart OAuth flow |
| `invalid_client` | Wrong credentials | Check client ID/secret |
| `invalid_scope` | Unauthorized scope | Request only approved scopes |
| `access_denied` | User denied permission | Handle gracefully |

### Token Refresh Errors

```javascript
try {
  const newToken = await refreshToken(refreshToken);
} catch (error) {
  if (error.response?.data?.error === 'invalid_grant') {
    // Refresh token expired or revoked
    // User needs to re-authorize
    redirectToOAuth();
  }
}
```

## Webhook Verification

For webhook security, verify the request signature:

```javascript
const crypto = require('crypto');

function verifyWebhook(req, secret) {
  const message = `v0:${req.headers['x-zm-request-timestamp']}:${JSON.stringify(req.body)}`;
  const signature = crypto
    .createHmac('sha256', secret)
    .update(message)
    .digest('hex');
  
  const expected = `v0=${signature}`;
  return req.headers['x-zm-signature'] === expected;
}

app.post('/webhooks/zoom', (req, res) => {
  if (!verifyWebhook(req, process.env.ZOOM_WEBHOOK_SECRET)) {
    return res.status(401).send('Invalid signature');
  }
  
  // Process webhook
  const event = req.body;
  // ...
});
```

## Migration from JWT (Deprecated)

JWT apps are deprecated. Migrate to Server-to-Server OAuth:

1. Create new Server-to-Server OAuth app
2. Request same scopes
3. Update code to use OAuth token endpoint
4. Test thoroughly
5. Delete JWT app

```javascript
// OLD (JWT - Deprecated)
const token = jwt.sign(payload, apiSecret);

// NEW (Server-to-Server OAuth)
const token = await getServerToServerToken();
```

## Resources

- **OAuth Guide**: https://developers.zoom.us/docs/integrations/oauth/
- **Server-to-Server OAuth**: https://developers.zoom.us/docs/internal-apps/s2s-oauth/
- **Scopes Reference**: https://developers.zoom.us/docs/integrations/oauth-scopes/
- **Migration Guide**: https://developers.zoom.us/docs/internal-apps/jwt-app-migration/
````

</details>
