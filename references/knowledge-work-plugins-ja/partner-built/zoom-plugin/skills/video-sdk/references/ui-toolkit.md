# ビデオSDK UIツールキット

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/references/ui-toolkit.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/references/ui-toolkit.md`

# ビデオSDK UIツールキット

事前ビルド、低コードのビデオチャットUIがZoom Video SDKによって供給されます。

## 概要

Video SDK UI Toolkitは、使いやすいビデオコンポーネントを提供しているため、UIをゼロからビルドする必要はありません。 Web、iOS、Androidで利用できます。

## プラットフォームの可用性

| プラットフォーム | UIツールキット | Package/Repo |
|----------|-----------|--------------|
| **コンテンツ** | はい | `@zoom/videosdk-zoom-ui-toolkit` |
| **iOS** | はい | [zoom/videosdk-zoom-ui-toolkit-ios](https://github.com/zoom/videosdk-zoom-ui-toolkit-ios) |
| **アンドロイド** | はい | [zoom/videosdk-uitoolkit-android-sample](https://github.com/zoom/videosdk-uitoolkit-android-sample) |
| React ネイティブ | いいえ | SDK +カスタムUIを使用する |
| フラッタ | いいえ | SDK +カスタムUIを使用する |

## ウェブインストール

### 日 時

``````text
npm install @zoom/videosdk-zoom-ui-toolkit --save
``````

``````text
import uitoolkit from "@zoom/videosdk-zoom-ui-toolkit";
import "@zoom/videosdk-ui-toolkit/dist/videosdk-zoom-ui-toolkit.css";
``````

### CDN

``````text
<link rel="stylesheet" href="https://source.zoom.us/uitoolkit/2.3.5/videosdk-zoom-ui-toolkit.css" />
<script src="https://source.zoom.us/uitoolkit/2.3.5/videosdk-zoom-ui-toolkit.min.umd.js"></script>
<script>
  const uitoolkit = window.UIToolkit;
</script>
``````

### アナギュラー

CSSを`angular.json`に追加します。
``````text
"styles": [
  "node_modules/@zoom/videosdk-ui-toolkit/dist/videosdk-zoom-ui-toolkit.css"
]
``````

## 最初の手順

``````text
<div id="sessionContainer"></div>
``````

``````text
import uitoolkit from "@zoom/videosdk-zoom-ui-toolkit";
import "@zoom/videosdk-ui-toolkit/dist/videosdk-zoom-ui-toolkit.css";

const config = {
  videoSDKJWT: "your-jwt-token",
  sessionName: "SessionA",
  userName: "UserA",
  sessionPasscode: "abc123",
  featuresOptions: {
    preview: true,
    video: true,
    audio: true,
    share: true,
    chat: true,
    users: true,
    settings: true,
    leave: true,
  },
};

const sessionContainer = document.getElementById("sessionContainer");
uitoolkit.joinSession(sessionContainer, config);
``````

## 特徴の部品

コンポーネントをオン/オフに切り替える `featuresOptions` :

| コンポーネント | 説明 | 有料プラン |
|-----------|-------------|------------|
| `preview` | プレセッションデバイス選択、仮想背景 | いいえ |
| `video` | 送信/受信のビデオレイアウト | いいえ |
| `audio` | 可聴周波ボタンおよび制御 | いいえ |
| `share` | スクリーン共有 | いいえ |
| `chat` | セッションチャット | いいえ |
| `users` | 参加リスト | いいえ |
| `settings` | デバイス構成、仮想背景、ステータス | いいえ |
| `viewMode` | Grid/speakerビューのオプション | いいえ |
| `leave` | セッションボタンを離れる | いいえ |
| `invite` | リンクを通した招待状 | いいえ |
| `theme` | テーマカラー選択 | いいえ |
| `feedback` | セッションフィードバックフォーム | いいえ |
| `troubleshoot` | ZoomプローブSDKトラブルシューティング | いいえ |
| `subsession` | ブレイクアウトルームボタン | いいえ |
| `playback` | メディアファイル再生 | いいえ |
| `recording` | クラウド録画 | **はい** |
| `phone` | 電話音声で参加 | **はい** |
| `caption` | ライブ翻訳 | **はい** |

## React の例

``````text
import uitoolkit from "@zoom/videosdk-zoom-ui-toolkit";
import "@zoom/videosdk-ui-toolkit/dist/videosdk-zoom-ui-toolkit.css";
import { useEffect, useRef } from "react";

function VideoSession({ jwt, sessionName, userName }) {
  const containerRef = useRef(null);
  
  useEffect(() => {
    const config = {
      videoSDKJWT: jwt,
      sessionName,
      userName,
      sessionPasscode: "abc123",
      featuresOptions: {
        video: true,
        audio: true,
        chat: true,
        users: true,
        leave: true,
      },
    };
    
    if (containerRef.current) {
      uitoolkit.joinSession(containerRef.current, config);
    }
    
    return () => {
      if (containerRef.current) {
        uitoolkit.closeSession(containerRef.current);
      }
    };
  }, [jwt, sessionName, userName]);
  
  return <div ref={containerRef} style={{ height: '600px' }} />;
}
``````

## イベントリスナー

``````text
// セッションイベント
uitoolkit.onSessionJoined(() => {
  console.log("Session joined");
});

uitoolkit.onSessionClosed(() => {
  console.log("Session closed");
});

// 購読解除
uitoolkit.offSessionJoined(callback);
uitoolkit.offSessionClosed(callback);
``````

## コンポーネントの可視性制御

``````text
// すべてのコンポーネントを非表示
uitoolkit.hideAllComponents();

// 個々のコンポーネントを表示/非表示
uitoolkit.showControlsComponent(container);
uitoolkit.hideControlsComponent(container);

uitoolkit.showChatComponent(container);
uitoolkit.hideChatComponent(container);

uitoolkit.showUsersComponent(container);
uitoolkit.hideUsersComponent(container);

uitoolkit.showSettingsComponent(container);
uitoolkit.hideSettingsComponent(container);
``````

## セッションを閉じる

``````text
uitoolkit.closeSession(sessionContainer);
``````

## ライブデモ

- **共有配列バッファ**: https://videosdk.dev/uitoolkit/
- **共有なしArrayBuffer**: https://videosdk.dev/uitoolkit-no-sab/

## サンプルリポジトリ

| フレームワーク | リポジトリ |
|-----------|------------|
| 反応する | [zoom/videosdk-zoom-ui-toolkit-react-sample](https://github.com/zoom/videosdk-zoom-ui-toolkit-react-sample) |
| アナギュラー | [zoom/videosdk-zoom-ui-toolkit-angular-sample](https://github.com/zoom/videosdk-zoom-ui-toolkit-angular-sample) |
| Vue.js | [zoom/videosdk-zoom-ui-toolkit-vuejs-sample](https://github.com/zoom/videosdk-zoom-ui-toolkit-vuejs-sample) |
| バニラJS | [zoom/videosdk-zoom-ui-toolkit-javascript-sample](https://github.com/zoom/videosdk-zoom-ui-toolkit-javascript-sample) |

## 参考資料

- **公式ドキュメント**: https://developers.zoom.us/docs/video-sdk/web/ui-toolkit/
- **npm package**: https://www.npmjs.com/package/@zoom/videosdk-zoom-ui-toolkit
- **GitHub**: https://github.com/zoom/videosdk-zoom-ui-toolkit-web

---

<details>
<summary>原文を開く</summary>

````text
# Video SDK UI Toolkit

Pre-built, low-code video chat UI powered by Zoom Video SDK.

## Overview

The Video SDK UI Toolkit provides ready-to-use video components so you don't have to build the UI from scratch. Available for Web, iOS, and Android.

## Platform Availability

| Platform | UI Toolkit | Package/Repo |
|----------|-----------|--------------|
| **Web** | Yes | `@zoom/videosdk-zoom-ui-toolkit` |
| **iOS** | Yes | [zoom/videosdk-zoom-ui-toolkit-ios](https://github.com/zoom/videosdk-zoom-ui-toolkit-ios) |
| **Android** | Yes | [zoom/videosdk-uitoolkit-android-sample](https://github.com/zoom/videosdk-uitoolkit-android-sample) |
| React Native | No | Use SDK + custom UI |
| Flutter | No | Use SDK + custom UI |

## Web Installation

### npm

```bash
npm install @zoom/videosdk-zoom-ui-toolkit --save
```

```javascript
import uitoolkit from "@zoom/videosdk-zoom-ui-toolkit";
import "@zoom/videosdk-ui-toolkit/dist/videosdk-zoom-ui-toolkit.css";
```

### CDN

```html
<link rel="stylesheet" href="https://source.zoom.us/uitoolkit/2.3.5/videosdk-zoom-ui-toolkit.css" />
<script src="https://source.zoom.us/uitoolkit/2.3.5/videosdk-zoom-ui-toolkit.min.umd.js"></script>
<script>
  const uitoolkit = window.UIToolkit;
