# Web SDK の埋め込み

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/web-sdk-embedding.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/web-sdk-embedding.md`

# Web SDK の埋め込み

適切なクロスオリジン設定でiframeのZoom SDKを埋め込む。

## 概要

Webアプリケーションを適切に埋め込むように設定します。Zoom Meeting SDK またはビデオ SDK、iframe のセットアップ、CORS ヘッダ、およびクロスオリジン要件を含みます。

## 必要なスキル

- **zoom-meeting-sdk** (Web)
- **zoom-video-sdk** (Web)

## 選択を埋め込む

| 選択オプション | 説明 |
|--------|-------------|
| 同じオリジン | このページの先頭へ |
| iframe(サメオリジン) | iframe の SDK、同じドメイン |
| iframe(クロスオリジン) | iframe の SDK、異なるドメイン |

## 必須ヘッダー

共有ArrayBufferで埋め込むクロスオリジンの場合:

``````text
クロスオリジン・オーナイザー・ポリー: 同じオリジン
クロスオリジンエンブレッドダー - ポーシー: 必須
``````

## iframe の設定

``````text
<iframe
  src="https://your-zoom-app.com/meeting"
  allow="camera; microphone; display-capture"
  sandbox="allow-scripts allow-same-origin allow-forms"
></iframe>
``````

## 共通タスク

### 基本的なiframeの埋め込み

``````text
<!-- Parent page -->
<iframe
  id="zoom-frame"
  src="https://your-app.com/meeting-page"
  allow="camera; microphone; display-capture; autoplay; clipboard-write"
  sandbox="allow-scripts allow-same-origin allow-forms allow-popups"
  style="width: 100%; height: 600px; border: none;"
></iframe>
``````

### 共有ArrayBufferによるクロスオリジンセットアップ

SharedArrayBuffer は、以下の機能が必要です。
- 720p の送信
- バーチャル背景
- 画廊の風景

**サーバーヘッダ(Node.js/Express)**:
``````text
app.use((req, res, next) => {
  res.setHeader('Cross-Origin-Opener-Policy', 'same-origin');
  res.setHeader('Cross-Origin-Embedder-Policy', 'require-corp');
  next();
});
``````

**Nginx の設定**:
``````text
location / {
  add_header Cross-Origin-Opener-Policy same-origin;
  add_header Cross-Origin-Embedder-Policy require-corp;
}
``````

**クラウドフレアワーカー**:
``````text
addEventListener('fetch', event => {
  event.respondWith(handleRequest(event.request));
});

async function handleRequest(request) {
  const response = await fetch(request);
  const newResponse = new Response(response.body, response);
  newResponse.headers.set('Cross-Origin-Opener-Policy', 'same-origin');
  newResponse.headers.set('Cross-Origin-Embedder-Policy', 'require-corp');
  return newResponse;
}
``````

### パーミッション処理

``````text
// 参加前に許可を要求する
async function requestMediaPermissions() {
  try {
    await navigator.mediaDevices.getUserMedia({ 
      video: true, 
      audio: true 
    });
    return true;
  } catch (err) {
    console.error('Permission denied:', err);
    return false;
  }
}

// 許可状態をチェックする
async function checkPermissions() {
  const camera = await navigator.permissions.query({ name: 'camera' });
  const microphone = await navigator.permissions.query({ name: 'microphone' });
  
  return {
    camera: camera.state,      // 'granted', 'denied', 'prompt' は、
    microphone: microphone.state
  };
}
``````

### 親とiframeのコミュニケーション

**親からiframeへ**:
``````text
// 親子ページ
const iframe = document.getElementById('zoom-frame');
iframe.contentWindow.postMessage({ 
  type: 'JOIN_MEETING',
  meetingNumber: '123456789',
  password: 'pass'
}, 'https://your-app.com');
``````

**iframeから親へ**:
``````text
// iframe の内部(ミーティングページ)
window.parent.postMessage({
  type: 'MEETING_STATUS',
  status: 'joined'
}, '*');
``````

**メッセージを受け取る**:
``````text
// 親またはiframeの場合
window.addEventListener('message', (event) => {
  // 起源を検証
  if (event.origin !== 'https://trusted-domain.com') return;
  
  const { type, ...data } = event.data;
  
  switch (type) {
    case 'MEETING_STATUS':
      handleMeetingStatus(data);
      break;
    case 'LEAVE_MEETING':
      handleLeaveMeeting();
      break;
  }
});
``````

### モバイルレスポンシブエンベディング

``````text
<style>
  .zoom-container {
    position: relative;
    width: 100%;
    max-width: 1280px;
    margin: 0 auto;
  }
  
  .zoom-container iframe {
    width: 100%;
    height: 100vh;
    max-height: 720px;
    border: none;
  }
  
  @media (max-width: 768px) {
    .zoom-container iframe {
      height: calc(100vh - 60px); /* モバイルブラウザのクロームアカウント */
    }
  }
</style>

<div class="zoom-container">
  <iframe src="..." allow="..."></iframe>
</div>
``````

## 問題への対処

| 問題 | 解決方法 |
|-------|----------|
| カメラ/マイクブロック | チェック `allow` 属性 |
| SharedArrayBuffer エラー | COOP/COEPヘッダーを追加 |
| クロスオリジンエラー | CORSを適切に構成 |

## 参考資料

- **SDK のミーティング**: https://developers.zoom.us/docs/meeting-sdk/web/
- **映像SDK Web**: https://developers.zoom.us/docs/video-sdk/web/

---

<details>
<summary>原文を開く</summary>

````text
# Web SDK Embedding

Embed Zoom SDKs in iframes with proper cross-origin configuration.

## Overview

Configure your web application to properly embed Zoom Meeting SDK or Video SDK, including iframe setup, CORS headers, and cross-origin requirements.

## Skills Needed

- **zoom-meeting-sdk** (Web)
- **zoom-video-sdk** (Web)

## Embedding Options

| Option | Description |
|--------|-------------|
| Same-origin | SDK loaded in main page |
| iframe (same-origin) | SDK in iframe, same domain |
| iframe (cross-origin) | SDK in iframe, different domain |

## Required Headers

For cross-origin embedding with SharedArrayBuffer:

```
Cross-Origin-Opener-Policy: same-origin
Cross-Origin-Embedder-Policy: require-corp
```

## iframe Configuration

```html
<iframe
  src="https://your-zoom-app.com/meeting"
  allow="camera; microphone; display-capture"
  sandbox="allow-scripts allow-same-origin allow-forms"
