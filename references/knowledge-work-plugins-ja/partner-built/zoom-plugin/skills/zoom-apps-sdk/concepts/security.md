# セキュリティ

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-apps-sdk/concepts/security.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-apps-sdk/concepts/security.md`

# セキュリティ

## 概要

Zoomアプリは、マーケットプレイス承認のためのセキュリティ要件を満たしている必要があります。このカバーは、必要なヘッダー、CSP構成、クッキーのセキュリティ、トークンストレージが必要です。

## 必須 OWASP ヘッダー

Zoom のセキュリティレビューでは、すべてのレスポンスで HTTP ヘッダが必要です。

| ヘッダー | 必須値 | 目的 |
|--------|---------------|---------|
| `Strict-Transport-Security` | `max-age=31536000` | 強制 HTTPS 1年 |
| `X-Content-Type-Options` | `nosniff` | MIME型スニッフィング防止 |
| `Content-Security-Policy` | `frame-ancestors 'self' zoom.us *.zoom.us` | Zoomしてアプリを埋め込むことができます |
| `Referrer-Policy` | `same-origin` | 参照者情報制限 |
| `X-Frame-Options` | `ALLOW-FROM zoom.us` | 脚足のフレーム制御 |

### エクスプレス導入

``````text
app.use((req, res, next) => {
  res.setHeader('Strict-Transport-Security', 'max-age=31536000');
  res.setHeader('X-Content-Type-Options', 'nosniff');
  res.setHeader('Content-Security-Policy',
    "frame-ancestors 'self' zoom.us *.zoom.us"
  );
  res.setHeader('Referrer-Policy', 'same-origin');
  next();
});
``````

**重要な:** とりあえず `frame-ancestors` CSP命令はZoomの埋め込まれたブラウザがアプリをロードできるものです。それなしで、ブラウザはフレームをブロックします。

## TLSの要件

- すべてのエンドポイントに必要な HTTPS (最小 TLS 1.2)
- HTTP が HTTPS にリダイレクト
- SSL 有効な証明書(自己署名が失敗します)
- ngrokはローカル開発のために自動的にHTTPSを提供します

## Cookieのセキュリティ

Zoomの埋め込みブラウザでは、特定のクッキー設定が必要です。

``````text
// エクスプレスクッキーセッション例
app.use(require('cookie-session')({
  name: 'session',
  keys: [process.env.SESSION_SECRET],
  maxAge: 24 * 60 * 60 * 1000, // 24時間
  sameSite: 'none',  // 問い合わせ - アプリのクロスオリジンを埋め込むZoom
  secure: true       // 必要 - 同じサイト=なしは、安全
}));
``````

**なぜSameSite=None`?** アプリは、Zoom の組み込みブラウザ内で実行され、異なる起源です。`SameSite=None` なし、ブラウザはサーバーにクッキーを送信しません。セッションは静かに破棄します。

## PKCE OAuth セキュリティ

すべてのZoomアプリ OAuth フローは、PKCE (コード交換のプロフキー):

``````text
const crypto = require('crypto');

// PKCE ペアを生成
const verifier = crypto.randomBytes(32).toString('hex');
const challenge = crypto.createHash('sha256')
  .update(verifier)
  .digest('base64url');

// セッションで検証者を格納する(サーバー側)
req.session.codeVerifier = verifier;

// 課題をフロントエンドへ送信(またはOAuthリダイレクトURLに含める)
res.json({ codeChallenge: challenge, state: req.session.state });
``````

PKCE は、認証コードのインターセプト攻撃を防止します。 `code_verifier` はサーバーから離れません。

## トークンストレージ

**トークンをフロントエンド(localStorage、sessionStorage、Cookie)に保存しないでください。**

| ストレージ | 使用する場面 | セキュリティ |
|---------|-------------|----------|
| **レッドス** | 多国籍サーバー、生産 | 速い、TTLサポート、拡張可能 |
| **暗号化されたセッション** | シングルサーバ、シンプルなアプリ | サーバプロセスにTied |
| **Firestore/DynamoDB** | サーバレス(Firebase/Lambda) | 永続的、管理される |
| **データベース(暗号化)** | 複雑なアプリをユーザーアカウントで管理 | 完全な制御、残りで暗号化されて |

