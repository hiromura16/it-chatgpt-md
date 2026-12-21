# Zoomアプリアーキテクチャ

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-apps-sdk/concepts/architecture.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-apps-sdk/concepts/architecture.md`

# Zoomアプリアーキテクチャ

## 概要

Zoomアプリは、Zoomクライアントの埋め込みブラウザ内で実行されるWebアプリケーションです。 これは、2つの部分で構成されています。

- **フロントエンド** : Zoom内にあるWebアプリ( HTML/CSS/JS + `@zoom/appssdk`)
- **バックエンド** : OAuth、REST API 呼び出し、およびビジネスロジックを扱うサーバー

SDK( `@zoom/appssdk`)は、フロントエンドとZoomクライアント間のブリッジです。

## 建築図

``````text
┌─────────────────────────────────────────────────────┐
│ Zoomレンズ │
│                                                      │
│  ┌──────────────────────────────────────────────┐   │
│ │ 組込みブラウザ(WebView) │ │ │
│  │                                               │   │
│  │  ┌─────────────────────────────────────────┐ │   │
│ │ │
│  │  │                                         │ │   │
│ │ │
│ │ │ │ ZoomSdk.config({...}) │ │ │ │
│ │ │ ZoomSdk.getMeetingContext() │ │ │ │
│  │  │                                         │ │   │
│ │ │
│ └────。 ・・・
│ │ │ │ │ │ - OAuth トークン交換
│ │ │ SDK Bridge │ │ - REST API 呼び出し
│ │ │ │ │ - ビジネスロジック
│ │ Zoomクライアント API │ │ - トークンストレージ
│ │ (ミーティング、ユーザー、UI) │ │
│  └──────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────┘
``````

## 埋め込みブラウザの詳細

Zoomはプラットフォームごとに異なるブラウザエンジンを使用します。

| プラットフォーム | ブラウザエンジン | 補足 |
|----------|---------------|-------|
| ウィンドウズ | WebView2(クロム) | モダンで良いDevTools |
| macOS | WKWebView(WebKit) のWebView | サファリのような行動 |
| iOS | WKWebView | モバイルビューポート |
| アンドロイド | WebView | モバイルビューポート |
| いくつかの表面 | CEF(Chromium Embedded)の特長 | カメラモードはこの使用 |

**制限事項:**
- ブラウザの拡張機能はありません
- 限定商品 `window.open` サポート(利用) `zoomSdk.openUrl()` 代わりに)
- 異なるアプリ間でブラウザレベルのストレージにアクセスできません
- CSP は許可しなければなりません `frame-ancestors zoom.us *.zoom.us`
- クッキーは必要です `SameSite=None; Secure`

## アプリのライフサイクル

### 初期インストール(Web OAuth)

``````text
ユーザーが「Add」をクリック
         │
         ▼
ブラウザがZoom OAuth ページを開きます
(https://zoom.us/oauth/authorize?client_id=...&code_challenge=...)
         │
         ▼
ユーザは「許可」をクリック
         │
         ▼
Zoomリダイレクト URI に ?code=...
         │
         ▼
バックエンドのコード + code_verifier for access_token
         │
         ▼
バックエンドコール GET / v2/zoomapp/deeplink with access_token
         │
         ▼
バックエンドは、ユーザをディープリンク URL にリダイレクトします
         │
         ▼
クライアントが開き、埋め込まれたブラウザでフロントエンドURLをロードします
         │
         ▼
フロントエンドコール zoomSdk.config({...})
         │
         ▼
アプリの準備
``````

### サブシーケント・オープン(OAuthの入力)

``````text
ユーザーがZoomクライアントでアプリを開きます
         │
         ▼
埋め込まれたブラウザでフロントエンド URL をロードするZoom
         │
         ▼
フロントエンドコール zoomSdk.config({...})
         │
         ▼
フロントエンドは、zoomSdk.authorize({ codeChallenge, state }) を呼び出します。
         │
         ▼
Zoomポップアップでユーザが承認 (ブラウザリダイレクトなし)
         │
         ▼
onAuthorizedイベントは認証コードで消火します
         │
         ▼
Frontend はコードをバックエンドに送ります
         │
         ▼
トークンのバックエンド交換コード+ code_verifier
         │
         ▼
アプリは承認されます
``````

## ディープリンク

Webベースの OAuth の後、バックエンドは、Zoom でアプリを開くためにディープリンクを取得する必要があります。

``````text
// トークン交換後、ディープリンクをゲット
const response = await fetch('https://api.zoom.us/v2/zoomapp/deeplink', {
  method: 'POST',
  headers: {
    'Authorization': `Bearer ${accessToken}`,
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({ action: '' })
});

const { deeplink } = await response.json();
// deeplink = "zoommtg://zoom.us/..." または同様の

// Zoomクライアントで開くユーザーをリダイレクト
res.redirect(deeplink);
``````

## X-Zoom-App-Context ヘッダー

Zoomがフロントエンドをロードすると、`X-Zoom-App-Context` HTTP ヘッダが送信されます。この暗号化されたヘッダには、ユーザーとミーティングのコンテキストが含まれており、バックエンドが OAuth なしでユーザを識別できるようにします。

### 復号化(Node.js)

``````text
const crypto = require('crypto');

function decryptContext(header, clientSecret) {
  const buf = Buffer.from(header, 'base64');
  const iv = buf.slice(0, 12);                    // ファースト12バイト = IV
  const encryptedData = buf.slice(12, buf.length - 16); // ミドル = 暗号テキスト
  const tag = buf.slice(buf.length - 16);          // 最後の 16 バイト = auth タグ

  const key = crypto.createHash('sha256')
    .update(clientSecret)
    .digest();

  const decipher = crypto.createDecipheriv('aes-256-gcm', key, iv);
  decipher.setAuthTag(tag);

  const decrypted = Buffer.concat([
    decipher.update(encryptedData),
    decipher.final()
  ]);

  return JSON.parse(decrypted.toString());
}

// エクスプレスミドルウェアでのご使用
app.use((req, res, next) => {
  const contextHeader = req.headers['x-zoom-app-context'];
  if (contextHeader) {
    req.zoomContext = decryptContext(contextHeader, process.env.ZOOM_APP_CLIENT_SECRET);
    // '.', aud:'...', iss:'marketplace.zoom.us',ts: ...
  }
  next();
});
``````

暗号化されたコンテキストには、次のものが含まれます。
- `uid` - ZoomユーザーID
- `mid` - 会議ID(会議の場合)
- `aud` - アプリのクライアント ID
- `iss` - 発行体 ( `marketplace.zoom.us`)
- `ts` - タイムスタンプ

## データアクセス層

Zoomアプリは3つのレイヤーを介してデータにアクセスすることができます:

| レイヤー | メソッド | 利用できるデータ | Auth 必須 |
|-------|--------|----------------|---------------|
| **コンテンツ** | SDK API( `getMeetingContext` など) | Meeting/user/participant インフォメーション | config() のみ |
| **サーバー側** | REST API(バックエンド経由) | フルZoomAPI(ユーザー、会議、録画) | OAuthトークン |
| **ヘッダー** | X-Zoom-App-Contextヘッダー | ユーザー本人確認、コンテクストのミーティング | クライアントの秘密 |

## ドメイン許可リスト

Zoomクライアントは **のみ** ドメインからURLをアプリの許可リストにロードします。

**必須ドメイン:**
- アプリドメイン(例: `yourdomain.com` )
- `appssdk.zoom.us`(CDN使用時)
- CDNドメイン(フォント、CSS、画像)
- フロントエンドの呼び出しを直接ドメイン化

**設定する:** マーケットプレイス -> アプリ -> 機能 -> Zoomアプリ → 許可リストを追加

これにより、埋め込まれたブラウザはエラーなしで空白パネルを表示します。

## 参考資料

- **建築文書**: https://developers.zoom.us/docs/zoom-apps/architecture/
- **データアクセス**: https://developers.zoom.us/docs/zoom-apps/data-access/
- **X-Zoom-App-Context の使い方**: https://developers.zoom.us/docs/zoom-apps/zoom-app-context/

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Apps Architecture

## Overview

A Zoom App is a web application that runs inside the Zoom client's embedded browser. It consists of two parts:

- **Frontend**: Your web app loaded inside Zoom (HTML/CSS/JS + `@zoom/appssdk`)
- **Backend**: Your server handling OAuth, REST API calls, and business logic

The SDK (`@zoom/appssdk`) is the bridge between your frontend and the Zoom client.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────┐
│                    ZOOM CLIENT                       │
│                                                      │
│  ┌──────────────────────────────────────────────┐   │
│  │         Embedded Browser (WebView)            │   │
│  │                                               │   │
│  │  ┌─────────────────────────────────────────┐ │   │
│  │  │        YOUR FRONTEND WEB APP            │ │   │
│  │  │                                         │ │   │
│  │  │  import zoomSdk from '@zoom/appssdk'    │ │   │
│  │  │  zoomSdk.config({...})                  │ │   │
│  │  │  zoomSdk.getMeetingContext()             │ │   │
│  │  │                                         │ │   │
│  │  │     fetch('/api/data')  ──────────────────────── YOUR BACKEND
│  │  └─────────────────────────────────────────┘ │   │    (Express/Node.js)
│  │              │                                │   │    - OAuth token exchange
│  │              │ SDK Bridge                     │   │    - REST API calls
│  │              ▼                                │   │    - Business logic
│  │     Zoom Client APIs                         │   │    - Token storage
│  │     (meeting, user, UI)                      │   │
│  └──────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────┘
```

