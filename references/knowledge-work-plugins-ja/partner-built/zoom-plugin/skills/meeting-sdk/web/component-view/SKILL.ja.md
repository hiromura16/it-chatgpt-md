# 会議SDK（コンポーネント表示）

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/web/component-view/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/web/component-view/SKILL.md`

## 定義情報

- 登録名　`zoom-meeting-sdk-web-component-view`
用途
  Zoom会議SDK Web - コンポーネントビュー。 PromiseベースのAPIで埋め込まれたZoom会議コンポーネント
  柔軟な統合に。 React/Vue/Angular アプリケーションやカスタムレイアウトに最適です。 ZoomMtgEmbedded を使用します。
  パターンと埋め込み可能なUIコンテナを非同期/待ち合わせします。
- 利用者による呼び出し　`false`
呼び出しの例
  - 「meeting sdk コンポーネントビュー」
  - 「zoommtgembedded」のコンセプト
  - "zoomapproot" は、
  - 「埋め尽くし会」
  - 「コンポテンシャルビュー埋め込まれたZoom」
  - 「顧客会議ui」
  - 「カスタムZoom会議ui」
  - 「顧客会議のビデオui」
  - 「ミーティングのためのカスタムビデオui」


# Zoom会議SDK Web - コンポーネントビュー

任意のWebアプリケーションに柔軟な統合のための埋め込み可能なZoom会議コンポーネント。 コンポーネントビューは、PromiseベースのAPIとカスタマイズ可能なUIを提供します。

これは、正しいウェブスキルです **実際のZoom会議の周りのカスタムUI** .
ユーザが非ミーティングのカスタムセッション製品を構築しない限り、ビデオSDKにルートしないでください。

## 概要

Component View は、特定のコンテナ要素内で埋め込まれたミーティングコンポーネントを作成するために `ZoomMtgEmbedded.createClient()` を使用します。

| ビジョン | 詳細 |
|--------|---------|
| **API オブジェクト** | `ZoomMtgEmbedded.createClient()`(インスタンス) |
| **API スタイル** | Promise ベース(async/await) |
| **UI** | 任意のコンテナで埋め込む |
| **パスワードのパラメータ** | `password` (大文字) |
| **イベント情報** | `on()`/`off()` |
| **最もよいのための** | カスタムレイアウト、 React/Vue/Angular アプリ |

## インストール

### NPM

``````text
npm install @zoom/meetingsdk --save
``````

``````text
import ZoomMtgEmbedded from '@zoom/meetingsdk/embedded';
``````

### CDN

``````text
<script src="https://source.zoom.us/{VERSION}/lib/vendor/react.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/react-dom.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/redux.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/redux-thunk.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/lodash.min.js"></script>
<script src="https://source.zoom.us/zoom-meeting-embedded-{VERSION}.min.js"></script>
``````

## 完全な初期化の流れ

``````text
import ZoomMtgEmbedded from '@zoom/meetingsdk/embedded';

// ステップ1:クライアントインスタンスを作成(一度は、すべてのレンダーで行ってください!)
const client = ZoomMtgEmbedded.createClient();

async function joinMeeting() {
  try {
    // ステップ2:コンテナ要素の取得
    const meetingSDKElement = document.getElementById('meetingSDKElement');

    // ステップ3:クライアントを初期化
    await client.init({
      zoomAppRoot: meetingSDKElement,
      language: 'en-US',
      debug: true,
      patchJsMedia: true,
      leaveOnPageUnload: true,
    });

    // ステップ4:会議に参加
    await client.join({
      signature: signature,
      sdkKey: sdkKey,
      meetingNumber: meetingNumber,
      userName: userName,
      password: password,  // ダウンケース!
      userEmail: userEmail,
    });

    console.log('Joined successfully!');
  } catch (error) {
    console.error('Failed to join:', error);
  }
}
``````

## client.init() - すべてのオプション

### 必須

| パラメータ | 種類 | 説明 |
|-----------|------|-------------|
| `zoomAppRoot` | `HTMLElement` | UI 会議用コンテナ要素 |

### ディスプレイ

| パラメータ | 種類 | 既定値 | 説明 |
|-----------|------|---------|-------------|
| `language` | `string` | `'en-US'` | UI の言語 |
| `debug` | `boolean` | `false` | デバッグログを有効にする |

### 媒体:

| パラメータ | 種類 | 既定値 | 説明 |
|-----------|------|---------|-------------|
| `patchJsMedia` | `boolean` | `false` | 自動適用された媒体の修正 |
| `leaveOnPageUnload` | `boolean` | `false` | ページアンロードのクリーンアップ |
| `enableHD` | `boolean` | `true` | 720p ビデオを有効にする |
| `enableFullHD` | `boolean` | `false` | 1080pビデオを有効にします |

### カスタマイズ

| パラメータ | 種類 | 説明 |
|-----------|------|-------------|
| `customize` | `object` | UIのカスタマイズオプション |
| `webEndpoint` | `string` | ZFGの場合: `'www.zoomgov.com'` |
| `assetPath` | `string` | AVライブラリのカスタムパス |

### オブジェクトをカスタマイズ

``````text
await client.init({
  zoomAppRoot: element,
  customize: {
    // 会議情報の表示
    meetingInfo: [
      'topic',
      'host', 
      'mn',
      'pwd',
      'telPwd',
      'invite',
      'participant',
      'dc',
      'enctype'
    ],
    
    // ビデオのカスタマイズ
    video: {
      isResizable: true,
      viewSizes: {
        default: {
          width: 1000,
          height: 600
        },
        ribbon: {
          width: 300,
          height: 700
        }
      },
      popper: {
        disableDraggable: false
      }
    },
    
    // カスタムツールバーボタン
    toolbar: {
      buttons: [
        {
          text: 'Custom Button',
          className: 'custom-btn',
          onClick: () => {
            console.log('Custom button clicked');
          }
        }
      ]
    },
    
    // アクティブスピーカーインジケータ
    activeSpaker: {
      strokeColor: '#00FF00'
    }
  }
});
``````

## client.join() - すべてのオプション

### 必須

| パラメータ | 種類 | 説明 |
|-----------|------|-------------|
| `signature` | `string` | バックエンドからSDK JWT |
| `sdkKey` | `string` | SDKキー/クライアントID |
| `meetingNumber` | `string \| number` | 会議番号 |
| `userName` | `string` | ディスプレイ名 |

### 認証

| パラメータ | 種類 | 必要事項 | 説明 |
|-----------|------|---------------|-------------|
| `password` | `string` | 設定した場合 | ミーティングパスワード(大文字!) |
| `zak` | `string` | ホストとして起動 | ホストのZAKトークン |
| `tk` | `string` | 参加申込 | Registrantトークン |
| `userEmail` | `string` | ウェビナー | ユーザーメール |

## イベントリスナー

### シンタックス

``````text
// 会員規約
client.on('event-name', callback);

// 購読解除
client.off('event-name', callback);
``````

### 接続イベント

``````text
client.on('connection-change', (payload) => {
  // payload.state: 'Connecting'、'Connected'、'Reconnecting'、'Closed'
  console.log('Connection state:', payload.state);
  
  if (payload.state === 'Closed') {
    console.log('Reason:', payload.reason);
  }
});
``````

### ユーザイベント

``````text
client.on('user-added', (payload) => {
  // 入社したユーザーを配列する
  console.log('Users added:', payload);
  payload.forEach(user => {
    console.log('User ID:', user.oderId);
    console.log('Name:', user.displayName);
  });
});

client.on('user-removed', (payload) => {
  // 左から残っているユーザの配列
  console.log('Users removed:', payload);
});

client.on('user-updated', (payload) => {
  // プロパティが変更されたユーザーの配列
  console.log('Users updated:', payload);
});
``````

### オーディオイベント

``````text
client.on('active-speaker', (payload) => {
  // 現役のアクティブスピーカー
  console.log('Active speaker:', payload);
});

client.on('audio-statistic-data-change', (payload) => {
  console.log('Audio stats:', payload);
});
``````

### ビデオイベント

``````text
client.on('video-active-change', (payload) => {
  // ビデオ状態が変更されました
  console.log('Video active:', payload);
});

client.on('video-statistic-data-change', (payload) => {
  console.log('Video stats:', payload);
});
``````

### シェアイベント

``````text
client.on('active-share-change', (payload) => {
  console.log('Share status:', payload);
});

client.on('share-statistic-data-change', (payload) => {
  console.log('Share stats:', payload);
});
``````

### チャットイベント

``````text
client.on('chat-on-message', (payload) => {
  console.log('Chat message:', payload);
});
``````

### 記録イベント

``````text
client.on('recording-change', (payload) => {
  console.log('Recording status:', payload);
});
``````

### メディアデバイスイベント

``````text
client.on('media-sdk-change', (payload) => {
  console.log('Media SDK:', payload);
});

client.on('device-change', () => {
  console.log('Device changed');
});
``````

## 共通方法

### ユーザ情報

``````text
// 現在のユーザーを取得する
const currentUser = client.getCurrentUser();
console.log('Current user:', currentUser);

// 参加者全員にご参加ください
const participants = client.getParticipantsList();
console.log('Participants:', participants);

// ホストがいるかどうかチェック
const isHost = client.isHost();
``````

### オーディオ制御

``````text
// ミュート/無分自
await client.mute(true);  // ミュート
await client.mute(false); // ミュート

// 特定のユーザをミュート/アンミュート (ホストのみ)
await client.muteAudio(userId, true);

// 全部ミュート (ホストのみ)
await client.muteAllAudio(true);
``````

### ビデオ制御

``````text
// スタート/ストップビデオ
await client.startVideo();
await client.stopVideo();

// ミュート/無数のユーザの動画(ホストのみ)
await client.muteVideo(userId, true);
``````

### 会議の制御

``````text
// 会議を休止する
client.leaveMeeting();

// 終了ミーティング(ホストのみ)
client.endMeeting();
``````

### スクリーンシェア

``````text
// 画面共有の開始
await client.startShareScreen();

// 画面共有の停止
await client.stopShareScreen();
``````

### 録画

``````text
// 録音開始(クラウド)
await client.startCloudRecording();

// 録画を停止する
await client.stopCloudRecording();
``````

### バーチャルの背景

``````text
// チェックサポート
const isSupported = await client.isSupportVirtualBackground();

// 仮想背景の設定
await client.setVirtualBackground(imageUrl);

// 仮想背景を外す
await client.removeVirtualBackground();
``````

### お名前(フリガナ)

``````text
// ユーザ名
await client.rename(userId, 'New Name');
``````

## React の統合

### 基本パターン

``````text
import { useEffect, useRef, useState, useCallback } from 'react';
import ZoomMtgEmbedded from '@zoom/meetingsdk/embedded';

type ZoomClient = ReturnType<typeof ZoomMtgEmbedded.createClient>;

function ZoomMeeting({ meetingNumber, password, userName }: Props) {
  const clientRef = useRef<ZoomClient | null>(null);
  const containerRef = useRef<HTMLDivElement>(null);
  const [isJoined, setIsJoined] = useState(false);
  const [error, setError] = useState<string | null>(null);

  // クライアントを一度作成
  useEffect(() => {
    if (!clientRef.current) {
      clientRef.current = ZoomMtgEmbedded.createClient();
    }
  }, []);

  const joinMeeting = useCallback(async () => {
    if (!clientRef.current || !containerRef.current) return;

    try {
      // バックエンドから署名を取得する
      const { signature, sdkKey } = await fetchSignature(meetingNumber);
      
      await clientRef.current.init({
        zoomAppRoot: containerRef.current,
        language: 'en-US',
        patchJsMedia: true,
        leaveOnPageUnload: true,
      });

      await clientRef.current.join({
        signature,
        sdkKey,
        meetingNumber,
        password,
        userName,
      });

      setIsJoined(true);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to join');
    }
  }, [meetingNumber, password, userName]);

  return (
    <div>
      <div 
        ref={containerRef} 
        style={{ width: '100%', height: '500px' }} 
      />
      {!isJoined && (
        <button onClick={joinMeeting}>Join Meeting</button>
      )}
      {error && <div className="error">{error}</div>}
    </div>
  );
}
``````

### React のイベント処理

``````text
useEffect(() => {
  if (!clientRef.current) return;
  
  const handleConnectionChange = (payload: any) => {
    if (payload.state === 'Connected') {
      setIsJoined(true);
    } else if (payload.state === 'Closed') {
      setIsJoined(false);
    }
  };

  const handleUserAdded = (payload: any) => {
    console.log('Users joined:', payload);
  };

  clientRef.current.on('connection-change', handleConnectionChange);
  clientRef.current.on('user-added', handleUserAdded);

  return () => {
    clientRef.current?.off('connection-change', handleConnectionChange);
    clientRef.current?.off('user-added', handleUserAdded);
  };
}, []);
``````

## 位置決めとリサイズ

### 初期サイズ

``````text
await client.init({
  zoomAppRoot: element,
  customize: {
    video: {
      viewSizes: {
        default: { width: 1000, height: 600 }
      }
    }
  }
});
``````

### 動的リサイジング

コンテナ要素サイズはミーティングUIのサイズを決定します。 サイズを変更するには:

``````text
// コンテナのサイズ変更
document.getElementById('meetingSDKElement').style.width = '1200px';
document.getElementById('meetingSDKElement').style.height = '800px';
``````

### 再利用可能な

``````text
customize: {
  video: {
    isResizable: true
  }
}
``````

## 対応する機能

Component Viewは、コアミーティング機能をサポートしています。 ClientView の機能の一部が利用できなくなる場合があります。

| 機能 | 対応機種 |
|---------|-----------|
| Audio/Video | ✅ |
| スクリーンシェア | ✅ |
| チャット | ✅ |
| バーチャルの背景 | ✅ |
| ブレイクアウトルーム | ✅ |
| クラウド録画 | ✅ |
| 閉鎖したキャプション | ✅ |
| ライブトランスクリプション | ✅ |
| 待合室 | ✅ |
| 画廊の風景 | ✅ |
| 反応 | ✅ |
| ライズハンド | ✅ |

Zoom開発者サポートに連絡して、追加の機能リクエストをリクエストします。

## エラー処理

``````text
try {
  await client.join({
    // ...オプション
  });
} catch (error) {
  // error.reason はエラーコードを含んだ
  // error.message には、説明が含まれています
  
  switch (error.reason) {
    case 'WRONG_MEETING_PASSWORD':
      console.error('Incorrect password');
      break;
    case 'MEETING_NOT_START':
      console.error('Meeting has not started');
      break;
    case 'INVALID_PARAMETERS':
      console.error('Invalid join parameters');
      break;
    default:
      console.error('Join failed:', error.message);
  }
}
``````

## クライアントビューとの比較

| 機能 | コンポーネントビュー | クライアントビュー |
|---------|----------------|-------------|
| **API スタイル** | 約束 | コールバック |
| **パスワードのパラメータ** | `password` | `passWord` |
| **コンテナ** | カスタム要素 | オート `#zmmtg-root` |
| **UI** | 埋め込む | フルページ |
| **プレロード** | 必要としない | `preLoadWasm()` |
| **中国語(簡体)** | Initオプション | `i18n.load()` |
| **イベント情報** | `on()`/`off()` | `inMeetingServiceListener()` |

