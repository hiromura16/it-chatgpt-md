# Zoomアプリ SDK - OAuth リファレンス

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-apps-sdk/references/oauth.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-apps-sdk/references/oauth.md`

# Zoomアプリ SDK - OAuth リファレンス

OAuth は、Zoom Apps: ウェブベースのリダイレクト、In-Client、およびサードパーティの Web ベースのリダイレクトにフローします。

## 3つのOAuthフロー

| フローリング | UX | 使用する場面 |
|------|----|-------------|
| **Webベースのリダイレクト** | ブラウザを開き、リダイレクトバック | Marketplaceから初期インストール |
| **クライアント OAuth** | Zoom内のポップアップ、リダイレクトなし | 従属許可(最高のUX) |
| **サードパーティOAuth** | 外部プロバイダー(Auth0、Google) | アプリが非Zoomのauthを必要とする場合 |

## PKCE(全てのフローの必須)

すべてのZoomアプリ OAuth は PKCE (コード交換のキーのプロファイア): を使用する必要があります。

``````text
const crypto = require('crypto');

// PKCE ペアを生成
const verifier = crypto.randomBytes(32).toString('hex');
const challenge = crypto.createHash('sha256')
  .update(verifier)
  .digest('base64url');

// 検証: 保存されたサーバー側(クライアントに露出したことはありません)
// 課題: 承認リクエストで送信
``````

## フロー1:WebベースのOAuth(初期インストール)

``````text
ユーザーが「Add」をクリック
    |
    v
GET https://zoom.us/oauth/authorize 取得
  ?client_id=YOUR_CLIENT_ID
  & response_type =コード
  &redirect_uri=YOUR_REDIRECT_URI
  & code_challenge =チャレンジ
  &code_challenge_method=S256
  &state= RANDOM_STATE
    |
    v
ユーザは、-> Zoomリダイレクトを YOUR_REDIRECT_URI ?code= AUTH_CODE &state=STATEに割り当てます。
    |
    v
バックエンドは、トークンのステート、取引所コードを検証します
    |
    v
バックエンドはディープリンクを取得し、ユーザをZoomクライアントにリダイレクトします
``````

### サーバー ルートのハンドル

``````text
app.get('/auth', async (req, res) => {
  const { code, state } = req.query;

  // 有効な状態(CSRFの保護)
  if (state !== req.session.state) {
    return res.status(403).send('Invalid state');
  }

  // トークンの交換コード
  const tokenResponse = await axios.post('https://zoom.us/oauth/token', null, {
    params: {
      grant_type: 'authorization_code',
      code,
      redirect_uri: process.env.ZOOM_APP_REDIRECT_URI,
      code_verifier: req.session.codeVerifier
    },
    headers: {
      'Authorization': 'Basic ' + Buffer.from(
        `${process.env.ZOOM_APP_CLIENT_ID}:${process.env.ZOOM_APP_CLIENT_SECRET}`
      ).toString('base64')
    }
  });

  const { access_token, refresh_token, expires_in } = tokenResponse.data;

  // トークンを安全に保存
  req.session.tokens = { access_token, refresh_token, expires_at: Date.now() + expires_in * 1000 };

  // Zoomでアプリを開くためにディープリンクを入手
  const deeplink = await axios.post('https://api.zoom.us/v2/zoomapp/deeplink',
    { action: '' },
    { headers: { 'Authorization': `Bearer ${access_token}` } }
  );

  res.redirect(deeplink.data.deeplink);
});
``````

## フロー2: クライアントの OAuth (ベスト UX)

ブラウザリダイレクトなし - 認証はZoom内で行われます:

``````text
// フロントエンド
const { codeChallenge, state } = await fetch('/api/auth/challenge').then(r => r.json());

zoomSdk.addEventListener('onAuthorized', async (event) => {
  await fetch('/api/auth/token', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ code: event.code, state: event.state })
  });
});

await zoomSdk.authorize({ codeChallenge, state });
``````

完全な実装については、 [クライアント OAuth の例](../examples/in-client-oauth.md) を参照してください。

## トークン交換エンドポイント

``````text
ポスト https://zoom.us/oauth/token

ヘッダー:
  認可:基本ベース64(CLIENT_ID : CLIENT_SECRET)

パラメーター:
  grant_type=authorization_code
  コード= AUTH_CODE
  redirect_uri=YOUR_REDIRECT_URI
  code_verifier=PKCE_VERIFIER
``````

応答:
``````text
{
  "access_token": "...",
  "token_type": "bearer",
  "refresh_token": "...",
  "expires_in": 3600,
  "scope": "zoomapp:inmeeting"
}
``````

## トークンがリフレッシュ

アクセストークンは1時間で期限が切れます。リフレッシュトークンを使用して、新しいトークンを入手してください。

``````text
async function refreshTokens(refreshToken) {
  const response = await axios.post('https://zoom.us/oauth/token', null, {
    params: {
      grant_type: 'refresh_token',
      refresh_token: refreshToken
    },
    headers: {
      'Authorization': 'Basic ' + Buffer.from(
        `${process.env.ZOOM_APP_CLIENT_ID}:${process.env.ZOOM_APP_CLIENT_SECRET}`
      ).toString('base64')
    }
  });

  return response.data; // { access_token, refresh_token, expires_in }
}
``````

**注意:** トークンをシングルユースでリフレッシュします。各更新は新しいrefresh_tokenを返します。

## ディープリンク

Web OAuth の後、Zoom でアプリを開くためにディープリンクをつけます。

``````text
const response = await axios.post('https://api.zoom.us/v2/zoomapp/deeplink',
  { action: '' },
  { headers: { 'Authorization': `Bearer ${accessToken}` } }
);

const { deeplink } = response.data;
// ユーザーがこのURLにリダイレクトして、Zoomクライアントでアプリを開く
``````

## 必要なスコープ

| 範囲 | 説明 |
|-------|-------------|
| `zoomapp:inmeeting` | 加工機能(最も一般的に) |
| `user:read` | ユーザープロファイルを読み取り |
| `meeting:read` | 会議の詳細を読む |
| `meeting:write` | 会議の作成/変更 |

## トークン貯蔵パターン

| パターン | 使用する場面 |
|---------|-------------|
| **レッドス** | 多国籍生産サーバー |
| **セッションクッキー** | シンプルなシングルサーバーアプリ |
| **消防士** | サーバレス(Firebase) |
| **暗号化されたデータベース** | 複雑なアプリをユーザーアカウントで管理 |

## 参考資料

- **Auth ドキュメント**: https://developers.zoom.us/docs/zoom-apps/authentication/
- **クライアント OAuth の例**: [../examples/in-client-oauth.md](../examples/in-client-oauth.md)
- **oauthスキル**: [../../oauth/SKILL.md](../../oauth/SKILL.ja.md)

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Apps SDK - OAuth Reference

OAuth flows for Zoom Apps: web-based redirect, In-Client, and third-party.

## Three OAuth Flows

| Flow | UX | When to Use |
|------|----|-------------|
| **Web-based redirect** | Opens browser, redirect back | Initial install from Marketplace |
| **In-Client OAuth** | Popup inside Zoom, no redirect | Subsequent authorizations (best UX) |
| **Third-party OAuth** | External provider (Auth0, Google) | When your app needs non-Zoom auth |

## PKCE (Required for All Flows)

All Zoom Apps OAuth must use PKCE (Proof Key for Code Exchange):

```javascript
const crypto = require('crypto');

