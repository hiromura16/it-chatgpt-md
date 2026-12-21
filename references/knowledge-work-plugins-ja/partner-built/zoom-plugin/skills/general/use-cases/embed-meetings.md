# 埋め込まれた会議

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/embed-meetings.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/embed-meetings.md`

# 埋め込まれた会議

Zoom会議のフルエクスペリエンスをWebまたはモバイルアプリケーションに埋め込む。

## 概要

Zoom会議SDKを使用して、ZoomのUIと機能を使用してアプリケーションに完全なZoom会議を埋め込む。

## 必要なスキル

- **zoom-meeting-sdk** - 第一次

## プラットフォームオプション

| プラットフォーム | オプションを見る |
|----------|--------------|
| コンテンツ | コンポーネントビュー、クライアントビュー |
| iOS | ネイティブSDK |
| アンドロイド | ネイティブSDK |
| デスクトップ | ネイティブSDK |

## Webビュー

| プロフィール | 説明 |
|------|-------------|
| コンポーネントビュー | 抽出可能でカスタマイズ可能なUI要素 |
| クライアントビュー | フルページZoom会議体験 |

## クイックスタート(Webコンポーネントビュー)

``````text
const client = ZoomMtgEmbedded.createClient();

client.init({
  zoomAppRoot: document.getElementById('meetingSDKElement'),
  language: 'en-US',
});

client.join({
  sdkKey: 'YOUR_SDK_KEY',
  signature: 'YOUR_SIGNATURE',
  meetingNumber: 'MEETING_NUMBER',
  userName: 'User Name',
});
``````

## 共通タスク

### コンポーネントビューセットアップ

Component Viewは、特定の DOM 要素でミーティングを埋め込むことで、UI を構築することができます。

``````text
import ZoomMtgEmbedded from '@zoom/meetingsdk/embedded';

// クライアントを作成する
const client = ZoomMtgEmbedded.createClient();

// 初期化
await client.init({
  zoomAppRoot: document.getElementById('meetingSDKElement'),
  language: 'en-US',
  customize: {
    video: {
      isResizable: true,
      viewSizes: {
        default: { width: 1000, height: 600 },
        ribbon: { width: 300, height: 700 }
      }
    },
    meetingInfo: ['topic', 'host', 'mn', 'pwd', 'telPwd', 'invite', 'participant', 'dc', 'enctype'],
    toolbar: {
      buttons: [
        { text: 'Custom', className: 'CustomButton', onClick: () => console.log('Custom clicked') }
      ]
    }
  }
});

// ミーティングに参加する
await client.join({
  sdkKey: SDK_KEY,
  signature: signature,
  meetingNumber: '123456789',
  password: 'password',
  userName: 'John Doe',
  userEmail: 'john@example.com'
});
``````

### クライアントビューセットアップ

クライアントビューはフルページ会議体験(従来のZoomUI)を開きます。

``````text
import { ZoomMtg } from '@zoom/meetingsdk';

// 依存関係をロードする
ZoomMtg.preLoadWasm();
ZoomMtg.prepareWebSDK();

// 初期化
ZoomMtg.init({
  leaveUrl: 'https://your-app.com/meeting-ended',
  success: () => {
    ZoomMtg.join({
      sdkKey: SDK_KEY,
      signature: signature,
      meetingNumber: '123456789',
      passWord: 'password',
      userName: 'John Doe',
      userEmail: 'john@example.com',
      success: (res) => {
        console.log('Joined meeting', res);
      },
      error: (err) => {
        console.error('Join error', err);
      }
    });
  }
});
``````

### ミーティングUIのカスタマイズ

``````text
// 特定のUI要素を隠す
await client.init({
  zoomAppRoot: document.getElementById('meetingSDKElement'),
  customize: {
    // ミーティング情報の非表示
    meetingInfo: [],
    
    // ツールバーをカスタマイズ
    toolbar: {
      buttons: [
        // カスタムボタンの追加
        {
          text: 'Info',
          className: 'info-btn',
          onClick: () => showInfo()
        }
      ]
    },
    
    // ビデオレイアウト
    video: {
      viewSizes: {
        default: { width: 1280, height: 720 }
      },
      popper: {
        disableDraggable: false
      }
    },
    
    // アクティブスピーカービュー
    activeStateEnabledMode: {
      enabled: true
    }
  }
});

// 変更画面をプログラム的に
client.changeView('gallery');  // 'speaker' | 'gallery' | 'リボン'
``````

### 会議イベントの取り扱い

``````text
// 会議状況イベント
client.on('connection-change', (payload) => {
  const { state } = payload;
  switch (state) {
    case 'Connected':
      console.log('Connected to meeting');
      break;
    case 'Reconnecting':
      console.log('Reconnecting...');
      break;
    case 'Closed':
      console.log('Meeting ended');
      handleMeetingEnd();
      break;
  }
});

// ユーザイベント
client.on('user-added', (payload) => {
  console.log('User joined:', payload);
});

client.on('user-removed', (payload) => {
  console.log('User left:', payload);
});

// 音声/ビデオイベント
client.on('active-speaker', (payload) => {
  console.log('Active speaker:', payload.userId);
});

// エラー処理
client.on('error', (payload) => {
  console.error('SDK Error:', payload);
});
``````

### 退会・終了ミーティング

``````text
// 退会(参加者)
client.leaveMeeting();

// 終了ミーティング(ホストのみ)
client.endMeeting();

// ハンドル残すURL(クライアントビュー)
// ユーザは、init() で指定された leftUrl にリダイレクトされます。
``````

## ネイティブSDK(iOS/Android)

ネイティブモバイルアプリの場合、以下を参照してください。
- [SDK のミーティング](../../meeting-sdk/references/ios.md)
- [SDK のアンドロイド会議](../../meeting-sdk/references/android.md)

## 参考資料

- **SDK の会議ドキュメント**: https://developers.zoom.us/docs/meeting-sdk/
- **Webサンプル**: https://github.com/zoom/meetingsdk-web-sample
- **コンポーネント ビュー docs**: https://developers.zoom.us/docs/meeting-sdk/web/component-view/

---

<details>
<summary>原文を開く</summary>

````text
# Embed Meetings

Embed the full Zoom meeting experience into your web or mobile application.

## Overview

Use the Zoom Meeting SDK to embed complete Zoom meetings into your application with Zoom's UI and features.

## Skills Needed

- **zoom-meeting-sdk** - Primary

## Platform Options

| Platform | View Options |
|----------|--------------|
| Web | Component View, Client View |
| iOS | Native SDK |
| Android | Native SDK |
| Desktop | Native SDK |

## Web Views

| View | Description |
|------|-------------|
| Component View | Extractable, customizable UI elements |
| Client View | Full-page Zoom meeting experience |

## Quick Start (Web Component View)

```javascript
const client = ZoomMtgEmbedded.createClient();

