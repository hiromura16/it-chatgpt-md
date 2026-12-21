# ゲストモード

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-apps-sdk/examples/guest-mode.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-apps-sdk/examples/guest-mode.md`

# ゲストモード

承認されていないミーティング参加者に、アプリを承認していない処理を行います。

## 概要

ミーティングが外部ゲスト(Zoom以外のユーザーやアプリをインストールしていないユーザー)を持っている場合、未認証状態でアプリを入力することができます。 ゲストモードは、進行中の承認を要求することができます。

## 3つの認可の米国

``````text
未認証 ──> 認証 ──> 認可
     │                     │                │
     │                     │                │
  ZoomアイデンティティがZoomインアイデンティティに OAuth トークンを持っていません
  外部ゲストZoomユーザー、アプリなし フルアプリアクセス
  限られた UI は、利用可能なすべての API をプロンプトAuthorize できます。
``````

| ステート | スタッフ | getUserContext の返し | API を使うことができます |
|-------|-----|----------------------|-------------|
| **未認証** | 外部ゲスト、Zoomなし | 最小限(ユーザーIDなし) | 非常に限られる |
| **認証** | アプリを承認していないユーザーをZoom | 氏名、役職(個人データなし) | 読み取りのみのコンテキスト |
| **認証** | アプリを承認したユーザー | 完全なユーザーデータ | すべての API の |

## 状態の検出

``````text
import zoomSdk from '@zoom/appssdk';

await zoomSdk.config({
  capabilities: ['getUserContext', 'authorize', 'promptAuthorize', 'onAuthorized'],
  version: '0.16'
});

const user = await zoomSdk.getUserContext();

if (user.status === 'authorized') {
  showFullApp();
} else if (user.status === 'authenticated') {
  showLimitedApp();
  showAuthorizeButton();
} else {
  showGuestView();
  showAuthorizeButton();
}
``````

## 認証のプロンプト

``````text
// 認可をトリガーするボタンを表示する
document.getElementById('authorize-btn').addEventListener('click', async () => {
  try {
    await zoomSdk.promptAuthorize();
  } catch (e) {
    console.error('Authorization prompt failed:', e);
  }
});

// 成功する承認を聞いてください
zoomSdk.addEventListener('onAuthorized', async (event) => {
  const { code, state } = event;

  // バックエンドのトークンの交換コード
  await fetch('/api/auth/token', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ code, state })
  });

  // UIをアップグレードしてフルアクセス
  showFullApp();
});
``````

## UIパターン

``````text
function showGuestView() {
  document.getElementById('app').innerHTML = `
    <h2>Welcome, Guest!</h2>
    <p>You're viewing this app as a guest. Authorize to unlock all features.</p>
    <div id="limited-content">
      <!-- Show read-only or minimal content -->
    </div>
    <button id="authorize-btn">Authorize App</button>
  `;
}

function showLimitedApp() {
  document.getElementById('app').innerHTML = `
    <h2>Welcome!</h2>
    <p>Authorize to unlock all features.</p>
    <div id="limited-content">
      <!-- Show more content than guest, but still limited -->
    </div>
    <button id="authorize-btn">Authorize for Full Access</button>
  `;
}

function showFullApp() {
  document.getElementById('app').innerHTML = `
    <h2>Full App Access</h2>
    <div id="full-content">
      <!-- All features available -->
    </div>
  `;
}
``````

## ホスト必須 許可

ミーティングホストは、アプリを使用する前に、すべての参加者に承認を要求することができます。これは、「ゲストモード」機能の下のマーケットプレースアプリ設定で構成されます。

有効化すると、未認証/認証されたユーザーはすぐに承認プロンプトが表示されます。

## 参考資料

- **ゲストモード docs**: https://developers.zoom.us/docs/zoom-apps/guides/guest-mode/
- **サンプルアプリ** : https://github.com/zoom/zoomapps-advancedsample-react (ゲストモード含む)

---

<details>
<summary>原文を開く</summary>

````text
# Guest Mode

Handle unauthenticated meeting participants who haven't authorized your app.

## Overview

When a meeting has external guests (non-Zoom users or users who haven't installed your app), they enter your app in an unauthenticated state. Guest mode lets you progressively request authorization.

## Three Authorization States

```
Unauthenticated ──> Authenticated ──> Authorized
     │                     │                │
     │                     │                │
  No Zoom identity    Has Zoom identity    Has OAuth tokens
  External guest      Zoom user, no app    Full app access
  Limited UI          Can promptAuthorize  All APIs available
```

| State | Who | getUserContext Returns | Can Use APIs |
|-------|-----|----------------------|-------------|
| **Unauthenticated** | External guests, no Zoom account | Minimal (no user ID) | Very limited |
| **Authenticated** | Zoom users who haven't authorized your app | Name, role (no personal data) | Read-only context |
| **Authorized** | Users who authorized your app | Full user data | All APIs |

## Detecting State

```javascript
import zoomSdk from '@zoom/appssdk';

await zoomSdk.config({
  capabilities: ['getUserContext', 'authorize', 'promptAuthorize', 'onAuthorized'],
  version: '0.16'
});

const user = await zoomSdk.getUserContext();

if (user.status === 'authorized') {
  showFullApp();
} else if (user.status === 'authenticated') {
  showLimitedApp();
  showAuthorizeButton();
} else {
  showGuestView();
  showAuthorizeButton();
}
```

## Prompting Authorization

```javascript
// Show a button that triggers authorization
document.getElementById('authorize-btn').addEventListener('click', async () => {
  try {
    await zoomSdk.promptAuthorize();
  } catch (e) {
    console.error('Authorization prompt failed:', e);
  }
});

// Listen for successful authorization
zoomSdk.addEventListener('onAuthorized', async (event) => {
  const { code, state } = event;

  // Exchange code for tokens on your backend
  await fetch('/api/auth/token', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ code, state })
  });

  // Upgrade UI to full access
  showFullApp();
});
```

## UI Pattern

```javascript
function showGuestView() {
  document.getElementById('app').innerHTML = `
    <h2>Welcome, Guest!</h2>
    <p>You're viewing this app as a guest. Authorize to unlock all features.</p>
    <div id="limited-content">
      <!-- Show read-only or minimal content -->
    </div>
    <button id="authorize-btn">Authorize App</button>
  `;
}

function showLimitedApp() {
  document.getElementById('app').innerHTML = `
    <h2>Welcome!</h2>
    <p>Authorize to unlock all features.</p>
    <div id="limited-content">
      <!-- Show more content than guest, but still limited -->
    </div>
    <button id="authorize-btn">Authorize for Full Access</button>
  `;
}

function showFullApp() {
  document.getElementById('app').innerHTML = `
    <h2>Full App Access</h2>
    <div id="full-content">
      <!-- All features available -->
    </div>
  `;
}
```

## Host-Required Authorization

Meeting hosts can require all participants to authorize before using the app. This is configured in the Marketplace app settings under the "Guest Mode" feature.

When enabled, unauthenticated/authenticated users see the authorization prompt immediately.

## Resources

- **Guest mode docs**: https://developers.zoom.us/docs/zoom-apps/guides/guest-mode/
- **Sample app**: https://github.com/zoom/zoomapps-advancedsample-react (includes guest mode)
````

</details>