</script>
```

### Angular

Add CSS to `angular.json`:
```json
"styles": [
  "node_modules/@zoom/videosdk-ui-toolkit/dist/videosdk-zoom-ui-toolkit.css"
]
```

## Quick Start

```html
<div id="sessionContainer"></div>
```

```javascript
import uitoolkit from "@zoom/videosdk-zoom-ui-toolkit";
import "@zoom/videosdk-ui-toolkit/dist/videosdk-zoom-ui-toolkit.css";

const config = {
  videoSDKJWT: "your-jwt-token",
  sessionName: "SessionA",
  userName: "UserA",
  sessionPasscode: "abc123",
  featuresOptions: {
    preview: true,
    video: true,
    audio: true,
    share: true,
    chat: true,
    users: true,
    settings: true,
    leave: true,
  },
};

const sessionContainer = document.getElementById("sessionContainer");
uitoolkit.joinSession(sessionContainer, config);
```

## Feature Components

Toggle components on/off via `featuresOptions`:

| Component | Description | Paid Plan? |
|-----------|-------------|------------|
| `preview` | Pre-session device selection, virtual background | No |
| `video` | Video layout for sending/receiving | No |
| `audio` | Audio button and controls | No |
| `share` | Screen sharing | No |
| `chat` | In-session chat | No |
| `users` | Participant list | No |
| `settings` | Device config, virtual background, stats | No |
| `viewMode` | Grid/speaker view options | No |
| `leave` | Leave/end session button | No |
| `invite` | Invite via link | No |
| `theme` | Theme color selection | No |
| `feedback` | Session feedback form | No |
| `troubleshoot` | Zoom Probe SDK troubleshooting | No |
| `subsession` | Breakout rooms button | No |
| `playback` | Media file playback | No |
| `recording` | Cloud recording | **Yes** |
| `phone` | Join by phone audio | **Yes** |
| `caption` | Live translations | **Yes** |

## React Example

```jsx
import uitoolkit from "@zoom/videosdk-zoom-ui-toolkit";
import "@zoom/videosdk-ui-toolkit/dist/videosdk-zoom-ui-toolkit.css";
import { useEffect, useRef } from "react";