client.init({
  zoomAppRoot: document.getElementById('meetingSDKElement'),
  language: 'en-US',
});

client.join({
  sdkKey: 'YOUR_SDK_KEY',
  signature: 'YOUR_SIGNATURE',
  meetingNumber: 'MEETING_NUMBER',
  userName: 'User Name',
});
```

## Common Tasks

### Component View Setup

Component View embeds the meeting in a specific DOM element, allowing you to build UI around it.

```javascript
import ZoomMtgEmbedded from '@zoom/meetingsdk/embedded';

// Create client
const client = ZoomMtgEmbedded.createClient();

// Initialize
await client.init({
  zoomAppRoot: document.getElementById('meetingSDKElement'),
  language: 'en-US',
  customize: {
    video: {
      isResizable: true,
      viewSizes: {
        default: { width: 1000, height: 600 },
        ribbon: { width: 300, height: 700 }
      }
    },
    meetingInfo: ['topic', 'host', 'mn', 'pwd', 'telPwd', 'invite', 'participant', 'dc', 'enctype'],
    toolbar: {
      buttons: [
        { text: 'Custom', className: 'CustomButton', onClick: () => console.log('Custom clicked') }
      ]
    }
  }
});

// Join meeting
await client.join({
  sdkKey: SDK_KEY,
  signature: signature,
  meetingNumber: '123456789',
  password: 'password',
  userName: 'John Doe',
  userEmail: 'john@example.com'
});
```

### Client View Setup

Client View opens a full-page meeting experience (traditional Zoom UI).

```javascript
import { ZoomMtg } from '@zoom/meetingsdk';

// Load dependencies
ZoomMtg.preLoadWasm();
ZoomMtg.prepareWebSDK();

// Initialize
ZoomMtg.init({
  leaveUrl: 'https://your-app.com/meeting-ended',
  success: () => {
    ZoomMtg.join({
      sdkKey: SDK_KEY,
      signature: signature,
      meetingNumber: '123456789',
      passWord: 'password',
      userName: 'John Doe',
      userEmail: 'john@example.com',
      success: (res) => {
        console.log('Joined meeting', res);
      },
      error: (err) => {
        console.error('Join error', err);
      }
    });
  }
});
```

### Customizing Meeting UI

```javascript
// Hide specific UI elements
await client.init({
  zoomAppRoot: document.getElementById('meetingSDKElement'),
  customize: {
    // Hide meeting info
    meetingInfo: [],
    
    // Customize toolbar
    toolbar: {
      buttons: [
        // Add custom buttons
        {
          text: 'Info',
          className: 'info-btn',
          onClick: () => showInfo()
        }
      ]
    },
    
    // Video layout
    video: {
      viewSizes: {
        default: { width: 1280, height: 720 }
      },
      popper: {
        disableDraggable: false
      }
    },
    
    // Active speaker view
    activeStateEnabledMode: {
      enabled: true
    }
  }
});

// Change view programmatically
client.changeView('gallery');  // 'speaker' | 'gallery' | 'ribbon'
```

### Handling Meeting Events

```javascript
// Meeting status events
client.on('connection-change', (payload) => {
  const { state } = payload;
  switch (state) {
    case 'Connected':
      console.log('Connected to meeting');
      break;
    case 'Reconnecting':
      console.log('Reconnecting...');
      break;
    case 'Closed':
      console.log('Meeting ended');
      handleMeetingEnd();
      break;
  }
});

// User events
client.on('user-added', (payload) => {
  console.log('User joined:', payload);
});

client.on('user-removed', (payload) => {
  console.log('User left:', payload);
});

// Audio/video events
client.on('active-speaker', (payload) => {
  console.log('Active speaker:', payload.userId);
});

// Error handling
client.on('error', (payload) => {
  console.error('SDK Error:', payload);
});
```

### Leave/End Meeting

```javascript
// Leave meeting (participant)
client.leaveMeeting();

// End meeting (host only)
client.endMeeting();

// Handle leave URL (Client View)
// User is redirected to leaveUrl specified in init()
```

## Native SDK (iOS/Android)

For native mobile apps, see:
- [Meeting SDK iOS](../../meeting-sdk/references/ios.md)
- [Meeting SDK Android](../../meeting-sdk/references/android.md)

## Resources

- **Meeting SDK docs**: https://developers.zoom.us/docs/meeting-sdk/
- **Web sample**: https://github.com/zoom/meetingsdk-web-sample
- **Component View docs**: https://developers.zoom.us/docs/meeting-sdk/web/component-view/
````

</details>