// Generate PKCE pair
const verifier = crypto.randomBytes(32).toString('hex');
const challenge = crypto.createHash('sha256')
  .update(verifier)
  .digest('base64url');

// verifier: stored server-side (never exposed to client)
// challenge: sent with authorization request
```

## Flow 1: Web-Based OAuth (Initial Install)

```
User clicks "Add" in Marketplace
    |
    v
GET https://zoom.us/oauth/authorize
  ?client_id=YOUR_CLIENT_ID
  &response_type=code
  &redirect_uri=YOUR_REDIRECT_URI
  &code_challenge=CHALLENGE
  &code_challenge_method=S256
  &state=RANDOM_STATE
    |
    v
User authorizes -> Zoom redirects to YOUR_REDIRECT_URI?code=AUTH_CODE&state=STATE
    |
    v
Backend validates state, exchanges code for tokens
    |
    v
Backend gets deeplink, redirects user to Zoom client
```

### Server Route Handler

```javascript
app.get('/auth', async (req, res) => {
  const { code, state } = req.query;

  // Validate state (CSRF protection)
  if (state !== req.session.state) {
    return res.status(403).send('Invalid state');
  }

  // Exchange code for tokens
  const tokenResponse = await axios.post('https://zoom.us/oauth/token', null, {
    params: {
      grant_type: 'authorization_code',
      code,
      redirect_uri: process.env.ZOOM_APP_REDIRECT_URI,
      code_verifier: req.session.codeVerifier
    },
    headers: {
      'Authorization': 'Basic ' + Buffer.from(
        `${process.env.ZOOM_APP_CLIENT_ID}:${process.env.ZOOM_APP_CLIENT_SECRET}`
      ).toString('base64')
    }
  });

  const { access_token, refresh_token, expires_in } = tokenResponse.data;

  // Store tokens securely
  req.session.tokens = { access_token, refresh_token, expires_at: Date.now() + expires_in * 1000 };

  // Get deeplink to open app in Zoom
  const deeplink = await axios.post('https://api.zoom.us/v2/zoomapp/deeplink',
    { action: '' },
    { headers: { 'Authorization': `Bearer ${access_token}` } }
  );

  res.redirect(deeplink.data.deeplink);
});
```

## Flow 2: In-Client OAuth (Best UX)

No browser redirect - authorization happens inside Zoom:

```javascript
// Frontend
const { codeChallenge, state } = await fetch('/api/auth/challenge').then(r => r.json());