## 参考資料

- [主要なWeb SDKスキル](../SKILL.ja.md)
- [参照インデックス](references/README.ja.md)
- [エラーコード](../troubleshooting/error-codes.md)
- [よくある問題](../troubleshooting/common-issues.md)
- [共有配列バッファセットアップ](../concepts/sharedarraybuffer.md)
- [公式 API リファレンス](https://marketplacefront.zoom.us/sdk/meeting/web/components/index.html)

## オペレーション

- [RUNBOOK.md](RUNBOOK.md) - 5分のプリフライトとデバッギングチェックリスト。

---

<details>
<summary>原文を開く</summary>

````text
---
name: zoom-meeting-sdk-web-component-view
description: |
  Zoom Meeting SDK Web - Component View. Embeddable Zoom meeting components with Promise-based API
  for flexible integration. Ideal for React/Vue/Angular apps and custom layouts. Uses ZoomMtgEmbedded
  with async/await patterns and embeddable UI containers.
user-invocable: false
triggers:
  - "meeting sdk component view"
  - "zoommtgembedded"
  - "zoomapproot"
  - "embeddable meeting ui"
  - "component view embedded zoom"
  - "custom meeting ui"
  - "custom zoom meeting ui"
  - "custom meeting video ui"
  - "custom video ui for meeting"
---

# Zoom Meeting SDK Web - Component View

Embeddable Zoom meeting components for flexible integration into any web application. Component View provides Promise-based APIs and customizable UI.

This is the correct web skill for a **custom UI around a real Zoom meeting**.
Do not route to Video SDK unless the user is building a non-meeting custom session product.

## Overview

Component View uses `ZoomMtgEmbedded.createClient()` to create embeddable meeting components within a specific container element.

| Aspect | Details |
|--------|---------|
| **API Object** | `ZoomMtgEmbedded.createClient()` (instance) |
| **API Style** | Promise-based (async/await) |
| **UI** | Embeddable in any container |
| **Password param** | `password` (lowercase) |
| **Events** | `on()`/`off()` |
| **Best For** | Custom layouts, React/Vue/Angular apps |

## Installation

### NPM

```bash
npm install @zoom/meetingsdk --save
```

```javascript
import ZoomMtgEmbedded from '@zoom/meetingsdk/embedded';
```

### CDN

```html
<script src="https://source.zoom.us/{VERSION}/lib/vendor/react.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/react-dom.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/redux.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/redux-thunk.min.js"></script>
<script src="https://source.zoom.us/{VERSION}/lib/vendor/lodash.min.js"></script>
<script src="https://source.zoom.us/zoom-meeting-embedded-{VERSION}.min.js"></script>
```

## Complete Initialization Flow

```javascript
import ZoomMtgEmbedded from '@zoom/meetingsdk/embedded';

// Step 1: Create client instance (do once, not on every render!)
const client = ZoomMtgEmbedded.createClient();

async function joinMeeting() {
  try {
    // Step 2: Get container element
    const meetingSDKElement = document.getElementById('meetingSDKElement');

    // Step 3: Initialize client
    await client.init({
      zoomAppRoot: meetingSDKElement,
      language: 'en-US',
      debug: true,
      patchJsMedia: true,
      leaveOnPageUnload: true,
    });

    // Step 4: Join meeting
    await client.join({
      signature: signature,
      sdkKey: sdkKey,
      meetingNumber: meetingNumber,
      userName: userName,
      password: password,  // lowercase!
      userEmail: userEmail,
    });

    console.log('Joined successfully!');
  } catch (error) {
    console.error('Failed to join:', error);
  }
}
```

## client.init() - All Options

### Required

| Parameter | Type | Description |
|-----------|------|-------------|
| `zoomAppRoot` | `HTMLElement` | Container element for meeting UI |

### Display

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `language` | `string` | `'en-US'` | UI language |
| `debug` | `boolean` | `false` | Enable debug logging |

### Media

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `patchJsMedia` | `boolean` | `false` | Auto-apply media fixes |
| `leaveOnPageUnload` | `boolean` | `false` | Cleanup on page unload |
| `enableHD` | `boolean` | `true` | Enable 720p video |
| `enableFullHD` | `boolean` | `false` | Enable 1080p video |

### Customization

| Parameter | Type | Description |
|-----------|------|-------------|
| `customize` | `object` | UI customization options |
| `webEndpoint` | `string` | For ZFG: `'www.zoomgov.com'` |
| `assetPath` | `string` | Custom path for AV libraries |

### Customize Object

```javascript
await client.init({
  zoomAppRoot: element,
  customize: {
    // Meeting info displayed
    meetingInfo: [
      'topic',
      'host', 
      'mn',
      'pwd',
      'telPwd',
      'invite',
      'participant',
      'dc',
      'enctype'
    ],
    
    // Video customization
    video: {
      isResizable: true,
      viewSizes: {
        default: {
          width: 1000,
          height: 600
        },
        ribbon: {
          width: 300,
          height: 700
        }
      },
      popper: {
        disableDraggable: false
      }
    },
    
    // Custom toolbar buttons
    toolbar: {
      buttons: [
        {
          text: 'Custom Button',
          className: 'custom-btn',
          onClick: () => {
            console.log('Custom button clicked');
          }
        }
      ]
    },
    
    // Active speaker indicator
    activeSpaker: {
      strokeColor: '#00FF00'
    }
  }
});
```

## client.join() - All Options

### Required

| Parameter | Type | Description |
|-----------|------|-------------|
| `signature` | `string` | SDK JWT from backend |
| `sdkKey` | `string` | SDK Key / Client ID |
| `meetingNumber` | `string \| number` | Meeting number |
| `userName` | `string` | Display name |

### Authentication

| Parameter | Type | When Required | Description |
|-----------|------|---------------|-------------|
| `password` | `string` | If set | Meeting password (lowercase!) |
| `zak` | `string` | Starting as host | Host's ZAK token |
| `tk` | `string` | Registration | Registrant token |
| `userEmail` | `string` | Webinars | User email |

## Event Listeners

### Syntax

```javascript
// Subscribe
client.on('event-name', callback);

// Unsubscribe
client.off('event-name', callback);
```

### Connection Events

```javascript
client.on('connection-change', (payload) => {
  // payload.state: 'Connecting', 'Connected', 'Reconnecting', 'Closed'
  console.log('Connection state:', payload.state);
  
  if (payload.state === 'Closed') {
    console.log('Reason:', payload.reason);
  }
});
```

### User Events

```javascript
client.on('user-added', (payload) => {
  // Array of users who joined
  console.log('Users added:', payload);
  payload.forEach(user => {
    console.log('User ID:', user.oderId);
    console.log('Name:', user.displayName);
  });
});

client.on('user-removed', (payload) => {
  // Array of users who left
  console.log('Users removed:', payload);
});

client.on('user-updated', (payload) => {
  // Array of users whose properties changed
  console.log('Users updated:', payload);
});
```

### Audio Events

```javascript
client.on('active-speaker', (payload) => {
  // Current active speaker
  console.log('Active speaker:', payload);
});

client.on('audio-statistic-data-change', (payload) => {
  console.log('Audio stats:', payload);
});
```

### Video Events

```javascript
client.on('video-active-change', (payload) => {
  // Video state changed
  console.log('Video active:', payload);
});

client.on('video-statistic-data-change', (payload) => {
  console.log('Video stats:', payload);
});
```

### Share Events

```javascript
client.on('active-share-change', (payload) => {
  console.log('Share status:', payload);
});

client.on('share-statistic-data-change', (payload) => {
  console.log('Share stats:', payload);
});
```

### Chat Events

```javascript
client.on('chat-on-message', (payload) => {
  console.log('Chat message:', payload);
});
```

### Recording Events

```javascript
client.on('recording-change', (payload) => {
  console.log('Recording status:', payload);
});
```

### Media Device Events

```javascript
client.on('media-sdk-change', (payload) => {
  console.log('Media SDK:', payload);
});

client.on('device-change', () => {
  console.log('Device changed');
});
```

## Common Methods

### User Information

```javascript
// Get current user
const currentUser = client.getCurrentUser();
console.log('Current user:', currentUser);

// Get all participants
const participants = client.getParticipantsList();
console.log('Participants:', participants);

// Check if user is host
const isHost = client.isHost();
```

### Audio Control

```javascript
// Mute/unmute self
await client.mute(true);  // mute
await client.mute(false); // unmute

// Mute/unmute specific user (host only)
await client.muteAudio(userId, true);

// Mute all (host only)
await client.muteAllAudio(true);
```

### Video Control

```javascript
// Start/stop video
await client.startVideo();
await client.stopVideo();

// Mute/unmute user's video (host only)
await client.muteVideo(userId, true);
```

### Meeting Control

```javascript
// Leave meeting
client.leaveMeeting();

// End meeting (host only)
client.endMeeting();
```

### Screen Share

```javascript
// Start screen share
await client.startShareScreen();

// Stop screen share
await client.stopShareScreen();
```

### Recording

```javascript
// Start recording (cloud)
await client.startCloudRecording();

// Stop recording
await client.stopCloudRecording();
```

### Virtual Background

```javascript
// Check support
const isSupported = await client.isSupportVirtualBackground();

// Set virtual background
await client.setVirtualBackground(imageUrl);

// Remove virtual background
await client.removeVirtualBackground();
```

### Rename

```javascript
// Rename user
await client.rename(userId, 'New Name');
```

## React Integration

### Basic Pattern

```tsx
import { useEffect, useRef, useState, useCallback } from 'react';
import ZoomMtgEmbedded from '@zoom/meetingsdk/embedded';

type ZoomClient = ReturnType<typeof ZoomMtgEmbedded.createClient>;

function ZoomMeeting({ meetingNumber, password, userName }: Props) {
  const clientRef = useRef<ZoomClient | null>(null);
  const containerRef = useRef<HTMLDivElement>(null);
  const [isJoined, setIsJoined] = useState(false);
  const [error, setError] = useState<string | null>(null);

  // Create client once
  useEffect(() => {
    if (!clientRef.current) {
      clientRef.current = ZoomMtgEmbedded.createClient();
    }
  }, []);

  const joinMeeting = useCallback(async () => {
    if (!clientRef.current || !containerRef.current) return;

    try {
      // Get signature from backend
      const { signature, sdkKey } = await fetchSignature(meetingNumber);
      
      await clientRef.current.init({
        zoomAppRoot: containerRef.current,
        language: 'en-US',
        patchJsMedia: true,
        leaveOnPageUnload: true,
      });

      await clientRef.current.join({
        signature,
        sdkKey,
        meetingNumber,
        password,
        userName,
      });

      setIsJoined(true);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to join');
    }
  }, [meetingNumber, password, userName]);

  return (
    <div>
      <div 
        ref={containerRef} 
        style={{ width: '100%', height: '500px' }} 
      />
      {!isJoined && (
        <button onClick={joinMeeting}>Join Meeting</button>
      )}
      {error && <div className="error">{error}</div>}
    </div>
  );
}
```

### Event Handling in React

```tsx
useEffect(() => {
  if (!clientRef.current) return;
  
  const handleConnectionChange = (payload: any) => {
    if (payload.state === 'Connected') {
      setIsJoined(true);
    } else if (payload.state === 'Closed') {
      setIsJoined(false);
    }
  };

  const handleUserAdded = (payload: any) => {
    console.log('Users joined:', payload);
  };

  clientRef.current.on('connection-change', handleConnectionChange);
  clientRef.current.on('user-added', handleUserAdded);

  return () => {
    clientRef.current?.off('connection-change', handleConnectionChange);
    clientRef.current?.off('user-added', handleUserAdded);
  };
}, []);
```

## Positioning and Resizing

### Initial Size

```javascript
await client.init({
  zoomAppRoot: element,
  customize: {
    video: {
      viewSizes: {
        default: { width: 1000, height: 600 }
      }
    }
  }
});
```

### Dynamic Resizing

The container element size determines the meeting UI size. To resize:

```javascript
// Just resize the container
document.getElementById('meetingSDKElement').style.width = '1200px';
document.getElementById('meetingSDKElement').style.height = '800px';
```

### Making it Resizable

```javascript
customize: {
  video: {
    isResizable: true
  }
}
```

## Supported Features

Component View supports core meeting functionality. Some features from Client View may not be available.

| Feature | Supported |
|---------|-----------|
| Audio/Video | ✅ |
| Screen Share | ✅ |
| Chat | ✅ |
| Virtual Background | ✅ |
| Breakout Rooms | ✅ |
| Cloud Recording | ✅ |
| Closed Captions | ✅ |
| Live Transcription | ✅ |
| Waiting Room | ✅ |
| Gallery View | ✅ |
| Reactions | ✅ |
| Raise Hand | ✅ |

Contact Zoom Developer Support to request additional features.

## Error Handling

```javascript
try {
  await client.join({
    // ... options
  });
} catch (error) {
  // error.reason contains error code
  // error.message contains description
  
  switch (error.reason) {
    case 'WRONG_MEETING_PASSWORD':
      console.error('Incorrect password');
      break;
    case 'MEETING_NOT_START':
      console.error('Meeting has not started');
      break;
    case 'INVALID_PARAMETERS':
      console.error('Invalid join parameters');
      break;
    default:
      console.error('Join failed:', error.message);
  }
}
```

## Comparison with Client View

| Feature | Component View | Client View |
|---------|----------------|-------------|
| **API Style** | Promises | Callbacks |
| **Password param** | `password` | `passWord` |
| **Container** | Custom element | Auto `#zmmtg-root` |
| **UI** | Embeddable | Full-page |
| **Preloading** | Not needed | `preLoadWasm()` |
| **Language** | Init option | `i18n.load()` |
| **Events** | `on()`/`off()` | `inMeetingServiceListener()` |

## Resources

- [Main Web SDK Skill](../SKILL.md)
- [Reference Index](references/README.md)
- [Error Codes](../troubleshooting/error-codes.md)
- [Common Issues](../troubleshooting/common-issues.md)
- [SharedArrayBuffer Setup](../concepts/sharedarraybuffer.md)
- [Official API Reference](https://marketplacefront.zoom.us/sdk/meeting/web/components/index.html)

## Operations

- [RUNBOOK.md](RUNBOOK.md) - 5-minute preflight and debugging checklist.
````

</details>