function VideoSession({ jwt, sessionName, userName }) {
  const containerRef = useRef(null);
  
  useEffect(() => {
    const config = {
      videoSDKJWT: jwt,
      sessionName,
      userName,
      sessionPasscode: "abc123",
      featuresOptions: {
        video: true,
        audio: true,
        chat: true,
        users: true,
        leave: true,
      },
    };
    
    if (containerRef.current) {
      uitoolkit.joinSession(containerRef.current, config);
    }
    
    return () => {
      if (containerRef.current) {
        uitoolkit.closeSession(containerRef.current);
      }
    };
  }, [jwt, sessionName, userName]);
  
  return <div ref={containerRef} style={{ height: '600px' }} />;
}
```

## Event Listeners

```javascript
// Session events
uitoolkit.onSessionJoined(() => {
  console.log("Session joined");
});

uitoolkit.onSessionClosed(() => {
  console.log("Session closed");
});

// Unsubscribe
uitoolkit.offSessionJoined(callback);
uitoolkit.offSessionClosed(callback);
```

## Component Visibility Control

```javascript
// Hide all components
uitoolkit.hideAllComponents();

// Show/hide individual components
uitoolkit.showControlsComponent(container);
uitoolkit.hideControlsComponent(container);

uitoolkit.showChatComponent(container);
uitoolkit.hideChatComponent(container);

uitoolkit.showUsersComponent(container);
uitoolkit.hideUsersComponent(container);

uitoolkit.showSettingsComponent(container);
uitoolkit.hideSettingsComponent(container);
```

## Close Session

```javascript
uitoolkit.closeSession(sessionContainer);
```

## Live Demo

- **With SharedArrayBuffer**: https://videosdk.dev/uitoolkit/
- **Without SharedArrayBuffer**: https://videosdk.dev/uitoolkit-no-sab/

## Sample Repositories

| Framework | Repository |
|-----------|------------|
| React | [zoom/videosdk-zoom-ui-toolkit-react-sample](https://github.com/zoom/videosdk-zoom-ui-toolkit-react-sample) |
| Angular | [zoom/videosdk-zoom-ui-toolkit-angular-sample](https://github.com/zoom/videosdk-zoom-ui-toolkit-angular-sample) |
| Vue.js | [zoom/videosdk-zoom-ui-toolkit-vuejs-sample](https://github.com/zoom/videosdk-zoom-ui-toolkit-vuejs-sample) |
| Vanilla JS | [zoom/videosdk-zoom-ui-toolkit-javascript-sample](https://github.com/zoom/videosdk-zoom-ui-toolkit-javascript-sample) |

## Resources

- **Official docs**: https://developers.zoom.us/docs/video-sdk/web/ui-toolkit/
- **npm package**: https://www.npmjs.com/package/@zoom/videosdk-zoom-ui-toolkit
- **GitHub**: https://github.com/zoom/videosdk-zoom-ui-toolkit-web
````

</details>