## Embedded Browser Details

Zoom uses different browser engines per platform:

| Platform | Browser Engine | Notes |
|----------|---------------|-------|
| Windows | WebView2 (Chromium) | Modern, good DevTools |
| macOS | WKWebView (WebKit) | Safari-like behavior |
| iOS | WKWebView | Mobile viewport |
| Android | WebView | Mobile viewport |
| Some surfaces | CEF (Chromium Embedded) | Camera mode uses this |

**Limitations:**
- No browser extensions
- Limited `window.open` support (use `zoomSdk.openUrl()` instead)
- No access to browser-level storage across different apps
- CSP must allow `frame-ancestors zoom.us *.zoom.us`
- Cookies require `SameSite=None; Secure`

## App Lifecycle

### Initial Install (Web OAuth)

```
User clicks "Add" in Marketplace
         │
         ▼
Browser opens Zoom OAuth page
(https://zoom.us/oauth/authorize?client_id=...&code_challenge=...)
         │
         ▼
User clicks "Allow"
         │
         ▼
Zoom redirects to your redirect URI with ?code=...
         │
         ▼
Your backend exchanges code + code_verifier for access_token
         │
         ▼
Backend calls GET /v2/zoomapp/deeplink with access_token
         │
         ▼
Backend redirects user to deeplink URL
         │
         ▼
Zoom client opens, loads your frontend URL in embedded browser
         │
         ▼
Frontend calls zoomSdk.config({...})
         │
         ▼
App is ready
```