></iframe>
```

## Common Tasks

### Basic iframe Embedding

```html
<!-- Parent page -->
<iframe
  id="zoom-frame"
  src="https://your-app.com/meeting-page"
  allow="camera; microphone; display-capture; autoplay; clipboard-write"
  sandbox="allow-scripts allow-same-origin allow-forms allow-popups"
  style="width: 100%; height: 600px; border: none;"
></iframe>
```

### Cross-Origin Setup with SharedArrayBuffer

SharedArrayBuffer is required for:
- 720p sending
- Virtual backgrounds
- Gallery view

**Server headers (Node.js/Express)**:
```javascript
app.use((req, res, next) => {
  res.setHeader('Cross-Origin-Opener-Policy', 'same-origin');
  res.setHeader('Cross-Origin-Embedder-Policy', 'require-corp');
  next();
});
```

**Nginx config**:
```nginx
location / {
  add_header Cross-Origin-Opener-Policy same-origin;
  add_header Cross-Origin-Embedder-Policy require-corp;
}
```

**Cloudflare Workers**:
```javascript
addEventListener('fetch', event => {
  event.respondWith(handleRequest(event.request));
});

async function handleRequest(request) {
  const response = await fetch(request);
  const newResponse = new Response(response.body, response);
  newResponse.headers.set('Cross-Origin-Opener-Policy', 'same-origin');
  newResponse.headers.set('Cross-Origin-Embedder-Policy', 'require-corp');
  return newResponse;
}
```

### Permission Handling

```javascript
// Request permissions before joining
async function requestMediaPermissions() {
  try {
    await navigator.mediaDevices.getUserMedia({ 
      video: true, 
      audio: true 
    });
    return true;
  } catch (err) {
    console.error('Permission denied:', err);
    return false;
  }
}

// Check permission state
async function checkPermissions() {
  const camera = await navigator.permissions.query({ name: 'camera' });
  const microphone = await navigator.permissions.query({ name: 'microphone' });
  
  return {
    camera: camera.state,      // 'granted', 'denied', 'prompt'
    microphone: microphone.state
  };
}
```

### Communication Between Parent and iframe

**From parent to iframe**:
```javascript
// Parent page
const iframe = document.getElementById('zoom-frame');
iframe.contentWindow.postMessage({ 
  type: 'JOIN_MEETING',
  meetingNumber: '123456789',
  password: 'pass'
}, 'https://your-app.com');
```

**From iframe to parent**:
```javascript
// Inside iframe (meeting page)
window.parent.postMessage({
  type: 'MEETING_STATUS',
  status: 'joined'
}, '*');
```

**Receive messages**:
```javascript
// In parent or iframe
window.addEventListener('message', (event) => {
  // Verify origin
  if (event.origin !== 'https://trusted-domain.com') return;
  
  const { type, ...data } = event.data;
  
  switch (type) {
    case 'MEETING_STATUS':
      handleMeetingStatus(data);
      break;
    case 'LEAVE_MEETING':
      handleLeaveMeeting();
      break;
  }
});
```

### Mobile Responsive Embedding

```html
<style>
  .zoom-container {
    position: relative;
    width: 100%;
    max-width: 1280px;
    margin: 0 auto;
  }
  
  .zoom-container iframe {
    width: 100%;
    height: 100vh;
    max-height: 720px;
    border: none;
  }
  
  @media (max-width: 768px) {
    .zoom-container iframe {
      height: calc(100vh - 60px); /* Account for mobile browser chrome */
    }
  }
</style>

<div class="zoom-container">
  <iframe src="..." allow="..."></iframe>
</div>
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Camera/mic blocked | Check `allow` attribute |
| SharedArrayBuffer error | Add COOP/COEP headers |
| Cross-origin errors | Configure CORS properly |

## Resources

- **Meeting SDK Web**: https://developers.zoom.us/docs/meeting-sdk/web/
- **Video SDK Web**: https://developers.zoom.us/docs/video-sdk/web/
````

</details>