zoomSdk.addEventListener('onAuthorized', async (event) => {
  await fetch('/api/auth/token', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ code: event.code, state: event.state })
  });
});

await zoomSdk.authorize({ codeChallenge, state });
```

See **[In-Client OAuth example](../examples/in-client-oauth.md)** for complete implementation.

## Token Exchange Endpoint

```
POST https://zoom.us/oauth/token

Headers:
  Authorization: Basic base64(CLIENT_ID:CLIENT_SECRET)

Parameters:
  grant_type=authorization_code
  code=AUTH_CODE
  redirect_uri=YOUR_REDIRECT_URI
  code_verifier=PKCE_VERIFIER
```

Response:
```json
{
  "access_token": "...",
  "token_type": "bearer",
  "refresh_token": "...",
  "expires_in": 3600,
  "scope": "zoomapp:inmeeting"
}
```

## Token Refresh

Access tokens expire in 1 hour. Use refresh token to get new ones:

```javascript
async function refreshTokens(refreshToken) {
  const response = await axios.post('https://zoom.us/oauth/token', null, {
    params: {
      grant_type: 'refresh_token',
      refresh_token: refreshToken
    },
    headers: {
      'Authorization': 'Basic ' + Buffer.from(
        `${process.env.ZOOM_APP_CLIENT_ID}:${process.env.ZOOM_APP_CLIENT_SECRET}`
      ).toString('base64')
    }
  });

  return response.data; // { access_token, refresh_token, expires_in }
}
```

**Note:** Refresh tokens are single-use. Each refresh returns a new refresh_token.

## Deep Linking

After web OAuth, get a deeplink to open your app in Zoom:

```javascript
const response = await axios.post('https://api.zoom.us/v2/zoomapp/deeplink',
  { action: '' },
  { headers: { 'Authorization': `Bearer ${accessToken}` } }
);

const { deeplink } = response.data;
// Redirect user to this URL to open app in Zoom client
```

## Required Scopes

| Scope | Description |
|-------|-------------|
| `zoomapp:inmeeting` | In-meeting functionality (most common) |
| `user:read` | Read user profile |
| `meeting:read` | Read meeting details |
| `meeting:write` | Create/modify meetings |

## Token Storage Patterns

| Pattern | When to Use |
|---------|-------------|
| **Redis** | Multi-instance production servers |
| **Session cookie** | Simple single-server apps |
| **Firestore** | Serverless (Firebase) |
| **Encrypted database** | Complex apps with user accounts |

## Resources

- **Auth docs**: https://developers.zoom.us/docs/zoom-apps/authentication/
- **In-Client OAuth example**: [../examples/in-client-oauth.md](../examples/in-client-oauth.md)
- **oauth skill**: [../../oauth/SKILL.md](../../oauth/SKILL.md)
````

</details>
