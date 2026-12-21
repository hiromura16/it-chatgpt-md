# デバッグガイド

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-apps-sdk/troubleshooting/debugging.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-apps-sdk/troubleshooting/debugging.md`

# デバッグガイド

ローカル開発のセットアップ、ngrokの設定、およびブラウザのプレビュー。

## ngrok セットアップ

ngrokはローカルサーバーにHTTPSトンネルを提供します。Zoom AppsがHTTPSを必要とするため、必須です。

``````text
# ngrokをインストールします。 ( https://ngrok.com )
# トンネルを始動させる:
ngrok http 3000
``````

`https://xxxxx.ngrok.io` URL をコピーします。

### ngrok無料ティアリミテーション

無料のngrok URL **再起動ごとに変更** 。各回に4箇所のマーケットプレイスを更新する必要があります:

1. **ページのURL**: `https://xxxxx.ngrok.io`
2. **再送信URL**: `https://xxxxx.ngrok.io/auth`
3. **OAuth 許可リスト**: `https://xxxxx.ngrok.io`
4. **ドメイン許可リスト** : `xxxxx.ngrok.io` (プロトコルなし)

**ヒント:** 安定したサブドメイン(例: `https://myapp.ngrok.io`)のngrok有料プラン($8/mo)を入手してください。

## ローカル Dev のマーケットプレース構成