``````text
// Redisトークンストレージ例
const Redis = require('ioredis');
const redis = new Redis(process.env.REDIS_URL);

async function storeTokens(zoomUserId, tokens) {
  await redis.set(
    `zoom:tokens:${zoomUserId}`,
    JSON.stringify(tokens),
    'EX', tokens.expires_in // トークンによるオートエクスプレアー
  );
}

async function getTokens(zoomUserId) {
  const data = await redis.get(`zoom:tokens:${zoomUserId}`);
  return data ? JSON.parse(data) : null;
}
``````

## 状態変数(CSRFの保護)

OAuth `state` パラメータを常に検証します。

``````text
const crypto = require('crypto');

// OAuth リダイレクト前の状態を生成
const state = crypto.randomBytes(16).toString('hex');
req.session.oauthState = state;

// コールバックの有効な状態
app.get('/auth', (req, res) => {
  if (req.query.state !== req.session.oauthState) {
    return res.status(403).send('Invalid state - possible CSRF attack');
  }
  // トークン交換で受ける
});
``````

## データアクセス層

| レイヤー | アクセス方法 | 認可 | リスクレベル |
|-------|----------------|---------------|------------|
| **SDK(コンテキスト)** | 会議コンテキスト、ユーザー情報、UI コントロール | config() 機能 | 低い - 現在のコンテキストにスコープ付け |
| **REST API (サーバー側)** | フルZoomAPI(ユーザー、会議、録画) | OAuthアクセストークン | 媒体 - より広範なデータアクセス |
| **X-Zoom-App-Context の使い方** | ユーザーの身元、情報ミーティング | クライアントの秘密の復号化 | 低い - 読み取り専用アイデンティティ |

**最低限の特権の原則:** 実際に必要な OAuth スコープと SDK の機能のみを要求します。

## マーケットプレイスセキュリティレビューチェックリスト

- [ ] すべての応答で設定されたすべての OWASP ヘッダー
- [ ] HTTPS の強制される(HTTP エンドポイントなし)
- [ ] OAuth フローに使われる PKCE
- [ ] OAuth コールバックで検証される state パラメータ
- [ ] トークンはサーバー側に保存されます(フロントエンドでは限りません)
- [ ] トークンリフレッシュを実施(トークンは1時間有効)
- [ ] `SameSite=None; Secure` クッキーについて
- [ ] CSP は、 `frame-ancestors zoom.us *.zoom.us`
- [ ] 製造中のコンソールに記録された機密データなし
- [ ] すべての秘密のための環境変数(ハードコードされた資格情報なし)

## 参考資料

- **セキュリティ文書**: https://developers.zoom.us/docs/zoom-apps/security/
- **OWASPヘッダー**: https://developers.zoom.us/docs/zoom-apps/security/owasp/

---

<details>
<summary>原文を開く</summary>

````text
# Security

## Overview

Zoom Apps must meet security requirements for Marketplace approval. This covers required headers, CSP configuration, cookie security, and token storage.

## Required OWASP Headers

Zoom's security review requires these HTTP headers on all responses:

| Header | Required Value | Purpose |
|--------|---------------|---------|
| `Strict-Transport-Security` | `max-age=31536000` | Force HTTPS for 1 year |
| `X-Content-Type-Options` | `nosniff` | Prevent MIME type sniffing |
| `Content-Security-Policy` | `frame-ancestors 'self' zoom.us *.zoom.us` | Allow Zoom to embed your app |
| `Referrer-Policy` | `same-origin` | Limit referrer info |
| `X-Frame-Options` | `ALLOW-FROM zoom.us` | Legacy frame control |

### Express Implementation

```javascript
app.use((req, res, next) => {
  res.setHeader('Strict-Transport-Security', 'max-age=31536000');
  res.setHeader('X-Content-Type-Options', 'nosniff');
  res.setHeader('Content-Security-Policy',
    "frame-ancestors 'self' zoom.us *.zoom.us"
  );
  res.setHeader('Referrer-Policy', 'same-origin');
  next();
});
```

**Critical:** The `frame-ancestors` CSP directive is what allows Zoom's embedded browser to load your app. Without it, the browser blocks the frame.

## TLS Requirements