### Subsequent Opens (In-Client OAuth)

```
User opens your app in Zoom client
         │
         ▼
Zoom loads your frontend URL in embedded browser
         │
         ▼
Frontend calls zoomSdk.config({...})
         │
         ▼
Frontend calls zoomSdk.authorize({ codeChallenge, state })
         │
         ▼
User approves in Zoom popup (no browser redirect)
         │
         ▼
onAuthorized event fires with authorization code
         │
         ▼
Frontend sends code to backend
         │
         ▼
Backend exchanges code + code_verifier for tokens
         │
         ▼
App is authorized
```

## Deep Linking

After web-based OAuth, your backend must get a deeplink to open the app in Zoom:

```javascript
// After token exchange, get deeplink
const response = await fetch('https://api.zoom.us/v2/zoomapp/deeplink', {
  method: 'POST',
  headers: {
    'Authorization': `Bearer ${accessToken}`,
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({ action: '' })
});

const { deeplink } = await response.json();
// deeplink = 'zoommtg://zoom.us/...' or similar

// Redirect user to open in Zoom client
res.redirect(deeplink);
```

## X-Zoom-App-Context Header

When Zoom loads your frontend, it sends an `X-Zoom-App-Context` HTTP header. This encrypted header contains user and meeting context, allowing your backend to identify the user without OAuth.

### Decryption (Node.js)

```javascript
const crypto = require('crypto');

function decryptContext(header, clientSecret) {
  const buf = Buffer.from(header, 'base64');
  const iv = buf.slice(0, 12);                    // First 12 bytes = IV
  const encryptedData = buf.slice(12, buf.length - 16); // Middle = ciphertext
  const tag = buf.slice(buf.length - 16);          // Last 16 bytes = auth tag

  const key = crypto.createHash('sha256')
    .update(clientSecret)
    .digest();

  const decipher = crypto.createDecipheriv('aes-256-gcm', key, iv);
  decipher.setAuthTag(tag);

  const decrypted = Buffer.concat([
    decipher.update(encryptedData),
    decipher.final()
  ]);

  return JSON.parse(decrypted.toString());
}

// Usage in Express middleware
app.use((req, res, next) => {
  const contextHeader = req.headers['x-zoom-app-context'];
  if (contextHeader) {
    req.zoomContext = decryptContext(contextHeader, process.env.ZOOM_APP_CLIENT_SECRET);
    // { uid: '...', aud: '...', iss: 'marketplace.zoom.us', ts: ..., ... }
  }
  next();
});
```

The decrypted context contains:
- `uid` - Zoom user ID
- `mid` - Meeting ID (if in meeting)
- `aud` - Your app's client ID
- `iss` - Issuer (`marketplace.zoom.us`)
- `ts` - Timestamp

## Data Access Layers

Zoom Apps can access data through three layers:

| Layer | Method | Data Available | Auth Required |
|-------|--------|----------------|---------------|
| **Contextual** | SDK APIs (`getMeetingContext`, etc.) | Meeting/user/participant info | config() only |
| **Server-side** | REST API (via backend) | Full Zoom API (users, meetings, recordings) | OAuth tokens |
| **Header** | X-Zoom-App-Context header | User identity, meeting context | Client secret |

## Domain Allowlist

The Zoom client will **only** load URLs from domains in your app's allowlist.

**Required domains:**
- Your app domain (e.g., `yourdomain.com`)
- `appssdk.zoom.us` (if using CDN)
- Any CDN domains (fonts, CSS, images)
- Any API domains your frontend calls directly

**Configure in:** Marketplace -> Your App -> Feature -> Zoom App -> Add Allow List

Without this, the embedded browser shows a blank panel with no error.

## Resources

- **Architecture docs**: https://developers.zoom.us/docs/zoom-apps/architecture/
- **Data access**: https://developers.zoom.us/docs/zoom-apps/data-access/
- **X-Zoom-App-Context**: https://developers.zoom.us/docs/zoom-apps/zoom-app-context/
````

</details>