でん [Zoomマーケットプレイス](https://marketplace.zoom.us/) → アプリ:

### 機能タブ -> アプリのZoom
- **ページのURL**: `https://xxxxx.ngrok.io`
- **共有URL** (オプション): `https://xxxxx.ngrok.io`

### 機能タブ→ OAuthリダイレクトURL
- **OAuth の URL をリダイレクトする**: `https://xxxxx.ngrok.io/auth`
- **Add 許可リスト**: `https://xxxxx.ngrok.io`

### 機能タブ -> ドメイン許可リスト
- `xxxxx.ngrok.io`
- `appssdk.zoom.us`(CDN使用時)

### スコープタブ
- `zoomapp:inmeeting` (最低限必要)

## ブラウザプレビューモード

フォールバックを実行することで、Zoom外でUIをテストします。

``````text
import zoomSdk from '@zoom/appssdk';

let isInZoom = false;

async function init() {
  try {
    const config = await zoomSdk.config({
      capabilities: ['getMeetingContext', 'getUserContext'],
      version: '0.16'
    });
    isInZoom = true;
    initZoomApp(config);
  } catch (error) {
    isInZoom = false;
    initBrowserPreview();
  }
}

function initBrowserPreview() {
  // 開発のためのサンプルデータでmock UIを表示する
  const mockMeeting = { meetingID: '123456789', meetingTopic: 'Test Meeting' };
  const mockUser = { screenName: 'Dev User', role: 'host' };
  renderApp(mockMeeting, mockUser);
  console.log('Running in browser preview mode');
}
``````

## ZoomでDevToolsを開く

Zoom クライアントの埋め込みブラウザは DevTools をサポートしています。

### ウィンドウズ
1. Zoomクライアントを開く
2. Zoomアプリを開く
3. アプリパネル内の右クリック
4. 「Inspect Element」を選択します。

### 代わり: リモート・デバッギング
1. リモートデバッグフラグでZoomを開始
2. クロムで `chrome://inspect` を開く
3. アプリのWebViewを検索

**注意:** DevToolsの可用性は、Zoomクライアントバージョンと設定によって異なります。 すべての面ではサポートしていません。

## 環境変数

使用する `.env` ファイルと `dotenv` :

``````text
# .env (このファイルをコミットしない)
ZOOM_APP_CLIENT_ID=abc123
ZOOM_APP_CLIENT_SECRET=xyz789
ZOOM_APP_REDIRECT_URI=https://xxxxx.ngrok.io/auth
SESSION_SECRET=random-secret-string-here
ZOOM_HOST=https://zoom.us
``````

``````text
// server.js
require('dotenv').config();
// process.env.ZOOM_APP_CLIENT_ID 只今、お申込受付中です。
``````

加える `.env` に `.gitignore`:
``````text
.env(エネフ)
.env.local(エンヴ)
``````

## 一般的な Dev ワークフロー

``````text
# ターミナル1:サーバーを始動
npm run dev

# ターミナル2:ngrokを開始
ngrok http 3000

# それから:
# 1. コピーngrok URL
# 2. マーケットプレイスURLを更新(変更した場合)
# 3. Zoomクライアントを開く
# 4. サイドバーまたはミーティング中にアプリをクリック
# 5. ローカルリクエストのログをngrokローカルリクエストのインスペクターにチェック
``````

## ngrok リクエスト検査

ngrok はローカルの Web UI を提供しており、次の機能を提供します。
- トンネルへのすべてのHTTPリクエスト
- リクエスト/レスポンスヘッダーとボディ
- 失敗したリクエストを再生する

OAuth リダイレクトとAPI呼び出しのデバッグに非常に有利です。

## 参考資料

- **試験ガイド**: https://developers.zoom.us/docs/zoom-apps/guides/testing/
- **ngrok ドキュメント**: https://ngrok.com/docs

---

<details>
<summary>原文を開く</summary>

````text
# Debugging Guide

Local development setup, ngrok configuration, and browser preview.

## ngrok Setup

ngrok provides an HTTPS tunnel to your local server. Required because Zoom Apps need HTTPS.

```bash
# Install ngrok (https://ngrok.com)
# Then start tunnel:
ngrok http 3000
```

Copy the `https://xxxxx.ngrok.io` URL.

### ngrok Free Tier Limitation

Free ngrok URLs **change every restart**. You must update 4 places in Marketplace each time:

1. **Home URL**: `https://xxxxx.ngrok.io`
2. **Redirect URL**: `https://xxxxx.ngrok.io/auth`
3. **OAuth Allow List**: `https://xxxxx.ngrok.io`
4. **Domain Allow List**: `xxxxx.ngrok.io` (no protocol)

**Tip:** Get ngrok paid plan ($8/mo) for a stable subdomain (e.g., `https://myapp.ngrok.io`).

## Marketplace Configuration for Local Dev

In [Zoom Marketplace](https://marketplace.zoom.us/) -> Your App:

### Feature tab -> Zoom App
- **Home URL**: `https://xxxxx.ngrok.io`
- **Share URL** (optional): `https://xxxxx.ngrok.io`

### Feature tab -> OAuth Redirect URL
- **Redirect URL for OAuth**: `https://xxxxx.ngrok.io/auth`
- **Add Allow List**: `https://xxxxx.ngrok.io`

### Feature tab -> Domain Allow List
- `xxxxx.ngrok.io`
- `appssdk.zoom.us` (if using CDN)

### Scopes tab
- `zoomapp:inmeeting` (minimum required)

## Browser Preview Mode

Test your UI outside Zoom by implementing a fallback:

```javascript
import zoomSdk from '@zoom/appssdk';

let isInZoom = false;

async function init() {
  try {
    const config = await zoomSdk.config({
      capabilities: ['getMeetingContext', 'getUserContext'],
      version: '0.16'
    });
    isInZoom = true;
    initZoomApp(config);
  } catch (error) {
    isInZoom = false;
    initBrowserPreview();
  }
}

function initBrowserPreview() {
  // Show mock UI with sample data for development
  const mockMeeting = { meetingID: '123456789', meetingTopic: 'Test Meeting' };
  const mockUser = { screenName: 'Dev User', role: 'host' };
  renderApp(mockMeeting, mockUser);
  console.log('Running in browser preview mode');
}
```

## Opening DevTools in Zoom

The Zoom client's embedded browser supports DevTools:

### Windows
1. Open Zoom client
2. Open your Zoom App
3. Right-click inside the app panel
4. Select "Inspect Element" (if available)

### Alternative: Remote Debugging
1. Start Zoom with remote debugging flag
2. Open `chrome://inspect` in Chrome
3. Find your app's WebView

**Note:** DevTools availability depends on Zoom client version and settings. Not all surfaces support it.

## Environment Variables

Use `.env` file with `dotenv`:

```bash
# .env (never commit this file)
ZOOM_APP_CLIENT_ID=abc123
ZOOM_APP_CLIENT_SECRET=xyz789
ZOOM_APP_REDIRECT_URI=https://xxxxx.ngrok.io/auth
SESSION_SECRET=random-secret-string-here
ZOOM_HOST=https://zoom.us
```

```javascript
// server.js
require('dotenv').config();
// process.env.ZOOM_APP_CLIENT_ID is now available
```

Add `.env` to `.gitignore`:
```
.env
.env.local
```

## Common Dev Workflow

```bash
# Terminal 1: Start server
npm run dev

# Terminal 2: Start ngrok
ngrok http 3000

# Then:
# 1. Copy ngrok URL
# 2. Update Marketplace URLs (if changed)
# 3. Open Zoom client
# 4. Click your app in sidebar or during meeting
# 5. Check the ngrok local request inspector for request logs
```

## ngrok Request Inspector

ngrok provides a local web UI that shows:
- All HTTP requests to your tunnel
- Request/response headers and bodies
- Replay failed requests

This is invaluable for debugging OAuth redirects and API calls.

## Resources

- **Testing guide**: https://developers.zoom.us/docs/zoom-apps/guides/testing/
- **ngrok docs**: https://ngrok.com/docs
````

</details>