- HTTPS required for all endpoints (minimum TLS 1.2)
- HTTP redirects to HTTPS
- Valid SSL certificate (self-signed will fail)
- ngrok provides HTTPS automatically for local development

## Cookie Security

Zoom's embedded browser requires specific cookie settings:

```javascript
// Express cookie-session example
app.use(require('cookie-session')({
  name: 'session',
  keys: [process.env.SESSION_SECRET],
  maxAge: 24 * 60 * 60 * 1000, // 24 hours
  sameSite: 'none',  // REQUIRED - Zoom embeds your app cross-origin
  secure: true       // REQUIRED - SameSite=None requires Secure
}));
```

**Why `SameSite=None`?** Your app runs inside Zoom's embedded browser, which is a different origin. Without `SameSite=None`, the browser won't send cookies to your server, and sessions break silently.

## PKCE OAuth Security

All Zoom Apps OAuth flows should use PKCE (Proof Key for Code Exchange):

```javascript
const crypto = require('crypto');

// Generate PKCE pair
const verifier = crypto.randomBytes(32).toString('hex');
const challenge = crypto.createHash('sha256')
  .update(verifier)
  .digest('base64url');

// Store verifier in session (server-side)
req.session.codeVerifier = verifier;

// Send challenge to frontend (or include in OAuth redirect URL)
res.json({ codeChallenge: challenge, state: req.session.state });
```

PKCE prevents authorization code interception attacks. The `code_verifier` never leaves your server.

## Token Storage

**Never store tokens in the frontend (localStorage, sessionStorage, cookies).**

| Storage | When to Use | Security |
|---------|-------------|----------|
| **Redis** | Multi-instance servers, production | Fast, TTL support, scalable |
| **Encrypted session** | Single server, simple apps | Tied to server process |
| **Firestore/DynamoDB** | Serverless (Firebase/Lambda) | Persistent, managed |
| **Database (encrypted)** | Complex apps with user accounts | Full control, encrypted at rest |

```javascript
// Redis token storage example
const Redis = require('ioredis');
const redis = new Redis(process.env.REDIS_URL);

async function storeTokens(zoomUserId, tokens) {
  await redis.set(
    `zoom:tokens:${zoomUserId}`,
    JSON.stringify(tokens),
    'EX', tokens.expires_in // Auto-expire with token
  );
}

async function getTokens(zoomUserId) {
  const data = await redis.get(`zoom:tokens:${zoomUserId}`);
  return data ? JSON.parse(data) : null;
}
```

## State Parameter (CSRF Protection)

Always validate the OAuth `state` parameter:

```javascript
const crypto = require('crypto');

// Generate state before OAuth redirect
const state = crypto.randomBytes(16).toString('hex');
req.session.oauthState = state;

// Validate state on callback
app.get('/auth', (req, res) => {
  if (req.query.state !== req.session.oauthState) {
    return res.status(403).send('Invalid state - possible CSRF attack');
  }
  // Proceed with token exchange
});
```

## Data Access Layers

| Layer | What You Access | Authorization | Risk Level |
|-------|----------------|---------------|------------|
| **SDK (contextual)** | Meeting context, user info, UI controls | config() capabilities | Low - scoped to current context |
| **REST API (server-side)** | Full Zoom API (users, meetings, recordings) | OAuth access tokens | Medium - broader data access |
| **X-Zoom-App-Context** | User identity, meeting info | Client secret decryption | Low - read-only identity |

**Principle of least privilege:** Only request the OAuth scopes and SDK capabilities you actually need.

## Marketplace Security Review Checklist

- [ ] All OWASP headers set on every response
- [ ] HTTPS enforced (no HTTP endpoints)
- [ ] PKCE used for OAuth flows
- [ ] State parameter validated on OAuth callbacks
- [ ] Tokens stored server-side (never in frontend)
- [ ] Token refresh implemented (tokens expire in 1 hour)
- [ ] `SameSite=None; Secure` on cookies
- [ ] CSP allows `frame-ancestors zoom.us *.zoom.us`
- [ ] No sensitive data logged to console in production
- [ ] Environment variables for all secrets (no hardcoded credentials)

## Resources

- **Security docs**: https://developers.zoom.us/docs/zoom-apps/security/
- **OWASP headers**: https://developers.zoom.us/docs/zoom-apps/security/owasp/
````

</details>
